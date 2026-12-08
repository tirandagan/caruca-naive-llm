#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""summarise_ladder.py RESULT_DIR -> RESULT_DIR/ladder_summary.md

Medians per (placement, size, mode, width) from ladder.tsv, speedup over bash, CPU seconds, peak RSS,
and the traps of task 025 section 8a that this rung can check: width lines, compiled parts executed,
output equal to bash's, repeat spread. Also reads telemetry.csv for cores busy and memory per run window.
Standard library only; run with python3 -I."""
import csv, statistics, sys
from pathlib import Path

res = Path(sys.argv[1]); rows = list(csv.DictReader(open(res / "ladder.tsv"), delimiter="\t"))
rows = [r for r in rows if r["rep"] != "0"]
tele = []
if (res / "telemetry.csv").exists():
    tele = [t for t in csv.DictReader(open(res / "telemetry.csv")) if t["cpu_busy_frac"]]
def window(t0, t1):
    pts = [t for t in tele if t0 <= float(t["epoch"]) <= t1]
    if not pts: return ("", "")
    cores = [float(t["cpu_busy_frac"]) * int(t["ncpu"]) for t in pts]
    mem = [int(t["mem_used_mb"]) for t in pts]
    return (f"{statistics.mean(cores):.1f} / {max(cores):.1f}", f"{max(mem)}")
keys = sorted({(r["placement"], r["size"], r["mode"], int(r["width"])) for r in rows}, key=lambda k: (k[0], k[1], k[2] != "bash", k[3]))
out = ["# Rung 1: the width ladder", "", "Medians of the timed repeats. Speedup = bash median ÷ PaSh median, same placement and size.",
       "Cores busy = node CPU busy fraction × 64 over the run's window (mean / peak); memory = peak used on the node (MB).", "",
       "| inputs | size | mode | width | median s | min–max s | speedup | CPU s (user+sys) | peak RSS MB | cores busy mean / peak | node mem MB | output = bash | parts compiled → executed | width lines | repeats |",
       "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
red = []
for pl, sz, mode, w in keys:
    g = [r for r in rows if (r["placement"], r["size"], r["mode"], int(r["width"])) == (pl, sz, mode, w)]
    el = [float(r["elapsed_s"]) for r in g]; med = statistics.median(el)
    bash = [r for r in rows if r["placement"] == pl and r["size"] == sz and r["mode"] == "bash"]
    bmed = statistics.median(float(r["elapsed_s"]) for r in bash) if bash else None
    sp = f"{bmed/med:.2f}x" if (bmed and mode == "pash") else ""
    cpu = statistics.median(float(r["user_s"]) + float(r["sys_s"]) for r in g)
    rss = max(int(r["maxrss_kb"]) for r in g) // 1024
    same = all(r["output"] == bash[0]["output"] for r in g) if bash else True
    comp = sum(int(r["parts_compiled"] or 0) for r in g); exe = sum(int(r["executed_compiled"] or 0) for r in g)
    wl = ",".join(sorted({r["width_lines_ok"] for r in g})) if mode == "pash" else ""
    cores, mem = window(min(float(r["start_epoch"]) for r in g), max(float(r["end_epoch"]) for r in g))
    spread = max(el) / min(el) if min(el) > 0 else 0
    out.append(f"| {pl} | {sz} | {mode} | {w if mode=='pash' else ''} | {med:.2f} | {min(el):.2f}–{max(el):.2f} | {sp} | {cpu:.1f} | {rss} | {cores} | {mem} | {'yes' if same else 'NO'} | {comp} → {exe} | {wl} | {len(g)} |")
    if not same: red.append(f"output differs from bash: {pl} {sz} {mode} w{w}")
    if mode == "pash" and comp != exe: red.append(f"compiled parts not executed: {pl} {sz} w{w}: {comp} compiled, {exe} executed")
    if mode == "pash" and wl and any(a != b for a, b in (x.split("/") for x in wl.split(","))): red.append(f"width lines not all {w}: {pl} {sz} w{w}: {wl}")
    if spread > (1.2 if mode == "bash" else 1.3): red.append(f"repeat spread {spread:.2f} ({pl} {sz} {mode} w{w}): {min(el):.2f}–{max(el):.2f} s")
out += ["", "## Traps", ""] + ([f"- RED: {r}" for r in red] or ["- all green: outputs equal bash's, every compiled part executed, width lines as requested, repeats within spread"])
(res / "ladder_summary.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
