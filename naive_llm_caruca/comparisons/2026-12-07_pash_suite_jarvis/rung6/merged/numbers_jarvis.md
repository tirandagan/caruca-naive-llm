# Numbers for the PaSh-suite report

Written by `count_report.py` from `rung6/merged`. Every rate is "a of b". Do not edit by hand; re-run the script.

- Scripts run: 55. Scripts whose plain-bash output is the same in every bash run (**N**): 55.
- Distinct parts sent to PaSh (**P**): 63. Command uses inside those parts (**U**): 343.
- Command uses that ran outside every part sent to PaSh (not in U): PaSh's own files 33, Naive LLM, sed file v2 33, Caruca's files, PaSh grammar (all converted commands) 33.

## Table 1: What PaSh did with each source's files

| Source | Output same as bash | Scripts with any part run in parallel | Parts run in parallel | Command uses split | Faster than bash |
|---|---|---:|---:|---:|---:|
| PaSh's own files (reference) | 55 of 55 | 46 of 55 | 47 of 63 | 147 of 343 | 34 of 55 (median speed-up 2.05x) |
| Naive LLM, sed file v2 | 55 of 55 | 49 of 55 | 50 of 63 | 227 of 343 | 22 of 55 (median speed-up 0.91x) |
| Caruca's files, PaSh grammar (all converted commands) | 46 of 55 — **wrong: oneliners/spell, unixfun/23, unixfun/26, unixfun/28, unixfun/29, unixfun/30, unixfun/31, unixfun/32, unixfun/33** | 33 of 55 | 33 of 63 | 134 of 343 | 11 of 55 (median speed-up 0.98x) |

## Table 2: Commands a source brings its own files for, and what PaSh did with them

| Source | Uses with the source's own files | … split with them | … the same uses split with PaSh's own files | Uses with PaSh's own files filled in | … result same as with PaSh's own | Uses with no files from anyone |
|---|---:|---:|---:|---:|---:|---:|
| Naive LLM, sed file v2 | 334 of 343 | 227 of 334 | 147 of 334 | 1 of 343 | 1 of 1 | 8 of 343 |
| Caruca's files, PaSh grammar (all converted commands) | 334 of 343 | 134 of 334 | 147 of 334 | 1 of 343 | 1 of 1 | 8 of 343 |


## Chart A data: the scripts' parts, compared with PaSh's own files

Reference, PaSh's own files: run in parallel 47 of 63; not 16 of 63.

| Source | Run in parallel with both | Only with this source | With neither | Only with PaSh's own files |
|---|---:|---:|---:|---:|
| Naive LLM, sed file v2 | 47 of 63 | 3 of 63 | 13 of 63 | 0 of 63 |
| Caruca's files, PaSh grammar (all converted commands) | 32 of 63 | 1 of 63 | 15 of 63 | 15 of 63 |

## Table 3: Every command where a source changed what PaSh did

| Command | Uses in the suite | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) | Output |
|---|---:|---:|---:|---:|---|
| `cat` | 56 | split 0 of 56 | **split 51 of 56** | **split 35 of 56** | Caruca's files, PaSh grammar (all converted commands): wrong in 9 scripts |
| `cut` | 52 | split 42 of 52 | **split 46 of 52** | **split 25 of 52** | Caruca's files, PaSh grammar (all converted commands): wrong in 4 scripts |
| `tr` | 50 | split 34 of 50 | **split 45 of 50** | **split 28 of 50** | Caruca's files, PaSh grammar (all converted commands): wrong in 7 scripts |
| `sort` | 42 | split 32 of 42 | **split 38 of 42** | **split 0 of 42** | Caruca's files, PaSh grammar (all converted commands): wrong in 1 scripts |
| `grep` | 39 | split 31 of 39 | **split 32 of 39** | **split 24 of 39** | Caruca's files, PaSh grammar (all converted commands): wrong in 7 scripts |
| `sed` | 29 | split 7 of 29 | **split 8 of 29** | **split 19 of 29** | Caruca's files, PaSh grammar (all converted commands): wrong in 8 scripts |
| `uniq` | 16 | split 0 of 16 | **split 0 of 16** | **split 2 of 16** | Caruca's files, PaSh grammar (all converted commands): wrong in 1 scripts |
| `awk` | 12 | split 0 of 12 | **split 7 of 12** | **split 0 of 12** | all same as bash |
| `head` | 8 | split 0 of 8 | **split 0 of 8** | **split 0 of 8** | all same as bash |
| `tail` | 3 | split 0 of 3 | split 0 of 3 | **split 0 of 3** | all same as bash |
| `fmt` | 2 | split 0 of 2 | **split 0 of 2** | **split 0 of 2** | all same as bash |
| `col` | 1 | split 1 of 1 | **split 0 of 1** | split 1 of 1 | Caruca's files, PaSh grammar (all converted commands): wrong in 1 scripts |

The other 18 commands: every source gave the same result as PaSh's own files (wc, comm, join, rm, mkdir, mkfifo, ., bigrams_aux, diff, export, find, mawk, printf, pure_func, python3, read, seq, xargs). Bold = differs from PaSh's own.

## Chart B data: time against PaSh's own files

Noise (PaSh's own files, second copy against the first copy): largest difference 5.5% over 55 scripts.

| Source | Script | Median s, PaSh's own files | Median s, this source | Output same as bash | Split choices differ |
|---|---|---:|---:|---|---|
| Naive LLM, sed file v2 | analytics/nginx | 49.23 | 49.45 | yes | no |
| Naive LLM, sed file v2 | analytics/ray-tracing | 38.71 | 45.41 | yes | yes |
| Naive LLM, sed file v2 | covid/1 | 12.12 | 22.77 | yes | yes |
| Naive LLM, sed file v2 | covid/2 | 12.44 | 23.03 | yes | yes |
| Naive LLM, sed file v2 | covid/3 | 12.93 | 23.88 | yes | yes |
| Naive LLM, sed file v2 | covid/4 | 6.67 | 22.49 | yes | yes |
| Naive LLM, sed file v2 | covid/5 | 32.19 | 24.54 | yes | yes |
| Naive LLM, sed file v2 | oneliners/bi-grams | 239.59 | 238.10 | yes | no |
| Naive LLM, sed file v2 | oneliners/comm | 6.11 | 6.14 | yes | no |
| Naive LLM, sed file v2 | oneliners/diff | 15.18 | 21.39 | yes | yes |
| Naive LLM, sed file v2 | oneliners/nfa-regex | 127.74 | 127.80 | yes | yes |
| Naive LLM, sed file v2 | oneliners/opt-parallel | 0.30 | 0.34 | yes | no |
| Naive LLM, sed file v2 | oneliners/set-diff | 8.25 | 14.62 | yes | yes |
| Naive LLM, sed file v2 | oneliners/sort | 9.06 | 15.52 | yes | yes |
| Naive LLM, sed file v2 | oneliners/sort-sort | 16.77 | 22.70 | yes | yes |
| Naive LLM, sed file v2 | oneliners/spell | 32.38 | 239.43 | yes | yes |
| Naive LLM, sed file v2 | oneliners/top-n | 25.69 | 36.07 | yes | yes |
| Naive LLM, sed file v2 | oneliners/uniq-ips | 4.37 | 5.86 | yes | yes |
| Naive LLM, sed file v2 | oneliners/wf | 25.88 | 35.83 | yes | yes |
| Naive LLM, sed file v2 | unixfun/1 | 3.62 | 9.92 | yes | yes |
| Naive LLM, sed file v2 | unixfun/10 | 11.14 | 15.60 | yes | yes |
| Naive LLM, sed file v2 | unixfun/11 | 11.58 | 16.06 | yes | yes |
| Naive LLM, sed file v2 | unixfun/12 | 12.34 | 21.51 | yes | yes |
| Naive LLM, sed file v2 | unixfun/13 | 3.96 | 10.38 | yes | yes |
| Naive LLM, sed file v2 | unixfun/14 | 62.80 | 25.84 | yes | yes |
| Naive LLM, sed file v2 | unixfun/15 | 3.75 | 10.21 | yes | yes |
| Naive LLM, sed file v2 | unixfun/16 | 7.75 | 14.17 | yes | yes |
| Naive LLM, sed file v2 | unixfun/17 | 7.64 | 14.11 | yes | yes |
| Naive LLM, sed file v2 | unixfun/18 | 3.69 | 12.78 | yes | yes |
| Naive LLM, sed file v2 | unixfun/19 | 3.71 | 9.93 | yes | yes |
| Naive LLM, sed file v2 | unixfun/2 | 12.23 | 18.72 | yes | yes |
| Naive LLM, sed file v2 | unixfun/20 | 0.60 | 0.62 | yes | yes |
| Naive LLM, sed file v2 | unixfun/21 | 64.86 | 73.94 | yes | yes |
| Naive LLM, sed file v2 | unixfun/23 | 4.71 | 36.78 | yes | yes |
| Naive LLM, sed file v2 | unixfun/24 | 3.49 | 16.10 | yes | yes |
| Naive LLM, sed file v2 | unixfun/25 | 3.55 | 17.64 | yes | yes |
| Naive LLM, sed file v2 | unixfun/26 | 12.81 | 32.44 | yes | yes |
| Naive LLM, sed file v2 | unixfun/28 | 11.54 | 40.64 | yes | yes |
| Naive LLM, sed file v2 | unixfun/29 | 9.70 | 17.30 | yes | yes |
| Naive LLM, sed file v2 | unixfun/3 | 0.48 | 0.64 | yes | yes |
| Naive LLM, sed file v2 | unixfun/30 | 16.08 | 39.14 | yes | yes |
| Naive LLM, sed file v2 | unixfun/31 | 16.09 | 39.08 | yes | yes |
| Naive LLM, sed file v2 | unixfun/32 | 6.24 | 10.53 | yes | yes |
| Naive LLM, sed file v2 | unixfun/33 | 6.23 | 10.51 | yes | yes |
| Naive LLM, sed file v2 | unixfun/34 | 0.30 | 1.13 | yes | yes |
| Naive LLM, sed file v2 | unixfun/35 | 3.55 | 9.96 | yes | yes |
| Naive LLM, sed file v2 | unixfun/36 | 11.74 | 11.22 | yes | yes |
| Naive LLM, sed file v2 | unixfun/4 | 11.44 | 17.97 | yes | yes |
| Naive LLM, sed file v2 | unixfun/5 | 3.62 | 10.09 | yes | yes |
| Naive LLM, sed file v2 | unixfun/6 | 3.99 | 19.77 | yes | yes |
| Naive LLM, sed file v2 | unixfun/7 | 4.07 | 13.29 | yes | yes |
| Naive LLM, sed file v2 | unixfun/8 | 4.33 | 13.25 | yes | yes |
| Naive LLM, sed file v2 | unixfun/9 | 4.28 | 13.65 | yes | yes |
| Naive LLM, sed file v2 | weather/temp-analytics | 469.86 | 1440.03 | yes | no |
| Naive LLM, sed file v2 | weather/tuft-weather | 16.54 | 16.55 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | analytics/nginx | 49.23 | 48.69 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | analytics/ray-tracing | 38.71 | 39.47 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/1 | 12.12 | 28.20 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/2 | 12.44 | 28.35 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/3 | 12.93 | 40.89 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/4 | 6.67 | 33.09 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/5 | 32.19 | 32.19 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/bi-grams | 239.59 | 236.56 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/comm | 6.11 | 6.15 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/diff | 15.18 | 28.12 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/nfa-regex | 127.74 | 127.76 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/opt-parallel | 0.30 | 0.30 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/set-diff | 8.25 | 34.97 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/sort | 9.06 | 27.76 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/sort-sort | 16.77 | 41.92 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/spell | 32.38 | 166.38 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/top-n | 25.69 | 189.19 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/uniq-ips | 4.37 | 20.26 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/wf | 25.88 | 189.08 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/1 | 3.62 | 9.91 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/10 | 11.14 | 11.37 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/11 | 11.58 | 13.44 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/12 | 12.34 | 55.37 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/13 | 3.96 | 10.35 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/14 | 62.80 | 143.86 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/15 | 3.75 | 10.17 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/16 | 7.75 | 39.14 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/17 | 7.64 | 37.60 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/18 | 3.69 | 10.17 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/19 | 3.71 | 9.80 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/2 | 12.23 | 54.52 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/20 | 0.60 | 0.58 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/21 | 64.86 | 214.94 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/23 | 4.71 | 11.09 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/24 | 3.49 | 10.01 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/25 | 3.55 | 10.07 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/26 | 12.81 | 10.85 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/28 | 11.54 | 11.44 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/29 | 9.70 | 10.88 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/3 | 0.48 | 0.61 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/30 | 16.08 | 11.46 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/31 | 16.09 | 11.62 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/32 | 6.24 | 10.36 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/33 | 6.23 | 10.36 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/34 | 0.30 | 0.86 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/35 | 3.55 | 9.93 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/36 | 11.74 | 11.76 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/4 | 11.44 | 58.45 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/5 | 3.62 | 10.05 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/6 | 3.99 | 10.41 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/7 | 4.07 | 10.59 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/8 | 4.33 | 10.76 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/9 | 4.28 | 10.80 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | weather/temp-analytics | 469.86 | 1419.95 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | weather/tuft-weather | 16.54 | 16.50 | yes | no |

## Chart C data: which of the suite's commands each source has files for

- PaSh's own files: 19 of 31 commands (cat, cut, tr, grep, sort, sed, uniq, awk, head, wc, rm, comm, tail, mkfifo, tee, col, diff, seq, xargs)
- Naive LLM, sed file v2: 23 of 31 commands (cat, cut, tr, grep, sort, sed, uniq, awk, head, wc, rm, comm, tail, mkfifo, fmt, mkdir, mktemp, tee, col, diff, join, seq, xargs)
- Caruca's files (both grammars): 24 of 31 commands (cat, cut, tr, grep, sort, sed, uniq, awk, head, wc, rm, comm, tail, mkfifo, fmt, mktemp, tee, col, diff, find, join, paste, seq, xargs)
- Files from nobody: 6 of 31 (    }, basename, bigrams_aux, git, mawk, python3)
- Scripts using each command (of 55): cat 51, cut 34, tr 29, grep 26, sort 25, sed 19, uniq 17, awk 10, head 9, wc 6, rm 5, comm 4, tail 4, mkfifo 3, fmt 2, mkdir 2, mktemp 2, tee 2,     } 1, basename 1, bigrams_aux 1, col 1, diff 1, find 1, git 1, join 1, mawk 1, paste 1, python3 1, seq 1, xargs 1

## Table 4: Next to the Caruca paper's PaSh check

Agreement with PaSh's own files on the suite's own command lines (each distinct command line for which the source has its own files and PaSh's own files exist):

| Source | Command lines | Same inputs and outputs | Same split decision | Commands with every line agreeing | Lines where PaSh's own files give no split answer (left out) | Of the disagreements: PaSh's own split only with a special merge step, source says no split | Lines where the source's files raised an error |
|---|---:|---:|---:|---:|---:|---:|---:|
| Naive LLM, sed file v2 | 151 | 143 of 145 | 85 of 89 | 3 of 8 | 62 | 0 | 1 |
| Caruca's files, PaSh grammar (all converted commands) | 151 | 125 of 145 | 65 of 89 | 1 of 8 | 62 | 6 | 0 |

| What was checked | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) |
|---|---:|---:|---:|
| Suite output identical with the files swapped in | 55 of 55 | 55 of 55 | 46 of 55 |
| Parts PaSh ran in parallel | 47 of 63 | 50 of 63 | 33 of 63 |
| Median speed-up against bash | 2.05x | 0.91x | 0.98x |

## Appendix A1: the scripts

| 2022 set | Koala group | Script | Path in Koala | Stands for | How close | Run here | Input bytes |
|---|---|---|---|---|---|---|---:|
| Classics | oneliners | nfa-regex | `~/koala/oneliners/scripts/nfa-regex.sh` | `~/pash/evaluation/benchmarks/oneliners/nfa-regex.sh` | same | yes | 1027006000 |
| Classics | oneliners | sort | `~/koala/oneliners/scripts/sort.sh` | `~/pash/evaluation/benchmarks/oneliners/sort.sh` | same | yes | 3081018000 |
| Classics | oneliners | top-n | `~/koala/oneliners/scripts/top-n.sh` | `~/pash/evaluation/benchmarks/oneliners/top-n.sh` | light edit: same pipeline with a stage added or swapped | yes | 3081018000 |
| Classics | oneliners | wf | `~/koala/oneliners/scripts/wf.sh` | `~/pash/evaluation/benchmarks/oneliners/wf.sh` | light edit: same pipeline with a stage added or swapped | yes | 3081018000 |
| Classics | oneliners | spell | `~/koala/oneliners/scripts/spell.sh` | `~/pash/evaluation/benchmarks/oneliners/spell.sh` | light edit: same pipeline with a stage added or swapped | yes | 3081018000 |
| Classics | oneliners | diff | `~/koala/oneliners/scripts/diff.sh` | `~/pash/evaluation/benchmarks/oneliners/diff.sh` | same commands; input wiring or option spelling changed | yes | 3081018000 |
| Classics | oneliners | bi-grams | `~/koala/oneliners/scripts/bi-grams.sh` | `~/pash/evaluation/benchmarks/oneliners/bi-grams.sh` | light edit: same pipeline with a stage added or swapped | yes | 3081018000 |
| Classics | oneliners | set-diff | `~/koala/oneliners/scripts/set-diff.sh` | `~/pash/evaluation/benchmarks/oneliners/set-diff.sh` | same commands; input wiring or option spelling changed | yes | 3081018000 |
| Classics | oneliners | sort-sort | `~/koala/oneliners/scripts/sort-sort.sh` | `~/pash/evaluation/benchmarks/oneliners/sort-sort.sh` | same | yes | 3081018000 |
| – | oneliners | uniq-ips | `~/koala/oneliners/scripts/uniq-ips.sh` | – | new in Koala (no published original) | yes | 709652329 |
| – | oneliners | comm | `~/koala/oneliners/scripts/comm.sh` | – | new in Koala (no published original) | yes | 0 |
| – | oneliners | opt-parallel | `~/koala/oneliners/scripts/opt-parallel.sh` | – | new in Koala (no published original) | yes | 8537939092 |
| Unix50 | unixfun | 1 | `~/koala/unixfun/scripts/1.sh` | `~/pash/evaluation/benchmarks/unix50/1.sh` | same | yes | – |
| Unix50 | unixfun | 2 | `~/koala/unixfun/scripts/2.sh` | `~/pash/evaluation/benchmarks/unix50/2.sh` | same | yes | – |
| Unix50 | unixfun | 3 | `~/koala/unixfun/scripts/3.sh` | `~/pash/evaluation/benchmarks/unix50/3.sh` | same | yes | – |
| Unix50 | unixfun | 4 | `~/koala/unixfun/scripts/4.sh` | `~/pash/evaluation/benchmarks/unix50/4.sh` | same | yes | – |
| Unix50 | unixfun | 5 | `~/koala/unixfun/scripts/5.sh` | `~/pash/evaluation/benchmarks/unix50/5.sh` | same | yes | – |
| Unix50 | unixfun | 6 | `~/koala/unixfun/scripts/6.sh` | `~/pash/evaluation/benchmarks/unix50/6.sh` | same | yes | – |
| Unix50 | unixfun | 7 | `~/koala/unixfun/scripts/7.sh` | `~/pash/evaluation/benchmarks/unix50/7.sh` | same | yes | – |
| Unix50 | unixfun | 8 | `~/koala/unixfun/scripts/8.sh` | `~/pash/evaluation/benchmarks/unix50/8.sh` | same | yes | – |
| Unix50 | unixfun | 9 | `~/koala/unixfun/scripts/9.sh` | `~/pash/evaluation/benchmarks/unix50/9.sh` | same | yes | – |
| Unix50 | unixfun | 10 | `~/koala/unixfun/scripts/10.sh` | `~/pash/evaluation/benchmarks/unix50/10.sh` | same | yes | – |
| Unix50 | unixfun | 11 | `~/koala/unixfun/scripts/11.sh` | `~/pash/evaluation/benchmarks/unix50/11.sh` | same | yes | – |
| Unix50 | unixfun | 12 | `~/koala/unixfun/scripts/12.sh` | `~/pash/evaluation/benchmarks/unix50/12.sh` | same | yes | – |
| Unix50 | unixfun | 13 | `~/koala/unixfun/scripts/13.sh` | `~/pash/evaluation/benchmarks/unix50/13.sh` | same | yes | – |
| Unix50 | unixfun | 14 | `~/koala/unixfun/scripts/14.sh` | `~/pash/evaluation/benchmarks/unix50/14.sh` | same | yes | – |
| Unix50 | unixfun | 15 | `~/koala/unixfun/scripts/15.sh` | `~/pash/evaluation/benchmarks/unix50/15.sh` | same | yes | – |
| Unix50 | unixfun | 16 | `~/koala/unixfun/scripts/16.sh` | `~/pash/evaluation/benchmarks/unix50/16.sh` | same | yes | – |
| Unix50 | unixfun | 17 | `~/koala/unixfun/scripts/17.sh` | `~/pash/evaluation/benchmarks/unix50/17.sh` | same | yes | – |
| Unix50 | unixfun | 18 | `~/koala/unixfun/scripts/18.sh` | `~/pash/evaluation/benchmarks/unix50/18.sh` | same | yes | – |
| Unix50 | unixfun | 19 | `~/koala/unixfun/scripts/19.sh` | `~/pash/evaluation/benchmarks/unix50/19.sh` | same | yes | – |
| Unix50 | unixfun | 20 | `~/koala/unixfun/scripts/20.sh` | `~/pash/evaluation/benchmarks/unix50/20.sh` | same | yes | – |
| Unix50 | unixfun | 21 | `~/koala/unixfun/scripts/21.sh` | `~/pash/evaluation/benchmarks/unix50/21.sh` | same | yes | – |
| Unix50 | unixfun | 23 | `~/koala/unixfun/scripts/23.sh` | `~/pash/evaluation/benchmarks/unix50/23.sh` | same | yes | – |
| Unix50 | unixfun | 24 | `~/koala/unixfun/scripts/24.sh` | `~/pash/evaluation/benchmarks/unix50/24.sh` | same | yes | – |
| Unix50 | unixfun | 25 | `~/koala/unixfun/scripts/25.sh` | `~/pash/evaluation/benchmarks/unix50/25.sh` | same | yes | – |
| Unix50 | unixfun | 26 | `~/koala/unixfun/scripts/26.sh` | `~/pash/evaluation/benchmarks/unix50/26.sh` | same | yes | – |
| Unix50 | unixfun | 28 | `~/koala/unixfun/scripts/28.sh` | `~/pash/evaluation/benchmarks/unix50/28.sh` | same | yes | – |
| Unix50 | unixfun | 29 | `~/koala/unixfun/scripts/29.sh` | `~/pash/evaluation/benchmarks/unix50/29.sh` | same | yes | – |
| Unix50 | unixfun | 30 | `~/koala/unixfun/scripts/30.sh` | `~/pash/evaluation/benchmarks/unix50/30.sh` | same | yes | – |
| Unix50 | unixfun | 31 | `~/koala/unixfun/scripts/31.sh` | `~/pash/evaluation/benchmarks/unix50/31.sh` | same | yes | – |
| Unix50 | unixfun | 32 | `~/koala/unixfun/scripts/32.sh` | `~/pash/evaluation/benchmarks/unix50/32.sh` | same | yes | – |
| Unix50 | unixfun | 33 | `~/koala/unixfun/scripts/33.sh` | `~/pash/evaluation/benchmarks/unix50/33.sh` | same | yes | – |
| Unix50 | unixfun | 34 | `~/koala/unixfun/scripts/34.sh` | `~/pash/evaluation/benchmarks/unix50/34.sh` | same | yes | – |
| Unix50 | unixfun | 35 | `~/koala/unixfun/scripts/35.sh` | `~/pash/evaluation/benchmarks/unix50/35.sh` | same | yes | – |
| Unix50 | unixfun | 36 | `~/koala/unixfun/scripts/36.sh` | `~/pash/evaluation/benchmarks/unix50/36.sh` | same | yes | – |
| COVID-mts | covid | 1 | `~/koala/covid/scripts/1.sh` | `~/pash/evaluation/benchmarks/analytics-mts/1.sh` | same commands; input wiring or option spelling changed | yes | 5456385063 |
| COVID-mts | covid | 2 | `~/koala/covid/scripts/2.sh` | `~/pash/evaluation/benchmarks/analytics-mts/2.sh` | same commands; input wiring or option spelling changed | yes | 5456385063 |
| COVID-mts | covid | 3 | `~/koala/covid/scripts/3.sh` | `~/pash/evaluation/benchmarks/analytics-mts/3.sh` | same commands; input wiring or option spelling changed | yes | 5456385063 |
| COVID-mts | covid | 4 | `~/koala/covid/scripts/4.sh` | `~/pash/evaluation/benchmarks/analytics-mts/4.sh` | same commands; input wiring or option spelling changed | yes | 5456385063 |
| COVID-mts | covid | 5 | `~/koala/covid/scripts/5.sh` | `~/pash/evaluation/benchmarks/analytics-mts/5.sh` | same commands; input wiring or option spelling changed | yes | 5456385063 |
| NLP | nlp | syllable_words_1 | `~/koala/nlp/scripts/syllable_words_1.sh` | `~/pash/evaluation/benchmarks/nlp/6_4.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | syllable_words_2 | `~/koala/nlp/scripts/syllable_words_2.sh` | `~/pash/evaluation/benchmarks/nlp/6_5.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | letter_words | `~/koala/nlp/scripts/letter_words.sh` | `~/pash/evaluation/benchmarks/nlp/6_2.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | bigrams_appear_twice | `~/koala/nlp/scripts/bigrams_appear_twice.sh` | `~/pash/evaluation/benchmarks/nlp/8.2_2.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | bigrams | `~/koala/nlp/scripts/bigrams.sh` | `~/pash/evaluation/benchmarks/nlp/4_3.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | compare_exodus_genesis | `~/koala/nlp/scripts/compare_exodus_genesis.sh` | `~/pash/evaluation/benchmarks/nlp/8.3_3.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | count_consonant_seq | `~/koala/nlp/scripts/count_consonant_seq.sh` | `~/pash/evaluation/benchmarks/nlp/7_2.sh` | same commands; input wiring or option spelling changed | no | – |
| NLP | nlp | count_morphs | `~/koala/nlp/scripts/count_morphs.sh` | `~/pash/evaluation/benchmarks/nlp/7_1.sh` | same commands; input wiring or option spelling changed | no | – |
| NLP | nlp | count_trigrams | `~/koala/nlp/scripts/count_trigrams.sh` | `~/pash/evaluation/benchmarks/nlp/4_3b.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | count_vowel_seq | `~/koala/nlp/scripts/count_vowel_seq.sh` | `~/pash/evaluation/benchmarks/nlp/2_2.sh` | same commands; input wiring or option spelling changed | no | – |
| NLP | nlp | count_words | `~/koala/nlp/scripts/count_words.sh` | `~/pash/evaluation/benchmarks/nlp/1_1.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | find_anagrams | `~/koala/nlp/scripts/find_anagrams.sh` | `~/pash/evaluation/benchmarks/nlp/8.3_2.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | merge_upper | `~/koala/nlp/scripts/merge_upper.sh` | `~/pash/evaluation/benchmarks/nlp/2_1.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | sort | `~/koala/nlp/scripts/sort.sh` | `~/pash/evaluation/benchmarks/nlp/3_1.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | sort_words_by_folding | `~/koala/nlp/scripts/sort_words_by_folding.sh` | `~/pash/evaluation/benchmarks/nlp/3_2.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | sort_words_by_num_of_syllables | `~/koala/nlp/scripts/sort_words_by_num_of_syllables.sh` | `~/pash/evaluation/benchmarks/nlp/8_1.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | sort_words_by_rhyming | `~/koala/nlp/scripts/sort_words_by_rhyming.sh` | `~/pash/evaluation/benchmarks/nlp/3_3.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | trigram_rec | `~/koala/nlp/scripts/trigram_rec.sh` | `~/pash/evaluation/benchmarks/nlp/6_1.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | uppercase_by_token | `~/koala/nlp/scripts/uppercase_by_token.sh` | `~/pash/evaluation/benchmarks/nlp/6_1_1.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | uppercase_by_type | `~/koala/nlp/scripts/uppercase_by_type.sh` | `~/pash/evaluation/benchmarks/nlp/6_1_2.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | verses_2om_3om_2instances | `~/koala/nlp/scripts/verses_2om_3om_2instances.sh` | `~/pash/evaluation/benchmarks/nlp/6_7.sh` | same commands; input wiring or option spelling changed | no | – |
| NLP | nlp | vowel_sequencies_gr_1K | `~/koala/nlp/scripts/vowel_sequencies_gr_1K.sh` | `~/pash/evaluation/benchmarks/nlp/8.2_1.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| NLP | nlp | words_no_vowels | `~/koala/nlp/scripts/words_no_vowels.sh` | `~/pash/evaluation/benchmarks/nlp/6_3.sh` | light edit: same pipeline with a stage added or swapped | no | – |
| AvgTemp | weather | max-temp | `~/koala/weather/scripts/temp-analytics.sh` | `~/pash/evaluation/benchmarks/max-temp/temp-analytics.sh` | same analysis; the download step (curl, gunzip) removed, input is a prepared file | no | – |
| – | weather | tuft-weather | `~/koala/weather/scripts/tuft-weather.sh` | – | new in Koala (no published original) | yes | – |
| WebIndex | web-search | web-index | `~/koala/web-search/scripts/engine.sh` | `~/pash/evaluation/benchmarks/web-index/web-index.sh` | rewritten: a crawl-and-index loop with Node.js helpers instead of one pipeline | no | – |
| FileEnc | file-mod | compress_files | `~/koala/file-mod/scripts/compress_files.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/compress_files.sh` | rewritten: gzip from standard input instead of zip on a file | no | – |
| FileEnc | file-mod | encrypt_files | `~/koala/file-mod/scripts/encrypt_files.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/encrypt_files.sh` | same tool and settings; reads standard input instead of a named file | no | – |
| MediaConv | file-mod | img_convert | `~/koala/file-mod/scripts/img_convert.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/img_convert.sh` | same tool and settings; reads standard input instead of a named file | no | – |
| MediaConv | file-mod | to_mp3 | `~/koala/file-mod/scripts/to_mp3.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/to_mp3.sh` | same tool and settings; reads standard input instead of a named file | no | – |
| – | file-mod | thumbnail_generation | `~/koala/file-mod/scripts/thumbnail_generation.sh` | – | new in Koala (no published original) | no | – |
| AurPkg | pkg | pacaur | `~/koala/pkg/scripts/pacaur.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/pacaur.sh` | same idea (fetch build file, build with makedeb); fetch source moved to Koala server, adds key fetch | no | – |
| ProgInf | pkg | proginf | `~/koala/pkg/scripts/proginf.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/proginf.sh` | same tool (mir-sa); package list now read from an index file | no | – |
| LogAnalysis | analytics | nginx | `~/koala/analytics/scripts/nginx.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/nginx.sh` | same pipelines; log now read from standard input through a temporary file | yes | 3630141999 |
| LogAnalysis | analytics | pcaps | `~/koala/analytics/scripts/pcaps.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/pcap.sh` | same pipelines plus one more tcpdump query; capture read from standard input | no | 37299191176 |
| – | analytics | port-scan | `~/koala/analytics/scripts/port-scan.sh` | – | new in Koala (no published original) | no | – |
| – | analytics | ray-tracing | `~/koala/analytics/scripts/ray-tracing.sh` | – | new in Koala (no published original) | yes | 6822515552 |
| Genomics | bio | bio | `~/koala/bio/scripts/bio.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/genomics.sh` | same samtools steps; restructured loop, system samtools instead of a bundled one | no | – |
| – | bio | data | `~/koala/bio/scripts/data.sh` | – | new in Koala (TERA-Seq reference preparation) | no | – |
| – | bio | run_dRNASeq | `~/koala/bio/scripts/run_dRNASeq.sh` | – | new in Koala (TERA-Seq) | no | – |
| – | bio | run_5TERA | `~/koala/bio/scripts/run_5TERA.sh` | – | new in Koala (TERA-Seq) | no | – |

## Appendix A3: why parts were not run in parallel

Distinct parts. Each cell: the same under PaSh's own files / only with this source.

| Reason | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) |
|---|---:|---:|---:|
| missing annotation | 7 / 0 | 4 / 0 | 4 / 0 |
| other: not classified | 5 / 0 | 5 / 1 | 1 / 0 |
| other: nothing in this part can be split under this source's files | 1 / 0 | 0 / 0 | 0 / 0 |
| other: the source has files for a command, but they gave no answer | 0 / 0 | 0 / 0 | 0 / 10 |
| pash crash | 2 / 0 | 1 / 0 | 1 / 12 |
| refused by annotation | 0 / 0 | 0 / 1 | 0 / 1 |
| unsupported construct | 1 / 0 | 1 / 0 | 1 / 0 |
| parts considered | 63 | 63 | 63 |

Per execution (a loop's part counts once per pass). Each cell: the same under PaSh's own files / only with this source.

| Reason | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) |
|---|---:|---:|---:|
| missing annotation | 7 / 0 | 4 / 0 | 4 / 0 |
| other | 6 / 0 | 5 / 1 | 5 / 6 |
| pash crash | 2 / 0 | 1 / 0 | 1 / 12 |
| refused by annotation | 0 / 0 | 0 / 1 | 0 / 1 |
| unsupported construct | 1 / 0 | 1 / 0 | 1 / 0 |
| parts considered | 63 | 63 | 63 |

## Appendix A4: every use whose result differs from PaSh's own

| Script | Command line | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) | Output same as bash |
|---|---|---|---|---|---|
| analytics/ray-tracing | `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/inputs/ray_tracing_full/1.INFO"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| analytics/ray-tracing | `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/outputs/ray_tracing_full/rays.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| analytics/ray-tracing | `sed -n '"/^590432,/p"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `sed '"s/T..:..:..//"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `cut -d '","' -f 1,3` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `sort -u` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `cut -d '","' -f 1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `awk '"{print $2,$1}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `sed '"s/T..:..:..//"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `cut -d '","' -f 3,1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `sort -u` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `cut -d '","' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `sort -k 1 -n` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `awk '"{print $2,$1}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `sed '"s/T\(..\):..:../,\1/"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `cut -d '","' -f 1,2,4` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `sort -u` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `cut -d '","' -f 3` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `sort -k 1 -n` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `awk '"{print $2,$1}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `sed '"s/T\(..\):..:../,\1/"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `cut -d '","' -f 1,2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `sort -u` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `cut -d '","' -f 1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `awk '"{print $2,$1}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/5 | `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/5 | `awk -F, '"
!seen[$1 $2 $4] { seen[$1 $2 $4] = 1; hours[$1 $4]++; bus[$4] = 1; day[$1] = 1; }
END {
   PROCINFO["sorted_in"] = "@ind_str_asc"
   for (d in day)
     printf("\t%s", d);
   printf("\n");
   for (b in bus) {
     printf("%s", b);
     for (d in day)
       printf("\t%s", hours[d b]);
     printf("\n");
   }
}"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/diff | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/diff | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/diff | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/diff | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/nfa-regex | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/1G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/set-diff | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/set-diff | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/set-diff | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/set-diff | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort-sort | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort-sort | `tr A-Z a-z` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort-sort | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort-sort | `sort -r` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/spell | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/spell | `col -bx` | split | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/spell | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/spell | `uniq` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/top-n | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `tr -c '"A-Za-z"' '"[\n*]"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `grep -v '"^\s*$"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `tr A-Z a-z` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `sort -rn` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `sed 100q` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/uniq-ips | `cat '"/mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/logs-popcount-org_full.txt"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/uniq-ips | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/uniq-ips | `uniq` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `tr -c '"A-Za-z"' '"[\n*]"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `grep -v '"^\s*$"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `tr A-Z a-z` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `sort -rn` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/1 | `cat ./inputs/1_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `cat ./inputs/4_3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `tr '" "' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `grep '"x"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `grep '"\."'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `cut -d '"."' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `grep '"[KQRBN]"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `cut -c 1-1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `sort -nr` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `cat ./inputs/4_3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `tr '" "' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `grep '"x"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `grep '"\."'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `cut -d '"."' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `cut -c 1-1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `tr '"[a-z]"' '"P"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `sort -nr` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `cat ./inputs/4_3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `tr '" "' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `grep '"\."'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `cut -d '"."' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `cut -c 1-1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `tr '"[a-z]"' '"P"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `sort -r` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `uniq` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `head -n 3` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `tail -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/13 | `cat ./inputs/5_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/14 | `cat ./inputs/6_3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/14 | `awk '"{print $2, $0}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/14 | `sort -nr` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/14 | `cut -d '" "' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/15 | `cat ./inputs/7_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `cat ./inputs/7_3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `cut -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `sort -n` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `sort -nr` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `head -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `tr -s '" "' '"\n"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `tail -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `cat ./inputs/7_3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `cut -f 4` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `sort -n` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `cut -c 3-3` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `uniq` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `sed 's/$/"0s"/'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/18 | `cat ./inputs/8_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/19 | `cat ./inputs/8_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/19 | `awk '"length <= 45"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/19 | `awk '"{$1=$1};1"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/2 | `cat ./inputs/1_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/2 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/20 | `cat ./inputs/8_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/21 | `cat ./inputs/8_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/21 | `tr -c '"[a-z][A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/21 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/23 | `cat ./inputs/9.1_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/23 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/24 | `cat ./inputs/9.2_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/24 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/25 | `cat ./inputs/9.3_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/25 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/26 | `cat ./inputs/9.4_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/26 | `sed 4d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/26 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `cat ./inputs/9.6_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `tr -c '"[A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `cat ./inputs/9.7_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `sed 2d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `sed 2d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `tr -c '"[A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/3 | `cat ./inputs/1_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/30 | `cat ./inputs/9.8_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `tr -c '"[a-z][A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `sed 2d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `sed 4d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `tr -c '"[A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `cat ./inputs/9.9_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `tr -c '"[a-z][A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 2d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 5d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `tr -c '"[A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/32 | `cat ./inputs/10_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/32 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/33 | `cat ./inputs/10_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/33 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/34 | `cat ./inputs/10_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `grep '"Bell"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `cut -f 2` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `head -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `fmt -w1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `cut -c 1-1` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `tr '"[A-Z]"' '"[a-z]"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/35 | `cat ./inputs/11_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `cat ./inputs/11_3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `cut -f 2` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `cut -d '" "' -f 1` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `sort` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `sort -nr` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `head -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `fmt -w1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `sed 1d` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `cat ./inputs/1_3G.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `cut -d '" "' -f 1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `sort -r` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/5 | `cat ./inputs/2_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/6 | `cat ./inputs/3_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/6 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/7 | `cat ./inputs/4_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/8 | `cat ./inputs/4_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/9 | `cat ./inputs/4_3G.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |

Why the use was left whole, where it was:

- analytics/ray-tracing `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/inputs/ray_tracing_full/1.INFO"'`, PaSh's own files: no answer
- analytics/ray-tracing `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/outputs/ray_tracing_full/rays.csv"'`, PaSh's own files: no answer
- analytics/ray-tracing `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/outputs/ray_tracing_full/rays.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- analytics/ray-tracing `sed -n '"/^590432,/p"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/1 `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, PaSh's own files: no answer
- covid/1 `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/1 `sed '"s/T..:..:..//"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/1 `cut -d '","' -f 1,3`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/1 `sort -u`, PaSh's own files: file says no split
- covid/1 `sort -u`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/1 `cut -d '","' -f 1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/1 `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/1 `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- covid/1 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- covid/1 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/1 `awk '"{print $2,$1}"'`, PaSh's own files: no answer
- covid/1 `awk '"{print $2,$1}"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/2 `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, PaSh's own files: no answer
- covid/2 `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/2 `sed '"s/T..:..:..//"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/2 `cut -d '","' -f 3,1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/2 `sort -u`, PaSh's own files: file says no split
- covid/2 `sort -u`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/2 `cut -d '","' -f 2`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/2 `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/2 `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- covid/2 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- covid/2 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/2 `sort -k 1 -n`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/2 `awk '"{print $2,$1}"'`, PaSh's own files: no answer
- covid/2 `awk '"{print $2,$1}"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/3 `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, PaSh's own files: no answer
- covid/3 `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/3 `sed '"s/T\(..\):..:../,\1/"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/3 `cut -d '","' -f 1,2,4`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/3 `sort -u`, PaSh's own files: file says no split
- covid/3 `sort -u`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/3 `cut -d '","' -f 3`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/3 `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/3 `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- covid/3 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- covid/3 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/3 `sort -k 1 -n`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/3 `awk '"{print $2,$1}"'`, PaSh's own files: no answer
- covid/3 `awk '"{print $2,$1}"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/4 `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, PaSh's own files: no answer
- covid/4 `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/4 `sed '"s/T\(..\):..:../,\1/"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/4 `cut -d '","' -f 1,2`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/4 `sort -u`, PaSh's own files: file says no split
- covid/4 `sort -u`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/4 `cut -d '","' -f 1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/4 `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/4 `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- covid/4 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- covid/4 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/4 `awk '"{print $2,$1}"'`, PaSh's own files: no answer
- covid/4 `awk '"{print $2,$1}"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/5 `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, PaSh's own files: part not run in parallel
- covid/5 `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/5 `awk -F, '"
!seen[$1 $2 $4] { seen[$1 $2 $4] = 1; hours[$1 $4]++; bus[$4] = 1; day[$1] = 1; }
END {
   PROCINFO["sorted_in"] = "@ind_str_asc"
   for (d in day)
     printf("\t%s", d);
   printf("\n");
   for (b in bus) {
     printf("%s", b);
     for (d in day)
       printf("\t%s", hours[d b]);
     printf("\n");
   }
}"'`, PaSh's own files: part not run in parallel
- covid/5 `awk -F, '"
!seen[$1 $2 $4] { seen[$1 $2 $4] = 1; hours[$1 $4]++; bus[$4] = 1; day[$1] = 1; }
END {
   PROCINFO["sorted_in"] = "@ind_str_asc"
   for (d in day)
     printf("\t%s", d);
   printf("\n");
   for (b in bus) {
     printf("%s", b);
     for (d in day)
       printf("\t%s", hours[d b]);
     printf("\n");
   }
}"'`, Naive LLM, sed file v2: file says no split
- covid/5 `awk -F, '"
!seen[$1 $2 $4] { seen[$1 $2 $4] = 1; hours[$1 $4]++; bus[$4] = 1; day[$1] = 1; }
END {
   PROCINFO["sorted_in"] = "@ind_str_asc"
   for (d in day)
     printf("\t%s", d);
   printf("\n");
   for (b in bus) {
     printf("%s", b);
     for (d in day)
       printf("\t%s", hours[d b]);
     printf("\n");
   }
}"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/diff `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, PaSh's own files: no answer
- oneliners/diff `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/diff `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, PaSh's own files: no answer
- oneliners/diff `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/nfa-regex `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/1G.txt`, PaSh's own files: no answer
- oneliners/set-diff `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, PaSh's own files: no answer
- oneliners/set-diff `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/set-diff `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, PaSh's own files: no answer
- oneliners/set-diff `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/sort `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, PaSh's own files: no answer
- oneliners/sort `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/sort-sort `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, PaSh's own files: no answer
- oneliners/sort-sort `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/sort-sort `tr A-Z a-z`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/sort-sort `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/sort-sort `sort -r`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/spell `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, PaSh's own files: no answer
- oneliners/spell `col -bx`, Naive LLM, sed file v2: file says no split
- oneliners/spell `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/spell `uniq`, PaSh's own files: file allows only a split PaSh has not implemented
- oneliners/spell `uniq`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- oneliners/top-n `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, PaSh's own files: no answer
- oneliners/top-n `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/top-n `tr -c '"A-Za-z"' '"[\n*]"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/top-n `grep -v '"^\s*$"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/top-n `tr A-Z a-z`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/top-n `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/top-n `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- oneliners/top-n `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- oneliners/top-n `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/top-n `sort -rn`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/top-n `sed 100q`, PaSh's own files: file says no split
- oneliners/top-n `sed 100q`, Naive LLM, sed file v2: file says no split
- oneliners/top-n `sed 100q`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/uniq-ips `cat '"/mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/logs-popcount-org_full.txt"'`, PaSh's own files: no answer
- oneliners/uniq-ips `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/uniq-ips `uniq`, PaSh's own files: file allows only a split PaSh has not implemented
- oneliners/uniq-ips `uniq`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- oneliners/wf `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, PaSh's own files: no answer
- oneliners/wf `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `tr -c '"A-Za-z"' '"[\n*]"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `grep -v '"^\s*$"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `tr A-Z a-z`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- oneliners/wf `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- oneliners/wf `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `sort -rn`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/1 `cat ./inputs/1_3G.txt`, PaSh's own files: no answer
- unixfun/10 `cat ./inputs/4_3G.txt`, PaSh's own files: no answer
- unixfun/10 `cat ./inputs/4_3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/10 `tr '" "' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/10 `grep '"x"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/10 `grep '"\."'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/10 `cut -d '"."' -f 2`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/10 `grep '"[KQRBN]"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/10 `cut -c 1-1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/10 `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/10 `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/10 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/10 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/10 `sort -nr`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `cat ./inputs/4_3G.txt`, PaSh's own files: no answer
- unixfun/11 `cat ./inputs/4_3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `tr '" "' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `grep '"x"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `grep '"\."'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `cut -d '"."' -f 2`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `cut -c 1-1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `tr '"[a-z]"' '"P"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/11 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/11 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/11 `sort -nr`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `cat ./inputs/4_3G.txt`, PaSh's own files: no answer
- unixfun/12 `cat ./inputs/4_3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `tr '" "' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `grep '"\."'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `cut -d '"."' -f 2`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `cut -c 1-1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `tr '"[a-z]"' '"P"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `sort -r`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `uniq`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/12 `uniq`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/12 `uniq`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `head -n 3`, PaSh's own files: no answer
- unixfun/12 `head -n 3`, Naive LLM, sed file v2: file says no split
- unixfun/12 `head -n 3`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/12 `tail -n 1`, PaSh's own files: no answer
- unixfun/12 `tail -n 1`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/12 `tail -n 1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/13 `cat ./inputs/5_3G.txt`, PaSh's own files: no answer
- unixfun/14 `cat ./inputs/6_3G.txt`, PaSh's own files: no answer
- unixfun/14 `cat ./inputs/6_3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/14 `awk '"{print $2, $0}"'`, PaSh's own files: no answer
- unixfun/14 `awk '"{print $2, $0}"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/14 `sort -nr`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/14 `cut -d '" "' -f 2`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/15 `cat ./inputs/7_3G.txt`, PaSh's own files: no answer
- unixfun/16 `cat ./inputs/7_3G.txt`, PaSh's own files: no answer
- unixfun/16 `cat ./inputs/7_3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/16 `cut -f 2`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/16 `sort -n`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/16 `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/16 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/16 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/16 `sort -nr`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/16 `head -n 1`, PaSh's own files: no answer
- unixfun/16 `head -n 1`, Naive LLM, sed file v2: file says no split
- unixfun/16 `head -n 1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/16 `tr -s '" "' '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/16 `tr -s '" "' '"\n"'`, Naive LLM, sed file v2: file says no split
- unixfun/16 `tr -s '" "' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/16 `tail -n 1`, PaSh's own files: no answer
- unixfun/16 `tail -n 1`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/16 `tail -n 1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `cat ./inputs/7_3G.txt`, PaSh's own files: no answer
- unixfun/17 `cat ./inputs/7_3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `cut -f 4`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `sort -n`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `cut -c 3-3`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `uniq`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/17 `uniq`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/17 `uniq`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `sed 's/$/"0s"/'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/18 `cat ./inputs/8_3G.txt`, PaSh's own files: no answer
- unixfun/19 `cat ./inputs/8_3G.txt`, PaSh's own files: no answer
- unixfun/19 `awk '"length <= 45"'`, PaSh's own files: no answer
- unixfun/19 `awk '"length <= 45"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/19 `awk '"{$1=$1};1"'`, PaSh's own files: no answer
- unixfun/19 `awk '"{$1=$1};1"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/2 `cat ./inputs/1_3G.txt`, PaSh's own files: no answer
- unixfun/2 `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/20 `cat ./inputs/8_3G.txt`, PaSh's own files: no answer
- unixfun/21 `cat ./inputs/8_3G.txt`, PaSh's own files: no answer
- unixfun/21 `tr -c '"[a-z][A-Z]"' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/21 `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/23 `cat ./inputs/9.1_3G.txt`, PaSh's own files: no answer
- unixfun/23 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/24 `cat ./inputs/9.2_3G.txt`, PaSh's own files: no answer
- unixfun/24 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/25 `cat ./inputs/9.3_3G.txt`, PaSh's own files: no answer
- unixfun/25 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/26 `cat ./inputs/9.4_3G.txt`, PaSh's own files: no answer
- unixfun/26 `sed 4d`, PaSh's own files: file says no split
- unixfun/26 `sed 4d`, Naive LLM, sed file v2: file says no split
- unixfun/26 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/28 `cat ./inputs/9.6_3G.txt`, PaSh's own files: no answer
- unixfun/28 `sed 1d`, PaSh's own files: file says no split
- unixfun/28 `sed 1d`, Naive LLM, sed file v2: file says no split
- unixfun/28 `sed 3d`, PaSh's own files: file says no split
- unixfun/28 `sed 3d`, Naive LLM, sed file v2: file says no split
- unixfun/28 `sed 3d`, PaSh's own files: file says no split
- unixfun/28 `sed 3d`, Naive LLM, sed file v2: file says no split
- unixfun/28 `sed 3d`, PaSh's own files: file says no split
- unixfun/28 `sed 3d`, Naive LLM, sed file v2: file says no split
- unixfun/28 `tr -c '"[A-Z]"' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/28 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/29 `cat ./inputs/9.7_3G.txt`, PaSh's own files: no answer
- unixfun/29 `sed 2d`, PaSh's own files: file says no split
- unixfun/29 `sed 2d`, Naive LLM, sed file v2: file says no split
- unixfun/29 `sed 2d`, PaSh's own files: file says no split
- unixfun/29 `sed 2d`, Naive LLM, sed file v2: file says no split
- unixfun/29 `tr -c '"[A-Z]"' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/29 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/3 `cat ./inputs/1_3G.txt`, PaSh's own files: no answer
- unixfun/30 `cat ./inputs/9.8_3G.txt`, PaSh's own files: no answer
- unixfun/30 `tr -c '"[a-z][A-Z]"' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/30 `sed 1d`, PaSh's own files: file says no split
- unixfun/30 `sed 1d`, Naive LLM, sed file v2: file says no split
- unixfun/30 `sed 2d`, PaSh's own files: file says no split
- unixfun/30 `sed 2d`, Naive LLM, sed file v2: file says no split
- unixfun/30 `sed 3d`, PaSh's own files: file says no split
- unixfun/30 `sed 3d`, Naive LLM, sed file v2: file says no split
- unixfun/30 `sed 4d`, PaSh's own files: file says no split
- unixfun/30 `sed 4d`, Naive LLM, sed file v2: file says no split
- unixfun/30 `tr -c '"[A-Z]"' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/30 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/31 `cat ./inputs/9.9_3G.txt`, PaSh's own files: no answer
- unixfun/31 `tr -c '"[a-z][A-Z]"' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/31 `sed 1d`, PaSh's own files: file says no split
- unixfun/31 `sed 1d`, Naive LLM, sed file v2: file says no split
- unixfun/31 `sed 1d`, PaSh's own files: file says no split
- unixfun/31 `sed 1d`, Naive LLM, sed file v2: file says no split
- unixfun/31 `sed 2d`, PaSh's own files: file says no split
- unixfun/31 `sed 2d`, Naive LLM, sed file v2: file says no split
- unixfun/31 `sed 3d`, PaSh's own files: file says no split
- unixfun/31 `sed 3d`, Naive LLM, sed file v2: file says no split
- unixfun/31 `sed 5d`, PaSh's own files: file says no split
- unixfun/31 `sed 5d`, Naive LLM, sed file v2: file says no split
- unixfun/31 `tr -c '"[A-Z]"' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/31 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/32 `cat ./inputs/10_3G.txt`, PaSh's own files: no answer
- unixfun/32 `sed 1d`, PaSh's own files: file says no split
- unixfun/32 `sed 1d`, Naive LLM, sed file v2: file says no split
- unixfun/33 `cat ./inputs/10_3G.txt`, PaSh's own files: no answer
- unixfun/33 `sed 1d`, PaSh's own files: file says no split
- unixfun/33 `sed 1d`, Naive LLM, sed file v2: file says no split
- unixfun/34 `cat ./inputs/10_3G.txt`, PaSh's own files: part not run in parallel
- unixfun/34 `grep '"Bell"'`, PaSh's own files: part not run in parallel
- unixfun/34 `cut -f 2`, PaSh's own files: part not run in parallel
- unixfun/34 `head -n 1`, PaSh's own files: part not run in parallel
- unixfun/34 `head -n 1`, Naive LLM, sed file v2: file says no split
- unixfun/34 `head -n 1`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/34 `fmt -w1`, PaSh's own files: part not run in parallel
- unixfun/34 `fmt -w1`, Naive LLM, sed file v2: allowed by the files, not split by PaSh
- unixfun/34 `fmt -w1`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/34 `cut -c 1-1`, PaSh's own files: part not run in parallel
- unixfun/34 `tr -d '"\n"'`, PaSh's own files: part not run in parallel
- unixfun/34 `tr '"[A-Z]"' '"[a-z]"'`, PaSh's own files: part not run in parallel
- unixfun/35 `cat ./inputs/11_3G.txt`, PaSh's own files: no answer
- unixfun/36 `cat ./inputs/11_3G.txt`, PaSh's own files: part not run in parallel
- unixfun/36 `cat ./inputs/11_3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/36 `cut -f 2`, PaSh's own files: part not run in parallel
- unixfun/36 `cut -f 2`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/36 `cut -d '" "' -f 1`, PaSh's own files: part not run in parallel
- unixfun/36 `cut -d '" "' -f 1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/36 `sort`, PaSh's own files: part not run in parallel
- unixfun/36 `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/36 `uniq -c`, PaSh's own files: part not run in parallel
- unixfun/36 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/36 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/36 `sort -nr`, PaSh's own files: part not run in parallel
- unixfun/36 `sort -nr`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/36 `head -n 1`, PaSh's own files: part not run in parallel
- unixfun/36 `head -n 1`, Naive LLM, sed file v2: file says no split
- unixfun/36 `head -n 1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/36 `fmt -w1`, PaSh's own files: part not run in parallel
- unixfun/36 `fmt -w1`, Naive LLM, sed file v2: allowed by the files, not split by PaSh
- unixfun/36 `fmt -w1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/36 `sed 1d`, PaSh's own files: part not run in parallel
- unixfun/36 `sed 1d`, Naive LLM, sed file v2: file says no split
- unixfun/36 `sed 1d`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/4 `cat ./inputs/1_3G.txt`, PaSh's own files: no answer
- unixfun/4 `cat ./inputs/1_3G.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/4 `cut -d '" "' -f 1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/4 `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/4 `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/4 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/4 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/4 `sort -r`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/5 `cat ./inputs/2_3G.txt`, PaSh's own files: no answer
- unixfun/6 `cat ./inputs/3_3G.txt`, PaSh's own files: no answer
- unixfun/6 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/7 `cat ./inputs/4_3G.txt`, PaSh's own files: no answer
- unixfun/8 `cat ./inputs/4_3G.txt`, PaSh's own files: no answer
- unixfun/9 `cat ./inputs/4_3G.txt`, PaSh's own files: no answer

The files' answers on each command line the source has its own files for:

| Source | Command line | Same inputs and outputs | Source's answer | PaSh's own answer |
|---|---|---|---|---|
| Naive LLM, sed file v2 | `awk '"length <= 45"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `awk '"length >= 16"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `awk '"{
        key = sprintf("%s", $1);
        count[key]++;
        sum[key] += $3;
        sum_sq[key] += $3 * $3;
        if (!(key in max) || $3 > max[key]) max[key] = $3;
        if (!(key in min) || $3 < min[key]) min[key] = $3;
    } 
    END {
        for (key in max) {
            mean = sum[key] / count[key];
            variance = (sum_sq[key] / count[key]) - (mean * mean);
            stddev = (variance > 0) ? sqrt(variance) : 0;
            confidence_delta = 1.96 * stddev / sqrt(count[key]);
            normal_range_low = mean - confidence_delta;
            normal_range_high = mean + confidence_delta;
            printf "%s %s %s %.2f %.2f\n", key, min[key], max[key], normal_range_low, normal_range_high;
        }
    }"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `awk '"{ printf "%02d-%02d %s %s\n", $1, $2, $3, $4 }"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `awk '"{ total += $1; count++ } END { print total/count }"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `awk '"{$1=$1};1"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `awk '"{print $2, $0}"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `awk '"{print $2,$1}"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `awk -F '"\t"' '"{print $6}"' '"/mmfs1~/t025/shadow_r6-weather-i/weather/inputs/tuft_weather.full.txt"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `awk -F, '"
!seen[$1 $2 $4] { seen[$1 $2 $4] = 1; hours[$1 $4]++; bus[$4] = 1; day[$1] = 1; }
END {
   PROCINFO["sorted_in"] = "@ind_str_asc"
   for (d in day)
     printf("\t%s", d);
   printf("\n");
   for (b in bus) {
     printf("%s", b);
     for (d in day)
       printf("\t%s", hours[d b]);
     printf("\n");
   }
}"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `cat '"${formatted}"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"${input}"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/logs-popcount-org_full.txt"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/inputs/ray_tracing_full"/*.INFO'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/inputs/ray_tracing_full/1.INFO"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/outputs/ray_tracing_full/rays.csv"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_r6-redo2-weather/weather/inputs/temperatures.full.txt"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/10_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/11_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/1_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/2_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/3_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/4_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/5_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/6_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/7_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/8_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.1_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.2_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.3_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.4_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.6_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.7_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.8_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.9_3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_r6-covana-inst/analytics/inputs/nginx-logs_full/log7` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/1G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `col -bx` | yes | says no split | allows a split |
| Naive LLM, sed file v2 | `comm '"/mmfs1~/t025/shadow_r6-redo-anacomm/oneliners/inputs/comm_full/file1"' '"/mmfs1~/t025/shadow_r6-redo-anacomm/oneliners/inputs/comm_full/file2"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `comm -12 '"${yr_txt}"' -` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `comm -23 - /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/dict.txt` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `comm -23 s1 s2` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `cut '-d" "' -f1,2 '"${processed}"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut '-d" "' -f1,3` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut '-d" "' -f1,3 '"${processed}"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut '-d" "' -f2` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -c 1-1` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -c 1-12` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -c 1-2` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -c 1-4` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -c 3-3` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -c 7-` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -c 89-92` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '" "' -f 1` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '" "' -f 2` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '" "' -f 4` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '"""' -f 2` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '"("' -f 2` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '")"' -f 1` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '","' -f 1` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '","' -f 1,2` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '","' -f 1,2,4` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '","' -f 1,3` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '","' -f 2` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '","' -f 3` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '","' -f 3,1` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -d '"."' -f 2` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -f 1` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -f 2` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `cut -f 4` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `diff -B s1 s2` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `fmt -w1` | – | allows a split | no files |
| Naive LLM, sed file v2 | `grep '" ${year}"' '"${formatted}"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"""'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"${city}"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"("'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"AT&T"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"Bell"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"UNIX"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"[A-Z]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"[KQRBN]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"\(.\).*\1\(.\).*\2\(.\).*\3\(.\).*\4"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"\."'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"\[RAY\]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"print"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"x"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep -v '"NA"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep -v '"[KQRBN]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep -v '"\-99"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep -v '"^\s*$"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep -v 999` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep -v pathID` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep 1969` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `head -n 1` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `head -n 2` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `head -n 3` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `head -n1` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `head -n1 '"${formatted}"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `join -1 1 -2 1 -e '"NA"' '"${processed}"' '"${j2}"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `join -a1 -a2 -e '"-99"' -o '"0,1.2,1.3,2.2"' '"${j1}"' '"${max_y}"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `join -a1 -a2 -e '"-99"' -o '"0,1.2,2.2"' '"${yr_txt}"' '"${min_y}"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p '"plots/${safe}"' '"${tmp_dir}"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p /mmfs1~/t025/shadow_r6-covana-inst/analytics/outputs/nginx_full` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkfifo s1 s2` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `rm -f '"${yr_txt}"' '"${max_y}"' '"${min_y}"' '"${j1}"' '"${j2}"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `rm s1 s2` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `sed '"s/-99/NaN/g"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed '"s/T..:..:..//"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed '"s/T\(..\):..:../,\1/"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'` | **no** | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed '"s/[^[:print:]]//g"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed 's/$/"0s"/'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed -n '"/^590432,/p"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed 100q` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 1d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 2d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 3d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 4d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 5d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `seq '"${START_YEAR}"' '"${END_YEAR}"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `sort` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sort -k 1 -n` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sort -n` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sort -nr` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sort -r` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sort -rn` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sort -u` | yes | allows a split | says no split |
| Naive LLM, sed file v2 | `tail -n 1` | yes | allows only a split PaSh has not implemented | no answer |
| Naive LLM, sed file v2 | `tail -n1 '"${formatted}"'` | yes | allows only a split PaSh has not implemented | no answer |
| Naive LLM, sed file v2 | `tr '" "' '"\n"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr '" /"' '"__"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr '"[:lower:]"' '"[:upper:]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr '"[:upper:]"' '"[:lower:]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr '"[A-Z]"' '"[a-z]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr '"[a-z]"' '"P"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr '"[a-z]"' '"\n"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr -c '"A-Za-z"' '"[\n*]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr -c '"[A-Z]"' '"\n"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr -c '"[a-z][A-Z]"' '"\n"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr -cs A-Za-z '"\n"'` | yes | says no split | allows only a split PaSh has not implemented |
| Naive LLM, sed file v2 | `tr -d '","'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr -d '"[:punct:]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `tr -d '"\n"'` | yes | allows a split | allows only a split PaSh has not implemented |
| Naive LLM, sed file v2 | `tr -s '" "' '"\n"'` | yes | says no split | allows only a split PaSh has not implemented |
| Naive LLM, sed file v2 | `tr A-Z a-z` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `uniq` | yes | allows only a split PaSh has not implemented | allows only a split PaSh has not implemented |
| Naive LLM, sed file v2 | `uniq -c` | yes | allows only a split PaSh has not implemented | allows only a split PaSh has not implemented |
| Naive LLM, sed file v2 | `wc -l` | yes | raised | no answer |
| Naive LLM, sed file v2 | `xargs -0 -n4 -P4 mawk '"/Result/ { split($0, a, "-"); res = substr(a[1], length(a[1]), 1); if (res == 1) white++; if (res == 0) black++; if (res == 2) draw++ } END { print white+black+draw, white, black, draw }"'` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `awk '"length <= 45"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `awk '"length >= 16"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `awk '"{
        key = sprintf("%s", $1);
        count[key]++;
        sum[key] += $3;
        sum_sq[key] += $3 * $3;
        if (!(key in max) || $3 > max[key]) max[key] = $3;
        if (!(key in min) || $3 < min[key]) min[key] = $3;
    } 
    END {
        for (key in max) {
            mean = sum[key] / count[key];
            variance = (sum_sq[key] / count[key]) - (mean * mean);
            stddev = (variance > 0) ? sqrt(variance) : 0;
            confidence_delta = 1.96 * stddev / sqrt(count[key]);
            normal_range_low = mean - confidence_delta;
            normal_range_high = mean + confidence_delta;
            printf "%s %s %s %.2f %.2f\n", key, min[key], max[key], normal_range_low, normal_range_high;
        }
    }"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `awk '"{ printf "%02d-%02d %s %s\n", $1, $2, $3, $4 }"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `awk '"{ total += $1; count++ } END { print total/count }"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `awk '"{$1=$1};1"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `awk '"{print $2, $0}"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `awk '"{print $2,$1}"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `awk -F '"\t"' '"{print $6}"' '"/mmfs1~/t025/shadow_r6-weather-i/weather/inputs/tuft_weather.full.txt"'` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `awk -F, '"
!seen[$1 $2 $4] { seen[$1 $2 $4] = 1; hours[$1 $4]++; bus[$4] = 1; day[$1] = 1; }
END {
   PROCINFO["sorted_in"] = "@ind_str_asc"
   for (d in day)
     printf("\t%s", d);
   printf("\n");
   for (b in bus) {
     printf("%s", b);
     for (d in day)
       printf("\t%s", hours[d b]);
     printf("\n");
   }
}"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"${formatted}"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"${input}"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/logs-popcount-org_full.txt"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/inputs/ray_tracing_full"/*.INFO'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/inputs/ray_tracing_full/1.INFO"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_r6-redo2-raytr/analytics/outputs/ray_tracing_full/rays.csv"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_r6-redo2-weather/weather/inputs/temperatures.full.txt"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/10_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/11_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/1_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/2_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/3_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/4_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/5_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/6_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/7_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/8_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.1_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.2_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.3_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.4_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.6_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.7_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.8_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.9_3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_r6-covana-inst/analytics/inputs/nginx-logs_full/log7` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/1G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/3G.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `col -bx` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `comm '"/mmfs1~/t025/shadow_r6-redo-anacomm/oneliners/inputs/comm_full/file1"' '"/mmfs1~/t025/shadow_r6-redo-anacomm/oneliners/inputs/comm_full/file2"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `comm -12 '"${yr_txt}"' -` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `comm -23 - /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/dict.txt` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `comm -23 s1 s2` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cut '-d" "' -f1,2 '"${processed}"'` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut '-d" "' -f1,3` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut '-d" "' -f1,3 '"${processed}"'` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut '-d" "' -f2` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -c 1-1` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -c 1-12` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -c 1-2` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -c 1-4` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -c 3-3` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -c 7-` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -c 89-92` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '" "' -f 1` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '" "' -f 2` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '" "' -f 4` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '"""' -f 2` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '"("' -f 2` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '")"' -f 1` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '","' -f 1` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '","' -f 1,2` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '","' -f 1,2,4` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '","' -f 1,3` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '","' -f 2` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '","' -f 3` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '","' -f 3,1` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -d '"."' -f 2` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -f 1` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -f 2` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `cut -f 4` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `diff -B s1 s2` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `find /mmfs1~/t025/shadow_r6-one-inst/oneliners/inputs/chessdata -type f -name '"*.pgn"' -print0` | – | says no split | no files |
| Caruca's files, PaSh grammar (all converted commands) | `fmt -w1` | – | says no split | no files |
| Caruca's files, PaSh grammar (all converted commands) | `grep '" ${year}"' '"${formatted}"'` | yes | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"""'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"${city}"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"("'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"AT&T"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"Bell"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"UNIX"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"[A-Z]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"[KQRBN]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"\(.\).*\1\(.\).*\2\(.\).*\3\(.\).*\4"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"\."'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"\[RAY\]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"print"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"x"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep -v '"NA"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep -v '"[KQRBN]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep -v '"\-99"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep -v '"^\s*$"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep -v 999` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep -v pathID` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep 1969` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `head -n 1` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `head -n 2` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `head -n 3` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `head -n1` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `head -n1 '"${formatted}"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `join -1 1 -2 1 -e '"NA"' '"${processed}"' '"${j2}"'` | – | says no split | no files |
| Caruca's files, PaSh grammar (all converted commands) | `join -a1 -a2 -e '"-99"' -o '"0,1.2,1.3,2.2"' '"${j1}"' '"${max_y}"'` | – | says no split | no files |
| Caruca's files, PaSh grammar (all converted commands) | `join -a1 -a2 -e '"-99"' -o '"0,1.2,2.2"' '"${yr_txt}"' '"${min_y}"'` | – | says no split | no files |
| Caruca's files, PaSh grammar (all converted commands) | `mkfifo s1 s2` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `read -r city` | – | says no split | no files |
| Caruca's files, PaSh grammar (all converted commands) | `rm -f '"${yr_txt}"' '"${max_y}"' '"${min_y}"' '"${j1}"' '"${j2}"'` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `rm s1 s2` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `sed '"s/-99/NaN/g"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed '"s/T..:..:..//"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed '"s/T\(..\):..:../,\1/"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_r6-covana-inst/covid/inputs/in.csv"'` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed '"s/[^[:print:]]//g"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 's/$/"0s"/'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed -n '"/^590432,/p"'` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 100q` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 1d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 2d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 3d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 4d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 5d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `seq '"${START_YEAR}"' '"${END_YEAR}"'` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `sort` | yes | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sort -k 1 -n` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sort -n` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sort -nr` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sort -r` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sort -rn` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sort -u` | **no** | says no split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `tail -n 1` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `tail -n1 '"${formatted}"'` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `tr '" "' '"\n"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr '" /"' '"__"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr '"[:lower:]"' '"[:upper:]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr '"[:upper:]"' '"[:lower:]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr '"[A-Z]"' '"[a-z]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr '"[a-z]"' '"P"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr '"[a-z]"' '"\n"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr -c '"A-Za-z"' '"[\n*]"'` | yes | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr -c '"[A-Z]"' '"\n"'` | yes | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr -c '"[a-z][A-Z]"' '"\n"'` | yes | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr -cs A-Za-z '"\n"'` | yes | says no split | allows only a split PaSh has not implemented |
| Caruca's files, PaSh grammar (all converted commands) | `tr -d '","'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr -d '"[:punct:]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `tr -d '"\n"'` | yes | allows a split | allows only a split PaSh has not implemented |
| Caruca's files, PaSh grammar (all converted commands) | `tr -s '" "' '"\n"'` | yes | allows a split | allows only a split PaSh has not implemented |
| Caruca's files, PaSh grammar (all converted commands) | `tr A-Z a-z` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `uniq` | yes | allows a split | allows only a split PaSh has not implemented |
| Caruca's files, PaSh grammar (all converted commands) | `uniq -c` | yes | says no split | allows only a split PaSh has not implemented |
| Caruca's files, PaSh grammar (all converted commands) | `wc -l` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `xargs -0 -n4 -P4 mawk '"/Result/ { split($0, a, "-"); res = substr(a[1], length(a[1]), 1); if (res == 1) white++; if (res == 0) black++; if (res == 2) draw++ } END { print white+black+draw, white, black, draw }"'` | **no** | says no split | allows a split |

## Appendix A5: times per script (seconds, median and min–max)

| Script | Plain bash | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) | PaSh's own files, second copy |
|---|---:|---:|---:|---:|---:|
| analytics/nginx | 48.76 (47.70–50.22, 3 runs) | 49.23 (48.72–49.45, 3 runs) | 49.45 (49.04–52.61, 3 runs) | 48.69 (48.62–49.17, 3 runs) | 51.92 (49.53–60.66, 3 runs) |
| analytics/ray-tracing | 39.87 (39.03–44.48, 3 runs) | 38.71 (35.06–40.02, 3 runs) | 45.41 (44.30–47.58, 3 runs) | 39.47 (39.16–42.04, 3 runs) | 37.94 (37.83–39.42, 3 runs) |
| covid/1 | 27.92 (27.86–27.94, 3 runs) | 12.12 (12.09–12.12, 3 runs) | 22.77 (22.77–22.77, 3 runs) | 28.20 (28.20–28.21, 3 runs) | 12.16 (12.13–12.26, 3 runs) |
| covid/2 | 27.95 (27.87–27.99, 3 runs) | 12.44 (12.39–12.45, 3 runs) | 23.03 (23.03–23.05, 3 runs) | 28.35 (28.21–28.37, 3 runs) | 12.36 (12.32–12.41, 3 runs) |
| covid/3 | 40.64 (40.58–40.69, 3 runs) | 12.93 (12.90–12.96, 3 runs) | 23.88 (23.88–23.90, 3 runs) | 40.89 (40.84–40.89, 3 runs) | 13.02 (12.91–13.03, 3 runs) |
| covid/4 | 32.84 (32.82–32.86, 3 runs) | 6.67 (6.62–6.67, 3 runs) | 22.49 (22.46–22.50, 3 runs) | 33.09 (33.06–33.11, 3 runs) | 6.65 (6.62–6.67, 3 runs) |
| covid/5 | 32.04 (31.99–32.05, 3 runs) | 32.19 (32.18–32.39, 3 runs) | 24.54 (24.48–24.65, 3 runs) | 32.19 (32.17–32.77, 3 runs) | 32.34 (32.26–32.65, 3 runs) |
| oneliners/bi-grams | 236.23 (236.22–238.17, 3 runs) | 239.59 (236.92–242.43, 3 runs) | 238.10 (237.74–239.73, 3 runs) | 236.56 (235.97–242.34, 3 runs) | 238.25 (236.44–241.91, 3 runs) |
| oneliners/comm | 5.77 (5.77–5.78, 3 runs) | 6.11 (6.11–6.13, 3 runs) | 6.14 (6.12–6.17, 3 runs) | 6.15 (6.13–6.15, 3 runs) | 6.15 (6.14–6.16, 3 runs) |
| oneliners/diff | 30.95 (30.75–31.33, 3 runs) | 15.18 (15.08–15.74, 3 runs) | 21.39 (21.39–21.54, 3 runs) | 28.12 (28.08–28.70, 3 runs) | 15.44 (15.02–15.74, 3 runs) |
| oneliners/nfa-regex | 2000.12 (1999.78–2000.75, 3 runs) | 127.74 (127.71–127.77, 3 runs) | 127.80 (127.73–127.83, 3 runs) | 127.76 (127.75–127.81, 3 runs) | 127.72 (127.69–127.75, 3 runs) |
| oneliners/opt-parallel | 0.00 (0.00–0.01, 3 runs) | 0.30 (0.30–0.30, 3 runs) | 0.34 (0.34–0.34, 3 runs) | 0.30 (0.30–0.30, 3 runs) | 0.30 (0.30–0.30, 3 runs) |
| oneliners/set-diff | 51.27 (51.16–51.27, 3 runs) | 8.25 (8.22–8.27, 3 runs) | 14.62 (14.61–14.63, 3 runs) | 34.97 (34.96–34.98, 3 runs) | 8.27 (8.26–8.30, 3 runs) |
| oneliners/sort | 26.67 (26.65–27.36, 3 runs) | 9.06 (9.02–9.07, 3 runs) | 15.52 (15.25–15.82, 3 runs) | 27.76 (26.88–28.05, 3 runs) | 9.17 (9.16–9.43, 3 runs) |
| oneliners/sort-sort | 41.80 (41.69–41.85, 3 runs) | 16.77 (16.47–16.90, 3 runs) | 22.70 (22.68–23.17, 3 runs) | 41.92 (41.88–42.33, 3 runs) | 16.58 (16.45–16.66, 3 runs) |
| oneliners/spell | 294.13 (293.49–298.49, 3 runs) | 32.38 (32.13–32.45, 3 runs) | 239.43 (236.81–239.59, 3 runs) | 166.38 (166.38–166.44, 3 runs) | 32.30 (32.25–32.36, 3 runs) |
| oneliners/top-n | 188.48 (188.47–188.58, 3 runs) | 25.69 (25.65–25.73, 3 runs) | 36.07 (35.82–36.37, 3 runs) | 189.19 (189.07–189.34, 3 runs) | 25.66 (25.63–25.85, 3 runs) |
| oneliners/uniq-ips | 19.95 (19.91–19.98, 3 runs) | 4.37 (4.37–4.47, 3 runs) | 5.86 (5.86–5.89, 3 runs) | 20.26 (20.25–20.27, 3 runs) | 4.45 (4.37–4.46, 3 runs) |
| oneliners/wf | 188.42 (188.39–188.90, 3 runs) | 25.88 (25.49–27.04, 3 runs) | 35.83 (35.74–36.28, 3 runs) | 189.08 (188.71–189.84, 3 runs) | 25.63 (25.49–25.70, 3 runs) |
| unixfun/1 | 9.28 (9.26–9.31, 3 runs) | 3.62 (3.61–3.68, 3 runs) | 9.92 (9.91–9.95, 3 runs) | 9.91 (9.91–9.91, 3 runs) | 3.63 (3.58–3.66, 3 runs) |
| unixfun/10 | 11.08 (11.05–11.19, 3 runs) | 11.14 (6.38–11.23, 3 runs) | 15.60 (15.55–15.76, 3 runs) | 11.37 (11.36–11.39, 3 runs) | 11.20 (10.98–11.23, 3 runs) |
| unixfun/11 | 13.15 (13.12–13.21, 3 runs) | 11.58 (6.79–11.65, 3 runs) | 16.06 (15.98–16.24, 3 runs) | 13.44 (13.41–13.47, 3 runs) | 11.87 (10.53–11.94, 3 runs) |
| unixfun/12 | 55.10 (54.99–55.21, 3 runs) | 12.34 (12.33–12.39, 3 runs) | 21.51 (21.47–21.51, 3 runs) | 55.37 (55.32–55.38, 3 runs) | 12.33 (12.32–12.34, 3 runs) |
| unixfun/13 | 5.34 (5.23–7.85, 3 runs) | 3.96 (3.95–3.97, 3 runs) | 10.38 (10.38–10.41, 3 runs) | 10.35 (10.33–10.46, 3 runs) | 3.94 (3.93–4.06, 3 runs) |
| unixfun/14 | 143.64 (143.56–143.80, 3 runs) | 62.80 (62.62–62.80, 3 runs) | 25.84 (25.75–25.97, 3 runs) | 143.86 (143.84–143.86, 3 runs) | 62.80 (62.73–62.92, 3 runs) |
| unixfun/15 | 8.03 (8.01–8.03, 3 runs) | 3.75 (3.71–3.78, 3 runs) | 10.21 (10.20–10.21, 3 runs) | 10.17 (10.15–10.17, 3 runs) | 3.72 (3.71–3.75, 3 runs) |
| unixfun/16 | 38.69 (38.68–38.71, 3 runs) | 7.75 (7.68–7.77, 3 runs) | 14.17 (14.16–14.20, 3 runs) | 39.14 (39.06–39.18, 3 runs) | 7.72 (7.67–7.75, 3 runs) |
| unixfun/17 | 37.20 (37.18–37.23, 3 runs) | 7.64 (7.53–7.68, 3 runs) | 14.11 (14.05–14.14, 3 runs) | 37.60 (37.52–37.81, 3 runs) | 7.57 (7.55–7.58, 3 runs) |
| unixfun/18 | 2.52 (2.50–2.57, 3 runs) | 3.69 (3.68–3.71, 3 runs) | 12.78 (12.57–12.82, 3 runs) | 10.17 (10.16–10.18, 3 runs) | 3.70 (3.68–3.71, 3 runs) |
| unixfun/19 | 3.55 (3.54–3.63, 3 runs) | 3.71 (3.69–3.71, 3 runs) | 9.93 (9.93–9.96, 3 runs) | 9.80 (9.79–9.80, 3 runs) | 3.71 (3.67–3.74, 3 runs) |
| unixfun/2 | 59.74 (59.61–60.09, 3 runs) | 12.23 (12.12–12.28, 3 runs) | 18.72 (18.69–18.73, 3 runs) | 54.52 (54.49–54.53, 3 runs) | 12.17 (12.14–12.28, 3 runs) |
| unixfun/20 | 0.01 (0.01–0.03, 3 runs) | 0.60 (0.60–0.60, 3 runs) | 0.62 (0.62–0.62, 3 runs) | 0.58 (0.58–0.59, 3 runs) | 0.60 (0.59–0.60, 3 runs) |
| unixfun/21 | 214.47 (214.23–214.65, 3 runs) | 64.86 (64.61–64.88, 3 runs) | 73.94 (73.92–74.12, 3 runs) | 214.94 (214.80–215.56, 3 runs) | 63.63 (63.60–63.64, 3 runs) |
| unixfun/23 | 9.66 (9.65–9.81, 3 runs) | 4.71 (4.67–4.74, 3 runs) | 36.78 (36.72–36.94, 3 runs) | 11.09 (11.08–11.10, 3 runs) | 4.71 (4.62–4.75, 3 runs) |
| unixfun/24 | 7.32 (7.31–7.34, 3 runs) | 3.49 (3.49–3.53, 3 runs) | 16.10 (16.07–16.12, 3 runs) | 10.01 (10.01–10.03, 3 runs) | 3.51 (3.51–3.52, 3 runs) |
| unixfun/25 | 7.42 (7.38–7.44, 3 runs) | 3.55 (3.54–3.55, 3 runs) | 17.64 (17.55–17.64, 3 runs) | 10.07 (10.06–10.16, 3 runs) | 3.54 (3.51–3.57, 3 runs) |
| unixfun/26 | 11.85 (11.82–11.89, 3 runs) | 12.81 (12.59–13.06, 3 runs) | 32.44 (32.42–32.51, 3 runs) | 10.85 (10.83–10.85, 3 runs) | 12.66 (12.57–12.81, 3 runs) |
| unixfun/28 | 10.31 (10.31–10.34, 3 runs) | 11.54 (11.47–11.57, 3 runs) | 40.64 (40.62–40.77, 3 runs) | 11.44 (11.42–11.45, 3 runs) | 11.51 (11.46–11.53, 3 runs) |
| unixfun/29 | 8.08 (8.08–8.14, 3 runs) | 9.70 (9.70–9.73, 3 runs) | 17.30 (17.26–17.32, 3 runs) | 10.88 (10.85–10.93, 3 runs) | 9.72 (9.66–9.87, 3 runs) |
| unixfun/3 | 0.00 (0.00–0.00, 3 runs) | 0.48 (0.48–0.48, 3 runs) | 0.64 (0.64–0.67, 3 runs) | 0.61 (0.60–0.61, 3 runs) | 0.48 (0.48–0.48, 3 runs) |
| unixfun/30 | 15.17 (15.15–15.18, 3 runs) | 16.08 (15.88–16.09, 3 runs) | 39.14 (38.95–39.34, 3 runs) | 11.46 (11.44–11.48, 3 runs) | 16.01 (15.96–16.05, 3 runs) |
| unixfun/31 | 15.11 (15.08–15.13, 3 runs) | 16.09 (15.85–16.10, 3 runs) | 39.08 (38.86–39.21, 3 runs) | 11.62 (11.60–11.65, 3 runs) | 15.94 (15.82–15.97, 3 runs) |
| unixfun/32 | 4.13 (4.06–4.13, 3 runs) | 6.24 (6.12–6.32, 3 runs) | 10.53 (10.52–10.53, 3 runs) | 10.36 (10.35–10.38, 3 runs) | 6.26 (6.23–6.26, 3 runs) |
| unixfun/33 | 4.30 (4.20–4.64, 3 runs) | 6.23 (6.11–6.37, 3 runs) | 10.51 (10.50–10.54, 3 runs) | 10.36 (10.36–10.37, 3 runs) | 6.26 (6.18–6.85, 3 runs) |
| unixfun/34 | 0.01 (0.01–0.07, 3 runs) | 0.30 (0.30–0.30, 3 runs) | 1.13 (1.13–1.13, 3 runs) | 0.86 (0.85–0.87, 3 runs) | 0.30 (0.30–0.30, 3 runs) |
| unixfun/35 | 1.30 (1.27–1.44, 3 runs) | 3.55 (3.53–3.56, 3 runs) | 9.96 (9.95–9.96, 3 runs) | 9.93 (9.89–9.97, 3 runs) | 3.56 (3.56–3.62, 3 runs) |
| unixfun/36 | 11.47 (11.44–11.47, 3 runs) | 11.74 (11.73–11.82, 3 runs) | 11.22 (11.20–11.22, 3 runs) | 11.76 (11.75–11.77, 3 runs) | 11.77 (11.77–11.78, 3 runs) |
| unixfun/4 | 58.05 (57.91–58.06, 3 runs) | 11.44 (11.32–11.56, 3 runs) | 17.97 (17.95–17.98, 3 runs) | 58.45 (58.37–58.49, 3 runs) | 11.40 (11.38–11.41, 3 runs) |
| unixfun/5 | 7.80 (7.79–7.83, 3 runs) | 3.62 (3.57–3.77, 3 runs) | 10.09 (10.05–10.11, 3 runs) | 10.05 (10.04–10.05, 3 runs) | 3.62 (3.60–3.64, 3 runs) |
| unixfun/6 | 8.37 (8.35–8.45, 3 runs) | 3.99 (3.99–4.01, 3 runs) | 19.77 (19.76–19.81, 3 runs) | 10.41 (10.41–10.42, 3 runs) | 4.00 (3.98–4.00, 3 runs) |
| unixfun/7 | 12.14 (12.13–12.18, 3 runs) | 4.07 (3.99–4.09, 3 runs) | 13.29 (13.21–13.43, 3 runs) | 10.59 (10.57–10.59, 3 runs) | 4.02 (3.99–4.17, 3 runs) |
| unixfun/8 | 6.66 (6.46–6.86, 3 runs) | 4.33 (4.33–4.58, 3 runs) | 13.25 (13.22–13.28, 3 runs) | 10.76 (10.64–10.77, 3 runs) | 4.56 (4.18–5.98, 3 runs) |
| unixfun/9 | 5.32 (5.32–5.36, 3 runs) | 4.28 (4.25–4.34, 3 runs) | 13.65 (13.59–13.88, 3 runs) | 10.80 (10.79–10.81, 3 runs) | 4.40 (4.27–4.41, 3 runs) |
| weather/temp-analytics | 1302.70 (1301.74–1303.67, 2 runs) | 469.86 (468.69–471.03, 2 runs) | 1440.03 (1439.69–1440.36, 2 runs) | 1419.95 (1419.84–1420.06, 2 runs) | 476.55 (476.13–476.96, 2 runs) |
| weather/tuft-weather | 15.59 (15.49–15.70, 3 runs) | 16.54 (16.34–16.54, 3 runs) | 16.55 (16.49–16.56, 3 runs) | 16.50 (16.50–16.52, 3 runs) | 16.51 (16.46–16.57, 3 runs) |

## Appendix A6 (from the records): controls and run windows

| Record | When | Script | Start | End | VM load at start | VM load at end | Koala changed | Mac power check |
|---|---|---|---|---|---|---|---|---|
| results.jsonl | main | oneliners/nfa-regex | 2026-12-10 14:12:05 -0500 | 2026-12-10 16:18:02 -0500 | 1.23, 1.40, 1.27 | 15.94, 13.08, 7.68 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/top-n | 2026-12-10 16:18:02 -0500 | 2026-12-10 16:41:19 -0500 | 15.94, 13.08, 7.68 | 7.92, 4.52, 4.43 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/spell | 2026-12-10 16:41:19 -0500 | 2026-12-10 17:19:36 -0500 | 7.92, 4.52, 4.43 | 2.83, 4.37, 4.37 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/bi-grams | 2026-12-10 17:19:36 -0500 | 2026-12-10 18:19:14 -0500 | 2.83, 4.37, 4.37 | 1.41, 1.36, 1.45 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/sort-sort | 2026-12-10 18:19:14 -0500 | 2026-12-10 18:27:02 -0500 | 1.41, 1.36, 1.45 | 6.88, 3.40, 2.31 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/sort | 2026-12-10 13:30:19 -0500 | 2026-12-10 13:35:30 -0500 | 1.31, 0.88, 0.39 | 2.36, 2.10, 1.10 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/wf | 2026-12-10 13:35:30 -0500 | 2026-12-10 13:58:48 -0500 | 2.36, 2.10, 1.10 | 7.89, 4.18, 2.86 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/diff | 2026-12-10 13:58:48 -0500 | 2026-12-10 14:04:24 -0500 | 7.89, 4.18, 2.86 | 8.82, 6.66, 4.34 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/set-diff | 2026-12-10 14:04:24 -0500 | 2026-12-10 14:10:23 -0500 | 8.82, 6.66, 4.34 | 5.20, 5.83, 4.75 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/uniq-ips | 2026-12-10 14:10:23 -0500 | 2026-12-10 14:13:19 -0500 | 5.20, 5.83, 4.75 | 4.36, 4.64, 4.44 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/opt-parallel | 2026-12-10 14:13:19 -0500 | 2026-12-10 14:13:25 -0500 | 4.36, 4.64, 4.44 | 4.09, 4.58, 4.42 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/nfa-regex | 2026-12-10 14:17:45 -0500 | 2026-12-10 14:57:42 -0500 | 1.11, 1.34, 1.28 | 14.87, 11.52, 6.00 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/sort | 2026-12-10 14:57:42 -0500 | 2026-12-10 14:59:21 -0500 | 14.87, 11.52, 6.00 | 4.33, 8.78, 5.58 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/top-n | 2026-12-10 14:59:21 -0500 | 2026-12-10 15:06:53 -0500 | 4.33, 8.78, 5.58 | 1.54, 3.91, 4.45 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/wf | 2026-12-10 15:06:53 -0500 | 2026-12-10 15:14:25 -0500 | 1.54, 3.91, 4.45 | 1.48, 2.75, 3.71 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/spell | 2026-12-10 15:14:25 -0500 | 2026-12-10 15:26:36 -0500 | 1.48, 2.75, 3.71 | 2.34, 3.35, 3.61 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/diff | 2026-12-10 15:26:36 -0500 | 2026-12-10 15:28:21 -0500 | 2.34, 3.35, 3.61 | 4.58, 3.97, 3.81 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/bi-grams | 2026-12-10 15:28:21 -0500 | 2026-12-10 15:44:09 -0500 | 4.58, 3.97, 3.81 | 1.44, 1.54, 2.27 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/set-diff | 2026-12-10 15:44:09 -0500 | 2026-12-10 15:46:10 -0500 | 1.44, 1.54, 2.27 | 5.45, 3.07, 2.73 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/sort-sort | 2026-12-10 15:46:10 -0500 | 2026-12-10 15:48:32 -0500 | 5.45, 3.07, 2.73 | 2.32, 2.74, 2.66 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/uniq-ips | 2026-12-10 15:48:32 -0500 | 2026-12-10 15:49:27 -0500 | 2.32, 2.74, 2.66 | 2.22, 2.63, 2.62 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/opt-parallel | 2026-12-10 15:49:29 -0500 | 2026-12-10 15:49:30 -0500 | 2.22, 2.63, 2.62 | 2.22, 2.63, 2.62 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/1 | 2026-12-10 15:17:07 -0500 | 2026-12-10 15:22:18 -0500 | 1.01, 1.00, 1.06 | 5.28, 3.60, 2.17 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/2 | 2026-12-10 15:22:18 -0500 | 2026-12-10 15:27:32 -0500 | 5.28, 3.60, 2.17 | 7.12, 4.67, 2.97 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/3 | 2026-12-10 15:27:32 -0500 | 2026-12-10 15:34:07 -0500 | 7.12, 4.67, 2.97 | 6.30, 4.55, 3.40 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/4 | 2026-12-10 15:34:07 -0500 | 2026-12-10 15:39:14 -0500 | 6.30, 4.55, 3.40 | 5.46, 4.74, 3.79 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/5 | 2026-12-10 15:39:14 -0500 | 2026-12-10 15:46:56 -0500 | 5.46, 4.74, 3.79 | 2.75, 2.76, 3.15 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | analytics/nginx | 2026-12-10 15:46:56 -0500 | 2026-12-10 15:59:37 -0500 | 2.75, 2.76, 3.15 | 1.53, 1.57, 2.19 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/1 | 2026-12-10 15:24:13 -0500 | 2026-12-10 15:25:59 -0500 | 1.08, 1.04, 2.01 | 2.70, 1.72, 2.16 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/2 | 2026-12-10 15:25:59 -0500 | 2026-12-10 15:27:43 -0500 | 2.70, 1.72, 2.16 | 2.94, 2.16, 2.27 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/3 | 2026-12-10 15:27:43 -0500 | 2026-12-10 15:29:56 -0500 | 2.94, 2.16, 2.27 | 3.09, 2.67, 2.45 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/4 | 2026-12-10 15:29:56 -0500 | 2026-12-10 15:31:43 -0500 | 3.09, 2.67, 2.45 | 3.40, 3.06, 2.62 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/5 | 2026-12-10 15:31:43 -0500 | 2026-12-10 15:33:46 -0500 | 3.40, 3.06, 2.62 | 2.57, 2.85, 2.59 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | analytics/nginx | 2026-12-10 15:33:46 -0500 | 2026-12-10 15:37:12 -0500 | 2.57, 2.85, 2.59 | 1.53, 2.16, 2.36 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/2 | 2026-12-10 15:54:41 -0500 | 2026-12-10 16:03:04 -0500 | 2.98, 2.15, 2.36 | 4.18, 2.87, 2.55 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/5 | 2026-12-10 16:03:04 -0500 | 2026-12-10 16:04:58 -0500 | 4.18, 2.87, 2.55 | 5.10, 3.40, 2.77 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/8 | 2026-12-10 16:04:58 -0500 | 2026-12-10 16:07:02 -0500 | 5.10, 3.40, 2.77 | 7.82, 4.84, 3.37 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/11 | 2026-12-10 16:07:02 -0500 | 2026-12-10 16:10:20 -0500 | 7.82, 4.84, 3.37 | 14.44, 8.74, 5.15 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/14 | 2026-12-10 16:10:20 -0500 | 2026-12-10 16:32:43 -0500 | 14.44, 8.74, 5.15 | 5.98, 3.66, 3.52 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/17 | 2026-12-10 16:32:43 -0500 | 2026-12-10 16:37:57 -0500 | 5.98, 3.66, 3.52 | 4.92, 3.52, 3.42 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/20 | 2026-12-10 16:37:57 -0500 | 2026-12-10 16:38:07 -0500 | 4.92, 3.52, 3.42 | 4.32, 3.44, 3.39 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/24 | 2026-12-10 16:38:07 -0500 | 2026-12-10 16:40:12 -0500 | 4.32, 3.44, 3.39 | 3.10, 3.30, 3.34 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/28 | 2026-12-10 16:40:12 -0500 | 2026-12-10 16:44:33 -0500 | 3.10, 3.30, 3.34 | 6.53, 5.82, 4.41 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/31 | 2026-12-10 16:44:33 -0500 | 2026-12-10 16:49:31 -0500 | 6.53, 5.82, 4.41 | 6.73, 7.00, 5.33 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/34 | 2026-12-10 16:49:31 -0500 | 2026-12-10 16:49:40 -0500 | 6.73, 7.00, 5.33 | 5.92, 6.82, 5.29 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/1 | 2026-12-10 16:53:08 -0500 | 2026-12-10 16:55:27 -0500 | 2.18, 4.24, 4.54 | 4.29, 4.27, 4.50 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/4 | 2026-12-10 16:55:27 -0500 | 2026-12-10 17:03:20 -0500 | 4.29, 4.27, 4.50 | 4.31, 3.38, 3.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/7 | 2026-12-10 17:03:20 -0500 | 2026-12-10 17:05:34 -0500 | 4.31, 3.38, 3.90 | 4.64, 3.64, 3.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/10 | 2026-12-10 17:05:34 -0500 | 2026-12-10 17:08:32 -0500 | 4.64, 3.64, 3.91 | 13.41, 8.34, 5.67 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/13 | 2026-12-10 17:08:32 -0500 | 2026-12-10 17:10:33 -0500 | 13.41, 8.34, 5.67 | 7.04, 7.67, 5.75 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/16 | 2026-12-10 17:10:33 -0500 | 2026-12-10 17:15:57 -0500 | 7.04, 7.67, 5.75 | 2.84, 4.34, 4.83 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/19 | 2026-12-10 17:15:57 -0500 | 2026-12-10 17:17:30 -0500 | 2.84, 4.34, 4.83 | 3.26, 4.10, 4.70 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/23 | 2026-12-10 17:17:30 -0500 | 2026-12-10 17:20:53 -0500 | 3.26, 4.10, 4.70 | 7.37, 5.75, 5.20 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/26 | 2026-12-10 17:20:53 -0500 | 2026-12-10 17:25:01 -0500 | 7.37, 5.75, 5.20 | 3.93, 4.88, 4.98 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/30 | 2026-12-10 17:25:01 -0500 | 2026-12-10 17:30:00 -0500 | 3.93, 4.88, 4.98 | 6.83, 6.16, 5.46 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/33 | 2026-12-10 17:30:00 -0500 | 2026-12-10 17:31:56 -0500 | 6.83, 6.16, 5.46 | 4.82, 5.57, 5.32 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/36 | 2026-12-10 17:31:56 -0500 | 2026-12-10 17:34:51 -0500 | 4.82, 5.57, 5.32 | 2.01, 3.91, 4.72 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/3 | 2026-12-10 17:40:18 -0500 | 2026-12-10 17:40:26 -0500 | 1.53, 2.21, 3.71 | 1.49, 2.19, 3.70 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/6 | 2026-12-10 17:40:26 -0500 | 2026-12-10 17:42:50 -0500 | 1.49, 2.19, 3.70 | 4.91, 3.33, 3.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/9 | 2026-12-10 17:42:50 -0500 | 2026-12-10 17:44:47 -0500 | 4.91, 3.33, 3.91 | 9.42, 5.50, 4.63 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/12 | 2026-12-10 17:44:47 -0500 | 2026-12-10 17:52:38 -0500 | 9.42, 5.50, 4.63 | 8.66, 5.68, 4.88 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/15 | 2026-12-10 17:52:38 -0500 | 2026-12-10 17:54:27 -0500 | 8.66, 5.68, 4.88 | 6.05, 5.60, 4.94 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/18 | 2026-12-10 17:54:27 -0500 | 2026-12-10 17:56:07 -0500 | 6.05, 5.60, 4.94 | 4.68, 5.26, 4.88 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/21 | 2026-12-10 17:56:07 -0500 | 2026-12-10 18:27:44 -0500 | 4.68, 5.26, 4.88 | 3.36, 3.08, 2.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/25 | 2026-12-10 18:27:44 -0500 | 2026-12-10 18:29:57 -0500 | 3.36, 3.08, 2.91 | 3.84, 3.29, 3.00 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/29 | 2026-12-10 18:29:57 -0500 | 2026-12-10 18:32:52 -0500 | 3.84, 3.29, 3.00 | 4.66, 3.90, 3.29 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/32 | 2026-12-10 18:32:52 -0500 | 2026-12-10 18:34:46 -0500 | 4.66, 3.90, 3.29 | 4.53, 4.06, 3.41 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/35 | 2026-12-10 18:34:46 -0500 | 2026-12-10 18:36:13 -0500 | 4.53, 4.06, 3.41 | 4.29, 4.09, 3.48 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/1 | 2026-12-10 18:33:28 -0500 | 2026-12-10 18:34:19 -0500 | 2.47, 2.15, 2.05 | 2.46, 2.18, 2.07 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/3 | 2026-12-10 18:34:19 -0500 | 2026-12-10 18:34:22 -0500 | 2.46, 2.18, 2.07 | 2.43, 2.18, 2.07 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/5 | 2026-12-10 18:34:22 -0500 | 2026-12-10 18:35:07 -0500 | 2.43, 2.18, 2.07 | 3.42, 2.49, 2.18 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/7 | 2026-12-10 18:35:07 -0500 | 2026-12-10 18:35:58 -0500 | 3.42, 2.49, 2.18 | 3.98, 2.74, 2.28 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/9 | 2026-12-10 18:35:58 -0500 | 2026-12-10 18:36:44 -0500 | 3.98, 2.74, 2.28 | 8.46, 4.34, 2.86 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/11 | 2026-12-10 18:36:44 -0500 | 2026-12-10 18:37:42 -0500 | 8.46, 4.34, 2.86 | 6.35, 4.38, 2.95 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/13 | 2026-12-10 18:37:42 -0500 | 2026-12-10 18:38:28 -0500 | 6.35, 4.38, 2.95 | 5.23, 4.34, 3.01 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/15 | 2026-12-10 18:38:28 -0500 | 2026-12-10 18:39:11 -0500 | 5.23, 4.34, 3.01 | 4.96, 4.41, 3.09 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/17 | 2026-12-10 18:39:11 -0500 | 2026-12-10 18:40:55 -0500 | 4.96, 4.41, 3.09 | 3.02, 3.88, 3.04 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/19 | 2026-12-10 18:40:55 -0500 | 2026-12-10 18:41:34 -0500 | 3.02, 3.88, 3.04 | 2.77, 3.72, 3.02 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/21 | 2026-12-10 18:41:34 -0500 | 2026-12-10 18:51:12 -0500 | 2.77, 3.72, 3.02 | 1.33, 2.17, 2.55 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/24 | 2026-12-10 18:51:12 -0500 | 2026-12-10 18:52:00 -0500 | 1.33, 2.17, 2.55 | 1.90, 2.18, 2.53 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/26 | 2026-12-10 18:52:00 -0500 | 2026-12-10 18:53:22 -0500 | 1.90, 2.18, 2.53 | 4.34, 2.84, 2.73 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/29 | 2026-12-10 18:53:22 -0500 | 2026-12-10 18:54:21 -0500 | 4.34, 2.84, 2.73 | 5.34, 3.34, 2.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/31 | 2026-12-10 18:54:21 -0500 | 2026-12-10 18:55:56 -0500 | 5.34, 3.34, 2.91 | 7.13, 4.34, 3.31 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/33 | 2026-12-10 18:55:56 -0500 | 2026-12-10 18:56:39 -0500 | 7.13, 4.34, 3.31 | 5.19, 4.23, 3.32 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/35 | 2026-12-10 18:56:39 -0500 | 2026-12-10 18:57:16 -0500 | 5.19, 4.23, 3.32 | 4.43, 4.17, 3.33 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/2 | 2026-12-10 18:43:52 -0500 | 2026-12-10 18:46:30 -0500 | 2.31, 2.22, 2.74 | 2.54, 2.55, 2.78 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/4 | 2026-12-10 18:46:30 -0500 | 2026-12-10 18:49:03 -0500 | 2.54, 2.55, 2.78 | 2.22, 2.54, 2.74 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/6 | 2026-12-10 18:49:03 -0500 | 2026-12-10 18:49:59 -0500 | 2.12, 2.51, 2.73 | 3.29, 2.77, 2.81 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/8 | 2026-12-10 18:49:59 -0500 | 2026-12-10 18:50:43 -0500 | 3.29, 2.77, 2.81 | 3.94, 3.04, 2.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/10 | 2026-12-10 18:50:43 -0500 | 2026-12-10 18:51:36 -0500 | 3.94, 3.04, 2.90 | 3.64, 3.16, 2.95 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/12 | 2026-12-10 18:51:36 -0500 | 2026-12-10 18:54:08 -0500 | 3.64, 3.16, 2.95 | 3.57, 3.52, 3.12 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/14 | 2026-12-10 18:54:08 -0500 | 2026-12-10 19:00:38 -0500 | 3.57, 3.52, 3.12 | 1.92, 3.08, 3.06 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/16 | 2026-12-10 19:00:38 -0500 | 2026-12-10 19:02:26 -0500 | 1.92, 3.08, 3.06 | 2.43, 2.92, 3.00 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/18 | 2026-12-10 19:02:26 -0500 | 2026-12-10 19:03:06 -0500 | 2.43, 2.92, 3.00 | 3.30, 3.06, 3.04 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/20 | 2026-12-10 19:03:06 -0500 | 2026-12-10 19:03:10 -0500 | 3.30, 3.06, 3.04 | 3.11, 3.03, 3.03 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/23 | 2026-12-10 19:03:10 -0500 | 2026-12-10 19:04:25 -0500 | 3.11, 3.03, 3.03 | 5.34, 3.73, 3.27 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/25 | 2026-12-10 19:04:25 -0500 | 2026-12-10 19:05:16 -0500 | 5.34, 3.73, 3.27 | 3.91, 3.58, 3.25 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/28 | 2026-12-10 19:05:16 -0500 | 2026-12-10 19:06:44 -0500 | 3.91, 3.58, 3.25 | 6.01, 4.31, 3.54 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/30 | 2026-12-10 19:06:44 -0500 | 2026-12-10 19:08:19 -0500 | 6.01, 4.31, 3.54 | 6.29, 4.87, 3.81 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/32 | 2026-12-10 19:08:19 -0500 | 2026-12-10 19:09:03 -0500 | 6.29, 4.87, 3.81 | 5.38, 4.80, 3.83 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/34 | 2026-12-10 19:09:03 -0500 | 2026-12-10 19:09:07 -0500 | 5.38, 4.80, 3.83 | 5.03, 4.73, 3.81 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/36 | 2026-12-10 19:09:07 -0500 | 2026-12-10 19:10:00 -0500 | 5.03, 4.73, 3.81 | 3.48, 4.35, 3.74 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | weather/tuft-weather | 2026-12-10 20:50:41 -0500 | 2026-12-10 20:54:52 -0500 | 1.13, 1.31, 1.34 | 1.59, 1.43, 1.38 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | weather/tuft-weather | 2026-12-10 19:58:01 -0500 | 2026-12-10 20:01:24 -0500 | 1.46, 1.39, 1.45 | 1.31, 1.33, 1.41 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/comm | 2026-12-11 12:26:53 -0500 | 2026-12-11 12:29:06 -0500 | 0.93, 0.51, 0.21 | 1.17, 0.73, 0.33 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | analytics/ray-tracing | 2026-12-11 12:29:30 -0500 | 2026-12-11 12:45:01 -0500 | 0.85, 1.78, 11.69 | 2.11, 1.85, 5.37 | no | not checked per window here (see the sleep list) |

## Full run: output, what PaSh did, files written (timed repeats)

Printed output: every run of the script (timed and with the stand-in programs) the same as bash's run of the same repeat. State: what PaSh did in the first timed repeat. File check: timed rows of the 4 scripts that write files (bash wrote at least one).

| Source | Scripts | Printed output same as bash | Same as Koala's stored answer | PaSh ran a part in parallel | Fell back to plain bash | Other state | File check: same / not checked / different |
|---|---:|---:|---:|---:|---:|---|---|
| PaSh's own files | 55 | 55 of 55 | 10 of 46 | 47 of 55 | 7 of 55 | compiled, nothing split: 1 | 11 / 0 / 0 |
| Naive LLM, sed file v2 | 55 | 55 of 55 | 10 of 46 | 50 of 55 | 4 of 55 | compiled, nothing split: 1 | 11 / 0 / 0 |
| Caruca's files, PaSh grammar (all converted commands) | 55 | 46 of 55 | 8 of 46 | 34 of 55 | 20 of 55 | compiled, nothing split: 1 | 11 / 0 / 0 |
| PaSh's own files, second copy | 55 | 55 of 55 | 10 of 46 | 47 of 55 | 7 of 55 | compiled, nothing split: 1 | 11 / 0 / 0 |

All sources together, file check on timed rows: same 44, not checked 0, different 0, of 44. Different, by script: .
Plain bash matched Koala's stored answer in 10 of 46 scripts that have one.
Scripts whose recorded state differs between timed repeats: none.

## Full run: parts paired with PaSh's own files, the partial source


## Full run: commands gained and lost, per script (from the per-use records)

| Source | Command | Gained (scripts) | Lost (scripts) |
|---|---|---:|---:|
| Naive LLM, sed file v2 | `awk` | 6 | 0 |
| Naive LLM, sed file v2 | `cat` | 48 | 0 |
| Naive LLM, sed file v2 | `col` | 0 | 1 |
| Naive LLM, sed file v2 | `cut` | 2 | 0 |
| Naive LLM, sed file v2 | `grep` | 1 | 0 |
| Naive LLM, sed file v2 | `sed` | 1 | 0 |
| Naive LLM, sed file v2 | `sort` | 1 | 0 |
| Naive LLM, sed file v2 | `tr` | 3 | 0 |
| Caruca's files, PaSh grammar (all converted commands) | `cat` | 33 | 0 |
| Caruca's files, PaSh grammar (all converted commands) | `cut` | 1 | 11 |
| Caruca's files, PaSh grammar (all converted commands) | `grep` | 1 | 5 |
| Caruca's files, PaSh grammar (all converted commands) | `sed` | 7 | 6 |
| Caruca's files, PaSh grammar (all converted commands) | `sort` | 0 | 21 |
| Caruca's files, PaSh grammar (all converted commands) | `tr` | 3 | 7 |
| Caruca's files, PaSh grammar (all converted commands) | `uniq` | 2 | 0 |

Per command (all commands used inside a part): scripts using it, and scripts where PaSh's own files had it split: . 1/0, awk 9/0, bigrams_aux 1/0, cat 51/0, col 1/1, comm 4/0, cut 33/30, diff 1/0, export 1/0, find 1/0, fmt 2/0, grep 26/23, head 8/0, join 1/0, mawk 1/0, mkdir 2/0, mkfifo 2/0, printf 1/0, pure_func 1/0, python3 1/0, read 1/0, rm 3/0, sed 18/7, seq 1/0, sort 24/21, tail 3/0, tr 29/23, uniq 16/0, wc 6/0, xargs 1/0.

## Full run: time (median of the timed repeats; geometric means over scripts)

| Source | Scripts | Speed-up over bash | Time vs PaSh's own | Faster than PaSh's own by >10% | Slower than PaSh's own by >10% | Faster than bash by >10% | Slower than bash |
|---|---:|---:|---:|---:|---:|---:|---:|
| PaSh's own files | 55 | 1.36x | 1.00 | 0 of 55 | 0 of 55 | 33 of 55 | 21 of 55 |
| Naive LLM, sed file v2 | 55 | 0.71x | 1.93 | 2 of 55 | 46 of 55 | 21 of 55 | 33 of 55 |
| Caruca's files, PaSh grammar (all converted commands) | 55 | 0.63x | 2.15 | 3 of 55 | 40 of 55 | 6 of 55 | 44 of 55 |
| PaSh's own files, second copy | 55 | 1.36x | 1.00 | 0 of 55 | 0 of 55 | 32 of 55 | 21 of 55 |

Noise band (PaSh's own files, second copy against the first copy): 0.98 to 1.05, median 1.00; 0 of 55 scripts beyond 10%.

## Checks the script made on the records

| Check | Result | Detail |
|---|---|---|
| bash's own output is identical across all its runs | passed | 55 of 55 scripts; varying: none |
| the distinct parts are the same for every source (same texts, same count) | passed | PaSh's own files: 63; Naive LLM, sed file v2: 63; Caruca's files, PaSh grammar (all converted commands): 63 |
| each script sends the same sequence of part texts to PaSh under every source (repeat 1) | passed |  |
| the part count in results.jsonl equals the parts listed in regions.jsonl | **not passed** |  |
| the command uses are the same for every source (same part, same position) | passed | PaSh's own files: 343; Naive LLM, sed file v2: 343; Caruca's files, PaSh grammar (all converted commands): 343 |
| a use that appears in more than one launch of a script has the same result in each | passed | 0 differ |
| the commands split per use match the commands split per script in results.jsonl | **not passed** |  |
| PaSh split a use exactly when its files allowed a split PaSh can carry out | **not passed** | 723 of 726 uses in parts run in parallel agree; 3 differ: Naive LLM, sed file v2 fmt -w1; Naive LLM, sed file v2 fmt -w1; Naive LLM, sed file v2 awk '"{$1=$1};1"' |
| every instrumented repeat split the same uses as repeat 1 | passed | 1029 uses x sources, up to 1 repeats each; 0 vary |
| Naive LLM, sed file v2: a command line gets the same answer in every script that uses it | passed | 0 lines differ |
| Caruca's files, PaSh grammar (all converted commands): a command line gets the same answer in every script that uses it | passed | 0 lines differ |
| every script run is in the inventory | **not passed** | weather/temp-analytics |
| the commands the inventory lists equal the commands seen starting, per script | **not passed** | listed, not seen: [('oneliners/bi-grams', 'bigrams_aux'), ('oneliners/opt-parallel', 'mawk')]; seen, not listed: [('weather/temp-analytics', 'awk'), ('weather/temp-analytics', 'cat'), ('weather/temp-analytics', 'cut'), ('weather/temp-analytics', 'grep'), ('weather/temp-analytics', 'head'), ('weather/temp-analytics', 'sort'), ('weather/tuft-weather', '    }')] |
| Koala's checkout did not change during any run window | passed |  |
| no kept run window overlaps a Mac sleep, except windows whose affected rows were redone | passed | 0 of 106 windows overlap a sleep:  |
