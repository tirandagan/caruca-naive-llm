#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""make_bundles.py (run on the Mac) -> rung5/bundles/<set>/<cmd>/{<cmd>.json, InputOutputInfoGenerator<Cmd>.py,
ParallelizabilityInfoGenerator<Cmd>.py} + sources.json, left_out.json

The three annotation files per command for the two annotation sets of the three-way comparison, taken by the same rules
as the November runner (run_koala_caruca_all.py, which this imports): `naive-sed2` = the Fig. 7 campaign's first run of
each command, sed from its second run; `caruca-pash-all` = Caruca v1's converted files (save_pash_py/<cmd>/pash_grammar/
trace_1) for every command whose three files Python can compile. The naive runs and Caruca's checkout live on the Mac
only, so the files are bundled here and the set folders are assembled on the cluster (run_koala_jarvis.py build)."""
import hashlib, json, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOV = HERE.parents[1] / "2026-11-24_pash_suite_naive_vs_caruca"
sys.path.insert(0, str(NOV))
import run_koala_caruca_all as rk  # noqa: E402

OUT = HERE / "bundles"
if OUT.exists():
    shutil.rmtree(OUT)
nv = rk.naive_runs()
sets = {"naive-sed2": nv | {"sed": rk.naive_repeat("sed", 2)}, "caruca-pash-all": rk.caruca_all(main=False)}
for name, replace in sets.items():
    sources, n = {}, 0
    for c, v in sorted(replace.items()):
        d = OUT / name / c; d.mkdir(parents=True)
        files = {}
        for f in rk.three_files(Path("."), c):
            src = Path(v["dir"]) / f.name
            shutil.copy(src, d / f.name)
            files[f.name] = hashlib.sha256(src.read_bytes()).hexdigest()
        sources[c] = {"source": v["source"], "dir": str(v["dir"]), "files": files}; n += 1
    (OUT / name / "sources.json").write_text(json.dumps(sources, indent=1, sort_keys=True))
    print(f"{name}: {n} commands")
(OUT / "left_out.json").write_text(json.dumps(rk.LEFT_OUT, indent=1, sort_keys=True))
print("left out (not loadable):", {k: sorted(v) for k, v in rk.LEFT_OUT.items()})
