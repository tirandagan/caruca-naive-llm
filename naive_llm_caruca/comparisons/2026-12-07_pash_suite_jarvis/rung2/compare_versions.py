#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""compare_versions.py NEW_RESULT_DIR OLD_RESULT_DIR -> NEW_RESULT_DIR/vs_osdi22.md

Fallback against split, script by script: today's PaSh (42a8b87, rung 2) next to the paper's own 2022 branch
(osdi22-ae, rung 2b) on the same node, scripts and inputs. Medians of the timed repeats. python3 -I."""
import json, statistics, sys
from collections import defaultdict
from pathlib import Path

def load(d):
    rows = [json.loads(l) for l in (Path(d) / "results.jsonl").read_text().splitlines() if l.strip()]
    rows = [r for r in rows if "error" not in r and not r.get("warmup")]
    by = defaultdict(lambda: defaultdict(list))
    for r in rows: by[r["id"]][r["mode"]].append(r)
    return by
new, old = load(sys.argv[1]), load(sys.argv[2])
def med(xs): return statistics.median(xs) if xs else None
def cell(by, sid):
    b, p = by[sid]["bash"], by[sid]["pash"]
    if not p: return ("not run", "", "", "")
    bm, pm = med([x["seconds"] for x in b]), med([x["seconds"] for x in p])
    parts = f"{p[0]['regions_sent']}→{p[0]['regions_parallel']}→{max(p[0]['executed_compiled_err'], p[0]['executed_compiled_log'])}"
    same = all(x.get("same_as_bash") for x in p)
    return (p[0]["state"], parts, f"{bm:.1f} → {pm:.1f} s ({bm/pm:.2f}x)" if bm and pm else "", "yes" if same else "NO")
ids = [s for s in new if s.startswith("osdi/")] + [s for s in old if s.startswith("osdi/") and s not in new]
ver_new = next((r.get("pash_version", "42a8b87") for v in new.values() for r in v["pash"]), "42a8b87"); ver_old = next((r.get("pash_version", "osdi22-ae") for v in old.values() for r in v["pash"]), "osdi22-ae")
flags_old = " ".join(next((r.get("pash_flags", []) for v in old.values() for r in v["pash"]), []))
out = [f"# The paper's scripts: PaSh {ver_new} (today) against PaSh {ver_old} (the OSDI'22 artifact branch)", "",
       f"Same node class, same inputs, PaSh's own annotation files, width 16, medians of three. Parts = sent → compiled → executed from the compiled script. Flags for the 2022 branch: `{flags_old or 'none'}`.", "",
       f"| script | {ver_new}: PaSh did | parts | bash → PaSh | output = bash | {ver_old}: PaSh did | parts | bash → PaSh | output = bash |", "|---|---|---|---|---|---|---|---|---|"]
for sid in ids:
    n, o = cell(new, sid), cell(old, sid)
    out.append(f"| {sid} | {n[0]} | {n[1]} | {n[2]} | {n[3]} | {o[0]} | {o[1]} | {o[2]} | {o[3]} |")
(Path(sys.argv[1]) / "vs_osdi22.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
