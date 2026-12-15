<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm analysis document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Draft 4: a speedup smoke test in CI (Michael's question)

- **Repository:** binpash/pash, base `main` (`42a8b87`); needs draft 1's `setup.sh` fix (real inputs)
- **Branch:** `ci-speedup-smoke` (worktree `~/dev/stevens/pash-speedup`), not committed, not pushed
- **Files:** `evaluation/tests/check_speedup.sh` (new, about 75 lines); `.github/workflows/tests.yaml` (one step)

## Title

CI: check that a few simple pipelines still run faster under PaSh than under bash

## Description (as it would be posted)

No CI job checks speed today. The compiler tests compare outputs, and a region that falls back to bash still gives the right
output; the harness records bash and PaSh times but never compares them; the tight-loop workflow uploads its timings without a
threshold; `scripts/ci/ci-perf.sh` is called by no workflow. A change that stops PaSh from parallelizing can therefore pass
every check, which is what happened with the redirect and attached-value faults.

`evaluation/tests/check_speedup.sh` runs two pipelines from PaSh's own benchmarks, chosen because their work per byte is
heavy enough to pay for PaSh's start-up on a small machine:

- `nfa-regex`: `tr A-Z a-z | grep '\(.\).*\1\(.\).*\2\(.\).*\3\(.\).*\4'` on 5 MB of the tests' text;
- `word-frequencies`: `tr -cs A-Za-z '\n' | tr A-Z a-z | sort | uniq -c | sort -rn` on 200 MB (the tests' 10 MB text repeated).

For each, it takes the median of 3 runs under bash and under PaSh, requires the same output, runs PaSh with
`--assert_compiler_success --assert_all_regions_parallelizable`, and requires a speedup of at least 1.3 (`MIN_SPEEDUP`). Width
is the number of cores, at most 8 (`WIDTH`). It takes about 2 minutes on 4 cores.

**Measured** (Ubuntu 24.04 aarch64 VM; 4 cores enforced with `taskset`, like a GitHub runner's 4 vCPU):

| Setting | nfa-regex | word-frequencies | Exit |
|---|---|---|---|
| 4 cores, width 4 (three separate runs) | 2.12x, 2.13x, 2.13x | 2.21x, 2.18x, 2.00x | 0 |
| width 1, no parallelism (the check must fail) | 0.97x | 1.04x | 1 |
| 8 cores, width 8 | 5.38x | 2.83x | 0 |

Two cases tried and dropped as too light to show a gain on 4 cores: `sort` on the repeated text (1.2x; GNU sort is fast on
duplicates) and a plain `grep -i` (1.0x, 0.4 s in all).

**Open question for the maintainers:** whether the step should block merging from the start or report only
(`continue-on-error: true`) until it has been seen on GitHub's runners. The margin measured here (about 2.1x against 1.3) suggests
blocking is safe, but shared runners are noisier than a quiet VM.

## Commit message

```
CI: speedup smoke test on two simple pipelines

The compiler tests compare outputs only, so a change that makes PaSh
fall back to bash passes them. Run two pipelines from the benchmarks
(an NFA regex grep and word frequencies) under bash and PaSh, require
the same output, no compilation failure, and a median speedup of at
least 1.3, and run it as a step of the Tests workflow.

Signed-off-by: Tiran Dagan <tiran@tirandagan.com>
```
