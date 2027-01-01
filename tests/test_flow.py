"""Black-box scenarios. All mutations stay in disposable local fixtures."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "team.py"
DEV = "--role developer --owner dev-7"
TEST = "--role tester --owner qa-2"
REVIEW = "--role reviewer --owner rev-5"
APP = "--approval DEC-001"


class Flow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="v3 tests ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.base = self.root / ".ai-team"
        self.script = SCRIPT

    def run_cmd(self, args):
        return subprocess.run(args, cwd=self.root, capture_output=True, encoding="utf-8",
                              errors="replace", timeout=40)

    def cli(self, line, ok=True):
        p = self.run_cmd([sys.executable, "-B", str(self.script), *line.split()])
        self.assertEqual(p.returncode == 0, ok, (line, p.stdout, p.stderr))
        if not ok:
            self.assertIn("STOP:", p.stderr)
        return p.stdout.strip()

    def git(self, *args):
        p = self.run_cmd(["git", *args])
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def write(self, name, data="evidence"):
        path = self.base / name
        path.write_text(data, encoding="utf-8")
        return path

    def new(self, task="TASK-001"):
        self.write(f"tasks/{task}.md", "# " + task)
        self.cli("new " + task)

    def prepare(self):
        self.cli("init")
        self.new()
        self.write("approvals/DEC-001.md", "# DEC-001\n- status: APPROVED\n"
                   "- tasks: TASK-001,TASK-002\n- scope: page.py\n- source: fixture\n\n---\n")

    def test_direct_and_parallel(self):
        self.prepare()
        self.new("TASK-002")
        self.cli(f"claim TASK-001 {DEV} --rev 0", False)
        self.cli(f"claim TASK-001 {DEV} --rev 0 {APP}")
        self.cli(f"claim TASK-002 {TEST} --rev 0", False)
        (self.root / "page.py").write_text("page = 2")
        self.cli(f"resume TASK-001 {DEV} --rev 1", False)
        self.cli(f"checkpoint TASK-001 {DEV} --rev 1 --reconciled")
        self.cli(f"resume TASK-001 {DEV} --rev 2")
        self.cli(f"resume TASK-001 {DEV.replace('dev-7','dev-8')} --rev 2", False)
        done = f"finish TASK-001 {DEV} --rev 2 --report development/d.md"
        self.cli(done, False)
        self.write("development/d.md")
        self.cli(done)
        self.cli(f"claim TASK-001 {TEST} --rev 3")
        self.cli(f"claim TASK-001 {REVIEW} --rev 3", False)
        self.cli(f"claim TASK-001 {REVIEW} --rev 4")
        self.cli(f"claim TASK-002 {DEV} --rev 0 {APP}", False)
        self.write("reviews/r.md")
        self.write("testing/t.md")
        self.cli(f"finish TASK-001 {REVIEW} --rev 5 --report reviews/r.md")
        self.assertIn("tester=qa-2", self.cli("check"))
        self.cli(f"claim TASK-002 {DEV} --rev 0 {APP}", False)
        self.cli(f"finish TASK-001 {TEST} --rev 6 --report testing/t.md")
        self.cli(f"claim TASK-002 {DEV} --rev 0 {APP}")

    def test_conflicting_claims(self):
        self.prepare()
        self.new("TASK-002")
        def claim(n):
            line = f"claim TASK-00{n} {DEV} --rev 0 {APP}"
            return self.run_cmd([sys.executable, "-B", str(self.script), *line.split()])
        with ThreadPoolExecutor(2) as pool:
            outcomes = list(pool.map(claim, [1, 2]))
        self.assertEqual(sum(p.returncode == 0 for p in outcomes), 1, outcomes)
        self.assertEqual(self.cli("check").count("developer=dev-7"), 1)

    def test_revoke_and_cancel(self):
        self.prepare()
        self.cli(f"claim TASK-001 {DEV} --rev 0 {APP}")
        self.write("approvals/DEC-001.md", "# DEC-001\n- status: REVOKED\n\n---\n")
        self.cli(f"resume TASK-001 {DEV} --rev 1", False)
        self.cli(f"cancel TASK-001 {DEV} --rev 1", False)
        self.cli(f"cancel TASK-001 {DEV} --rev 1 --stopped")
        self.cli(f"claim TASK-001 {TEST} --rev 2", False)

    def test_stale_evidence(self):
        self.prepare()
        self.cli(f"claim TASK-001 {TEST} --rev 0")
        self.write("testing/t.md")
        (self.root / "change").write_text("new")
        self.cli(f"finish TASK-001 {TEST} --rev 1 --report testing/t.md", False)
        self.cli(f"claim TASK-001 {REVIEW} --rev 1", False)
        self.assertIn("tester=qa-2", self.cli("check"))

    def test_legacy(self):
        self.base.mkdir()
        old = [self.write(f"{name}.md", "old READY " + name)
               for name in ("HANDOFF", "PROJECT_STATUS", "DECISIONS")]
        self.cli("init", False)
        self.cli("init --adopt")
        self.cli("init")
        self.assertTrue(all(p.read_text() == "old READY " + p.stem for p in old))
        self.new()
        self.cli(f"claim TASK-001 {DEV} --rev 0 {APP}", False)
        self.cli("new TASK-001", False)

    def test_interrupted_initialization(self):
        self.base.mkdir()
        self.write(".init-v3")
        old = self.write("README.md", "local")
        self.cli("init")
        self.assertEqual(old.read_text(), "local")
        self.assertTrue((self.base / "SCHEMA-3.md").exists())

    def test_invalid_state(self):
        self.prepare()
        self.cli("new ../BAD", False)
        self.write("state/TASK-001.md", "# TASK-001\n- revision: 1\n---\n")
        self.cli("check", False)

    def test_git_unborn_and_staging(self):
        self.git("init", "-q")
        before = self.cli("snapshot")
        self.prepare()
        self.assertEqual(before, self.cli("snapshot"))
        src = self.root / "A 文件"
        src.write_text("a")
        new = self.cli("snapshot")
        self.git("add", "--", src.name)
        staged = self.cli("snapshot")
        idx = self.git("ls-files", "-s")
        src.write_text("a2")
        unstaged = self.cli("snapshot")
        src.unlink()
        removed = self.cli("snapshot")
        self.assertEqual(len({before, new, staged, unstaged, removed}), 5)
        src.write_text("a")
        (self.root / "B").write_text("untracked")
        self.cli(f"claim TASK-001 {REVIEW} --rev 0")
        self.assertEqual(self.git("ls-files", "-s"), idx)

    def test_git_head(self):
        if not (ROOT / ".git").exists():
            self.skipTest("no local source Git history")
        self.git("clone", "--quiet", "--local", "--no-hardlinks", str(ROOT), ".")
        initial = self.cli("snapshot")
        (self.root / "README.md").write_text("different")
        self.assertNotEqual(initial, self.cli("snapshot"))
        self.assertEqual(self.git("diff", "--cached"), "")

    def test_lock(self):
        self.prepare()
        sys.path.insert(0, str(ROOT / "scripts"))
        try:
            from team import locked
            with locked(self.base):
                self.cli(f"claim TASK-001 {DEV} --rev 0 {APP}", False)
        finally:
            sys.path.pop(0)
        self.cli(f"claim TASK-001 {DEV} --rev 0 {APP}")

    def test_link(self):
        try:
            (self.root / ".ai-team").symlink_to(self.root, target_is_directory=True)
        except OSError:
            if os.name != "nt":
                self.skipTest("symlinks unavailable")
            target = self.root / "other"
            target.mkdir()
            p = self.run_cmd(["powershell", "-NoProfile", "-Command",
                              "New-Item -ItemType Junction -Path .ai-team -Target (Resolve-Path other)"])
            self.assertEqual(p.returncode, 0, p.stderr)
        self.cli("init", False)
        self.assertFalse((self.root / "SCHEMA-3.md").exists())

    def install(self, shell):
        dest = self.root / "skills here"
        if shell == "bash":
            bash = Path(shutil.which("git")).parents[1] / "bin/bash.exe" if os.name == "nt" else shutil.which("bash")
            if not bash or not Path(bash).exists():
                self.skipTest("no Bash")
            command = [str(bash), (ROOT / "scripts/install.sh").as_posix(), "--target", "skills here"]
            force = "--force"
        else:
            if not shutil.which(shell):
                self.skipTest("no " + shell)
            command = [shell, "-NoProfile", "-ExecutionPolicy", "RemoteSigned", "-File",
                       str(ROOT / "scripts/install.ps1"),
                       "-Target", str(dest)]
            force = "-Force"
        for extra in ([], [], [force]):
            p = self.run_cmd(command + extra)
            self.assertEqual(p.returncode, 0, (p.stdout, p.stderr))
            if not (dest / "tester/local.txt").exists():
                (dest / "tester/local.txt").write_text("keep")
                (dest / "tester/SKILL.md").write_text("local")
            elif not extra:
                self.assertEqual((dest / "tester/SKILL.md").read_text(), "local")
        self.assertEqual((dest / "tester/local.txt").read_text(), "keep")
        self.assertEqual(len(list(dest.glob("*/SKILL.md"))), 4)
        for directory in dest.iterdir():
            self.assertEqual((directory / "SKILL.md").read_bytes(),
                             (ROOT / "skills" / directory.name / "SKILL.md").read_bytes())
            self.assertTrue((directory / "references/PROTOCOL.md").is_file())
            self.script = directory / "scripts/team.py"
            self.cli("init")
        self.new()

    def test_bash(self):
        self.install("bash")

    def test_powershell(self):
        self.install("powershell")

    def test_pwsh(self):
        self.install("pwsh")

    def test_batch_pin_and_new_version(self):
        self.prepare()
        self.new("TASK-BATCH-01")
        v = self.cli("snapshot")
        self.cli("pin TASK-BATCH-01 --rev 0 --expected " + v)
        self.cli("pin TASK-BATCH-01 --rev 1", False)
        (self.root / "page.py").write_text("new revision")
        self.cli(f"claim TASK-BATCH-01 {TEST} --rev 1", False)
        self.cli(f"claim TASK-001 {DEV} --rev 0 {APP} --expected {v}", False)
        self.new("TASK-BATCH-01-V2")
        self.cli(f"claim TASK-BATCH-01-V2 {TEST} --rev 0")

    def test_git_ignored_reports_and_drift(self):
        self.git("init", "-q")
        self.prepare()
        self.git("add", "--", ".ai-team/DECISIONS.md")
        first = self.cli("snapshot")
        self.write("DECISIONS.md", "updated")
        self.git("add", "--", ".ai-team/DECISIONS.md")
        self.assertEqual(self.cli("snapshot"), first)
        self.cli(f"claim TASK-001 {REVIEW} --rev 0")
        self.write("reviews/r.md")
        (self.root / "source.txt").write_text("manual edit")
        self.cli(f"finish TASK-001 {REVIEW} --rev 1 --report reviews/r.md", False)

    def test_report_and_approval_scope(self):
        self.prepare()
        self.new("TASK-003")
        self.cli(f"claim TASK-003 {DEV} --rev 0 {APP}", False)
        self.cli(f"claim TASK-001 {DEV} --rev 0 {APP}")
        self.write("reviews/r.md")
        self.cli(f"finish TASK-001 {DEV} --rev 1 --report reviews/r.md", False)
        self.cli(f"finish TASK-001 {DEV} --rev 1 --report development/../README.md", False)
        self.cli(f"checkpoint TASK-001 {DEV} --rev 1", False)
        self.assertIn("r1", self.cli("check"))
