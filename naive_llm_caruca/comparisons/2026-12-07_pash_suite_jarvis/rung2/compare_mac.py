#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""compare_mac.py RESULT_DIR -> RESULT_DIR/vs_mac.md

Side by side: each Koala script of a JARVIS run (results.jsonl from run_rung2.py) next to the same script
in the November 2026 run on the Mac's 8-core Lima VM (full_run/, PaSh's own files, width 8), read through
the same record pipeline the report uses (prep_full_records.py: all repeats, broken runs replaced).
Medians of the timed repeats; speedup = bash ÷ PaSh. Paper-side scripts have no Mac counterpart and are
listed on their own. Run on the Mac with python3 -I (needs the November folder next to this one)."""
import json, statistics, subprocess, sys, tempfile
from collections import defaultdict
from pathlib import Path

res = Path(sys.argv[1]); here = Path(__file__).resolve().parent.parent
nov = here.parent / "2026-11-24_pash_suite_naive_vs_caruca"
rows = [json.loads(l) for l in (res / "results.jsonl").read_text().splitlines() if l.strip()]
rows = [r for r in rows if "error" not in r and not r.get("warmup")]
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([sys.executable, "-I", str(nov / "prep_full_records.py"), "--records", str(nov / "full_run"), "--out", tmp], check=True, capture_output=True)
    mac = [json.loads(l) for l in (Path(tmp) / "results.jsonl").read_text().splitlines() if l.strip()]
inv = {json.loads(l)["id"]: json.loads(l) for l in (nov / "full_run/invocations.jsonl").read_text().splitlines() if l.strip()}
macby = defaultdict(list)
for r in mac:
    if r.get("mode") == "plain" and r.get("set") in ("bash", "pash-own"): macby[(r["id"], r["set"])].append(r)
jby = defaultdict(list)
for r in rows: jby[(r["id"], r["mode"])].append(r)
def med(xs): return statistics.median(xs) if xs else None
def f(x, d=2): return "" if x is None else f"{x:.{d}f}"
node = rows[0]["node"] if rows else "?"; w = next((r["width"] for r in rows if r["mode"] == "pash"), "?")
out = [f"# JARVIS (node {node}, 64 cores, width {w}) next to the Mac VM (8 cores, width 8), PaSh's own files", "",
       "Small inputs on both. Mac numbers: November 2026 run, `full_run/`, medians of the timed repeats through the report's record pipeline. Speedup = bash ÷ PaSh (above 1 means PaSh was faster).", "",
       "| script | input MB Mac / JARVIS | bash s Mac / JARVIS | PaSh s Mac (w8) / JARVIS (w{w}) | speedup Mac / JARVIS | PaSh state Mac / JARVIS | parts sent→compiled Mac / JARVIS |".replace("{w}", str(w)),
       "|---|---|---|---|---|---|---|"]
for sid in sorted({r["id"] for r in rows if r["side"] == "koala"}, key=lambda s: [r["id"] for r in rows].index(s)):
    kid = sid.split("/", 1)[1]
    mb, mp = macby[(kid, "bash")], macby[(kid, "pash-own")]; jb, jp = jby[(sid, "bash")], jby[(sid, "pash")]
    bm, pm, bj, pj = med([x["seconds"] for x in mb]), med([x["seconds"] for x in mp]), med([x["seconds"] for x in jb]), med([x["seconds"] for x in jp])
    sm = f"{bm/pm:.2f}x" if bm and pm else ""; sj = f"{bj/pj:.2f}x" if bj and pj else ""
    imb = inv.get(kid, {}).get("input_bytes"); ijb = jb[0]["input_bytes"] if jb else None
    stm = mp[0].get("state", "") if mp else ""; stj = jp[0].get("state", "") if jp else ""
    rm = f"{mp[0].get('regions_sent')}→{mp[0].get('regions_parallel')}" if mp else ""; rj = f"{jp[0].get('regions_sent')}→{jp[0].get('regions_parallel')}" if jp else ""
    out.append(f"| {kid} | {f(imb/1e6 if imb else None,0)} / {f(ijb/1e6 if ijb else None,0)} | {f(bm)} / {f(bj)} | {f(pm)} / {f(pj)} | {sm} / {sj} | {stm} / {stj} | {rm} / {rj} |")
paper = [sid for sid in dict.fromkeys(r["id"] for r in rows) if not sid.startswith("koala/")]
if paper:
    out += ["", "## The paper's own scripts (no Mac counterpart)", "", f"| script | input MB | bash s | PaSh s (w{w}) | speedup | PaSh state | parts sent→compiled |", "|---|---|---|---|---|---|---|"]
    for sid in paper:
        jb, jp = jby[(sid, "bash")], jby[(sid, "pash")]; bj, pj = med([x["seconds"] for x in jb]), med([x["seconds"] for x in jp])
        sp = f"{bj/pj:.2f}x" if bj and pj else ""; st = jp[0].get("state", "") if jp else ""
        parts = f"{jp[0].get('regions_sent')}→{jp[0].get('regions_parallel')}" if jp else ""
        imb = f(jb[0]["input_bytes"] / 1e6, 0) if jb else ""
        out.append(f"| {sid} | {imb} | {f(bj)} | {f(pj)} | {sp} | {st} | {parts} |")
(res / "vs_mac.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
