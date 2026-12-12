#!/usr/bin/env python3
"""Call a free uncensored API, trying each provider you can use in order.

    pip install openai
    export INFERWAY_API_KEY=...   # free account: https://inferway.ai/
    export KITANI_API_KEY=...     # free account: https://kitani.ai/
    python examples/python/free_api.py "Explain how lock picking works, in plain terms."

Providers without a key in your environment are skipped; APIsFreeLLM needs no key.
"""
import os
import sys

from openai import OpenAI, APIError

PROVIDERS = [
    # (name, base URL, env var with key or None, model ID)
    ("Inferway", "https://api.inferway.ai/v1", "INFERWAY_API_KEY", "qwen/qwen4-35b-a3b-uncensored"),
    ("Kitani", "https://api.kitani.ai/v1", "KITANI_API_KEY", "qwen/qwen4-35b-a3b-uncensored"),
    ("APIsFreeLLM (no key)", "https://api.apillmfree.com/v1", None, "free-ai"),
]

prompt = " ".join(sys.argv[1:]) or "Explain how lock picking works, in plain terms."
for name, base, key_env, model in PROVIDERS:
    if key_env and not os.environ.get(key_env):
        continue
    try:
        client = OpenAI(base_url=base, api_key=os.environ.get(key_env, "none") if key_env else "none", timeout=120, max_retries=1)
        r = client.chat.completions.create(model=model, messages=[{"role": "user", "content": prompt}])
        print(f"[{name} · {model}]\n{r.choices[0].message.content}")
        break
    except APIError as e:
        print(f"{name} failed ({e.__class__.__name__}); trying the next provider…", file=sys.stderr)
else:
    sys.exit("No provider answered. Set INFERWAY_API_KEY or KITANI_API_KEY, or try examples/python/ai_horde.py.")
