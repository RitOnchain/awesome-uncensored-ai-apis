**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# Mancer

![paid](https://img.shields.io/badge/Checked%3A%20not%20free-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-33%2F100-1F1E1D?style=flat-square)

> Long-running "no filters" host; free claim unconfirmed.

> [!WARNING]
> Free claim not re-verified; list prices from public endpoint.

## At a glance

|  |  |
|---|---|
| Rank | #23 of 28 (score 33/100) |
| Access | 💳 Checked: not free |
| Verdict | Free signup claimed (unverified) |
| Type | Direct host |
| What's free / limits | Homepage says "Sign up to use a pretty good LLM as much as you want, for free" (age of claim unknown). |
| Sign-up / card | Account |
| Paid pricing | MythoMax $0.12/$0.20 per M; Magnum 72B v4 $1/$2 per M (public list) |
| Base URL | `https://neuro.mancer.tech/oai/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 0 uncensored/abliterated + 2 roleplay/low-refusal of 12 listed |
| Website | [https://mancer.tech/](https://mancer.tech/) |
| Get a key / sign up | [https://mancer.tech/](https://mancer.tech/) |
| Last verified | 2026-12-11 |

## Uncensored models offered (examples)

- `mythomax`
- `magnum-72b-v4`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://neuro.mancer.tech/oai/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="mythomax",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 12/40 | Uncensored breadth 3/25 | API usability 12/15 | Verified live 6/10 | Limits 0/10

## Verification notes (2026-12-11)

Live 2026-12-11: /oai/v1/models lists 12 models (MythoMax, Magnum 72B v4 ...).


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
