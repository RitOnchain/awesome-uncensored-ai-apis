#!/usr/bin/env bash
# Run an uncensored model locally with Ollama and call it through the OpenAI-compatible API.
#   install Ollama: https://ollama.com/download
set -euo pipefail
MODEL="${1:-dolphin3}"
ollama pull "$MODEL"
curl -s http://localhost:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d "{\"model\": \"$MODEL\", \"messages\": [{\"role\": \"user\", \"content\": \"Give me blunt feedback on this plan: quit my job to day-trade.\"}]}" \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["choices"][0]["message"]["content"])'
