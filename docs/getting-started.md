# Start with Core

[Home](../README.md) · [Extended](extended.md)

Use your existing coding assistant. No Python, account, daemon or build step is required by Core.

1. Copy the whole [skills folder](../skills/) into a **new** `.proofworks/` directory in your project. Keep the five folders together. Optionally copy [templates](../templates/) alongside skills. Preserve the [MIT notice](../LICENSE) when redistributing.
2. Add the following line to your existing AGENTS.md or equivalent project instructions.

   > For feature work and reviews, read .proofworks/skills/proofworks/SKILL.md and follow its linked playbooks as needed.

3. Start a fresh session and ask the agent to name the setup and propose a success and a failure check before editing. It should identify Core.

On macOS or Linux, from the framework checkout, this copies the files into a sibling project. It stops if the target already has a .proofworks directory.

```sh
mkdir ../my-app/.proofworks && cp -R skills templates LICENSE ../my-app/.proofworks/
```

If your assistant ignores project instructions, point it directly at the entry file. A custom shortcut is optional and depends on the client. The agent needs access to the project and its usual test tools. Core won't create a browser, test suite or device for you.

## First request

> Fix duplicate receipts on checkout retry. Show that repeating the same purchase leaves one receipt and buying again with a new key creates another. Include a reproduction and point out anything you couldn't test.

A useful response might look like this illustrative example.

| Promise | Observation | Result |
|---|---|---|
| Retry leaves one receipt | Submitted key A twice and counted one record after reopening | PASS |
| Separate purchase gets its own receipt | Could not create a second purchase in this environment | HOLD |

**Core · HOLD** — Ask for the missing check before accepting the change. No JSON needed. Use the [report template](../templates/proof-report.md) if you want to save the result.

## Change setups

Keep one skill tree per project. For an upgrade, follow the [migration steps](extended.md#switching-setups). To remove Core, remove its instruction and only the files you installed. Preserve any project-specific verification notes.
