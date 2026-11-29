"""`j613 doctor` (scripts/j613-doctor.sh) and `j613 collect` (scripts/j613-collect.sh).

Both run in the Sandbox of test_j613_host_scripts.py: a temporary repository (a real git
checkout with a bare "origin"), a temporary HOME, stub pgrep/open, fake serial devices
(J613_TEST_DEVGLOB) and a proxyenv whose python finds stub pyserial/construct modules.
"""
import hashlib
import json
import shutil
import subprocess
import tarfile
import unittest

from test_j613_host_scripts import ROOT, Sandbox, make_build

PASSWORD = "correct horse battery"
SSID = "Home Net"
PASSWORD2 = "second network pass"
SSID2 = "Office"


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=cwd,
                   check=True, capture_output=True)


class DoctorSandbox(Sandbox):
    def __init__(self):
        super().__init__()
        for rel in ("scripts/j613", "scripts/j613-doctor.sh", "scripts/j613-collect.sh",
                    "scripts/j613-input.sh"):
            self.copy(rel)
        (self.repo / "tools" / "j613").mkdir(parents=True)
        shutil.copy2(ROOT / "tools/j613/wifi_net.py", self.repo / "tools/j613")
        # proxyenv with pyserial + construct (stub modules on PYTHONPATH)
        mods = self.tmp / "pymods"
        for m in ("serial", "construct"):
            (mods / m).mkdir(parents=True)
            (mods / m / "__init__.py").write_text("")
        py = self.repo / "proxyenv" / "bin" / "python"
        py.parent.mkdir(parents=True)
        py.write_text(f'#!/bin/sh\nexec "{shutil.which("python3")}" "$@"\n')
        py.chmod(0o755)
        self.env["PYTHONPATH"] = str(mods)
        # two serial devices
        self.devs = self.tmp / "dev"
        self.devs.mkdir()
        for n in ("cu.usbmodemP1", "cu.usbmodemP2"):
            (self.devs / n).write_text("")
        self.env["J613_TEST_DEVGLOB"] = str(self.devs / "cu.usbmodem*")
        self.env["J613_NO_OPEN"] = "1"
        self.watcher(True)
        # git checkout tracking a bare origin
        (self.repo / ".gitignore").write_text("firmware/\nruns/\nproxyenv/\nhv.log\n")
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "init")
        self.origin = self.tmp / "origin.git"
        git(self.tmp, "clone", "-q", "--bare", str(self.repo), str(self.origin))
        git(self.repo, "remote", "add", "origin", str(self.origin))
        git(self.repo, "fetch", "-q", "origin")
        git(self.repo, "branch", "-q", "--set-upstream-to=origin/main")

    def watcher(self, running):
        f = self.bin / "pgrep"
        f.write_text(f"#!/bin/sh\nexit {0 if running else 1}\n")
        f.chmod(0o755)

    def run(self, *args, **env):
        return subprocess.run(["sh", str(self.repo / "scripts" / "j613"), *args],
                              cwd=self.repo, env=dict(self.env, **env), capture_output=True,
                              text=True, timeout=60)


def fails(out):
    """[FAIL] lines, each with the fix line that must follow it."""
    lines = out.splitlines()
    res = []
    for i, line in enumerate(lines):
        if line.startswith("  [FAIL] "):
            assert i + 1 < len(lines) and lines[i + 1].strip().startswith("fix: "), out
            res.append((line.split("[FAIL]", 1)[1].strip(), lines[i + 1].strip()[5:]))
    return res


class DoctorTests(unittest.TestCase):
    def setUp(self):
        self.sb = DoctorSandbox()
        self.sb.download("j613-52.tar.gz", make_build)

    def tearDown(self):
        self.sb.close()

    def test_everything_in_place_passes(self):
        r = self.sb.run("doctor")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(fails(r.stdout), [])
        for want in ("watcher running", "j613-52.tar.gz checksums match", "Air connected",
                     "repo up to date with origin", "python deps", "disk space"):
            self.assertIn(want, r.stdout)

    def test_each_failure_comes_with_its_fix(self):
        self.sb.watcher(False)
        self.sb.download("j613-53.tar.gz", make_build, corrupt=True)
        (self.sb.devs / "cu.usbmodemP2").unlink()
        fw = self.sb.repo / "firmware"
        fw.mkdir()
        (fw / "wifi-boot").write_text("")
        (fw / "kbdlight").write_text("bright\n")
        (self.sb.repo / "proxyenv" / "bin" / "python").write_text("#!/bin/sh\nexit 1\n")
        # origin moved on
        other = self.sb.tmp / "other"
        git(self.sb.tmp, "clone", "-q", str(self.sb.origin), str(other))
        (other / "new.txt").write_text("x")
        git(other, "add", "new.txt")
        git(other, "commit", "-q", "-m", "new")
        git(other, "push", "-q", "origin", "HEAD:main")
        r = self.sb.run("doctor", J613_DOCTOR_MIN_FREE_MB="999999999")
        self.assertEqual(r.returncode, 1, r.stdout)
        got = fails(r.stdout)
        fixes = {fix.split()[0] + " " + fix.split()[1] for _, fix in got}
        self.assertIn("j613 watch", fixes)
        self.assertTrue(any("j613-53.tar.gz" in what and "rm " in fix for what, fix in got), got)
        self.assertTrue(any("only one /dev/cu.usbmodem" in what for what, _ in got), got)
        self.assertIn("j613 wififw", fixes)
        self.assertIn("j613 kbdlight", fixes)
        self.assertTrue(any("behind origin" in what and fix == "j613 pull" for what, fix in got), got)
        self.assertTrue(any("pyserial" in what and "pip install" in fix for what, fix in got), got)
        self.assertTrue(any("MB free" in what for what, _ in got), got)
        self.assertIn(f"{len(got)} check(s) failed", r.stdout)

    def test_rejected_build_is_named(self):
        b = self.sb.home / "Downloads" / "j613-52.tar.gz"
        (self.sb.repo / "runs" / ".rejected-tarball").write_text(
            hashlib.sha256(b.read_bytes()).hexdigest() + "\n")
        got = fails(self.sb.run("doctor", J613_DOCTOR_OFFLINE="1").stdout)
        self.assertTrue(any("gave up on j613-52" in w and f == "j613 again   (after the Air shows "
                            "'Running proxy...')" for w, f in got), got)

    def test_last_run_verdict_is_summarised_but_not_a_setup_failure(self):
        (self.sb.repo / "hv.log").write_text("dchid: MTP not running\nHV: SError at 0x1234\n")
        r = self.sb.run("doctor", J613_DOCTOR_OFFLINE="1")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertRegex(r.stdout, r"last run \(hv.log\): \d+ \[FAIL\] in the verdict, first: SError")


class CollectTests(unittest.TestCase):
    def setUp(self):
        self.sb = DoctorSandbox()
        self.sb.download("j613-52.tar.gz", make_build)
        import sys
        sys.path.insert(0, str(ROOT / "tools/j613"))
        import wifi_net
        self.pmk = wifi_net.wpa2_pmk(SSID.encode(), PASSWORD).hex()
        fw = self.sb.repo / "firmware"
        (fw / "wifi" / "C-4388__s-C1").mkdir(parents=True)
        (fw / "wifi" / "C-4388__s-C1" / "fw.trx").write_bytes(b"APPLE-WIFI-FIRMWARE")
        (fw / "tpmtfw-j613.bin").write_bytes(b"APPLE-TRACKPAD-FIRMWARE")
        (fw / "wifi-boot").write_text("")
        (fw / "wifi-net").write_text(json.dumps({"networks": [
            {"ssid": SSID, "password": PASSWORD}, {"ssid": SSID2, "password": PASSWORD2}]}))
        # a log that (wrongly) echoes the secrets must not carry them into the report
        (self.sb.repo / "hv.log").write_text(
            "dchid: bring-up done, keyboard ready\n"
            f"wlan: join \"{SSID}\" passphrase {PASSWORD}\nwlan: pmk {self.pmk}\n"
            f"wlan: join \"{SSID2}\" passphrase {PASSWORD2}\n")
        run = self.sb.repo / "runs" / "20261129-101010"
        run.mkdir()
        (run / "summary.txt").write_text(f"status: done\n{PASSWORD.upper()} {PASSWORD}\n")
        (run / "screen.png").write_bytes(b"\x89PNG fake")
        (run / "hv-tail.log").write_text(f"pmk {self.pmk.upper()}\n")
        (run / "secret-notes.txt").write_text("not on the list")
        (self.sb.repo / "runs" / ".last").write_text("runs/20261129-101010\n")

    def tearDown(self):
        self.sb.close()

    def collect(self):
        r = self.sb.run("collect")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        reports = list((self.sb.home / "Desktop").glob("j613-report-*.tar.gz"))
        self.assertEqual(len(reports), 1, r.stdout)
        with tarfile.open(reports[0]) as tar:
            return {m.name.split("/", 1)[1]: tar.extractfile(m).read()
                    for m in tar.getmembers() if m.isfile()}, r

    def test_report_has_the_run_and_no_firmware_or_wifi_secrets(self):
        files, r = self.collect()
        for want in ("hv.log", "input.txt", "status.txt", "doctor.txt", "repo.txt",
                     "run/summary.txt", "run/screen.png", "run/hv-tail.log", "run/FOLDER"):
            self.assertIn(want, files)
        self.assertNotIn("run/secret-notes.txt", files)
        self.assertIn(b"keyboard ready", files["hv.log"])
        self.assertIn(b"keyboard", files["input.txt"])
        for name, data in files.items():
            self.assertNotIn("firmware", name)
            self.assertNotIn("wifi-net", name)
            for secret in (PASSWORD, PASSWORD2, self.pmk, self.pmk.upper()):
                self.assertNotIn(secret.encode(), data, name)
            self.assertNotIn(b"APPLE-WIFI-FIRMWARE", data, name)
            self.assertNotIn(b"APPLE-TRACKPAD-FIRMWARE", data, name)
        self.assertIn(b"Wi-Fi nets : (set; names not included)", files["status.txt"])
        self.assertNotIn(SSID.encode(), files["status.txt"])
        self.assertNotIn(SSID2.encode(), files["status.txt"])
        self.assertIn(b"[wifi password removed]", files["hv.log"])
        self.assertNotIn(PASSWORD, r.stdout + r.stderr)

    def test_unreadable_wifi_net_still_cuts_the_password(self):
        (self.sb.repo / "firmware" / "wifi-net").write_text(
            json.dumps({"ssid": "x" * 40, "password": PASSWORD}))  # invalid SSID length
        files, _ = self.collect()
        for name, data in files.items():
            self.assertNotIn(PASSWORD.encode(), data, name)


if __name__ == "__main__":
    unittest.main()
