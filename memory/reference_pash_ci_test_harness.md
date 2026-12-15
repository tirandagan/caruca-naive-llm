---
name: reference-pash-ci-test-harness
description: 2026-12-15 (task 026) what PaSh's CI compiler tests really check, why they pass on silent fallbacks, and how to run PaSh's suite on a private copy in the pash VM without fooling yourself
metadata:
  type: reference
---

Measured 2026-12-15 on binpash/pash `main` = `42a8b87`, in the Lima VM `pash` (Ubuntu 24.04 aarch64, 8 cores).

**What the compiler tests (`evaluation/tests/test_evaluation_scripts.sh`, run by the Tests workflow and the daily canary) do not see:**
- **No input.** Since PaSh moved into `src/pash` (#783, 2026-01-22) the harness sets `PASH_TOP=$REPO_ROOT/src/pash`, but the 19
  `*_env_test.sh` files and 8 test scripts name inputs as `$PASH_TOP/evaluation/tests/input/…` (gone): 23 of 27 tests read nothing.
  `run_bash_tests.sh` `cd`s into the same kind of missing path.
- **HTML inputs.** `input/setup.sh` fetches `atlas.cs.brown.edu/data/dummy/1M.txt` over http without `-L`; the server answers 301
  with a 376-byte page that `curl -sf` saves with exit 0 (checked from the Mac). `words` too. HTTPS + `-L` gives the real 1 MB
  War and Peace; `words` is 404 at both atlas and Zenodo, so CI falls back to `/usr/share/dict/words` (package `wamerican-insane`).
- **Exit codes ignored.** The harness compares outputs only; a fallback to bash gives the right output.
- **The strict flag is weak.** `--assert_all_regions_parallelizable` counts only `UnparallelizableError`/`ExpansionError`; a
  region that raises `NotImplementedError` (B7) or any other exception (B6's `pipe_append` assert) still exits 0. Only
  `--assert_compiler_success` exits 1 (and PaSh still runs the script, so output stays right).
- **No speed check anywhere**: timings are recorded, never compared; tight-loop uploads without a threshold; `ci-perf.sh` unused.

**Running the suite on a private copy (VM):** `cp -a ~/pash-base ~/pash-X` (clean `42a8b87` with the runtime built), symlink
`python_pkgs` to `~/pash/python_pkgs`, copy changed files in. The `pash` command (`src/pash/cli.py`) **overwrites `PASH_TOP` with its
own install** (`~/pash`), so put a wrapper first on PATH: `~/prtest/bin/pash` = `exec bash "$PASH_TOP/pa.sh" "$@"`. Seed
`input/words` (the VM has no dictionary; copy the Mac's `/usr/share/dict/web2` with `limactl cp`, not an install). Stop runs by PID:
`pkill -f` inside `limactl shell` matches its own shell (exit 255). One suite run of 27 tests takes about 15 minutes on real inputs.

Related: [[feedback_pash_bugs_annotate_first]], [[reference_pash_annotations_runtime]], [[project_pash_suite_comparison]].
