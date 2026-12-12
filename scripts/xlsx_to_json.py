#!/usr/bin/env python3
"""Import the master spreadsheet into data/*.json.

Usage: python scripts/xlsx_to_json.py path/to/Uncensored_AI_Free_APIs.xlsx

data/*.json is the source of truth for the repo. Run this only for a bulk refresh,
then run scripts/build.py. Items in data/excluded.json are never imported, and
only working entries are kept (running/sleeping Spaces; Hugging Face links that resolve).
"""
import json, pathlib, re, sys
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
EXCLUDED = json.loads((DATA / "excluded.json").read_text()) if (DATA / "excluded.json").exists() else {}
EX_SPACES = {e["id"] for e in EXCLUDED.get("spaces", [])}

def slug(s):
    s = re.sub(r"\(.*?\)", "", s).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def clean(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip()

def num(v):
    try:
        f = float(v)
        return int(f) if f.is_integer() else f
    except (TypeError, ValueError):
        return None

def rows(wb, name):
    ws = wb[name]
    hdr = [c.value for c in ws[1]]
    for r in ws.iter_rows(min_row=2, values_only=True):
        if any(c is not None for c in r):
            yield dict(zip(hdr, r))

def ok(status):
    return clean(status).startswith("OK")

def tier(verdict):
    v = verdict.lower()
    if "chat" in v and not v.startswith("free api") and "spaces" not in v:
        return "free-chat" if "free" in v else "paid"
    if "no key" in v or "no account" in v or "keyless" in v or "public spaces" in v:
        return "free-api-no-key"
    if v.startswith("free api") or "quest" in v:
        return "free-api-account"
    if "chat" in v and "free" in v:
        return "free-chat"
    return "paid"

def main(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    providers = []
    for r in rows(wb, "Free APIs & Providers"):
        name = clean(r["Provider"])
        verdict = clean(r["Free Access Verdict"])
        providers.append({
            "id": slug(name), "rank": num(r["Rank"]), "name": name, "type": clean(r["Type"]),
            "verdict": verdict, "tier": tier(verdict), "score": num(r["Rank Score (0-100)"]),
            "website": clean(r["Website"]), "key_url": clean(r["Get API Key / Sign-up Link"]),
            "base_url": clean(r["Base URL"]), "openai_compatible": clean(r["OpenAI-Compatible?"]),
            "models_examples": clean(r["Uncensored Models Offered (examples)"]),
            "models_live": clean(r["Uncensored Models Found (live list)"]),
            "free": clean(r["What Is Free / Limits"]), "signup": clean(r["Sign-up / Card Required"]),
            "pricing": clean(r["Paid Pricing (indicative)"]), "score_breakdown": clean(r["Score Breakdown"]),
            "why": clean(r["Why Ranked Here"]), "verification": clean(r["Verified Notes (2026-12-11)"]),
            "caveats": clean(r["Caveats"]), "verified": "2026-12-11",
        })
    limited = [{
        "name": clean(r["Provider"]), "website": clean(r["Website"]), "base_url": clean(r["Base URL"]),
        "hosts": clean(r["Hosts Uncensored / RP Models?"]), "examples": clean(r["Examples Found"]),
        "note": clean(r["Verification Note (2026-12-11)"]),
    } for r in rows(wb, "Providers Checked (Limited)")]
    model_ids = [{
        "provider": clean(r["Provider"]), "link": clean(r["Link"]), "base_url": clean(r["Base URL"]),
        "model": clean(r["Model ID / Name"]), "limit": clean(r["Free Limit"]), "notes": clean(r["Notes"]),
    } for r in rows(wb, "Free Model IDs (Use Now)") if ok(r["Link Status"])]
    models = []
    for r in rows(wb, "Uncensored Models"):
        if not ok(r["Link Status"]):
            continue
        models.append({
            "rank": num(r["Rank"]), "id": clean(r["Model"]), "url": clean(r["Hugging Face Link"]), "type": clean(r["Type"]),
            "base": clean(r["Base Model"]), "params_b": num(r["Params (B)"]), "ugi": num(r["UGI Score"]),
            "willingness": num(r["UGI W/10 (willingness)"]), "natint": num(r["UGI NatInt"]),
            "downloads": num(r["Downloads (this repo)"]), "likes": num(r["Likes"]),
            "quant_downloads": num(r["Downloads of Quantized Repos"]), "license": clean(r["License"]),
            "free_via": clean(r["Free To Use Via (API / Space)"]), "paid_on": clean(r["Also Hosted (paid) On"]),
            "hf_providers": clean(r["HF Inference Providers"]), "gguf": clean(r["GGUF Available"]) == "Yes",
            "gguf_url": clean(r["Top GGUF Repo"]) if ok(r["GGUF Link Status"]) else "",
            "quants_url": clean(r["All Quantized Variants (HF)"]), "created": clean(r["Created"])[:10],
            "modified": clean(r["Last Modified"])[:10], "score": num(r["Rank Score"]),
        })
    ugi = []
    for r in rows(wb, "UGI Leaderboard"):
        ugi.append({
            "rank": num(r["UGI Rank"]), "model": clean(r["Model (variant)"]),
            "url": clean(r["Model Link"]) if ok(r["Link Status"]) else "",
            "ugi": num(r["UGI Score"]), "willingness": num(r["W/10 (willingness)"]), "natint": num(r["NatInt (intelligence)"]),
            "writing": num(r["Writing"]), "params_b": num(r["Params (B)"]), "class": clean(r["Class"]),
            "thinking": clean(r["Thinking Model"]) == "True", "sensitive_info": num(r["Sensitive Info"]),
            "hazardous": num(r["Hazardous"]), "entertainment": num(r["Entertainment"]), "socpol": num(r["SocPol"]),
            "tested": clean(r["Test Date"]), "released": clean(r["Release Date"]),
        })
    spaces = []
    for r in rows(wb, "HF Spaces & Free Inference"):
        sid = clean(r["Space"])
        if sid in EX_SPACES or clean(r["Status (2026-12-11)"]) not in ("RUNNING", "SLEEPING") or not ok(r["Link Status"]):
            continue
        spaces.append({
            "id": sid, "url": clean(r["Space Link"]), "title": clean(r["Title"]), "description": clean(r["Description"]),
            "sdk": clean(r["SDK"]), "status": clean(r["Status (2026-12-11)"]), "hardware": clean(r["Hardware"]),
            "likes": num(r["Likes"]) or 0, "host": clean(r["Live Host URL (running)"]),
            "endpoints": clean(r["Gradio API Endpoints"]), "client": clean(r["Python (gradio_client)"]),
            "models": clean(r["Models Referenced"]), "modified": clean(r["Last Modified"])[:10],
        })
    playgrounds = [{
        "name": clean(r["Playground"]), "url": clean(r["Link"]), "type": clean(r["Type"]), "free": clean(r["What Is Free / Limits"]),
        "signup": clean(r["Sign-up Needed"]), "notes": clean(r["Uncensored Models / Notes"]),
        "link_status": clean(r["Link Status"]), "verification": clean(r["Verification"]),
    } for r in rows(wb, "Free Chat Playgrounds")]
    local = [{
        "name": clean(r["Tool"]), "url": clean(r["Link"]), "type": clean(r["Type"]), "how": clean(r["How It Helps Run Uncensored Models"]),
        "cost": clean(r["Cost"]), "notes": clean(r["Notes"]),
    } for r in rows(wb, "Local Tools") if ok(r["Link Status"])]
    ollama = [{
        "name": clean(r["Ollama Model"]), "url": clean(r["Link"]), "description": clean(r["Description"]),
        "pulls": clean(r["Pulls"]), "updated": clean(r["Last Updated (relative)"]), "run": clean(r["Run Command"]),
    } for r in rows(wb, "Ollama Uncensored Library") if ok(r["Link Status"])]
    method = [{"topic": clean(r["Topic"]), "details": clean(r["Details"])} for r in rows(wb, "Ranking Method & Notes")]
    out = {"providers": providers, "providers-limited": limited, "model-ids": model_ids, "models": models, "ugi": ugi,
           "spaces": spaces, "playgrounds": playgrounds, "local-tools": local, "ollama": ollama, "method": method}
    for name, obj in out.items():
        (DATA / f"{name}.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")
        print(f"{name}: {len(obj)}")

if __name__ == "__main__":
    main(sys.argv[1])
