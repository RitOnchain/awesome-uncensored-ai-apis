<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**
<!-- /nav -->

# 🤔 What "uncensored" actually means

Most chat models are trained to refuse some requests. "Uncensored" models are versions with **fewer refusals**. People make them in a few different ways, and the names tell you which.

## The main kinds

| Name you'll see | What was done | Good to know |
|---|---|---|
| **Abliterated** | The "refusal direction" inside the model's weights is found and removed, without retraining. | Keeps most of the original model's smarts. Can be slightly less coherent. [705 models](../models/type-abliterated.md) |
| **Heretic** | Abliteration done with the open-source *Heretic* tool, which tunes the removal automatically to keep quality high. | Usually the best quality for the least refusal. Very common in 2026 releases. |
| **Derestricted / OBLITERATED** | Other names for refusal removal, often combined with extra tuning. | Same idea, different authors. |
| **Uncensored fine-tune** | The model is re-trained on data without refusals. | Can change the model's style and knowledge. [303 models](../models/type-uncensored-finetunes.md) |
| **Dolphin / Hermes** | Well-known fine-tune families trained to follow the system prompt rather than refuse. | Reliable and widely available, also on Ollama. [Hermes list](../models/type-hermes-low-refusal.md) |
| **Roleplay / creative fine-tune** | Tuned for fiction, characters and long-form writing; usually low-refusal as a side effect. | Best for stories and character chat. [317 models](../models/type-roleplay-creative.md) |
| **Merge** | Weights of several models averaged or combined. | Hit-and-miss; check the UGI score. [Merges](../models/type-merges.md) |

## How to compare them: the UGI score

The [UGI leaderboard](../leaderboard/README.md) (Uncensored General Intelligence) tests models on questions mainstream models often refuse, and measures:

- **W/10 (willingness):** how often it answers instead of refusing (10 = always).
- **NatInt (natural intelligence):** how much it actually knows and reasons.
- **UGI:** the combined score. High willingness with low intelligence is not useful, so look at UGI first.

A small model with W/10 = 10 can still give worse answers than a big one with W/10 = 7. Pick by UGI, then by the size you can run.

## Good uses

- **Fiction and roleplay** with dark themes, villains, violence in stories, mature characters (adults only)
- **Research and red-teaming:** testing how models behave, building safety classifiers
- **Blunt answers** on medicine, law, security or history without lectures or hedging
- **Translation and summarising** of material that mainstream models refuse to touch

## What it does *not* mean

"Uncensored" removes the model's habit of refusing. **It does not make anything legal that wasn't.** Laws, each model's licence and each service's terms still apply, and you are responsible for what you generate. See [Privacy & safety](privacy-and-safety.md).

<!-- footer -->

---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
