**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**


# LegacyStore

![free-api-account](https://img.shields.io/badge/Free%20API%20with%20a%20free%20account-D97757?style=flat-square) ![score](https://img.shields.io/badge/rank_score-60%2F100-1F1E1D?style=flat-square)

> Seven abliterated GLM, DeepSeek, Kimi and Qwen models under one OpenAI-compatible key, with low per-token pricing and a one-time $0.20 trial key.

> [!WARNING]
> Trial credit is one-time ($0.20 after linking Telegram), not an ongoing free tier; 30 requests/min per key; max_tokens is clamped to 8192. Model availability and output quality depend on the upstream model pool.

## At a glance

|  |  |
|---|---|
| Rank | #9 of 29 (score 60/100) |
| Access | 🔑 Free API with a free account |
| Verdict | Free API trial credit (one-time $0.20); paid pay-as-you-go |
| Type | Gateway / router for abliterated open-weight models |
| What's free / limits | One-time $0.20 trial API credit after linking Telegram (no deposit, once per account); keyless Qwen4 35B demo limited to 12 requests/hour per IP. Ongoing API usage is paid pay-as-you-go. |
| Sign-up / card | Account + Telegram link for the trial; no card required |
| Paid pricing | From $0.06 in / $0.17 out per 1M (Qwen4 35B Abliterated); DeepSeek V4.1 Flash $0.11/$0.40 |
| Base URL | `https://legacystore.store/v1` |
| OpenAI-compatible | Yes (+ Anthropic Messages API at /v1/messages) |
| Uncensored models (live list) | 7 uncensored/abliterated of 7 listed |
| Website | [https://legacystore.store/](https://legacystore.store/) |
| Get a key / sign up | [https://legacystore.store/en/llm](https://legacystore.store/en/llm) |
| Last verified | 2026-12-31 |

## Uncensored models offered (examples)

- `deepseek-v4.1-flash-abliterated`
- `qwen4-35b-abliterated`
- `glm-5.3-flash-abliterated`
- `deepseek-v4.1-flash-abliterated-fast`
- `glm-5.3-abliterated`
- `kimi-k3.1-pro-abliterated`
- `glm-5.4-abliterated`

## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://legacystore.store/v1", api_key=os.environ["API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-v4.1-flash-abliterated",
    messages=[{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}],
)
print(reply.choices[0].message.content)
```

## How it was scored

Free access 20/40 | Uncensored breadth 12/25 | API usability 15/15 | Verified live 9/10 | Limits 4/10

## Verification notes (2026-12-31)

Live 2026-12-31: authenticated GET /v1/models returned 7 abliterated models; POST /v1/chat/completions returned 200 with usage; streaming returned SSE deltas, [DONE], and usage when stream_options.include_usage=true; one native tool-calling probe returned tool_calls. Unauthenticated /v1/models returns 401. Trial and pricing terms read from https://legacystore.store/en/llm.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
