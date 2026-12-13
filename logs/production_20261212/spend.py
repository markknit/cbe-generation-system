#!/usr/bin/env python3
"""Running $ for P0 brief 20261213T002501Z, summed from the per-call usage logs (engine list price, unverified)."""
import json, os, collections
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H))
def jl(p):
    return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []
out = collections.OrderedDict()
out["stage2_aids"] = sum(r["est_cost_usd"] for r in jl(os.path.join(R, "logs/aids/production_20261212/usage.jsonl")))
base = int(open(os.path.join(H, "deck_usage_baseline.txt")).read())
rows = jl(os.path.join(R, "logs/deck_usage.jsonl"))[base:]
def tagged(r, keys): return any(k in r.get("tag", "") for k in keys)
EMGS = ("EM-", "GS-")
out["stage3_chem11_decks"] = sum(r.get("usd", r.get("usd_est", 0)) for r in rows if tagged(r, ("SS1.1_Introduction_to_Chemistry",)))
out["stage4_emgs_decks"] = sum(r.get("usd", r.get("usd_est", 0)) for r in rows if tagged(r, EMGS))
out["other_deck_rows"] = sum(r.get("usd", r.get("usd_est", 0)) for r in rows if not tagged(r, ("SS1.1_Introduction_to_Chemistry",) + EMGS))
out["stage4_survey"] = sum(r["usd_est"] for r in jl(os.path.join(H, "survey_usage.jsonl")))
for f, k in (("aids_chem11_usage.jsonl", "stage3_chem11_aids"), ("aids_emgs_usage.jsonl", "stage4_emgs_aids")):
    out[k] = sum(r["est_cost_usd"] for r in jl(os.path.join(H, f)))
out["TOTAL"] = sum(out.values())
for k, v in out.items(): print(f"{k:22s} ${v:8.3f}")
