#!/bin/bash
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# prep_paper_inputs.sh [RESULT_DIR] - task 025 rung 3: the paper's full-size Classics inputs, built the way the artifact's
# evaluation/benchmarks/oneliners/input/setup.sh --full builds them: 1G.txt fetched from atlas, 3G.txt = three copies,
# all_cmdsx100.txt = 100 copies of all_cmds.txt, dict.txt sorted. Idempotent. Run on the LOGIN node (1 GB download);
# the job calls it again only to verify and to record sizes and hashes into RESULT_DIR/inputs.jsonl.
set -u
RES=${1:-}; KOALA=${KOALA:-$HOME/koala}; T025=${T025:-$HOME/t025}; P="$T025/paper_inputs"; mkdir -p "$P"
PY=${PY:-$HOME/.local/python3.12/bin/python3}
nl() { [ -n "$(tail -c1 "$1")" ] && echo >> "$1"; }   # the artifact's append_nl_if_not.sh
if [ ! -s "$P/1G.txt" ]; then
    # the artifact's setup.sh names atlas-group.cs.brown.edu, which no longer resolves from the cluster (2026-12-08); atlas.cs.brown.edu serves the same file (1,048,576,000 bytes)
    echo "fetching 1G.txt from atlas.cs.brown.edu $(date -Is)"
    curl -Sf --max-time 1800 'https://atlas.cs.brown.edu/data/dummy/1G.txt' > "$P/1G.txt.part" && mv "$P/1G.txt.part" "$P/1G.txt" || { echo "1G.txt fetch failed"; rm -f "$P/1G.txt.part"; exit 1; }
    nl "$P/1G.txt"
fi
if [ ! -s "$P/3G.txt" ]; then : > "$P/3G.txt.part"; for i in 1 2 3; do cat "$P/1G.txt" >> "$P/3G.txt.part"; done; mv "$P/3G.txt.part" "$P/3G.txt"; nl "$P/3G.txt"; fi
if [ ! -s "$P/all_cmdsx100.txt" ]; then : > "$P/all_cmdsx100.txt"; for i in $(seq 1 100); do cat "$KOALA/oneliners/inputs/all_cmds.txt" >> "$P/all_cmdsx100.txt"; done; fi
# dict.txt must be sorted in the locale the scripts run in (comm exits 1 on "file 2 is not in sorted order" otherwise; job 1321220's spell did)
if [ ! -s "$P/dict.txt" ] || ! LC_ALL=C sort -c "$P/dict.txt" 2>/dev/null; then LC_ALL=C sort "$KOALA/oneliners/inputs/dict.txt" > "$P/dict.txt"; nl "$P/dict.txt"; echo "dict.txt sorted under LC_ALL=C"; fi
ls -la "$P"
[ -z "$RES" ] && exit 0
mkdir -p "$RES"
"$PY" -I - "$RES" "$P" "$KOALA" <<'PYEOF'
import hashlib, json, os, sys
res, p, koala = sys.argv[1:4]
files = [f"{p}/100M.txt", f"{p}/1G.txt", f"{p}/3G.txt", f"{p}/all_cmdsx100.txt", f"{p}/dict.txt", f"{koala}/covid/inputs/in_small.csv"]
def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""): h.update(b)
    return h.hexdigest()
with open(f"{res}/inputs.jsonl", "w") as out:
    for f in files:
        row = {"path": f, "bytes": os.path.getsize(f), "sha256": sha(f)} if os.path.exists(f) else {"path": f, "missing": True}
        out.write(json.dumps(row) + "\n"); print(row)
PYEOF
