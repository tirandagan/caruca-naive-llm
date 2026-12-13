#!/bin/bash
#SBATCH --partition=compute-short,bigmem,preemptable
#SBATCH --exclude=b[005-010],c[101-103]
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=64
#SBATCH --exclusive
#SBATCH --mem=250G
#SBATCH --time=06:00:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm job script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# Task 025, rung 6 redo (Tiran 2026-12-11): rerun single full-size scripts whose first run did no work, after the runner fix that
# makes the output folders Koala's execute.sh makes. REGEN_COMM=1 first regenerates Koala's full comm input on this node (the
# login-node fetch left inputs/comm_full empty; gen_comm.py is seeded, 40M IPs held in memory). Then the usual rung 5/6 job script
# runs with RUNG5_IDS naming the scripts.
export LC_ALL=C LANG=C LANGUAGE=C
if [ "${REGEN_COMM:-0}" = 1 ] && [ ! -s "$HOME/koala/oneliners/inputs/comm_full/file1" ]; then
    echo "=== regenerate comm_full === $(date -Is)"
    ( cd "$HOME/koala/oneliners/inputs" && "$HOME/.local/python3.12/bin/python3" ../scripts/gen_comm.py 40000000 comm_full ) || { echo "gen_comm failed"; exit 4; }
    ls -la "$HOME/koala/oneliners/inputs/comm_full"; echo "=== regenerated === $(date -Is)"
fi
exec bash "$HOME/caruca-naive-llm/naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/jobs/${INNER_JOB:-rung5_three_sets.sbatch}"   # INNER_JOB=rung6_extra_round.sbatch runs a later timed round alone
