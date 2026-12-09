#!/bin/bash
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# width_ladder.sh RESULT_DIR - task 025, rung 1 ("instrument"): does PaSh's speedup climb with the
# number of copies on this node? A CPU-bound back-reference grep over a dictionary, under bash and
# under PaSh at widths 1 2 4 8 16 32 64, inputs on the GPFS home and in memory (/dev/shm), three
# timed repeats after one warm-up. The 8-core Lima VM gave 4.47x at width 8 on the same shape of job.
# Writes RESULT_DIR/ladder.tsv (one row per run), node facts to RESULT_DIR/node.txt, PaSh logs under
# RESULT_DIR/logs/. Every row carries the whole process tree's user+sys CPU seconds and peak RSS.
set -u
RES=${1:?result dir}; mkdir -p "$RES/logs"
PASH_BIN=${PASH_BIN:-$HOME/pash/python_pkgs/bin/pash}
export PASH_TOP=${PASH_TOP:-$HOME/pash/src/pash}
REPS=${REPS:-3}
SMALL_LINES=${SMALL_LINES:-2600000}   # the VM benchmark's size: about 5 s of back-reference grep under bash there
LARGE_LINES=${LARGE_LINES:-52000000}  # 20x that: bash well over a minute, so 64 copies have work (about 500 1 MB batches)
INPUTS_GPFS=${INPUTS_GPFS:-$HOME/t025/inputs}
INPUTS_SHM=/dev/shm/t025_inputs
PATTERN='(.)(.)\2\1'

section() { echo; echo "=== $1 ($(date -Is)) ==="; }
{
section node
echo "host=$(hostname) job=${SLURM_JOB_ID:-none} partition=${SLURM_JOB_PARTITION:-none} nodes=${SLURM_JOB_NODELIST:-none} cpus_per_task=${SLURM_CPUS_PER_TASK:-?} mem_per_node_mb=${SLURM_MEM_PER_NODE:-?}"
echo "nproc=$(nproc)"; grep Cpus_allowed_list /proc/self/status
rel=$(awk -F: '{print $3}' /proc/self/cgroup | head -1); echo "cgroup=$rel"
for f in cpuset.cpus.effective cpu.max memory.max; do [ -f "/sys/fs/cgroup${rel}/$f" ] && echo "$f=$(cat /sys/fs/cgroup${rel}/$f)"; done
lscpu | grep -E 'Model name|^CPU\(s\)|Socket|Core\(s\) per socket|Thread\(s\) per core|NUMA node\(s\)|NUMA node[0-9]|CPU max MHz|L3'
free -g | head -2; uname -r; cat /etc/rocky-release
echo "--- filesystems"; df -hT /tmp /dev/shm "$HOME" 2>/dev/null; echo "ulimit -u $(ulimit -u); ulimit -n $(ulimit -n)"
echo "--- tenants"; uptime; squeue -w "${SLURMD_NODENAME:-$(hostname)}" -o "%i %u %C %T %M" 2>/dev/null
echo "--- software"; bash --version | head -1; sort --version | head -1; "$PASH_TOP/../../python_pkgs/bin/python3" --version 2>/dev/null || "$HOME/pash/python_pkgs/bin/python3" --version
"$PASH_BIN" --version 2>&1 | head -1; "$HOME/pash/python_pkgs/bin/pip" show pash-annotations 2>/dev/null | grep Version; git -C "$HOME/pash" rev-parse HEAD
echo "--- atlas from this node"; curl -s -o /dev/null -w "atlas 1M.txt http=%{http_code} bytes=%{size_download} secs=%{time_total}\n" --max-time 30 -k https://atlas.cs.brown.edu/data/dummy/1M.txt
echo "--- locale"; echo "LC_ALL=$LC_ALL LANG=$LANG"; locale 2>/dev/null | head -3
} > "$RES/node.txt" 2>&1
cat "$RES/node.txt"

section inputs
mkdir -p "$INPUTS_GPFS" "$INPUTS_SHM"
if [ ! -s "$INPUTS_GPFS/dict.txt" ]; then
    curl -sfk https://atlas.cs.brown.edu/data/dummy/dict.txt > "$INPUTS_GPFS/dict.txt" || cp /usr/share/dict/words "$INPUTS_GPFS/dict.txt"
    "$PASH_TOP/../../scripts/append_nl_if_not.sh" "$INPUTS_GPFS/dict.txt" 2>/dev/null || true
fi
DICT_LINES=$(wc -l < "$INPUTS_GPFS/dict.txt"); echo "dict lines: $DICT_LINES"
mk() { local target=$1 out=$2 n; n=$(( (target + DICT_LINES - 1) / DICT_LINES )); echo "$out: $n copies of dict"; if [ ! -s "$out" ]; then : > "$out"; for ((i=0;i<n;i++)); do cat "$INPUTS_GPFS/dict.txt" >> "$out"; done; fi; }
mk "$SMALL_LINES" "$INPUTS_GPFS/small.txt"; mk "$LARGE_LINES" "$INPUTS_GPFS/large.txt"
cp -u "$INPUTS_GPFS/small.txt" "$INPUTS_GPFS/large.txt" "$INPUTS_SHM/"
for f in dict small large; do echo "$f: $(wc -lc < "$INPUTS_GPFS/$f.txt") (lines bytes)"; done
sha256sum "$INPUTS_GPFS/small.txt" "$INPUTS_SHM/small.txt" | cut -c1-16

TSV="$RES/ladder.tsv"
echo -e "placement\tsize\tmode\twidth\trep\telapsed_s\tuser_s\tsys_s\tmaxrss_kb\toutput\trc\tparts_sent\tparts_compiled\texecuted_compiled\twidth_lines_ok\tstart_epoch\tend_epoch" > "$TSV"
run_one() {  # placement size mode width rep
    local pl=$1 sz=$2 mode=$3 w=$4 rep=$5 dir in script tag tf out err log rc t0 t1
    dir=$INPUTS_GPFS; [ "$pl" = shm ] && dir=$INPUTS_SHM
    in="$dir/$sz.txt"; tag="${pl}_${sz}_${mode}_w${w}_r${rep}"
    script="$RES/logs/$tag.sh"; printf 'cat %s | grep -E "%s" | wc -l\n' "$in" "$PATTERN" > "$script"
    tf="$RES/logs/$tag.time"; out="$RES/logs/$tag.out"; err="$RES/logs/$tag.err"; log="$RES/logs/$tag.log"
    t0=$(date +%s.%N)
    if [ "$mode" = bash ]; then
        /usr/bin/time -o "$tf" -f "%e %U %S %M" bash "$script" > "$out" 2> "$err"; rc=$?
    else
        /usr/bin/time -o "$tf" -f "%e %U %S %M" "$PASH_BIN" -w "$w" -d 2 --log_file "$log" "$script" > "$out" 2> "$err"; rc=$?
    fi
    t1=$(date +%s.%N)
    read -r el us sy rss < "$tf"
    local sent=0 comp=0 exe=0 wok=""
    if [ "$mode" = pash ]; then
        sent=$(grep -c "Received data: Compile:" "$log" "$err" 2>/dev/null | awk -F: '{s+=$NF} END{print s}')
        comp=$(grep -c "Optimized script saved in:" "$log" "$err" 2>/dev/null | awk -F: '{s+=$NF} END{print s}')
        exe=$(grep -c "(4) Will execute script in .*/pash_[0-9]*:" "$err" "$log" 2>/dev/null | awk -F: '{s+=$NF} END{print s}')
        wok=$(grep -h "Selected width:" "$log" "$err" 2>/dev/null | awk -v w="$w" '{n++; if ($NF==w) ok++} END{print ok "/" n}')
    fi
    echo -e "$pl\t$sz\t$mode\t$w\t$rep\t$el\t$us\t$sy\t$rss\t$(cat "$out" | tr -d '\n')\t$rc\t$sent\t$comp\t$exe\t$wok\t$t0\t$t1" | tee -a "$TSV"
    [ "$mode" = pash ] && grep -h "No region was parallelized\|Traceback\|Error" "$err" "$log" 2>/dev/null | head -2 | sed 's/^/    note: /'
    # PaSh leaves /tmp/pash_* on abnormal exits; keep the node clean
    rm -rf /tmp/pash_* 2>/dev/null
}

for pl in gpfs shm; do
    section "ladder, inputs on $pl"
    run_one $pl small bash 0 0 >/dev/null   # warm-up, discarded (not in the TSV? it is; rep 0 marks it)
    for r in $(seq 1 $REPS); do run_one $pl small bash 0 $r; done
    for w in 1 2 4 8 16 32 64; do for r in $(seq 1 $REPS); do run_one $pl small pash $w $r; done; done
    for r in $(seq 1 $REPS); do run_one $pl large bash 0 $r; done
    for w in 1 8 16 32 64; do for r in $(seq 1 $REPS); do run_one $pl large pash $w $r; done; done
done
section done
rm -rf "$INPUTS_SHM"
