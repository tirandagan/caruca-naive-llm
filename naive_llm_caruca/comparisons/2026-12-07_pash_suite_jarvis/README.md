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
| `rung2/`, `rung2b/` | rung 2 (one script per group, today's PaSh; `vs_mac.md`, `vs_osdi22.md`, `status.md`) and rung 2b (the paper's six scripts under the 2022 branch); runner `run_rung2.py`, traps `check_run.py`, comparisons `compare_mac.py`, `compare_versions.py` |
| `smoke/` | rung 1: `width_ladder.sh` (speedup against width, inputs on GPFS and in memory), `telemetry.sh` (per-second cores busy, memory, load, processes; used by every job), `summarise_ladder.py`; one result folder per job, `<stamp>_<jobid>/` |

**How PaSh runs there.** A self-contained Python 3.12 under `~/.local/python3.12` (the cluster has 3.9
and 3.11), PaSh `42a8b87` cloned to `~/pash` with its usual virtual environment at `~/pash/python_pkgs`
(installed 2026-12-07; `pash-annotations` 0.2.4), Koala at `~/koala` (commit `ccf25a5`, the November
manifest's). The virtual environment is a folder of packages, not a machine: it limits nothing. Each job
takes a whole node (`--exclusive`, 64 cores, all memory) and prints `nproc`, the allowed-CPU list and
the cgroup's CPU set before any timing.

Status: see the task document's status line.

**What is in git.** Every run's records (`results.jsonl`, `status.md`, `vs_*.md`, `node.txt`, `telemetry.csv`, `inputs.jsonl`) and its PaSh logs; logs over 1 MB are gzipped. Run outputs (`*.out`) over 1 MB were dropped before committing: their SHA-256 and size are in `results.jsonl`, and the runner now keeps only hashes. Film renders are git-ignored.
