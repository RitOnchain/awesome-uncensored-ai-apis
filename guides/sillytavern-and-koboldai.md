<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**
<!-- /nav -->

# 🎭 SillyTavern & KoboldAI: character chat on free APIs

Character-chat front-ends give you personas, memory, lorebooks and group chats. They don't host models themselves: you connect them to an API. All the free APIs in this repo work.

## KoboldAI Lite: zero setup

Open **[lite.koboldai.net](https://lite.koboldai.net/)** in a browser. It runs on [AI Horde](../providers/ai-horde.md) by default, so it's free with no account. Pick a model from the list (the "heretic" and "uncensored" Gemma 4 / Cydonia models are usually there) and start chatting.

## SillyTavern: the full-featured option

[SillyTavern](https://github.com/SillyTavern/SillyTavern) is free and open source and runs on your computer (Windows, macOS, Linux, Android via Termux).

```bash
git clone https://github.com/SillyTavern/SillyTavern -b release
cd SillyTavern && ./start.sh        # Windows: Start.bat
```

Then open the **API Connections** panel (the plug icon) and pick one of these:

| Free source | API type | Settings |
|---|---|---|
| **AI Horde** | AI Horde | API key `0000000000` (or your own for priority), then tick the models you want |
| **Inferway** | Chat Completion → Custom (OpenAI-compatible) | URL `https://api.inferway.ai/v1`, your free key, model `qwen/qwen4-35b-a3b-uncensored` |
| **Kitani** | Chat Completion → Custom (OpenAI-compatible) | URL `https://api.kitani.ai/v1`, your free key, model `qwen/qwen4-35b-a3b-uncensored` |
| **Ollama (local)** | Text Completion → Ollama | URL `http://127.0.0.1:11434`, pick any pulled model |
| **KoboldCpp (local)** | Text Completion → KoboldCpp | URL `http://127.0.0.1:5001` |

## JanitorAI, Chub and other web apps

Most character sites let you add a **custom OpenAI-compatible proxy** in their API settings. Use the same three values as above: base URL, key, model ID. Free daily limits still apply, and a busy character chat can use up 200 requests/day quickly.

## Tips for better roleplay

- Pick a **roleplay fine-tune** for prose and an **abliterated** model for raw intelligence. See [Choosing a model](choosing-a-model.md).
- Keep context modest (8-16K) on free APIs so replies stay fast.
- AI Horde is queue-based, so set a long timeout in your client.
- Adult content is for adults (18+) and must stay legal: fictional, consenting adult characters only.

<!-- footer -->

---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
