#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""patch_util_parsing.py PATH_TO/util_parsing.py (in ~/pash-fixed, never ~/pash) - fault B6 in PaSh's own parsing loop.

The compilation server parses a command's words with src/pash/compiler/annotations_utils/util_parsing.py, its own copy of
the loop in pash-annotations' parser. A word is matched against the option table whole, so `-n1`, `-d,`, `--lines=1` and `-5`
match nothing, the loop stops, and they and everything after them become file operands; the command then has no standard
input and `ir.py pipe_append` asserts. This adds one branch, tried after the exact matches: an option with its value attached."""
import sys
from pathlib import Path

HELPER = '''def _attached_option(word, set_of_all_options):
    """A word whose option value is attached: `-n1`, `-d,`, `--lines=1`, and `-5` when the command has an `-n` option.
    Returns (option, value) or None. Exact matches against the flag and option tables are tried before this (B6, task 025)."""
    import re
    if len(word) < 2 or word[0] != "-" or word == "--":
        return None
    if word.startswith("--"):
        if "=" in word:
            opt, val = word.split("=", 1)
            if opt in set_of_all_options:
                return opt, val
        return None
    if len(word) > 2 and word[:2] in set_of_all_options:
        return word[:2], word[2:]
    if re.fullmatch(r"-\\d+", word) and "-n" in set_of_all_options:
        return "-n", word[1:]
    return None


def parse_arg_list_to_command_invocation('''

BRANCH = '''        elif (
            attached := _attached_option(potential_flag_or_option_name, set_of_all_options)
        ) is not None:
            # B6 (task 025, 2026-12-08): the value is attached to its option: `-n1`, `-d,`, `--lines=1`, or `-5` for an `-n` command
            opt, val = attached
            option = Option(dict_option_to_primary_repr.get(opt, opt), Arg.string_to_arg(val))
            flag_option_list.append(option)
'''
ANCHOR = '''        elif are_all_individually_flags(
            potential_flag_or_option_name, set_of_all_flags
        ):
'''
p = Path(sys.argv[1]); s = p.read_text()
if "_attached_option" in s:
    print("B6 compiler-side parser already patched"); sys.exit(0)
assert ANCHOR in s and "def parse_arg_list_to_command_invocation(" in s
s = s.replace(ANCHOR, BRANCH + ANCHOR, 1).replace("def parse_arg_list_to_command_invocation(", HELPER, 1)
p.write_text(s); print("B6 compiler-side parser patched")
