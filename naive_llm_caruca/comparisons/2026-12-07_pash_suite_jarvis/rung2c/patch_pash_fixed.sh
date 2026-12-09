#!/bin/bash
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
# patch_pash_fixed.sh - task 025 rung 2c ("way 2", Tiran 2026-12-08): make ~/pash-fixed, a SEPARATE copy of today's PaSh
# (42a8b87, copied with cp -a from ~/pash, which is never touched), with faults B6 and B7 fixed:
#   B7  src/pash/compiler/ir_defs/redirection.py: shasta 0.5 gives the file descriptor as ('fixed', 1); the tests
#       is_for_stdout()/is_for_stdin() compared it with 1 and 0 and so rejected every `> file` and `< file`.
#   B6  PaSh's own parsing loop (src/pash/compiler/annotations_utils/util_parsing.py, what the daemon runs) and the same loop in
#       pash-annotations 0.2.4 (the copy's site-packages): both matched a word against the option table whole,
#       so `-n1`, `-d,`, `--lines=1` and `-5` were operands and the command lost its standard input; awk.json had no `-v`
#       and listed `-F` as a valueless flag; tail.json listed `-n`, `-c`, `-s` as valueless flags.
# Idempotent. Records the resulting diff against ~/pash in $1 (default: ./pash_fixed.diff).
set -u
SRC="$HOME/pash"; DST="$HOME/pash-fixed"; OUT=${1:-./pash_fixed.diff}
[ -d "$DST" ] || cp -a "$SRC" "$DST"
# 1. the copied venv must point at the copy, not at ~/pash (editable install path, launcher shebangs, pyvenv.cfg)
for f in "$DST"/python_pkgs/bin/pash "$DST"/python_pkgs/bin/pip "$DST"/python_pkgs/bin/pip3 "$DST"/python_pkgs/bin/pip3.12 "$DST"/python_pkgs/bin/activate "$DST"/python_pkgs/bin/activate.csh "$DST"/python_pkgs/bin/activate.fish "$DST"/python_pkgs/pyvenv.cfg "$DST"/python_pkgs/lib/python3.12/site-packages/__editable__.pash-0.16.6.pth; do
    [ -f "$f" ] && sed -i -e "s#/home/tdagan/pash/#/home/tdagan/pash-fixed/#g" -e "s#/mmfs1/home/tdagan/pash/#/mmfs1/home/tdagan/pash-fixed/#g" -e "s#/mmfs1/home/tdagan/pash\$#/mmfs1/home/tdagan/pash-fixed#" -e "s#/home/tdagan/pash\$#/home/tdagan/pash-fixed#" "$f"
done
PY="$DST/python_pkgs/bin/python3"
# 2. B7
"$PY" - "$DST/src/pash/compiler/ir_defs/redirection.py" <<'PYEOF'
import sys; from pathlib import Path
p = Path(sys.argv[1]); s = p.read_text()
if "_fd_number" not in s:
    s = s.replace('''    def is_for_stdout(self):
        return self.stream_id == 1
''', '''    def _fd_number(self):
        ## B7 (task 025, 2026-12-08): shasta 0.5 delivers the descriptor as the pair ('fixed', N); libdash (2022) delivered N.
        ## The AST form in self.stream_id is kept as is for to_ast(); the number is what the stdout/stdin tests need.
        fd = self.stream_id
        if isinstance(fd, (tuple, list)) and len(fd) == 2 and fd[0] == "fixed":
            return fd[1]
        return fd

    def is_for_stdout(self):
        return self._fd_number() == 1
''').replace('''    def is_for_stdin(self):
        return self.stream_id == 0
''', '''    def is_for_stdin(self):
        return self._fd_number() == 0
''')
    p.write_text(s); print("B7 patched")
else: print("B7 already patched")
PYEOF
# 2b. B6 in PaSh's own copy of the parsing loop (src/pash/compiler/annotations_utils/util_parsing.py), the one the compilation
#     server actually runs (rung2c/patch_util_parsing.py, kept as a separate file: nested quoting)
"$PY" "$(dirname "$0")/patch_util_parsing.py" "$DST/src/pash/compiler/annotations_utils/util_parsing.py"
# 3. B6: parser
PA="$DST/python_pkgs/lib/python3.12/site-packages/pash_annotations"
"$PY" - "$PA/parser/parser.py" <<'PYEOF'
import sys; from pathlib import Path
p = Path(sys.argv[1]); s = p.read_text()
if "_attached_option" not in s:
    s = s.replace("import shlex\n", "import re\nimport shlex\n", 1)
    old = "        elif are_all_individually_flags(potential_flag_or_option, set_of_all_flags):\n"
    new = '''        elif (attached := _attached_option(potential_flag_or_option, set_of_all_options)) is not None:
            # B6 (task 025, 2026-12-08): the value is attached to its option: `-n1`, `-d,`, `--lines=1`, or `-5` for an `-n` command
            opt, val = attached
            flag_option_list.append(Option(dict_option_to_primary_repr.get(opt, opt), val))
''' + old
    assert old in s; s = s.replace(old, new, 1)
    s = s.replace("def are_all_individually_flags(", '''def _attached_option(word, set_of_all_options):
    """A word whose option value is attached: `-n1`, `-d,`, `--lines=1`, and `-5` when the command has an `-n` option.
    Returns (option, value) or None. Exact matches against the flag and option tables are tried before this."""
    if len(word) < 2 or word[0] != '-' or word == '--':
        return None
    if word.startswith('--'):
        if '=' in word:
            opt, val = word.split('=', 1)
            if opt in set_of_all_options:
                return opt, val
        return None
    if len(word) > 2 and word[:2] in set_of_all_options:
        return word[:2], word[2:]
    if re.fullmatch(r'-\\d+', word) and '-n' in set_of_all_options:
        return '-n', word[1:]
    return None


def are_all_individually_flags(''', 1)
    p.write_text(s); print("B6 parser patched")
else: print("B6 parser already patched")
PYEOF
# 3b. fix-up of the first version of this step (`head -1` was not caught: the length guard excluded two-character words)
sed -i -e "s/    if len(word) < 3 or word\[0\] != '-':/    if len(word) < 2 or word[0] != '-' or word == '--':/" -e "s/    if word\[:2\] in set_of_all_options:/    if len(word) > 2 and word[:2] in set_of_all_options:/" "$PA/parser/parser.py"
# 4. B6: option tables
"$PY" - "$PA/parser/command_flag_option_info/data" <<'PYEOF'
import json, sys; from pathlib import Path
d = Path(sys.argv[1])
awk = json.loads((d / "awk.json").read_text())
names = {o[0] for o in awk["option"]}
if "-v" not in names:
    awk["flag"] = [f for f in awk["flag"] if f[0] != "-F"]
    awk["option"] += [["-v", "--assign", "VAR=VAL"], ["-F", "--field-separator", "FS"]]
    (d / "awk.json").write_text(json.dumps(awk, indent=4) + "\n"); print("awk.json: -v and -F are options")
else: print("awk.json already patched")
tail = json.loads((d / "tail.json").read_text())
names = {o[0] for o in tail["option"]}
if "-n" not in names:
    moved = [f for f in tail["flag"] if f[0] in ("-n", "-c", "-s")]
    tail["flag"] = [f for f in tail["flag"] if f[0] not in ("-n", "-c", "-s")]
    for f in moved:
        tail["option"].append(f + (["N"] if f[0] == "-s" else ["NUM"]))
    (d / "tail.json").write_text(json.dumps(tail, indent=4) + "\n"); print("tail.json: -n, -c, -s are options")
else: print("tail.json already patched")
PYEOF
find "$PA" -name "__pycache__" -type d -prune -exec rm -rf {} + 2>/dev/null
# 5. record the change
{ echo "# diff of ~/pash (42a8b87, untouched) against ~/pash-fixed, $(date -Is), $(hostname)"
  diff -u "$SRC/src/pash/compiler/ir_defs/redirection.py" "$DST/src/pash/compiler/ir_defs/redirection.py"
  diff -u "$SRC/src/pash/compiler/annotations_utils/util_parsing.py" "$DST/src/pash/compiler/annotations_utils/util_parsing.py"
  diff -u "$SRC/python_pkgs/lib/python3.12/site-packages/pash_annotations/parser/parser.py" "$PA/parser/parser.py"
  diff -u "$SRC/python_pkgs/lib/python3.12/site-packages/pash_annotations/parser/command_flag_option_info/data/awk.json" "$PA/parser/command_flag_option_info/data/awk.json"
  diff -u "$SRC/python_pkgs/lib/python3.12/site-packages/pash_annotations/parser/command_flag_option_info/data/tail.json" "$PA/parser/command_flag_option_info/data/tail.json"
  echo "# venv paths repointed:"; grep -l "pash-fixed" "$DST"/python_pkgs/bin/pash "$DST"/python_pkgs/lib/python3.12/site-packages/__editable__.pash-0.16.6.pth "$DST"/python_pkgs/pyvenv.cfg
  echo "# ~/pash untouched: $(cd "$SRC" && git status --porcelain | wc -l) modified files in its git status; HEAD $(cd "$SRC" && git rev-parse --short HEAD)"
} > "$OUT" 2>&1
echo "diff recorded in $OUT ($(wc -l < "$OUT") lines)"
"$PY" -c "import pash, pash_annotations; print('fixed venv imports:', pash.__file__, pash_annotations.__file__)"
