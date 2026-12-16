#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""make_reply.py -> ../reply_to_michael_draft.txt (task 026). A DRAFT for Tiran's review; nothing here sends anything.

Every number comes from rung7/nocat_comparison.json and rung7/residual_gap.json, so the draft cannot disagree with the report."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
NC = json.loads((HERE / "nocat_comparison.json").read_text())
RG = json.loads((HERE / "residual_gap.json").read_text())
S = NC["sets"]
n7, n6, c7, c6, own = S["naive-sed2-nocat"], S["naive-sed2"], S["caruca-pash-all-nocat"], S["caruca-pash-all"], S["pash-own"]
complete = NC["scripts_with_rows"] == NC["scripts_in_report"] and not NC["validation"]["missing_timed"]
rn = RG["naive-sed2-nocat"]["scripts"]
cons = Counter(c for r in rn.values() for c in r["no_round_robin_where_own_offers_it"])
rc = RG["caruca-pash-all-nocat"]["scripts"]
n_cons = sum(1 for r in rn.values() if r["no_round_robin_where_own_offers_it"] and not r["split_only_own"])
lost_sort = sum(1 for r in rc.values() if "sort" in r["split_only_own"])
wrong = c7["wrong_output"]
OLD = set(json.loads((HERE.parent / 'report/numbers.json').read_text())['full']['sets']['caruca-pash-all']['wrong_ids'])
same_wrong = ', the same scripts as before' if set(wrong) == OLD else ''

text = f"""Hi Michael,

I reran the full-size comparison without the cat annotation, for both the naive LLM and Caruca (PaSh's own cat file, which never splits cat, fills in). Same machine and setup as before, {n7['n']} scripts, three runs each. Without cat, the naive LLM's annotations go from {n6['vs_own_geomean']:.2f}x PaSh's own time to {n7['vs_own_geomean']:.2f}x, and are faster than bash on {n7['faster_than_bash']} of {n7['n']} scripts (PaSh's own: {own['faster_than_bash']}). Caruca's go from {c6['vs_own_geomean']:.2f}x to {c7['vs_own_geomean']:.2f}x. The naive LLM's output still matched bash on every script; Caruca's was wrong on {len(wrong)}{same_wrong}.

What is left of the naive LLM's gap is the same kind of thing as cat. On {n_cons} of the {len(rn)} scripts still slower, its tr (or uniq) annotation only allows consecutive chunks, where PaSh's own also allows round robin, so PaSh adds a second split stage between commands. That is your point exactly: the annotation is correct, it just doesn't know what is profitable. The other one is spell, where it refuses to split col. Caruca's remaining gap is mostly lost splits (sort on {lost_sort} scripts).

On the PRs: the redirect fix is open as binpash/pash#797, and it also fixes input redirection (< file). While writing tests I found why CI never caught it. Since PaSh moved into src/pash, the compiler tests read input files that no longer exist, the download fetches a "301 Moved" HTML page instead of the text, and the harness ignores PaSh's exit code. So a fallback to bash always passes. And no test checks speedup. I fixed the tests, which pass on main, and the new redirect tests fail without the fix and pass with it. I also wrote a small speedup check (2x on 4 cores, fails when PaSh doesn't parallelize). All are open now: tests #798, redirect #797, attached values #799 (with binpash/annotations#28), speedup check #800. #798 should go in first, since without it the new tests pass either way.

Updated report attached. Happy to go through it next week.

Tiran
"""
if not complete:
    text = f"[PARTIAL DATA: {NC['scripts_with_rows']} of {NC['scripts_in_report']} scripts; do not send]\n\n" + text
(HERE.parent / "reply_to_michael_draft.txt").write_text(text)
print(text)
