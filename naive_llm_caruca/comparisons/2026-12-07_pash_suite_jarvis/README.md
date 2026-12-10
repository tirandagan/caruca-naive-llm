<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm analysis folder. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# PaSh suite on JARVIS (task 025)

The PaSh comparisons of November 2026 (8-core Lima VM) rerun on a JARVIS `compute` node: 64 physical
cores, the OSDI'22 paper's core count. Plan, hardware match and the gated ladder: `ai_docs/tasks/025_pash_suite_on_jarvis_64_cores.md`.

| Folder | What |
|---|---|
| `jobs/` | one SLURM script per rung; job output under `jobs/logs/` |
| `pash_2026_vs_2022_one_pager.md` (+ `.pdf`) | the one-page version for Michael: where today's PaSh fails to parallelize, what is wrong, how to fix it, how it affected our work; the film `videos/pash-2026-vs-2022/` (HyperFrames, 71 s, silent) tells the same thing visually, render under its `renders/` (not in git) |
| `pash_2026_vs_2022.md` | **the finding for Michael**: why today's PaSh (`42a8b87`) runs the paper's COVID, AvgTemp and NLP scripts as bash where the 2022 artifact parallelizes them (two causes, with code lines); table from rungs 2 and 2b |
| `rung5/merged/` | **the result of rung 5**: `three_sets_by_script.md` (every script, every set), `numbers_jarvis.md` (the November counting script on the 63 pairable scripts), `results_all.jsonl`, `excluded.json`; built by `merge_slices.py` from the ten slice folders |
| `rung5/` | the three-set comparison on the patched copy: `make_bundles.py` (Mac) → `bundles/` (the naive LLM's and Caruca's annotation files), `run_koala_jarvis.py` (the November runner moved to the cluster, 21 marked changes), `prep_rung5.sh` (login node, once), job `jobs/rung5_three_sets.sbatch` sliced by group; result folders `<stamp>_<jobid>_<slice>/` |
| `rung2c/` | way 2: `patch_pash_fixed.sh` + `patch_util_parsing.py` build `~/pash-fixed` on the cluster (today's PaSh with B6 and B7 fixed, the clone untouched); `pash_fixed.diff` is the change; results of the six-script smoke (job 1321740) land here |
| `rung3/` | rung 3: the paper's Classics (10) and COVID (4) scripts at the paper's inputs under the 2022 branch; `paper_data_final.csv` = the paper's own per-script measurements from the artifact branch (`evaluation/osdi22-eval/logs/`), `compare_paper.py` → `vs_paper.md`, `prep_paper_inputs.sh` (1G/3G inputs, login node) |
| `rung2/`, `rung2b/` | rung 2 (one script per group, today's PaSh; `vs_mac.md`, `vs_osdi22.md`, `status.md`) and rung 2b (the paper's six scripts under the 2022 branch); runner `run_rung2.py`, traps `check_run.py`, comparisons `compare_mac.py`, `compare_versions.py` |
| `smoke/` | rung 1: `width_ladder.sh` (speedup against width, inputs on GPFS and in memory), `telemetry.sh` (per-second cores busy, memory, load, processes; used by every job), `summarise_ladder.py`; one result folder per job, `<stamp>_<jobid>/` |

**How PaSh runs there.** A self-contained Python 3.12 under `~/.local/python3.12` (the cluster has 3.9
and 3.11), PaSh `42a8b87` cloned to `~/pash` with its usual virtual environment at `~/pash/python_pkgs`
(installed 2026-12-07; `pash-annotations` 0.2.4), Koala at `~/koala` (commit `ccf25a5`, the November
manifest's). The virtual environment is a folder of packages, not a machine: it limits nothing. Each job
takes a whole node (`--exclusive`, 64 cores, all memory) and prints `nproc`, the allowed-CPU list and
the cgroup's CPU set before any timing.

Status: see the task document's status line.

**Locale (Tiran, 2026-12-08).** Every job is pinned to the C locale (`LC_ALL=C LANG=C`); the runner refuses to time anything
otherwise and the checker flags it. The first jobs (1319921, 1319954, 1320324, 1320999) ran under the inherited
`en_US.UTF-8` and are **scrapped**: their folders carry `SCRAPPED_utf8_locale.md` and are kept for history only. The redo
folders sit beside them.

**What is in git (rung 5 and the pinned reruns, 2026-12-10).** PaSh logs over 5 MB were dropped before committing; each affected result
folder lists them in `DROPPED_LOGS.txt` (NLP slices: 71 logs, about 540 MB; rung 2 and 2b pinned reruns: 6 logs). The per-script
answers files are gzipped (none over 5 MB, so none dropped; the rule is recorded in `DROPPED_ANSWERS.txt` where it would apply).
`rung5/merged/` keeps the joined records and the tables but not the derived `answers.jsonl`, `answers/` and `logs/` (about 1 GB);
its README says how to rebuild. The full logs stay on the cluster under the same folder names. Job output under `jobs/logs/`
is kept, including the failed first tries in their own subfolders.

**What is in git.** Every run's records (`results.jsonl`, `status.md`, `vs_*.md`, `node.txt`, `telemetry.csv`, `inputs.jsonl`) and its PaSh logs; logs over 1 MB are gzipped. Run outputs (`*.out`) over 1 MB were dropped before committing: their SHA-256 and size are in `results.jsonl`, and the runner now keeps only hashes. Film renders are git-ignored.
