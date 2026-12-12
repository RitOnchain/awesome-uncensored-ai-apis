**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# OpenRouter

![paid](https://img.shields.io/badge/Checked%3A%20not%20free-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-40%2F100-1F1E1D?style=flat-square)

> Best-known router; uncensored options paid only.

> [!WARNING]
> Venice Uncensored previously free; not free now.

## At a glance

|  |  |
|---|---|
| Rank | #17 of 28 (score 40/100) |
| Access | 💳 Checked: not free |
| Verdict | No free uncensored model; paid cheap |
| Type | Router |
| What's free / limits | Free (:free) models exist (14 today: Gemma 4, Nemotron, etc.) but none are uncensored. Uncensored/low-refusal paid models: Venice Uncensored (Dolphin Mistral 24B Venice Edition) $0.20/$0.90, Cydonia 24B v4.1, Skyfall 36B, UnslopNemo 12B, Lunaris 8B, MythoMax 13B, Hermes 4 405B. |
| Sign-up / card | Account; no card for :free models |
| Paid pricing | Per-token |
| Base URL | `https://openrouter.ai/api/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 1 uncensored/abliterated + 7 roleplay/low-refusal of 464 listed |
| Website | [https://openrouter.ai/](https://openrouter.ai/) |
| Get a key / sign up | [https://openrouter.ai/keys](https://openrouter.ai/keys) |
| Last verified | 2026-12-11 |

## Uncensored models offered (examples)

- `cognitivecomputations/dolphin-mistral-24b-venice-edition`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="cognitivecomputations/dolphin-mistral-24b-venice-edition",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 5/40 | Uncensored breadth 10/25 | API usability 15/15 | Verified live 10/10 | Limits 0/10

## Verification notes (2026-12-11)

Live 2026-12-11: /api/v1/models 464 models; zero free models match uncensored/RP names; free limits 20 req/min, 50/day (1,000/day after $10 credit) confirmed on docs.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
