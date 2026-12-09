#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""compare_versions.py RESULT_DIR [RESULT_DIR ...] -> first RESULT_DIR/vs_osdi22.md (vs_versions.md when more than two)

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
runs = [load(d) for d in sys.argv[1:]]
def med(xs): return statistics.median(xs) if xs else None
def cell(by, sid):
    b, p = by[sid]["bash"], by[sid]["pash"]
    if not p: return ("not run", "", "", "")
    bm, pm = med([x["seconds"] for x in b]), med([x["seconds"] for x in p])
    parts = f"{p[0]['regions_sent']}→{p[0]['regions_parallel']}→{max(p[0]['executed_compiled_err'], p[0]['executed_compiled_log'])}"
    same = all(x.get("same_as_bash") for x in p)
    return (p[0]["state"], parts, f"{bm:.1f} → {pm:.1f} s ({bm/pm:.2f}x)" if bm and pm else "", "yes" if same else "NO")
ids = []
for by in runs:
    for s_ in by:
        if s_.startswith("osdi/") and s_ not in ids: ids.append(s_)
vers = [next((r.get("pash_version", "?") for v in by.values() for r in v["pash"]), "?") for by in runs]
flags = [" ".join(next((r.get("pash_flags", []) for v in by.values() for r in v["pash"]), [])) or "defaults" for by in runs]
locs = [next((r.get("locale", "unrecorded") for v in by.values() for r in v["pash"]), "unrecorded") for by in runs]
out = [f"# The paper's scripts under {len(runs)} PaSh versions: " + ", ".join(f"`{v}`" for v in vers), "",
       "Same node class, same inputs, PaSh's own annotation files, width 16, medians of three. Parts = sent → compiled → executed from the compiled script. "
       + "; ".join(f"`{v}`: flags {f}, locale {l}, folder `{Path(d).name}`" for v, f, l, d in zip(vers, flags, locs, sys.argv[1:])) + ".", "",
       "| script | " + " | ".join(f"{v}: PaSh did | parts | bash → PaSh | output = bash" for v in vers) + " |", "|---|" + "---|---|---|---|" * len(runs)]
for sid in ids:
    cells = [cell(by, sid) for by in runs]
    out.append(f"| {sid} | " + " | ".join(" | ".join(c) for c in cells) + " |")
name = "vs_osdi22.md" if len(runs) == 2 else "vs_versions.md"
(Path(sys.argv[1]) / name).write_text("\n".join(out) + "\n"); print("\n".join(out))
