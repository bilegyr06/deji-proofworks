import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ProofTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)

    def cli(self, *args, code=0):
        p = subprocess.run(
            [sys.executable, *args],
            cwd=self.base,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(p.returncode, code, p.stdout + p.stderr)
        return p.stdout

    def test_install(self):
        tool = ROOT / "proofworks.py"
        self.cli(tool, "init", ".")
        self.cli(tool, "verify", ".")
        self.cli(tool, "init", ".", code=2)
        (self.base / ".proofworks/proofworks.py").write_text("changed")
        self.cli(tool, "verify", ".", code=2)

    def test_demo(self):
        for mode, code, label in [
            ("pass", 0, "READY FOR REVIEW"),
            ("fail", 1, "FAIL"),
            ("hold", 2, "HOLD"),
        ]:
            self.assertIn(label, self.cli(ROOT / "examples/demo.py", mode, code=code))

    def test_incomplete_evidence(self):
        self.cli(ROOT / "examples/demo.py")
        folder = self.base / "proof-run/pass"
        path = folder / "evidence.json"
        data = path.read_text()
        args = [
            ROOT / "proofworks.py",
            "review",
            ROOT / "examples/contract.json",
            path,
            "--revision",
            json.loads(data)["revision"],
        ]
        for change in [
            {"status": "skip"},
            {"environment": "mock"},
            {"artifact": "../outside"},
            {"artifact": "missing"},
            {"id": "distinct"},
            {"id": "unknown"},
        ]:
            with self.subTest(change=change):
                run = json.loads(data)
                run["results"][0].update(change)
                path.write_text(json.dumps(run))
                self.cli(*args, code=2)
        for field in ("revision", "contract_sha256"):
            run = json.loads(data)
            run[field] = "0" * 40
            path.write_text(json.dumps(run))
            self.cli(*args, code=2)
        path.write_text(data)
        (folder / "retry.json").write_text("changed")
        self.cli(*args, code=2)

    def test_empty_artifact(self):
        self.cli(ROOT / "examples/demo.py")
        folder = self.base / "proof-run/pass"
        path = folder / "evidence.json"
        run = json.loads(path.read_text())
        (folder / "retry.json").write_bytes(b"")
        run["results"][0]["sha256"] = hashlib.sha256(b"").hexdigest()
        path.write_text(json.dumps(run))
        self.cli(
            ROOT / "proofworks.py",
            "review",
            ROOT / "examples/contract.json",
            path,
            "--revision",
            run["revision"],
            code=2,
        )
