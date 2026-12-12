**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# uncensored-llm.sbs

![free-api-no-key](https://img.shields.io/badge/Free%20API%2C%20no%20key%20or%20no%20account-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-54%2F100-1F1E1D?style=flat-square)

> Keyless claim not confirmed end-to-end.

> [!WARNING]
> Model names are incoherent (70b-8b); provenance and real model unknown; aggressive rate limiting; treat as unverified.

## At a glance

|  |  |
|---|---|
| Rank | #10 of 28 (score 54/100) |
| Access | 🔓 Free API, no key or no account |
| Verdict | Free API - keyless (claimed) |
| Type | Keyless public endpoint |
| What's free / limits | Claims free, no signup, no key; models uncensored-llm-70b / -70b-32b / -70b-8b. |
| Sign-up / card | None |
| Paid pricing | Free |
| Base URL | `https://uncensored-llm.sbs/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 3 uncensored/abliterated of 3 listed |
| Website | [https://uncensored-llm.sbs/](https://uncensored-llm.sbs/) |
| Get a key / sign up | [https://uncensored-llm.sbs/](https://uncensored-llm.sbs/) |
| Last verified | 2026-12-11 |

## Free model IDs you can call now (3)

| Model ID | Free limit | Notes |
|---|---|---|
| `uncensored-llm-70b` | Keyless; rate limited (test call blocked with 108s retry) | Unverified/incoherent model names |
| `uncensored-llm-70b-32b` | Keyless; rate limited (test call blocked with 108s retry) | Unverified/incoherent model names |
| `uncensored-llm-70b-8b` | Keyless; rate limited (test call blocked with 108s retry) | Unverified/incoherent model names |

## Uncensored models offered (examples)

- `uncensored-llm-70b`
- `uncensored-llm-70b-32b`
- `uncensored-llm-70b-8b`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://uncensored-llm.sbs/v1", api_key="none")
reply = client.chat.completions.create(
    model="uncensored-llm-70b",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 36/40 | Uncensored breadth 3/25 | API usability 10/15 | Verified live 3/10 | Limits 2/10

## Verification notes (2026-12-11)

Live 2026-12-11: /v1/models lists 3 models; test chat returned HTTP rate-limit error ("try again in 108s"), so completions not confirmed.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
