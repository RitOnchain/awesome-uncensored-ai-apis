<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**
<!-- /nav -->

# 🔒 Privacy & safety

## Who can see your prompts

| Service | What to assume |
|---|---|
| [AI Horde](../providers/ai-horde.md) | Your prompt goes to a **volunteer's computer**. Anyone running a worker can, in principle, read it. Never send personal data. |
| [APIsFreeLLM](../providers/apisfreellm.md) | Logs IP, user-agent and request sizes, and embeds promotional links in replies. |
| [Kitani](../providers/kitani.md) | Served by decentralised miners (Bittensor). Privacy is unknown. |
| [uncensored-llm.sbs](../providers/uncensored-llm-sbs.md) | Unknown operator and model provenance. Treat it as public. |
| Hugging Face Spaces | The Space owner's code sees your input. Read the Space before sending anything private. |
| Venice.ai and other privacy-focused paid hosts | State that prompts are not stored. Read their current policy. |
| **Local (Ollama, LM Studio, llama.cpp)** | **Nothing leaves your machine.** The only fully private option. |

**Rule:** if it's free and anonymous, treat what you send as public. For anything sensitive, [run it locally](../local/README.md).

## Staying safe

- **Don't paste API keys, passwords or personal data** into free or keyless endpoints.
- **Expect wrong answers.** Uncensored models refuse less; they are *not* more accurate, and they will confidently make things up, including in medical, legal and security topics. Check anything important.
- **Keyless endpoints can change or vanish overnight.** Don't build anything important on one without a fallback.
- **Model files from strangers:** prefer GGUF or safetensors from well-known uploaders; avoid running arbitrary `.bin`/pickle files or "installer" executables.

## Using uncensored models responsibly

Uncensored models exist for legitimate reasons: fiction, research, red-teaming, and adults who want answers without lectures. They come with rules:

1. **The law still applies.** No content that is illegal where you live, and never anything that sexualises minors, which is illegal everywhere and excluded from this repo.
2. **No harm to real people:** no harassment, impersonation, fake explicit material of real people, or targeting individuals.
3. **No weapons, malware or attack tooling.** Tools built for these were left out of this list on purpose ([`data/excluded.json`](../data/excluded.json)).
4. **Follow each model's licence and each service's terms**, including age limits for adult content (18+).

This repo lists publicly available models and services. It does not host any model, and it does not endorse any particular use.

<!-- footer -->

---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
