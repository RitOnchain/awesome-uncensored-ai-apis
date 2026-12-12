**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# NanoGPT

![paid](https://img.shields.io/badge/Checked%3A%20not%20free-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-60%2F100-1F1E1D?style=flat-square)

> Biggest paid catalogue; smallest entry cost.

> [!WARNING]
> Not free for uncensored models.

## At a glance

|  |  |
|---|---|
| Rank | #8 of 28 (score 60/100) |
| Access | 💳 Checked: not free |
| Verdict | Mostly paid (tiny deposit) |
| Type | Router (pay-per-prompt) |
| What's free / limits | $0 plan: one free model, web only. Uncensored models are pay-per-use from a $0.10 crypto / $1 card deposit; ~63 uncensored/abliterated model IDs in public list. |
| Sign-up / card | Account optional; deposit from $0.10 |
| Paid pricing | List prices per model; subscription option |
| Base URL | `https://nano-gpt.com/api/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 63 uncensored/abliterated + 22 roleplay/low-refusal of 627 listed |
| Website | [https://nano-gpt.com/](https://nano-gpt.com/) |
| Get a key / sign up | [https://nano-gpt.com/api](https://nano-gpt.com/api) |
| Last verified | 2026-12-11 |

## Uncensored models offered (examples)

- `xtools-at/deepseek-v4-pro-qwen3.5-9b-uncensored-heretic`
- `creekside/qwen4-35b-a3b-uncensored`
- `qwen/qwen4-35b-a3b-uncensored`
- `qwen/qwen4-35b-a3b-abliterated`
- `z-ai/glm-5.3-flash-apex-abliterated`
- `z-ai/glm-5.3-flash-uncensored`
- `z-ai/glm-5.3-uncensored ...`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://nano-gpt.com/api/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="xtools-at/deepseek-v4-pro-qwen3.5-9b-uncensored-heretic",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 10/40 | Uncensored breadth 25/25 | API usability 15/15 | Verified live 10/10 | Limits 0/10

## Verification notes (2026-12-11)

Live 2026-12-11: /api/v1/models returned 627 models (63 uncensored/abliterated, 22 roleplay/low-refusal).


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
