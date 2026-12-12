---
description: Add a new free uncensored API, model, Space or playground
argument-hint: <url>
---

Add this to the repo: $ARGUMENTS

1. Fetch it and confirm it works today and what is free, from the official page.
2. Check the rules in CONTRIBUTING.md ("What gets in"). If it breaks one, add it to `data/excluded.json` with a reason instead and tell me.
3. Add it to the right `data/*.json` file in the same format as the existing entries (today's date where there is one).
4. Run `python scripts/validate.py && python scripts/build.py` and show me the changed page.
