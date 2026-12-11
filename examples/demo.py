"""Run a tiny checkout experiment with no network or real payment data."""

import argparse
import hashlib
import json
import sqlite3
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
contract = root / "examples/contract.json"
parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=["pass", "fail", "hold"], nargs="?", default="pass")
mode = parser.parse_args().mode
out = Path("proof-run") / mode
out.mkdir(parents=True, exist_ok=True)
revision = subprocess.check_output(
    ["git", "rev-parse", "HEAD"], cwd=root, text=True
).strip()
db = sqlite3.connect(":memory:")
constraint = "" if mode == "fail" else "UNIQUE"
db.execute(f"CREATE TABLE receipts (purchase TEXT {constraint})")
results = []
for name, keys, expected in [("retry", ["A", "A"], 1), ("distinct", ["A", "B"], 2)]:
    if mode == "hold" and name == "distinct":
        break
    db.execute("DELETE FROM receipts")
    for key in keys:
        db.execute("INSERT OR IGNORE INTO receipts VALUES (?)", (key,))
    rows = db.execute("SELECT purchase FROM receipts").fetchall()
    artifact = out / f"{name}.json"
    artifact.write_text(
        json.dumps({"attempts": keys, "receipts": rows}), encoding="utf8"
    )
    results.append(
        {
            "id": name,
            "environment": "SQLite",
            "observed": f"{len(rows)} receipt{'s' if len(rows) != 1 else ''}",
            "status": "pass" if len(rows) == expected else "fail",
            "artifact": artifact.name,
            "sha256": hashlib.sha256(artifact.read_bytes()).hexdigest(),
        }
    )
run = {
    "revision": revision,
    "contract_sha256": hashlib.sha256(contract.read_bytes()).hexdigest(),
    "results": results,
}
evidence = out / "evidence.json"
evidence.write_text(json.dumps(run, indent=2), encoding="utf8")
report = subprocess.run(
    [
        sys.executable,
        str(root / "proofworks.py"),
        "review",
        str(contract),
        str(evidence),
        "--revision",
        revision,
    ],
    check=False,
    capture_output=True,
    text=True,
)
print(report.stdout, end="")
print(report.stderr, end="", file=sys.stderr)
(out / "review.md").write_text(report.stdout, encoding="utf8")
sys.exit(report.returncode)
