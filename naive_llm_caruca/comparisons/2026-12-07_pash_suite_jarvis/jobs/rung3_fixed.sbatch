#!/bin/bash
#SBATCH --job-name=t025-rung3f
#SBATCH --partition=compute-short,bigmem,preemptable
#SBATCH --exclude=b[005-010],c[101-103]
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=64
#SBATCH --exclusive
#SBATCH --mem=250G
#SBATCH --time=04:00:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err
#SBATCH --mail-type=END,FAIL
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm job script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# Task 025, rung 3 under the PATCHED copy of today's PaSh (~/pash-fixed, B6+B7), 2026-12-10: how much of the paper the two fixes recover.
# Same 14 scripts and inputs as rung 3; today's default flags. Original header follows.
# Task 025, rung 3: the paper's Classics group (10 scripts, the artifact's full inputs: 100M/1G/3G/all_cmdsx100) and COVID group
# (4 scripts, in_small.csv = Table 1's 3.4 GB) under PaSh's OSDI'22 artifact branch (osdi22-ae at ~/pash-osdi22), the artifact's
# own copies of the scripts, PaSh-JIT flags, width 16, whole node, bash + PaSh, 3 timed repeats. Result read by rung3/compare_paper.py
# against the artifact's own data_final.csv. Inputs must already exist (rung3/prep_paper_inputs.sh on the login node).
set -o pipefail
export LC_ALL=C LANG=C LANGUAGE=C   # Tiran 2026-12-08: every JARVIS job runs in the C locale (sbatch inherited the Mac's en_US.UTF-8 before)
cd "$HOME/caruca-naive-llm/naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis" || exit 2
STAMP=$(date +%Y-%m-%d_%H%M%S); RES="rung3/${STAMP}_${SLURM_JOB_ID}_fixed"; mkdir -p "$RES"
export PY="$HOME/.local/python3.12/bin/python3" WIDTH=${WIDTH:-16} REPS=${REPS:-3} TIMEOUT=${TIMEOUT:-1800}
export ONLY="osdi/oneliners-nfa-regex,osdi/oneliners-sort,osdi/oneliners-top-n,osdi/oneliners-wf,osdi/oneliners-spell,osdi/oneliners-diff,osdi/oneliners-bi-grams,osdi/oneliners-set-diff,osdi/oneliners-sort-sort,osdi/oneliners-shortest-scripts,osdi/analytics-mts-1,osdi/analytics-mts-2,osdi/analytics-mts-3,osdi/analytics-mts-4"
export PASH_SRC="$HOME/pash-fixed" PASH_LAUNCH="$HOME/pash-fixed/python_pkgs/bin/pash" PASH_TOP_OVERRIDE="$HOME/pash-fixed/src/pash" PASH_LABEL=42a8b87-fixed
export BENCH_DIR="$HOME/pash-fixed/evaluation/benchmarks"
export PASH_FLAGS=""   # today's defaults
echo "=== job === host=$(hostname) date=$(date -Is) job=$SLURM_JOB_ID partition=$SLURM_JOB_PARTITION cpus=$SLURM_CPUS_PER_TASK mem_mb=$SLURM_MEM_PER_NODE time_limit=$(squeue -h -j "$SLURM_JOB_ID" -o %l 2>/dev/null) width=$WIDTH reps=$REPS results=$RES pash=$PASH_LABEL"
{ echo "locale: LC_ALL=$LC_ALL LANG=$LANG"; echo "nproc=$(nproc)"; grep Cpus_allowed_list /proc/self/status; lscpu | grep -E 'Model name|Thread\(s\) per core|Socket'; free -g | head -2; df -hT /tmp /dev/shm "$HOME" | tail -3; uptime; squeue -w "$SLURMD_NODENAME" -o "%i %u %C %T"; "$PY" --version; cat "$HOME/pash-fixed/.git/HEAD"; echo "pash-fixed = 42a8b87 + rung2c/pash_fixed.diff"; echo "PASH_LAUNCH=$PASH_LAUNCH PASH_FLAGS=$PASH_FLAGS BENCH_DIR=$BENCH_DIR"; } > "$RES/node.txt" 2>&1; cat "$RES/node.txt"
bash smoke/telemetry.sh "$RES/telemetry.csv" 1 & SAMPLER=$!
finish() {
    kill $SAMPLER 2>/dev/null; wait $SAMPLER 2>/dev/null
    echo "=== check ==="; "$PY" -I rung2/check_run.py "$RES" 2>&1 | tail -60
    echo "=== vs paper ==="; "$PY" -I rung3/compare_paper.py "$RES" 2>&1 | tail -40
    echo "=== sacct ==="; sacct -j "$SLURM_JOB_ID" --format=JobID,Elapsed,TotalCPU,MaxRSS,NCPUS,NodeList,State -P 2>/dev/null
    echo "=== exit === prep_rc=$PREP_RC run_rc=$RUN_RC results=$RES"
}
trap 'echo "SIGTERM at $(date -Is): time limit"; kill -TERM $CHILD 2>/dev/null; wait $CHILD 2>/dev/null; RUN_RC=124; finish; exit 124' TERM
PREP_RC=skipped; RUN_RC=skipped
echo "=== verify inputs === $(date -Is)"
bash rung3/prep_paper_inputs.sh "$RES" & CHILD=$!; wait $CHILD; PREP_RC=$?
if [ "$PREP_RC" != 0 ] || grep -q missing "$RES/inputs.jsonl"; then echo "inputs missing: not timing anything"; RUN_RC=3; finish; exit 3; fi
echo "=== run === $(date -Is) prep_rc=$PREP_RC"
"$PY" -I rung2/run_rung2.py "$RES" & CHILD=$!; wait $CHILD; RUN_RC=$?
finish
exit "$RUN_RC"
