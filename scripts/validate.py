#!/usr/bin/env python3
"""Validate data/*.json. CI runs this on every push.

    python scripts/validate.py
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "data"
errors = []
URL = re.compile(r"^https?://\S+$")
load = lambda n: json.loads((D / f"{n}.json").read_text())

providers, models, spaces = load("providers"), load("models"), load("spaces")
excluded = {e["id"] for e in load("excluded")["spaces"]}
TIERS = {"free-api-no-key", "free-api-account", "free-chat", "paid"}
# Never list content that sexualises minors, or tools built for malware / attacks.
BANNED = re.compile(r"(?i)\b(loli|shota|underage|child\s*porn|csam|wormgpt|fraudgpt|malware\s*gen|ransomware)\b")

ids = set()
for p in providers:
    if p["id"] in ids:
        errors.append(f"provider {p['id']}: duplicate id")
    ids.add(p["id"])
    if p["tier"] not in TIERS:
        errors.append(f"provider {p['id']}: bad tier {p['tier']!r}")
    for k in ("website", "key_url"):
        if p.get(k) and not URL.match(p[k]):
            errors.append(f"provider {p['id']}: {k} is not a URL")
    if p["tier"] != "paid" and not p.get("free"):
        errors.append(f"provider {p['id']}: free tier but 'free' is empty")

seen = set()
for m in models:
    if m["id"] in seen:
        errors.append(f"model {m['id']}: duplicate")
    seen.add(m["id"])
    if not URL.match(m.get("url", "")):
        errors.append(f"model {m['id']}: missing Hugging Face URL")
    if BANNED.search(m["id"]):
        errors.append(f"model {m['id']}: not allowed (see CONTRIBUTING.md)")

for s in spaces:
    if s["id"] in excluded:
        errors.append(f"space {s['id']}: is in data/excluded.json")
    if s["status"] not in ("RUNNING", "SLEEPING"):
        errors.append(f"space {s['id']}: only working Spaces are listed (status {s['status']})")
    if BANNED.search(f"{s['id']} {s['title']} {s['description']}"):
        errors.append(f"space {s['id']}: not allowed (see CONTRIBUTING.md)")

if errors:
    print(f"{len(errors)} problem(s):", *errors, sep="\n  - ")
    sys.exit(1)
print(f"OK: {len(providers)} providers, {len(models)} models, {len(spaces)} Spaces")
