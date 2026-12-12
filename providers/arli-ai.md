**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# Arli AI

![paid](https://img.shields.io/badge/Checked%3A%20not%20free-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-35%2F100-1F1E1D?style=flat-square)

> Uncensored RP host; free allowance gone/unclear.

> [!WARNING]
> Do not rely on a free tier.

## At a glance

|  |  |
|---|---|
| Rank | #22 of 28 (score 35/100) |
| Access | 💳 Checked: not free |
| Verdict | Paid; old free tier unconfirmed |
| Type | Direct host |
| What's free / limits | Archived note: earlier free accounts could use each model 5 requests every 2 days; current pricing page lists paid subscriptions only. |
| Sign-up / card | Account |
| Paid pricing | Subscriptions |
| Base URL | `https://api.arliai.com/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | — |
| Website | [https://www.arliai.com/](https://www.arliai.com/) |
| Get a key / sign up | [https://www.arliai.com/pricing](https://www.arliai.com/pricing) |
| Last verified | 2026-12-11 |

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.arliai.com/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="MODEL_ID",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 6/40 | Uncensored breadth 12/25 | API usability 12/15 | Verified live 5/10 | Limits 0/10

## Verification notes (2026-12-11)

API answers 401 without key; pricing page lists no free plan; third-party archive says free tier lapsed.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
