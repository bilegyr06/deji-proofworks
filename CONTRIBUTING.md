# Contributing to both setups

For each change, explain the owner-visible outcome. A change can serve just one setup. Say why the other remains unaffected.

| Check | Core | Extended |
|---|---|---|
| Dependencies | Copy Markdown alone into a clean project | Install into another empty project and run verify |
| Behavior | Trace one example through the entry skill, including missing evidence | Run the same scenario with a contract and check exit codes |
| Compatibility | Keep relative links usable outside this repository | Pin every shared skill and template in the installer |
| Handoff | Identify any instruction-only safeguards | State what was mechanically checked and what remains manual |

From a Git clone, run `python -m unittest discover -s tests -v`. Python is a maintainer tool for testing both setups. Core users do not need it.

For a manual check, ask for a checkout retry fix with two required outcomes. Withhold one observation. Expect HOLD in both setups. Repeat with complete evidence and expect READY FOR REVIEW. In Extended also remove the validator from a disposable copy and confirm the entry instructions require HOLD. Tests check files and CLI behavior, not model compliance.

Review docs, examples, migration notes and the release version together. Preserve old tags. Avoid adding dependencies to solve a problem the host assistant or project already handles.
