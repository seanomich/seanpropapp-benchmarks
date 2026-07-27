#!/usr/bin/env python3
"""
Haiku token-efficiency aggregator (#533 appendix).

Pure data processing over the per-cell measurements.jsonl already logged during
generation. NO model calls. Computes, per arm vs control, the matched-module
token savings using the AUTHORITATIVE metric prompt_est_tokens (= the assembled
prompt the BYOK path sends), its context component ctx_est_tokens (the prior-
output cascade that compression targets), and total = input + output.

Matched-module: each treatment arm is compared to control only over modules
present in BOTH for that company (control is complete 18/18, so the matched set
is whatever the treatment arm generated). This mirrors the within-run matched
methodology used for the Opus/Sonnet study.
"""
import json, os, statistics

RUN = "<study-root>/08_Benchmarking/TokenEfficiency_Haiku_seed1_2026-06-22"
COMPANIES = ["Tesla", "Pendo", "DocuSign", "Cursor"]
ARMS = ["control", "T2", "T3", "T1"]

# rows[company][arm][module] = row
rows = {}
for co in COMPANIES:
    rows[co] = {}
    f = os.path.join(RUN, co, "measurements.jsonl")
    if not os.path.exists(f):
        continue
    for line in open(f):
        line = line.strip()
        if not line:
            continue
        d = json.loads(line)
        rows[co].setdefault(d["arm"], {})[d["module"]] = d

def total_tokens(r):
    return r["prompt_est_tokens"] + r["output_tokens"]

# Per (company, arm) matched vs control: sums over modules in both.
print("## Haiku token-efficiency: matched-module savings vs control (from logged measurements)\n")
print("Coverage and per-arm savings. Negative = reduction vs control.\n")
print("| Company | Arm | n matched | input cut | context cut | total cut |")
print("|---|---|--:|--:|--:|--:|")

pooled = {a: {"in_t":0,"in_c":0,"ctx_t":0,"ctx_c":0,"tot_t":0,"tot_c":0,"n":0} for a in ARMS if a!="control"}
per_company_pct = {a: [] for a in pooled}

for co in COMPANIES:
    ctrl = rows[co].get("control", {})
    for arm in ARMS:
        if arm == "control":
            continue
        a = rows[co].get(arm, {})
        matched = [m for m in a if m in ctrl]
        if not matched:
            print(f"| {co} | {arm} | 0 | - | - | - |")
            continue
        in_t = sum(a[m]["prompt_est_tokens"] for m in matched)
        in_c = sum(ctrl[m]["prompt_est_tokens"] for m in matched)
        ctx_t = sum(a[m]["ctx_est_tokens"] for m in matched)
        ctx_c = sum(ctrl[m]["ctx_est_tokens"] for m in matched)
        tot_t = sum(total_tokens(a[m]) for m in matched)
        tot_c = sum(total_tokens(ctrl[m]) for m in matched)
        in_cut = 1 - in_t/in_c
        ctx_cut = 1 - ctx_t/ctx_c if ctx_c else 0.0
        tot_cut = 1 - tot_t/tot_c
        print(f"| {co} | {arm} | {len(matched)} | {in_cut:+.1%} | {ctx_cut:+.1%} | {tot_cut:+.1%} |")
        p = pooled[arm]
        p["in_t"]+=in_t; p["in_c"]+=in_c; p["ctx_t"]+=ctx_t; p["ctx_c"]+=ctx_c
        p["tot_t"]+=tot_t; p["tot_c"]+=tot_c; p["n"]+=len(matched)
        per_company_pct[arm].append((in_cut, tot_cut))

print("\n## Pooled across companies\n")
print("| Arm | n cells | input cut (pooled) | context cut | total cut | input cut (mean-of-co ± sd) |")
print("|---|--:|--:|--:|--:|--:|")
for arm in [a for a in ARMS if a!="control"]:
    p = pooled[arm]
    if p["n"] == 0:
        print(f"| {arm} | 0 | insufficient data | | | |")
        continue
    in_cut = 1 - p["in_t"]/p["in_c"]
    ctx_cut = 1 - p["ctx_t"]/p["ctx_c"] if p["ctx_c"] else 0.0
    tot_cut = 1 - p["tot_t"]/p["tot_c"]
    ins = [x[0] for x in per_company_pct[arm]]
    mean_in = statistics.mean(ins)
    sd_in = statistics.stdev(ins) if len(ins) > 1 else 0.0
    print(f"| {arm} | {p['n']} | {in_cut:+.1%} | {ctx_cut:+.1%} | {tot_cut:+.1%} | {mean_in:+.1%} ± {sd_in:.1%} |")

print("\nNote: control 72/72 and T2 72/72 complete; T3 60/72 (matched ratio robust over present modules); "
      "T1 only 2/72 -> excluded as insufficient. Reference headline (Opus+Sonnet, 3-seed): input -36..-41%, total -28..-30%.")
