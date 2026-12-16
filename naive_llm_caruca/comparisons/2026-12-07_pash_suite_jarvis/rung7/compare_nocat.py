#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""compare_nocat.py [RESULT_DIR ...] -> rung7/nocat_comparison.md and .json (task 026)

Rung 7 (Greenberg, 2026-12-15): the full-size comparison with the naive LLM's and Caruca's own `cat` files withheld. Reads the
timed rows (mode "plain") of the given rung 7 folders (default: rung7/merged if it exists, else every rung7/2026-* slice), keeps
the 53 scripts the 13 December report counted (report/numbers.json), and counts the way that report does: the median of the
repeats per script and set; "faster than bash" = more than 1.05x; "slower than PaSh's own" = more than 1.10x PaSh's own time;
typical = geometric mean. Rung 6's numbers for the sets with `cat` (from numbers.json) are set beside them. Ratios are always
taken within one run (each run's own PaSh's-own and bash times), so the two runs compare although they ran on other nodes.
Works on partial data: scripts missing from rung 7 are counted as missing, not dropped silently."""
import json, statistics, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOP = HERE.parent
CAP = 3600 * 0.99
NEW = {"naive-sed2-nocat": "naive-sed2", "caruca-pash-all-nocat": "caruca-pash-all"}
NAMES = {"pash-own": "PaSh's own files", "naive-sed2": "Naive LLM (rung 6, with cat)", "naive-sed2-nocat": "Naive LLM, cat withheld",
         "caruca-pash-all": "Caruca (rung 6, with cat)", "caruca-pash-all-nocat": "Caruca, cat withheld"}

dirs = [Path(a) for a in sys.argv[1:]] or ([HERE / "merged"] if (HERE / "merged").exists() else sorted(HERE.glob("2026-*")))
rows = [json.loads(l) for d in dirs if (d / "results.jsonl").exists() for l in open(d / "results.jsonl") if l.strip()]
inst = [r for r in rows if r.get("mode") == "instrumented"]
rows = [r for r in rows if r.get("mode") == "plain"]
r6 = json.load(open(TOP / "report/numbers.json"))["full"]["per_script"]

by = defaultdict(lambda: defaultdict(list))
for r in rows:
    if r["id"] in r6:
        by[r["id"]][r["set"]].append(r)


def med(rs):
    if not rs or any(r["seconds"] >= CAP for r in rs):
        return None
    return statistics.median(r["seconds"] for r in rs)


per = {}
for sid in sorted(r6):
    d = by.get(sid, {})
    row = {"group": sid.split("/")[0], "repeats": {s: len(v) for s, v in d.items()},
           "right": {s: all(r["same_as_bash"] for r in v) for s, v in d.items() if s != "bash"}}
    for s in ["bash", "pash-own", *NEW]:
        row[s] = med(d.get(s))
    for s in ("bash", "pash-own", "naive-sed2", "caruca-pash-all"):  # rung 6, for the side-by-side
        row["r6_" + s] = r6[sid].get(s)
    per[sid] = row


def summary(get_t, get_own, get_bash, right=None):
    pairs = [(get_t(r), get_own(r), get_bash(r)) for r in per.values()]
    pairs = [(t, o, b) for t, o, b in pairs if t and o and b]
    if not pairs:
        return None
    vs_own = [t / o for t, o, b in pairs]
    vs_bash = [b / t for t, o, b in pairs]
    return {"n": len(pairs), "vs_own_geomean": statistics.geometric_mean(vs_own), "slower_than_own": sum(x > 1.10 for x in vs_own),
            "faster_than_own": sum(x < 1 / 1.10 for x in vs_own), "vs_bash_geomean": statistics.geometric_mean(vs_bash),
            "faster_than_bash": sum(x > 1.05 for x in vs_bash)}


out = {"sources": [str(d.relative_to(TOP)) for d in dirs], "scripts_in_report": len(r6),
       "scripts_with_rows": sum(1 for r in per.values() if r["bash"] is not None), "sets": {}, "per_script": per}
out["sets"]["pash-own"] = summary(lambda r: r["pash-own"], lambda r: r["pash-own"], lambda r: r["bash"])
for s, old in NEW.items():
    out["sets"][s] = summary(lambda r, s=s: r[s], lambda r: r["pash-own"], lambda r: r["bash"])
    out["sets"][s]["wrong_output"] = sorted(k for k, r in per.items() if r["right"].get(s) is False)
    out["sets"][old] = summary(lambda r, o=old: r["r6_" + o], lambda r: r["r6_pash-own"], lambda r: r["r6_bash"])
# validation: repeats, the instrumented pass, cat never split under the no-cat sets, PaSh's own agreeing with rung 6
SETS7 = ["bash", "pash-own", *NEW]
isplit = defaultdict(dict)
for r in inst:
    if r["id"] in r6:
        isplit[r["id"]][r["set"]] = r.get("split_commands") or []
import gzip, re


def cat_split(sid, s):
    stem = sid.replace("/", "_")
    for d in dirs:
        for f in (d / "answers" / f"{stem}.jsonl", d / "answers" / f"{stem}.jsonl.gz"):
            if f.exists():
                op = gzip.open if f.suffix == ".gz" else open
                for l in op(f, "rt"):
                    if '"cat"' in l:
                        r = json.loads(l)
                        if r.get("set") == s and r.get("command") == "cat" and r.get("allows_split"):
                            return True
        g = d / "logs" / f"{stem}__{s}__instrumented.log.gz"
        if g.exists() and re.search(r"r_wrap bash -c ' cat '", gzip.open(g, "rt", errors="replace").read()):
            return True
    return False


val = {"missing_timed": sorted(f"{k} {s}" for k in r6 for s in SETS7 if len(by.get(k, {}).get(s, [])) == 0),
       "short_timed": sorted(f"{k} {s} ({len(by[k][s])})" for k in by for s in SETS7 if 0 < len(by[k].get(s, [])) < 3),
       "capped": sorted(f"{k} {s}" for k in by for s in SETS7 if by[k].get(s) and med(by[k][s]) is None),
       "missing_instrumented": sorted(k for k in r6 if not isplit.get(k)),
       # cat split = the set's answers let cat split, or PaSh's plan runs cat copies (`r_wrap bash -c ' cat '`). The runner's own
       # split_commands label also lists cat when PaSh only uses cat to JOIN consecutive chunks (checked 2026-12-15 on all 20 such
       # plans: 0 copies, 0 answers allowing a split), so that label is reported separately and is not a failure.
       "cat_split_in_nocat": sorted(f"{k} {s}" for k in r6 for s in NEW if cat_split(k, s)),
       "cat_label_only_join": sorted(f"{k} {s}" for k in r6 for s in NEW if not cat_split(k, s) and (
           "cat" in isplit.get(k, {}).get(s, []) or any("cat" in (r.get("split_commands") or []) for r in by.get(k, {}).get(s, [])))),
       "split_commands": {k: d for k, d in sorted(isplit.items())}}
drift = [per[k]["pash-own"] / per[k]["r6_pash-own"] for k in per if per[k]["pash-own"] and per[k]["r6_pash-own"]]
bdrift = [per[k]["bash"] / per[k]["r6_bash"] for k in per if per[k]["bash"] and per[k]["r6_bash"]]
val["own_rung7_over_rung6"] = {"n": len(drift), "geomean": statistics.geometric_mean(drift) if drift else None,
                               "min": min(drift, default=None), "max": max(drift, default=None)}
val["bash_rung7_over_rung6"] = {"n": len(bdrift), "geomean": statistics.geometric_mean(bdrift) if bdrift else None,
                                "min": min(bdrift, default=None), "max": max(bdrift, default=None)}
out["validation"] = val
# why each no-cat set is slower than PaSh's own where it is (over 1.10x): which split PaSh's own files make that the set does not
for s7 in NEW:
    slow = [k for k, r in per.items() if r[s7] and r["pash-own"] and r[s7] / r["pash-own"] > 1.10]
    lost = defaultdict(list)
    for k in slow:
        own_split, set_split = set(isplit.get(k, {}).get("pash-own", [])), set(isplit.get(k, {}).get(s7, []))
        for c in sorted(own_split - set_split) or ["(none: same splits)" if k in isplit else "(no instrumented pass)"]:
            lost[c].append(k)
    out["sets"][s7]["slower_ids"] = sorted(slow)
    out["sets"][s7]["slower_by_split_lost"] = {c: sorted(v) for c, v in sorted(lost.items())}
(HERE / "nocat_comparison.json").write_text(json.dumps(out, indent=1, sort_keys=True))

L = ["# Rung 7: the full-size comparison with the `cat` files withheld (task 026)", "",
     f"Sources: {', '.join(out['sources'])}. Scripts: the {len(r6)} the 13 December report counted; "
     f"{out['scripts_with_rows']} have rung 7 rows so far. Each set's ratios are taken within its own run.", "",
     "| Set | Scripts | Time vs PaSh's own (geometric mean) | Slower than PaSh's own (>1.10x) | Faster than PaSh's own | "
     "Speed vs bash (geometric mean) | Faster than bash (>1.05x) |", "|---|---|---|---|---|---|---|"]
for s in ["pash-own", "naive-sed2", "naive-sed2-nocat", "caruca-pash-all", "caruca-pash-all-nocat"]:
    v = out["sets"].get(s)
    if v:
        L.append(f"| {NAMES[s]} | {v['n']} | {v['vs_own_geomean']:.2f} | {v['slower_than_own']} | {v['faster_than_own']} | "
                 f"{v['vs_bash_geomean']:.2f}x | {v['faster_than_bash']} |")
for s in NEW:
    lost = out["sets"][s]["slower_by_split_lost"]
    L.append(f"\n{NAMES[s]}: slower than PaSh's own on {len(out['sets'][s]['slower_ids'])}; split PaSh's own files make and this set "
             "does not: " + ("; ".join(f"{c} {len(v)}" for c, v in lost.items()) or "none") + ".")
    w = out["sets"][s]["wrong_output"]
    L.append(f"\n{NAMES[s]}: output differs from bash on {len(w)} script(s){': ' + ', '.join(w) if w else ''}.")
v = out["validation"]
L += ["", "## Checks", "",
      f"- Timed rows missing (script and set): {len(v['missing_timed'])}; fewer than 3 repeats: {len(v['short_timed'])}; "
      f"over the one-hour cap: {len(v['capped'])}; scripts without an instrumented pass: {len(v['missing_instrumented'])}.",
      f"- `cat` split under a no-cat set: {len(v['cat_split_in_nocat'])}{' (' + ', '.join(v['cat_split_in_nocat']) + ')' if v['cat_split_in_nocat'] else ''}.",
      f"- The runner's split label lists `cat` on {len(v['cat_label_only_join'])} more script-and-set pairs where PaSh only uses `cat` "
      "to join consecutive chunks (no `cat` copies in the plan, no answer allowing a split).",
      "- Same node class, two runs: PaSh's own time, rung 7 ÷ rung 6, geometric mean "
      + (f"{v['own_rung7_over_rung6']['geomean']:.3f} ({v['own_rung7_over_rung6']['min']:.2f} to {v['own_rung7_over_rung6']['max']:.2f}, "
         f"{v['own_rung7_over_rung6']['n']} scripts); bash {v['bash_rung7_over_rung6']['geomean']:.3f} "
         f"({v['bash_rung7_over_rung6']['min']:.2f} to {v['bash_rung7_over_rung6']['max']:.2f})." if drift else "n/a.")]
L += ["", "## Per script (seconds, median of the repeats)", "",
      "| Script | bash | PaSh's own | Naive, no cat | Naive ÷ own (no cat) | Naive ÷ own (rung 6, with cat) | Caruca, no cat | "
      "Caruca ÷ own (no cat) | Caruca ÷ own (rung 6) |", "|---|---|---|---|---|---|---|---|---|"]
f = lambda x: f"{x:.1f}" if x else "–"
q = lambda a, b: f"{a / b:.2f}" if a and b else "–"
for sid, r in per.items():
    L.append(f"| {sid} | {f(r['bash'])} | {f(r['pash-own'])} | {f(r['naive-sed2-nocat'])} | {q(r['naive-sed2-nocat'], r['pash-own'])} | "
             f"{q(r['r6_naive-sed2'], r['r6_pash-own'])} | {f(r['caruca-pash-all-nocat'])} | {q(r['caruca-pash-all-nocat'], r['pash-own'])} | "
             f"{q(r['r6_caruca-pash-all'], r['r6_pash-own'])} |")
(HERE / "nocat_comparison.md").write_text("\n".join(L) + "\n")
print("\n".join(L[:12]))
