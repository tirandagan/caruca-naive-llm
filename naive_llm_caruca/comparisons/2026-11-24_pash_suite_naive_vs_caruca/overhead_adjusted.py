"""Estimate PaSh's own overhead (start-up + per-part compile) and each source's time without it.

Model, fitted on the 44 first-run scripts where PaSh's own files split nothing (so PaSh time - bash time is pure
overhead): about 0.11 s per script (median over scripts with at most 2 parts compiled) plus about 6 ms per part
PaSh is asked to compile (loop scripts send it 3,000 to 9,000 parts). The cost of running split copies is NOT
removed: it is the price of a split decision. Writes overhead_adjusted.md. Stdlib only:  python3 -I overhead_adjusted.py

Records: each session's results are read through prep_full_records.py (all timed repeats, broken web-search
runs replaced by the redone ones), the same records count_report.py uses, so every median is over three runs.
Until 2026-12-01 this script kept only rows tagged phase "main", which in the first session (full_run/) is the
first timed repeat alone, with web-search's broken first run; the second session tagged every repeat "main".
"""
import gzip, json, math, statistics as S, collections, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
FIX, PER = 0.11, 0.006

def load(folder):
    """The session's result rows after prep_full_records.py's fix-ups (every timed repeat, phase folded to main)."""
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, "-I", str(HERE / "prep_full_records.py"), "--records", str(HERE / folder),
                        "--out", tmp], check=True, capture_output=True, text=True)
        return [json.loads(l) for l in open(Path(tmp) / "results.jsonl") if l.strip()]

def fit(rows):
    plain = [x for x in rows if x.get("mode") == "plain" and x.get("phase") == "main"]
    b = collections.defaultdict(list); o = collections.defaultdict(list); reg = {}
    for x in plain:
        k = x["group"] + "/" + x["script"]
        if x["set"] == "bash": b[k].append(x["seconds"])
        if x["set"] == "pash-own" and x.get("regions_sent") is not None:
            o[k].append(x["seconds"]); reg[k] = (x["regions_sent"], x["regions_parallel"])
    pts = [(reg[k][0], S.median(o[k]) - S.median(b[k])) for k in o if k in b and reg[k][1] == 0]
    small = [y for x, y in pts if x <= 2]
    loops = [(y / x) for x, y in pts if x >= 1000]
    return len(pts), S.median(small), S.median(loops)

def table(rows, sets):
    plain = [x for x in rows if x.get("mode") == "plain" and x.get("phase") == "main"]
    t = collections.defaultdict(list); rs = {}
    for x in plain:
        k = (x["set"], x["group"] + "/" + x["script"]); t[k].append(x["seconds"])
        if x.get("regions_sent") is not None: rs[k] = x["regions_sent"]
    med = {k: S.median(v) for k, v in t.items()}
    g = lambda xs: math.exp(sum(map(math.log, xs)) / len(xs))
    out = {}
    for s in sets:
        raw, adj, one = [], [], []
        for (ss, sc), v in med.items():
            b = med.get(("bash", sc)); n = rs.get((ss, sc))
            if ss != s or not b or b <= 0.05 or n is None: continue
            a = max(v - (FIX + PER * n), 0.01)
            raw.append(v / b); adj.append(a / b)
            if n <= 3 and b >= 1.0: one.append(a / b)
        out[s] = (len(raw), g(raw), g(adj), len(one), g(one))
    return out

r1, r2 = load("full_run"), load("full_run_caruca_all")
n, fixed, per = fit(r1)
rows = {**table(r1, ["pash-own", "naive", "pash-own-copy"]),
        **{("2:" + k): v for k, v in table(r2, ["pash-own", "caruca-pash-all", "caruca-main-all"]).items()}}
lines = ["# PaSh's overhead and time without it", "",
         f"Fitted on {n} first-run scripts where PaSh's own files split nothing: start-up about {fixed:.2f} s per script "
         f"(median, scripts with at most 2 parts compiled); about {per*1000:.1f} ms per part compiled (median over scripts "
         f"with 1,000 or more parts). Used: {FIX} s + {PER*1000:.0f} ms per part. Split copies' cost is not removed.", "",
         "Scripts: those with bash median over 0.05 s (72 of 86); every time is the median of the three timed runs. One-pass: at most 3 parts compiled and bash at least 1 s.", "",
         "| Set (run) | Scripts | Time / bash, measured | Time / bash, overhead removed | One-pass scripts | Their time / bash, overhead removed |",
         "|---|---:|---:|---:|---:|---:|"]
for k, (a, b_, c, d, e) in rows.items():
    lines.append(f"| {k} | {a} | {b_:.2f} | {c:.2f} | {d} | {e:.2f} |")
g2 = lambda x, y: math.sqrt(x * y)
o1, o2 = rows["pash-own"], rows["2:pash-own"]
lines.append(f"| pash-own, pooled over both sessions (geometric mean of the two rows) | {o1[0]} | {g2(o1[1], o2[1]):.2f} | "
             f"{g2(o1[2], o2[2]):.2f} | {o1[3]} + {o2[3]} | {g2(o1[4], o2[4]):.2f} |")
(HERE / "overhead_adjusted.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
