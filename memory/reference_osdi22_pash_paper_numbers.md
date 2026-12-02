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
