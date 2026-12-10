#!/bin/bash
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# prep_rung5.sh - run ONCE on the LOGIN node (it has git, which the launchers need to find their top folder):
# discover how Koala's launchers start each script (invocations.jsonl) and build the annotation-set folders in ~/t025/sets
# from the patched copy's package plus the shipped bundles, with the stand-in programs in ~/t025/standins.
set -u
export LC_ALL=C LANG=C LANGUAGE=C
cd "$(dirname "$0")/.." || exit 2
export PY="$HOME/.local/python3.12/bin/python3" T025_ROOT="$HOME/t025" RUNG5_OUT="$HOME/t025/rung5_prep" PASH_SRC="$HOME/pash-fixed" PASH_LABEL=42a8b87-fixed WIDTH=16
# the real git is used here (discover runs `git init` in the shadow copy); the scripts' stand-in git lives in ~/t025/shim and is
# put first on PATH by the runner at run time only. Rewrite that stand-in so `rev-parse --show-toplevel` answers the nearest
# folder holding .git above the current directory (the shadow copy), as real git would, instead of always Koala's folder.
cat > "$HOME/t025/shim/git" <<'GITEOF'
#!/bin/bash
if [ "$1" = rev-parse ]; then d=$PWD; while [ "$d" != / ]; do [ -e "$d/.git" ] && { echo "$d"; exit 0; }; d=$(dirname "$d"); done; echo "$HOME/koala"; exit 0; fi
echo "git shim: only rev-parse is answered (compute nodes have no git)" >&2; exit 1
GITEOF
chmod +x "$HOME/t025/shim/git"
mkdir -p "$RUNG5_OUT"
echo "--- discover"; "$PY" -I rung5/run_koala_jarvis.py discover || exit 1
echo "--- build";    "$PY" -I rung5/run_koala_jarvis.py build || exit 1
"$PY" -c "import json,collections; r=[json.loads(l) for l in open('$RUNG5_OUT/invocations.jsonl')]; print(len(r), 'scripts:', dict(collections.Counter(x['group'] for x in r)))"
ls "$HOME/t025/sets"; ls "$HOME/t025/standins" | wc -l | sed 's/^/stand-ins: /'
