#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""merge_slices.py OUT_DIR SLICE_DIR [SLICE_DIR ...] -> one records folder the November counting scripts can read

Rung 5 ran as several whole-node jobs (one per group slice). Each slice folder holds the runner's records for its scripts. This
joins them: results, regions, occurrences, commands and the per-script answers files are concatenated; a script that appears in
more than one slice (a redo) is taken from the LAST slice listed; invocations, sets.json and manifest.json are taken from the first
slice (identical copies, built once on the login node) and the manifest gains the list of slices and their nodes. Logs are linked.
python3 -I."""
import json, os, shutil, sys
from pathlib import Path

out = Path(sys.argv[1]); slices = [Path(d) for d in sys.argv[2:]]
if out.exists(): shutil.rmtree(out)
out.mkdir(parents=True); (out / "logs").mkdir(); (out / "answers").mkdir()
import gzip
def rows(p):
    if p.exists(): return [json.loads(l) for l in open(p) if l.strip()]
    gz = p.with_name(p.name + ".gz")
    return [json.loads(l) for l in gzip.open(gz, "rt") if l.strip()] if gz.exists() else []
owner = {}  # (script id, mode) -> slice that owns it (last wins): a later instrumented-only rerun replaces only that pass
for d in slices:
    for r in rows(d / "results.jsonl"):
        if r.get("phase") != "extra-round": owner[(r["id"], r["mode"])] = d
# 2026-12-11: a timed round run alone on another node (phase "extra-round", e.g. weather's third round when the first job's
# time ran out) adds its rows to the owning slice's; it replaces only the owner's rows of the same set and repeat
extra = [r for d in slices for r in rows(d / "results.jsonl") if r.get("phase") == "extra-round"]
extra_keys = {(r["id"], r["mode"], r["set"], r["repeat"]) for r in extra}
def owns(d, sid, mode): return owner.get((sid, mode)) == d
merged = {"results.jsonl": [], "regions.jsonl": [], "occurrences.jsonl": [], "commands.jsonl": [], "answers_bash_runs.jsonl": [], "run_windows.jsonl": [], "batch_errors.jsonl": [], "standin_vs_inventory.jsonl": []}
answers = []
INSTR_ONLY = ("regions.jsonl", "occurrences.jsonl", "commands.jsonl", "answers_bash_runs.jsonl", "standin_vs_inventory.jsonl")  # products of the instrumented pass
for d in slices:
    mine_i = {sid for (sid, mode), o in owner.items() if o == d and mode == "instrumented"}
    for name in merged:
        for r in rows(d / name):
            sid = r.get("id") or r.get("script_id")
            if name == "results.jsonl": keep = owns(d, sid, r["mode"]) and r.get("phase") != "extra-round" and (sid, r["mode"], r["set"], r["repeat"]) not in extra_keys
            elif name in INSTR_ONLY: keep = sid is None or sid in mine_i
            else: keep = sid is None or owns(d, sid, "plain") or owns(d, sid, "instrumented")
            if keep: merged[name].append(r)
    for f in sorted(list((d / "answers").glob("*.jsonl")) + list((d / "answers").glob("*.jsonl.gz"))) if (d / "answers").exists() else []:
        sid = f.name.replace(".jsonl.gz", "").replace(".jsonl", "").replace("_", "/", 1)
        if any(sid == s or sid.startswith(s) for s in mine_i):
            answers += rows(f if f.suffix != ".gz" else f.with_suffix("")); shutil.copy(f, out / "answers" / f.name)
    for f in (d / "logs").glob("*") if (d / "logs").exists() else []:
        sid = f.name.split("__")[0].replace("_", "/", 1)
        if sid in mine_i and not (out / "logs" / f.name).exists(): os.symlink(f.resolve(), out / "logs" / f.name)
# a script whose instrumented pass hit the per-run cap under any set has no region record for that set, and the counting
# script cannot pair parts across sets; such scripts are left out of the counting records and listed in excluded.json
# (their timed rows stay in results_all.jsonl for the timing tables)
merged["results.jsonl"] += [r for r in extra if (r["id"], r["mode"]) in owner]
capped = sorted({r["id"] for r in merged["results.jsonl"] if r["mode"] == "instrumented" and r["state"] == "timed out"})
with open(out / "results_all.jsonl", "w") as f:
    for r in merged["results.jsonl"]: f.write(json.dumps(r, sort_keys=True) + "\n")
for name in merged:
    merged[name] = [r for r in merged[name] if (r.get("id") or r.get("script_id")) not in capped]
answers = [r for r in answers if r.get("id") not in capped]
(out / "excluded.json").write_text(json.dumps({"reason": "instrumented pass over the per-run cap under at least one set; parts cannot be paired across sets", "scripts": capped}, indent=1))
print("excluded from the counting records (instrumented pass over the cap):", capped)
for name, rs in merged.items():
    if rs or name in ("results.jsonl", "regions.jsonl", "occurrences.jsonl", "commands.jsonl"):
        with open(out / name, "w") as f:
            for r in rs: f.write(json.dumps(r, sort_keys=True) + "\n")
with open(out / "answers.jsonl", "w") as f:
    for r in answers: f.write(json.dumps(r, sort_keys=True) + "\n")
for name in ("invocations.jsonl", "sets.json"): shutil.copy(slices[0] / name, out / name)
man = json.loads((slices[0] / "manifest.json").read_text())
man["slices"] = [{"folder": str(d), "node": (d / "node.txt").read_text().split("\n")[0:3] if (d / "node.txt").exists() else None,
                  "scripts": sorted({f"{sid} ({mode})" for (sid, mode), o in owner.items() if o == d})} for d in slices]
(out / "manifest.json").write_text(json.dumps(man, indent=1, sort_keys=True))
ids = sorted({sid for sid, _ in owner}); print(f"merged {len(slices)} slices: {len(ids)} scripts, {len(merged['results.jsonl'])} result rows, {len(merged['regions.jsonl'])} region rows, {len(answers)} answer rows")
print("(script, pass) pairs per owning slice:", {d.name: sum(1 for o in owner.values() if o == d) for d in slices})
