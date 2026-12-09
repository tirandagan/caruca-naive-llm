#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""compare_paper.py RESULT_DIR [RESULT_DIR_2 ...] -> RESULT_DIR/vs_paper.md

Our run of the paper's own scripts next to the paper's own measurements. The paper's numbers come from the artifact
branch itself: evaluation/osdi22-eval/logs/data_final.csv in binpash/pash at osdi22-ae (copied here as
paper_data_final.csv): bash in seconds, PaSh modes as speedups over bash, 64-core Xeon E5-2683, width 16.
Ours: medians of the timed repeats in results.jsonl (one PaSh version per result folder). python3 -I."""
import csv, json, statistics, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER_IDS = {  # our id -> (paper group, paper script)
    "osdi/oneliners-nfa-regex": ("Classics", "nfa-regex"), "osdi/oneliners-sort": ("Classics", "sort"), "osdi/oneliners-top-n": ("Classics", "top-n"),
    "osdi/oneliners-wf": ("Classics", "wf"), "osdi/oneliners-spell": ("Classics", "spell"), "osdi/oneliners-diff": ("Classics", "diff"),
    "osdi/oneliners-bi-grams": ("Classics", "bi-grams"), "osdi/oneliners-set-diff": ("Classics", "set-diff"), "osdi/oneliners-sort-sort": ("Classics", "sort-sort"),
    "osdi/oneliners-shortest-scripts": ("Classics", "shortest-scripts"),
    "osdi/analytics-mts-1": ("COVID-mts", "1"), "osdi/analytics-mts-2": ("COVID-mts", "2"), "osdi/analytics-mts-3": ("COVID-mts", "3"), "osdi/analytics-mts-4": ("COVID-mts", "4"),
    "osdi/unix50-1": ("Unix50", "1"), "osdi/nlp-1_1": ("NLP", "1syllable_words"), "osdi/max-temp-process": ("AvgTemp", "AvgTemp"), "osdi/encrypt_files": ("for-loops", "FileEnc1"),
}
paper = defaultdict(dict)
for g, s, mode, v in csv.reader(open(HERE / "paper_data_final.csv")):
    paper[(g, s)][mode] = float(v)

def med(xs): return statistics.median(xs) if xs else None
def load(d):
    rows = [json.loads(l) for l in (Path(d) / "results.jsonl").read_text().splitlines() if l.strip()]
    rows = [r for r in rows if "error" not in r and not r.get("warmup")]
    by = defaultdict(lambda: defaultdict(list))
    for r in rows: by[r["id"]][r["mode"]].append(r)
    return by

def gmean(xs):
    xs = [x for x in xs if x]
    return statistics.geometric_mean(xs) if xs else None

dirs = sys.argv[1:]
out = ["# The paper's own scripts: our run against the paper's own measurements", "",
       "Paper = the artifact's `data_final.csv` (64 Xeon E5-2683 cores at 2.1 GHz, 512 GB, width 16, PaSh-JIT flags). Ours = JARVIS `compute` node "
       "(64 Xeon Platinum 8358 cores at 2.6 GHz, 251 GB, width 16, same flags, inputs on GPFS), medians of three timed repeats. "
       "Speedup = bash seconds ÷ PaSh seconds. The last column is our speedup ÷ the paper's: 1.0 means the same gain.", ""]
for d in dirs:
    by = load(d)
    ver = next((r.get("pash_version") for v in by.values() for r in v["pash"]), "?")
    out += [f"## PaSh `{ver}` (result folder `{Path(d).name}`)", "",
            "| group | script | input | paper: bash s | paper: PaSh-JIT speedup | ours: bash s | ours: PaSh s | ours: speedup | ours ÷ paper | PaSh did | output = bash |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    ratios = defaultdict(list)
    for sid, (g, s) in PAPER_IDS.items():
        if sid not in by or not by[sid]["pash"]: continue
        b, p = by[sid]["bash"], by[sid]["pash"]
        bm, pm = med([x["seconds"] for x in b]), med([x["seconds"] for x in p])
        sp = bm / pm if bm and pm else None
        pb, pj = paper.get((g, s), {}).get("bash"), paper.get((g, s), {}).get("pash_jit")
        ratio = sp / pj if sp and pj else None
        if ratio: ratios[g].append(ratio)
        mb = p[0].get("input_bytes", 0) / 1e6
        same = "yes" if all(x.get("same_as_bash") for x in p) else "NO"
        out.append(f"| {g} | {s} | {mb:,.0f} MB | {pb:.1f} | {pj:.2f}x | {bm:.1f} | {pm:.1f} | {sp:.2f}x | {ratio:.2f} | {p[0]['state']} | {same} |"
                   if pb and pj and sp else f"| {g} | {s} | {mb:,.0f} MB | {pb or ''} | {pj or ''} | {bm or ''} | {pm or ''} | {sp or ''} | | {p[0]['state']} | {same} |")
    out.append("")
    for g, rs in ratios.items():
        ours = [r for r in rs]
        out.append(f"- **{g}**: {len(rs)} scripts compared; geometric mean of ours ÷ paper = **{gmean(rs):.2f}**; "
                   f"{sum(1 for r in rs if r >= 1/1.5)} of {len(rs)} reach at least two thirds of the paper's speedup (the pass rule); "
                   f"{sum(1 for r in rs if r > 1)} of {len(rs)} exceed it.")
    out.append("")
Path(dirs[0], "vs_paper.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
