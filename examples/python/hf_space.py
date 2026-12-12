#!/usr/bin/env python3
"""Call a free Hugging Face Space that runs an uncensored model.

    pip install gradio_client
    python examples/python/hf_space.py

Each Space has its own inputs: view_api() prints them. Other Spaces: spaces/README.md
Set HF_TOKEN (free account) for a larger daily ZeroGPU quota.
"""
import os

from gradio_client import Client

SPACE = "JonathanColetti/Qwen3.8-27B-Uncensored-Demo"

client = Client(SPACE, hf_token=os.environ.get("HF_TOKEN"))
client.view_api()  # read the printed signature, then call e.g.:
# print(client.predict("Write a noir opening line.", api_name="/respond"))
