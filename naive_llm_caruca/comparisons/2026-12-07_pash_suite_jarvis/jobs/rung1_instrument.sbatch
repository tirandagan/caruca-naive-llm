#!/bin/bash
#SBATCH --job-name=t025-rung1
#SBATCH --partition=compute-short,compute,compute-long
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=64
#SBATCH --exclusive
#SBATCH --mem=250G                          # the compute QoS caps a node at mem=250G; --mem=0 is refused
#SBATCH --time=01:30:00
#SBATCH --output=logs/%x-%j.out               # relative to jobs/ (jarvis submit cd's there); the script cd's to its own folder
#SBATCH --error=logs/%x-%j.err
#SBATCH --mail-type=END,FAIL
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm job script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# Task 025, rung 1 (instrument): whole compute node, 64 cores, no GPU. Submit from the repository root
# on the cluster (~/caruca-naive-llm), which is what `jarvis submit` does:
#   jarvis submit naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/jobs/rung1_instrument.sbatch
# The --output paths above are relative to that root; the script cd's into its own folder below.
set -o pipefail
export LC_ALL=C LANG=C LANGUAGE=C   # Tiran 2026-12-08: every JARVIS job runs in the C locale (sbatch inherited the Mac's en_US.UTF-8 before)
cd "$HOME/caruca-naive-llm/naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis" || exit 2
STAMP=$(date +%Y-%m-%d_%H%M%S)
RES="smoke/${STAMP}_${SLURM_JOB_ID}"; mkdir -p "$RES"
echo "locale: LC_ALL=$LC_ALL LANG=$LANG" | tee "$RES/locale.txt"
echo "=== job === host=$(hostname) date=$(date -Is) job=$SLURM_JOB_ID partition=$SLURM_JOB_PARTITION nodes=$SLURM_JOB_NODELIST cpus=$SLURM_CPUS_PER_TASK mem_mb=$SLURM_MEM_PER_NODE time_limit=$(squeue -h -j "$SLURM_JOB_ID" -o %l 2>/dev/null) results=$RES"
git -C "$HOME/caruca-naive-llm" rev-parse --short HEAD 2>/dev/null || echo "repo copy has no .git (rsync'd)"
# infrastructure sampler, one line per second, for the whole job
bash smoke/telemetry.sh "$RES/telemetry.csv" 1 & SAMPLER=$!
finish() {
    kill $SAMPLER 2>/dev/null; wait $SAMPLER 2>/dev/null
    echo "=== sacct ==="; sacct -j "$SLURM_JOB_ID" --format=JobID,Elapsed,TotalCPU,MaxRSS,MaxVMSize,NCPUS,NodeList,State -P 2>/dev/null
    "$HOME/.local/python3.12/bin/python3" -I smoke/summarise_ladder.py "$RES" 2>&1 | tail -60
    echo "=== exit === run_rc=$RUN_RC results=$RES"
}
trap 'echo "SIGTERM at $(date -Is): time limit"; kill -TERM $CHILD 2>/dev/null; wait $CHILD 2>/dev/null; RUN_RC=124; finish; exit 124' TERM
RUN_RC=skipped
bash smoke/width_ladder.sh "$RES" & CHILD=$!
wait $CHILD; RUN_RC=$?
finish
exit "$RUN_RC"
