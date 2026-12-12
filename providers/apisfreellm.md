**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# APIsFreeLLM (apillmfree.com)

![free-api-no-key](https://img.shields.io/badge/Free%20API%2C%20no%20key%20or%20no%20account-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-77%2F100-1F1E1D?style=flat-square)

> Zero-friction keyless endpoint; live-tested.

> [!WARNING]
> Provider logs IP, UA and request sizes; responses embed promotional "related_apis" fields; no SLA. Treat prompts as public.

## At a glance

|  |  |
|---|---|
| Rank | #3 of 28 (score 77/100) |
| Access | 🔓 Free API, no key or no account |
| Verdict | Free API - no key, no signup |
| Type | Keyless public endpoint |
| What's free / limits | No key. Model "free-ai" (~35B uncensored fine-tune per provider). Per IP: 1 req/s (burst 3), 2 parallel, 10,000 requests or 10M tokens/day; 32K context. |
| Sign-up / card | None |
| Paid pricing | Free |
| Base URL | `https://api.apillmfree.com/v1` |
| OpenAI-compatible | Yes (chat completions, completions, models) |
| Uncensored models (live list) | 0 uncensored/abliterated of 1 listed |
| Website | [https://apillmfree.com/](https://apillmfree.com/) |
| Get a key / sign up | [https://apillmfree.com/](https://apillmfree.com/) |
| Last verified | 2026-12-11 |

## Free model IDs you can call now (1)

| Model ID | Free limit | Notes |
|---|---|---|
| `free-ai` | No key. Model "free-ai" (~35B uncensored fine-tune per provider). Per IP: 1 req/s (burst 3), 2 parallel, 10,000 requests or 10M tokens/day; 32K context. | Live-tested |

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.apillmfree.com/v1", api_key="none")
reply = client.chat.completions.create(
    model="free-ai",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 40/40 | Uncensored breadth 4/25 | API usability 14/15 | Verified live 10/10 | Limits 9/10

## Verification notes (2026-12-11)

Live 2026-12-11: sent a 1-word test prompt to /v1/chat/completions, got a valid answer ("OK"); /v1/models lists free-ai.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
