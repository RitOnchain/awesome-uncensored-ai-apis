**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# AI Horde

![free-api-no-key](https://img.shields.io/badge/Free%20API%2C%20no%20key%20or%20no%20account-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-83%2F100-1F1E1D?style=flat-square)

> Only large-scale option that is free, keyless and hosts many uncensored/heretic models right now.

> [!WARNING]
> Queue-based, variable latency; models come and go with volunteer workers; prompts are processed by third-party volunteers (not private).

## At a glance

|  |  |
|---|---|
| Rank | #1 of 28 (score 83/100) |
| Access | 🔓 Free API, no key or no account |
| Verdict | Free API - no account needed |
| Type | Community volunteer network (free) |
| What's free / limits | Fully free. Anonymous key 0000000000 works; registered users earn kudos for queue priority. No fixed cap (volunteer capacity); anonymous users share one concurrency limit and are served last. |
| Sign-up / card | None for anonymous key; free account optional (no card, no phone) |
| Paid pricing | Free |
| Base URL | `https://oai.aihorde.net/v1` |
| OpenAI-compatible | Yes (OpenAI-compatible front; native API at https://aihorde.net/api/v2) |
| Uncensored models (live list) | 8 uncensored/abliterated + 5 roleplay/low-refusal of 33 listed |
| Website | [https://aihorde.net/](https://aihorde.net/) |
| Get a key / sign up | [https://aihorde.net/register](https://aihorde.net/register) |
| Last verified | 2026-12-11 |

## Free model IDs you can call now (13)

| Model ID | Free limit | Notes |
|---|---|---|
| `koboldcpp/Cydonia-24B-v4.3-heretic-v2.Q4_K_M` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/G4-MeroMero-26B-A4B-it-uncensored-heretic` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/gemma-4-31B-it-heretic` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/debug-Gemma-4-E2B-it-ARA-Abliterated.i1` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/Cydonia-24B-v4.3-heretic-Q4_K_M` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/gemma-4-26B-A4B-it-uncensored-heretic` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/Gemma-4-E4B-it-Ultra-Uncensored-Heretic` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/Qwen3.5-35B-A3B-heretic-v2` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `aphrodite/TheDrummer/Skyfall-31B-v4.2` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/L3-8B-Stheno-v3.2-Q4_K_S` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/L3-8B-Stheno-v3.2` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/L3-8B-Lunaris-v1.i1-Q4_K_M` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |
| `koboldcpp/L3-8B-Stheno-v3.2-Q8_0` | Free; anonymous key 0000000000; queue-based | Worker-hosted; availability varies minute to minute |

## Uncensored models offered (examples)

- `koboldcpp/Cydonia-24B-v4.3-heretic-v2.Q4_K_M`
- `koboldcpp/G4-MeroMero-26B-A4B-it-uncensored-heretic`
- `koboldcpp/gemma-4-31B-it-heretic`
- `koboldcpp/debug-Gemma-4-E2B-it-ARA-Abliterated.i1`
- `koboldcpp/Cydonia-24B-v4.3-heretic-Q4_K_M`
- `koboldcpp/gemma-4-26B-A4B-it-uncensored-heretic`
- `koboldcpp/Gemma-4-E4B-it-Ultra-Uncensored-Heretic ...`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://oai.aihorde.net/v1", api_key="0000000000")
reply = client.chat.completions.create(
    model="koboldcpp/Cydonia-24B-v4.3-heretic-v2.Q4_K_M",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 40/40 | Uncensored breadth 15/25 | API usability 12/15 | Verified live 10/10 | Limits 6/10

## Verification notes (2026-12-11)

Live 2026-12-11: /v1/models returned 33 text models incl. 8 heretic/uncensored and 5 roleplay finetunes; heartbeat OK; official docs confirm anonymous key 0000000000.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
