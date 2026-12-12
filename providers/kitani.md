**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# Kitani

![free-api-account](https://img.shields.io/badge/Free%20API%20with%20a%20free%20account-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-76%2F100-1F1E1D?style=flat-square)

> Free uncensored + abliterated Qwen models with documented SillyTavern/JanitorAI/Chub setup.

> [!WARNING]
> Decentralised miners serve requests (privacy unknown). Free-tier numbers not exercised with a key.

## At a glance

|  |  |
|---|---|
| Rank | #4 of 28 (score 76/100) |
| Access | 🔑 Free API with a free account |
| Verdict | Free API tier (free account) |
| Type | Direct host (Bittensor subnet 132) |
| What's free / limits | Free: 200 requests/day, 20 requests/min, 4 Qwen models incl. Qwen4 35B-A3B Uncensored, Qwen4 35B-A3B Abliterated and Qwen3.8 27B Uncensored (standard priority). Paid per-token unlocks all models. |
| Sign-up / card | Account + API key; "Free, no card" per provider page |
| Paid pricing | Qwen4 35B-A3B Uncensored $0.20 in / $1.20 out per 1M |
| Base URL | `https://api.kitani.ai/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 9 uncensored/abliterated + 6 roleplay/low-refusal of 59 listed |
| Website | [https://kitani.ai/](https://kitani.ai/) |
| Get a key / sign up | [https://kitani.ai/](https://kitani.ai/) |
| Last verified | 2026-12-11 |

## Free model IDs you can call now (4)

| Model ID | Free limit | Notes |
|---|---|---|
| `qwen/qwen4-35b-a3b-uncensored` | Free: 200 requests/day, 20 requests/min (account key required) | 4th model is the base (non-uncensored) Qwen4 |
| `qwen/qwen4-35b-a3b-abliterated` | Free: 200 requests/day, 20 requests/min (account key required) | 4th model is the base (non-uncensored) Qwen4 |
| `qwen/qwen3.8-27b-uncensored` | Free: 200 requests/day, 20 requests/min (account key required) | 4th model is the base (non-uncensored) Qwen4 |
| `qwen/qwen4-35b-a3b` | Free: 200 requests/day, 20 requests/min (account key required) | 4th model is the base (non-uncensored) Qwen4 |

## Uncensored models offered (examples)

- `z-ai/glm-5.3-flash-uncensored`
- `qwen/qwen3.8-27b-uncensored`
- `mlabonne/NeuralDaredevil-8B-abliterated`
- `llmfan46/gemma-4-gembrain-31b-it-uncensored-heretic`
- `huihui-ai/Qwen2.5-32B-Instruct-abliterated`
- `qwen/qwen3.8-27b-obliterated`
- `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic ...`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.kitani.ai/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="qwen/qwen4-35b-a3b-uncensored",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 32/40 | Uncensored breadth 14/25 | API usability 15/15 | Verified live 9/10 | Limits 6/10

## Verification notes (2026-12-11)

Live 2026-12-11: api.kitani.ai/v1/models public (59 models; 9 uncensored/abliterated, 6 RP finetunes); pricing/free tier read from provider homepage.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
