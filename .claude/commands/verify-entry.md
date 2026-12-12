---
description: Re-check a provider or Space and update the data
argument-hint: <provider id or Space id>
---

Re-verify `$ARGUMENTS`.

1. Find it in `data/`. Fetch its official page (and `/v1/models` for APIs, or the Space page for Spaces).
2. Update the free tier, limits, models or status to match what the official source says now. Remove Spaces that are broken or paused; move providers that stopped being free to tier "paid".
3. Run `python scripts/validate.py && python scripts/build.py` and summarise what changed with source links.
