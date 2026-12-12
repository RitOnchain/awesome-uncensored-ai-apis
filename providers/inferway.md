**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# Inferway

![free-api-account](https://img.shields.io/badge/Free%20API%20with%20a%20free%20account-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-78%2F100-1F1E1D?style=flat-square)

> Largest stated free quota (2M tokens/day) on a current uncensored 35B model with OpenAI-compatible API.

> [!WARNING]
> Free-tier terms only read from provider page; not exercised with a key.

## At a glance

|  |  |
|---|---|
| Rank | #2 of 28 (score 78/100) |
| Access | 🔑 Free API with a free account |
| Verdict | Free API tier (free account) |
| Type | Direct host / router |
| What's free / limits | Free tier: Qwen4 35B-A3B Uncensored 2M tokens/day; Qwen3.8 27B Uncensored 600K tokens/day (per provider page). Other uncensored models are paid (e.g. GLM-5.3 Flash Uncensored $0.15/$0.50 per 1M). |
| Sign-up / card | Free account + API key; card not stated as required |
| Paid pricing | From $0.048 in / $0.288 out per 1M (Qwen4 35B uncensored) |
| Base URL | `https://api.inferway.ai/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 5 uncensored/abliterated of 23 listed |
| Website | [https://inferway.ai/](https://inferway.ai/) |
| Get a key / sign up | [https://inferway.ai/](https://inferway.ai/) |
| Last verified | 2026-12-11 |

## Free model IDs you can call now (2)

| Model ID | Free limit | Notes |
|---|---|---|
| `qwen/qwen4-35b-a3b-uncensored` | Free tier: 2M tokens/day (Qwen4 35B) and 600K tokens/day (Qwen3.8 27B) | Free account/key required |
| `inferway/qwen3.8-27b-uncensored` | Free tier: 2M tokens/day (Qwen4 35B) and 600K tokens/day (Qwen3.8 27B) | Free account/key required |

## Uncensored models offered (examples)

- `deepseek/deepseek-v4.1-uncensored`
- `inferway/qwen3.8-27b-uncensored`
- `qwen/qwen4-35b-a3b-uncensored`
- `z-ai/glm-5.3-flash-uncensored`
- `z-ai/glm-5.3-uncensored`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.inferway.ai/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="qwen/qwen4-35b-a3b-uncensored",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 32/40 | Uncensored breadth 12/25 | API usability 15/15 | Verified live 9/10 | Limits 10/10

## Verification notes (2026-12-11)

Live 2026-12-11: /v1/models public (23 models, 5 uncensored); provider page shows "Free tier 2M tokens/day" and "600K tokens/day" on the two models.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
