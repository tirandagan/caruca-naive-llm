#!/bin/bash
#SBATCH --job-name=t026-rung7
#SBATCH --partition=compute-short,bigmem,preemptable
#SBATCH --exclude=b[005-010],c[101-103]
# the preemptable partition also holds compute-v2 nodes (Xeon Gold 6444Y, hyper-threaded) and compute-hf (32 cores): not the hardware match
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=64
#SBATCH --exclusive
#SBATCH --mem=250G
#SBATCH --time=22:00:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err
#SBATCH --mail-type=END,FAIL
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm job script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# Task 026, rung 7 (2026-12-15, Greenberg's request): the full-size three-set comparison again, with the naive LLM's and Caruca's
# own cat files withheld (sets naive-sed2-nocat, caruca-pash-all-nocat; PaSh's own cat fills in and is never split). Sets: bash,
# PaSh's own, the two no-cat sets (RUNG7_SETS overrides). Same patched PaSh, node class, width, locale and per-run cap as rung 6;
# results go to rung7/, prep folder ~/t025/rung7_prep (a copy of rung6_prep with the two sets built). A copy of
# rung6_extra_round.sbatch, kept separate so the rung 6 scripts stay as they ran.
# Task 025, rung 6 (2026-12-11): a copy of rung5_three_sets.sbatch that can run later timed rounds alone, on another node
# (RUNG5_MODES=plain REPS=1 RUNG5_FIRST_REPEAT=3 RUNG5_PHASE=extra-round). A separate file, because bash reads a running job's
# script as it goes, and the original is in use by job 1330700.
# Task 025, rung 5 (Tiran 2026-12-09): the Koala suite at small size under the PATCHED copy of today's PaSh (~/pash-fixed, B6+B7),
# sets bash / PaSh's own / naive LLM (naive-sed2) / Caruca (caruca-pash-all) / PaSh's own second copy, instrumented pass + 3 timed
# repeats, width 16, C locale, whole node. One job per slice: RUNG5_GROUPS="nlp" RUNG5_SLICE="1/3" RUNG5_NAME=nlp1 picks every
# third nlp script starting at the first. Prerequisites on the login node (rung5/prep_rung5.sh): sets built in ~/t025/sets,
# stand-ins in ~/t025/standins, invocations.jsonl in ~/t025/rung5_prep.
set -o pipefail
export LC_ALL=C LANG=C LANGUAGE=C   # Tiran 2026-12-08: every JARVIS job runs in the C locale
cd "$HOME/caruca-naive-llm/naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis" || exit 2
STAMP=$(date +%Y-%m-%d_%H%M%S); RES="rung7/${STAMP}_${SLURM_JOB_ID}_${RUNG5_NAME:-all}"; SETS="${RUNG7_SETS:-bash pash-own naive-sed2-nocat caruca-pash-all-nocat}"
if [ -n "${RUNG5_RESUME_DIR:-}" ] && [ -d "$RUNG5_RESUME_DIR" ]; then RES="$RUNG5_RESUME_DIR"; RESUME=--resume; echo "resuming in $RES (scripts already in its results.jsonl are skipped)"; else RESUME=; fi
mkdir -p "$RES"
RUNG5_IDS="${RUNG5_IDS//+/ }"; RUNG5_GROUPS="${RUNG5_GROUPS//+/ }"   # task 026: lists arrive joined by "+" (sbatch --export splits on commas, the jarvis tool on spaces)
export PY="$HOME/.local/python3.12/bin/python3" WIDTH=${WIDTH:-16} REPS=${REPS:-3}
export T025_ROOT="$HOME/t025" RUNG5_OUT="$(cd "$RES" && pwd)" PASH_SRC="$HOME/pash-fixed" PASH_LABEL=42a8b87-fixed   # absolute whether RES is relative or a resume folder
export RUNG5_SHADOW="$HOME/t025/shadow_${RUNG5_NAME:-all}"; export KOALA_GROUPS="${KOALA_GROUPS:-oneliners unixfun covid nlp weather analytics}"   # one shadow copy per job: slices of the same group must not share output folders
PREP="$HOME/t025/${RUNG5_PREP:-rung7_prep}"; export KOALA_SIZE="${KOALA_SIZE:---full}"   # rung 6: RUNG5_PREP=rung6_prep KOALA_SIZE=--full
echo "=== modes=${RUNG5_MODES:-instrumented plain} bash=$(bash -c 'echo ${BASH_VERSINFO[0]}.${BASH_VERSINFO[1]}.${BASH_VERSINFO[2]}')"
echo "=== job === host=$(hostname) date=$(date -Is) job=$SLURM_JOB_ID partition=$SLURM_JOB_PARTITION cpus=$SLURM_CPUS_PER_TASK mem_mb=$SLURM_MEM_PER_NODE time_limit=$(squeue -h -j "$SLURM_JOB_ID" -o %l 2>/dev/null) width=$WIDTH reps=$REPS sets=\"$SETS\" results=$RES pash=$PASH_LABEL size=$KOALA_SIZE prep=$PREP groups=${RUNG5_GROUPS:-all} slice=${RUNG5_SLICE:-1/1}"
{ echo "locale: LC_ALL=$LC_ALL LANG=$LANG"; echo "nproc=$(nproc)"; grep Cpus_allowed_list /proc/self/status; lscpu | grep -E 'Model name|Thread\(s\) per core|Socket'; free -g | head -2; df -hT /tmp /dev/shm "$HOME" | tail -3; uptime; squeue -w "$SLURMD_NODENAME" -o "%i %u %C %T"; "$PY" --version; cat "$HOME/pash-fixed/.git/HEAD"; echo "pash-fixed = 42a8b87 + rung2c/pash_fixed.diff"; "$PASH_SRC/python_pkgs/bin/python3" -c "import pash, pash_annotations; print(pash.__file__, pash_annotations.__file__)"; ls "$HOME/t025/sets"; } > "$RES/node.txt" 2>&1; cat "$RES/node.txt"
[ -f "$RES/invocations.jsonl" ] || cp "$PREP/invocations.jsonl" "$PREP/manifest.json" "$PREP/sets.json" "$RES/" || { echo "prep files missing: run rung5/prep_rung5.sh on the login node"; exit 3; }
IDS=$("$PY" -I - "$RES/invocations.jsonl" "${RUNG5_GROUPS:-}" "${RUNG5_SLICE:-1/1}" "${RUNG5_IDS:-}" <<'PYEOF'
import json, sys
rows = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
if sys.argv[4]:  # explicit script ids (a redo of single scripts)
    print(sys.argv[4]); sys.exit()
groups = set(sys.argv[2].split()) if sys.argv[2] else None
k, n = (int(x) for x in sys.argv[3].split("/"))
ids = [r["id"] for r in rows if groups is None or r["group"] in groups]
print(" ".join(ids[k - 1::n]))
PYEOF
)
echo "=== scripts in this job ($(echo $IDS | wc -w)) === $IDS"
bash smoke/telemetry.sh "$RES/telemetry.csv" 1 & SAMPLER=$!
finish() {
    kill $SAMPLER 2>/dev/null; wait $SAMPLER 2>/dev/null
    echo "=== rows === $(wc -l < "$RES/results.jsonl" 2>/dev/null) result rows; batch errors: $(wc -l < "$RES/batch_errors.jsonl" 2>/dev/null || echo 0)"
    echo "=== sacct ==="; sacct -j "$SLURM_JOB_ID" --format=JobID,Elapsed,TotalCPU,MaxRSS,NCPUS,NodeList,State -P 2>/dev/null
    echo "=== exit === answers_rc=$ANS_RC run_rc=$RUN_RC results=$RES"
}
trap 'echo "SIGTERM at $(date -Is): time limit"; kill -TERM $CHILD 2>/dev/null; wait $CHILD 2>/dev/null; RUN_RC=124; finish; exit 124' TERM
ANS_RC=skipped; RUN_RC=skipped
echo "=== answers === $(date -Is)"
"$PY" -I rung5/run_koala_jarvis.py answers --script $IDS --sets $SETS & CHILD=$!; wait $CHILD; ANS_RC=$?
echo "=== batch === $(date -Is) answers_rc=$ANS_RC"
"$PY" -I rung5/run_koala_jarvis.py batch --script $IDS --sets $SETS --no-controls --repeats "$REPS" --first-repeat "${RUNG5_FIRST_REPEAT:-1}" --phase "${RUNG5_PHASE:-main}" ${RUNG5_MODES:+--modes $RUNG5_MODES} $RESUME & CHILD=$!; wait $CHILD; RUN_RC=$?   # RUNG5_MODES=instrumented reruns the one-run pass only
finish
exit "$RUN_RC"
