# Numbers for the PaSh-suite report

Written by `count_report.py` from `rung5/merged`. Every rate is "a of b". Do not edit by hand; re-run the script.

- Scripts run: 63. Scripts whose plain-bash output is the same in every bash run (**N**): 63.
- Distinct parts sent to PaSh (**P**): 100. Command uses inside those parts (**U**): 422.
- Command uses that ran outside every part sent to PaSh (not in U): PaSh's own files 115, Naive LLM, sed file v2 115, Caruca's files, PaSh grammar (all converted commands) 115.

## Table 1: What PaSh did with each source's files

| Source | Output same as bash | Scripts with any part run in parallel | Parts run in parallel | Command uses split | Faster than bash |
|---|---|---:|---:|---:|---:|
| PaSh's own files (reference) | 63 of 63 | 47 of 63 | 48 of 100 | 148 of 422 | 10 of 63 (median speed-up 0.28x) |
| Naive LLM, sed file v2 | 63 of 63 | 50 of 63 | 53 of 100 | 237 of 422 | 9 of 63 (median speed-up 0.18x) |
| Caruca's files, PaSh grammar (all converted commands) | 53 of 63 — **wrong: oneliners/diff, oneliners/spell, unixfun/23, unixfun/26, unixfun/28, unixfun/29, unixfun/30, unixfun/31, unixfun/32, unixfun/33** | 33 of 63 | 33 of 100 | 133 of 422 | 2 of 63 (median speed-up 0.27x) |

## Table 2: Commands a source brings its own files for, and what PaSh did with them

| Source | Uses with the source's own files | … split with them | … the same uses split with PaSh's own files | Uses with PaSh's own files filled in | … result same as with PaSh's own | Uses with no files from anyone |
|---|---:|---:|---:|---:|---:|---:|
| Naive LLM, sed file v2 | 387 of 422 | 237 of 387 | 148 of 387 | 1 of 422 | 1 of 1 | 34 of 422 |
| Caruca's files, PaSh grammar (all converted commands) | 386 of 422 | 133 of 386 | 148 of 386 | 1 of 422 | 1 of 1 | 35 of 422 |


## Chart A data: the scripts' parts, compared with PaSh's own files

Reference, PaSh's own files: run in parallel 48 of 100; not 52 of 100.

| Source | Run in parallel with both | Only with this source | With neither | Only with PaSh's own files |
|---|---:|---:|---:|---:|
| Naive LLM, sed file v2 | 48 of 100 | 5 of 100 | 47 of 100 | 0 of 100 |
| Caruca's files, PaSh grammar (all converted commands) | 32 of 100 | 1 of 100 | 51 of 100 | 16 of 100 |

## Table 3: Every command where a source changed what PaSh did

| Command | Uses in the suite | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) | Output |
|---|---:|---:|---:|---:|---|
| `cat` | 68 | split 0 of 68 | **split 54 of 68** | **split 35 of 68** | Caruca's files, PaSh grammar (all converted commands): wrong in 10 scripts |
| `tr` | 56 | split 34 of 56 | **split 45 of 56** | **split 28 of 56** | Caruca's files, PaSh grammar (all converted commands): wrong in 8 scripts |
| `cut` | 55 | split 42 of 55 | **split 49 of 55** | **split 24 of 55** | Caruca's files, PaSh grammar (all converted commands): wrong in 4 scripts |
| `grep` | 50 | split 31 of 50 | **split 35 of 50** | **split 24 of 50** | Caruca's files, PaSh grammar (all converted commands): wrong in 7 scripts |
| `sort` | 49 | split 34 of 49 | **split 40 of 49** | **split 0 of 49** | Caruca's files, PaSh grammar (all converted commands): wrong in 2 scripts |
| `sed` | 31 | split 6 of 31 | **split 7 of 31** | **split 19 of 31** | Caruca's files, PaSh grammar (all converted commands): wrong in 8 scripts |
| `uniq` | 17 | split 0 of 17 | **split 0 of 17** | **split 2 of 17** | Caruca's files, PaSh grammar (all converted commands): wrong in 1 scripts |
| `awk` | 13 | split 0 of 13 | **split 7 of 13** | **split 0 of 13** | all same as bash |
| `head` | 10 | split 0 of 10 | **split 0 of 10** | **split 0 of 10** | all same as bash |
| `echo` | 7 | split 0 of 7 | split 0 of 7 | **split 0 of 7** | all same as bash |
| `tail` | 3 | split 0 of 3 | split 0 of 3 | **split 0 of 3** | all same as bash |
| `fmt` | 2 | split 0 of 2 | **split 0 of 2** | **split 0 of 2** | all same as bash |
| `col` | 1 | split 1 of 1 | **split 0 of 1** | split 1 of 1 | Caruca's files, PaSh grammar (all converted commands): wrong in 1 scripts |

The other 19 commands: every source gave the same result as PaSh's own files (mkdir, pure_func, export, wc, comm, join, rm, [[, mkfifo, ., bigrams_aux, diff, find, mawk, printf, python3, read, seq, xargs). Bold = differs from PaSh's own.

## Chart B data: time against PaSh's own files

Noise (PaSh's own files, second copy against the first copy): largest difference 1.3% over 63 scripts.

| Source | Script | Median s, PaSh's own files | Median s, this source | Output same as bash | Split choices differ |
|---|---|---:|---:|---|---|
| Naive LLM, sed file v2 | analytics/nginx | 3.05 | 3.08 | yes | no |
| Naive LLM, sed file v2 | analytics/pcaps | 125.87 | 125.65 | yes | no |
| Naive LLM, sed file v2 | analytics/ray-tracing | 0.96 | 1.00 | yes | yes |
| Naive LLM, sed file v2 | covid/1 | 8.36 | 15.65 | yes | yes |
| Naive LLM, sed file v2 | covid/2 | 8.57 | 15.94 | yes | yes |
| Naive LLM, sed file v2 | covid/3 | 8.99 | 16.49 | yes | yes |
| Naive LLM, sed file v2 | covid/4 | 4.67 | 15.44 | yes | yes |
| Naive LLM, sed file v2 | covid/5 | 21.04 | 16.00 | yes | yes |
| Naive LLM, sed file v2 | nlp/bigrams | 270.19 | 270.05 | yes | no |
| Naive LLM, sed file v2 | nlp/bigrams_appear_twice | 297.55 | 295.84 | yes | no |
| Naive LLM, sed file v2 | nlp/compare_exodus_genesis | 344.45 | 345.01 | yes | no |
| Naive LLM, sed file v2 | nlp/count_trigrams | 284.33 | 281.38 | yes | no |
| Naive LLM, sed file v2 | nlp/find_anagrams | 263.93 | 264.08 | yes | no |
| Naive LLM, sed file v2 | nlp/sort_words_by_num_of_syllables | 256.52 | 256.99 | yes | no |
| Naive LLM, sed file v2 | nlp/trigram_rec | 400.33 | 400.08 | yes | no |
| Naive LLM, sed file v2 | oneliners/bi-grams | 2.39 | 2.42 | yes | no |
| Naive LLM, sed file v2 | oneliners/comm | 0.36 | 0.40 | yes | no |
| Naive LLM, sed file v2 | oneliners/diff | 1.50 | 1.58 | yes | yes |
| Naive LLM, sed file v2 | oneliners/nfa-regex | 1.82 | 1.88 | yes | yes |
| Naive LLM, sed file v2 | oneliners/opt-parallel | 0.30 | 0.34 | yes | no |
| Naive LLM, sed file v2 | oneliners/set-diff | 1.32 | 1.40 | yes | yes |
| Naive LLM, sed file v2 | oneliners/sort | 0.65 | 0.81 | yes | yes |
| Naive LLM, sed file v2 | oneliners/sort-sort | 1.09 | 1.17 | yes | yes |
| Naive LLM, sed file v2 | oneliners/spell | 1.41 | 3.41 | yes | yes |
| Naive LLM, sed file v2 | oneliners/top-n | 1.31 | 1.70 | yes | yes |
| Naive LLM, sed file v2 | oneliners/uniq-ips | 0.60 | 0.73 | yes | yes |
| Naive LLM, sed file v2 | oneliners/wf | 1.30 | 1.70 | yes | yes |
| Naive LLM, sed file v2 | unixfun/1 | 0.53 | 0.61 | yes | yes |
| Naive LLM, sed file v2 | unixfun/10 | 1.36 | 1.71 | yes | yes |
| Naive LLM, sed file v2 | unixfun/11 | 1.36 | 1.72 | yes | yes |
| Naive LLM, sed file v2 | unixfun/12 | 1.11 | 1.45 | yes | yes |
| Naive LLM, sed file v2 | unixfun/13 | 0.63 | 0.71 | yes | yes |
| Naive LLM, sed file v2 | unixfun/14 | 1.38 | 1.18 | yes | yes |
| Naive LLM, sed file v2 | unixfun/15 | 0.57 | 0.67 | yes | yes |
| Naive LLM, sed file v2 | unixfun/16 | 1.03 | 1.10 | yes | yes |
| Naive LLM, sed file v2 | unixfun/17 | 1.13 | 1.21 | yes | yes |
| Naive LLM, sed file v2 | unixfun/18 | 0.57 | 0.94 | yes | yes |
| Naive LLM, sed file v2 | unixfun/19 | 0.70 | 0.71 | yes | yes |
| Naive LLM, sed file v2 | unixfun/2 | 0.82 | 0.91 | yes | yes |
| Naive LLM, sed file v2 | unixfun/20 | 0.60 | 0.62 | yes | yes |
| Naive LLM, sed file v2 | unixfun/21 | 1.32 | 1.61 | yes | yes |
| Naive LLM, sed file v2 | unixfun/23 | 0.92 | 1.89 | yes | yes |
| Naive LLM, sed file v2 | unixfun/24 | 0.52 | 0.83 | yes | yes |
| Naive LLM, sed file v2 | unixfun/25 | 0.52 | 0.85 | yes | yes |
| Naive LLM, sed file v2 | unixfun/26 | 0.85 | 1.51 | yes | yes |
| Naive LLM, sed file v2 | unixfun/28 | 1.17 | 1.89 | yes | yes |
| Naive LLM, sed file v2 | unixfun/29 | 0.59 | 0.85 | yes | yes |
| Naive LLM, sed file v2 | unixfun/3 | 0.48 | 0.64 | yes | yes |
| Naive LLM, sed file v2 | unixfun/30 | 0.90 | 1.45 | yes | yes |
| Naive LLM, sed file v2 | unixfun/31 | 0.90 | 1.46 | yes | yes |
| Naive LLM, sed file v2 | unixfun/32 | 0.60 | 0.79 | yes | yes |
| Naive LLM, sed file v2 | unixfun/33 | 0.60 | 0.78 | yes | yes |
| Naive LLM, sed file v2 | unixfun/34 | 0.30 | 1.14 | yes | yes |
| Naive LLM, sed file v2 | unixfun/35 | 0.57 | 0.66 | yes | yes |
| Naive LLM, sed file v2 | unixfun/36 | 0.41 | 1.12 | yes | yes |
| Naive LLM, sed file v2 | unixfun/4 | 1.06 | 1.14 | yes | yes |
| Naive LLM, sed file v2 | unixfun/5 | 0.58 | 0.66 | yes | yes |
| Naive LLM, sed file v2 | unixfun/6 | 0.76 | 1.10 | yes | yes |
| Naive LLM, sed file v2 | unixfun/7 | 0.58 | 0.96 | yes | yes |
| Naive LLM, sed file v2 | unixfun/8 | 0.63 | 1.00 | yes | yes |
| Naive LLM, sed file v2 | unixfun/9 | 0.80 | 1.16 | yes | yes |
| Naive LLM, sed file v2 | weather/temp-analytics | 1.65 | 1.69 | yes | yes |
| Naive LLM, sed file v2 | weather/tuft-weather | 8.22 | 8.33 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | analytics/nginx | 3.05 | 3.04 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | analytics/pcaps | 125.87 | 124.98 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | analytics/ray-tracing | 0.96 | 0.79 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/1 | 8.36 | 18.62 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/2 | 8.57 | 18.65 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/3 | 8.99 | 27.04 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/4 | 4.67 | 22.13 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | covid/5 | 21.04 | 21.02 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | nlp/bigrams | 270.19 | 270.05 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | nlp/bigrams_appear_twice | 297.55 | 295.36 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | nlp/compare_exodus_genesis | 344.45 | 344.28 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | nlp/count_trigrams | 284.33 | 281.60 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | nlp/find_anagrams | 263.93 | 264.03 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | nlp/sort_words_by_num_of_syllables | 256.52 | 257.03 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | nlp/trigram_rec | 400.33 | 400.04 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/bi-grams | 2.39 | 2.38 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/comm | 0.36 | 0.36 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/diff | 1.50 | 1.02 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/nfa-regex | 1.82 | 1.84 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/opt-parallel | 0.30 | 0.30 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/set-diff | 1.32 | 1.12 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/sort | 0.65 | 0.65 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/sort-sort | 1.09 | 0.61 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/spell | 1.41 | 2.49 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/top-n | 1.31 | 1.88 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/uniq-ips | 0.60 | 0.75 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | oneliners/wf | 1.30 | 1.88 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/1 | 0.53 | 0.58 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/10 | 1.36 | 0.41 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/11 | 1.36 | 0.42 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/12 | 1.11 | 0.78 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/13 | 0.63 | 0.68 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/14 | 1.38 | 1.62 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/15 | 0.57 | 0.63 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/16 | 1.03 | 0.64 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/17 | 1.13 | 0.62 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/18 | 0.57 | 0.63 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/19 | 0.70 | 0.75 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/2 | 0.82 | 0.96 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/20 | 0.60 | 0.59 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/21 | 1.32 | 2.27 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/23 | 0.92 | 0.83 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/24 | 0.52 | 0.63 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/25 | 0.52 | 0.63 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/26 | 0.85 | 0.78 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/28 | 1.17 | 1.12 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/29 | 0.59 | 0.81 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/3 | 0.48 | 0.61 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/30 | 0.90 | 1.22 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/31 | 0.90 | 1.33 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/32 | 0.60 | 0.68 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/33 | 0.60 | 0.68 | **no** | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/34 | 0.30 | 0.86 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/35 | 0.57 | 0.63 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/36 | 0.41 | 0.42 | yes | no |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/4 | 1.06 | 0.82 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/5 | 0.58 | 0.63 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/6 | 0.76 | 0.73 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/7 | 0.58 | 0.64 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/8 | 0.63 | 0.68 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | unixfun/9 | 0.80 | 0.78 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | weather/temp-analytics | 1.65 | 6.39 | yes | yes |
| Caruca's files, PaSh grammar (all converted commands) | weather/tuft-weather | 8.22 | 8.29 | yes | no |

## Chart C data: which of the suite's commands each source has files for

- PaSh's own files: 19 of 34 commands (cat, tr, cut, grep, sort, uniq, sed, head, awk, rm, tail, xargs, wc, comm, mkfifo, tee, col, diff, seq)
- Naive LLM, sed file v2: 25 of 34 commands (cat, tr, cut, grep, sort, uniq, sed, head, awk, rm, mkdir, mktemp, tail, xargs, ls, wc, comm, mkfifo, fmt, tee, col, diff, join, rev, seq)
- Caruca's files (both grammars): 26 of 34 commands (cat, tr, cut, grep, sort, uniq, sed, head, awk, rm, mktemp, tail, xargs, ls, paste, wc, comm, mkfifo, fmt, tee, col, diff, find, join, rev, seq)
- Files from nobody: 7 of 34 (basename, bigrams_aux, egrep, git, mawk, python3, tcpdump)
- Scripts using each command (of 63): cat 59, tr 36, cut 34, grep 34, sort 33, uniq 24, sed 21, head 16, awk 13, rm 13, mkdir 10, mktemp 10, basename 9, tail 8, xargs 8, ls 7, paste 6, wc 6, comm 4, mkfifo 3, fmt 2, tee 2, bigrams_aux 1, col 1, diff 1, egrep 1, find 1, git 1, join 1, mawk 1, python3 1, rev 1, seq 1, tcpdump 1

## Table 4: Next to the Caruca paper's PaSh check

Agreement with PaSh's own files on the suite's own command lines (each distinct command line for which the source has its own files and PaSh's own files exist):

| Source | Command lines | Same inputs and outputs | Same split decision | Commands with every line agreeing | Lines where PaSh's own files give no split answer (left out) | Of the disagreements: PaSh's own split only with a special merge step, source says no split | Lines where the source's files raised an error |
|---|---:|---:|---:|---:|---:|---:|---:|
| Naive LLM, sed file v2 | 166 | 150 of 152 | 88 of 92 | 3 of 8 | 74 | 0 | 1 |
| Caruca's files, PaSh grammar (all converted commands) | 159 | 132 of 152 | 67 of 92 | 1 of 8 | 67 | 6 | 0 |

| What was checked | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) |
|---|---:|---:|---:|
| Suite output identical with the files swapped in | 63 of 63 | 63 of 63 | 53 of 63 |
| Parts PaSh ran in parallel | 48 of 100 | 53 of 100 | 33 of 100 |
| Median speed-up against bash | 0.28x | 0.18x | 0.27x |

## Appendix A1: the scripts

| 2022 set | Koala group | Script | Path in Koala | Stands for | How close | Run here | Input bytes |
|---|---|---|---|---|---|---|---:|
| Classics | oneliners | nfa-regex | `~/koala/oneliners/scripts/nfa-regex.sh` | `~/pash/evaluation/benchmarks/oneliners/nfa-regex.sh` | same | yes | 10270060 |
| Classics | oneliners | sort | `~/koala/oneliners/scripts/sort.sh` | `~/pash/evaluation/benchmarks/oneliners/sort.sh` | same | yes | 30810180 |
| Classics | oneliners | top-n | `~/koala/oneliners/scripts/top-n.sh` | `~/pash/evaluation/benchmarks/oneliners/top-n.sh` | light edit: same pipeline with a stage added or swapped | yes | 30810180 |
| Classics | oneliners | wf | `~/koala/oneliners/scripts/wf.sh` | `~/pash/evaluation/benchmarks/oneliners/wf.sh` | light edit: same pipeline with a stage added or swapped | yes | 30810180 |
| Classics | oneliners | spell | `~/koala/oneliners/scripts/spell.sh` | `~/pash/evaluation/benchmarks/oneliners/spell.sh` | light edit: same pipeline with a stage added or swapped | yes | 30810180 |
| Classics | oneliners | diff | `~/koala/oneliners/scripts/diff.sh` | `~/pash/evaluation/benchmarks/oneliners/diff.sh` | same commands; input wiring or option spelling changed | yes | 30810180 |
| Classics | oneliners | bi-grams | `~/koala/oneliners/scripts/bi-grams.sh` | `~/pash/evaluation/benchmarks/oneliners/bi-grams.sh` | light edit: same pipeline with a stage added or swapped | yes | 30810180 |
| Classics | oneliners | set-diff | `~/koala/oneliners/scripts/set-diff.sh` | `~/pash/evaluation/benchmarks/oneliners/set-diff.sh` | same commands; input wiring or option spelling changed | yes | 30810180 |
| Classics | oneliners | sort-sort | `~/koala/oneliners/scripts/sort-sort.sh` | `~/pash/evaluation/benchmarks/oneliners/sort-sort.sh` | same | yes | 30810180 |
| – | oneliners | uniq-ips | `~/koala/oneliners/scripts/uniq-ips.sh` | – | new in Koala (no published original) | yes | 7096110 |
| – | oneliners | comm | `~/koala/oneliners/scripts/comm.sh` | – | new in Koala (no published original) | yes | 11432645 |
| – | oneliners | opt-parallel | `~/koala/oneliners/scripts/opt-parallel.sh` | – | new in Koala (no published original) | yes | 112699617 |
| Unix50 | unixfun | 1 | `~/koala/unixfun/scripts/1.sh` | `~/pash/evaluation/benchmarks/unix50/1.sh` | same | yes | 31450500 |
| Unix50 | unixfun | 2 | `~/koala/unixfun/scripts/2.sh` | `~/pash/evaluation/benchmarks/unix50/2.sh` | same | yes | 31450500 |
| Unix50 | unixfun | 3 | `~/koala/unixfun/scripts/3.sh` | `~/pash/evaluation/benchmarks/unix50/3.sh` | same | yes | 31450500 |
| Unix50 | unixfun | 4 | `~/koala/unixfun/scripts/4.sh` | `~/pash/evaluation/benchmarks/unix50/4.sh` | same | yes | 31450500 |
| Unix50 | unixfun | 5 | `~/koala/unixfun/scripts/5.sh` | `~/pash/evaluation/benchmarks/unix50/5.sh` | same | yes | 31435500 |
| Unix50 | unixfun | 6 | `~/koala/unixfun/scripts/6.sh` | `~/pash/evaluation/benchmarks/unix50/6.sh` | same | yes | 31456920 |
| Unix50 | unixfun | 7 | `~/koala/unixfun/scripts/7.sh` | `~/pash/evaluation/benchmarks/unix50/7.sh` | same | yes | 31450200 |
| Unix50 | unixfun | 8 | `~/koala/unixfun/scripts/8.sh` | `~/pash/evaluation/benchmarks/unix50/8.sh` | same | yes | 31450200 |
| Unix50 | unixfun | 9 | `~/koala/unixfun/scripts/9.sh` | `~/pash/evaluation/benchmarks/unix50/9.sh` | same | yes | 31450200 |
| Unix50 | unixfun | 10 | `~/koala/unixfun/scripts/10.sh` | `~/pash/evaluation/benchmarks/unix50/10.sh` | same | yes | 31450200 |
| Unix50 | unixfun | 11 | `~/koala/unixfun/scripts/11.sh` | `~/pash/evaluation/benchmarks/unix50/11.sh` | same | yes | 31450200 |
| Unix50 | unixfun | 12 | `~/koala/unixfun/scripts/12.sh` | `~/pash/evaluation/benchmarks/unix50/12.sh` | same | yes | 31450200 |
| Unix50 | unixfun | 13 | `~/koala/unixfun/scripts/13.sh` | `~/pash/evaluation/benchmarks/unix50/13.sh` | same | yes | 31457250 |
| Unix50 | unixfun | 14 | `~/koala/unixfun/scripts/14.sh` | `~/pash/evaluation/benchmarks/unix50/14.sh` | same | yes | 31456590 |
| Unix50 | unixfun | 15 | `~/koala/unixfun/scripts/15.sh` | `~/pash/evaluation/benchmarks/unix50/15.sh` | same | yes | 31452780 |
| Unix50 | unixfun | 16 | `~/koala/unixfun/scripts/16.sh` | `~/pash/evaluation/benchmarks/unix50/16.sh` | same | yes | 31452780 |
| Unix50 | unixfun | 17 | `~/koala/unixfun/scripts/17.sh` | `~/pash/evaluation/benchmarks/unix50/17.sh` | same | yes | 31452780 |
| Unix50 | unixfun | 18 | `~/koala/unixfun/scripts/18.sh` | `~/pash/evaluation/benchmarks/unix50/18.sh` | same | yes | 30451500 |
| Unix50 | unixfun | 19 | `~/koala/unixfun/scripts/19.sh` | `~/pash/evaluation/benchmarks/unix50/19.sh` | same | yes | 30451500 |
| Unix50 | unixfun | 20 | `~/koala/unixfun/scripts/20.sh` | `~/pash/evaluation/benchmarks/unix50/20.sh` | same | yes | 30451500 |
| Unix50 | unixfun | 21 | `~/koala/unixfun/scripts/21.sh` | `~/pash/evaluation/benchmarks/unix50/21.sh` | same | yes | 30451500 |
| Unix50 | unixfun | 23 | `~/koala/unixfun/scripts/23.sh` | `~/pash/evaluation/benchmarks/unix50/23.sh` | same | yes | 31456080 |
| Unix50 | unixfun | 24 | `~/koala/unixfun/scripts/24.sh` | `~/pash/evaluation/benchmarks/unix50/24.sh` | same | yes | 31455600 |
| Unix50 | unixfun | 25 | `~/koala/unixfun/scripts/25.sh` | `~/pash/evaluation/benchmarks/unix50/25.sh` | same | yes | 31457160 |
| Unix50 | unixfun | 26 | `~/koala/unixfun/scripts/26.sh` | `~/pash/evaluation/benchmarks/unix50/26.sh` | same | yes | 31457250 |
| Unix50 | unixfun | 28 | `~/koala/unixfun/scripts/28.sh` | `~/pash/evaluation/benchmarks/unix50/28.sh` | same | yes | 31457280 |
| Unix50 | unixfun | 29 | `~/koala/unixfun/scripts/29.sh` | `~/pash/evaluation/benchmarks/unix50/29.sh` | same | yes | 31454130 |
| Unix50 | unixfun | 30 | `~/koala/unixfun/scripts/30.sh` | `~/pash/evaluation/benchmarks/unix50/30.sh` | same | yes | 31457250 |
| Unix50 | unixfun | 31 | `~/koala/unixfun/scripts/31.sh` | `~/pash/evaluation/benchmarks/unix50/31.sh` | same | yes | 31457250 |
| Unix50 | unixfun | 32 | `~/koala/unixfun/scripts/32.sh` | `~/pash/evaluation/benchmarks/unix50/32.sh` | same | yes | 31393080 |
| Unix50 | unixfun | 33 | `~/koala/unixfun/scripts/33.sh` | `~/pash/evaluation/benchmarks/unix50/33.sh` | same | yes | 31393080 |
| Unix50 | unixfun | 34 | `~/koala/unixfun/scripts/34.sh` | `~/pash/evaluation/benchmarks/unix50/34.sh` | same | yes | 31393080 |
| Unix50 | unixfun | 35 | `~/koala/unixfun/scripts/35.sh` | `~/pash/evaluation/benchmarks/unix50/35.sh` | same | yes | 31425810 |
| Unix50 | unixfun | 36 | `~/koala/unixfun/scripts/36.sh` | `~/pash/evaluation/benchmarks/unix50/36.sh` | same | yes | 31425810 |
| COVID-mts | covid | 1 | `~/koala/covid/scripts/1.sh` | `~/pash/evaluation/benchmarks/analytics-mts/1.sh` | same commands; input wiring or option spelling changed | yes | 3589542298 |
| COVID-mts | covid | 2 | `~/koala/covid/scripts/2.sh` | `~/pash/evaluation/benchmarks/analytics-mts/2.sh` | same commands; input wiring or option spelling changed | yes | 3589542298 |
| COVID-mts | covid | 3 | `~/koala/covid/scripts/3.sh` | `~/pash/evaluation/benchmarks/analytics-mts/3.sh` | same commands; input wiring or option spelling changed | yes | 3589542298 |
| COVID-mts | covid | 4 | `~/koala/covid/scripts/4.sh` | `~/pash/evaluation/benchmarks/analytics-mts/4.sh` | same commands; input wiring or option spelling changed | yes | 3589542298 |
| COVID-mts | covid | 5 | `~/koala/covid/scripts/5.sh` | `~/pash/evaluation/benchmarks/analytics-mts/5.sh` | same commands; input wiring or option spelling changed | yes | 3589542298 |
| NLP | nlp | syllable_words_1 | `~/koala/nlp/scripts/syllable_words_1.sh` | `~/pash/evaluation/benchmarks/nlp/6_4.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | syllable_words_2 | `~/koala/nlp/scripts/syllable_words_2.sh` | `~/pash/evaluation/benchmarks/nlp/6_5.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | letter_words | `~/koala/nlp/scripts/letter_words.sh` | `~/pash/evaluation/benchmarks/nlp/6_2.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | bigrams_appear_twice | `~/koala/nlp/scripts/bigrams_appear_twice.sh` | `~/pash/evaluation/benchmarks/nlp/8.2_2.sh` | light edit: same pipeline with a stage added or swapped | yes | 1118570034 |
| NLP | nlp | bigrams | `~/koala/nlp/scripts/bigrams.sh` | `~/pash/evaluation/benchmarks/nlp/4_3.sh` | light edit: same pipeline with a stage added or swapped | yes | 1118570034 |
| NLP | nlp | compare_exodus_genesis | `~/koala/nlp/scripts/compare_exodus_genesis.sh` | `~/pash/evaluation/benchmarks/nlp/8.3_3.sh` | light edit: same pipeline with a stage added or swapped | yes | 1118570034 |
| NLP | nlp | count_consonant_seq | `~/koala/nlp/scripts/count_consonant_seq.sh` | `~/pash/evaluation/benchmarks/nlp/7_2.sh` | same commands; input wiring or option spelling changed | no | 1118570034 |
| NLP | nlp | count_morphs | `~/koala/nlp/scripts/count_morphs.sh` | `~/pash/evaluation/benchmarks/nlp/7_1.sh` | same commands; input wiring or option spelling changed | no | 1118570034 |
| NLP | nlp | count_trigrams | `~/koala/nlp/scripts/count_trigrams.sh` | `~/pash/evaluation/benchmarks/nlp/4_3b.sh` | light edit: same pipeline with a stage added or swapped | yes | 1118570034 |
| NLP | nlp | count_vowel_seq | `~/koala/nlp/scripts/count_vowel_seq.sh` | `~/pash/evaluation/benchmarks/nlp/2_2.sh` | same commands; input wiring or option spelling changed | no | 1118570034 |
| NLP | nlp | count_words | `~/koala/nlp/scripts/count_words.sh` | `~/pash/evaluation/benchmarks/nlp/1_1.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | find_anagrams | `~/koala/nlp/scripts/find_anagrams.sh` | `~/pash/evaluation/benchmarks/nlp/8.3_2.sh` | light edit: same pipeline with a stage added or swapped | yes | 1118570034 |
| NLP | nlp | merge_upper | `~/koala/nlp/scripts/merge_upper.sh` | `~/pash/evaluation/benchmarks/nlp/2_1.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | sort | `~/koala/nlp/scripts/sort.sh` | `~/pash/evaluation/benchmarks/nlp/3_1.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | sort_words_by_folding | `~/koala/nlp/scripts/sort_words_by_folding.sh` | `~/pash/evaluation/benchmarks/nlp/3_2.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | sort_words_by_num_of_syllables | `~/koala/nlp/scripts/sort_words_by_num_of_syllables.sh` | `~/pash/evaluation/benchmarks/nlp/8_1.sh` | light edit: same pipeline with a stage added or swapped | yes | 1118570034 |
| NLP | nlp | sort_words_by_rhyming | `~/koala/nlp/scripts/sort_words_by_rhyming.sh` | `~/pash/evaluation/benchmarks/nlp/3_3.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | trigram_rec | `~/koala/nlp/scripts/trigram_rec.sh` | `~/pash/evaluation/benchmarks/nlp/6_1.sh` | light edit: same pipeline with a stage added or swapped | yes | 1118570034 |
| NLP | nlp | uppercase_by_token | `~/koala/nlp/scripts/uppercase_by_token.sh` | `~/pash/evaluation/benchmarks/nlp/6_1_1.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | uppercase_by_type | `~/koala/nlp/scripts/uppercase_by_type.sh` | `~/pash/evaluation/benchmarks/nlp/6_1_2.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | verses_2om_3om_2instances | `~/koala/nlp/scripts/verses_2om_3om_2instances.sh` | `~/pash/evaluation/benchmarks/nlp/6_7.sh` | same commands; input wiring or option spelling changed | no | 1118570034 |
| NLP | nlp | vowel_sequencies_gr_1K | `~/koala/nlp/scripts/vowel_sequencies_gr_1K.sh` | `~/pash/evaluation/benchmarks/nlp/8.2_1.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| NLP | nlp | words_no_vowels | `~/koala/nlp/scripts/words_no_vowels.sh` | `~/pash/evaluation/benchmarks/nlp/6_3.sh` | light edit: same pipeline with a stage added or swapped | no | 1118570034 |
| AvgTemp | weather | max-temp | `~/koala/weather/scripts/temp-analytics.sh` | `~/pash/evaluation/benchmarks/max-temp/temp-analytics.sh` | same analysis; the download step (curl, gunzip) removed, input is a prepared file | no | – |
| – | weather | tuft-weather | `~/koala/weather/scripts/tuft-weather.sh` | – | new in Koala (no published original) | yes | 936125600 |
| WebIndex | web-search | web-index | `~/koala/web-search/scripts/engine.sh` | `~/pash/evaluation/benchmarks/web-index/web-index.sh` | rewritten: a crawl-and-index loop with Node.js helpers instead of one pipeline | no | – |
| FileEnc | file-mod | compress_files | `~/koala/file-mod/scripts/compress_files.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/compress_files.sh` | rewritten: gzip from standard input instead of zip on a file | no | – |
| FileEnc | file-mod | encrypt_files | `~/koala/file-mod/scripts/encrypt_files.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/encrypt_files.sh` | same tool and settings; reads standard input instead of a named file | no | – |
| MediaConv | file-mod | img_convert | `~/koala/file-mod/scripts/img_convert.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/img_convert.sh` | same tool and settings; reads standard input instead of a named file | no | – |
| MediaConv | file-mod | to_mp3 | `~/koala/file-mod/scripts/to_mp3.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/to_mp3.sh` | same tool and settings; reads standard input instead of a named file | no | – |
| – | file-mod | thumbnail_generation | `~/koala/file-mod/scripts/thumbnail_generation.sh` | – | new in Koala (no published original) | no | – |
| AurPkg | pkg | pacaur | `~/koala/pkg/scripts/pacaur.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/pacaur.sh` | same idea (fetch build file, build with makedeb); fetch source moved to Koala server, adds key fetch | no | – |
| ProgInf | pkg | proginf | `~/koala/pkg/scripts/proginf.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/proginf.sh` | same tool (mir-sa); package list now read from an index file | no | – |
| LogAnalysis | analytics | nginx | `~/koala/analytics/scripts/nginx.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/nginx.sh` | same pipelines; log now read from standard input through a temporary file | yes | 127701176 |
| LogAnalysis | analytics | pcaps | `~/koala/analytics/scripts/pcaps.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/pcap.sh` | same pipelines plus one more tcpdump query; capture read from standard input | yes | 1368377609 |
| – | analytics | port-scan | `~/koala/analytics/scripts/port-scan.sh` | – | new in Koala (no published original) | no | – |
| – | analytics | ray-tracing | `~/koala/analytics/scripts/ray-tracing.sh` | – | new in Koala (no published original) | yes | 63953451 |
| Genomics | bio | bio | `~/koala/bio/scripts/bio.sh` | `~/pash/evaluation/benchmarks/dependency_untangling/genomics.sh` | same samtools steps; restructured loop, system samtools instead of a bundled one | no | – |
| – | bio | data | `~/koala/bio/scripts/data.sh` | – | new in Koala (TERA-Seq reference preparation) | no | – |
| – | bio | run_dRNASeq | `~/koala/bio/scripts/run_dRNASeq.sh` | – | new in Koala (TERA-Seq) | no | – |
| – | bio | run_5TERA | `~/koala/bio/scripts/run_5TERA.sh` | – | new in Koala (TERA-Seq) | no | – |

## Appendix A3: why parts were not run in parallel

Distinct parts. Each cell: the same under PaSh's own files / only with this source.

| Reason | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) |
|---|---:|---:|---:|
| missing annotation | 41 / 0 | 30 / 0 | 31 / 0 |
| other: allowed by the files, not split by PaSh | 2 / 0 | 0 / 0 | 1 / 0 |
| other: not classified | 5 / 0 | 5 / 9 | 1 / 0 |
| other: nothing in this part can be split under this source's files | 1 / 0 | 0 / 0 | 0 / 0 |
| other: the source has files for a command, but they gave no answer | 0 / 0 | 0 / 0 | 0 / 10 |
| pash crash | 2 / 0 | 1 / 0 | 1 / 14 |
| refused by annotation | 0 / 0 | 0 / 1 | 0 / 8 |
| unsupported construct | 1 / 0 | 1 / 0 | 1 / 0 |
| parts considered | 100 | 100 | 100 |

Per execution (a loop's part counts once per pass). Each cell: the same under PaSh's own files / only with this source.

| Reason | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) |
|---|---:|---:|---:|
| missing annotation | 41 / 0 | 30 / 0 | 31 / 0 |
| other | 8 / 0 | 5 / 9 | 6 / 6 |
| pash crash | 2 / 0 | 1 / 0 | 1 / 14 |
| refused by annotation | 0 / 0 | 0 / 1 | 0 / 8 |
| unsupported construct | 1 / 0 | 1 / 0 | 1 / 0 |
| parts considered | 100 | 100 | 100 |

## Appendix A4: every use whose result differs from PaSh's own

| Script | Command line | PaSh's own files | Naive LLM, sed file v2 | Caruca's files, PaSh grammar (all converted commands) | Output same as bash |
|---|---|---|---|---|---|
| analytics/ray-tracing | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/ray_tracing_small/1.INFO"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| analytics/ray-tracing | `cut -c 7-` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| analytics/ray-tracing | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/outputs/ray_tracing_small/rays.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| analytics/ray-tracing | `sed -n '"/^590432,/p"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `sed '"s/T..:..:..//"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `cut -d '","' -f 1,3` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `sort -u` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `cut -d '","' -f 1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/1 | `awk '"{print $2,$1}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `sed '"s/T..:..:..//"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `cut -d '","' -f 3,1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `sort -u` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `cut -d '","' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `sort -k 1 -n` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/2 | `awk '"{print $2,$1}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `sed '"s/T\(..\):..:../,\1/"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `cut -d '","' -f 1,2,4` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `sort -u` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `cut -d '","' -f 3` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `sort -k 1 -n` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/3 | `awk '"{print $2,$1}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `sed '"s/T\(..\):..:../,\1/"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `cut -d '","' -f 1,2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `sort -u` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `cut -d '","' -f 1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/4 | `awk '"{print $2,$1}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| covid/5 | `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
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
| nlp/bigrams | `echo '"done"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| nlp/bigrams_appear_twice | `echo '"done"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| nlp/compare_exodus_genesis | `echo '"done"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| nlp/count_trigrams | `echo '"done"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| nlp/find_anagrams | `echo '"done"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| nlp/sort_words_by_num_of_syllables | `echo '"done"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| nlp/trigram_rec | `echo '"done"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/diff | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/diff | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/diff | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/diff | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/nfa-regex | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/10M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/set-diff | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/set-diff | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/set-diff | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/set-diff | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort-sort | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort-sort | `tr A-Z a-z` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort-sort | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/sort-sort | `sort -r` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/spell | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/spell | `col -bx` | split | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/spell | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/spell | `uniq` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| oneliners/top-n | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `tr -c '"A-Za-z"' '"[\n*]"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `grep -v '"^\s*$"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `tr A-Z a-z` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `sort -rn` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/top-n | `sed 100q` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/uniq-ips | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/logs-popcount-org_small.txt"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/uniq-ips | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/uniq-ips | `uniq` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `tr -c '"A-Za-z"' '"[\n*]"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `grep -v '"^\s*$"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `tr A-Z a-z` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| oneliners/wf | `sort -rn` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/1 | `cat ./inputs/1_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `cat ./inputs/4_30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `tr '" "' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `grep '"x"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `grep '"\."'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `cut -d '"."' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `grep '"[KQRBN]"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `cut -c 1-1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/10 | `sort -nr` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `cat ./inputs/4_30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `tr '" "' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `grep '"x"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `grep '"\."'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `cut -d '"."' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `cut -c 1-1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `tr '"[a-z]"' '"P"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/11 | `sort -nr` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `cat ./inputs/4_30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `tr '" "' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `grep '"\."'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `cut -d '"."' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `cut -c 1-1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `tr '"[a-z]"' '"P"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `sort -r` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `uniq` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `head -n 3` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/12 | `tail -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/13 | `cat ./inputs/5_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/14 | `cat ./inputs/6_30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/14 | `awk '"{print $2, $0}"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/14 | `sort -nr` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/14 | `cut -d '" "' -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/15 | `cat ./inputs/7_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `cat ./inputs/7_30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `cut -f 2` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `sort -n` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `sort -nr` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `head -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `tr -s '" "' '"\n"'` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/16 | `tail -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `cat ./inputs/7_30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `cut -f 4` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `sort -n` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `cut -c 3-3` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `uniq` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/17 | `sed 's/$/"0s"/'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/18 | `cat ./inputs/8_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/19 | `cat ./inputs/8_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/19 | `awk '"length <= 45"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/19 | `awk '"{$1=$1};1"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/2 | `cat ./inputs/1_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/2 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/20 | `cat ./inputs/8_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/21 | `cat ./inputs/8_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/21 | `tr -c '"[a-z][A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/21 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/23 | `cat ./inputs/9.1_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/23 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/24 | `cat ./inputs/9.2_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/24 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/25 | `cat ./inputs/9.3_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/25 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/26 | `cat ./inputs/9.4_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/26 | `sed 4d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/26 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `cat ./inputs/9.6_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `tr -c '"[A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/28 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `cat ./inputs/9.7_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `sed 2d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `sed 2d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `tr -c '"[A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/29 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/3 | `cat ./inputs/1_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/30 | `cat ./inputs/9.8_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `tr -c '"[a-z][A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `sed 2d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `sed 4d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `tr -c '"[A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/30 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `cat ./inputs/9.9_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `tr -c '"[a-z][A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 2d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 3d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `sed 5d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `tr -c '"[A-Z]"' '"\n"'` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/31 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/32 | `cat ./inputs/10_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/32 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/33 | `cat ./inputs/10_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/33 | `sed 1d` | whole | whole | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): **no** |
| unixfun/34 | `cat ./inputs/10_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `grep '"Bell"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `cut -f 2` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `head -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `fmt -w1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `cut -c 1-1` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/34 | `tr '"[A-Z]"' '"[a-z]"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/35 | `cat ./inputs/11_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `cat ./inputs/11_30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `cut -f 2` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `cut -d '" "' -f 1` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `sort` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `sort -nr` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `head -n 1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `fmt -w1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/36 | `sed 1d` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `cat ./inputs/1_30M.txt` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `cut -d '" "' -f 1` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `sort` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `uniq -c` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/4 | `sort -r` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/5 | `cat ./inputs/2_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/6 | `cat ./inputs/3_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/6 | `tr -d '"\n"'` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/7 | `cat ./inputs/4_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/8 | `cat ./inputs/4_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| unixfun/9 | `cat ./inputs/4_30M.txt` | whole | split | split | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `cut -c 89-92` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `grep -v 999` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `sort -n` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `head -n1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `cut -c 89-92` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `grep -v 999` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `sort -rn` | split | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `head -n1` | whole | whole | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `cut -c 89-92` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |
| weather/temp-analytics | `grep -v 999` | whole | split | whole | Naive LLM, sed file v2: yes, Caruca's files, PaSh grammar (all converted commands): yes |

Why the use was left whole, where it was:

- analytics/ray-tracing `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/ray_tracing_small/1.INFO"'`, PaSh's own files: no answer
- analytics/ray-tracing `cut -c 7-`, Caruca's files, PaSh grammar (all converted commands): allowed by the files, not split by PaSh
- analytics/ray-tracing `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/outputs/ray_tracing_small/rays.csv"'`, PaSh's own files: no answer
- analytics/ray-tracing `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/outputs/ray_tracing_small/rays.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- analytics/ray-tracing `sed -n '"/^590432,/p"'`, PaSh's own files: allowed by the files, not split by PaSh
- analytics/ray-tracing `sed -n '"/^590432,/p"'`, Naive LLM, sed file v2: allowed by the files, not split by PaSh
- analytics/ray-tracing `sed -n '"/^590432,/p"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- covid/1 `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, PaSh's own files: no answer
- covid/1 `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- covid/2 `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, PaSh's own files: no answer
- covid/2 `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- covid/3 `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, PaSh's own files: no answer
- covid/3 `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- covid/4 `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, PaSh's own files: no answer
- covid/4 `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- covid/5 `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, PaSh's own files: part not run in parallel
- covid/5 `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- nlp/bigrams `echo '"done"'`, PaSh's own files: part not run in parallel
- nlp/bigrams `echo '"done"'`, Naive LLM, sed file v2: part not run in parallel
- nlp/bigrams `echo '"done"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- nlp/bigrams_appear_twice `echo '"done"'`, PaSh's own files: part not run in parallel
- nlp/bigrams_appear_twice `echo '"done"'`, Naive LLM, sed file v2: part not run in parallel
- nlp/bigrams_appear_twice `echo '"done"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- nlp/compare_exodus_genesis `echo '"done"'`, PaSh's own files: part not run in parallel
- nlp/compare_exodus_genesis `echo '"done"'`, Naive LLM, sed file v2: part not run in parallel
- nlp/compare_exodus_genesis `echo '"done"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- nlp/count_trigrams `echo '"done"'`, PaSh's own files: part not run in parallel
- nlp/count_trigrams `echo '"done"'`, Naive LLM, sed file v2: part not run in parallel
- nlp/count_trigrams `echo '"done"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- nlp/find_anagrams `echo '"done"'`, PaSh's own files: part not run in parallel
- nlp/find_anagrams `echo '"done"'`, Naive LLM, sed file v2: part not run in parallel
- nlp/find_anagrams `echo '"done"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- nlp/sort_words_by_num_of_syllables `echo '"done"'`, PaSh's own files: part not run in parallel
- nlp/sort_words_by_num_of_syllables `echo '"done"'`, Naive LLM, sed file v2: part not run in parallel
- nlp/sort_words_by_num_of_syllables `echo '"done"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- nlp/trigram_rec `echo '"done"'`, PaSh's own files: part not run in parallel
- nlp/trigram_rec `echo '"done"'`, Naive LLM, sed file v2: part not run in parallel
- nlp/trigram_rec `echo '"done"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/diff `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, PaSh's own files: no answer
- oneliners/diff `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/diff `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, PaSh's own files: no answer
- oneliners/diff `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/nfa-regex `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/10M.txt`, PaSh's own files: no answer
- oneliners/set-diff `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, PaSh's own files: no answer
- oneliners/set-diff `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/set-diff `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, PaSh's own files: no answer
- oneliners/set-diff `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/sort `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, PaSh's own files: no answer
- oneliners/sort `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/sort-sort `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, PaSh's own files: no answer
- oneliners/sort-sort `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/sort-sort `tr A-Z a-z`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/sort-sort `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/sort-sort `sort -r`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/spell `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, PaSh's own files: no answer
- oneliners/spell `col -bx`, Naive LLM, sed file v2: file says no split
- oneliners/spell `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/spell `uniq`, PaSh's own files: file allows only a split PaSh has not implemented
- oneliners/spell `uniq`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- oneliners/top-n `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, PaSh's own files: no answer
- oneliners/top-n `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- oneliners/uniq-ips `cat '"/mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/logs-popcount-org_small.txt"'`, PaSh's own files: no answer
- oneliners/uniq-ips `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- oneliners/uniq-ips `uniq`, PaSh's own files: file allows only a split PaSh has not implemented
- oneliners/uniq-ips `uniq`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- oneliners/wf `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, PaSh's own files: no answer
- oneliners/wf `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `tr -c '"A-Za-z"' '"[\n*]"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `grep -v '"^\s*$"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `tr A-Z a-z`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- oneliners/wf `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- oneliners/wf `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- oneliners/wf `sort -rn`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/1 `cat ./inputs/1_30M.txt`, PaSh's own files: no answer
- unixfun/10 `cat ./inputs/4_30M.txt`, PaSh's own files: no answer
- unixfun/10 `cat ./inputs/4_30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- unixfun/11 `cat ./inputs/4_30M.txt`, PaSh's own files: no answer
- unixfun/11 `cat ./inputs/4_30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- unixfun/12 `cat ./inputs/4_30M.txt`, PaSh's own files: no answer
- unixfun/12 `cat ./inputs/4_30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- unixfun/13 `cat ./inputs/5_30M.txt`, PaSh's own files: no answer
- unixfun/14 `cat ./inputs/6_30M.txt`, PaSh's own files: no answer
- unixfun/14 `cat ./inputs/6_30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/14 `awk '"{print $2, $0}"'`, PaSh's own files: no answer
- unixfun/14 `awk '"{print $2, $0}"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/14 `sort -nr`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/14 `cut -d '" "' -f 2`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/15 `cat ./inputs/7_30M.txt`, PaSh's own files: no answer
- unixfun/16 `cat ./inputs/7_30M.txt`, PaSh's own files: no answer
- unixfun/16 `cat ./inputs/7_30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- unixfun/17 `cat ./inputs/7_30M.txt`, PaSh's own files: no answer
- unixfun/17 `cat ./inputs/7_30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `cut -f 4`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `sort -n`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `cut -c 3-3`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `uniq`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/17 `uniq`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/17 `uniq`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/17 `sed 's/$/"0s"/'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/18 `cat ./inputs/8_30M.txt`, PaSh's own files: no answer
- unixfun/19 `cat ./inputs/8_30M.txt`, PaSh's own files: no answer
- unixfun/19 `awk '"length <= 45"'`, PaSh's own files: no answer
- unixfun/19 `awk '"length <= 45"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/19 `awk '"{$1=$1};1"'`, PaSh's own files: no answer
- unixfun/19 `awk '"{$1=$1};1"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/2 `cat ./inputs/1_30M.txt`, PaSh's own files: no answer
- unixfun/2 `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/20 `cat ./inputs/8_30M.txt`, PaSh's own files: no answer
- unixfun/21 `cat ./inputs/8_30M.txt`, PaSh's own files: no answer
- unixfun/21 `tr -c '"[a-z][A-Z]"' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/21 `sort`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/23 `cat ./inputs/9.1_30M.txt`, PaSh's own files: no answer
- unixfun/23 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/24 `cat ./inputs/9.2_30M.txt`, PaSh's own files: no answer
- unixfun/24 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/25 `cat ./inputs/9.3_30M.txt`, PaSh's own files: no answer
- unixfun/25 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/26 `cat ./inputs/9.4_30M.txt`, PaSh's own files: no answer
- unixfun/26 `sed 4d`, PaSh's own files: file says no split
- unixfun/26 `sed 4d`, Naive LLM, sed file v2: file says no split
- unixfun/26 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/28 `cat ./inputs/9.6_30M.txt`, PaSh's own files: no answer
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
- unixfun/29 `cat ./inputs/9.7_30M.txt`, PaSh's own files: no answer
- unixfun/29 `sed 2d`, PaSh's own files: file says no split
- unixfun/29 `sed 2d`, Naive LLM, sed file v2: file says no split
- unixfun/29 `sed 2d`, PaSh's own files: file says no split
- unixfun/29 `sed 2d`, Naive LLM, sed file v2: file says no split
- unixfun/29 `tr -c '"[A-Z]"' '"\n"'`, Caruca's files, PaSh grammar (all converted commands): file says no split
- unixfun/29 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/3 `cat ./inputs/1_30M.txt`, PaSh's own files: no answer
- unixfun/30 `cat ./inputs/9.8_30M.txt`, PaSh's own files: no answer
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
- unixfun/31 `cat ./inputs/9.9_30M.txt`, PaSh's own files: no answer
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
- unixfun/32 `cat ./inputs/10_30M.txt`, PaSh's own files: no answer
- unixfun/32 `sed 1d`, PaSh's own files: file says no split
- unixfun/32 `sed 1d`, Naive LLM, sed file v2: file says no split
- unixfun/33 `cat ./inputs/10_30M.txt`, PaSh's own files: no answer
- unixfun/33 `sed 1d`, PaSh's own files: file says no split
- unixfun/33 `sed 1d`, Naive LLM, sed file v2: file says no split
- unixfun/34 `cat ./inputs/10_30M.txt`, PaSh's own files: part not run in parallel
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
- unixfun/35 `cat ./inputs/11_30M.txt`, PaSh's own files: no answer
- unixfun/36 `cat ./inputs/11_30M.txt`, PaSh's own files: part not run in parallel
- unixfun/36 `cat ./inputs/11_30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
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
- unixfun/4 `cat ./inputs/1_30M.txt`, PaSh's own files: no answer
- unixfun/4 `cat ./inputs/1_30M.txt`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/4 `cut -d '" "' -f 1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/4 `sort`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/4 `uniq -c`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/4 `uniq -c`, Naive LLM, sed file v2: file allows only a split PaSh has not implemented
- unixfun/4 `uniq -c`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/4 `sort -r`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- unixfun/5 `cat ./inputs/2_30M.txt`, PaSh's own files: no answer
- unixfun/6 `cat ./inputs/3_30M.txt`, PaSh's own files: no answer
- unixfun/6 `tr -d '"\n"'`, PaSh's own files: file allows only a split PaSh has not implemented
- unixfun/7 `cat ./inputs/4_30M.txt`, PaSh's own files: no answer
- unixfun/8 `cat ./inputs/4_30M.txt`, PaSh's own files: no answer
- unixfun/9 `cat ./inputs/4_30M.txt`, PaSh's own files: no answer
- weather/temp-analytics `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'`, PaSh's own files: no answer
- weather/temp-analytics `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `cut -c 89-92`, PaSh's own files: allowed by the files, not split by PaSh
- weather/temp-analytics `cut -c 89-92`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `grep -v 999`, PaSh's own files: allowed by the files, not split by PaSh
- weather/temp-analytics `grep -v 999`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `sort -n`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `head -n1`, PaSh's own files: no answer
- weather/temp-analytics `head -n1`, Naive LLM, sed file v2: file says no split
- weather/temp-analytics `head -n1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'`, PaSh's own files: no answer
- weather/temp-analytics `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `cut -c 89-92`, PaSh's own files: allowed by the files, not split by PaSh
- weather/temp-analytics `cut -c 89-92`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `grep -v 999`, PaSh's own files: allowed by the files, not split by PaSh
- weather/temp-analytics `grep -v 999`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `sort -rn`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `head -n1`, PaSh's own files: no answer
- weather/temp-analytics `head -n1`, Naive LLM, sed file v2: file says no split
- weather/temp-analytics `head -n1`, Caruca's files, PaSh grammar (all converted commands): part not run in parallel
- weather/temp-analytics `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'`, PaSh's own files: no answer
- weather/temp-analytics `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'`, Caruca's files, PaSh grammar (all converted commands): allowed by the files, not split by PaSh
- weather/temp-analytics `cut -c 89-92`, PaSh's own files: allowed by the files, not split by PaSh
- weather/temp-analytics `cut -c 89-92`, Caruca's files, PaSh grammar (all converted commands): allowed by the files, not split by PaSh
- weather/temp-analytics `grep -v 999`, PaSh's own files: allowed by the files, not split by PaSh
- weather/temp-analytics `grep -v 999`, Caruca's files, PaSh grammar (all converted commands): allowed by the files, not split by PaSh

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
| Naive LLM, sed file v2 | `awk -F '"\t"' '"{print $6}"' '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/tuft_weather.small.txt"'` | yes | allows a split | no answer |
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
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/ray_tracing_small"/*.INFO'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/ray_tracing_small/1.INFO"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/outputs/ray_tracing_small/rays.csv"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/logs-popcount-org_small.txt"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/10_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/11_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/1_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/2_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/3_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/4_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/5_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/6_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/7_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/8_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.1_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.2_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.3_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.4_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.6_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.7_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.8_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat ./inputs/9.9_30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/nginx-logs_small/log7` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/pcaps_small/wlan-ipadstartstop101.pcapng` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/10M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_inst-nlp1/nlp/inputs/pg-small/ynkgt10.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_inst-nlp2/nlp/inputs/pg-small/ynkgt10.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `cat /mmfs1~/t025/shadow_inst-nlp3/nlp/inputs/pg-small/ynkgt10.txt` | yes | allows a split | no answer |
| Naive LLM, sed file v2 | `col -bx` | yes | says no split | allows a split |
| Naive LLM, sed file v2 | `comm '"/mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/comm_small/file1"' '"/mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/comm_small/file2"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `comm -12 '"${yr_txt}"' -` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `comm -23 - /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/dict.txt` | yes | says no split | no answer |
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
| Naive LLM, sed file v2 | `grep '"And he said"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"Bell"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"UNIX"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"[A-Z]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"[KQRBN]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"\(.\).*\1\(.\).*\2\(.\).*\3\(.\).*\4"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"\."'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"\[RAY\]"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"print"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `grep '"the land of"'` | yes | allows a split | allows a split |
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
| Naive LLM, sed file v2 | `mkdir -p '"./outputs/bigrams/"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p '"./outputs/bigrams_appear_twice/"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p '"./outputs/count_trigrams/"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p '"./outputs/find_anagrams/"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p '"./outputs/sort_words_by_num_of_syllables/"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p '"./outputs/trigram_rec/"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p '"plots/${safe}"' '"${tmp_dir}"'` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p ./outputs/compare_exodus_genesis/` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p /mmfs1~/t025/shadow_inst-mixcovid/analytics/outputs/nginx_small` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkdir -p /mmfs1~/t025/shadow_inst-mixcovid/analytics/outputs/pcaps_small` | – | says no split | no files |
| Naive LLM, sed file v2 | `mkfifo s1 s2` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `rm -f '"${yr_txt}"' '"${max_y}"' '"${min_y}"' '"${j1}"' '"${j2}"'` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `rm s1 s2` | yes | says no split | no answer |
| Naive LLM, sed file v2 | `sed '"s/-99/NaN/g"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed '"s/T..:..:..//"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed '"s/T\(..\):..:../,\1/"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'` | **no** | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed '"s/[^[:print:]]//g"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed 's/$/"0s"/'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed -n '"/^590432,/p"'` | yes | allows a split | allows a split |
| Naive LLM, sed file v2 | `sed 100q` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 1d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 2d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 3d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 4d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 5d` | yes | says no split | says no split |
| Naive LLM, sed file v2 | `sed 5q` | yes | says no split | says no split |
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
| Caruca's files, PaSh grammar (all converted commands) | `awk -F '"\t"' '"{print $6}"' '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/tuft_weather.small.txt"'` | **no** | says no split | no answer |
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
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/ray_tracing_small"/*.INFO'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/ray_tracing_small/1.INFO"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/analytics/outputs/ray_tracing_small/rays.csv"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/logs-popcount-org_small.txt"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat '"/mmfs1~/t025/shadow_inst-mixcovid/weather/inputs/temperatures.small.txt"'` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/10_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/11_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/1_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/2_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/3_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/4_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/5_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/6_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/7_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/8_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.1_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.2_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.3_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.4_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.6_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.7_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.8_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat ./inputs/9.9_30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/nginx-logs_small/log7` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_inst-mixcovid/analytics/inputs/pcaps_small/wlan-ipadstartstop101.pcapng` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/10M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/30M.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_inst-nlp1/nlp/inputs/pg-small/ynkgt10.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_inst-nlp2/nlp/inputs/pg-small/ynkgt10.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `cat /mmfs1~/t025/shadow_inst-nlp3/nlp/inputs/pg-small/ynkgt10.txt` | yes | allows a split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `col -bx` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `comm '"/mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/comm_small/file1"' '"/mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/comm_small/file2"'` | yes | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `comm -12 '"${yr_txt}"' -` | **no** | says no split | no answer |
| Caruca's files, PaSh grammar (all converted commands) | `comm -23 - /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/dict.txt` | yes | says no split | no answer |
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
| Caruca's files, PaSh grammar (all converted commands) | `echo '"done"'` | – | says no split | no files |
| Caruca's files, PaSh grammar (all converted commands) | `find /mmfs1~/t025/shadow_inst-mixcovid/oneliners/inputs/chessdata_small -type f -name '"*.pgn"' -print0` | – | says no split | no files |
| Caruca's files, PaSh grammar (all converted commands) | `fmt -w1` | – | says no split | no files |
| Caruca's files, PaSh grammar (all converted commands) | `grep '" ${year}"' '"${formatted}"'` | yes | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"""'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"${city}"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"("'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"AT&T"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"And he said"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"Bell"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"UNIX"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"[A-Z]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"[KQRBN]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"\(.\).*\1\(.\).*\2\(.\).*\3\(.\).*\4"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"\."'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"\[RAY\]"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"print"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `grep '"the land of"'` | yes | allows a split | allows a split |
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
| Caruca's files, PaSh grammar (all converted commands) | `sed '"s/T\(..\):..:../,\1/"' '"/mmfs1~/t025/shadow_inst-mixcovid/covid/inputs/in_small.csv"'` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed '"s/[^[:print:]]//g"'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 's/$/"0s"/'` | yes | allows a split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed -n '"/^590432,/p"'` | **no** | says no split | allows a split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 100q` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 1d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 2d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 3d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 4d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 5d` | yes | allows a split | says no split |
| Caruca's files, PaSh grammar (all converted commands) | `sed 5q` | yes | allows a split | says no split |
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
|---|---:|---:|---:|---:|---|
| analytics/nginx | 2.20 (2.19–2.22, 3 runs) | 3.05 (3.03–3.06, 3 runs) | 3.08 (3.07–3.09, 3 runs) | 3.04 (3.03–3.04, 3 runs) | 3.03 (3.03–3.04, 3 runs) |
| analytics/pcaps | 119.81 (119.52–121.19, 3 runs) | 125.87 (125.07–126.47, 3 runs) | 125.65 (124.90–125.70, 3 runs) | 124.98 (124.52–125.14, 3 runs) | 125.65 (124.89–125.86, 3 runs) |
| analytics/ray-tracing | 0.01 (0.01–0.01, 3 runs) | 0.96 (0.96–0.96, 3 runs) | 1.00 (1.00–1.00, 3 runs) | 0.79 (0.78–0.79, 3 runs) | 0.96 (0.96–0.96, 3 runs) |
| covid/1 | 18.33 (18.29–18.40, 3 runs) | 8.36 (8.34–8.41, 3 runs) | 15.65 (15.63–15.66, 3 runs) | 18.62 (18.62–18.63, 3 runs) | 8.34 (8.32–8.44, 3 runs) |
| covid/2 | 18.37 (18.34–18.37, 3 runs) | 8.57 (8.56–8.57, 3 runs) | 15.94 (15.88–15.96, 3 runs) | 18.65 (18.62–19.47, 3 runs) | 8.60 (8.58–8.63, 3 runs) |
| covid/3 | 26.72 (26.67–26.77, 3 runs) | 8.99 (8.97–9.01, 3 runs) | 16.49 (16.46–16.50, 3 runs) | 27.04 (26.99–27.05, 3 runs) | 9.03 (8.96–9.05, 3 runs) |
| covid/4 | 21.51 (21.46–21.54, 3 runs) | 4.67 (4.63–4.68, 3 runs) | 15.44 (15.43–15.46, 3 runs) | 22.13 (21.77–22.42, 3 runs) | 4.64 (4.63–4.67, 3 runs) |
| covid/5 | 20.70 (20.67–21.09, 3 runs) | 21.04 (20.98–21.08, 3 runs) | 16.00 (15.94–16.10, 3 runs) | 21.02 (21.00–21.03, 3 runs) | 21.02 (20.99–21.09, 3 runs) |
| nlp/bigrams | 86.64 (86.64–86.64, 1 runs) | 270.19 (270.19–270.19, 1 runs) | 270.05 (270.05–270.05, 1 runs) | 270.05 (270.05–270.05, 1 runs) | 270.70 (270.70–270.70, 1 runs) |
| nlp/bigrams_appear_twice | 111.15 (111.15–111.15, 1 runs) | 297.55 (297.55–297.55, 1 runs) | 295.84 (295.84–295.84, 1 runs) | 295.36 (295.36–295.36, 1 runs) | 295.75 (295.75–295.75, 1 runs) |
| nlp/compare_exodus_genesis | 159.17 (159.17–159.17, 1 runs) | 344.45 (344.45–344.45, 1 runs) | 345.01 (345.01–345.01, 1 runs) | 344.28 (344.28–344.28, 1 runs) | 344.32 (344.32–344.32, 1 runs) |
| nlp/count_trigrams | 96.70 (96.70–96.70, 1 runs) | 284.33 (284.33–284.33, 1 runs) | 281.38 (281.38–281.38, 1 runs) | 281.60 (281.60–281.60, 1 runs) | 285.00 (285.00–285.00, 1 runs) |
| nlp/find_anagrams | 82.28 (82.28–82.28, 1 runs) | 263.93 (263.93–263.93, 1 runs) | 264.08 (264.08–264.08, 1 runs) | 264.03 (264.03–264.03, 1 runs) | 264.30 (264.30–264.30, 1 runs) |
| nlp/sort_words_by_num_of_syllables | 72.82 (72.82–72.82, 1 runs) | 256.52 (256.52–256.52, 1 runs) | 256.99 (256.99–256.99, 1 runs) | 257.03 (257.03–257.03, 1 runs) | nan (nan–nan, 1 runs) |
| nlp/trigram_rec | 34.96 (34.96–34.96, 1 runs) | 400.33 (400.33–400.33, 1 runs) | 400.08 (400.08–400.08, 1 runs) | 400.04 (400.04–400.04, 1 runs) | 399.45 (399.45–399.45, 1 runs) |
| oneliners/bi-grams | 2.00 (2.00–2.00, 3 runs) | 2.39 (2.39–2.39, 3 runs) | 2.42 (2.42–2.42, 3 runs) | 2.38 (2.38–2.38, 3 runs) | 2.38 (2.38–2.39, 3 runs) |
| oneliners/comm | 0.06 (0.06–0.06, 3 runs) | 0.36 (0.36–0.36, 3 runs) | 0.40 (0.40–0.40, 3 runs) | 0.36 (0.36–0.36, 3 runs) | 0.36 (0.36–0.36, 3 runs) |
| oneliners/diff | 0.43 (0.43–0.43, 3 runs) | 1.50 (1.50–1.51, 3 runs) | 1.58 (1.58–1.58, 3 runs) | 1.02 (1.02–1.02, 3 runs) | 1.51 (1.51–1.51, 3 runs) |
| oneliners/nfa-regex | 20.02 (20.00–20.04, 3 runs) | 1.82 (1.81–1.82, 3 runs) | 1.88 (1.87–1.88, 3 runs) | 1.84 (1.84–1.84, 3 runs) | 1.82 (1.81–1.85, 3 runs) |
| oneliners/opt-parallel | 0.00 (0.00–0.00, 3 runs) | 0.30 (0.30–0.30, 3 runs) | 0.34 (0.33–0.34, 3 runs) | 0.30 (0.30–0.31, 3 runs) | 0.30 (0.30–0.30, 3 runs) |
| oneliners/set-diff | 0.45 (0.45–0.45, 3 runs) | 1.32 (1.32–1.33, 3 runs) | 1.40 (1.40–1.40, 3 runs) | 1.12 (1.12–1.13, 3 runs) | 1.32 (1.32–1.33, 3 runs) |
| oneliners/sort | 0.21 (0.21–0.21, 3 runs) | 0.65 (0.64–0.65, 3 runs) | 0.81 (0.81–0.81, 3 runs) | 0.65 (0.65–0.69, 3 runs) | 0.64 (0.64–0.65, 3 runs) |
| oneliners/sort-sort | 0.31 (0.31–0.31, 3 runs) | 1.09 (1.09–1.09, 3 runs) | 1.17 (1.17–1.18, 3 runs) | 0.61 (0.61–0.61, 3 runs) | 1.09 (1.09–1.09, 3 runs) |
| oneliners/spell | 2.63 (2.63–2.65, 3 runs) | 1.41 (1.41–1.41, 3 runs) | 3.41 (3.33–3.61, 3 runs) | 2.49 (2.49–2.50, 3 runs) | 1.40 (1.40–1.41, 3 runs) |
| oneliners/top-n | 1.57 (1.57–1.60, 3 runs) | 1.31 (1.31–1.31, 3 runs) | 1.70 (1.70–1.71, 3 runs) | 1.88 (1.87–1.88, 3 runs) | 1.30 (1.30–1.30, 3 runs) |
| oneliners/uniq-ips | 0.13 (0.13–0.13, 3 runs) | 0.60 (0.60–0.60, 3 runs) | 0.73 (0.73–0.74, 3 runs) | 0.75 (0.75–0.75, 3 runs) | 0.60 (0.60–0.60, 3 runs) |
| oneliners/wf | 1.57 (1.57–1.58, 3 runs) | 1.30 (1.30–1.30, 3 runs) | 1.70 (1.70–1.71, 3 runs) | 1.88 (1.88–1.88, 3 runs) | 1.30 (1.30–1.31, 3 runs) |
| unixfun/1 | 0.09 (0.09–0.10, 3 runs) | 0.53 (0.53–0.53, 3 runs) | 0.61 (0.61–0.62, 3 runs) | 0.58 (0.57–0.58, 3 runs) | 0.53 (0.53–0.54, 3 runs) |
| unixfun/10 | 0.10 (0.10–0.10, 3 runs) | 1.36 (1.36–1.37, 3 runs) | 1.71 (1.70–1.72, 3 runs) | 0.41 (0.41–0.41, 3 runs) | 1.36 (1.35–1.36, 3 runs) |
| unixfun/11 | 0.11 (0.11–0.11, 3 runs) | 1.36 (1.36–1.37, 3 runs) | 1.72 (1.72–1.72, 3 runs) | 0.42 (0.42–0.42, 3 runs) | 1.36 (1.35–1.37, 3 runs) |
| unixfun/12 | 0.48 (0.47–0.48, 3 runs) | 1.11 (1.10–1.11, 3 runs) | 1.45 (1.45–1.46, 3 runs) | 0.78 (0.78–0.78, 3 runs) | 1.11 (1.11–1.12, 3 runs) |
| unixfun/13 | 0.05 (0.05–0.06, 3 runs) | 0.63 (0.63–0.63, 3 runs) | 0.71 (0.71–0.72, 3 runs) | 0.68 (0.68–0.69, 3 runs) | 0.63 (0.62–0.63, 3 runs) |
| unixfun/14 | 1.31 (1.31–1.32, 3 runs) | 1.38 (1.38–1.38, 3 runs) | 1.18 (1.18–1.20, 3 runs) | 1.62 (1.62–1.62, 3 runs) | 1.38 (1.38–1.39, 3 runs) |
| unixfun/15 | 0.08 (0.08–0.08, 3 runs) | 0.57 (0.57–0.57, 3 runs) | 0.67 (0.67–0.67, 3 runs) | 0.63 (0.63–0.63, 3 runs) | 0.57 (0.57–0.58, 3 runs) |
| unixfun/16 | 0.33 (0.33–0.34, 3 runs) | 1.03 (1.02–1.03, 3 runs) | 1.10 (1.10–1.11, 3 runs) | 0.64 (0.64–0.64, 3 runs) | 1.03 (1.02–1.03, 3 runs) |
| unixfun/17 | 0.31 (0.31–0.31, 3 runs) | 1.13 (1.13–1.14, 3 runs) | 1.21 (1.21–1.21, 3 runs) | 0.62 (0.62–0.62, 3 runs) | 1.13 (1.13–1.13, 3 runs) |
| unixfun/18 | 0.03 (0.03–0.03, 3 runs) | 0.57 (0.57–0.57, 3 runs) | 0.94 (0.94–0.95, 3 runs) | 0.63 (0.63–0.63, 3 runs) | 0.57 (0.57–0.57, 3 runs) |
| unixfun/19 | 0.04 (0.04–0.04, 3 runs) | 0.70 (0.70–0.70, 3 runs) | 0.71 (0.71–0.72, 3 runs) | 0.75 (0.75–0.76, 3 runs) | 0.70 (0.70–0.70, 3 runs) |
| unixfun/2 | 0.53 (0.53–0.53, 3 runs) | 0.82 (0.82–0.82, 3 runs) | 0.91 (0.91–0.91, 3 runs) | 0.96 (0.95–0.96, 3 runs) | 0.82 (0.82–0.82, 3 runs) |
| unixfun/20 | 0.01 (0.01–0.01, 3 runs) | 0.60 (0.60–0.62, 3 runs) | 0.62 (0.62–0.62, 3 runs) | 0.59 (0.59–0.59, 3 runs) | 0.60 (0.60–0.61, 3 runs) |
| unixfun/21 | 1.83 (1.82–1.83, 3 runs) | 1.32 (1.32–1.34, 3 runs) | 1.61 (1.61–1.61, 3 runs) | 2.27 (2.27–2.27, 3 runs) | 1.32 (1.32–1.33, 3 runs) |
| unixfun/23 | 0.10 (0.10–0.10, 3 runs) | 0.92 (0.92–0.93, 3 runs) | 1.89 (1.89–1.89, 3 runs) | 0.83 (0.82–0.83, 3 runs) | 0.93 (0.91–0.94, 3 runs) |
| unixfun/24 | 0.08 (0.08–0.08, 3 runs) | 0.52 (0.52–0.53, 3 runs) | 0.83 (0.83–0.84, 3 runs) | 0.63 (0.63–0.63, 3 runs) | 0.52 (0.52–0.52, 3 runs) |
| unixfun/25 | 0.08 (0.08–0.08, 3 runs) | 0.52 (0.52–0.52, 3 runs) | 0.85 (0.85–0.85, 3 runs) | 0.63 (0.63–0.63, 3 runs) | 0.52 (0.52–0.52, 3 runs) |
| unixfun/26 | 0.12 (0.12–0.12, 3 runs) | 0.85 (0.85–0.85, 3 runs) | 1.51 (1.51–1.51, 3 runs) | 0.78 (0.78–0.79, 3 runs) | 0.85 (0.85–0.85, 3 runs) |
| unixfun/28 | 0.11 (0.11–0.11, 3 runs) | 1.17 (1.17–1.17, 3 runs) | 1.89 (1.89–1.89, 3 runs) | 1.12 (1.11–1.12, 3 runs) | 1.17 (1.17–1.17, 3 runs) |
| unixfun/29 | 0.08 (0.08–0.08, 3 runs) | 0.59 (0.59–0.59, 3 runs) | 0.85 (0.85–0.85, 3 runs) | 0.81 (0.81–0.81, 3 runs) | 0.59 (0.58–0.59, 3 runs) |
| unixfun/3 | 0.00 (0.00–0.01, 3 runs) | 0.48 (0.48–0.48, 3 runs) | 0.64 (0.64–0.65, 3 runs) | 0.61 (0.61–0.61, 3 runs) | 0.48 (0.48–0.48, 3 runs) |
| unixfun/30 | 0.15 (0.15–0.15, 3 runs) | 0.90 (0.90–0.90, 3 runs) | 1.45 (1.45–1.46, 3 runs) | 1.22 (1.22–1.23, 3 runs) | 0.90 (0.90–0.90, 3 runs) |
| unixfun/31 | 0.16 (0.15–0.16, 3 runs) | 0.90 (0.90–0.91, 3 runs) | 1.46 (1.45–1.46, 3 runs) | 1.33 (1.33–1.33, 3 runs) | 0.90 (0.90–0.90, 3 runs) |
| unixfun/32 | 0.04 (0.04–0.04, 3 runs) | 0.60 (0.60–0.60, 3 runs) | 0.79 (0.79–0.79, 3 runs) | 0.68 (0.68–0.68, 3 runs) | 0.60 (0.60–0.61, 3 runs) |
| unixfun/33 | 0.04 (0.04–0.04, 3 runs) | 0.60 (0.60–0.60, 3 runs) | 0.78 (0.78–0.79, 3 runs) | 0.68 (0.68–0.68, 3 runs) | 0.60 (0.60–0.60, 3 runs) |
| unixfun/34 | 0.01 (0.01–0.01, 3 runs) | 0.30 (0.30–0.30, 3 runs) | 1.14 (1.14–1.14, 3 runs) | 0.86 (0.86–0.86, 3 runs) | 0.30 (0.30–0.30, 3 runs) |
| unixfun/35 | 0.02 (0.02–0.02, 3 runs) | 0.57 (0.57–0.57, 3 runs) | 0.66 (0.66–0.66, 3 runs) | 0.63 (0.63–0.63, 3 runs) | 0.57 (0.57–0.57, 3 runs) |
| unixfun/36 | 0.12 (0.12–0.12, 3 runs) | 0.41 (0.41–0.42, 3 runs) | 1.12 (1.11–1.12, 3 runs) | 0.42 (0.42–0.42, 3 runs) | 0.42 (0.41–0.42, 3 runs) |
| unixfun/4 | 0.51 (0.51–0.51, 3 runs) | 1.06 (1.06–1.07, 3 runs) | 1.14 (1.14–1.15, 3 runs) | 0.82 (0.81–0.82, 3 runs) | 1.06 (1.06–1.08, 3 runs) |
| unixfun/5 | 0.08 (0.08–0.08, 3 runs) | 0.58 (0.57–0.58, 3 runs) | 0.66 (0.66–0.66, 3 runs) | 0.63 (0.63–0.63, 3 runs) | 0.57 (0.57–0.58, 3 runs) |
| unixfun/6 | 0.09 (0.09–0.09, 3 runs) | 0.76 (0.76–0.76, 3 runs) | 1.10 (1.10–1.10, 3 runs) | 0.73 (0.73–0.73, 3 runs) | 0.76 (0.76–0.76, 3 runs) |
| unixfun/7 | 0.12 (0.12–0.12, 3 runs) | 0.58 (0.58–0.58, 3 runs) | 0.96 (0.95–0.96, 3 runs) | 0.64 (0.64–0.64, 3 runs) | 0.58 (0.58–0.58, 3 runs) |
| unixfun/8 | 0.06 (0.06–0.06, 3 runs) | 0.63 (0.63–0.63, 3 runs) | 1.00 (1.00–1.00, 3 runs) | 0.68 (0.68–0.69, 3 runs) | 0.63 (0.63–0.63, 3 runs) |
| unixfun/9 | 0.06 (0.06–0.06, 3 runs) | 0.80 (0.79–0.80, 3 runs) | 1.16 (1.13–1.16, 3 runs) | 0.78 (0.78–0.78, 3 runs) | 0.80 (0.79–0.81, 3 runs) |
| weather/temp-analytics | 5.61 (5.61–5.63, 3 runs) | 1.65 (1.65–1.66, 3 runs) | 1.69 (1.69–1.70, 3 runs) | 6.39 (6.39–6.40, 3 runs) | 1.65 (1.65–1.65, 3 runs) |
| weather/tuft-weather | 7.66 (7.62–7.70, 3 runs) | 8.22 (8.22–8.27, 3 runs) | 8.33 (8.27–8.33, 3 runs) | 8.29 (8.28–8.29, 3 runs) | 8.25 (8.22–8.27, 3 runs) |

## Appendix A6 (from the records): controls and run windows

| Record | When | Script | Start | End | VM load at start | VM load at end | Koala changed | Mac power check |
|---|---|---|---|---|---|---|---|---|
| results.jsonl | main | oneliners/nfa-regex | 2026-12-09 08:07:31 -0500 | 2026-12-09 08:09:22 -0500 | 1.47, 1.09, 0.54 | 3.68, 1.93, 0.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/sort | 2026-12-09 08:09:22 -0500 | 2026-12-09 08:09:36 -0500 | 3.68, 1.93, 0.91 | 3.09, 1.88, 0.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/top-n | 2026-12-09 08:09:36 -0500 | 2026-12-09 08:10:11 -0500 | 3.09, 1.88, 0.91 | 2.18, 1.78, 0.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/wf | 2026-12-09 08:10:11 -0500 | 2026-12-09 08:10:45 -0500 | 2.18, 1.78, 0.91 | 2.29, 1.88, 0.98 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/diff | 2026-12-09 08:11:34 -0500 | 2026-12-09 08:12:02 -0500 | 1.79, 1.81, 1.01 | 1.52, 1.74, 1.00 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/bi-grams | 2026-12-09 08:12:02 -0500 | 2026-12-09 08:12:48 -0500 | 1.52, 1.74, 1.00 | 1.47, 1.69, 1.02 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/set-diff | 2026-12-09 08:12:48 -0500 | 2026-12-09 08:13:14 -0500 | 1.47, 1.69, 1.02 | 2.37, 1.90, 1.11 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/sort-sort | 2026-12-09 08:13:14 -0500 | 2026-12-09 08:13:34 -0500 | 2.37, 1.90, 1.11 | 2.12, 1.87, 1.12 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/uniq-ips | 2026-12-09 08:13:34 -0500 | 2026-12-09 08:13:48 -0500 | 2.12, 1.87, 1.12 | 1.87, 1.83, 1.12 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/comm | 2026-12-09 08:13:48 -0500 | 2026-12-09 08:13:56 -0500 | 1.87, 1.83, 1.12 | 1.80, 1.82, 1.11 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/opt-parallel | 2026-12-09 08:13:56 -0500 | 2026-12-09 08:14:02 -0500 | 1.80, 1.82, 1.11 | 1.75, 1.81, 1.12 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/1 | 2026-12-09 08:14:02 -0500 | 2026-12-09 08:14:14 -0500 | 1.75, 1.81, 1.12 | 1.64, 1.78, 1.12 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/2 | 2026-12-09 08:14:14 -0500 | 2026-12-09 08:14:33 -0500 | 1.64, 1.78, 1.12 | 1.79, 1.81, 1.14 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/3 | 2026-12-09 08:14:33 -0500 | 2026-12-09 08:14:44 -0500 | 1.79, 1.81, 1.14 | 1.66, 1.78, 1.14 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/4 | 2026-12-09 08:14:44 -0500 | 2026-12-09 08:15:05 -0500 | 1.66, 1.78, 1.14 | 1.56, 1.75, 1.14 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/5 | 2026-12-09 08:15:05 -0500 | 2026-12-09 08:15:17 -0500 | 1.56, 1.75, 1.14 | 1.43, 1.71, 1.14 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/6 | 2026-12-09 08:15:17 -0500 | 2026-12-09 08:15:34 -0500 | 1.43, 1.71, 1.14 | 1.41, 1.69, 1.14 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/7 | 2026-12-09 08:15:34 -0500 | 2026-12-09 08:15:48 -0500 | 1.41, 1.69, 1.14 | 1.47, 1.69, 1.15 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/8 | 2026-12-09 08:15:48 -0500 | 2026-12-09 08:16:03 -0500 | 1.47, 1.69, 1.15 | 1.55, 1.70, 1.16 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/9 | 2026-12-09 08:16:03 -0500 | 2026-12-09 08:16:20 -0500 | 1.55, 1.70, 1.16 | 1.43, 1.67, 1.16 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/10 | 2026-12-09 08:16:20 -0500 | 2026-12-09 08:16:43 -0500 | 1.43, 1.67, 1.16 | 5.55, 2.69, 1.52 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/11 | 2026-12-09 08:16:43 -0500 | 2026-12-09 08:17:07 -0500 | 5.55, 2.69, 1.52 | 4.40, 2.61, 1.52 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/12 | 2026-12-09 08:17:07 -0500 | 2026-12-09 08:17:29 -0500 | 4.40, 2.61, 1.52 | 8.27, 3.55, 1.85 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/13 | 2026-12-09 08:17:29 -0500 | 2026-12-09 08:17:43 -0500 | 8.27, 3.55, 1.85 | 6.82, 3.46, 1.85 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/14 | 2026-12-09 08:17:43 -0500 | 2026-12-09 08:18:12 -0500 | 6.82, 3.46, 1.85 | 4.59, 3.24, 1.82 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/15 | 2026-12-09 08:18:12 -0500 | 2026-12-09 08:18:25 -0500 | 4.59, 3.24, 1.82 | 4.19, 3.20, 1.83 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/16 | 2026-12-09 08:18:25 -0500 | 2026-12-09 08:18:44 -0500 | 4.19, 3.20, 1.83 | 3.40, 3.09, 1.82 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/17 | 2026-12-09 08:18:44 -0500 | 2026-12-09 08:19:04 -0500 | 3.40, 3.09, 1.82 | 2.72, 2.95, 1.80 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/18 | 2026-12-09 08:19:04 -0500 | 2026-12-09 08:19:18 -0500 | 2.72, 2.95, 1.80 | 2.34, 2.86, 1.79 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/19 | 2026-12-09 08:19:18 -0500 | 2026-12-09 08:19:32 -0500 | 2.34, 2.86, 1.79 | 2.13, 2.79, 1.78 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/20 | 2026-12-09 08:19:32 -0500 | 2026-12-09 08:19:44 -0500 | 2.13, 2.79, 1.78 | 1.89, 2.71, 1.77 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/21 | 2026-12-09 08:19:44 -0500 | 2026-12-09 08:20:19 -0500 | 1.89, 2.71, 1.77 | 1.56, 2.53, 1.74 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/23 | 2026-12-09 08:20:19 -0500 | 2026-12-09 08:20:42 -0500 | 1.56, 2.53, 1.74 | 1.46, 2.45, 1.73 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/24 | 2026-12-09 08:20:42 -0500 | 2026-12-09 08:20:55 -0500 | 1.46, 2.45, 1.73 | 1.59, 2.42, 1.73 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/25 | 2026-12-09 08:20:55 -0500 | 2026-12-09 08:21:08 -0500 | 1.59, 2.42, 1.73 | 1.37, 2.34, 1.71 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/26 | 2026-12-09 08:21:08 -0500 | 2026-12-09 08:21:27 -0500 | 1.37, 2.34, 1.71 | 1.48, 2.30, 1.72 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/28 | 2026-12-09 08:21:27 -0500 | 2026-12-09 08:21:54 -0500 | 1.48, 2.30, 1.72 | 1.40, 2.21, 1.70 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/29 | 2026-12-09 08:21:54 -0500 | 2026-12-09 08:22:08 -0500 | 1.40, 2.21, 1.70 | 1.31, 2.15, 1.69 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/30 | 2026-12-09 08:22:08 -0500 | 2026-12-09 08:22:30 -0500 | 1.31, 2.15, 1.69 | 5.71, 3.07, 2.00 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/31 | 2026-12-09 08:22:30 -0500 | 2026-12-09 08:22:53 -0500 | 5.71, 3.07, 2.00 | 4.17, 2.92, 1.98 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/32 | 2026-12-09 08:22:53 -0500 | 2026-12-09 08:23:06 -0500 | 4.17, 2.92, 1.98 | 3.68, 2.86, 1.97 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/33 | 2026-12-09 08:23:06 -0500 | 2026-12-09 08:23:19 -0500 | 3.68, 2.86, 1.97 | 3.16, 2.78, 1.96 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/34 | 2026-12-09 08:23:19 -0500 | 2026-12-09 08:23:33 -0500 | 3.16, 2.78, 1.96 | 2.61, 2.68, 1.94 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/35 | 2026-12-09 08:23:33 -0500 | 2026-12-09 08:23:45 -0500 | 2.61, 2.68, 1.94 | 2.36, 2.62, 1.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/36 | 2026-12-09 08:23:45 -0500 | 2026-12-09 08:23:57 -0500 | 2.36, 2.62, 1.93 | 2.15, 2.57, 1.92 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | weather/temp-analytics | 2026-12-09 08:23:57 -0500 | 2026-12-09 08:25:10 -0500 | 2.15, 2.57, 1.92 | 1.68, 2.32, 1.88 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | weather/tuft-weather | 2026-12-09 08:25:10 -0500 | 2026-12-09 08:28:06 -0500 | 1.68, 2.32, 1.88 | 1.21, 1.88, 1.79 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | analytics/nginx | 2026-12-09 08:28:06 -0500 | 2026-12-09 08:29:03 -0500 | 1.21, 1.88, 1.79 | 1.36, 1.80, 1.77 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | analytics/pcaps | 2026-12-09 08:29:03 -0500 | 2026-12-09 09:08:33 -0500 | 1.36, 1.80, 1.77 | 1.37, 1.45, 1.45 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | analytics/ray-tracing | 2026-12-09 09:08:33 -0500 | 2026-12-09 09:08:51 -0500 | 1.37, 1.45, 1.45 | 1.45, 1.46, 1.45 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/1 | 2026-12-09 08:05:33 -0500 | 2026-12-09 08:10:12 -0500 | 1.16, 0.63, 0.28 | 4.36, 2.67, 1.22 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/2 | 2026-12-09 08:10:12 -0500 | 2026-12-09 08:14:55 -0500 | 4.36, 2.67, 1.22 | 4.42, 3.48, 1.94 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/3 | 2026-12-09 08:14:55 -0500 | 2026-12-09 08:20:49 -0500 | 4.42, 3.48, 1.94 | 4.29, 3.49, 2.40 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/4 | 2026-12-09 08:20:49 -0500 | 2026-12-09 08:25:27 -0500 | 4.29, 3.49, 2.40 | 5.24, 4.10, 2.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/5 | 2026-12-09 08:25:27 -0500 | 2026-12-09 08:31:49 -0500 | 5.24, 4.10, 2.90 | 2.32, 2.67, 2.62 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/spell | 2026-12-09 09:25:21 -0500 | 2026-12-09 09:26:09 -0500 | 0.16, 0.08, 0.49 | 1.24, 0.40, 0.58 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/nfa-regex | 2026-12-09 09:34:29 -0500 | 2026-12-09 09:34:56 -0500 | 1.35, 1.04, 0.77 | 2.43, 1.28, 0.86 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/sort | 2026-12-09 09:34:56 -0500 | 2026-12-09 09:35:00 -0500 | 2.43, 1.28, 0.86 | 2.32, 1.28, 0.86 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/top-n | 2026-12-09 09:35:00 -0500 | 2026-12-09 09:35:10 -0500 | 2.32, 1.28, 0.86 | 2.12, 1.27, 0.87 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/wf | 2026-12-09 09:35:10 -0500 | 2026-12-09 09:35:19 -0500 | 2.12, 1.27, 0.87 | 2.02, 1.27, 0.87 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/spell | 2026-12-09 09:35:19 -0500 | 2026-12-09 09:35:33 -0500 | 2.02, 1.27, 0.87 | 2.02, 1.30, 0.89 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/diff | 2026-12-09 09:35:33 -0500 | 2026-12-09 09:35:41 -0500 | 2.02, 1.30, 0.89 | 1.86, 1.29, 0.89 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/bi-grams | 2026-12-09 09:35:41 -0500 | 2026-12-09 09:35:51 -0500 | 1.86, 1.29, 0.89 | 1.73, 1.28, 0.89 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/set-diff | 2026-12-09 09:35:51 -0500 | 2026-12-09 09:35:59 -0500 | 1.73, 1.28, 0.89 | 1.70, 1.28, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/sort-sort | 2026-12-09 09:35:59 -0500 | 2026-12-09 09:36:04 -0500 | 1.70, 1.28, 0.90 | 1.64, 1.28, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/uniq-ips | 2026-12-09 09:36:04 -0500 | 2026-12-09 09:36:08 -0500 | 1.64, 1.28, 0.90 | 1.59, 1.27, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/comm | 2026-12-09 09:36:08 -0500 | 2026-12-09 09:36:10 -0500 | 1.59, 1.27, 0.90 | 1.59, 1.27, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | oneliners/opt-parallel | 2026-12-09 09:36:10 -0500 | 2026-12-09 09:36:11 -0500 | 1.59, 1.27, 0.90 | 1.59, 1.27, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/1 | 2026-12-09 09:36:11 -0500 | 2026-12-09 09:36:15 -0500 | 1.59, 1.27, 0.90 | 1.54, 1.27, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/2 | 2026-12-09 09:36:15 -0500 | 2026-12-09 09:36:20 -0500 | 1.54, 1.27, 0.90 | 1.50, 1.27, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/3 | 2026-12-09 09:36:20 -0500 | 2026-12-09 09:36:23 -0500 | 1.50, 1.27, 0.90 | 1.50, 1.27, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/4 | 2026-12-09 09:36:23 -0500 | 2026-12-09 09:36:29 -0500 | 1.50, 1.27, 0.90 | 1.42, 1.26, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/5 | 2026-12-09 09:36:29 -0500 | 2026-12-09 09:36:32 -0500 | 1.42, 1.26, 0.90 | 1.42, 1.26, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/6 | 2026-12-09 09:36:32 -0500 | 2026-12-09 09:36:38 -0500 | 1.42, 1.26, 0.90 | 1.39, 1.25, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/7 | 2026-12-09 09:36:38 -0500 | 2026-12-09 09:36:42 -0500 | 1.39, 1.25, 0.90 | 1.36, 1.25, 0.90 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/8 | 2026-12-09 09:36:42 -0500 | 2026-12-09 09:36:46 -0500 | 1.36, 1.25, 0.90 | 1.33, 1.24, 0.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/9 | 2026-12-09 09:36:46 -0500 | 2026-12-09 09:36:51 -0500 | 1.33, 1.24, 0.91 | 1.30, 1.24, 0.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/10 | 2026-12-09 09:36:51 -0500 | 2026-12-09 09:36:59 -0500 | 1.30, 1.24, 0.91 | 1.25, 1.23, 0.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/11 | 2026-12-09 09:36:59 -0500 | 2026-12-09 09:37:06 -0500 | 1.25, 1.23, 0.91 | 1.23, 1.23, 0.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/12 | 2026-12-09 09:37:06 -0500 | 2026-12-09 09:37:12 -0500 | 1.23, 1.23, 0.91 | 1.30, 1.24, 0.91 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/13 | 2026-12-09 09:37:12 -0500 | 2026-12-09 09:37:16 -0500 | 1.30, 1.24, 0.91 | 1.27, 1.23, 0.92 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/14 | 2026-12-09 09:37:16 -0500 | 2026-12-09 09:37:23 -0500 | 1.27, 1.23, 0.92 | 1.23, 1.23, 0.92 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/15 | 2026-12-09 09:37:23 -0500 | 2026-12-09 09:37:27 -0500 | 1.23, 1.23, 0.92 | 1.23, 1.23, 0.92 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/16 | 2026-12-09 09:37:27 -0500 | 2026-12-09 09:37:32 -0500 | 1.23, 1.23, 0.92 | 1.21, 1.22, 0.92 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/17 | 2026-12-09 09:37:32 -0500 | 2026-12-09 09:37:38 -0500 | 1.21, 1.22, 0.92 | 1.18, 1.22, 0.92 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/18 | 2026-12-09 09:37:38 -0500 | 2026-12-09 09:37:42 -0500 | 1.18, 1.22, 0.92 | 1.18, 1.22, 0.92 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/19 | 2026-12-09 09:37:42 -0500 | 2026-12-09 09:37:47 -0500 | 1.18, 1.22, 0.92 | 1.24, 1.23, 0.92 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/20 | 2026-12-09 09:37:47 -0500 | 2026-12-09 09:37:50 -0500 | 1.24, 1.23, 0.92 | 1.22, 1.22, 0.92 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/21 | 2026-12-09 09:37:50 -0500 | 2026-12-09 09:37:59 -0500 | 1.22, 1.22, 0.92 | 1.19, 1.22, 0.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/23 | 2026-12-09 09:37:59 -0500 | 2026-12-09 09:38:07 -0500 | 1.19, 1.22, 0.93 | 1.17, 1.21, 0.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/24 | 2026-12-09 09:38:07 -0500 | 2026-12-09 09:38:10 -0500 | 1.17, 1.21, 0.93 | 1.24, 1.23, 0.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/25 | 2026-12-09 09:38:10 -0500 | 2026-12-09 09:38:14 -0500 | 1.24, 1.23, 0.93 | 1.22, 1.22, 0.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/26 | 2026-12-09 09:38:14 -0500 | 2026-12-09 09:38:20 -0500 | 1.22, 1.22, 0.93 | 1.20, 1.22, 0.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/28 | 2026-12-09 09:38:20 -0500 | 2026-12-09 09:38:29 -0500 | 1.20, 1.22, 0.93 | 1.17, 1.21, 0.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/29 | 2026-12-09 09:38:29 -0500 | 2026-12-09 09:38:33 -0500 | 1.17, 1.21, 0.93 | 1.17, 1.21, 0.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/30 | 2026-12-09 09:38:33 -0500 | 2026-12-09 09:38:40 -0500 | 1.17, 1.21, 0.93 | 1.14, 1.20, 0.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/31 | 2026-12-09 09:38:40 -0500 | 2026-12-09 09:38:47 -0500 | 1.14, 1.20, 0.93 | 1.13, 1.20, 0.93 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/32 | 2026-12-09 09:38:47 -0500 | 2026-12-09 09:38:51 -0500 | 1.13, 1.20, 0.93 | 1.12, 1.20, 0.94 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/33 | 2026-12-09 09:38:51 -0500 | 2026-12-09 09:38:55 -0500 | 1.12, 1.20, 0.94 | 1.11, 1.19, 0.94 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/34 | 2026-12-09 09:38:55 -0500 | 2026-12-09 09:38:59 -0500 | 1.11, 1.19, 0.94 | 1.10, 1.19, 0.94 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/35 | 2026-12-09 09:38:59 -0500 | 2026-12-09 09:39:03 -0500 | 1.10, 1.19, 0.94 | 1.10, 1.19, 0.94 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | unixfun/36 | 2026-12-09 09:39:03 -0500 | 2026-12-09 09:39:06 -0500 | 1.10, 1.19, 0.94 | 1.09, 1.19, 0.94 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/1 | 2026-12-09 09:39:06 -0500 | 2026-12-09 09:40:16 -0500 | 1.09, 1.19, 0.94 | 2.70, 1.72, 1.14 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/2 | 2026-12-09 09:40:16 -0500 | 2026-12-09 09:41:26 -0500 | 2.70, 1.72, 1.14 | 3.42, 2.21, 1.36 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/3 | 2026-12-09 09:41:26 -0500 | 2026-12-09 09:42:54 -0500 | 3.42, 2.21, 1.36 | 3.25, 2.53, 1.56 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/4 | 2026-12-09 09:42:54 -0500 | 2026-12-09 09:44:05 -0500 | 3.25, 2.53, 1.56 | 3.40, 2.81, 1.73 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | covid/5 | 2026-12-09 09:44:05 -0500 | 2026-12-09 09:45:26 -0500 | 3.40, 2.81, 1.73 | 2.51, 2.65, 1.76 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | weather/temp-analytics | 2026-12-09 09:45:26 -0500 | 2026-12-09 09:45:47 -0500 | 2.51, 2.65, 1.76 | 2.08, 2.54, 1.75 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | weather/tuft-weather | 2026-12-09 09:45:47 -0500 | 2026-12-09 09:46:38 -0500 | 2.08, 2.54, 1.75 | 1.70, 2.36, 1.73 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | analytics/nginx | 2026-12-09 09:46:38 -0500 | 2026-12-09 09:46:50 -0500 | 1.70, 2.36, 1.73 | 1.86, 2.36, 1.74 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | analytics/pcaps | 2026-12-09 09:46:50 -0500 | 2026-12-09 09:55:14 -0500 | 1.86, 2.36, 1.74 | 1.37, 1.62, 1.63 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | analytics/ray-tracing | 2026-12-09 09:55:14 -0500 | 2026-12-09 09:55:20 -0500 | 1.37, 1.62, 1.63 | 1.34, 1.61, 1.63 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/bigrams_appear_twice | 2026-12-09 15:19:24 -0500 | 2026-12-09 15:41:08 -0500 | 2.54, 2.95, 2.54 | 1.03, 1.11, 1.45 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/sort_words_by_num_of_syllables | 2026-12-09 21:04:33 -0500 | 2026-12-09 21:48:44 -0500 | 1.15, 1.81, 2.03 | 1.27, 1.26, 1.29 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/bigrams | 2026-12-09 15:16:24 -0500 | 2026-12-09 15:36:10 -0500 | 2.83, 2.75, 2.50 | 1.02, 1.12, 1.49 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/compare_exodus_genesis | 2026-12-09 15:48:16 -0500 | 2026-12-09 16:14:01 -0500 | 1.49, 1.82, 1.83 | 1.15, 1.11, 1.23 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/count_trigrams | 2026-12-09 16:14:02 -0500 | 2026-12-09 16:35:18 -0500 | 1.15, 1.11, 1.23 | 1.09, 1.10, 1.14 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/find_anagrams | 2026-12-09 16:35:18 -0500 | 2026-12-09 16:54:23 -0500 | 1.09, 1.10, 1.14 | 1.04, 1.15, 1.16 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/trigram_rec | 2026-12-09 18:31:00 -0500 | 2026-12-09 18:58:30 -0500 | 1.16, 1.32, 1.54 | 1.04, 1.09, 1.14 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/bigrams_appear_twice | 2026-12-09 15:18:55 -0500 | 2026-12-09 15:37:48 -0500 | 2.14, 1.70, 1.57 | 1.57, 1.42, 1.43 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/sort_words_by_num_of_syllables | 2026-12-09 22:29:14 -0500 | 2026-12-09 22:45:56 -0500 | 1.60, 1.77, 1.47 | 1.63, 1.53, 1.46 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/bigrams | 2026-12-09 15:17:11 -0500 | 2026-12-09 15:34:12 -0500 | 1.56, 1.63, 1.58 | 1.25, 1.30, 1.36 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/compare_exodus_genesis | 2026-12-09 16:11:53 -0500 | 2026-12-09 16:33:33 -0500 | 1.15, 1.22, 1.32 | 1.30, 1.31, 1.28 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/count_trigrams | 2026-12-09 16:33:34 -0500 | 2026-12-09 16:55:03 -0500 | 1.30, 1.31, 1.28 | 1.16, 1.19, 1.23 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/find_anagrams | 2026-12-09 16:55:04 -0500 | 2026-12-09 17:13:08 -0500 | 1.16, 1.19, 1.23 | 1.13, 1.22, 1.21 | no | not checked per window here (see the sleep list) |
| results.jsonl | main | nlp/trigram_rec | 2026-12-09 18:49:20 -0500 | 2026-12-09 19:14:09 -0500 | 1.35, 1.46, 1.89 | 1.43, 1.54, 1.54 | no | not checked per window here (see the sleep list) |

## Full run: output, what PaSh did, files written (timed repeats)

Printed output: every run of the script (timed and with the stand-in programs) the same as bash's run of the same repeat. State: what PaSh did in the first timed repeat. File check: timed rows of the 10 scripts that write files (bash wrote at least one).

| Source | Scripts | Printed output same as bash | Same as Koala's stored answer | PaSh ran a part in parallel | Fell back to plain bash | Other state | File check: same / not checked / different |
|---|---:|---:|---:|---:|---:|---|---|
| PaSh's own files | 63 | 63 of 63 | 42 of 46 | 47 of 63 | 15 of 63 | compiled, nothing split: 1 | 16 / 0 / 0 |
| Naive LLM, sed file v2 | 63 | 63 of 63 | 42 of 46 | 50 of 63 | 12 of 63 | compiled, nothing split: 1 | 16 / 0 / 0 |
| Caruca's files, PaSh grammar (all converted commands) | 63 | 53 of 63 | 33 of 46 | 34 of 63 | 21 of 63 | compiled, nothing split: 8 | 16 / 0 / 0 |
| PaSh's own files, second copy | 63 | 62 of 63 | 42 of 46 | 47 of 63 | 14 of 63 | compiled, nothing split: 1, timed out: 1 | 15 / 0 / 1 |

All sources together, file check on timed rows: same 63, not checked 0, different 1, of 64. Different, by script: nlp/sort_words_by_num_of_syllables 1.
Plain bash matched Koala's stored answer in 42 of 46 scripts that have one.
Scripts whose recorded state differs between timed repeats: none.

## Full run: parts paired with PaSh's own files, the partial source


## Full run: commands gained and lost, per script (from the per-use records)

| Source | Command | Gained (scripts) | Lost (scripts) |
|---|---|---:|---:|
| Naive LLM, sed file v2 | `awk` | 6 | 0 |
| Naive LLM, sed file v2 | `cat` | 49 | 0 |
| Naive LLM, sed file v2 | `col` | 0 | 1 |
| Naive LLM, sed file v2 | `cut` | 3 | 0 |
| Naive LLM, sed file v2 | `grep` | 2 | 0 |
| Naive LLM, sed file v2 | `sed` | 1 | 0 |
| Naive LLM, sed file v2 | `sort` | 1 | 0 |
| Naive LLM, sed file v2 | `tr` | 3 | 0 |
| Caruca's files, PaSh grammar (all converted commands) | `cat` | 33 | 0 |
| Caruca's files, PaSh grammar (all converted commands) | `cut` | 1 | 12 |
| Caruca's files, PaSh grammar (all converted commands) | `grep` | 1 | 5 |
| Caruca's files, PaSh grammar (all converted commands) | `sed` | 7 | 5 |
| Caruca's files, PaSh grammar (all converted commands) | `sort` | 0 | 22 |
| Caruca's files, PaSh grammar (all converted commands) | `tr` | 3 | 7 |
| Caruca's files, PaSh grammar (all converted commands) | `uniq` | 2 | 0 |

Per command (all commands used inside a part): scripts using it, and scripts where PaSh's own files had it split: . 1/0, [[ 1/0, awk 10/0, bigrams_aux 1/0, cat 60/0, col 1/1, comm 4/0, cut 34/30, diff 1/0, echo 7/0, export 9/0, find 1/0, fmt 2/0, grep 34/23, head 9/0, join 1/0, mawk 1/0, mkdir 10/0, mkfifo 2/0, printf 1/0, pure_func 9/0, python3 1/0, read 1/0, rm 3/0, sed 19/6, seq 1/0, sort 29/22, tail 3/0, tr 35/23, uniq 17/0, wc 6/0, xargs 1/0.

## Full run: time (median of the timed repeats; geometric means over scripts)

| Source | Scripts | Speed-up over bash | Time vs PaSh's own | Faster than PaSh's own by >10% | Slower than PaSh's own by >10% | Faster than bash by >10% | Slower than bash |
|---|---:|---:|---:|---:|---:|---:|---:|
| PaSh's own files | 63 | 0.24x | 1.00 | 0 of 63 | 0 of 63 | 10 of 63 | 53 of 63 |
| Naive LLM, sed file v2 | 63 | 0.18x | 1.30 | 2 of 63 | 38 of 63 | 8 of 63 | 54 of 63 |
| Caruca's files, PaSh grammar (all converted commands) | 63 | 0.22x | 1.10 | 11 of 63 | 26 of 63 | 1 of 63 | 61 of 63 |
| PaSh's own files, second copy | 63 | 0.23x | 1.03 | 0 of 63 | 1 of 63 | 10 of 63 | 53 of 63 |

Noise band (PaSh's own files, second copy against the first copy): 0.99 to 7.02, median 1.00; 1 of 63 scripts beyond 10%.

## Checks the script made on the records

| Check | Result | Detail |
|---|---|---|
| bash's own output is identical across all its runs | passed | 63 of 63 scripts; varying: none |
| the distinct parts are the same for every source (same texts, same count) | passed | PaSh's own files: 100; Naive LLM, sed file v2: 100; Caruca's files, PaSh grammar (all converted commands): 100 |
| each script sends the same sequence of part texts to PaSh under every source (repeat 1) | passed |  |
| the part count in results.jsonl equals the parts listed in regions.jsonl | passed |  |
| the command uses are the same for every source (same part, same position) | passed | PaSh's own files: 422; Naive LLM, sed file v2: 422; Caruca's files, PaSh grammar (all converted commands): 422 |
| a use that appears in more than one launch of a script has the same result in each | passed | 0 differ |
| the commands split per use match the commands split per script in results.jsonl | passed |  |
| PaSh split a use exactly when its files allowed a split PaSh can carry out | **not passed** | 750 of 765 uses in parts run in parallel agree; 15 differ: PaSh's own files sed -n '"/^590432,/p"'; PaSh's own files cut -c 89-92; PaSh's own files grep -v 999; PaSh's own files grep -v 999; PaSh's own files cut -c 89-92; PaSh's own files grep -v 999; PaSh's own files cut -c 89-92; Naive LLM, sed file v2 sed -n '"/^590432,/p"'; Naive LLM, sed file v2 fmt -w1; Naive LLM, sed file v2 fmt -w1 |
| every instrumented repeat split the same uses as repeat 1 | passed | 1266 uses x sources, up to 1 repeats each; 0 vary |
| Naive LLM, sed file v2: a command line gets the same answer in every script that uses it | passed | 0 lines differ |
| Caruca's files, PaSh grammar (all converted commands): a command line gets the same answer in every script that uses it | passed | 0 lines differ |
| every script run is in the inventory | **not passed** | weather/temp-analytics |
| the commands the inventory lists equal the commands seen starting, per script | **not passed** | listed, not seen: [('analytics/pcaps', 'tcpdump'), ('analytics/ray-tracing', 'cut'), ('analytics/ray-tracing', 'sed'), ('oneliners/bi-grams', 'bigrams_aux'), ('oneliners/opt-parallel', 'mawk')]; seen, not listed: [('weather/temp-analytics', 'cat'), ('weather/temp-analytics', 'cut'), ('weather/temp-analytics', 'grep'), ('weather/temp-analytics', 'sort')] |
| Koala's checkout did not change during any run window | passed |  |
| no kept run window overlaps a Mac sleep, except windows whose affected rows were redone | passed | 0 of 126 windows overlap a sleep:  |
