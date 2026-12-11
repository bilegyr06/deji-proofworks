<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Deji’s Proofworks — Show me what shipped.">
</p>

<p align="center">
  <a href="#start-with-core"><img alt="Start with Core" src="https://img.shields.io/badge/▶_Start-Core-95f6bc?style=for-the-badge&amp;labelColor=142d33"></a>
  <a href="docs/guide.md"><img alt="Read the guide" src="https://img.shields.io/badge/Read-the_guide-f7bb75?style=for-the-badge&amp;labelColor=142d33"></a>
  <a href="docs/extended.md"><img alt="Extended uses Python 3.10 or newer" src="https://img.shields.io/badge/Extended-Python_3.10%2B-94cef9?style=for-the-badge&amp;labelColor=142d33"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-fff6de?style=for-the-badge&amp;labelColor=142d33"></a>
</p>

# Deji’s Proofworks

**Give your coding agent a feature request. Get back a review you can actually check.**

Hey, I’m Deji 👋 I’m a regular software developer trying to get better at building with AI. Who isn’t using it these days? I want to make better products and give some of my more delusional ideas a fighting chance.

I kept coming back to one question. When an agent tells me “checkout works,” can I see what happened when someone tapped **Pay** twice?

That’s why I built Proofworks. It gives my coding agent a simple routine. Agree on what should happen, try it, then show me the evidence. Take whatever helps. I hope it saves you a few late nights.

## Start with Core

**Already using a coding assistant? You have what you need to start.**

| | [🪶 Core · recommended](docs/getting-started.md) | [🛡️ Extended · optional](docs/extended.md) |
|---|---|---|
| Workflow | Five Markdown skills and optional templates | The same skills plus the evidence validator |
| Setup | Copy files and add one instruction | Python 3.10+ and Git |
| Handoff | Agent shows outcomes, evidence and gaps | Adds checks for missing results, revisions and file changes |

[Download the repository](https://github.com/bilegyr06/deji-proofworks/archive/refs/heads/main.zip) or clone it.

```sh
git clone https://github.com/bilegyr06/deji-proofworks.git
cd deji-proofworks
```

**Core** · Copy [skills](skills/) to `.proofworks/skills/` in your project. Add this line to AGENTS.md or your assistant’s project instructions.

> For feature work and reviews, read .proofworks/skills/proofworks/SKILL.md and follow its linked playbooks as needed.

Now ask your agent to fix a bug and show you the failing and passing behavior. [See a first request](docs/getting-started.md) · [Browse the templates](templates/) · [Use Extended instead](docs/extended.md)

## 🧾 What you get back

> **Request** · Let me retry checkout without getting a second receipt.

| What we promised | What the demo found | Evidence |
| :--- | :--- | :--- |
| Retrying the same purchase creates one receipt | 🟢 Two attempts, one receipt | [View rows](examples/retry.json) |
| A different purchase still works | 🟢 Two purchases, two receipts | [View rows](examples/distinct.json) |

**Ready for review** · The example exercises SQLite with synthetic purchases. It never contacts a payment provider.

<details>
<summary><b>🔴 What happens if I break checkout?</b></summary>

The demo removes the uniqueness constraint. The first check finds two receipts for the same purchase. The second check still passes. The report says **FAIL** and returns exit code 1. You can see exactly which promise broke.

</details>

<details>
<summary><b>🟡 What if the agent forgets a test?</b></summary>

The second row stays visible with **HOLD** and the reason “No result”. A skipped check, wrong environment, changed artifact or stale revision also prevents readiness. Exit code 2 lets CI stop the handoff.

</details>

## Try the Extended demo

From the Git clone, run the local SQLite demo with Python 3.10+. No third-party packages needed.

```sh
python examples/demo.py
```

Open `proof-run/pass/review.md` alongside the JSON evidence. Then try each experiment separately. Both intentionally return a nonzero exit code.

| Experiment | Command | Expected |
|---|---|---|
| Remove duplicate protection | `python examples/demo.py fail` | 🔴 FAIL |
| Omit a required check | `python examples/demo.py hold` | 🟡 HOLD |

## Install Extended

Use this **instead of the Core copy step** for a new installation. Follow the [upgrade guide](docs/extended.md#switching-setups) if you already use Proofworks.

```sh
python tools/proofworks.py init ../my-app
python tools/proofworks.py verify ../my-app
```

Add the instruction printed by init. If required verification breaks, the workflow calls for HOLD. The [original v0.3.0 toolkit](https://github.com/bilegyr06/deji-proofworks/tree/v0.3.0) remains available.

## How the skills work together

[Start](skills/proofworks/SKILL.md) → [Implement](skills/implement/SKILL.md) → [Verify](skills/verify/SKILL.md) → [Review](skills/review/SKILL.md) → [Reflect when useful](skills/reflect/SKILL.md)

**Try this prompt with your coding agent**

> Make checkout safe to retry. Before coding, write down what we need to prove. Check a repeated purchase and a genuinely new one. Show me the resulting receipts, what you couldn’t verify, and how to undo the change. Stop for my review before merging.

| Responsibility | What it does |
|---|---|
| 🧭 [Lead](skills/proofworks/SKILL.md) | Turns the request into observable promises and coordinates repairs. |
| 🛠️ [Worker](.codex/agents/implementation-worker.toml) | Builds the feature and collects evidence from real checks. |
| 🔍 [Reviewer](.codex/agents/independent-reviewer.toml) | Challenges the assumptions and looks for regressions independently. |
| 🙋 You | Decide whether the outcome meets your needs. |

> [!IMPORTANT]
> Core relies on your agent following instructions. Extended checks the evidence you supply. It cannot tell if someone fabricated a test result. Keep the approved criteria and the verifier under independent control. Have a qualified reviewer inspect sensitive changes before release.

## 🌱 Where this started

I took inspiration from [@poteto on X](https://x.com/poteto) and the idea of reviewing the proof behind a change. This is my own experiment in putting that into practice.

Found a way to make a broken feature look green? [Open an issue](https://github.com/bilegyr06/deji-proofworks/issues/new) with a small, synthetic example. That’s exactly the kind of bug I want to hear about.

[MIT licensed](LICENSE) · [Contribute](CONTRIBUTING.md) · [Integration guide](docs/guide.md)
