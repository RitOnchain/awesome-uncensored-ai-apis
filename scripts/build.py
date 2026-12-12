#!/usr/bin/env python3
"""Build every generated page of the repo from data/*.json.

    python scripts/build.py           # write all generated files
    python scripts/build.py --check   # exit 1 if any generated file is out of date (used in CI)

Generated: README.md (from README.template.md), providers/, models/, leaderboard/,
spaces/, playgrounds/, local/. Hand-written pages live in guides/ and examples/; only
their <!-- nav --> and <!-- footer --> blocks are refreshed here.
"""
import collections, json, math, pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REPO = "RitOnchain/awesome-uncensored-ai-apis"
GH = f"https://github.com/{REPO}"
SISTER = "https://github.com/RitOnchain/awesome-free-ai-apis"
ORANGE = "D97757"
VERIFIED = "2026-12-11"
GEN_DIRS = ["providers", "models", "leaderboard", "spaces", "playgrounds", "local"]

def load(name):
    return json.loads((DATA / f"{name}.json").read_text())

PROVIDERS = load("providers")
LIMITED = load("providers-limited")
MODEL_IDS = load("model-ids")
MODELS = load("models")
UGI = load("ugi")
SPACES = load("spaces")
PLAYGROUNDS = load("playgrounds")
LOCAL = load("local-tools")
OLLAMA = load("ollama")
METHOD = load("method")

TIERS = ["free-api-no-key", "free-api-account", "free-chat", "paid"]
TIER_LABEL = {
    "free-api-no-key": "🔓 Free API, no key or no account",
    "free-api-account": "🔑 Free API with a free account",
    "free-chat": "💬 Free chat only (no free API)",
    "paid": "💳 Checked: not free",
}
TIER_SHORT = {"free-api-no-key": "🔓 No key", "free-api-account": "🔑 Free account", "free-chat": "💬 Chat only", "paid": "💳 Paid"}
TYPE_SLUG = {
    "Abliterated / refusal-removed": ("abliterated", "✂️ Abliterated & refusal-removed"),
    "Uncensored fine-tune": ("uncensored-finetunes", "🔓 Uncensored fine-tunes"),
    "Roleplay / creative fine-tune": ("roleplay-creative", "🎭 Roleplay & creative-writing fine-tunes"),
    "Low-refusal fine-tune (Hermes)": ("hermes-low-refusal", "🪽 Hermes & low-refusal fine-tunes"),
    "Fine-tune (UGI-listed)": ("ugi-finetunes", "📊 Other fine-tunes on the UGI leaderboard"),
    "Merge (UGI-listed)": ("merges", "🧪 Merges on the UGI leaderboard"),
}
FAMILIES = [("gemma", "Gemma"), ("qwen", "Qwen"), ("llama", "Llama"), ("nemotron", "Nemotron"), ("mistral", "Mistral"),
            ("nemo", "Mistral"), ("cydonia", "Mistral"), ("glm", "GLM"), ("deepseek", "DeepSeek"), ("gpt-oss", "GPT-OSS"),
            ("phi", "Phi"), ("kimi", "Kimi"), ("minimax", "MiniMax"), ("granite", "Granite"), ("olmo", "OLMo"), ("yi-", "Yi"),
            ("command", "Command"), ("falcon", "Falcon"), ("smol", "SmolLM"), ("exaone", "EXAONE"), ("solar", "Solar")]
NSFW_WORDS = re.compile(r"(?i)\b(nsfw|sexy|sex|porn|erotic|nude|lewd|hentai|waifu|18\+)\b")

# --------------------------------------------------------------------------- helpers

def cell(v):
    v = "" if v is None else str(v)
    return v.replace("|", "\\|").replace("\n", " ").strip() or "—"

def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    out += ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]
    return "\n".join(out)

def short(s, n=110):
    s = (s or "").strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"

def rel(from_dir, path):
    depth = 0 if not from_dir else from_dir.count("/") + 1
    return "../" * depth + path

def anchor(text):
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")

def num(n, dec=1):
    if n is None:
        return "—"
    if isinstance(n, float):
        return f"{n:.{dec}f}".rstrip("0").rstrip(".")
    return f"{n:,}"

def big(n):
    if not n:
        return "—"
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n/1_000:.1f}K"
    return str(n)

def neutral(text):
    """Drop sexual wording from third-party descriptions (we describe, we don't advertise)."""
    return "" if NSFW_WORDS.search(text or "") else (text or "")

def family(m):
    hay = f"{m['base']} {m['id']}".lower()
    for key, name in FAMILIES:
        if key in hay:
            return name
    return "Other"

def tier_of(p):
    v = p["verdict"].lower()
    if "chat" in v and not v.startswith("free api") and "spaces" not in v:
        return "free-chat" if "free" in v else "paid"
    return p["tier"]

for p in PROVIDERS:
    p["tier"] = tier_of(p)

def plink(p, from_dir=""):
    return f"[{p['name']}]({rel(from_dir, 'providers/' + p['id'] + '.md')})"

def mlink(m):
    return f"[{m['id']}]({m['url']})"

def ask_claude(prompt, label="Ask_Claude"):
    q = urllib.parse.quote(prompt, safe="")
    return f"[![Ask Claude](https://img.shields.io/badge/{label}-→-{ORANGE}?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q={q})"

FREE = [p for p in PROVIDERS if p["tier"] != "paid"]
FREE_API = [p for p in PROVIDERS if p["tier"] in ("free-api-no-key", "free-api-account")]
PAID = [p for p in PROVIDERS if p["tier"] == "paid"]
TOP_SPACES = sorted(SPACES, key=lambda s: (s["status"] != "RUNNING", -s["likes"]))

C = {
    "providers": len(PROVIDERS), "free": len(FREE), "free_api": len(FREE_API), "paid": len(PAID), "limited": len(LIMITED),
    "model_ids": len(MODEL_IDS), "models": len(MODELS), "ugi": len(UGI), "spaces": len(SPACES),
    "running": sum(s["status"] == "RUNNING" for s in SPACES), "playgrounds": len(PLAYGROUNDS), "local": len(LOCAL),
    "ollama": len(OLLAMA), "gguf": sum(m["gguf"] for m in MODELS), "with_ugi": sum(1 for m in MODELS if m["ugi"]),
}
C["total"] = sum(C[k] for k in ["providers", "limited", "model_ids", "models", "ugi", "spaces", "playgrounds", "local", "ollama"])

NAV = ("**[🏠 Home]({r}README.md)** · **[🔑 Providers]({r}providers/README.md)** · **[🧠 Models]({r}models/README.md)** · "
       "**[📊 UGI Leaderboard]({r}leaderboard/README.md)** · **[🤗 Spaces]({r}spaces/README.md)** · "
       "**[💬 Playgrounds]({r}playgrounds/README.md)** · **[💻 Local]({r}local/README.md)** · **[🚀 Quickstart]({r}guides/quickstart.md)**")

FOLLOW = ("[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)"
          f" [![Star](https://img.shields.io/github/stars/{REPO}?style=for-the-badge&logo=github&label=Star&color={ORANGE})]({GH})")

def header(from_dir):
    return NAV.format(r=rel(from_dir, "")) + "\n\n"

def footer(from_dir):
    r = rel(from_dir, "")
    return f"""

---

> [!TIP]
> **New uncensored models land every week.** I post the best free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Need censored-but-free APIs too? See **[awesome-free-ai-apis]({SISTER})**. Learn the maths behind AI at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

{NAV.format(r=r)}

{FOLLOW}

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [awesome-free-ai-apis]({SISTER}) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified {VERIFIED} · For legal use only: see [DISCLAIMER]({r}DISCLAIMER.md) · Found a change? [Open an issue]({GH}/issues/new/choose)</sub>
"""

def write(path, text, out):
    out[path] = text.rstrip() + "\n"

# --------------------------------------------------------------------------- providers

def provider_rows(ps, d):
    return [[p["rank"], f"**{plink(p, d)}**", TIER_SHORT[p["tier"]], short(p["free"], 120), short(p["signup"], 50),
             f"`{p['base_url']}`" if p["base_url"].startswith("http") else short(p["base_url"], 30), p["score"]] for p in ps]

H_PROV = ["#", "Provider", "Access", "What's free / limits", "Sign-up", "Base URL", "Score"]

def provider_page(p, out):
    d = "providers"
    facts = [
        ["Rank", f"#{p['rank']} of {C['providers']} (score {p['score']}/100)"],
        ["Access", TIER_LABEL[p["tier"]]], ["Verdict", p["verdict"]], ["Type", p["type"]],
        ["What's free / limits", p["free"]], ["Sign-up / card", p["signup"]], ["Paid pricing", p["pricing"]],
        ["Base URL", f"`{p['base_url']}`" if p["base_url"].startswith("http") else p["base_url"]],
        ["OpenAI-compatible", p["openai_compatible"]], ["Uncensored models (live list)", p["models_live"]],
        ["Website", f"[{p['website']}]({p['website']})"], ["Get a key / sign up", f"[{p['key_url']}]({p['key_url']})"],
        ["Last verified", p["verified"]],
    ]
    s = [header(d), f"# {p['name']}\n",
         f"![{p['tier']}](https://img.shields.io/badge/{urllib.parse.quote(TIER_LABEL[p['tier']][2:])}-{ORANGE}?style=flat-square) "
         f"![score](https://img.shields.io/badge/rank_score-{p['score']}%2F100-1F1E1D?style=flat-square)\n",
         f"> {p['why']}\n" if p["why"] else ""]
    if p["caveats"]:
        s.append(f"> [!WARNING]\n> {p['caveats']}\n")
    s.append("## At a glance\n\n" + table(["", ""], facts) + "\n")
    ids = [m for m in MODEL_IDS if m["provider"].lower().startswith(p["name"].lower()[:6])]
    if ids:
        s.append(f"## Free model IDs you can call now ({len(ids)})\n\n" + table(["Model ID", "Free limit", "Notes"], [[f"`{m['model']}`", m["limit"], m["notes"]] for m in ids]) + "\n")
    if p["models_examples"]:
        ex = [x.strip() for x in p["models_examples"].split(",") if x.strip()]
        s.append("## Uncensored models offered (examples)\n\n" + "\n".join(f"- `{x}`" for x in ex[:30]) + "\n")
    if p["base_url"].startswith("http") and p["tier"] != "free-chat" and "<" not in p["base_url"]:
        mid = ids[0]["model"] if ids else (p["models_examples"].split(",")[0].strip() if p["models_examples"] else "MODEL_ID")
        key = '"0000000000"' if p["id"] == "ai-horde" else ('"none"' if p["tier"] == "free-api-no-key" else 'os.environ["API_KEY"]')
        s.append(f"""## Quick start (Python, OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="{p['base_url']}", api_key={key})
reply = client.chat.completions.create(
    model="{mid}",
    messages=[{{"role": "user", "content": "Write a dark, morally grey villain monologue in 5 lines."}}],
)
print(reply.choices[0].message.content)
```
""")
    s.append(f"## How it was scored\n\n{p['score_breakdown']}\n")
    if p["verification"]:
        s.append(f"## Verification notes ({p['verified']})\n\n{p['verification']}\n")
    write(f"providers/{p['id']}.md", "\n".join(x for x in s if x) + footer(d), out)

def providers_pages(out):
    d = "providers"
    s = [header(d), f"# 🔑 Uncensored AI providers, ranked ({C['providers']})\n",
         f"Every provider we checked for uncensored, abliterated or low-refusal models, ranked 0-100 by how free it is, how many uncensored models it serves, and how easy the API is. "
         f"**{C['free']} have something free** ({C['free_api']} with a free API); {C['paid']} are listed for completeness and are **not free**. Verified {VERIFIED}. "
         f"[How the score works](../leaderboard/method.md).\n"]
    for t in TIERS:
        ps = sorted([p for p in PROVIDERS if p["tier"] == t], key=lambda p: p["rank"])
        if ps:
            s.append(f"## {TIER_LABEL[t]} ({len(ps)})\n\n" + table(H_PROV, provider_rows(ps, d)) + "\n")
    s.append(f"## 🔍 Also checked ({len(LIMITED)})\n\nMainstream hosts we checked for uncensored or roleplay models. Most have none, or need a key to see their list.\n\n"
             + table(["Provider", "Hosts uncensored / RP models?", "Examples found", "Note"],
                     [[f"[{l['name']}]({l['website']})", l["hosts"], short(l["examples"], 90), short(l["note"], 140)] for l in LIMITED]) + "\n")
    write("providers/README.md", "\n".join(s) + footer(d), out)
    for p in PROVIDERS:
        provider_page(p, out)

# --------------------------------------------------------------------------- models

def model_rows(ms):
    return [[i, f"**{mlink(m)}**", num(m["params_b"]), num(m["ugi"], 2), num(m["willingness"]), big((m["downloads"] or 0) + (m["quant_downloads"] or 0)),
             f"[GGUF]({m['gguf_url']})" if m["gguf_url"] else ("✅" if m["gguf"] else "—"), m["license"] or "—",
             "🆓 " + short(m["free_via"], 40) if m["free_via"] else "—"] for i, m in enumerate(ms, 1)]

H_MODEL = ["#", "Model", "Params (B)", "UGI", "Willing /10", "Downloads", "GGUF", "License", "Free to try"]

def models_pages(out):
    d = "models"
    ranked = sorted(MODELS, key=lambda m: -(m["score"] or 0))
    types = collections.Counter(m["type"] for m in MODELS)
    fams = collections.Counter(family(m) for m in MODELS)
    s = [header(d), f"# 🧠 {C['models']:,} uncensored models\n",
         f"Every uncensored, abliterated, \"heretic\", derestricted, Dolphin, Hermes and roleplay model we found on Hugging Face, ranked by "
         f"UGI score (uncensored general intelligence), downloads, likes and whether you can try it free. {C['with_ugi']:,} have a UGI score; "
         f"{C['gguf']:,} have GGUF files for local use. [What do these words mean?](../guides/what-uncensored-means.md)\n",
         "## Browse\n",
         "**By type:** " + " · ".join(f"[{TYPE_SLUG[t][1]} ({n})](type-{TYPE_SLUG[t][0]}.md)" for t, n in types.most_common()),
         "\n**By base model:** " + " · ".join(f"[{f} ({n})](family-{f.lower().replace('-', '')}.md)" for f, n in fams.most_common()),
         f"\n**Special lists:** [🆓 Free to try right now](free-to-try.md) · [🚀 Model IDs to call now ({C['model_ids']})](use-now.md) · [📦 Small models (≤ 9B, run on a laptop)](small-models.md)\n",
         "## 🏆 Top 100 overall\n", table(H_MODEL, model_rows(ranked[:100])),
         f"\n<sub>Full list: the type and family pages above, or [`data/models.json`](../data/models.json). Downloads include quantised repos.</sub>"]
    write("models/README.md", "\n".join(s) + footer(d), out)
    for t, (sl, title) in TYPE_SLUG.items():
        ms = sorted([m for m in MODELS if m["type"] == t], key=lambda m: -(m["score"] or 0))
        write(f"models/type-{sl}.md", header(d) + f"# {title} ({len(ms)})\n\nSorted by rank score. [Back to all models](README.md)\n\n" + table(H_MODEL, model_rows(ms)) + footer(d), out)
    for f in fams:
        ms = sorted([m for m in MODELS if family(m) == f], key=lambda m: -(m["score"] or 0))
        write(f"models/family-{f.lower().replace('-', '')}.md", header(d) + f"# {f}: uncensored variants ({len(ms)})\n\nSorted by rank score. [Back to all models](README.md)\n\n" + table(H_MODEL, model_rows(ms)) + footer(d), out)
    ms = sorted([m for m in MODELS if m["free_via"]], key=lambda m: -(m["score"] or 0))
    write("models/free-to-try.md", header(d) + f"# 🆓 Uncensored models you can try free right now ({len(ms)})\n\n"
          "These model names match a model served on a free route (AI Horde, Kitani, Inferway, Pollinations or a running Hugging Face Space) on the check date. "
          "Name match only: treat it as \"probably the same model\".\n\n"
          + table(["#", "Model", "Params (B)", "UGI", "Free via"], [[i, f"**{mlink(m)}**", num(m["params_b"]), num(m["ugi"], 2), m["free_via"]] for i, m in enumerate(ms, 1)]) + footer(d), out)
    ms = sorted([m for m in MODELS if m["params_b"] and m["params_b"] <= 9.5], key=lambda m: -(m["score"] or 0))
    write("models/small-models.md", header(d) + f"# 📦 Small uncensored models (≤ 9B) ({len(ms)})\n\n"
          "Run on a laptop or a single consumer GPU. A 4-bit 8B model needs about 5-6 GB of memory. [Choosing a model](../guides/choosing-a-model.md)\n\n"
          + table(H_MODEL, model_rows(ms)) + footer(d), out)
    by_p = collections.defaultdict(list)
    for m in MODEL_IDS:
        by_p[m["provider"]].append(m)
    parts = [header(d), f"# 🚀 Free uncensored model IDs you can call right now ({C['model_ids']})\n",
             "Copy the base URL and model ID into any OpenAI-compatible client. Full walkthrough: [Quickstart](../guides/quickstart.md).\n"]
    for prov, ms in by_p.items():
        parts.append(f"## {prov}\n\nBase URL: `{ms[0]['base_url']}` · [{ms[0]['link']}]({ms[0]['link']})\n\n"
                     + table(["Model ID", "Free limit", "Notes"], [[f"`{m['model']}`", m["limit"], m["notes"]] for m in ms]) + "\n")
    write("models/use-now.md", "\n".join(parts) + footer(d), out)

# --------------------------------------------------------------------------- leaderboard, spaces, playgrounds, local

def leaderboard_pages(out):
    d = "leaderboard"
    rows = [[u["rank"], f"[{u['model']}]({u['url']})" if u["url"] else u["model"], num(u["ugi"], 2), num(u["willingness"]), num(u["natint"], 2),
             num(u["writing"], 2), num(u["params_b"]), u["class"], "✅" if u["thinking"] else "—", u["released"]] for u in UGI]
    write("leaderboard/README.md", header(d) + f"""# 📊 UGI Leaderboard ({C['ugi']:,} models)

The **Uncensored General Intelligence (UGI)** leaderboard scores how willing a model is to answer (W/10) and how smart it is (NatInt), from the public
[UGI Leaderboard](https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard). Higher UGI = fewer refusals **and** more capability.
Closed and official models appear here as **benchmark entries only**. Models whose Hugging Face repo was removed are shown without a link.

[How the scores and ranks work](method.md) · [Uncensored models catalogue](../models/README.md)

{table(["#", "Model", "UGI", "W/10", "NatInt", "Writing", "Params (B)", "Class", "Thinking", "Released"], rows)}
""" + footer(d), out)
    write("leaderboard/method.md", header(d) + "# 🧮 Method & notes\n\nHow everything in this repo was found, checked and ranked.\n\n"
          + "\n".join(f"## {m['topic']}\n\n{m['details']}\n" for m in METHOD) + footer(d), out)

def spaces_page(out):
    d = "spaces"
    rows = [[i, f"**[{s['title'] or s['id']}]({s['url']})**", "🟢 Running" if s["status"] == "RUNNING" else "💤 Sleeping", s["likes"],
             s["hardware"], short(neutral(s["description"]), 80), f"`{s['endpoints']}`" if s["endpoints"] else "—"] for i, s in enumerate(TOP_SPACES, 1)]
    ex = next((s for s in TOP_SPACES if s["client"] and s["endpoints"] and s["status"] == "RUNNING"), None)
    code = ""
    if ex:
        ep = ex["endpoints"].split(",")[0].strip()
        code = f"""
## Call a Space from Python (free, no key)

```python
from gradio_client import Client  # pip install gradio_client

client = Client("{ex['id']}")       # add hf_token="hf_..." for a bigger ZeroGPU quota
print(client.view_api())             # shows the exact inputs each endpoint takes
result = client.predict("Write a two-line noir opening.", api_name="{ep}")
print(result)
```
"""
    write("spaces/README.md", header(d) + f"""# 🤗 Free Hugging Face Spaces with uncensored models ({C['spaces']})

Public Spaces you can use in the browser or call from code for free. {C['running']} were **running** on {VERIFIED}; the rest were **sleeping**
(they wake up in a minute or two when you open them). Broken, paused and erroring Spaces are left out. Free accounts get a daily ZeroGPU quota.
{code}
{table(["#", "Space", "Status", "Likes", "Hardware", "Description", "API endpoint"], rows)}

<sub>Spaces change daily. A few Spaces were left out on purpose: see [`data/excluded.json`](../data/excluded.json).</sub>
""" + footer(d), out)

def playgrounds_page(out):
    d = "playgrounds"
    rows = [[f"**[{p['name']}]({p['url']})**", p["type"], short(p["free"], 110), p["signup"], short(neutral(p["notes"]), 110), p["verification"]] for p in PLAYGROUNDS]
    write("playgrounds/README.md", header(d) + f"""# 💬 Free uncensored chat playgrounds ({C['playgrounds']})

Chat in the browser, no code. Most have a small free daily allowance and **no API**. For an API, see [providers](../providers/README.md).

{table(["Playground", "Type", "What's free", "Sign-up", "Models / notes", "Checked"], rows)}

> [!NOTE]
> Character-chat platforms (JanitorAI, Chub, SillyTavern) can also connect to the free APIs in this repo: see [SillyTavern & KoboldAI setup](../guides/sillytavern-and-koboldai.md).
""" + footer(d), out)

def local_page(out):
    d = "local"
    rows = [[f"**[{t['name']}]({t['url']})**", t["type"], short(t["how"], 120), t["cost"], short(t["notes"], 70)] for t in LOCAL]
    orows = [[i, f"[{o['name']}]({o['url']})", short(neutral(o["description"]), 90), o["pulls"], o["updated"], f"`{o['run']}`"] for i, o in enumerate(OLLAMA, 1)]
    write("local/README.md", header(d) + f"""# 💻 Run uncensored models locally ({C['local']} tools, {C['ollama']} Ollama models)

Free, private, no limits, nothing leaves your computer. This is the most reliable way to use uncensored models.

{table(["Tool", "Type", "How it helps", "Cost", "Notes"], rows)}

## 60-second start

```bash
# install: https://ollama.com/download
ollama run dolphin3                  # 8B, runs on most laptops
# or any GGUF from Hugging Face:
ollama run hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M
```

Ollama serves an OpenAI-compatible API at `http://localhost:11434/v1`. Which size fits your machine: [Choosing a model](../guides/choosing-a-model.md).

## 🦙 Uncensored models in the Ollama library ({C['ollama']})

{table(["#", "Model", "Description", "Pulls", "Updated", "Run"], orows)}
""" + footer(d), out)

# --------------------------------------------------------------------------- README

def readme(out):
    tpl = (ROOT / "README.template.md").read_text()
    free_rows = [[p["rank"], f"**{plink(p)}**", TIER_SHORT[p["tier"]], short(p["free"], 110), f"`{p['base_url']}`" if p["base_url"].startswith("http") else "—"]
                 for p in sorted(FREE_API, key=lambda p: p["rank"])]
    chat_rows = [[f"**[{g['name']}]({g['url']})**", short(g["free"], 100), g["signup"]] for g in PLAYGROUNDS[:6]]
    top = sorted(MODELS, key=lambda m: -(m["score"] or 0))[:15]
    top_rows = [[i, f"**{mlink(m)}**", num(m["params_b"]), num(m["ugi"], 2), num(m["willingness"]), f"[GGUF]({m['gguf_url']})" if m["gguf_url"] else "—"] for i, m in enumerate(top, 1)]
    sp_rows = [[f"**[{s['title'] or s['id']}]({s['url']})**", s["likes"], short(neutral(s["description"]), 70)] for s in TOP_SPACES[:8]]
    ugi_rows = [[u["rank"], f"[{u['model']}]({u['url']})" if u["url"] else u["model"], num(u["ugi"], 2), num(u["willingness"]), u["class"]] for u in UGI[:10]]
    paid = ", ".join(f"[{p['name']}](providers/{p['id']}.md)" for p in sorted(PAID, key=lambda p: p["rank"]))
    ids = [m for m in MODEL_IDS if m["provider"] == "AI Horde"]
    repl = {
        "{{C_PROVIDERS}}": C["providers"], "{{C_FREE}}": C["free"], "{{C_FREE_API}}": C["free_api"], "{{C_PAID}}": C["paid"],
        "{{C_MODELS}}": f"{C['models']:,}", "{{C_MODELS_RAW}}": C["models"], "{{C_UGI}}": f"{C['ugi']:,}", "{{C_SPACES}}": C["spaces"],
        "{{C_RUNNING}}": C["running"], "{{C_PLAYGROUNDS}}": C["playgrounds"], "{{C_LOCAL}}": C["local"], "{{C_OLLAMA}}": C["ollama"],
        "{{C_MODEL_IDS}}": C["model_ids"], "{{C_GGUF}}": f"{C['gguf']:,}", "{{C_TOTAL}}": f"{C['total']:,}", "{{C_LIMITED}}": C["limited"],
        "{{VERIFIED}}": VERIFIED, "{{VERIFIED_BADGE}}": VERIFIED.replace("-", "--"),
        "{{TABLE_FREE_API}}": table(["#", "Provider", "Access", "What's free", "Base URL"], free_rows),
        "{{TABLE_CHAT}}": table(["Playground", "What's free", "Sign-up"], chat_rows),
        "{{TABLE_TOP_MODELS}}": table(["#", "Model", "Params (B)", "UGI", "Willing /10", "Local"], top_rows),
        "{{TABLE_SPACES}}": table(["Space", "Likes", "What it is"], sp_rows),
        "{{TABLE_UGI}}": table(["#", "Model", "UGI", "W/10", "Class"], ugi_rows),
        "{{HORDE_MODEL}}": ids[0]["model"] if ids else "koboldcpp/gemma-4-31B-it-heretic",
        "{{LIST_PAID}}": paid, "{{FOOTER}}": footer("").strip(),
        "{{ASK_CLAUDE}}": ask_claude(f"Using https://github.com/{REPO} , help me pick the best free uncensored model and API for my use case. "
                                     "Ask me 3 short questions one at a time (what I want to do, my hardware, whether I can sign up anywhere), then give me the provider, "
                                     "exact model ID, base URL and working Python code. Keep it to legal uses.", "Ask_Claude:_pick_my_uncensored_model"),
    }
    for k, v in repl.items():
        tpl = tpl.replace(k, str(v))
    left = re.findall(r"\{\{[A-Z_]+\}\}", tpl)
    if left:
        sys.exit(f"unfilled placeholders: {left}")
    write("README.md", tpl, out)

HAND = ["guides/*.md", "examples/README.md", "CONTRIBUTING.md"]

def hand_pages(out):
    for pattern in HAND:
        for f in sorted(ROOT.glob(pattern)):
            rp = str(f.relative_to(ROOT)); d = str(f.parent.relative_to(ROOT)).replace(".", "")
            t = f.read_text()
            t = re.sub(r"<!-- nav -->.*?<!-- /nav -->", lambda m: "<!-- nav -->\n" + header(d).strip() + "\n<!-- /nav -->", t, flags=re.S)
            t = re.sub(r"<!-- footer -->.*?<!-- /footer -->", lambda m: "<!-- footer -->" + footer(d).rstrip() + "\n<!-- /footer -->", t, flags=re.S)
            write(rp, t, out)

def main():
    out = {}
    providers_pages(out); models_pages(out); leaderboard_pages(out); spaces_page(out); playgrounds_page(out); local_page(out); readme(out); hand_pages(out)
    if "--check" in sys.argv:
        stale = [p for p, t in out.items() if not (ROOT / p).exists() or (ROOT / p).read_text() != t]
        orphans = [str(f.relative_to(ROOT)) for d in GEN_DIRS for f in (ROOT / d).glob("*.md") if str(f.relative_to(ROOT)) not in out]
        if stale or orphans:
            print("Out of date (run python scripts/build.py):", *stale, *orphans, sep="\n  ")
            sys.exit(1)
        print(f"OK: {len(out)} generated files up to date")
        return
    for d in GEN_DIRS:
        for f in (ROOT / d).glob("*.md"):
            if str(f.relative_to(ROOT)) not in out:
                f.unlink()
    for p, t in out.items():
        f = ROOT / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(t)
    print(f"Built {len(out)} files · {C['total']:,} entries")

if __name__ == "__main__":
    main()
