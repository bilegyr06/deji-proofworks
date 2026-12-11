# Proofworks Extended

Requires Python 3.10+ and Git for revision checks. No third-party Python packages. Run installation and verification commands from a trusted framework clone.

## 1 · Install from a trusted checkout

Run `python tools/proofworks.py init ../my-app` from the cloned framework. It creates a private-to-the-project copy of the skill, role templates, CLI and a hash manifest. Commit the folder to share it with teammates. Include this instruction in the project's AGENTS.md or equivalent.

> Use .proofworks/skills/proofworks/SKILL.md for feature work. Proofworks Extended is required. Recover scope, decisions and status from the existing project documents.

Point agents at those documents by name. If your tool supports custom roles, merge the templates from `.proofworks/.codex/agents/` into its role directory after reviewing conflicts. Otherwise use them as assignment briefs. Installation does not launch agents or activate permissions.

Run `python tools/proofworks.py verify ../my-app` from the same trusted framework version to detect drift. For upgrades, install a new copy in a temporary directory, compare the folders and reconcile local changes in a branch. Retain the previous version for rollback.

## Switching setups

- **Core or v0.3.0 to Extended** — In a branch, install into an empty staging project. Verify it against the trusted checkout. Compare its .proofworks folder with the existing installation. Preserve local customizations separately, replace the installed framework with the staged copy and update the project instruction above. Verify again before merging. The installer refuses to overwrite existing folders.
- **Extended to Core** — Only on an explicit decision, replace the installation with the skills, templates and license from the same version. Remove the Extended requirement and any validator jobs deliberately, then update the project instruction to point at .proofworks/skills/proofworks/SKILL.md. Removing a broken validator alone leaves Extended required.
- **Stay on the original version** — Use the v0.3.0 tag and its original instructions. The root proofworks.py command remains available in v0.4.0 as a compatibility launcher.

## Extended handoff

Read the installed manifest. Confirm the CLI is present and compare installed files with the trusted release using verify when available. Report any mismatch or missing prerequisite as HOLD. If the source checkout is unavailable, explicitly disclose that independent installation verification was skipped. Never claim a locally edited manifest authenticates the installation. Run review for every feature handoff and honor its verdict. The agent must still check the underlying observations.

## 2 · Agree on the outcome

Write a contract like examples/contract.json in the framework clone. Give each promise a unique ID with letters, digits, underscores or hyphens. Specify the observation you expect and exactly where it must happen. For example, use separate rows for simulated delivery and a real Android notification. Protect the approved file against silent edits. Hash the exact bytes, including line endings.

## 3 · Collect observations

Run checks against a clean, isolated checkout. Write an evidence.json file beside the captured artifacts. The example below shows the shape of one result. Replace placeholders with actual values. Use one result per criterion.

```json
{
  "revision": "<full Git commit ID>",
  "contract_sha256": "<lowercase SHA-256 of approved contract>",
  "results": [
    {
      "id": "retry",
      "environment": "SQLite",
      "status": "pass",
      "observed": "Two attempts produced one receipt",
      "artifact": "retry.json",
      "sha256": "<lowercase SHA-256 of retry.json>"
    }
  ]
}
```

Use pass, fail or skip. Use plain text on a single line for observations. A pass requires a nonempty local artifact. Use synthetic data and redact secrets before hashing files. If a test crashes, preserve the failure and its logs. Never mark a skipped test as passed. Keep the original test exit status in CI.

## 4 · Generate the owner report

From the target repository, with evidence in proof-run and an approved contract in docs, run the following in a POSIX shell.

```sh
python .proofworks/proofworks.py review docs/contract.json proof-run/evidence.json \
  --revision "$(git rev-parse HEAD)" > proof-run/review.md
```

For CI, use a separately trusted verifier and contract, supply the expected commit from the job, and retain the report and sanitized artifacts even when the job fails. The verifier reads local files. Only run it on a dedicated evidence directory in an isolated environment. Read untrusted report content as text before posting it elsewhere.

| Exit | Decision | Next action |
|---|---|---|
| 0 | READY FOR REVIEW | Inspect evidence, obtain independent review and ask the owner. |
| 1 | FAIL | Reproduce the failure, fix it and rerun checks. |
| 2 | HOLD | Resolve missing, stale or malformed evidence. |

Invalid inputs can halt validation before the full table is available. A declared failure takes precedence over incomplete rows in a valid table. Matching hashes establish byte equality only. The CLI cannot authenticate the producer, enforce branch rules, verify that a screenshot depicts the requested behavior or grant release approval.

## 5 · Challenge the result

Ask a reviewer to find one counterexample outside the worker's tests. For checkout, try two simultaneous requests. The demo only covers sequential retries. Record outstanding risks, recovery steps and a link to each artifact beside the review. Rerun after material changes. Never let an agent approve its own work.

Run the framework's tests from a Git clone with `python -m unittest discover -s tests -v`.
