#!/usr/bin/env python3
"""Running $ for P0 brief 20261213T002501Z, summed from the per-call usage logs (engine list price, unverified)."""
import json, os, collections
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H))
def jl(p):
    return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []
out = collections.OrderedDict()
out["stage2_aids"] = sum(r["est_cost_usd"] for r in jl(os.path.join(R, "logs/aids/production_20261212/usage.jsonl")))
base = int(open(os.path.join(H, "deck_usage_baseline.txt")).read())
base2 = int(open(os.path.join(H, "deck_usage_baseline_b234.txt")).read()) if os.path.exists(os.path.join(H, "deck_usage_baseline_b234.txt")) else None
allrows = jl(os.path.join(R, "logs/deck_usage.jsonl"))
rows = allrows[base:base2]
rows234 = allrows[base2:] if base2 is not None else []
def tagged(r, keys): return any(k in r.get("tag", "") for k in keys)
EMGS = ("EM-", "GS-")
out["stage3_chem11_decks"] = sum(r.get("usd", r.get("usd_est", 0)) for r in rows if tagged(r, ("SS1.1_Introduction_to_Chemistry",)))
out["stage4_emgs_decks"] = sum(r.get("usd", r.get("usd_est", 0)) for r in rows if tagged(r, EMGS))
out["other_deck_rows"] = sum(r.get("usd", r.get("usd_est", 0)) for r in rows if not tagged(r, ("SS1.1_Introduction_to_Chemistry",) + EMGS))
out["stage4_survey"] = sum(r["usd_est"] for r in jl(os.path.join(H, "survey_usage.jsonl")))
for f, k in (("aids_chem11_usage.jsonl", "stage3_chem11_aids"), ("aids_emgs_usage.jsonl", "stage4_emgs_aids")):
    out[k] = sum(r["est_cost_usd"] for r in jl(os.path.join(H, f)))
# P0 brief 20261213T165110Z: EM/GS batches 2-4 (cap $200 for the whole production run)
B234 = {"b2": ("EM-SS2.2_Reflection", "EM-SS2.8_Commercial", "EM-SS3.2_Probability", "GS-SS1.5_Respiration", "GS-SS1.6_Plant"),
        "b3": ("EM-SS2.4_Area_of_Polygons", "EM-SS3.1_Statistics", "GS-SS1.7_Micro", "GS-SS2.4_Acids", "GS-SS2.2_Chemical_Families"),
        "b4": ("EM-SS2.1_Similarity", "EM-SS2.3_Trig", "GS-SS2.1_The_Periodic", "GS-SS2.3_Chemical_Bonding", "GS-SS2.5_Rates")}
AID_UNITS = {"b2": ("SS2.2_Reflection", "SS2.8_Commercial", "SS3.2_Probability", "SS1.5_Respiration", "SS1.6_Plant"),
             "b3": ("SS2.4_Area_of_Polygons", "SS3.1_Statistics", "SS1.7_Micro", "SS2.4_Acids", "SS2.2_Chemical_Families"),
             "b4": ("SS2.1_Similarity", "SS2.3_Trig", "SS2.1_The_Periodic", "SS2.3_Chemical_Bonding", "SS2.5_Rates")}
for b, keys in B234.items():
    out[f"{b}_decks"] = sum(r.get("usd", r.get("usd_est", 0)) for r in rows234 if tagged(r, keys))
out["b234_other_deck_rows"] = sum(r.get("usd", r.get("usd_est", 0)) for r in rows234 if not any(tagged(r, k) for k in B234.values()))
aids234 = jl(os.path.join(H, "aids_b234_usage.jsonl"))
for b, keys in AID_UNITS.items():
    out[f"{b}_aids"] = sum(r["est_cost_usd"] for r in aids234 if any(k in json.dumps(r) for k in keys))
out["b234_aids_unmatched"] = sum(r["est_cost_usd"] for r in aids234) - sum(out[f"{b}_aids"] for b in AID_UNITS)
out["b234_survey"] = sum(r["usd_est"] for r in jl(os.path.join(H, "survey_b234_usage.jsonl")))
out["TOTAL"] = sum(out.values())
for k, v in out.items(): print(f"{k:22s} ${v:8.3f}")
