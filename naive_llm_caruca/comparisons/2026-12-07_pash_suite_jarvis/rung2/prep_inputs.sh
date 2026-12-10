#!/bin/bash
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# prep_inputs.sh RESULT_DIR - task 025 rung 2: fetch Koala's --small inputs for the six groups that run
# on the bare install (Koala's own fetch.sh, idempotent) and build the paper's inputs from them.
# Writes RESULT_DIR/inputs.jsonl (path, bytes, sha256) and RESULT_DIR/prep.log.
set -u
RES=${1:?result dir}; mkdir -p "$RES"
KOALA=${KOALA:-$HOME/koala}; T025=${T025:-$HOME/t025}
PY=${PY:-$HOME/.local/python3.12/bin/python3}
SHIM="$T025/shim"; mkdir -p "$SHIM" "$T025/paper_inputs"
# Koala's oneliners/fetch.sh calls dos2unix, which the cluster lacks; sed does the same job
[ -x "$SHIM/dos2unix" ] || printf '#!/bin/bash\nfor f in "$@"; do sed -i "s/\\r$//" "$f"; done\n' > "$SHIM/dos2unix" && chmod +x "$SHIM/dos2unix"
# compute nodes have no git; Koala's fetch.sh and a few scripts locate the checkout with `git rev-parse --show-toplevel`
cat > "$SHIM/git" <<'GITEOF'
#!/bin/bash
# rev-parse --show-toplevel: the nearest folder holding .git above the current directory (a shadow copy), else Koala's
if [ "$1" = rev-parse ]; then d=$PWD; while [ "$d" != / ]; do [ -e "$d/.git" ] && { echo "$d"; exit 0; }; d=$(dirname "$d"); done; echo "$HOME/koala"; exit 0; fi
echo "git shim: only rev-parse is answered (compute nodes have no git)" >&2; exit 1
GITEOF
chmod +x "$SHIM/git"
export PATH="$SHIM:$PATH"
{
echo "=== prep start $(date -Is) on $(hostname)"
for g in oneliners unixfun covid nlp weather analytics; do
    echo "--- $g: fetch.sh --small"
    ( cd "$KOALA/$g" && time ./fetch.sh --small ) 2>&1 | tail -15
    du -sh "$KOALA/$g/inputs" 2>/dev/null
done
echo "--- paper inputs"
P="$T025/paper_inputs"
# Koala's fetch leaves 10M.txt (its 1M.txt is removed); the paper's nfa-regex input is 100M.txt = 10 copies
if [ ! -s "$P/100M.txt" ]; then : > "$P/100M.txt"; for i in $(seq 1 10); do cat "$KOALA/oneliners/inputs/10M.txt" >> "$P/100M.txt"; done; fi
ls -la "$P/100M.txt"
mkdir -p "$P/unix50"; for f in "$KOALA"/unixfun/inputs/*_30M.txt; do n=$(basename "$f" _30M.txt); ln -sf "$f" "$P/unix50/$n.txt"; done
ls "$P/unix50" | wc -l | sed 's/^/unix50 links: /'
echo "=== prep done $(date -Is)"
} > "$RES/prep.log" 2>&1
tail -60 "$RES/prep.log"
"$PY" -I - "$RES" "$KOALA" "$T025" <<'PYEOF'
import hashlib, json, os, sys
res, koala, t025 = sys.argv[1:4]
files = [f"{koala}/oneliners/inputs/10M.txt", f"{koala}/unixfun/inputs/1_30M.txt", f"{koala}/covid/inputs/in_small.csv",
         f"{koala}/weather/inputs/temperatures.small.txt", f"{t025}/paper_inputs/100M.txt"]
dirs = [f"{koala}/nlp/inputs/pg-small", f"{koala}/analytics/inputs/nginx-logs_small", f"{koala}/unixfun/inputs"]
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""): h.update(b)
    return h.hexdigest()
with open(f"{res}/inputs.jsonl", "w") as out:
    for p in files:
        if os.path.exists(p): out.write(json.dumps({"path": p, "bytes": os.path.getsize(p), "sha256": sha(p)}) + "\n")
        else: out.write(json.dumps({"path": p, "missing": True}) + "\n")
    for d in dirs:
        if os.path.isdir(d):
            n = sum(1 for r, _, fs in os.walk(d) for _ in fs); b = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs)
            out.write(json.dumps({"path": d, "files": n, "bytes": b}) + "\n")
        else: out.write(json.dumps({"path": d, "missing": True}) + "\n")
print(open(f"{res}/inputs.jsonl").read())
PYEOF
