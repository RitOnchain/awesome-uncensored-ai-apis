**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# Pollinations.ai

![free-api-account](https://img.shields.io/badge/Free%20API%20with%20a%20free%20account-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-57%2F100-1F1E1D?style=flat-square)

> Free credits route to a few community uncensored models.

> [!WARNING]
> Exact free allowance for these community models not verified; community models are third-party hosted and may vanish.

## At a glance

|  |  |
|---|---|
| Rank | #10 of 29 (score 57/100) |
| Access | 🔑 Free API with a free account |
| Verdict | Free via Quest/Pollen credits (key needed) |
| Type | Open gateway (community models) |
| What's free / limits | Free "Quest" pollen balance earned by completing tasks / first API key reward; community-hosted uncensored models are priced in pollen. |
| Sign-up / card | Free account + API key (no card) |
| Paid pricing | Pollen priced (e.g. community Qwen3.8-27B-Uncensored 3 / 15 pollen per M tokens) |
| Base URL | `https://gen.pollinations.ai/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 2 uncensored/abliterated + 1 roleplay/low-refusal of 579 listed |
| Website | [https://pollinations.ai/](https://pollinations.ai/) |
| Get a key / sign up | [https://enter.pollinations.ai/](https://enter.pollinations.ai/) |
| Last verified | 2026-12-11 |

## Free model IDs you can call now (3)

| Model ID | Free limit | Notes |
|---|---|---|
| `community/tomdacatto/Qwen3.8-27B-Uncensored` | Paid from free Quest pollen balance (key required) | Allowance not verified |
| `community/tomdacatto/gemma-4-31B-it-uncensored` | Paid from free Quest pollen balance (key required) | Allowance not verified |
| `community/tomdacatto/Humanish-Roleplay-Llama-3.1-8B` | Paid from free Quest pollen balance (key required) | Allowance not verified |

## Uncensored models offered (examples)

- `community/tomdacatto/Qwen3.8-27B-Uncensored`
- `community/tomdacatto/gemma-4-31B-it-uncensored`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://gen.pollinations.ai/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="community/tomdacatto/Qwen3.8-27B-Uncensored",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 24/40 | Uncensored breadth 8/25 | API usability 13/15 | Verified live 8/10 | Limits 4/10

## Verification notes (2026-12-11)

Live 2026-12-11: /v1/models (579 entries) includes community/tomdacatto/Qwen3.8-27B-Uncensored, community/tomdacatto/gemma-4-31B-it-uncensored and Humanish-Roleplay-Llama-3.1-8B; homepage confirms free Quest credits.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
