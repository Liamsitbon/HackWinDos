"""J613 host tooling on the Hackintosh: the watcher (scripts/j613-autorun.sh), the run
script's install step (scripts/j613-run.sh) and the `j613` helper's build selection.

Every test runs a copy of the script inside a temporary "repository" with a temporary
HOME and stub osascript/say/pgrep, so nothing touches the real dist/, runs/, firmware/,
~/Downloads or a running guest.
"""
import hashlib
import io
import os
import shutil
import signal
import subprocess
import tarfile
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def make_build(path, corrupt=False):
    """A j613 build tarball: debug-uart/ with SHA256SUMS (like scripts/j613-build-m1n1.sh)."""
    files = {"m1n1.macho": b"m1n1", "J613_EFI.fd": b"mu", "MANIFEST.json": b"{}"}
    sums = "".join(f"{hashlib.sha256(d).hexdigest()}  {n}\n" for n, d in files.items()
                   if n != "MANIFEST.json")
    if corrupt:
        files["m1n1.macho"] = b"changed after hashing"
    files["SHA256SUMS"] = sums.encode()
    with tarfile.open(path, "w:gz") as tar:
        for name, data in files.items():
            info = tarfile.TarInfo(f"debug-uart/{name}")
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))


def make_wifi_pack(path):
    """What scripts/j613-wifi-fw.sh writes: macOS firmware folders + an info file."""
    with tarfile.open(path, "w:gz") as tar:
        for name, data in (("C-4388__s-C1/P-dnieper_M-WRLD_V-u__m-7.5.trx", b"fw"),
                           ("j613-wifi-info.txt", b"info")):
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))


class Sandbox:
    def __init__(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "repo"
        self.home = self.tmp / "home"
        self.bin = self.tmp / "bin"
        for d in (self.repo / "scripts", self.repo / "runs", self.home / "Downloads", self.bin):
            d.mkdir(parents=True)
        for tool, body in (("osascript", "exit 0"), ("say", "exit 0"), ("pgrep", "exit 1"),
                           ("pkill", "exit 1"), ("open", "exit 0"), ("pbcopy", "exit 0")):
            f = self.bin / tool
            f.write_text(f"#!/bin/sh\n{body}\n")
            f.chmod(0o755)
        self.env = dict(os.environ, HOME=str(self.home), PATH=f"{self.bin}:{os.environ['PATH']}",
                        J613_TEST_TICK="0.2", J613_TEST_SETTLE="0.1")

    def copy(self, rel):
        dst = self.repo / rel
        shutil.copy2(ROOT / rel, dst)
        return dst

    def download(self, name, maker, age=0, **kw):
        path = self.home / "Downloads" / name
        maker(path, **kw)
        t = time.time() - age
        os.utime(path, (t, t))
        return path

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


class WatcherTests(unittest.TestCase):
    """scripts/j613-autorun.sh against a stub j613-run.sh that records its calls."""

    def setUp(self):
        self.sb = Sandbox()
        self.sb.copy("scripts/j613-autorun.sh")
        self.calls = self.sb.repo / "calls.txt"

    def tearDown(self):
        self.sb.close()

    def stub_run(self, body):
        run = self.sb.repo / "scripts" / "j613-run.sh"
        run.write_text("#!/bin/bash\n"
                       f'echo "${{1:-}}" >> "{self.calls}"\n'
                       "cd \"$(dirname \"$0\")/..\"\n" + body)
        run.chmod(0o755)

    def watch(self, seconds=3.0):
        proc = subprocess.Popen(["bash", str(self.sb.repo / "scripts" / "j613-autorun.sh")],
                                cwd=self.sb.repo, env=self.sb.env, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, start_new_session=True)
        time.sleep(seconds)
        os.killpg(proc.pid, signal.SIGTERM)
        out = proc.communicate(timeout=10)[0].decode()
        calls = self.calls.read_text().split() if self.calls.exists() else []
        return calls, out

    INSTALL = 'shasum -a 256 "$1" | cut -c1-64 > runs/.installed-tarball\n'

    def test_wifi_firmware_pack_is_not_a_build(self):
        build = self.sb.download("j613-52.tar.gz", make_build, age=600)
        self.sb.download("j613-wifi-fw-20261111-101010.tar.gz", make_wifi_pack)
        self.stub_run(self.INSTALL + "mkdir -p runs/20261111-1010$RANDOM\nexit 0\n")
        calls, out = self.watch()
        self.assertEqual(calls, [str(build)], out)

    def test_failed_start_does_not_follow_the_previous_runs_reset(self):
        # the previous run ended with a guest reboot ...
        old = self.sb.repo / "runs" / "20261110-090000"
        old.mkdir()
        (old / "hv-tail.log").write_text("TTY> PSCI RESET\n")
        self.sb.download("j613-52.tar.gz", make_build)
        # ... and this one installs the build but never starts (Air not found)
        self.stub_run(self.INSTALL + "exit 1\n")
        calls, out = self.watch()
        self.assertEqual(len(calls), 1, out)
        self.assertNotIn("following", out)
        self.assertFalse((self.sb.repo / "runs" / ".go").exists())

    def test_build_that_does_not_install_is_tried_once(self):
        self.sb.download("j613-53.tar.gz", make_build, corrupt=True)
        self.stub_run("exit 1\n")  # j613-run.sh: checksum mismatch, nothing installed
        calls, out = self.watch()
        self.assertEqual(len(calls), 1, out)
        self.assertIn("did not install", out)

    def test_follow_mode_still_follows_a_real_reboot(self):
        self.sb.download("j613-52.tar.gz", make_build)
        self.stub_run(self.INSTALL +
                      'R=runs/20261111-1010$(ls runs | wc -l | tr -d " ")\n'
                      'mkdir -p "$R"; echo "PSCI RESET" > "$R/hv-tail.log"\nexit 0\n')
        env = self.sb.env
        env["J613_FOLLOW_MAX"] = "2"
        calls, out = self.watch()
        self.assertEqual(len(calls), 3, out)  # the run + two follows
        self.assertIn("following (#2)", out)


class RunInstallTests(unittest.TestCase):
    """The install step of scripts/j613-run.sh; only failing installs are exercised, which
    stop before the script stops runners or waits for the Air."""

    def setUp(self):
        self.sb = Sandbox()
        self.sb.copy("scripts/j613-run.sh")

    def tearDown(self):
        self.sb.close()

    def run_script(self, *args):
        return subprocess.run(["bash", str(self.sb.repo / "scripts" / "j613-run.sh"), *args],
                              cwd=self.sb.repo, env=self.sb.env, capture_output=True,
                              text=True, timeout=30)

    def test_newest_wifi_pack_is_skipped_for_the_build(self):
        self.sb.download("j613-52.tar.gz", make_build, age=600, corrupt=True)
        self.sb.download("j613-wifi-fw-20261111-101010.tar.gz", make_wifi_pack)
        r = self.run_script()
        self.assertEqual(r.returncode, 1)
        self.assertIn("j613-52.tar.gz", r.stdout)  # the build was picked, not the Wi-Fi pack
        self.assertNotIn("wifi-fw", r.stdout)

    def test_non_build_tarball_is_refused_and_nothing_installed(self):
        pack = self.sb.download("j613-wifi-fw-20261111-101010.tar.gz", make_wifi_pack)
        r = self.run_script(str(pack))
        self.assertEqual(r.returncode, 1)
        self.assertIn("not a j613 build", r.stdout)
        self.assertFalse((self.sb.repo / "runs" / ".installed-tarball").exists())
        self.assertFalse((self.sb.repo / "dist").exists())

    def test_checksum_mismatch_installs_nothing(self):
        build = self.sb.download("j613-53.tar.gz", make_build, corrupt=True)
        r = self.run_script(str(build))
        self.assertEqual(r.returncode, 1)
        self.assertIn("checksum mismatch", r.stdout)
        self.assertFalse((self.sb.repo / "runs" / ".installed-tarball").exists())


class HelperTests(unittest.TestCase):
    """`j613 status` / `j613 kbdlight` / `j613 wififw` in a copied helper."""

    def setUp(self):
        self.sb = Sandbox()
        self.sb.copy("scripts/j613")
        (self.sb.repo / "tools" / "j613").mkdir(parents=True)
        shutil.copy2(ROOT / "tools" / "j613" / "wifi_net.py", self.sb.repo / "tools" / "j613")

    def tearDown(self):
        self.sb.close()

    def j613(self, *args):
        return subprocess.run(["sh", str(self.sb.repo / "scripts" / "j613"), *args],
                              cwd=self.sb.repo, env=self.sb.env, capture_output=True,
                              text=True, timeout=30)

    def test_status_names_the_build_not_the_wifi_pack(self):
        self.sb.download("j613-52.tar.gz", make_build, age=600)
        self.sb.download("j613-wifi-fw-20261111-101010.tar.gz", make_wifi_pack)
        out = self.j613("status").stdout
        self.assertIn("next build : " + str(self.sb.home / "Downloads" / "j613-52.tar.gz"), out)

    def test_kbdlight_level_is_validated(self):
        self.assertNotEqual(self.j613("kbdlight", "on", "high").returncode, 0)
        self.assertFalse((self.sb.repo / "firmware" / "kbdlight").exists())
        self.assertEqual(self.j613("kbdlight", "on", "6").returncode, 0)
        self.assertEqual((self.sb.repo / "firmware" / "kbdlight").read_text().strip(), "6")

    def test_wififw_keeps_the_old_firmware_when_the_pack_is_bad(self):
        old = self.sb.repo / "firmware" / "wifi" / "C-4388__s-C1"
        old.mkdir(parents=True)
        (old / "keep.trx").write_bytes(b"old")
        bad = self.sb.home / "Downloads" / "j613-wifi-fw-20261112-000000.tar.gz"
        bad.write_bytes(b"truncated download")
        r = self.j613("wififw")
        self.assertNotEqual(r.returncode, 0)
        self.assertTrue((old / "keep.trx").exists())
        self.assertFalse((self.sb.repo / "firmware" / "wifi.new").exists())
        bad.unlink()
        self.sb.download("j613-wifi-fw-20261112-000001.tar.gz", make_wifi_pack)
        r = self.j613("wififw")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse((old / "keep.trx").exists())
        self.assertTrue((self.sb.repo / "firmware" / "wifi" / "j613-wifi-info.txt").exists())

    def test_wifi_password_stays_out_of_argv(self):
        (self.sb.repo / "firmware" / "wifi").mkdir(parents=True)
        spy = self.sb.bin / "python3"
        spy.write_text("#!/bin/sh\n"
                       f'echo "$@" >> "{self.sb.tmp}/argv.txt"\n'
                       f'exec "{shutil.which("python3")}" "$@"\n')
        spy.chmod(0o755)
        r = self.j613("wifi", "Home Net", "correct horse battery")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("correct horse", (self.sb.tmp / "argv.txt").read_text())
        self.assertNotIn("correct horse", r.stdout + r.stderr)
        import json
        saved = json.loads((self.sb.repo / "firmware" / "wifi-net").read_text())
        self.assertEqual(saved, {"networks": [{"ssid": "Home Net",
                                               "password": "correct horse battery"}]})
        self.assertEqual((self.sb.repo / "firmware" / "wifi-net").stat().st_mode & 0o777, 0o600)

    def test_wifi_list_and_forget_one(self):
        (self.sb.repo / "firmware" / "wifi").mkdir(parents=True)
        self.assertEqual(self.j613("wifi", "Home Net", "home-test-pass-1").returncode, 0)
        r = self.j613("wifi", "Office", "office-test-pass-2")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('2 saved: "Home Net", "Office"', r.stdout)
        r = self.j613("wifi", "list")
        self.assertEqual(r.stdout.splitlines(), ["Home Net", "Office"])
        self.assertIn('"Home Net", "Office"', self.j613("wifi").stdout)
        self.assertEqual(self.j613("wifi", "forget", "Home Net").returncode, 0)
        self.assertEqual(self.j613("wifi", "list").stdout.splitlines(), ["Office"])
        self.assertNotEqual(self.j613("wifi", "forget", "Nope").returncode, 0)
        self.assertEqual(self.j613("wifi", "forget").returncode, 0)
        self.assertFalse((self.sb.repo / "firmware" / "wifi-net").exists())
        r = self.j613("wifi", "add")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("usage", r.stdout)
        for out in (r.stdout, r.stderr):
            self.assertNotIn("test-pass", out)


if __name__ == "__main__":
    unittest.main()
