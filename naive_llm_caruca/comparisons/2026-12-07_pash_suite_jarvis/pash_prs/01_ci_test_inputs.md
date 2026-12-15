<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm analysis document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Draft 1: make the compiler tests read real input and notice a fallback to bash

- **Repository:** binpash/pash, base `main` (`42a8b87`)
- **Branch:** `ci-test-inputs` (worktree `~/dev/stevens/pash-ci`), not committed, not pushed
- **Files (30):** the 19 `evaluation/tests/*_env_test.sh` files and 8 test scripts with a stale input path;
  `evaluation/tests/input/setup.sh`; `evaluation/tests/test_evaluation_scripts.sh`;
  `evaluation/tests/interface_tests/run_bash_tests.sh`

## Title

Compiler tests: read the real inputs again and fail when PaSh falls back to bash

## Description (as it would be posted)

This answers the question whether CI checks that PaSh still parallelizes and speeds up simple scripts. Today it cannot, for
three independent reasons, each reproduced on `main`:

1. **The tests read no input.** Since PaSh moved into `src/pash` (#783), the harness sets `PASH_TOP` to `src/pash`, but every
   env file and eight test scripts still name their input as `$PASH_TOP/evaluation/tests/input/…`, a path that no longer
   exists. Bash and PaSh both print `cat: …: No such file or directory`, produce nothing, and the empty outputs compare equal.
   On `main`, 23 of the 27 compiler tests produce 0 bytes under bash and one more produces 2 bytes. The bash interface runner `cd`s into the same kind of
   missing path.
2. **The inputs that are downloaded are HTML.** `setup.sh` fetches `atlas.cs.brown.edu/data/dummy/1M.txt` over `http`, which now
   answers `301 Moved Permanently` with a 376-byte HTML page; `curl -sf` saves it with exit code 0. `10M.txt` is ten copies of that
   page, and `words` (hence `sorted_words`, the spell tests' dictionary) is the same page. The Zenodo fallback has the same
   problem without `-L` and has no `words` file.
3. **A fallback to bash cannot fail a test.** The harness compares outputs only and ignores PaSh's exit code. A region that
   PaSh cannot compile runs as bash with the right output. The pipeline tests pass `--assert_all_regions_parallelizable`, but that
   flag only counts regions that raise `UnparallelizableError`; a region that fails with `NotImplementedError` or any other
   exception (the redirect fault, the attached-value fault) is not counted, and only `--assert_compiler_success` exits 1. Either
   way the harness discards the exit code.

**Changes.**

- Inputs are named `$PASH_TOP/../../evaluation/tests/input/…` (works under bash, under PaSh, and outside the harness).
- `setup.sh` fetches over `https` with `-L`, and removes and refetches any input that is an HTML page.
- The harness records bash's exit code and marks a test as failed when PaSh's differs; the pipeline tests also pass
  `--assert_compiler_success`.
- `run_bash_tests.sh` changes into the right folder.

**What it finds on `main`.** With these changes `main` passes 100 of 100 runs (27 tests, under bash and dash where both apply, widths 2 and 8), now
on real inputs: every test's bash output is non-empty (from 279 bytes to 31 MB), where on `main` as it is 23 of the 27 produce 0
bytes. So this pull request does not turn CI red by itself. It does make the tests able to fail: the redirect tests of draft 2
fail on `main` under it (8 of 8 runs) and pass with the fix. Run in an Ubuntu 24.04 aarch64 VM with 8 cores; the dictionary was
supplied from a local word list, since the VM lacks the `wamerican-insane` package the CI installs.

One quirk left as it is: `wf.sh` prints a single line, because `tr -cs A-Za-z'\n'` lacks a space and `sed ${1}q` gets an empty
`$1`; bash and PaSh agree.

**Not changed:** the timing columns the harness already records (a speed check is a separate pull request, draft 4).

## Commit message

```
Compiler tests: read the real inputs and fail when PaSh falls back

Since PaSh moved into src/pash, the env files and several test scripts
named their input under $PASH_TOP/evaluation, which no longer exists:
bash and PaSh both read nothing and the empty outputs compared equal.
setup.sh saved a 301 HTML page as the input (http without -L). And the
harness ignored PaSh's exit code, so a region that failed to compile
and ran as bash passed.

Name inputs relative to the repository, fetch over https with -L and
reject HTML, compare PaSh's exit code with bash's, and add
--assert_compiler_success to the pipeline tests.

Signed-off-by: Tiran Dagan <tiran@tirandagan.com>
```
