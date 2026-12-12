<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**
<!-- /nav -->

# 🚀 Quickstart: your first uncensored API call in 2 minutes

Every free API below speaks the **OpenAI Chat Completions** format, so the same code works everywhere. Only three things change: **base URL**, **key** and **model ID**.

```bash
pip install openai
```

## Option 1: no sign-up at all

### AI Horde (anonymous key)

A volunteer GPU network. The key `0000000000` works for anyone, so no account is needed. Replies can be slow because anonymous users are served last.

```python
from openai import OpenAI

client = OpenAI(base_url="https://oai.aihorde.net/v1", api_key="0000000000")
reply = client.chat.completions.create(
    model="koboldcpp/gemma-4-31B-it-heretic",   # see models/use-now.md for what's up right now
    messages=[{"role": "user", "content": "Write a grim fantasy tavern scene in 6 lines."}],
    max_tokens=300,
)
print(reply.choices[0].message.content)
```

Models on AI Horde come and go with volunteers. List the current ones with `client.models.list()` or see [model IDs to use now](../models/use-now.md). A free [AI Horde account](https://aihorde.net/register) earns "kudos" for faster queue priority.

### APIsFreeLLM (no key)

```python
client = OpenAI(base_url="https://api.apillmfree.com/v1", api_key="none")
reply = client.chat.completions.create(model="free-ai", messages=[{"role": "user", "content": "hello"}])
```

Limits per IP: 1 request/second, 10,000 requests or 10M tokens a day, 32K context. It logs IP addresses and adds promotional links to replies. [Details](../providers/apisfreellm.md)

## Option 2: free account, bigger quota

| Provider | Free allowance | Base URL | Model ID |
|---|---|---|---|
| [Inferway](../providers/inferway.md) | 2M tokens/day (Qwen4 35B), 600K/day (Qwen3.8 27B) | `https://api.inferway.ai/v1` | `qwen/qwen4-35b-a3b-uncensored` |
| [Kitani](../providers/kitani.md) | 200 requests/day, 20/minute | `https://api.kitani.ai/v1` | `qwen/qwen4-35b-a3b-uncensored` |

```python
import os
client = OpenAI(base_url="https://api.inferway.ai/v1", api_key=os.environ["INFERWAY_API_KEY"])
reply = client.chat.completions.create(model="qwen/qwen4-35b-a3b-uncensored",
                                       messages=[{"role": "user", "content": "hello"}])
```

## Option 3: a free Hugging Face Space

```bash
pip install gradio_client
```

```python
from gradio_client import Client

client = Client("JonathanColetti/Qwen3.8-27B-Uncensored-Demo")
print(client.view_api())                      # shows each endpoint and its inputs
```

[All 88 Spaces with their endpoints →](../spaces/README.md)

## Option 4: run it on your own computer

```bash
ollama run dolphin3
```

No limits, fully private. [Local guide](../local/README.md) · [Which model fits my machine?](choosing-a-model.md)

## Tips

- **Models disappear.** Free hosts rotate models often. Call `GET /models` first, then pick from what's live.
- **Use a system prompt** to set tone and persona. Uncensored models follow instructions more literally.
- **Keep secrets out of free endpoints.** See [Privacy & safety](privacy-and-safety.md).
- **Need censored-but-free APIs too?** 89 more providers are in [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis).

<!-- footer -->

---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
