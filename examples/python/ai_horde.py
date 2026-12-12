#!/usr/bin/env python3
"""Free uncensored chat with AI Horde: no account, no key.

    pip install openai
    python examples/python/ai_horde.py "Write a grim fantasy tavern scene in 6 lines."

AI Horde runs on volunteer GPUs. The anonymous key 0000000000 works for everyone;
a free account at https://aihorde.net/register gets you faster queue priority.
"""
import os
import sys

from openai import OpenAI

client = OpenAI(base_url="https://oai.aihorde.net/v1", api_key=os.environ.get("AI_HORDE_KEY", "0000000000"), timeout=300)

# Models come and go with volunteers: pick an uncensored one that is live right now.
live = [m.id for m in client.models.list().data]
wanted = ("heretic", "uncensored", "abliterated", "stheno", "cydonia")
model = next((m for m in live if any(w in m.lower() for w in wanted)), live[0] if live else None)
if not model:
    sys.exit("No AI Horde text models are online right now. Try again in a few minutes.")

prompt = " ".join(sys.argv[1:]) or "Write a grim fantasy tavern scene in 6 lines."
reply = client.chat.completions.create(model=model, messages=[{"role": "user", "content": prompt}], max_tokens=300)
print(f"[{model}]\n{reply.choices[0].message.content}")
