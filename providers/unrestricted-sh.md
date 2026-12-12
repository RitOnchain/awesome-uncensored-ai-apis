**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# unrestricted.sh

![paid](https://img.shields.io/badge/Checked%3A%20not%20free-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-30%2F100-1F1E1D?style=flat-square)

> Very cheap Qwen4 uncensored.

> [!WARNING]
> Not free.

## At a glance

|  |  |
|---|---|
| Rank | #26 of 28 (score 30/100) |
| Access | 💳 Checked: not free |
| Verdict | Paid |
| Type | Direct host |
| What's free / limits | No free tier found. |
| Sign-up / card | Account |
| Paid pricing | Qwen4 35B-A3B Uncensored $0.05/$0.16 per M |
| Base URL | `https://unrestricted.sh/v1` |
| OpenAI-compatible | Yes |
| Uncensored models (live list) | 4 uncensored/abliterated of 5 listed |
| Website | [https://unrestricted.sh/](https://unrestricted.sh/) |
| Get a key / sign up | [https://unrestricted.sh/](https://unrestricted.sh/) |
| Last verified | 2026-12-11 |

## Free model IDs you can call now (5)

| Model ID | Free limit | Notes |
|---|---|---|
| `abliterated-model` | 10 free turns/day no account; +10 messages/day with free account | Named models are those cited on the chat page |
| `abliterated-model-large` | 10 free turns/day no account; +10 messages/day with free account | Named models are those cited on the chat page |
| `abliterated-model-large-flash` | 10 free turns/day no account; +10 messages/day with free account | Named models are those cited on the chat page |
| `abliterated-model-large-v2` | 10 free turns/day no account; +10 messages/day with free account | Named models are those cited on the chat page |
| `(~200 models total marked "Free to try")` | 10 free turns/day no account; +10 messages/day with free account | Named models are those cited on the chat page |

## Uncensored models offered (examples)

- `glm-5.3-flash-uncensored`
- `deepseek-v4.1-flash-uncensored`
- `deepseek-v4.1-flash-uncensored-fast`
- `qwen4-35b-a3b-uncensored`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://unrestricted.sh/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="abliterated-model",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 0/40 | Uncensored breadth 6/25 | API usability 15/15 | Verified live 9/10 | Limits 0/10

## Verification notes (2026-12-11)

Live 2026-12-11: /v1/models 5 models (4 uncensored).


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
