<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm analysis document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Draft 2: the redirect fix (B7)

- **Repository:** binpash/pash, base `main` (`42a8b87`)
- **Branch:** `fix-redirection-fd` (worktree `~/dev/stevens/pash-redir`), not committed, not pushed
- **Files:** `src/pash/compiler/ir_defs/redirection.py` (+11 −2); `evaluation/tests/redir_to_file.sh`, `redir_from_file.sh` and
  their env files (new); `evaluation/tests/test_evaluation_scripts.sh` (two lines adding them to the pipeline tests)

## Title

Recognise `> file` and `< file` again: shasta gives the file descriptor as `("fixed", n)`

## Description (as it would be posted)

Since the move from libdash to shasta, PaSh runs any region that contains an output redirection (`cmd > file`) or an input
redirection (`cmd < file`) as plain bash. The output is right, so nothing fails, but nothing is parallelized. This hits many of
PaSh's own benchmarks: every NLP script writes one output file per book, the weather and AvgTemp scripts write their results to
files, and several Classics and COVID scripts end in `> file`.

**Cause.** `Redirection.is_for_stdout()` and `is_for_stdin()` compare `self.stream_id` with `1` and `0`. With libdash the
descriptor arrived as the integer; shasta's `FileRedirNode.fd` is a pair, `("fixed", n)` for `n> file` or `("var", name)` for
`{name}> file` (`shasta/ast_node.py`). `("fixed", 1) == 1` is false, so `DFGNode.apply_redirections` logs
`Unhandled redirection: (File, To, ('fixed', 1), ...)` and raises `NotImplementedError`, and the compiler gives up on the region.

**Fix.** A small helper, `fd_number()`, reads the number out of the pair before the two tests. `stream_id` itself keeps shasta's
form, because `to_ast()` must hand it back unchanged. A `("var", name)` descriptor still matches neither test and is still
declined, as before.

**Tests.** Two pipeline tests, `redir_to_file` and `redir_from_file`, put a file redirection at the end and at the start of a
parallelizable pipeline. They are in `pipeline_microbenchmarks`, so they run with the parallelization assertions. Note: with
`main`'s test harness they pass with or without this fix, because the harness ignores PaSh's exit code and the test inputs are
missing (see the companion pull request on the test harness, draft 1). With that harness change they fail before this fix and
pass after it.

**Measured** (PaSh `main`, Ubuntu 24.04 aarch64 VM, 8 cores, width 8, 76 MB generated input):

| Pipeline | `main` | With this fix |
|---|---|---|
| `cat in.txt \| tr a-z A-Z \| grep WORD7 > out.txt` | runs as bash ("Unhandled redirection") | parallelized, same file as bash |
| `tr a-z A-Z < in.txt \| grep WORD7 > out.txt` | runs as bash | parallelized, same file |
| `cat in.txt \| sort -n > out.txt` | runs as bash: 0.78 s (bash 0.68 s) | parallelized: 0.41 s |
| `cat in.txt \| cut -f 2 \| sort \| uniq -c > out.txt` | runs as bash | parallelized, same file |

Full compiler test suite (`evaluation/tests/test_evaluation_scripts.sh`, with the harness of draft 1): with the two new tests and without the fix, 100 of 108 runs
pass and the 8 failures are exactly the new tests (each test runs under bash and dash at widths 2 and 8; PaSh exits 1 on the
compile-success assertion, bash 0); with the fix, 108 of 108 pass. No other test changes.

On a 64-core machine with the paper's inputs this fix, together with the attached-value fix (draft 3), is what lets the COVID
`analytics-mts/1.sh` script parallelize again (18.4 s to 8.4 s) and the NLP loops split every iteration.

## Commit message

```
Recognise file redirections again: shasta gives the fd as ("fixed", n)

Redirection.is_for_stdout() and is_for_stdin() compared stream_id with
1 and 0. libdash delivered the descriptor as an integer; shasta's
FileRedirNode.fd is ("fixed", n) or ("var", name). The comparison was
always false, so every `cmd > file` and `cmd < file` region raised
NotImplementedError in apply_redirections and ran as plain bash.

Read the number out of the pair before the tests; stream_id keeps
shasta's form for to_ast(). Add two pipeline tests with an output and
an input redirection.

Signed-off-by: Tiran Dagan <tiran@tirandagan.com>
```
