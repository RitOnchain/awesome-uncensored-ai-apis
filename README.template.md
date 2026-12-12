<div align="center">

<a href="https://github.com/RitOnchain/awesome-uncensored-ai-apis">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="Awesome Uncensored AI APIs: every free uncensored AI API, model and playground" src="assets/banner-light.png" width="100%">
  </picture>
</a>

<br/>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)
[![Stars](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=flat-square&logo=github&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis/stargazers)
[![Free APIs](https://img.shields.io/badge/free_uncensored_APIs-{{C_FREE_API}}-D97757?style=flat-square)](providers/README.md)
[![Models](https://img.shields.io/badge/uncensored_models-{{C_MODELS_RAW}}-D97757?style=flat-square)](models/README.md)
[![Spaces](https://img.shields.io/badge/free_Spaces-{{C_SPACES}}-D97757?style=flat-square)](spaces/README.md)
[![Verified](https://img.shields.io/badge/last_verified-{{VERIFIED_BADGE}}-1f7a5a?style=flat-square)](leaderboard/method.md)
[![Checks](https://img.shields.io/github/actions/workflow/status/RitOnchain/awesome-uncensored-ai-apis/checks.yml?branch=main&style=flat-square&label=checks&logo=github)](https://github.com/RitOnchain/awesome-uncensored-ai-apis/actions/workflows/checks.yml)
[![License](https://img.shields.io/badge/license-MIT_%2B_CC_BY_4.0-1F1E1D?style=flat-square)](LICENSE)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![Learn the maths](https://img.shields.io/badge/Learn_the_maths-hft.md-1f7a5a?style=for-the-badge)](https://hft.md)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🔑 Providers](providers/README.md)** &nbsp;·&nbsp;
**[🧠 Models](models/README.md)** &nbsp;·&nbsp;
**[📊 UGI Leaderboard](leaderboard/README.md)** &nbsp;·&nbsp;
**[🤗 Spaces](spaces/README.md)** &nbsp;·&nbsp;
**[💬 Playgrounds](playgrounds/README.md)** &nbsp;·&nbsp;
**[💻 Local](local/README.md)** &nbsp;·&nbsp;
**[🚀 Quickstart](guides/quickstart.md)**

<sub>⭐ If this saves you time, star the repo so others can find it, and follow <a href="https://x.com/RitOnchain">@RitOnchain</a> for new free AI APIs almost every day.</sub><br/><br/><a href="https://quants.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sponsors/quants-supported-dark.png"><img alt="AI Trader Library, supported by quants.md" src="assets/sponsors/quants-supported-light.png" width="100%"></picture></a>

</div>

---

## ⚡ What is this?

The most complete, **link-checked** map of **uncensored AI** you can use **for free**: APIs, models, Hugging Face Spaces, chat playgrounds and local setups, all verified on {{VERIFIED}}. Uncensored here means models with fewer refusals (abliterated, "heretic", derestricted, Dolphin, Hermes and roleplay fine-tunes) for **fiction, roleplay, research, red-teaming and blunt answers**.

- 🔑 **{{C_PROVIDERS}} providers, ranked 0-100**: **{{C_FREE_API}} free uncensored APIs** (4 need no key at all), plus free chat and {{C_PAID}} checked-and-paid hosts so you know what *isn't* free
- 🚀 **{{C_MODEL_IDS}} model IDs you can call right now**, copy-paste ready
- 🧠 **{{C_MODELS}} uncensored models** with UGI scores, downloads, licences and {{C_GGUF}} GGUF links
- 📊 **The full UGI leaderboard**: {{C_UGI}} models scored on willingness and intelligence
- 🤗 **{{C_SPACES}} free Hugging Face Spaces** that work today ({{C_RUNNING}} running), with Python code to call them
- 💬 **{{C_PLAYGROUNDS}} free chat playgrounds** · 💻 **{{C_LOCAL}} local tools + {{C_OLLAMA}} Ollama models** for unlimited private use
- 🔗 **Every link checked.** Broken, paused or erroring entries are left out.

> [!TIP]
> **Try it in 30 seconds, no sign-up:** [AI Horde](providers/ai-horde.md) accepts the anonymous key `0000000000` on an OpenAI-compatible endpoint. Code below. For the full picture, see the [Quickstart](guides/quickstart.md).

{{ASK_CLAUDE}}

---

## 🧭 Pick your path

| I want… | Go to |
|---|---|
| 🔓 **A free uncensored API with no key** | [AI Horde](providers/ai-horde.md) · [APIsFreeLLM](providers/apisfreellm.md) · [HF Spaces](spaces/README.md) |
| 🔑 **The biggest free quota** | [Inferway](providers/inferway.md) (2M tokens/day) · [Kitani](providers/kitani.md) (200 requests/day) |
| 💬 **Just chat, no code** | [Free playgrounds](playgrounds/README.md) |
| 🧠 **The smartest uncensored model** | [UGI leaderboard](leaderboard/README.md) · [Top 100 models](models/README.md) |
| 📦 **Something that runs on my laptop** | [Small models (≤ 9B)](models/small-models.md) · [Local guide](local/README.md) |
| 🎭 **Roleplay / character chat** | [Roleplay fine-tunes](models/type-roleplay-creative.md) · [SillyTavern & KoboldAI setup](guides/sillytavern-and-koboldai.md) |
| 🔒 **Total privacy** | [Run it locally](local/README.md) · [Privacy & safety](guides/privacy-and-safety.md) |
| 🤔 **To understand "abliterated" vs "uncensored"** | [What uncensored means](guides/what-uncensored-means.md) |

---

## 🔓 Free uncensored APIs ({{C_FREE_API}})

Real, callable APIs with a free tier, ranked. [All {{C_PROVIDERS}} providers →](providers/README.md)

{{TABLE_FREE_API}}

### Try it now (no account)

```python
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://oai.aihorde.net/v1", api_key="0000000000")  # AI Horde anonymous key
reply = client.chat.completions.create(
    model="{{HORDE_MODEL}}",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

AI Horde runs on volunteer GPUs, so replies can take a while and models come and go. [See which models are up →](models/use-now.md)

## 💬 Free uncensored chat (no code)

{{TABLE_CHAT}}

[All {{C_PLAYGROUNDS}} playgrounds →](playgrounds/README.md)

---

## 🏆 Top uncensored models

Ranked by UGI score, downloads, likes and whether you can try them free. [All {{C_MODELS}} →](models/README.md)

{{TABLE_TOP_MODELS}}

**Browse:** [✂️ Abliterated](models/type-abliterated.md) · [🔓 Uncensored fine-tunes](models/type-uncensored-finetunes.md) · [🎭 Roleplay](models/type-roleplay-creative.md) · [🪽 Hermes](models/type-hermes-low-refusal.md) · [🧪 Merges](models/type-merges.md) · [🆓 Free to try now](models/free-to-try.md) · [📦 Small models](models/small-models.md)

## 📊 UGI leaderboard: top 10

The [Uncensored General Intelligence](https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard) score: willingness to answer × intelligence. Closed models are listed as benchmarks only. [All {{C_UGI}} →](leaderboard/README.md)

{{TABLE_UGI}}

---

## 🤗 Free Hugging Face Spaces ({{C_SPACES}})

Use them in the browser, or call them free from Python with `gradio_client`. [All Spaces + code →](spaces/README.md)

{{TABLE_SPACES}}

## 💻 Run it locally: unlimited and private

```bash
ollama run dolphin3      # 8B uncensored model, runs on most laptops
```

{{C_LOCAL}} tools (Ollama, LM Studio, llama.cpp, KoboldCpp, SillyTavern…) and {{C_OLLAMA}} uncensored Ollama models with one-line run commands. [Local guide →](local/README.md)

---

## 💳 Checked: not free ({{C_PAID}})

We checked these too, so you don't have to. They host uncensored models but have **no free API** right now: {{LIST_PAID}}.

---

## 📚 Guides

| Guide | What you get |
|---|---|
| [🚀 Quickstart](guides/quickstart.md) | Your first uncensored API call in 2 minutes: no-key, free-account and Space options |
| [🤔 What "uncensored" means](guides/what-uncensored-means.md) | Abliterated vs heretic vs fine-tuned vs Hermes, and how UGI scores work |
| [🧭 Choosing a model](guides/choosing-a-model.md) | Size vs memory, GGUF quants, which model for which job |
| [🎭 SillyTavern & KoboldAI](guides/sillytavern-and-koboldai.md) | Connect character-chat apps to the free APIs here |
| [🔒 Privacy & safety](guides/privacy-and-safety.md) | Who logs what, keyless-endpoint risks, using uncensored models responsibly |
| [❓ FAQ](guides/faq.md) | Is it legal? Why do models disappear? And more |
| [🧪 Examples](examples/README.md) | Runnable Python for AI Horde, free APIs, Spaces and Ollama |

---

## 🌐 More from @RitOnchain

| | What it is |
|---|---|
| **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)** | The sister list: 89 verified free AI API providers and 458 free models, with Claude Code setups |
| **[hft.md](https://hft.md/)** | Quant finance and the maths behind AI in interactive 3D: lessons, formulas, interview bank |
| **[quants.md](https://quants.md/)** | The library of Claude Code components: MCP servers, skills, agents, hooks |
| **[awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading)** | Learn quant trading with Claude: strategies, runnable backtests, prompts |
| **[100x-claude-engineer](https://github.com/RitOnchain/100x-claude-engineer)** | A Claude Code plugin: code like a team of 100 senior engineers |

---

## 🙌 Contribute

Found a new free uncensored API, a dead Space or a changed limit? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose) or send a PR: edit [`data/`](data), run `python scripts/build.py`, done. Rules in [CONTRIBUTING.md](CONTRIBUTING.md).

## ⭐ Support

If this helped you, **star the repo** and **[follow @RitOnchain on 𝕏](https://x.com/intent/follow?screen_name=RitOnchain)** for new free AI APIs, models and Claude tricks almost every day.

## ⚖️ License & disclaimer

Code: MIT. Written content and data: CC BY 4.0. Credit **@RitOnchain** with a link back. See [LICENSE](LICENSE).

**For lawful use only.** This is a directory of publicly available models and services. "Uncensored" means fewer refusals, not permission to break the law: you are responsible for what you generate and must follow the law, each model's licence and each service's terms. Some models and playgrounds can produce adult content and are for adults (18+) only. Read the [DISCLAIMER](DISCLAIMER.md). Unofficial community project, not affiliated with any provider or model author listed.

{{FOOTER}}
