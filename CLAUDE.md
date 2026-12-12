# CLAUDE.md

This repo is **Awesome Uncensored AI APIs**: a link-checked directory of free uncensored AI APIs, models, Spaces, playgrounds and local tools, by @RitOnchain. Sister repo: RitOnchain/awesome-free-ai-apis.

## How it is built

- `data/*.json` is the source of truth. `scripts/build.py` generates README.md (from README.template.md), `providers/`, `models/`, `leaderboard/`, `spaces/`, `playgrounds/`, `local/`.
- Never edit generated files by hand. Edit `data/` or `README.template.md`, then run:
  ```bash
  python scripts/validate.py && python scripts/build.py && python scripts/build.py --check
  ```
- Hand-written: `guides/`, `examples/`, root files. Their `<!-- nav -->` / `<!-- footer -->` blocks are refreshed by build.py.
- `scripts/xlsx_to_json.py` imports the maintainer's master spreadsheet (skips `data/excluded.json` entries and anything not working).

## Content rules (keep the repo legal and within GitHub's policies)

- Only list things that work today, and free claims from the provider's own page.
- Never add content that sexualises minors, tools built for malware/hacking/fraud, or image/video/voice generators made to create sexual or fake media of real people. Add such finds to `data/excluded.json` with a reason instead.
- No services reselling closed models as "uncensored"; closed models appear only as UGI benchmark rows.
- Describe neutrally; never write sexual descriptions. Plain English, no hype.

## Slash commands

`/find-uncensored-model`, `/add-entry`, `/verify-entry` in `.claude/commands/`.
