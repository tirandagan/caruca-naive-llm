#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""check_run.py RESULT_DIR -> RESULT_DIR/status.md

The traps of task 025 section 8a over a results.jsonl written by run_rung2.py (or any later runner with
the same fields): width lines, fallback (compiled parts not executed), output equal to bash's, split
slower than bash, repeat spread, log loss (stderr capture vs --log_file), time budget (timeouts), and a
per-script table with medians, speedup, CPU seconds, peak RSS and cores busy from telemetry.csv.
Standard library only; python3 -I."""
import csv, json, statistics, sys
from collections import defaultdict
from pathlib import Path

res = Path(sys.argv[1]); rows = [json.loads(l) for l in (res / "results.jsonl").read_text().splitlines() if l.strip()]
errors = [r for r in rows if "error" in r]; rows = [r for r in rows if "error" not in r and not r.get("warmup")]
tele = [t for t in csv.DictReader(open(res / "telemetry.csv"))] if (res / "telemetry.csv").exists() else []
def cores(t0, t1):
    pts = [float(t["cpu_busy_frac"]) * int(t["ncpu"]) for t in tele if t["cpu_busy_frac"] and t0 <= float(t["epoch"]) <= t1]
    return f"{statistics.mean(pts):.1f} / {max(pts):.1f}" if pts else ""
by = defaultdict(lambda: defaultdict(list))
for r in rows: by[r["id"]][r["mode"]].append(r)
red, table = [], []
for sid in by:
    b, p = by[sid]["bash"], by[sid]["pash"]
    bm = statistics.median(x["seconds"] for x in b) if b else None; pm = statistics.median(x["seconds"] for x in p) if p else None
    sp = f"{bm/pm:.2f}x" if (bm and pm) else ""
    state = p[0]["state"] if p else ""; sent = sum(x["regions_sent"] for x in p); comp = sum(x["regions_parallel"] for x in p)
    exe = sum(max(x["executed_compiled_err"], x["executed_compiled_log"]) for x in p); exe_log = sum(x["executed_compiled_log"] for x in p)
    same = all(x.get("same_as_bash") for x in p) if p else None; wl = ",".join(sorted({x["width_lines"] for x in p}))
    cpu_b = statistics.median(x["user_s"] + x["sys_s"] for x in b) if b else 0; cpu_p = statistics.median(x["user_s"] + x["sys_s"] for x in p) if p else 0
    rss = max([x["maxrss_kb"] for x in b + p] or [0]) // 1024
    cb = cores(min(x["start_epoch"] for x in p), max(x["end_epoch"] for x in p)) if p and tele else ""
    mb = f"{b[0]['input_bytes']/1e6:.0f}" if b else ""
    table.append(f"| {sid} | {mb} | {bm:.2f} | {pm:.2f} | {sp} | {state} | {sent} / {comp} / {exe} | {'yes' if same else 'NO'} | {cpu_b:.1f} / {cpu_p:.1f} | {rss} | {cb} | {wl} |" if (b and p) else f"| {sid} | {mb} | {bm} | {pm} | | | | | | | | |")
    # traps
    for x in p:
        if x["width_lines"] and x["width_lines"].split("/")[0] != x["width_lines"].split("/")[1]: red.append(f"width lines not all {x['width']}: {sid} r{x['rep']} {x['width_lines']}")
        if x["regions_parallel"] > x["executed_compiled_err"] and x["regions_parallel"] > x["executed_compiled_log"]: red.append(f"compiled parts not all executed: {sid} r{x['rep']}: {x['regions_parallel']} compiled, {x['executed_compiled_err']} executed (stderr), {x['executed_compiled_log']} (log)")
        if x["timed_out"]: red.append(f"timed out after budget: {sid} {x['mode']} r{x['rep']}")
        if x.get("same_as_bash") is False:
            bash_same = len({(y["out_sha256"], y["files_sha"]) for y in b}) == 1
            red.append(f"output differs from bash: {sid} pash r{x['rep']}" if bash_same else f"NOTE (not a PaSh fault): {sid} output differs between bash runs too (non-deterministic, e.g. openssl's random salt)")
        if x["tracebacks"]: red.append(f"PaSh traceback(s) in {sid} r{x['rep']}: {x['tracebacks']}")
    for x in b:
        if x["timed_out"]: red.append(f"timed out after budget: {sid} bash r{x['rep']}")
        if x["rc"] not in (0, None): red.append(f"bash exit code {x['rc']}: {sid} r{x['rep']}")
    if b and len(b) > 1 and min(x["seconds"] for x in b) > 0 and max(x["seconds"] for x in b) / min(x["seconds"] for x in b) > 1.2: red.append(f"bash repeat spread > 1.2: {sid} {[x['seconds'] for x in b]}")
    if p and len(p) > 1 and min(x["seconds"] for x in p) > 0 and max(x["seconds"] for x in p) / min(x["seconds"] for x in p) > 1.3: red.append(f"PaSh repeat spread > 1.3: {sid} {[x['seconds'] for x in p]}")
    if bm and pm and state == "split" and pm > bm: red.append(f"split but slower than bash: {sid} bash {bm:.2f} s, PaSh {pm:.2f} s (finding or fault; see input size)")
    # load before a run counts only when it is not the tail of our own previous run (one ended less than 3 minutes before this one started)
    ends = sorted(x["end_epoch"] for x in rows if x.get("end_epoch"))
    import bisect
    def ours(x):
        i = bisect.bisect_left(ends, x["start_epoch"]); return i > 0 and x["start_epoch"] - ends[i - 1] < 180
    foreign = [x for x in b + p if x["load1_before"] > 2 and not ours(x)]
    if foreign: red.append(f"load above 2 before a run, not from our own previous run (tenant?): {sid} {[x['load1_before'] for x in foreign]}")
for e in errors: red.append(f"not run: {e['id']}: {e['error']}")
bad_locale = sorted({str(r.get("locale")) for r in rows if r.get("locale") != "C"})
if bad_locale: red.append(f"locale not C (Tiran 2026-12-08: JARVIS runs are pinned to LC_ALL=C; UTF-8 runs are scrapped): {bad_locale}")
nr = json.loads((res / "not_run.json").read_text()) if (res / "not_run.json").exists() else {}
out = ["# Rung 2: one script per group, small inputs, bash vs PaSh's own files", "",
       f"Width {next((r['width'] for r in rows if r['mode']=='pash'), '?')} on node {rows[0]['node'] if rows else '?'}; medians of the timed repeats; speedup = bash ÷ PaSh.", "",
       "| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |",
       "|---|---|---|---|---|---|---|---|---|---|---|---|"] + table
out += ["", "## Not run on the bare install", ""] + [f"- {k}: {v}" for k, v in nr.items()]
out += ["", "## Traps", ""] + ([f"- RED: {r}" for r in red] or ["- all green"])
(res / "status.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
