<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**
<!-- /nav -->

# 🧭 Choosing an uncensored model

Three questions: **what's it for**, **where will it run**, and **how big can it be**.

## 1. Where will it run?

| Where | Pick from | Notes |
|---|---|---|
| A free API, no install | [Model IDs to use now](../models/use-now.md) | Limited to what free hosts serve today (mostly Gemma 4, Qwen, Mistral finetunes) |
| A free Hugging Face Space | [Spaces](../spaces/README.md) | Good for testing a specific model before downloading it |
| Your own computer | [Small models](../models/small-models.md) · [Ollama library](../local/README.md) | Unlimited and private. Needs enough memory (see below) |

## 2. How big can it be? (memory guide)

Local models come as **GGUF** files in different **quantisations** (compression levels). `Q4_K_M` is the usual sweet spot: about a quarter of the original size with little quality loss.

| Model size | Memory needed at Q4_K_M | Runs on |
|---|---|---|
| 2-4B | 2-3 GB | Phones, any laptop |
| 7-9B | 5-6 GB | Most laptops (8 GB+), Apple M-series |
| 12-14B | 8-9 GB | 12 GB GPU, 16 GB Mac |
| 24-27B | 15-17 GB | 24 GB GPU, 32 GB Mac |
| 31-35B (incl. MoE like 35B-A3B) | 19-22 GB | 24 GB GPU, 32 GB Mac. MoE models run fast because only ~3B parameters are active. |
| 70B | 40-43 GB | 2× 24 GB GPUs, 64 GB Mac |

Rule of thumb: **about 0.6 GB per billion parameters at Q4**, plus 1-2 GB for context.

## 3. What's it for?

| Job | Look at | Why |
|---|---|---|
| Fiction, roleplay, characters | [Roleplay fine-tunes](../models/type-roleplay-creative.md), high **Writing** score on the [leaderboard](../leaderboard/README.md) | Better prose and character consistency |
| General assistant with no lectures | [Abliterated / heretic](../models/type-abliterated.md) versions of Gemma 4, Qwen 3.8/4 | Keeps the original model's intelligence |
| Coding with no refusals | Abliterated Qwen coder and GPT-OSS variants ([Qwen family](../models/family-qwen.md), [GPT-OSS family](../models/family-gptoss.md)) | Strong base coders |
| Long documents | Qwen 4 35B-A3B and DeepSeek / GLM variants | Long context windows |
| Tiny and fast | [Small models](../models/small-models.md) sorted by UGI | Best quality per GB |

## Finding the GGUF

Each model in the [catalogue](../models/README.md) links its most popular **GGUF** repo when one exists (1,127 do). With Ollama you can run any of them directly:

```bash
ollama run hf.co/<user>/<model>-GGUF:Q4_K_M
```

<!-- footer -->

---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
