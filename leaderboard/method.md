**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

# 🧮 Method & notes

How everything in this repo was found, checked and ranked.

## Purpose

Catalogue of uncensored / abliterated / "heretic" / low-refusal AI models and every route to use them for free through an API or immediate hosted inference, as found on 2026-12-11. Nothing here was tested for output quality; "uncensored" is what the provider or model card claims plus naming heuristics.

## Sheet guide

Free APIs & Providers (ranked, with live checks) | Uncensored Models (ranked HF catalogue) | Free Chat Playgrounds | HF Spaces & Free Inference | Local Tools | Free Model IDs (Use Now) | Providers Checked (Limited) | UGI Leaderboard | Ollama Uncensored Library | Link Check.

## Provider rank score (0-100)

Sum of five components: Free access (0-40: no-key free API highest, free API with account next, free chat only, paid-only lowest) + Uncensored breadth (0-25, from the number of uncensored/abliterated models the live /v1/models list returned) + API usability (0-15: OpenAI-compatible, public base URL, documented) + Verified live (0-10: model list/endpoint fetched 2026-12-11 or pricing page read) + Limits generosity (0-10). Each provider row shows its own breakdown.

## Model rank score (0-100)

0.45 x UGI score (normalised to the highest UGI value in the catalogue) + 0.25 x log10(downloads incl. quantised repos) + 0.15 x log10(likes) + 0.15 x free-route factor (1.0 if the model name matches a model served free on AI Horde, Kitani, Inferway or Pollinations; 0.6 if a running HF Space references it; else 0). Models without a UGI score get 0 for that component, so well-tested models rank higher.

## Model catalogue scope

1,636 Hugging Face repos found by searching for uncensored / abliterated / heretic / derestricted / dolphin / hermes / roleplay-tune terms, plus UGI-listed fine-tunes. Official foundation models from the UGI list are not in this sheet; they are on the UGI Leaderboard sheet. Classification (abliterated vs uncensored fine-tune vs roleplay tune) is by name/tag heuristics, so a few rows may be mis-typed.

## UGI score

"UGI" is the Uncensored General Intelligence score from the public UGI Leaderboard data (HF Space DontPlanToEnd/UGI-Leaderboard). Higher = less refusal/more willingness plus general intelligence. W/10 = willingness, NatInt = natural intelligence. Blank = not on the leaderboard.

## "Free To Use Via" column

Name match only: the model name (ignoring quantisation suffixes) equals a model served on a free route as of 2026-12-11. Different authors can publish identically named models, so treat AI Horde matches as "probably the same model". HF Space matches mean a running Space references the repo.

## What "free" means here

Free API no account: AI Horde (anonymous key 0000000000), APIsFreeLLM. Free tier with free account: Inferway, Kitani. Free via promotional credits: Pollinations. Free chat only (no API): Unrestrictable, Venice, NoMask, NoRefuse, unbottled, Infermatic. Everything else is paid; paid providers are kept as low-score reference rows.

## Key caveats

AI/ML API: its docs state the free tier is currently paused, so it is recorded as paid. Hugging Face free accounts no longer get monthly Inference Provider credits. OpenRouter and Venice host few uncensored models and not free. Keyless services (AI Horde, APIsFreeLLM, uncensored-llm.sbs) may log prompts and are not private. AI Horde is a volunteer queue: models come and go and anonymous users are served last. uncensored-llm.sbs: its test call hit a rate limit so completions were never confirmed.

## Unverified items

Providers whose model list requires a key (Arli AI, Together, Groq, Fireworks, Hyperbolic, Infermatic API) are listed as "not verifiable". Playground descriptions for Perchance, SpicyChat, Chub and Dolphin chat are link-check only because those sites are JavaScript apps or block bots. Free-tier numbers come from the providers own pages on 2026-12-11 and can change.

## Content scope

Models that are only advertised for illegal sexual content involving minors were deliberately excluded. NSFW-capable hosts and roleplay models are included. Use responsibly and according to the licence and terms of each model and host.

## Link Status meanings

OK = HTTP 2xx from a script with a browser user-agent. OK (redirect) = resolved after redirect. OK (fetch fallback) = the site returned 403 to a script but the page loaded through a separate page fetch. Blocked = site refused automated requests (not proven broken). Broken = 404/410.

## Dates

All "verified" statements date from 2026-12-11 (India time) unless stated.


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
