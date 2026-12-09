#!/bin/bash
#SBATCH --job-name=t025-rung2c
#SBATCH --partition=compute-short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=64
#SBATCH --exclusive
#SBATCH --mem=250G
#SBATCH --time=02:00:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err
#SBATCH --mail-type=END,FAIL
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm job script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# Task 025, rung 2c ("way 2", Tiran 2026-12-08): the six paper scripts of rung 2b under ~/pash-fixed, a separate copy of today's PaSh
# (42a8b87) with faults B6 and B7 fixed (rung2c/patch_pash_fixed.sh, diff in rung2c/pash_fixed.diff); today's default flags, width 16,
# whole node, C locale; same inputs as rungs 2 and 2b. ~/pash itself is untouched.
# Submit from the repository root on the cluster (what `jarvis submit` does); logs/ is relative to jobs/.
set -o pipefail
export LC_ALL=C LANG=C LANGUAGE=C   # Tiran 2026-12-08: every JARVIS job runs in the C locale (sbatch inherited the Mac's en_US.UTF-8 before)
cd "$HOME/caruca-naive-llm/naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis" || exit 2
STAMP=$(date +%Y-%m-%d_%H%M%S); RES="rung2c/${STAMP}_${SLURM_JOB_ID}"; mkdir -p "$RES"
export PY="$HOME/.local/python3.12/bin/python3" WIDTH=${WIDTH:-16} REPS=${REPS:-3}
export ONLY="osdi/oneliners-nfa-regex,osdi/unix50-1,osdi/analytics-mts-1,osdi/nlp-1_1,osdi/max-temp-process,osdi/encrypt_files"
export PASH_SRC="$HOME/pash-fixed" PASH_LAUNCH="$HOME/pash-fixed/python_pkgs/bin/pash" PASH_TOP_OVERRIDE="$HOME/pash-fixed/src/pash" PASH_LABEL=42a8b87-fixed
export PASH_FLAGS=""   # today's defaults, as rung 2 ran them
echo "=== job === host=$(hostname) date=$(date -Is) job=$SLURM_JOB_ID partition=$SLURM_JOB_PARTITION cpus=$SLURM_CPUS_PER_TASK mem_mb=$SLURM_MEM_PER_NODE time_limit=$(squeue -h -j "$SLURM_JOB_ID" -o %l 2>/dev/null) width=$WIDTH reps=$REPS results=$RES pash=$PASH_LABEL"
{ echo "locale: LC_ALL=$LC_ALL LANG=$LANG"; echo "nproc=$(nproc)"; grep Cpus_allowed_list /proc/self/status; lscpu | grep -E 'Model name|Thread\(s\) per core|Socket'; free -g | head -2; df -hT /tmp /dev/shm "$HOME" | tail -3; uptime; squeue -w "$SLURMD_NODENAME" -o "%i %u %C %T"; "$PY" --version; git -C "$HOME/pash-fixed" rev-parse --short HEAD; echo "pash-fixed = 42a8b87 + rung2c/pash_fixed.diff"; "$HOME/pash-fixed/python_pkgs/bin/python3" -c "import pash, pash_annotations; print(pash.__file__, pash_annotations.__file__)"; echo "PASH_LAUNCH=$PASH_LAUNCH PASH_FLAGS=$PASH_FLAGS"; git -C "$HOME/koala" rev-parse --short HEAD; } > "$RES/node.txt" 2>&1; cat "$RES/node.txt"
bash smoke/telemetry.sh "$RES/telemetry.csv" 1 & SAMPLER=$!
finish() {
    kill $SAMPLER 2>/dev/null; wait $SAMPLER 2>/dev/null
    echo "=== check ==="; "$PY" -I rung2/check_run.py "$RES" 2>&1 | tail -60
    echo "=== sacct ==="; sacct -j "$SLURM_JOB_ID" --format=JobID,Elapsed,TotalCPU,MaxRSS,NCPUS,NodeList,State -P 2>/dev/null
    echo "=== exit === prep_rc=$PREP_RC run_rc=$RUN_RC results=$RES"
}
trap 'echo "SIGTERM at $(date -Is): time limit"; kill -TERM $CHILD 2>/dev/null; wait $CHILD 2>/dev/null; RUN_RC=124; finish; exit 124' TERM
PREP_RC=skipped; RUN_RC=skipped
echo "=== prep inputs === $(date -Is)"
bash rung2/prep_inputs.sh "$RES" & CHILD=$!; wait $CHILD; PREP_RC=$?
echo "=== run === $(date -Is) prep_rc=$PREP_RC"
"$PY" -I rung2/run_rung2.py "$RES" & CHILD=$!; wait $CHILD; RUN_RC=$?
finish
exit "$RUN_RC"
