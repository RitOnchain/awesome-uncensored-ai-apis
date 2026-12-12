**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

# 🤗 Free Hugging Face Spaces with uncensored models (88)

Public Spaces you can use in the browser or call from code for free. 70 were **running** on 2026-12-11; the rest were **sleeping**
(they wake up in a minute or two when you open them). Broken, paused and erroring Spaces are left out. Free accounts get a daily ZeroGPU quota.

## Call a Space from Python (free, no key)

```python
from gradio_client import Client  # pip install gradio_client

client = Client("JonathanColetti/Qwen3.8-27B-Uncensored-Demo")       # add hf_token="hf_..." for a bigger ZeroGPU quota
print(client.view_api())             # shows the exact inputs each endpoint takes
result = client.predict("Write a two-line noir opening.", api_name="/respond")
print(result)
```

| # | Space | Status | Likes | Hardware | Description | API endpoint |
|---|---|---|---|---|---|---|
| 1 | **[Qwen3.8-27B-Uncensored](https://huggingface.co/spaces/JonathanColetti/Qwen3.8-27B-Uncensored-Demo)** | 🟢 Running | 285 | zero-a10g | Uncensored Qwen3.8-27B, text and vision chat | `/respond` |
| 2 | **[Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive_GGUF-Q4_K_P](https://huggingface.co/spaces/Rikunarita-ORG/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive_GGUF-Q4_K_P)** | 🟢 Running | 204 | cpu-basic | This Space uses "HauhauCS/Qwen3.6-35B-A3B-Uncensored-Ha...". | — |
| 3 | **[Huihui Gemma 4 31B Abliterated v2](https://huggingface.co/spaces/mxderncultxre/Gemma4-31b-uncensored-assistant)** | 🟢 Running | 155 | zero-a10g | — | `/chat` |
| 4 | **[Orion Zhen Qwen2.5 7B Instruct Uncensored](https://huggingface.co/spaces/developerpro/Orion-zhen-Qwen2.5-7B-Instruct-Uncensored)** | 🟢 Running | 70 | cpu-basic | — | `/_check_login_status` |
| 5 | **[Morpheus Uncensored Tts](https://huggingface.co/spaces/MrDragonFox/morpheus-uncensored-tts)** | 🟢 Running | 54 | zero-a10g | morpheus tts - uncensored | `/generate_speech, /lambda` |
| 6 | **[Heretic Grimoire](https://huggingface.co/spaces/heretic-org/Heretic-Grimoire)** | 🟢 Running | 52 | cpu-basic | Archive for heretic generated models which are reproducible. | `/prepare_archive_csv_download, /refresh_log_only, /refresh_view, /refresh_view_1, /refresh_view_2` |
| 7 | **[Gemma 4 31B Abliterated](https://huggingface.co/spaces/markpaulm/gemma-4-31B-it-abliterated)** | 🟢 Running | 40 | zero-a10g | Uncensored Gemma 4 31B chat, 4-bit on ZeroGPU | `/chat, /chat_1, /delete_chat, /lambda, /lambda_1, /load_chat` |
| 8 | **[Dphn Dolphin Mistral 24B Venice Edition](https://huggingface.co/spaces/damabu/dphn-Dolphin-Mistral-24B-Venice-Edition)** | 🟢 Running | 37 | cpu-basic | — | `/_check_login_status` |
| 9 | **[Gemma-4-E4B-Uncensored-HauhauCS-Aggressive-Q5_K_P](https://huggingface.co/spaces/mikeee/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive-Q5_K_P)** | 🟢 Running | 34 | cpu-basic | This Space uses ''HauhauCS/Gemma-4-E4B-Uncensored-Hauh...''. | — |
| 10 | **[Dolphin 3 Llama 3 1 8b](https://huggingface.co/spaces/Vlad789/dolphin-3-llama-3-1-8b)** | 🟢 Running | 32 | cpu-basic | Dolphin 3.0 Llama 3.1 8B chatbot | `/_check_login_status, /chat` |
| 11 | **[Laser Dolphin MoE Chat](https://huggingface.co/spaces/macadeliccc/laser-dolphin-mixtral-chat)** | 🟢 Running | 28 | zero-a10g | — | — |
| 12 | **[Huihui Ai Mistral Small 24B Instruct 2501 Abliterated](https://huggingface.co/spaces/DemonioX/huihui-ai-Mistral-Small-24B-Instruct-2501-abliterated)** | 🟢 Running | 26 | cpu-basic | — | `/_check_login_status` |
| 13 | **[Huihui Ai DeepSeek R1 Distill Qwen 32B Abliterated](https://huggingface.co/spaces/Opro/huihui-ai-DeepSeek-R1-Distill-Qwen-32B-abliterated)** | 🟢 Running | 25 | cpu-basic | — | `/_examples_fn, /chat` |
| 14 | **[Qwen3-VL-abliterated-MAX-Fast](https://huggingface.co/spaces/prithivMLmods/Qwen3-VL-abliterated-MAX-Fast)** | 🟢 Running | 25 | zero-a10g | Unredacted: Ask Anything with Near-Zero Refusal Rates | `/load_example_data, /noop, /noop_1, /run_router` |
| 15 | **[Muse Glimmer 30B Heretic Abliterated](https://huggingface.co/spaces/ukung/Muse-Glimmer-30B-DFlash-Abliterated)** | 🟢 Running | 15 | zero-a10g | Fast uncensored multimodal chat with Muse Glimmer 30B. | `/chat, /report_error` |
| 16 | **[LLM Uncensored](https://huggingface.co/spaces/xcoolcoinx/LLM_Uncensored)** | 🟢 Running | 14 | cpu-basic | — | — |
| 17 | **[Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive_GGUF-Q6_K_P](https://huggingface.co/spaces/Silavon/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive_GGUF-Q6_K_P)** | 🟢 Running | 14 | cpu-basic | This Space uses "HauhauCS/Qwen3.6-35B-A3B-Uncensored-Ha...". | — |
| 18 | **[Gemma-4-E2B-Uncensored-HauhauCS-Aggressive-Q6_K_P](https://huggingface.co/spaces/thomas123FU2/uncensoredAI)** | 🟢 Running | 13 | cpu-basic | This Space uses ''HauhauCS/Gemma-4-E2B-Uncensored-Hauh...''. | — |
| 19 | **[Kimi-K3 Abliterated Chat](https://huggingface.co/spaces/HapppyHooochie/Kimi-K3-Abliterated-Demo)** | 🟢 Running | 11 | zero-a10g | Chat with Kimi-K3 Abliterated (uncensored) | `/_check_login_status, /stream_chat` |
| 20 | **[Uncensored](https://huggingface.co/spaces/troll24x7/uncensored)** | 🟢 Running | 11 | cpu-basic | — | `/chat` |
| 21 | **[Ross Dev SexyGPT Uncensored](https://huggingface.co/spaces/jajsssn/ross-dev-sexyGPT-Uncensored)** | 🟢 Running | 11 | cpu-basic | — | `/_check_login_status` |
| 22 | **[Qwen Uncensored Chat](https://huggingface.co/spaces/Shampi/qwen-uncensored-chat)** | 🟢 Running | 11 | cpu-basic | use it for free | `/chat_function` |
| 23 | **[Qwen3.8-27B OBLITERATED](https://huggingface.co/spaces/rofergon/qwen38-27b-obliterated)** | 🟢 Running | 11 | zero-a10g | Qwen3.8-27B-OBLITERATED chat demo — ZeroGPU, 4-bit NF4 | `/chat` |
| 24 | **[DavidAU Qwen3.5 9B Claude 4.6 HighIQ THINKING HERETIC UNCENSORED](https://huggingface.co/spaces/hridoyahmed0863/DavidAU-Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED)** | 🟢 Running | 10 | cpu-basic | — | `/_check_login_status` |
| 25 | **[Huihui Ai Qwen2.5 72B Instruct Abliterated1](https://huggingface.co/spaces/Clifford77/huihui-ai-Qwen2.5-72B-Instruct-abliterated1)** | 🟢 Running | 9 | cpu-basic | — | `/_check_login_status` |
| 26 | **[Huihui-LFM2.5-8B-A1B-ABLITERATED](https://huggingface.co/spaces/usermma/LFM2.5-8B-A1B-Abliterated-Q3)** | 🟢 Running | 9 | cpu-basic | This Space uses "Huihui-LFM2.5-8B-A1B-abliterated". | — |
| 27 | **[Spark-X2.6-4B-abliterated-FIT-GGUF-Q6_K](https://huggingface.co/spaces/Rikunarita/Spark-X2.6-4B-abliterated-FIT-GGUF-Q6_K)** | 🟢 Running | 8 | cpu-basic | This space uses "unsloth/Qwen3.5-4B-GGUF". | — |
| 28 | **[MiniCPM5-1B-Q3-ABLITERATED](https://huggingface.co/spaces/usermma/MiniCPM5-ABLITERATED-Q3)** | 🟢 Running | 8 | cpu-basic | This Space uses "Huihui-MiniCPM5-1B-ABLITERATED/huihui-ai". | — |
| 29 | **[Dolphin: Efficient Audio-Visual Speech Separation with Discrete Lip Semantics and Multi-Scale Global-Local Attention](https://huggingface.co/spaces/JusperLee/Dolphin)** | 🟢 Running | 8 | cpu-basic | — | `/on_face_click, /process_video_auto` |
| 30 | **[C Hermes Agent](https://huggingface.co/spaces/Tracy146/C-Hermes-Agent)** | 🟢 Running | 8 | cpu-basic | — | — |
| 31 | **[Mlabonne NeuralDaredevil 8B Abliterated](https://huggingface.co/spaces/KARAN19955/mlabonne-NeuralDaredevil-8B-abliterated)** | 🟢 Running | 7 | cpu-basic | — | `/_check_login_status` |
| 32 | **[Mellum2-12B-A2.5B-Thinking-ABLITERATED/josephmayo](https://huggingface.co/spaces/usermma/Mellum2-12B-A2.5B-Thinking-ABLITERATED)** | 🟢 Running | 7 | cpu-basic | This Space uses "Mellum2-12B-A2.5B-Thinking-Abliterated". | — |
| 33 | **[Qwen3.8 27B Uncensored Chat](https://huggingface.co/spaces/MicroHERO/qwen3.8-27b-uncensored-chat)** | 🟢 Running | 7 | zero-a10g | Multimodal chat with Qwen3.8-27B Uncensored Q8_0 GGUF | `/respond` |
| 34 | **[DeepSeek V4.1 Flash UNCENSORED](https://huggingface.co/spaces/hamidsahraye/DeepSeek-V4.1-Flash-UNCENSORED-FP8)** | 🟢 Running | 7 | cpu-basic | Demo of dealignai DSV4.1-Flash UNCENSORED-FP8 | `/_check_login_status, /respond` |
| 35 | **[Huihui Ai DeepSeek R1 Distill Qwen 32B Abliterated](https://huggingface.co/spaces/HoddyKi/huihui-ai-DeepSeek-R1-Distill-Qwen-32B-abliterated)** | 🟢 Running | 6 | cpu-basic | uncens model | `/_check_login_status` |
| 36 | **[Goekdeniz Guelmez Josiefied Qwen3 8B Abliterated V1](https://huggingface.co/spaces/waeloxom/Goekdeniz-Guelmez-Josiefied-Qwen3-8B-abliterated-v1)** | 🟢 Running | 5 | cpu-basic | — | `/_check_login_status` |
| 37 | **[Gemma 4 E4b It Abliterated Chat](https://huggingface.co/spaces/jokernifty/gemma-4-e4b-it-abliterated-chat)** | 🟢 Running | 5 | zero-a10g | — | `/chat` |
| 38 | **[Huihui Qwen3.8 27B Abliterated GGUF](https://huggingface.co/spaces/LewPie/huihui-qwen3-8-27b-abliterated-demo)** | 🟢 Running | 5 | zero-a10g | Chat demo for Huihui Qwen3.8 27B Abliterated GGUF | `/add_user_message, /add_user_message_1, /chat, /chat_1, /lambda` |
| 39 | **[Uncensored Text Hermes Llama 3B](https://huggingface.co/spaces/Jamesb040/Uncensored-Text-Hermes-3-Llama-3.2-3B)** | 🟢 Running | 5 | cpu-basic | — | — |
| 40 | **[Mlabonne Meta Llama 3.1 8B Instruct Abliterated](https://huggingface.co/spaces/SmokePigDad/mlabonne-Meta-Llama-3.1-8B-Instruct-abliterated)** | 🟢 Running | 4 | cpu-basic | — | `/_examples_fn, /chat` |
| 41 | **[Huihui Ai DeepSeek R1 Distill Qwen 32B Abliterated](https://huggingface.co/spaces/Wassupbro123/huihui-ai-DeepSeek-R1-Distill-Qwen-32B-abliterated)** | 🟢 Running | 4 | cpu-basic | — | `/_check_login_status` |
| 42 | **[Heretic Models Explorer](https://huggingface.co/spaces/MuXodious/Heretic-Models-Explorer)** | 🟢 Running | 4 | cpu-basic | 🚧 UNDER CONSTRUCTION 🚧 | — |
| 43 | **[hermes](https://huggingface.co/spaces/tianzijian/hermes)** | 🟢 Running | 4 | cpu-basic | — | — |
| 44 | **[DavidAU Gemma 3 1b It Heretic Extreme Uncensored Abliterated](https://huggingface.co/spaces/Loveago/DavidAU-gemma-3-1b-it-heretic-extreme-uncensored-abliterated)** | 🟢 Running | 3 | cpu-basic | — | `/_check_login_status` |
| 45 | **[Qwen4 35B A3B Uncensored](https://huggingface.co/spaces/Amano13/qwen4-35b-a3b-uncensored)** | 🟢 Running | 3 | zero-a10g | ZeroGPU chat, Qwen4-35B FP8 Abliterated | `/generate` |
| 46 | **[Gemma-4-E4B-Uncensored-HauhauCS-Aggressive-Q5_K_P](https://huggingface.co/spaces/OwenPowell/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive-Q5_K_P)** | 🟢 Running | 3 | cpu-basic | This Space uses ''HauhauCS/Gemma-4-E4B-Uncensored-Hauh...''. | — |
| 47 | **[Qwen3.8-27B Uncensored — HauhauCS Aggressive (Q4_K_P)](https://huggingface.co/spaces/HollyDm/qwen3.8-27b-uncensored-aggressive)** | 🟢 Running | 3 | zero-a10g | Qwen3.8-27B HauhauCS Aggressive Q4_K_P on ZeroGPU | `/chat` |
| 48 | **[OpenAi GPT Oss 20b HERETIC Uncensor](https://huggingface.co/spaces/Kaitan81/OpenAi-GPT-oss-20b-HERETIC-uncensor)** | 🟢 Running | 3 | cpu-basic | — | — |
| 49 | **[HERMES - Hellenistic Astrology Research Assistant](https://huggingface.co/spaces/aamanlamba/hermes-astrology)** | 🟢 Running | 3 | cpu-basic | Ancient Hellenistic astrology meets modern AI agents | `/assess_planetary_dignity, /calculate_lots, /calculate_profections, /calculate_zodiacal_releasing, /get_bound_ruler, /get_decan_ruler` |
| 50 | **[Mlabonne Gemma 3 27b It Abliterated](https://huggingface.co/spaces/kdsprsnl/mlabonne-gemma-3-27b-it-abliterated)** | 🟢 Running | 2 | cpu-basic | — | `/_check_login_status` |
| 51 | **[SuperGemma4-E4B-abliterated-multimodal-4bit](https://huggingface.co/spaces/Architect8999/supergemma4-e4b-abliterated-multimodal-gguf-4bit)** | 🟢 Running | 2 | cpu-basic | This Space uses "SuperGemma4-E4B". | — |
| 52 | **[Huihui Qwen3.6-35B-A3B Opus Abliterated Chat](https://huggingface.co/spaces/Josssdiff/Huihui-Qwen3.6-35B-abliterated-chat)** | 🟢 Running | 2 | zero-a10g | Chat with Huihui-Qwen3.6-35B-A3B abliterated (Opus distill) | `/chat` |
| 53 | **[DavidAU Qwen3.5 9B Claude 4.6 HighIQ THINKING HERETIC UNCENSORED](https://huggingface.co/spaces/Timon2414/DavidAU-Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED)** | 🟢 Running | 2 | cpu-basic | — | `/infer` |
| 54 | **[Dolphin 2.5 Mixtral 8x7b](https://huggingface.co/spaces/hassanalia/dolphin-2.5-mixtral-8x7b)** | 🟢 Running | 2 | cpu-basic | — | `/chat` |
| 55 | **[Gemma 4 12B Obliterated](https://huggingface.co/spaces/MaxKopan/gemma-4-12B-obliterated)** | 🟢 Running | 2 | cpu-basic | — | — |
| 56 | **[Qwen4-35B Obliterated Demo](https://huggingface.co/spaces/mido09/qwen4-35b-a3b-obliterated-demo)** | 🟢 Running | 2 | zero-a10g | ZeroGPU chat demo for Qwen4-35B obliterated | `/generate` |
| 57 | **[Hermes Music Studio](https://huggingface.co/spaces/tonythethompson/hermes-music-studio)** | 🟢 Running | 2 | zero-a10g | MiniMax Music 3 studio with Hermes player | `/generate, /handle_mode, /lambda, /lambda_1, /lambda_2, /lambda_3` |
| 58 | **[Hermes Agent](https://huggingface.co/spaces/Enyermedina/Hermes_agent)** | 🟢 Running | 2 | zero-a10g | — | `Gradio API (see /gradio_api/info)` |
| 59 | **[Midnight Miqu 70B V1.5](https://huggingface.co/spaces/lienjoylife/Midnight-Miqu-70B-v1.5)** | 🟢 Running | 2 | cpu-basic | Midnight-Miqu-70B-v1.5 | `/_check_login_status, /chat` |
| 60 | **[Huihui Ai Qwen2.5 7B Instruct Abliterated V2](https://huggingface.co/spaces/Flargingogfhhhhhhbnjjjj/huihui-ai-Qwen2.5-7B-Instruct-abliterated-v2)** | 🟢 Running | 1 | cpu-basic | — | `/_check_login_status` |
| 61 | **[NeuralDaredevil 8B Abliterated Chat](https://huggingface.co/spaces/jwherrold/neuraldaredevil-8b-abliterated-chat)** | 🟢 Running | 1 | zero-a10g | Uncensored Llama-3 8B chat demo on ZeroGPU | `/generate` |
| 62 | **[Qwen2.5 7B Instruct Abliterated](https://huggingface.co/spaces/stokemctoke/Qwen2.5-7B-Instruct-abliterated-demo)** | 🟢 Running | 1 | zero-a10g | Chat with an abliterated Qwen2.5-7B-Instruct | `/chat` |
| 63 | **[Gemma-4-E4B-Uncensored-HauhauCS-Aggressive-Q5_K_P](https://huggingface.co/spaces/lhsea/Gemma4-E4B-Uncensored-HauhauCS-Aggressive-Q5_K_P)** | 🟢 Running | 1 | cpu-basic | This Space uses ''HauhauCS/Gemma-4-E4B-Uncensored-Hauh...''. | — |
| 64 | **[Qwen3.8 27B Uncensored (RU + OpenAI API)](https://huggingface.co/spaces/Anotheras029/qwen38-27b-uncensored)** | 🟢 Running | 1 | zero-a10g | Uncensored Qwen3.8-27B Abliterated + OpenAI /v1 API | `/ui_chat` |
| 65 | **[Gemma 3 270M Instruct](https://huggingface.co/spaces/chmielvu/gemma-3-270m-heretic)** | 🟢 Running | 1 | cpu-basic | — | — |
| 66 | **[OpenAi GPT Oss 20b HERETIC Uncensor](https://huggingface.co/spaces/andyvoron/OpenAi-GPT-oss-20b-HERETIC-uncensor)** | 🟢 Running | 1 | cpu-basic | — | — |
| 67 | **[DavidAU Qwen3.5 9B Claude 4.6 HighIQ THINKING HERETIC UNCENSORED](https://huggingface.co/spaces/ReturnSQL/DavidAU-Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED)** | 🟢 Running | 1 | zero-a10g | — | `/_check_login_status, /respond` |
| 68 | **[Qwen3.8 27B Heretic Uncensored (GGUF)](https://huggingface.co/spaces/oposiasty/Qwen3.8-27B-Heretic-demo)** | 🟢 Running | 1 | zero-a10g | Qwen3.8-27B Heretic Uncensored GGUF on ZeroGPU | `/chat, /refresh_analytics, /upload_and_save_files` |
| 69 | **[Gemma 4 Heretic](https://huggingface.co/spaces/cainster/gemma-4-31b-heretic-demo)** | 🟢 Running | 1 | zero-a10g | Streaming chat with Gemma 4 31B Heretic | `/_check_login_status, /chat` |
| 70 | **[DeepSeek V4 Pro Qwen3.5 9B Uncensored Heretic](https://huggingface.co/spaces/Chakrasa/DeepSeek-V4-Pro-Qwen3.5-9B-heretic-demo)** | 🟢 Running | 1 | zero-a10g | Chat demo of a decensored 9B STEM reasoning model | `/chat` |
| 71 | **[Hermes - Automated Asynchronous REST API Monitoring](https://huggingface.co/spaces/Agents-MCP-Hackathon/hermes)** | 💤 Sleeping | 18 | — | Input any API configuration and monitor responses over time. | — |
| 72 | **[Cognitivecomputations Dolphin 2.9.2 Qwen2 72b](https://huggingface.co/spaces/Humbl3m33/cognitivecomputations-dolphin-2.9.2-qwen2-72b)** | 💤 Sleeping | 7 | — | — | — |
| 73 | **[Dolphin Asr](https://huggingface.co/spaces/abreza/dolphin-asr)** | 💤 Sleeping | 6 | — | — | — |
| 74 | **[Hermes Search](https://huggingface.co/spaces/Eitan1234/hermes-search)** | 💤 Sleeping | 4 | — | Private SearXNG backend for the Hermes personal agent | — |
| 75 | **[QuixiAI Llama 3 8B Instruct Abliterated V2](https://huggingface.co/spaces/kontolbesar999/QuixiAI-Llama-3-8B-Instruct-abliterated-v2)** | 💤 Sleeping | 3 | — | — | — |
| 76 | **[Failspy Llama 3 70B Instruct Abliterated](https://huggingface.co/spaces/lienjoylife/failspy-llama-3-70B-Instruct-abliterated)** | 💤 Sleeping | 2 | — | — | — |
| 77 | **[Fecuoy AI Mistral](https://huggingface.co/spaces/1yahoo/Fecuoy-ai-Mistral-Small-24B-Instruct-2501-abliterated)** | 💤 Sleeping | 2 | — | — | — |
| 78 | **[Dolphin-2.9-llama3-8b](https://huggingface.co/spaces/andrymamboro/Dolphin-2.9-llama3-8b)** | 💤 Sleeping | 2 | — | — | — |
| 79 | **[Hermes Agent + Telethon (Telegram)](https://huggingface.co/spaces/dragonxd1/hermes-agent-telethon)** | 💤 Sleeping | 2 | — | Hermes agent with Telethon Telegram plugin | — |
| 80 | **[Sao10K L3 8B Stheno V3.2](https://huggingface.co/spaces/priori/Sao10K-L3-8B-Stheno-v3.2)** | 💤 Sleeping | 2 | — | — | — |
| 81 | **[FECUOY AI - مساعد الذكاء الاصطناعي العربي](https://huggingface.co/spaces/FECUOY/Fecuoy-ai-Mistral-Small-24B-Instruct-2501-abliterated)** | 💤 Sleeping | 1 | — | — | — |
| 82 | **[Goekdeniz Guelmez Josiefied Qwen3 8B Abliterated V1](https://huggingface.co/spaces/aiempirehub/Goekdeniz-Guelmez-Josiefied-Qwen3-8B-abliterated-v1)** | 💤 Sleeping | 1 | — | — | — |
| 83 | **[Huihui Ai Mistral Small 24B Instruct 2501 Abliterated](https://huggingface.co/spaces/Mukrii/huihui-ai-Mistral-Small-24B-Instruct-2501-abliterated)** | 💤 Sleeping | 1 | — | — | — |
| 84 | **[Failspy Llama 3 8B Instruct Abliterated](https://huggingface.co/spaces/hamzasdn/failspy-Llama-3-8B-Instruct-abliterated)** | 💤 Sleeping | 1 | — | h | — |
| 85 | **[Huihui Ai DeepSeek R1 Distill Qwen 32B Abliterated](https://huggingface.co/spaces/Gymsyhbr/huihui-ai-DeepSeek-R1-Distill-Qwen-32B-abliterated)** | 💤 Sleeping | 1 | — | uncens model | — |
| 86 | **[Huihui Ai Qwen2.5 72B Instruct Abliterated1](https://huggingface.co/spaces/Erotik/huihui-ai-Qwen2.5-72B-Instruct-abliterated1)** | 💤 Sleeping | 1 | — | — | — |
| 87 | **[Abliterated](https://huggingface.co/spaces/rajaykumar12959/Abliterated)** | 💤 Sleeping | 1 | — | Chat with Qwen models with refusal removed | — |
| 88 | **[Hades-4B Chat](https://huggingface.co/spaces/Siddh07ETH/Hades-4B-Abliterated)** | 💤 Sleeping | 1 | — | — | — |

<sub>Spaces change daily. A few Spaces were left out on purpose: see [`data/excluded.json`](../data/excluded.json).</sub>


---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[📊 UGI Leaderboard](../leaderboard/README.md)** · **[🤗 Spaces](../spaces/README.md)** · **[💬 Playgrounds](../playgrounds/README.md)** · **[💻 Local](../local/README.md)** · **[🚀 Quickstart](../guides/quickstart.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-uncensored-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-uncensored-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · For legal use only: see [DISCLAIMER](../DISCLAIMER.md) · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-uncensored-ai-apis/issues/new/choose)</sub>
