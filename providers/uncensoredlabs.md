**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# UncensoredLabs

![paid](https://img.shields.io/badge/Checked%3A%20not%20free-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-40%2F100-1F1E1D?style=flat-square)

> Abliterated DeepSeek/GLM/Kimi/Qwen; cheap.

> [!WARNING]
> Not free.

## At a glance

|  |  |
|---|---|
| Rank | #18 of 28 (score 40/100) |
| Access | 💳 Checked: not free |
| Verdict | Paid (prepaid from $3) |
| Type | Direct host |
| What's free / limits | No free tier found on site (prepaid). Free credits are not confirmed. |
| Sign-up / card | Account |
| Paid pricing | DeepSeek V4.1 Flash 1017 Abliterated $0.12/$0.45 per M |
| Base URL | `https://uncensoredlabs.dev/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 6 uncensored/abliterated of 9 listed |
| Website | [https://uncensoredlabs.dev/](https://uncensoredlabs.dev/) |
| Get a key / sign up | [https://uncensoredlabs.dev/](https://uncensoredlabs.dev/) |
| Last verified | 2026-12-11 |

## Free model IDs you can call now (3)

| Model ID | Free limit | Notes |
|---|---|---|
| `uncensored-llm-70b` | Keyless; rate limited (test call blocked with 108s retry) | Unverified/incoherent model names |
| `uncensored-llm-70b-32b` | Keyless; rate limited (test call blocked with 108s retry) | Unverified/incoherent model names |
| `uncensored-llm-70b-8b` | Keyless; rate limited (test call blocked with 108s retry) | Unverified/incoherent model names |

## Uncensored models offered (examples)

- `deepseek-v4.1-flash-1017-abliterated`
- `deepseek-v4.1-flash-abliterated-fast`
- `kimi-k3.1-pro-abliterated`
- `qwen4-35b-a3b-abliterated`
- `glm-5.3-abliterated`
- `glm-5.3-flash-abliterated`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://uncensoredlabs.dev/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="uncensored-llm-70b",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 4/40 | Uncensored breadth 12/25 | API usability 15/15 | Verified live 9/10 | Limits 0/10

## Verification notes (2026-12-11)

Live 2026-12-11: /v1/models 9 models (6 abliterated).


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
