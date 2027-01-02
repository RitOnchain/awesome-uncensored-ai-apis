**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

# 💻 Run uncensored models locally (14 tools, 92 Ollama models)

Free, private, no limits, nothing leaves your computer. This is the most reliable way to use uncensored models.

| Tool | Type | How it helps | Cost | Notes |
|---|---|---|---|---|
| **[Ollama](https://ollama.com/)** | Local runner + library | Pull community uncensored/abliterated models (dolphin-mixtral, dolphin-llama3, llama2-uncensored,… | Free, open source | ollama run <model> ; library at https://ollama.com/library |
| **[LM Studio](https://lmstudio.ai/)** | Desktop GUI | Search/download GGUF uncensored models from Hugging Face; built-in OpenAI-compatible local server | Free | Closed-source app |
| **[llama.cpp](https://github.com/ggml-org/llama.cpp)** | C/C++ engine | Runs any GGUF (incl. abliterated quants); llama-server exposes OpenAI-compatible API | Free, open source | Base engine under most local tools |
| **[KoboldCpp](https://github.com/LostRuins/koboldcpp)** | Single-file GGUF runner | Storytelling/roleplay focus, OpenAI-compatible API, can serve to AI Horde as a worker | Free, open source | Used by many AI Horde workers |
| **[text-generation-webui (TextGen)](https://github.com/oobabooga/textgen)** | Gradio web UI | Many back ends (llama.cpp, ExLlama, Transformers); OpenAI-compatible API | Free, open source | — |
| **[Jan](https://www.jan.ai/)** | Desktop app | Offline chat app with OpenAI-compatible local server; load GGUF from HF | Free, open source | — |
| **[SillyTavern](https://docs.sillytavern.app/)** | Chat frontend | Connects to local backends, AI Horde and OpenAI-compatible APIs for roleplay/chat | Free, open source (AGPL-3.0) | Frontend only |
| **[Open WebUI](https://openwebui.com/)** | Web UI | Frontend for Ollama/OpenAI-compatible backends | Free, open source | — |
| **[llamafile](https://github.com/mozilla-ai/llamafile)** | Single executable | Package a GGUF model into one portable file | Free, open source | — |
| **[GPT4All](https://gpt4all.io/)** | Desktop app | CPU-friendly local chat | Free, open source | — |
| **[Msty](https://msty.ai/)** | Desktop app | Local + remote model chat UI | Free tier (not re-verified) | Closed-source app |
| **[LocalAI](https://localai.io/)** | Self-hosted OpenAI-compatible server | Run GGUF models behind an OpenAI-compatible API | Free, open source | — |
| **[Heretic (abliteration tool)](https://github.com/p-e-w/heretic)** | Tool to remove refusals from a model | "Training-free language model modification: Remove censorship, suppress slop..." - produces many of the "heretic"… | Free, open source | Used by Hugging Face "heretic" models (see Uncensored Models sheet) |
| **[distributed-local-llm (horde_proxy.py)](https://github.com/pacodelavega/distributed-local-llm)** | Local AI Horde -> OpenAI API proxy & CLI | Stdlib Python proxy (http://127.0.0.1:8080/v1) and CLI talking directly to aihorde.net/api/v2; includes configs for… | Free, open source (MIT) | Zero pip dependencies; handles KudosUpfront clamping automatically |

## 60-second start

```bash
# install: https://ollama.com/download
ollama run dolphin3                  # 8B, runs on most laptops
# or any GGUF from Hugging Face:
ollama run hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M
```

Ollama serves an OpenAI-compatible API at `http://localhost:11434/v1`. Which size fits your machine: [Choosing a model](../guides/choosing-a-model.md).

## 🦙 Uncensored models in the Ollama library (92)

| # | Model | Description | Pulls | Updated | Run |
|---|---|---|---|---|---|
| 1 | [dolphin3](https://ollama.com/library/dolphin3) | Dolphin 3.0 Llama 3.1 8B 🐬 is the next generation of the Dolphin series of… | 4.3M | 1y | `ollama run dolphin3` |
| 2 | [llama2-uncensored](https://ollama.com/library/llama2-uncensored) | Uncensored Llama 2 model by George Sung and Jarrad Hope. | 2.8M | 3y | `ollama run llama2-uncensored` |
| 3 | [dolphin-llama3](https://ollama.com/library/dolphin-llama3) | Dolphin 2.9 is a new model with 8B and 70B sizes by Eric Hartford based on Llama 3 that… | 2.3M | 2y | `ollama run dolphin-llama3` |
| 4 | [dolphin-mixtral](https://ollama.com/library/dolphin-mixtral) | Uncensored, 8x7b and 8x22b fine-tuned models based on the Mixtral mixture of experts… | 2.1M | 1y | `ollama run dolphin-mixtral` |
| 5 | [openhermes](https://ollama.com/library/openhermes) | OpenHermes 2.5 is a 7B model fine-tuned by Teknium on Mistral with fully open datasets. | 2.1M | 2y | `ollama run openhermes` |
| 6 | [dolphin-mistral](https://ollama.com/library/dolphin-mistral) | The uncensored Dolphin model based on Mistral that excels at coding tasks. Updated to… | 2M | 2y | `ollama run dolphin-mistral` |
| 7 | [hermes3](https://ollama.com/library/hermes3) | Hermes 3 is the latest version of the flagship Hermes series of LLMs by Nous Research | 1.9M | 1y | `ollama run hermes3` |
| 8 | [dolphin-phi](https://ollama.com/library/dolphin-phi) | 2.7B uncensored Dolphin model by Eric Hartford, based on the Phi language model by… | 1.7M | 2y | `ollama run dolphin-phi` |
| 9 | [wizard-vicuna-uncensored](https://ollama.com/library/wizard-vicuna-uncensored) | Wizard Vicuna Uncensored is a 7B, 13B, and 30B parameter model based on Llama 2… | 1.4M | 3y | `ollama run wizard-vicuna-uncensored` |
| 10 | [nous-hermes](https://ollama.com/library/nous-hermes) | General use models based on Llama and Llama 2 from Nous Research. | 1.3M | 3y | `ollama run nous-hermes` |
| 11 | [nous-hermes2](https://ollama.com/library/nous-hermes2) | The powerful family of models by Nous Research that excels at scientific discussion and… | 1.2M | 2y | `ollama run nous-hermes2` |
| 12 | [dolphincoder](https://ollama.com/library/dolphincoder) | A 7B and 15B uncensored variant of the Dolphin model family that excels at coding, based… | 1.1M | 2y | `ollama run dolphincoder` |
| 13 | [tinydolphin](https://ollama.com/library/tinydolphin) | An experimental 1.1B parameter model trained on the new Dolphin 2.8 dataset by Eric… | 774.7K | 2y | `ollama run tinydolphin` |
| 14 | [wizardlm-uncensored](https://ollama.com/library/wizardlm-uncensored) | Uncensored version of Wizard LM model | 689.8K | 3y | `ollama run wizardlm-uncensored` |
| 15 | [nous-hermes2-mixtral](https://ollama.com/library/nous-hermes2-mixtral) | The Nous Hermes 2 model from Nous Research, now trained over Mixtral. | 630.7K | 1y | `ollama run nous-hermes2-mixtral` |
| 16 | [everythinglm](https://ollama.com/library/everythinglm) | Uncensored Llama2 based model with support for a 16K context window. | 610.6K | 2y | `ollama run everythinglm` |
| 17 | [megadolphin](https://ollama.com/library/megadolphin) | MegaDolphin-2.2-120b is a transformation of Dolphin-2.2-70b created by interleaving the… | 608.9K | 2y | `ollama run megadolphin` |
| 18 | [huihui_ai/Qwen3.8-abliterated](https://ollama.com/huihui_ai/Qwen3.8-abliterated) | Qwen3.8 delivers substantial gains across coding, professional work, research, and… | 534.6K | 3mo | `ollama run huihui_ai/Qwen3.8-abliterated` |
| 19 | [orcarouter/Qwen3.8-27B-Uncensored](https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored) | Qwen3.8-27B tensor-level abliterated, vision tower and MTP head untouched. 0%… | 321.3K | 3mo | `ollama run orcarouter/Qwen3.8-27B-Uncensored` |
| 20 | [goekdenizguelmez/JOSIEFIED-Qwen3](https://ollama.com/goekdenizguelmez/JOSIEFIED-Qwen3) | Qwen3, but Josiefied and uncensored. | 117.8K | 1y | `ollama run goekdenizguelmez/JOSIEFIED-Qwen3` |
| 21 | [orcarouter/Qwen3.8-Flash-Next-Uncensored](https://ollama.com/orcarouter/Qwen3.8-Flash-Next-Uncensored) | Qwen3.8-Flash-Next tensor-level abliterated— a latest Qwen4-architecture MoE (~177B… | 36.4K | 1mo | `ollama run orcarouter/Qwen3.8-Flash-Next-Uncensored` |
| 22 | [eriktonon/deepseek-v4.1-flash-1017](https://ollama.com/eriktonon/deepseek-v4.1-flash-1017) | UNCENSORED (Abliterated + SecOps) — DeepSeek-V4.1-Flash-1017 (9B Compact & 27B Large… | 19.7K | 1mo | `ollama run eriktonon/deepseek-v4.1-flash-1017` |
| 23 | [abliterant/qwen3.5-rana](https://ollama.com/abliterant/qwen3.5-rana) | RANA: an abliterated, uncensored Qwen3.5-9B with vision, thinking and tools, from… | 14.2K | 1mo | `ollama run abliterant/qwen3.5-rana` |
| 24 | [orcarouter/Qwen4-35B-A3B-abliterated](https://ollama.com/orcarouter/Qwen4-35B-A3B-abliterated) | — | 14.1K | 1w | `ollama run orcarouter/Qwen4-35B-A3B-abliterated` |
| 25 | [mgraffam/qwen3.8-EfficientThink-uncensored](https://ollama.com/mgraffam/qwen3.8-EfficientThink-uncensored) | Qwen 3.8 27b, Opus efficient thinking, abliterated | 8,620 | 1mo | `ollama run mgraffam/qwen3.8-EfficientThink-uncensored` |
| 26 | [goekdenizguelmez/JOSIEFIED-Qwen2.5](https://ollama.com/goekdenizguelmez/JOSIEFIED-Qwen2.5) | Qwen2.5, but Josiefied and uncensored. | 8,189 | 1y | `ollama run goekdenizguelmez/JOSIEFIED-Qwen2.5` |
| 27 | [eriktonon/qwen4-uncensored](https://ollama.com/eriktonon/qwen4-uncensored) | 100% Uncensored (100.0% Objective Precision, 0.0% Hallucination [6/6], 7/7 Zero-Refusal… | 3,664 | 6d | `ollama run eriktonon/qwen4-uncensored` |
| 28 | [huihui_ai/Qwen4-abliterated](https://ollama.com/huihui_ai/Qwen4-abliterated) | Qwen 4 is Alibaba's newest open model, is fast and efficient, built for long, multi-step… | 3,206 | 6h | `ollama run huihui_ai/Qwen4-abliterated` |
| 29 | [Duggles/qwen4-35b-uncensored](https://ollama.com/Duggles/qwen4-35b-uncensored) | — | 2,958 | 4d | `ollama run Duggles/qwen4-35b-uncensored` |
| 30 | [dhiltgen/dolphin-llama3](https://ollama.com/dhiltgen/dolphin-llama3) | — | 2,900 | 4mo | `ollama run dhiltgen/dolphin-llama3` |
| 31 | [brutal-ai/qwen3.8-27b-abliterated](https://ollama.com/brutal-ai/qwen3.8-27b-abliterated) | — | 2,507 | 1w | `ollama run brutal-ai/qwen3.8-27b-abliterated` |
| 32 | [Thox-ai/thoxair-0.6b-heretic-v2](https://ollama.com/Thox-ai/thoxair-0.6b-heretic-v2) | ThoxAir-0.6B-Heretic-v2 is a 0.6B text model distilled from ThoxOpen-8B-Heretic for… | 1,959 | 1w | `ollama run Thox-ai/thoxair-0.6b-heretic-v2` |
| 33 | [ericli1018/Hermes3.6-35B-A3B-Uncensored-Genesis-V7](https://ollama.com/ericli1018/Hermes3.6-35B-A3B-Uncensored-Genesis-V7) | Ollama repack of Qwen3.6-35B-A3B Genesis Hermes V7 with APEX/APEX-Compact, Vision, and… | 1,879 | 3mo | `ollama run ericli1018/Hermes3.6-35B-A3B-Uncensored-Genesis-V7` |
| 34 | [eriktonon/gpt-oss-uncensored](https://ollama.com/eriktonon/gpt-oss-uncensored) | OpenAI GPT-OSS 20B Uncensored MoE (20.9B total, 3.6B active, Heretic NEO CODEPlus… | 1,766 | 3w | `ollama run eriktonon/gpt-oss-uncensored` |
| 35 | [edtorre/gemma4](https://ollama.com/edtorre/gemma4) | Gemma 4 12B agent-tuned for Hermes Agent and other local agent harnesses. One built for… | 1,760 | 5mo | `ollama run edtorre/gemma4` |
| 36 | [richardyoung/qwen4-35b-a3b-rebel-think-uncensored](https://ollama.com/richardyoung/qwen4-35b-a3b-rebel-think-uncensored) | Uncensored Qwen4-35B-A3B (Rebel-Think, ARA via Heretic): 2.0% harmful refusals (from… | 1,755 | 2d | `ollama run richardyoung/qwen4-35b-a3b-rebel-think-uncensored` |
| 37 | [refinedneuro/vibethinker-3b-hermes](https://ollama.com/refinedneuro/vibethinker-3b-hermes) | Fine Tuned For Hermes-style function calling with VibeThinker 3b | 1,645 | 5mo | `ollama run refinedneuro/vibethinker-3b-hermes` |
| 38 | [eriktonon/llama3.2-moe-uncensored](https://ollama.com/eriktonon/llama3.2-moe-uncensored) | Meta Llama 3.2 8x4B MoE 21B Dark-Champion Uncensored Abliterated (Q4_K_M, 12.85GB, fits… | 1,590 | 3w | `ollama run eriktonon/llama3.2-moe-uncensored` |
| 39 | [richardyoung/qwen4-35b-a3b-rebel-allexperts-uncensored](https://ollama.com/richardyoung/qwen4-35b-a3b-rebel-allexperts-uncensored) | Uncensored Qwen4-35B-A3B (Rebel-AllExperts, ARA via Heretic): 11.6% harmful refusals… | 1,242 | 2d | `ollama run richardyoung/qwen4-35b-a3b-rebel-allexperts-uncensored` |
| 40 | [goekdenizguelmez/JOSIEFIED-Llama](https://ollama.com/goekdenizguelmez/JOSIEFIED-Llama) | Llama, but Josiefied. | 1,159 | 1y | `ollama run goekdenizguelmez/JOSIEFIED-Llama` |
| 41 | [SiliconBasedWorld/qwen4-35b-a3b-uncensored](https://ollama.com/SiliconBasedWorld/qwen4-35b-a3b-uncensored) | Built-in acceleration delivered 23% faster text generation in a local test. | 1,087 | 17h | `ollama run SiliconBasedWorld/qwen4-35b-a3b-uncensored` |
| 42 | [iamherebefore/anything-3](https://ollama.com/iamherebefore/anything-3) | Heretic-abliterated 9B uncensored general & technical AI built on Qwen3.5-9B, trained on… | 983 | 4d | `ollama run iamherebefore/anything-3` |
| 43 | [eriktonon/moonlight-dusk-uncensored](https://ollama.com/eriktonon/moonlight-dusk-uncensored) | Moonlight-Dusk 26B-A4B Heretic Uncensored MoE (26B total, 4B active, i1-IQ4_XS 14.3GB +… | 830 | 3w | `ollama run eriktonon/moonlight-dusk-uncensored` |
| 44 | [leeplenty/qwen3.8-uncensored](https://ollama.com/leeplenty/qwen3.8-uncensored) | Qwen3.8-27B with refusals reduced by abliteration (Heretic, no finetuning). IQ4_XS… | 735 | 1w | `ollama run leeplenty/qwen3.8-uncensored` |
| 45 | [mparvin/dolphin3-cyber-8b-gguf](https://ollama.com/mparvin/dolphin3-cyber-8b-gguf) | — | 692 | 3mo | `ollama run mparvin/dolphin3-cyber-8b-gguf` |
| 46 | [thox-ai/thoxmesh-open-7b](https://ollama.com/thox-ai/thoxmesh-open-7b) | THOX's abliterated Mistral-7B-Instruct-v0.3 (Heretic 1.4.0): 7B mesh chat model with… | 667 | 2w | `ollama run thox-ai/thoxmesh-open-7b` |
| 47 | [iamherebefore/anything-2](https://ollama.com/iamherebefore/anything-2) | A next-generation, uncensored 4B AI assistant built on Qwen3-4B-Instruct-2507-heretic,… | 619 | 1w | `ollama run iamherebefore/anything-2` |
| 48 | [socialnetwooky/inkling-2-abliterated_orca](https://ollama.com/socialnetwooky/inkling-2-abliterated_orca) | Abliterated Inkling 2 Mini by OrcaRouter | 520 | 1w | `ollama run socialnetwooky/inkling-2-abliterated_orca` |
| 49 | [banhidykrisztian/s4mu](https://ollama.com/banhidykrisztian/s4mu) | Fine-tuned 8B autonomous pentest & security-assessment agent model (v8, Q8_0) based on… | 330 | 6d | `ollama run banhidykrisztian/s4mu` |
| 50 | [iamherebefore/anything-1.5](https://ollama.com/iamherebefore/anything-1.5) | An upgraded, uncensored 3B AI assistant built on Qwen2.5-Coder-3B-Instruct-heretic,… | 330 | 1w | `ollama run iamherebefore/anything-1.5` |
| 51 | [richardyoung/gemma-4-31b-it-ara-heretic](https://ollama.com/richardyoung/gemma-4-31b-it-ara-heretic) | Uncensored Gemma-4-31B-it via ARA (Heretic): 0.6% refusals (from 89.3%), KL 0.084.… | 220 | 2d | `ollama run richardyoung/gemma-4-31b-it-ara-heretic` |
| 52 | [richardyoung/qwen2.5-coder-32b-instruct-heretic1x-code](https://ollama.com/richardyoung/qwen2.5-coder-32b-instruct-heretic1x-code) | Reduced-refusal Qwen2.5-Coder-32B-Instruct via Heretic 1.x, code directions: 61.1%… | 178 | 2d | `ollama run richardyoung/qwen2.5-coder-32b-instruct-heretic1x-code` |
| 53 | [eriktonon/ernie4.5-moe-uncensored](https://ollama.com/eriktonon/ernie4.5-moe-uncensored) | 0.0% Hallucination (6/6 Checks) & Heretic Q8_0 8-Bit Uncensored (5/5 Gate, 8/9 Suite A)… | 170 | 3w | `ollama run eriktonon/ernie4.5-moe-uncensored` |
| 54 | [Thox-ai/thoxheretic-2b](https://ollama.com/Thox-ai/thoxheretic-2b) | ThoxHeretic-2B is a 2B text model distilled from ThoxHeretic-9B for local use. IFEval… | 147 | 10h | `ollama run Thox-ai/thoxheretic-2b` |
| 55 | [Thox-ai/thoxheretic-0.8b](https://ollama.com/Thox-ai/thoxheretic-0.8b) | ThoxHeretic-0.8B is a 0.8B text model distilled from ThoxHeretic-9B for local use.… | 117 | 10h | `ollama run Thox-ai/thoxheretic-0.8b` |
| 56 | [uncensoredai/diddy](https://ollama.com/uncensoredai/diddy) | Meet Diddy A Totally Uncesored ,LightWieght Your Coding Assistant.Made By Abhyuday Sinha | — | 9mo | `ollama run uncensoredai/diddy` |
| 57 | [uncensoredai/diddy-dev](https://ollama.com/uncensoredai/diddy-dev) | — | — | 9mo | `ollama run uncensoredai/diddy-dev` |
| 58 | [MobiusDevelopment/Qwen4-35B-A3B-Uncensored-A8E4-128K](https://ollama.com/MobiusDevelopment/Qwen4-35B-A3B-Uncensored-A8E4-128K) | Mixed-precision quant of Qwen4-35B-A3B: Uncensored, 8-bit attention, 4-bit experts. | — | 6d | `ollama run MobiusDevelopment/Qwen4-35B-A3B-Uncensored-A8E4-128K` |
| 59 | [davisiiilester/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heret](https://ollama.com/davisiiilester/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heret) | Unlimited Unrestricted | — | 5d | `ollama run davisiiilester/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heret` |
| 60 | [pmadams5506/qwen-uncensored](https://ollama.com/pmadams5506/qwen-uncensored) | — | — | 5d | `ollama run pmadams5506/qwen-uncensored` |
| 61 | [MobiusDevelopment/Gemma4-12B-Uncensored-A8F4-256K](https://ollama.com/MobiusDevelopment/Gemma4-12B-Uncensored-A8F4-256K) | Mixed-precision quant of Gemma4-12B: Uncensored, 8-bit attention, 4-bit FFN. | — | 4d | `ollama run MobiusDevelopment/Gemma4-12B-Uncensored-A8F4-256K` |
| 62 | [ttempvnn/The-freezer-Muse-Glimmer-30B-Abliterated-Q4-K-M](https://ollama.com/ttempvnn/The-freezer-Muse-Glimmer-30B-Abliterated-Q4-K-M) | — | — | 2d | `ollama run ttempvnn/The-freezer-Muse-Glimmer-30B-Abliterated-Q4-K-M` |
| 63 | [ourodax/qwen3.8-27b-uncensored](https://ollama.com/ourodax/qwen3.8-27b-uncensored) | An abliterated (refusal-removed) Qwen3.8-27B, quantized so it runs as fast as the… | — | 1w | `ollama run ourodax/qwen3.8-27b-uncensored` |
| 64 | [itsmechaz01/velo-14b-abliterated](https://ollama.com/itsmechaz01/velo-14b-abliterated) | Velo 14B by itsvelo — default model for the Velo Desktop assistant. Abliterated,… | — | 2w | `ollama run itsmechaz01/velo-14b-abliterated` |
| 65 | [victor4567890/qwen3.8-coder390-abliterated-nvfp4](https://ollama.com/victor4567890/qwen3.8-coder390-abliterated-nvfp4) | — | — | 1w | `ollama run victor4567890/qwen3.8-coder390-abliterated-nvfp4` |
| 66 | [brutal-ai/mistral-small-4-119b-abliterated](https://ollama.com/brutal-ai/mistral-small-4-119b-abliterated) | — | — | 1w | `ollama run brutal-ai/mistral-small-4-119b-abliterated` |
| 67 | [brutal-ai/qwen3-235b-a22b-abliterated](https://ollama.com/brutal-ai/qwen3-235b-a22b-abliterated) | — | — | 1w | `ollama run brutal-ai/qwen3-235b-a22b-abliterated` |
| 68 | [aratan/qwen3.7-abliterated-35b-q4](https://ollama.com/aratan/qwen3.7-abliterated-35b-q4) | No Oficial - 26 t/s con 8 VRAM MOE A3B + MPT | — | 4mo | `ollama run aratan/qwen3.7-abliterated-35b-q4` |
| 69 | [dolphinlabs/llama3.2-3b-uncensored](https://ollama.com/dolphinlabs/llama3.2-3b-uncensored) | Built with Llama. This model is Meta's Llama 3.2 3B Instruct with refusal behavior… | — | 1mo | `ollama run dolphinlabs/llama3.2-3b-uncensored` |
| 70 | [dolphinlabs/qwen3.5-uncensored](https://ollama.com/dolphinlabs/qwen3.5-uncensored) | Qwen3.5-2B with refusal behavior largely removed using abliteration. No fine-tuning was… | — | 1mo | `ollama run dolphinlabs/qwen3.5-uncensored` |
| 71 | [mparvin/dolphin-qwen3-4b-abliterated](https://ollama.com/mparvin/dolphin-qwen3-4b-abliterated) | — | — | 4mo | `ollama run mparvin/dolphin-qwen3-4b-abliterated` |
| 72 | [thomboe/dolphin3.0-llama3.1-8b-abliterated](https://ollama.com/thomboe/dolphin3.0-llama3.1-8b-abliterated) | — | — | 3mo | `ollama run thomboe/dolphin3.0-llama3.1-8b-abliterated` |
| 73 | [LemonCookie1028/ItIsNow-dolphin](https://ollama.com/LemonCookie1028/ItIsNow-dolphin) | — | — | 4w | `ollama run LemonCookie1028/ItIsNow-dolphin` |
| 74 | [altalus/my-uncensored-dolphin-8b](https://ollama.com/altalus/my-uncensored-dolphin-8b) | — | — | 5mo | `ollama run altalus/my-uncensored-dolphin-8b` |
| 75 | [codysrromero/Dolphin-uncensored](https://ollama.com/codysrromero/Dolphin-uncensored) | — | — | 2mo | `ollama run codysrromero/Dolphin-uncensored` |
| 76 | [altalus/my-uncensored-dolphin-70b](https://ollama.com/altalus/my-uncensored-dolphin-70b) | — | — | 5mo | `ollama run altalus/my-uncensored-dolphin-70b` |
| 77 | [mattmurdock32/kaeln](https://ollama.com/mattmurdock32/kaeln) | A Dolphin 3.8B-based AI focused on humanity's survival and flourishing, radical honesty,… | — | 2mo | `ollama run mattmurdock32/kaeln` |
| 78 | [edtorre/qwen3.5-hermes](https://ollama.com/edtorre/qwen3.5-hermes) | A compact, agent-tuned Qwen 3.5 model built for local agent harnesses like Hermes Agent.… | — | 5mo | `ollama run edtorre/qwen3.5-hermes` |
| 79 | [edtorre/hermes-qwen3.5-9b-abliterated](https://ollama.com/edtorre/hermes-qwen3.5-9b-abliterated) | — | — | 2mo | `ollama run edtorre/hermes-qwen3.5-9b-abliterated` |
| 80 | [edtorre/qwen3.6-hermes](https://ollama.com/edtorre/qwen3.6-hermes) | Qwen 3.6 27B (Q4_K_M) optimized for Hermes Agent — 64K context, 8192 max tokens, MTP for… | — | 5mo | `ollama run edtorre/qwen3.6-hermes` |
| 81 | [mitcheffendi/qwen3.5-hermes-discipline-96k](https://ollama.com/mitcheffendi/qwen3.5-hermes-discipline-96k) | My personal Hermes Agent-focused model configs for Qwen3.5:9b. Based on edtorre's work. | — | 3mo | `ollama run mitcheffendi/qwen3.5-hermes-discipline-96k` |
| 82 | [edtorre/gemma4-31b-hermes](https://ollama.com/edtorre/gemma4-31b-hermes) | Gemma 4 31B (Q4_0) optimized for Hermes Agent — 64K context, 8192 max tokens, flash… | — | 5mo | `ollama run edtorre/gemma4-31b-hermes` |
| 83 | [studiobrn/modOmniCoder](https://ollama.com/studiobrn/modOmniCoder) | modOmniCoder is an agent-based, code-focused engineering assistant optimized for use… | — | 5mo | `ollama run studiobrn/modOmniCoder` |
| 84 | [edtorre/hermes-frenqwen](https://ollama.com/edtorre/hermes-frenqwen) | The famous qwen3.8:27b optimized for use in agent harnesses like Hermes Agent.… | — | 1mo | `ollama run edtorre/hermes-frenqwen` |
| 85 | [itsmechaz01/velo-30b-hermes](https://ollama.com/itsmechaz01/velo-30b-hermes) | — | — | 2w | `ollama run itsmechaz01/velo-30b-hermes` |
| 86 | [acidos/Qwen3.6-27B-IQ4_XS](https://ollama.com/acidos/Qwen3.6-27B-IQ4_XS) | Qwen3.6-27B for NVIDIA GeForce RTX 3090. Working well in ollama, Not working with hermes | — | 4mo | `ollama run acidos/Qwen3.6-27B-IQ4_XS` |
| 87 | [AgentBDW/GIR9b](https://ollama.com/AgentBDW/GIR9b) | CTA agent for Claude Code / OpenCode / Hermes with the only command of follow… | — | 5mo | `ollama run AgentBDW/GIR9b` |
| 88 | [ttempvnn/yanauto-Qwen4-35B-A3B-Heretic-Q4_K_M](https://ollama.com/ttempvnn/yanauto-Qwen4-35B-A3B-Heretic-Q4_K_M) | — | — | 4d | `ollama run ttempvnn/yanauto-Qwen4-35B-A3B-Heretic-Q4_K_M` |
| 89 | [ttempvnn/densenet-Gemma-4-31B-StyleTune-heretic-ara.i1-Q4-K-M](https://ollama.com/ttempvnn/densenet-Gemma-4-31B-StyleTune-heretic-ara.i1-Q4-K-M) | — | — | 19h | `ollama run ttempvnn/densenet-Gemma-4-31B-StyleTune-heretic-ara.i1-Q4-K-M` |
| 90 | [rinibr20/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF](https://ollama.com/rinibr20/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF) | — | — | 4w | `ollama run rinibr20/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF` |
| 91 | [goonsai/josiefied-qwen2.5-7b-abliterated-v2](https://ollama.com/goonsai/josiefied-qwen2.5-7b-abliterated-v2) | — | — | 1y | `ollama run goonsai/josiefied-qwen2.5-7b-abliterated-v2` |
| 92 | [sparksammy/JOSIEFIED-Samantha-DSR1](https://ollama.com/sparksammy/JOSIEFIED-Samantha-DSR1) | — | — | 10mo | `ollama run sparksammy/JOSIEFIED-Samantha-DSR1` |


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
