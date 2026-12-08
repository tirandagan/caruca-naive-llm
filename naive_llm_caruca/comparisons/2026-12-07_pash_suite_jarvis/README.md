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
| `smoke/` | rung 1: `width_ladder.sh` (speedup against width, inputs on GPFS and in memory), `telemetry.sh` (per-second cores busy, memory, load, processes; used by every job), `summarise_ladder.py`; one result folder per job, `<stamp>_<jobid>/` |

**How PaSh runs there.** A self-contained Python 3.12 under `~/.local/python3.12` (the cluster has 3.9
and 3.11), PaSh `42a8b87` cloned to `~/pash` with its usual virtual environment at `~/pash/python_pkgs`
(installed 2026-12-07; `pash-annotations` 0.2.4), Koala at `~/koala` (commit `ccf25a5`, the November
manifest's). The virtual environment is a folder of packages, not a machine: it limits nothing. Each job
takes a whole node (`--exclusive`, 64 cores, all memory) and prints `nproc`, the allowed-CPU list and
the cgroup's CPU set before any timing.

Status: see the task document's status line.
