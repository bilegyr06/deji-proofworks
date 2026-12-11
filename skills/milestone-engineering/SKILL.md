---
name: milestone-engineering
description: Coordinate substantive repository engineering through approved milestones using repository-first recovery, selective delegation, authority gates, independent verification, and owner review packages. Use when starting, continuing, implementing, reviewing, or closing work in a project that explicitly adopts this environment; it does not override project instructions or grant additional authority.
---

# Milestone Engineering

## Authority and precedence

Apply this workflow automatically when the repository's persistent instructions adopt it. Do not require the owner to invoke the skill by name.

Use this precedence order:

1. The owner's current explicit instructions and approvals.
2. Project-specific scope, instructions, decisions, privacy rules, and playbooks.
3. The approved milestone and its recorded state.
4. This reusable workflow.

This skill grants no permission by itself. Surface conflicts instead of silently choosing a direction.

## Recover before acting

For substantive work in a fresh session:

1. Read the project instructions and the installed .proofworks/manifest.json.
2. Read the existing scope, status, and decision documents identified by the project instructions, if present. Read architecture or playbooks only when relevant.
3. Inspect Git status, current branch, recent history, and relevant implementation/tests.
4. Identify the accepted baseline, active approved milestone, current working state, and next owner gate.
5. When the canonical environment checkout is available, run python proofworks.py verify PROJECT from that checkout. Treat a version, revision, or artifact mismatch as a blocker to mutating work until reconciled.

Use summaries and targeted searches before loading large documents. The repository, not conversation history, is authoritative. If no implementation milestone is approved or the recorded authority is materially ambiguous, remain read-only and ask for direction.

## Work within the milestone

The lead agent is the owner's primary engineering contact and owns synthesis, repository state, and the final recommendation.

Within an approved milestone, proceed autonomously on routine investigation, implementation, focused refactoring, tests, documentation, and small local commits when project instructions allow them. Use an isolated development branch where required. Preserve unrelated changes.

Stop for explicit owner approval before:

- expanding product scope or making a consequential architectural choice;
- adding a significant dependency or breaking a public contract;
- finalising or accepting a milestone;
- integrating into an accepted baseline branch, rebasing or rewriting shared history, or pushing remotely;
- starting the next milestone; or
- taking destructive or otherwise irreversible action.

Project rules may impose stricter gates.

## Delegate selectively

Use specialist agents only when bounded independent work materially improves quality or elapsed time. Give each agent the minimum relevant context, a concrete deliverable, and explicit read/write boundaries. Prefer parallel lenses such as specification, correctness, privacy, or verification over duplicated general reviews.

Do not delegate trivial work, owner decisions, or repository-state synthesis. Avoid sending full history when a narrow evidence packet is sufficient. The lead reconciles conflicts against repository evidence and remains accountable for the result.

The lead makes the delegation decision without requiring the owner to assign agents. First identify which tasks are independent, which need a specialist lens, and whether the expected benefit exceeds setup and synthesis cost. Use native Codex subagents and optional project-scoped specialist roles when available; a single lead is valid for simple or tightly coupled work.

For each assignment, specify the outcome, relevant files or evidence, read/write permission, branch or worktree, completion check, and required handover. One agent owns a writable file at a time. Parallel readers may inspect shared files; parallel writers use disjoint paths or independent worktrees. The lead checks Git state before integrating another agent's changes and owns any shared status or decision record. Do not assume a role's read-only instruction is a filesystem permission boundary.

On handover, require a concise result: changed files or findings, exact verification performed, unresolved risks, and the next safe action. Compare specialist claims with the diff and tests, resolve disagreements, and incorporate approved changes into the milestone branch. Local integration of bounded agent work within that branch is routine; the owner gate still applies to the accepted baseline branch.

After a failed test or review finding, the lead diagnoses and assigns or applies a focused correction, reruns the relevant check, and repeats until the acceptance evidence holds or a genuine blocker or authority decision appears. Ordinary defects do not require an owner prompt.

## Preserve continuity with low overhead

Reuse the project's existing authoritative scope, status, decision, architecture, and playbook documents. Do not create a second task tracker, session transcript, or duplicate roadmap merely to satisfy this workflow.

Record only meaningful state changes:

- approved decisions separately from proposals;
- the accepted baseline and active milestone state;
- unresolved risks, blockers, and verification limits; and
- exact version pins when reusable artifacts are adopted.

Before handoff, leave enough repository evidence for a fresh agent to recover without the current conversation.

For an active substantial milestone, keep one concise progress section in the existing project status document: accepted baseline, current branch and meaningful commits, active assignment owners and file/worktree boundaries, completed findings, outstanding checks or corrections, and the next owner gate. Update it at handovers or material state changes, not for every tool call. Answer progress questions from that record plus current Git state. Live subagent sessions are temporary; after an interruption, recover durable state first and reassign unfinished work rather than assuming an old session can resume.

## Evidence for each feature

Before implementation, write down the user outcome, a failure case, and the environment each needs. Use a JSON contract with a feature name and criteria containing id, expect and environment. Keep the approved version separate from worker edits. Flag changes to a requirement, test or evaluator for independent review.

Run the real checks on a clean candidate. Capture a concise observation and redacted artifact for each criterion. A simulated provider proves only the simulated path. Record missing or skipped checks honestly. Use the installed proofworks.py review command with the expected commit from the checkout. Treat its exit status as binding for the evidence package. A failure calls for diagnosis and a focused retry. Stop and report a blocker if attempts repeat without new evidence.

Lead with the verdict and a short demonstration. Include expected versus observed behavior, evidence links, residual risks and recovery steps. Keep raw logs out of the summary. READY FOR REVIEW still requires independent review and the owner's decision. Never claim a matching digest proves that a test ran.

## Verify and review

Define observable acceptance evidence before implementation. Run project checks proportionate to risk, inspect the final diff, and report exact commands, results, skipped checks, and limitations.

Before milestone acceptance, require an independent review. Keep specification/scope findings distinguishable from standards/correctness findings. A milestone review package should contain:

- what changed and where;
- how the result operates;
- verification and recovery evidence;
- independent findings and unresolved risks;
- exact proposed commits and integration operations; and
- decisions still requiring owner approval.

Preparing this package does not authorise milestone finalisation, integration, push, or progression.

## Safeguard claims

Call a safeguard **instruction-based** when it depends on agents following written authority or workflow rules. Call it **mechanically checked** only when a validator, test, hook, permission boundary, CI rule, or remote policy actually checks it.

The adoption validator checks artifact identity and repository references when invoked. It does not authenticate owner approval or prevent Git commands. Never describe an instruction, local hook, or passing validator as stronger enforcement than it provides.
