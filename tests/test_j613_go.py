"""`j613 help` (generated from the case statement of scripts/j613) and `j613 go` (the
pre-run checklist, scripts/j613-go.sh), plus the watcher's single-instance lock and the
host scripts' shared notion of "a build in ~/Downloads".

Runs in the DoctorSandbox of test_j613_doctor.py: a temporary git checkout with a bare
origin, a temporary HOME, stub pgrep/open/osascript, fake serial devices.
"""
import hashlib
import os
import re
import shutil
import signal
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

from test_j613_doctor import DoctorSandbox, git
from test_j613_host_scripts import ROOT, Sandbox, make_build, make_wifi_pack

J613 = ROOT / "scripts" / "j613"


def case_arms(text):
    """Top-level arms of the dispatch: [(labels, [#: doc lines above it])]."""
    body = text.split('case "${1:-help}" in\n', 1)[1].split("\nesac", 1)[0]
    arms, docs = [], []
    for line in body.splitlines():
        if line.startswith("    #: "):
            docs.append(line[7:])
            continue
        m = re.match(r"^    ([a-z*][a-z0-9|-]*)\)", line)
        if m:
            arms.append((m.group(1).split("|"), docs))
            docs = []
    return arms


class HelpTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def j613(self, script, *args):
        return subprocess.run(["sh", str(script), *args], capture_output=True, text=True,
                              timeout=30, stdin=subprocess.DEVNULL)

    def test_every_command_is_documented_on_its_arm(self):
        arms = case_arms(J613.read_text())
        self.assertGreater(len(arms), 20)
        for labels, docs in arms:
            if labels == ["*"]:
                self.assertEqual(docs, [], "the fallback arm is not a command")
                continue
            self.assertTrue(docs, f"add a '#:' line above the {labels} arm of scripts/j613")
            self.assertIn(docs[0].split()[0], labels, docs[0])

    def test_help_lists_every_arm_and_is_the_default(self):
        out = self.j613(J613, "help").stdout
        for labels, _ in case_arms(J613.read_text()):
            if labels != ["*"]:
                self.assertRegex(out, rf"(?m)^  j613 {re.escape(labels[0])}\b")
        self.assertEqual(self.j613(J613).stdout, out)
        self.assertIn("j613 go [N|file]", out)
        self.assertIn("j613 status", out)

    def test_an_undocumented_new_arm_is_still_listed(self):
        scripts = self.tmp / "scripts"
        scripts.mkdir()
        text = J613.read_text().replace("    help)  help ;;\n",
                                        "    help)  help ;;\n    newthing) echo new ;;\n")
        (scripts / "j613").write_text(text)
        out = self.j613(scripts / "j613", "help").stdout
        self.assertIn("j613 newthing  (no description yet)", out)

    def test_unknown_command_fails_with_the_list(self):
        r = self.j613(J613, "agian")
        self.assertEqual(r.returncode, 2)
        self.assertIn("unknown command 'agian'", r.stderr)
        self.assertIn("j613 again", r.stderr)


class GoSandbox(DoctorSandbox):
    def __init__(self):
        super().__init__()
        for rel in ("scripts/j613-go.sh", "scripts/j613-autorun.sh"):
            self.copy(rel)
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "go")
        git(self.repo, "push", "-q", "origin", "HEAD:main")
        self.watcher(True)

    def watcher(self, running, run_in_progress=False):
        """pgrep stub: a watcher (pid 4242) and/or a j613-run.sh."""
        f = self.bin / "pgrep"
        f.write_text("#!/bin/sh\n"
                     'case "$*" in\n'
                     f'  *autorun*) {"echo 4242; exit 0" if running else "exit 1"} ;;\n'
                     f'  *j613-run*) {"echo 4343; exit 0" if run_in_progress else "exit 1"} ;;\n'
                     "esac\nexit 1\n")
        f.chmod(0o755)

    def go(self, *args, answers="", **env):
        return subprocess.run(["sh", str(self.repo / "scripts" / "j613"), "go", *args],
                              cwd=self.repo, stdin=subprocess.DEVNULL, capture_output=True,
                              text=True, timeout=60,
                              env=dict(self.env, J613_GO_ANSWERS=answers, J613_GO_SETTLE="0",
                                       J613_GO_WAIT="3", **env))

    def install(self, path):
        (self.repo / "runs" / ".installed-tarball").write_text(
            hashlib.sha256(Path(path).read_bytes()).hexdigest() + "\n")

    def upstream_commit(self, name="new.txt"):
        other = self.tmp / ("other-" + name)
        git(self.tmp, "clone", "-q", str(self.origin), str(other))
        (other / name).write_text("x")
        git(other, "add", name)
        git(other, "commit", "-q", "-m", "upstream " + name)
        git(other, "push", "-q", "origin", "HEAD:main")

    def head(self):
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.repo, text=True,
                              capture_output=True).stdout.strip()

    def origin_head(self):
        return subprocess.run(["git", "rev-parse", "main"], cwd=self.origin, text=True,
                              capture_output=True).stdout.strip()


class GoTests(unittest.TestCase):
    def setUp(self):
        self.sb = GoSandbox()
        self.go_file = self.sb.repo / "runs" / ".go"

    def tearDown(self):
        self.sb.close()

    def test_new_build_is_left_to_the_watcher(self):
        self.sb.download("j613-54.tar.gz", make_build)
        r = self.sb.go()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("j613-54.tar.gz: checksums match", r.stdout)
        self.assertIn("next build : ", r.stdout)  # j613 status
        self.assertIn("installs and starts it by itself", r.stdout)
        self.assertFalse(self.go_file.exists())  # no second run on top
        self.assertIn("the Air is connected (2 USB serial devices)", r.stdout)

    def test_installed_build_is_rerun_once(self):
        b = self.sb.download("j613-54.tar.gz", make_build)
        self.sb.install(b)
        r = self.sb.go("54")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue(self.go_file.exists())
        self.assertIn("re-run requested", r.stdout)
        r = self.sb.go("54")
        self.assertIn("already requested", r.stdout)

    def test_older_build_asked_for_names_the_newer_file(self):
        old = self.sb.download("j613-54.tar.gz", make_build, age=600)
        new = self.sb.download("j613-wifi-55.tar.gz", make_build)
        r = self.sb.go("54", answers="n")
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn(f'mv "{new}" ~/Downloads/j613-old/', r.stdout)
        self.assertIn(f'touch "{old}"', r.stdout)
        self.assertTrue(new.exists())
        self.assertFalse(self.go_file.exists())
        r = self.sb.go("54", answers="y")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertGreater(old.stat().st_mtime, new.stat().st_mtime)
        self.assertTrue(new.exists())
        self.assertIn("next build : " + str(old), r.stdout)

    def test_build_name_with_a_prefix_matches(self):
        self.sb.download("j613-wifi-55.tar.gz", make_build)
        r = self.sb.go("55")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("j613-wifi-55.tar.gz: checksums match", r.stdout)

    def test_unknown_build_lists_what_is_there(self):
        self.sb.download("j613-54.tar.gz", make_build)
        r = self.sb.go("99")
        self.assertEqual(r.returncode, 1)
        self.assertIn("no build 99", r.stdout)
        self.assertIn("j613-54.tar.gz", r.stdout)

    def test_broken_build_is_not_queued(self):
        b = self.sb.download("j613-54.tar.gz", make_build, corrupt=True)
        r = self.sb.go()
        self.assertEqual(r.returncode, 1)
        self.assertIn(f'rm "{b}"', r.stdout)
        self.assertFalse(self.go_file.exists())

    def test_tarball_outside_downloads_is_copied_on_yes(self):
        self.sb.download("j613-54.tar.gz", make_build, age=600)
        elsewhere = self.sb.tmp / "stick dir"
        elsewhere.mkdir()
        make_build(elsewhere / "j613-56.tar.gz")
        r = self.sb.go(str(elsewhere / "j613-56.tar.gz"), answers="n")
        self.assertEqual(r.returncode, 1)
        self.assertIn("cp ", r.stdout)
        self.assertFalse((self.sb.home / "Downloads" / "j613-56.tar.gz").exists())
        r = self.sb.go(str(elsewhere / "j613-56.tar.gz"), answers="y")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertTrue((self.sb.home / "Downloads" / "j613-56.tar.gz").exists())
        self.assertIn("j613-56.tar.gz: checksums match", r.stdout)

    def test_pull_only_on_yes_and_fast_forward_only(self):
        self.sb.download("j613-54.tar.gz", make_build)
        self.sb.upstream_commit()
        before = self.sb.head()
        r = self.sb.go(answers="n")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("1 new commit(s) on origin", r.stdout)
        self.assertIn("not pulled", r.stdout)
        self.assertEqual(self.sb.head(), before)
        r = self.sb.go(answers="y")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(self.sb.head(), self.sb.origin_head())

    def test_diverged_checkout_is_never_pulled_or_reset(self):
        self.sb.download("j613-54.tar.gz", make_build)
        self.sb.upstream_commit()
        (self.sb.repo / "local.txt").write_text("mine")
        git(self.sb.repo, "add", "local.txt")
        git(self.sb.repo, "commit", "-q", "-m", "local")
        mine = self.sb.head()
        r = self.sb.go(answers="y,y,y")
        self.assertIn("diverged, not pulling", r.stdout)
        self.assertEqual(self.sb.head(), mine)
        self.assertTrue((self.sb.repo / "local.txt").exists())

    def test_no_watcher_and_no_terminal_queues_nothing(self):
        b = self.sb.download("j613-54.tar.gz", make_build)
        self.sb.install(b)
        self.sb.watcher(False)
        r = self.sb.go()
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("nothing queued", r.stdout)
        self.assertIn("j613 watch", r.stdout)
        self.assertFalse(self.go_file.exists())

    def test_watcher_is_started_in_a_terminal_window_on_yes(self):
        b = self.sb.download("j613-54.tar.gz", make_build)
        self.sb.install(b)
        self.sb.watcher(False)
        uname = self.sb.bin / "uname"
        uname.write_text("#!/bin/sh\necho Darwin\n")
        uname.chmod(0o755)
        # osascript: records what Terminal would run and starts a stand-in watcher
        fake = self.sb.tmp / "fake" / "j613-autorun.sh"
        fake.parent.mkdir()
        fake.write_text("sleep 30\n")
        osa = self.sb.bin / "osascript"
        osa.write_text("#!/bin/sh\n"
                       f'for a; do last=$a; done; printf "%s" "$last" > "{self.sb.tmp}/osa.txt"\n'
                       f'sh "{fake}" >/dev/null 2>&1 & echo $! > "{self.sb.repo}/runs/.watcher.pid"\n')
        osa.chmod(0o755)
        try:
            r = self.sb.go(answers="y")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("started in a new Terminal window", r.stdout)
            self.assertEqual((self.sb.tmp / "osa.txt").read_text(),
                             f"cd '{self.sb.repo}' && sh scripts/j613-autorun.sh")
            self.assertTrue(self.go_file.exists())
        finally:
            pid = (self.sb.repo / "runs" / ".watcher.pid").read_text().strip()
            os.kill(int(pid), signal.SIGTERM)

    def test_no_second_request_while_a_run_is_starting(self):
        b = self.sb.download("j613-54.tar.gz", make_build)
        self.sb.install(b)
        self.sb.watcher(True, run_in_progress=True)
        r = self.sb.go()
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("nothing queued", r.stdout)
        self.assertFalse(self.go_file.exists())


class NotABuildTests(unittest.TestCase):
    """A report (`j613 collect`) or the Air's probe tarball in ~/Downloads is not a build:
    the newest of them must not hide the real build from the watcher, j613-run.sh,
    `j613 status`, `j613 doctor` or `j613 go`."""

    FILTER = "grep -v -E '/j613-(wifi-fw-|(report|probe)-[0-9]{8}-[0-9]{6})'"

    def test_every_script_uses_the_same_filter(self):
        for rel in ("scripts/j613", "scripts/j613-autorun.sh", "scripts/j613-run.sh",
                    "scripts/j613-doctor.sh", "scripts/j613-go.sh"):
            text = (ROOT / rel).read_text()
            self.assertIn(self.FILTER, text, rel)
            for line in text.splitlines():
                if 'Downloads/j613-*.tar.gz' in line and "ls -t" in line:
                    self.assertIn(self.FILTER, line, f"{rel}: {line}")

    def test_status_and_go_skip_reports_and_probes(self):
        sb = GoSandbox()
        try:
            build = sb.download("j613-54.tar.gz", make_build, age=900)
            sb.download("j613-probe-20261201-101010.tar.gz", make_wifi_pack, age=600)
            sb.download("j613-report-20261201-111111.tar.gz", make_wifi_pack, age=300)
            sb.download("j613-wifi-fw-20261201-121212.tar.gz", make_wifi_pack)
            self.assertIn("next build : " + str(build), sb.run("status").stdout)
            r = sb.go()
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("j613-54.tar.gz: checksums match", r.stdout)
            r = sb.go(str(sb.home / "Downloads" / "j613-report-20261201-111111.tar.gz"),
                      answers="y")
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("not a build", r.stdout)
        finally:
            sb.close()


    def test_build_names_the_watcher_would_skip_are_refused(self):
        sb = Sandbox()
        try:
            sb.copy("scripts/j613-build-m1n1.sh")
            for name in ("wifi-fw-1", "report-20261201-101010", "a/b"):
                r = subprocess.run(["sh", str(sb.repo / "scripts" / "j613-build-m1n1.sh"), name],
                                   cwd=sb.repo, env=sb.env, capture_output=True, text=True,
                                   timeout=30)
                self.assertEqual(r.returncode, 1, name)
                self.assertIn("pick another build name", r.stderr)
            r = subprocess.run(["sh", str(sb.repo / "scripts" / "j613-build-m1n1.sh"), "55"],
                               cwd=sb.repo, env=sb.env, capture_output=True, text=True,
                               timeout=30)
            self.assertIn("no installed build", r.stderr)  # 55 passes the name check
        finally:
            sb.close()


class WatcherLockTests(unittest.TestCase):
    def setUp(self):
        self.sb = Sandbox()
        self.sb.copy("scripts/j613-autorun.sh")
        run = self.sb.repo / "scripts" / "j613-run.sh"
        run.write_text(f'#!/bin/sh\necho "$1" >> "{self.sb.repo}/calls.txt"\nexit 1\n')
        run.chmod(0o755)
        self.procs = []

    def tearDown(self):
        for p in self.procs:
            try:
                os.killpg(p.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            p.communicate(timeout=10)
        self.sb.close()

    def start(self):
        p = subprocess.Popen(["bash", str(self.sb.repo / "scripts" / "j613-autorun.sh")],
                             cwd=self.sb.repo, env=self.sb.env, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, start_new_session=True)
        self.procs.append(p)
        return p

    def test_second_watcher_refuses_and_the_first_cleans_up(self):
        first = self.start()
        lock = self.sb.repo / "runs" / ".watcher.pid"
        for _ in range(50):
            if lock.exists():
                break
            time.sleep(0.05)
        self.assertEqual(lock.read_text().strip(), str(first.pid))
        second = self.start()
        out = second.communicate(timeout=10)[0]
        self.assertEqual(second.returncode, 1, out)
        self.assertIn("another watcher is already running", out)
        self.assertEqual(lock.read_text().strip(), str(first.pid))
        os.killpg(first.pid, signal.SIGTERM)
        first.communicate(timeout=10)
        self.assertFalse(lock.exists())

    def test_stale_lock_is_taken_over(self):
        lock = self.sb.repo / "runs" / ".watcher.pid"
        dead = subprocess.Popen(["true"])
        dead.wait()
        lock.write_text(f"{dead.pid}\n")
        p = self.start()
        time.sleep(1.0)
        self.assertIsNone(p.poll())
        self.assertEqual(lock.read_text().strip(), str(p.pid))

    def test_rerun_request_waits_for_a_tarball_that_is_still_growing(self):
        self.sb.env["J613_TEST_SETTLE"] = "0.3"
        part = self.sb.home / "Downloads" / "j613-57.tar.gz"
        make_build(self.sb.tmp / "full.tar.gz")
        data = (self.sb.tmp / "full.tar.gz").read_bytes()
        part.write_bytes(data[:10])
        (self.sb.repo / "runs" / ".go").write_text("")
        self.start()
        calls = self.sb.repo / "calls.txt"
        step, written = max(1, len(data) // 15), 10
        while written < len(data):  # a slow download: ~2 s
            time.sleep(0.12)
            self.assertFalse(calls.exists(), "j613-run.sh started on a half-written tarball")
            with open(part, "ab") as f:
                f.write(data[written:written + step])
            written += step
        self.assertTrue((self.sb.repo / "runs" / ".go").exists(), "the re-run request was lost")
        for _ in range(50):  # complete now: the watcher takes it
            if calls.exists():
                break
            time.sleep(0.1)
        self.assertEqual(calls.read_text().split(), [str(part)])

class HelperFixTests(unittest.TestCase):
    """Small `j613` helper fixes: setup for a bash login shell, the shell-history note."""

    def setUp(self):
        self.sb = Sandbox()
        self.sb.copy("scripts/j613")
        (self.sb.repo / "tools" / "j613").mkdir(parents=True)
        shutil.copy2(ROOT / "tools" / "j613" / "wifi_net.py", self.sb.repo / "tools" / "j613")

    def tearDown(self):
        self.sb.close()

    def j613(self, *args, **env):
        return subprocess.run(["sh", str(self.sb.repo / "scripts" / "j613"), *args],
                              cwd=self.sb.repo, env=dict(self.sb.env, **env),
                              capture_output=True, text=True, timeout=30,
                              stdin=subprocess.DEVNULL)

    def test_setup_writes_the_login_shells_own_file(self):
        r = self.j613("setup", SHELL="/bin/bash")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('$HOME/bin', (self.sb.home / ".bash_profile").read_text())
        self.assertFalse((self.sb.home / ".zshrc").exists())
        self.assertTrue((self.sb.home / "bin" / "j613").is_symlink())
        self.j613("setup", SHELL="/bin/zsh")
        self.j613("setup", SHELL="/bin/zsh")
        self.assertEqual((self.sb.home / ".zshrc").read_text().count("HOME/bin"), 1)

    def test_password_on_the_command_line_gets_the_history_note(self):
        (self.sb.repo / "firmware" / "wifi").mkdir(parents=True)
        r = self.j613("wifi", "Home Net", "correct horse battery")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("stays in the shell history", r.stdout)
        self.assertNotIn("correct horse", r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
