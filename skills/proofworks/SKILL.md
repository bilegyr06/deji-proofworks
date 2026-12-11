---
name: proofworks
description: Build, fix or review a feature with observable acceptance evidence. Use when asked for Proofworks or when project instructions adopt it.
---

# Proofworks

Work inside the current coding assistant. Use existing project tools. Never install software, start additional agents or change release policy solely because a playbook mentions them. Project instructions and the owner's current request define scope.

## Choose the setup once per task

Start in **Core**. Use plain Markdown in the conversation or the project's existing records. No manifest, JSON, Python or new services are needed.

Use **Extended** if project instructions require it or the project root contains `.proofworks/manifest.json`. Read `.proofworks/docs/extended.md` and the manifest before proceeding. If anything required is missing, outdated, unreadable or broken, report **HOLD** with the reason. Never silently fall back to Core. A checkout of the toolkit alone does not enable Extended.

## Pick the smallest useful path

- For questions, inspect and answer directly. For a review request, go to [review](../review/SKILL.md) without editing.
- For a feature or fix, name the user outcome, one plausible way it can fail and the environment needed. Settle material ambiguity before changing code. Keep these promises stable. Extended records them in an approved contract.
- [Implement](../implement/SKILL.md), then [verify](../verify/SKILL.md) and [review](../review/SKILL.md). Read each file only when needed. For substantial milestones also follow [milestone coordination](milestones.md).
- If a check fails, diagnose, make a scoped correction and rerun affected checks. Stop when blocked or when another attempt would repeat the same failure without new information.
- [Reflect](../reflect/SKILL.md) only for a reusable lesson.

## Deliver the proof

Lead with the setup and verdict. FAIL means a required behavior failed. HOLD means verification is incomplete. READY FOR REVIEW means every required check has evidence. In Extended the validator must also succeed. Never promote a failed or incomplete check based on a green summary.

Show expected versus observed behavior, reproducible checks, links to sanitized artifacts, untested areas, reviewer status and recovery steps. Distinguish the agent's own checks from independent review. A verdict never grants acceptance, merge or release permission.
