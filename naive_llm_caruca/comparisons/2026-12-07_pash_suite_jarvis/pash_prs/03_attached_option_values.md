<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm analysis document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Draft 3: options with attached values (B6), two pull requests

The same parsing rule lives in two places: PaSh's compiler parses command lines with its own
`src/pash/compiler/annotations_utils/util_parsing.py` (the compilation server uses this one), and `binpash/annotations` has
`pash_annotations/parser/parser.py` plus the option tables in `parser/command_flag_option_info/data/`. Both need the change;
`awk -v` and `tail -n` also need the tables. Two pull requests, cross-linked.

**Why this needs the authors' view.** The parser change alters what every annotation sees for words like `-n1`. The rule is
conservative: exact matches against the flag and option tables are tried first, combined flags (`-rn`) are unchanged, and a word
that matches nothing still ends option parsing. But it is a parser change, so the descriptions ask for review of the rule.

## 3a. binpash/pash

- **Branch:** `fix-attached-option-values` (worktree `~/dev/stevens/pash-attached`), from `main` `42a8b87`, not committed
- **Files:** `util_parsing.py` (+31: `attached_option_value()` and one branch in the parsing loop);
  `evaluation/tests/attached_option_values.sh` and its env file (new); one line in `test_evaluation_scripts.sh`

**Title:** Parse options whose value is attached (`head -n1`, `cut -d,`, `head -5`)

**Description.** PaSh's parser treats a word as an option only when the option table lists it and its value is the next word.
`head -n1`, `head -5`, `cut -d,`, `cut -f1`, `sort -k2` and `--lines=1` match nothing, so option parsing stops there and the word
and everything after it become operands, which the annotations read as input files. The command then has no standard-input edge,
and the compiler's `pipe_append` assertion (`assert not other_in is None`) makes it give up on the region: the pipeline runs as
plain bash. This is how most scripts are written; `evaluation/tests/shortest_scripts.sh` carries comments saying it was rewritten
from `cut -d: -f1` and `head -15` to avoid exactly this. The 2022 artifact did not hit it because its JSON annotations gave `head`
and `awk` a default "stdin in, stdout out" case.

The fix adds one step: a word that is not an exact flag or option is checked for an attached value: `-Xvalue` when `-X` is a known
option, `--name=value` when `--name` is, and `-N` (digits) for a command with an `-n` option (head, tail).

**Measured** (PaSh `main`, Ubuntu 24.04 aarch64 VM, width 4, the tests' 10 MB input, with `--assert_compiler_success
--assert_all_regions_parallelizable`): the new test's two pipelines (`… | cut -c1-3 | … | head -5` and `… | grep 'the' | head -n5`)
compile 0 of 2 regions on `main` (PaSh exits 1 on the assertion; output right because it fell back) and all regions with the fix
(3 split steps, output identical to bash). Full compiler test suite with the harness of draft 1: without the fix 100 of 104 runs pass and the 4 failures are
exactly the new test (PaSh exits 1, bash 0); with the fix 104 of 104 pass, so no existing test changes. These runs used the
released `pash-annotations` 0.2.4, i.e. without 3b; 3a alone is enough for `head` and `cut`, while `awk -v` and `tail -n` also
need 3b's tables.

## 3b. binpash/annotations

- **Branch:** `fix-attached-option-values` in `~/dev/stevens/pash-annotations-repo`, from `main` `207899d` (same parser as the
  released 0.2.4), not committed
- **Files:** `parser/parser.py` (+24, the same rule); `data/awk.json` (`-v`/`--assign` and `-F`/`--field-separator` become options
  with a value; `-F` was listed as a flag); `data/tail.json` (`-n`, `-c`, `-s` move from flags to options with a value, as the
  comment in tail's input/output class already says and as `head.json` has them); new `parser/tests/test_parser_attached_values.py`
  (9 tests)

**Title:** Parse options with attached values; `awk -v`/`-F` and `tail -n`/`-c`/`-s` take a value

**Measured:** all 43 existing tests pass with and without the change; the 9 new tests pass with it and 6 of them fail without it
(the other 3 check that separate values, combined flags and unknown words behave as before). Run with the tests called directly
(pytest is not installed on the machine used); the repository's workflow runs `pytest`.

**Effect on PaSh's own benchmarks** (64-core JARVIS node, the paper's inputs, B6 and B7 fixed together in a copy of `main`):
COVID `analytics-mts/1.sh` ends in `awk -v OFS="\t" …` and AvgTemp's processing step in `head -n1`; with both fixes they
parallelize again (COVID 18.4 s to 8.4 s; AvgTemp 2.9 s to 1.8 s).

## Commit messages

```
Parse options whose value is attached to the option word

A word such as -n1, -5, -d, or --lines=1 matched neither the flag nor
the option table, so option parsing stopped and the word became an
operand: the command lost its standard input and the region fell back
to bash at the pipe_append assertion. Recognise -Xvalue and
--name=value for known options, and -N for commands with -n. Exact
matches are still tried first. Add a pipeline test.

Signed-off-by: Tiran Dagan <tiran@tirandagan.com>
```

```
Parse attached option values; awk -v/-F and tail -n/-c/-s take values

Same rule as PaSh's compiler parser. awk.json listed neither -v nor
--assign and had -F as a flag; tail.json had -n, -c and -s as flags.
Add parser tests.

Signed-off-by: Tiran Dagan <tiran@tirandagan.com>
```
