#!/bin/bash
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# telemetry.sh OUT.csv [INTERVAL_S] - one line per second: wall time, CPU busy fraction of the whole
# node since the last sample (0..1; times ncpu = cores in use), load average, memory used (MB, from
# /proc/meminfo), the SLURM job cgroup's memory.current (bytes, cgroup v2; empty if unknown) and the
# number of processes on the node. Runs until killed. Used by every task-025 job.
out=$1; dt=${2:-1}
ncpu=$(nproc)
cg=""
if [ -f /proc/self/cgroup ]; then
    rel=$(awk -F: '{print $3}' /proc/self/cgroup | head -1)
    [ -f "/sys/fs/cgroup${rel}/memory.current" ] && cg="/sys/fs/cgroup${rel}/memory.current"
fi
read -r _ u1 n1 s1 i1 w1 q1 sq1 st1 _ < /proc/stat
echo "time,epoch,cpu_busy_frac,ncpu,load1,mem_used_mb,cgroup_mem_bytes,procs" > "$out"
while sleep "$dt"; do
    read -r _ u2 n2 s2 i2 w2 q2 sq2 st2 _ < /proc/stat
    busy=$(( (u2+n2+s2+q2+sq2+st2) - (u1+n1+s1+q1+sq1+st1) ))
    idle=$(( (i2+w2) - (i1+w1) ))
    tot=$((busy+idle)); frac=0
    [ "$tot" -gt 0 ] && frac=$(awk -v b=$busy -v t=$tot 'BEGIN{printf "%.4f", b/t}')
    u1=$u2; n1=$n2; s1=$s2; i1=$i2; w1=$w2; q1=$q2; sq1=$sq2; st1=$st2
    load=$(cut -d' ' -f1 /proc/loadavg)
    used=$(awk '/MemTotal/{t=$2} /MemAvailable/{a=$2} END{printf "%d", (t-a)/1024}' /proc/meminfo)
    cgm=""; [ -n "$cg" ] && cgm=$(cat "$cg" 2>/dev/null)
    procs=$(ls -d /proc/[0-9]* 2>/dev/null | wc -l)
    echo "$(date -Is),$(date +%s),$frac,$ncpu,$load,$used,$cgm,$procs" >> "$out"
done
