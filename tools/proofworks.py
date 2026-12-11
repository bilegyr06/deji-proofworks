"""Deji's Proofworks. Validate evidence without executing project commands."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = "skills/proofworks/SKILL.md"
FILES = [
    SKILL,
    "skills/proofworks/milestones.md",
    "skills/implement/SKILL.md",
    "skills/verify/SKILL.md",
    "skills/review/SKILL.md",
    "skills/reflect/SKILL.md",
    "templates/feature-brief.md",
    "templates/verification.md",
    "templates/proof-report.md",
    "docs/extended.md",
    "LICENSE",
    "tools/proofworks.py",
    ".codex/agents/implementation-worker.toml",
    ".codex/agents/independent-reviewer.toml",
    "proofworks.py",
]
VERSION = "0.4.0"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def install(target, check=False):
    folder = target.resolve() / ".proofworks"
    pins = {name: digest(ROOT / name) for name in FILES}
    manifest = {"version": VERSION, "sha256": pins}
    if check:
        require(
            load(folder / "manifest.json") == manifest, "Manifest differs from source"
        )
        for name, expected in pins.items():
            require(digest(folder / name) == expected, f"Changed file {name}")
        print("All installed files match this checkout.")
        return
    folder.mkdir(exist_ok=False)
    for name in FILES:
        dest = folder / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((ROOT / name).read_bytes())
    (folder / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf8"
    )
    print(f"Installed {VERSION}. Add the following line to your project instructions.")
    print(f"Use .proofworks/{SKILL} for feature work. Proofworks Extended is required.")


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON field {key}")
        result[key] = value
    return result


def load(path):
    data = json.loads(path.read_text(encoding="utf8"), object_pairs_hook=unique)
    require(isinstance(data, dict), "Expected a JSON object")
    return data


def index(rows):
    require(isinstance(rows, list), "Expected a list")
    items = {}
    for row in rows:
        require(isinstance(row, dict), "Expected a record")
        key = row["id"]
        require(
            isinstance(key, str) and re.fullmatch(r"[A-Za-z0-9_-]+", key), "Invalid ID"
        )
        require(key not in items, f"Duplicate ID {key}")
        items[key] = row
    return items


def line(value):
    require(
        isinstance(value, str) and value.strip() and value.isprintable(),
        "Expected one line",
    )
    return value.replace("|", " / ").replace("<", "&lt;")


def review(contract, evidence, revision):
    require(
        re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", revision), "Supply the full Git SHA"
    )
    spec, run = load(contract), load(evidence)
    goals = index(spec["criteria"])
    results = index(run["results"])
    require(
        goals and results.keys() <= goals.keys(), "Empty scope or unknown result ID"
    )
    require(run["revision"] == revision, "Evidence belongs to another revision")
    require(run["contract_sha256"] == digest(contract), "Contract changed")
    base = evidence.resolve().parent
    rows, states = [], set()
    for key, goal in goals.items():
        kind = line(goal["environment"])
        result = results.get(key)
        status, detail = "HOLD", "No result"
        if result:
            detail = line(result["observed"])
            if result["status"] == "fail":
                status = "FAIL"
            elif result["status"] != "pass":
                detail = "Incomplete check · " + detail
            elif result["environment"] != kind:
                detail = "Wrong environment · " + detail
            else:
                name = line(result["artifact"])
                path = (base / name).resolve()
                require(
                    not Path(name).is_absolute() and path.is_relative_to(base),
                    "Artifact must stay inside the evidence directory",
                )
                if (
                    path.is_file()
                    and path.stat().st_size
                    and digest(path) == result["sha256"]
                ):
                    status = "PASS"
                    detail += f" ({name})"
                else:
                    detail = "Missing, empty or changed artifact"
        states.add(status)
        rows.append(
            f"| {key} | {line(goal['expect'])} | {kind} | {status} | {detail} |"
        )
    verdict = (
        "FAIL"
        if "FAIL" in states
        else "HOLD"
        if "HOLD" in states
        else "READY FOR REVIEW"
    )
    print(f"# {verdict} · {line(spec['feature'])}\n\nCandidate `{revision}`\n")
    print("| ID | Expected | Environment | Result | Observed |\n|---|---|---|---|---|")
    print(*rows, sep="\n")
    print("\nIndependent review and owner acceptance remain separate.")
    return {"FAIL": 1, "HOLD": 2, "READY FOR REVIEW": 0}[verdict]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("init", "verify"):
        commands.add_parser(action).add_argument("project", type=Path)
    report = commands.add_parser("review")
    report.add_argument("contract", type=Path)
    report.add_argument("evidence", type=Path)
    report.add_argument("--revision", required=True)
    args = parser.parse_args()
    try:
        if args.action == "review":
            return review(args.contract, args.evidence, args.revision)
        install(args.project, args.action == "verify")
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
        print(f"# HOLD · {error}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
