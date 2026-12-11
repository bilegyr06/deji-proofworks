<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Deji’s Proofworks — Show me what shipped.">
</p>

<p align="center">
  <a href="#try-it"><img alt="Run the demo" src="https://img.shields.io/badge/▶_Demo-60_seconds-95f6bc?style=for-the-badge&amp;labelColor=142d33"></a>
  <a href="docs/guide.md"><img alt="Read the guide" src="https://img.shields.io/badge/Read-the_guide-f7bb75?style=for-the-badge&amp;labelColor=142d33"></a>
  <a href="proofworks.py"><img alt="Python 3.10 or newer" src="https://img.shields.io/badge/Python-3.10%2B-94cef9?style=for-the-badge&amp;labelColor=142d33"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-fff6de?style=for-the-badge&amp;labelColor=142d33"></a>
</p>

# Deji’s Proofworks

**Give your coding agent a feature request. Get back a review you can actually check.**

Hey, I’m Deji 👋 I’m a regular software developer trying to get better at building with AI. Who isn’t using it these days? I want to make better products and give some of my more delusional ideas a fighting chance.

I kept coming back to one question. When an agent tells me “checkout works,” can I see what happened when someone tapped **Pay** twice?

That’s why I built Proofworks. It’s a small set of instructions for coding agents and a Python tool that turns test evidence into a review page. Take whatever helps. I hope it saves you a few late nights.

<p align="center"><a href="#try-it">Try it</a> · <a href="#use-it-in-a-project">Install</a> · <a href="examples/contract.json">See a contract</a> · <a href="skills/milestone-engineering/SKILL.md">Read the skill</a> · <a href="docs/guide.md">Connect your tests</a></p>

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

## Try it

You’ll need Git and Python 3.10+. Everything runs locally using the standard library.

```sh
git clone https://github.com/bilegyr06/deji-proofworks.git
cd deji-proofworks
python examples/demo.py
```

Open `proof-run/pass/review.md` alongside the JSON evidence. Then try each experiment separately. Both intentionally return a nonzero exit code.

| Experiment | Command | Expected |
|---|---|---|
| Remove duplicate protection | `python examples/demo.py fail` | 🔴 FAIL |
| Omit a required check | `python examples/demo.py hold` | 🟡 HOLD |

## Use it in a project

From this checkout, point Proofworks at an existing project directory.

```sh
python proofworks.py init ../my-app
python proofworks.py verify ../my-app
```

Copy the line printed by `init` into your project’s agent instructions. The installer creates one self-contained `.proofworks/` folder. It refuses to overwrite an existing installation. Your project can use any language.

**Try this prompt with your coding agent**

> Make checkout safe to retry. Before coding, write down what we need to prove. Check a repeated purchase and a genuinely new one. Show me the resulting receipts, what you couldn’t verify, and how to undo the change. Stop for my review before merging.

| Responsibility | What it does |
|---|---|
| 🧭 [Lead](skills/milestone-engineering/SKILL.md) | Turns the request into observable promises and coordinates repairs. |
| 🛠️ [Worker](.codex/agents/implementation-worker.toml) | Builds the feature and collects evidence from real checks. |
| 🔍 [Reviewer](.codex/agents/independent-reviewer.toml) | Challenges the assumptions and looks for regressions independently. |
| 🙋 You | Decide whether the outcome meets your needs. |

> [!IMPORTANT]
> Proofworks checks the evidence you supply. It cannot tell if someone fabricated a test result. Keep the approved criteria and the verifier under independent control. Have a qualified reviewer inspect sensitive changes before release.

## 🌱 Where this started

I took inspiration from [@poteto on X](https://x.com/poteto) and the idea of reviewing the proof behind a change. This is my own experiment in putting that into practice.

Found a way to make a broken feature look green? [Open an issue](https://github.com/bilegyr06/deji-proofworks/issues/new) with a small, synthetic example. That’s exactly the kind of bug I want to hear about.

[MIT licensed](LICENSE) · [Run the tests](tests/test_proofworks.py) · [Integration guide](docs/guide.md)
