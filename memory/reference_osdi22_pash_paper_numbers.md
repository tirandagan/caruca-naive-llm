---
name: reference_osdi22_pash_paper_numbers
description: 2026-12-01 - the OSDI'22 PaSh-JIT paper's evaluation conditions and headline numbers (64 cores, 16 copies, 14-100 GB inputs, 5.86x average, 33.7x max from loop scripts), its own small-input caveats, and how they compare with this project's 8-vCPU Koala-small runs
metadata:
  type: reference
---

**Source:** Kallas, Mustafa, Bielak, Karnikis, Dang, Greenberg, Vasilakis, *Practically Correct, Just-in-Time Shell
Script Parallelization*, OSDI 2022, https://www.usenix.org/system/files/osdi22-kallas.pdf (read 2026-12-01; 18 pages).
Not on disk in this repo; fetch when needed.

**Headline (abstract, intro, section 7.2):** "speedups up to 33.7× over Bash on a 64-core machine"; across all
benchmarks "an average speedup of 5.86× (vs. 2.9× for PaSh-AOT) and a maximum speedup of 33.7× (vs. 15.38×)".
POSIX suite: 374 of 408 tests pass under PaSh-JIT vs 376 under bash (2 differ).

**Machine (section 7):** 64 physical 2.1 GHz Intel Xeon E5-2683 cores, 512 GB RAM, Debian 4.9, GNU coreutils 8.30,
bash 4.4.20. Width: the artifact's `run.par.sh` hard-codes 16 (the paper's text gives no width).

**Inputs (Table 1):** Classics 14 GB (10 scripts), Unix50 21 GB (36), COVID-mts 3.4 GB (4), NLP 1,060 books (21),
AvgTemp 36.2 GB (1), WebIndex 1,000 files (1), MediaConv 2.2+2.2 GB (2), ProgInf 2,330 libraries (1), LogAnalysis
10-20 GB (2), Genomics 100 GB (1), AurPkg 150 packages (1), FileEnc 20 GB (2). Rows 2-13 = the performance suite
(82 scripts).

**Where the big bars are (Fig. 6, Fig. 7):** the 20-33x bars are MediaConv2, LogAnalysis1/2, AurPkg, FileEnc1
(rows 8-13, for-loops over files); they come from dependency untangling (running loop iterations concurrently):
over rows 5, 6, 8-13 PaSh-JIT gives 8.17x with it and 0.55x without (section 7.3). Box plots for rows 2-5 read
roughly: Classics median ~6-7x, Unix50 ~3-4x, COVID-mts ~12-15x, NLP ~5x (figure reading, no table in the paper).
Commutativity-aware runs (rows 2-4, 6, 7): average 4.52x, max 14.68x.

**The paper's own small-input caveats:** "Inputs that are smaller than c_split's block size lead to a single block
and thus sequential execution" (section 6.2; block = 1 MB, `--r_split_batch_size` default 1,000,000 in current
PaSh). "PaSh-JIT decelerates 14 scripts" with "short sequential running times (8ms-10s)" or tight loops; Unix50's
`20.sh`: 8 ms under bash, 1.3 s under PaSh-JIT; NLP `no-vowel.sh` 0.24x (section 7.2). JIT engine overhead "about
47ms per JIT invocation" (section 7.3). The POSIX suite's 713 compiled regions of 3,304 gave no speedup because the
tests hold "very little computation".

**Against this project's suite runs (2026-11-24 to 27):** 8 vCPU Lima VM, width 8, Koala `--small` inputs
(one-liners 10-30 MB, Unix50 30 MB, COVID 3.6 GB); raw PaSh/bash 1.65-1.92 (slower) at the small size; the only
like-for-like group (COVID) gives 1.4-2x here. The loop scripts behind the paper's 20-33x are not in the 86. See
`naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/jit_check/jit_check.md` section 5 and
[[project_pash_suite_comparison]].

**The paper's exact per-script measurements (found 2026-12-08):** the artifact branch `osdi22-ae` ships them in
`evaluation/osdi22-eval/logs/data_final.csv` (bash in seconds; PaSh modes as speedups; `run.tmp` has the raw seconds).
PaSh-JIT: Classics nfa-regex 10.85x (bash 43.5 s), sort 4.91x, top-n 4.46x, wf 6.43x, spell 5.13x, diff 2.71x, bi-grams
6.39x, set-diff 5.24x, sort-sort 2.89x, shortest-scripts 1.62x; COVID-mts 1-4: 9.51x, 8.47x, 8.23x, 3.90x (bash 83.5,
83.9, 100.3, 25.6 s); AvgTemp 3.46x (bash 1,217 s); WebIndex 3.43x; NLP 0.26x to 6.03x; for-loops with dependency
untangling: MediaConv2 22.98x, LogAnalysis1 6.25x, FileEnc1 4.25x, AurPkg 3.53x, Genomics 5.56x. **This corrects the
figure reading above: COVID's median is 8 to 9.5x, not 12 to 15x.** Copy in
`naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/rung3/paper_data_final.csv`; `compare_paper.py` reads it.
Inputs per Classics script (`run.par.sh`): nfa-regex 100M.txt; top-n, spell, bi-grams, sort-sort 1G.txt; sort, wf, diff,
set-diff 3G.txt; shortest-scripts all_cmdsx100.txt. COVID `in_small.csv` = 3,589,542,298 bytes = Table 1's 3.4 GB.

