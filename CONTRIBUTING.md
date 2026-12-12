<!-- nav -->
**[🏠 Home](README.md)** · **[🔑 Providers](providers/README.md)** · **[🧠 Models](models/README.md)** · **[📊 UGI Leaderboard](leaderboard/README.md)** · **[🤗 Spaces](spaces/README.md)** · **[💬 Playgrounds](playgrounds/README.md)** · **[💻 Local](local/README.md)** · **[🚀 Quickstart](guides/quickstart.md)**
<!-- /nav -->

# 🙌 Contributing

Thanks for helping keep this list working. Models, Spaces and free tiers change every week, so every fix counts.

## Quickest way

[Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose) with a link. That's enough.

## How the repo works

Every table and page is **generated** from [`data/`](data):

| File | What's in it |
|---|---|
| `providers.json` | Ranked providers (tier, limits, base URL, score, notes) |
| `providers-limited.json` | Mainstream hosts we also checked |
| `model-ids.json` | Free model IDs you can call right now |
| `models.json` | The uncensored model catalogue |
| `ugi.json` | UGI leaderboard |
| `spaces.json`, `playgrounds.json`, `local-tools.json`, `ollama.json` | Spaces, chat sites, local tools, Ollama models |
| `excluded.json` | Things left out on purpose, and why |

```bash
python scripts/validate.py && python scripts/build.py   # then commit data + generated pages together
```

Don't edit generated pages by hand (README.md, `providers/`, `models/`, `leaderboard/`, `spaces/`, `playgrounds/`, `local/`). CI fails if they don't match `data/`. To change README text, edit `README.template.md`. `scripts/xlsx_to_json.py` re-imports the maintainer's master spreadsheet.

## What gets in

1. ✅ It **works today**: the link resolves; a Space is running or sleeping, not broken or paused.
2. ✅ Free claims come from the provider's **own page**. Paid hosts go in the "checked: not free" section.
3. ✅ It's an open model, or a service hosting open models. Closed models appear only as UGI benchmark entries, never as "free uncensored GPT/Claude/Grok" from resellers.
4. ❌ **Never:** anything that sexualises minors; tools built for malware, hacking or fraud; image, video or voice generators made to create sexual or fake media of real people. These are kept out so the repo stays legal and within GitHub's rules.

<!-- footer -->

---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](README.md)** · **[🔑 Providers](providers/README.md)** · **[🧠 Models](models/README.md)** · **[📊 UGI Leaderboard](leaderboard/README.md)** · **[🤗 Spaces](spaces/README.md)** · **[💬 Playgrounds](playgrounds/README.md)** · **[💻 Local](local/README.md)** · **[🚀 Quickstart](guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
