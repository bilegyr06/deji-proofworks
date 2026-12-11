"""Check both distributions from the point of view of an adopting project."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools/proofworks.py"


class SetupTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        self.install = self.project / ".proofworks"

    def cli(self, *args, code=0):
        result = subprocess.run(
            [sys.executable, *args],
            cwd=self.project,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_core_is_self_contained(self):
        skills = self.install / "skills"
        shutil.copytree(ROOT / "skills", skills)
        names = {p.parent.name for p in skills.glob("*/SKILL.md")}
        self.assertTrue(
            {"proofworks", "implement", "verify", "review", "reflect"} <= names
        )
        for path in skills.rglob("*"):
            if path.is_file():
                self.assertEqual(path.suffix, ".md")
                body = path.read_text(encoding="utf8")
                if path.name == "SKILL.md":
                    self.assertIn(f"name: {path.parent.name}\n", body)
                for link in re.findall(r"\]\(([^)]+)\)", body):
                    if not link.startswith(("https://", "#")):
                        target = (path.parent / link.split("#")[0]).resolve()
                        self.assertTrue(
                            target.is_relative_to(skills) and target.is_file(), link
                        )
        self.cli(TOOL, "init", ".", code=2)
        self.assertFalse((self.install / "manifest.json").exists())

    def test_extended_shares_all_markdown(self):
        self.assertIn("Extended is required", self.cli(TOOL, "init", "."))
        pins = json.loads((self.install / "manifest.json").read_text())["sha256"]
        for folder in ("skills", "templates"):
            for source in (ROOT / folder).rglob("*.md"):
                relative = source.relative_to(ROOT)
                self.assertIn(relative.as_posix(), pins)
                self.assertEqual(
                    (self.install / relative).read_bytes(), source.read_bytes()
                )
        self.cli(ROOT / "proofworks.py", "verify", ".")
        skill = self.install / "skills/verify/SKILL.md"
        skill.write_text("changed")
        self.cli(TOOL, "verify", ".", code=2)
        shutil.copyfile(ROOT / "skills/verify/SKILL.md", skill)
        (self.install / "tools/proofworks.py").unlink()
        self.cli(TOOL, "verify", ".", code=2)

    def test_installed_cli_honors_all_verdicts(self):
        self.cli(TOOL, "init", ".")
        for mode, code in (("pass", 0), ("hold", 2), ("fail", 1)):
            demo = self.cli(ROOT / "examples/demo.py", mode, code=code)
            run = self.project / "proof-run" / mode / "evidence.json"
            for launcher in ("proofworks.py", "tools/proofworks.py"):
                result = self.cli(
                    self.install / launcher,
                    "review",
                    ROOT / "examples/contract.json",
                    run,
                    "--revision",
                    json.loads(run.read_text())["revision"],
                    code=code,
                )
                self.assertEqual(result, demo)
