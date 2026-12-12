**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# OpenUncensored

![paid](https://img.shields.io/badge/Checked%3A%20not%20free-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-52%2F100-1F1E1D?style=flat-square)

> Wide uncensored catalogue at low prices.

> [!WARNING]
> Not free.

## At a glance

|  |  |
|---|---|
| Rank | #11 of 28 (score 52/100) |
| Access | 💳 Checked: not free |
| Verdict | Paid (no-signup, from $5) |
| Type | Router (prepaid) |
| What's free / limits | No free tier stated; key issued after prepaid purchase (from $5), no sign-up form. |
| Sign-up / card | None (API key = account) |
| Paid pricing | e.g. GLM 5.3 Flash Uncensored $0.11/$0.45; DeepSeek V4.1 Flash 1017 $0.28/$1.12 per 1M |
| Base URL | `https://api.openuncensored.com/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 44 uncensored/abliterated + 10 roleplay/low-refusal of 62 listed |
| Website | [https://openuncensored.com/](https://openuncensored.com/) |
| Get a key / sign up | [https://openuncensored.com/](https://openuncensored.com/) |
| Last verified | 2026-12-11 |

## Uncensored models offered (examples)

- `abliterated-large-flash`
- `abliterated-large-v2`
- `abliterated-model`
- `deepseek-r1-distill-qwen-32b-abliterated`
- `deepseek-v4-pro-qwen3.5-9b-uncensored-heretic`
- `deepseek-v4.1-flash-0910-uncensored`
- `deepseek-v4.1-flash-0910-uncensored-thinking ...`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.openuncensored.com/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="abliterated-large-flash",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 6/40 | Uncensored breadth 22/25 | API usability 15/15 | Verified live 9/10 | Limits 0/10

## Verification notes (2026-12-11)

Live 2026-12-11: api.openuncensored.com/v1/models returned 62 models (44 uncensored, 10 roleplay).


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
