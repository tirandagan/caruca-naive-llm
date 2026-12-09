#!/bin/bash
#SBATCH --job-name=t025-probe
#SBATCH --partition=compute-short
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:02:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm job script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# A one-core, seconds-long probe: exists only to exercise `jarvis submit` with no options (the 1.2.1 fix)
# and to show which node a tiny compute-short job lands on. Measures nothing.
export LC_ALL=C LANG=C LANGUAGE=C   # Tiran 2026-12-08: every JARVIS job runs in the C locale (sbatch inherited the Mac's en_US.UTF-8 before)
echo "locale: LC_ALL=$LC_ALL LANG=$LANG"
echo "host=$(hostname) date=$(date -Is) job=$SLURM_JOB_ID nproc=$(nproc) cpus_allowed=$(grep Cpus_allowed_list /proc/self/status | cut -f2)"
