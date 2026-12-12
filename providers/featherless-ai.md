**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# Featherless.ai

![paid](https://img.shields.io/badge/Checked%3A%20not%20free-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-37%2F100-1F1E1D?style=flat-square)

> Largest HF finetune catalogue incl. uncensored filter; paid.

> [!WARNING]
> Not free; public list shows only part of catalogue.

## At a glance

|  |  |
|---|---|
| Rank | #19 of 28 (score 37/100) |
| Access | 💳 Checked: not free |
| Verdict | Paid (subscription / PAYG) |
| Type | Direct host (HF long tail) |
| What's free / limits | No free tier found; plans/pay-as-you-go from $5 credit. Has an "Uncensored LLMs" filter in its catalog. |
| Sign-up / card | Account + plan |
| Paid pricing | Unlimited chat plan from $25/month (third-party listing) or PAYG |
| Base URL | `https://api.featherless.ai/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 2 uncensored/abliterated + 1 roleplay/low-refusal of 50 listed |
| Website | [https://featherless.ai/](https://featherless.ai/) |
| Get a key / sign up | [https://featherless.ai/pricing](https://featherless.ai/pricing) |
| Last verified | 2026-12-11 |

## Uncensored models offered (examples)

- `OBLITERATUS/Qwen3.8-27B-OBLITERATED`
- `huihui-ai/Huihui-Qwen3.8-27B-abliterated`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.featherless.ai/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="OBLITERATUS/Qwen3.8-27B-OBLITERATED",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 0/40 | Uncensored breadth 15/25 | API usability 14/15 | Verified live 8/10 | Limits 0/10

## Verification notes (2026-12-11)

Live 2026-12-11: /v1/models returned 50 public entries incl. huihui-ai abliterated and OBLITERATUS models; docs page shows PAYG credit model.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
