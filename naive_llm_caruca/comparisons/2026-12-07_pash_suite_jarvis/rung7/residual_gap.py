#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""residual_gap.py -> rung7/residual_gap.json (task 026)

For every script where a no-cat set is still over 1.10x PaSh's own time (nocat_comparison.json), read PaSh's compiled plan from the
instrumented pass (logs/<script>__<set>__instrumented.log.gz) and the split recipes PaSh received (answers/<script>.jsonl, method "as
PaSh passes them"). Records per script: splitters in each plan (r_split = round-robin, auto-split = consecutive chunks), the commands
split by one set and not the other, and the command lines where the set offers no round-robin recipe while PaSh's own files do."""
import glob, gzip, json, re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
NC = json.loads((HERE / "nocat_comparison.json").read_text())
SL = ["merged"] if (HERE / "merged").exists() else [p.name for p in HERE.glob("2026-*")]

def find(pattern):
    for s in SL:
        g = glob.glob(str(HERE / s / pattern))
        if g:
            return g[0]

def plan(sid, s):
    f = find(f"logs/{sid.replace('/', '_')}__{s}__instrumented.log.gz")
    if not f:
        return None
    t = gzip.open(f, "rt", errors="replace").read()
    return {"r_split": t.count("runtime/r_split"), "auto_split": t.count("runtime/auto-split"),
            "r_wrap": len(re.findall(r"r_wrap bash -c", t)), "r_merge": t.count("runtime/r_merge")}

def recipes(sid):
    f = find(f"answers/{sid.replace('/', '_')}.jsonl") or find(f"answers/{sid.replace('/', '_')}.jsonl.gz")
    if not f:
        return {}
    op = gzip.open if f.endswith(".gz") else open
    out = {}
    for l in op(f, "rt"):
        r = json.loads(l)
        if r.get("method") == "as PaSh passes them":
            out.setdefault(r["set"], {})[(r["command"], r["invocation"])] = {x.get("split") for x in (r.get("split_recipes") or [])}
    return out

res = {}
for s7 in ("naive-sed2-nocat", "caruca-pash-all-nocat"):
    rows = {}
    for sid in NC["sets"][s7]["slower_ids"]:
        p = NC["per_script"][sid]
        rec = recipes(sid)
        own, mine = rec.get("pash-own", {}), rec.get(s7, {})
        no_rr = sorted({c for (c, inv), k in mine.items() if k and "ROUND_ROBIN_PLAIN" not in k and "ROUND_ROBIN_PLAIN" in own.get((c, inv), set())})
        splits = NC["validation"]["split_commands"].get(sid, {})
        rows[sid] = {"ratio": p[s7] / p["pash-own"], "plan_own": plan(sid, "pash-own"), "plan_set": plan(sid, s7),
                     "split_only_set": sorted(set(splits.get(s7, [])) - set(splits.get("pash-own", []))),
                     "split_only_own": sorted(set(splits.get("pash-own", [])) - set(splits.get(s7, []))),
                     "no_round_robin_where_own_offers_it": no_rr}
    def cause(r):
        if r["split_only_own"]:
            return "loses a split PaSh's own files make: " + ", ".join(r["split_only_own"])
        if r["no_round_robin_where_own_offers_it"]:
            return "offers consecutive chunks only for " + ", ".join(r["no_round_robin_where_own_offers_it"]) + " (extra split stage)"
        if r["split_only_set"]:
            return "splits more: " + ", ".join(r["split_only_set"])
        return "same splits and recipes (unexplained)"
    for r in rows.values():
        r["cause"] = cause(r)
    res[s7] = {"scripts": rows, "by_cause": Counter(r["cause"].split(":")[0].split(" (")[0].split(" for ")[0] for r in rows.values())}
(HERE / "residual_gap.json").write_text(json.dumps(res, indent=1, sort_keys=True, default=list))
for s7, v in res.items():
    print("==", s7, dict(v["by_cause"]))
    for sid, r in sorted(v["scripts"].items(), key=lambda kv: -kv[1]["ratio"]):
        print(f"  {sid:22s} x{r['ratio']:.2f}  {r['cause']}  plans own {r['plan_own']} set {r['plan_set']}")
