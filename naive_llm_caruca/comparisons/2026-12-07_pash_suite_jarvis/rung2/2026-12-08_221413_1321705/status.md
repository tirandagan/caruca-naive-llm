# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node b001; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| koala/oneliners/nfa-regex | 10 | 20.09 | 1.87 | 10.76x | split | 3 / 3 / 3 | yes | 20.0 / 20.8 | 24 | 10.4 / 16.0 | 1/1 |
| koala/unixfun/1 | 31 | 0.11 | 0.56 | 0.20x | split | 3 / 3 / 3 | yes | 0.1 / 0.9 | 32 | 1.8 / 1.8 | 1/1 |
| koala/covid/1 | 3590 | 18.39 | 8.38 | 2.19x | split | 3 / 3 / 3 | yes | 29.5 / 69.2 | 32 | 8.4 / 18.2 | 1/1 |
| koala/nlp/count_words | 1460 | 56.99 | 244.44 | 0.23x | fell back to bash | 9006 / 0 / 0 | yes | 76.1 / 265.2 | 62 | 1.2 / 1.9 | 3002/3002 |
| koala/weather/temp-analytics | 930 | 5.67 | 6.22 | 0.91x | fell back to bash | 15 / 0 / 0 | yes | 7.5 / 8.1 | 62 | 1.3 / 1.4 | 5/5 |
| koala/analytics/nginx | 129 | 2.22 | 3.07 | 0.72x | fell back to bash | 30 / 0 / 0 | yes | 3.0 / 4.0 | 62 | 1.3 / 1.5 | 10/10 |
| osdi/oneliners-nfa-regex | 103 | 200.30 | 14.28 | 14.03x | split | 3 / 3 / 3 | yes | 200.1 / 202.0 | 62 | 14.0 / 16.2 | 1/1 |
| osdi/unix50-1 | 628 | 0.12 | 0.61 | 0.19x | split | 6 / 3 / 3 | yes | 0.1 / 1.0 | 62 | 1.7 / 1.8 | 2/2 |
| osdi/analytics-mts-1 | 3590 | 18.29 | 18.64 | 0.98x | fell back to bash | 3 / 0 / 0 | yes | 29.4 / 29.8 | 62 | 1.6 / 1.7 | 1/1 |
| osdi/nlp-1_1 | 1119 | 14.93 | 81.32 | 0.18x | fell back to bash | 3189 / 0 / 0 | yes | 19.3 / 86.5 | 62 | 1.1 / 1.8 | 1063/1063 |
| osdi/max-temp-process | 930 | 2.87 | 3.17 | 0.90x | fell back to bash | 3 / 0 / 0 | yes | 3.7 / 4.1 | 62 | 1.3 / 1.4 | 1/1 |
| osdi/encrypt_files | 628 | 1.37 | 2.97 | 0.46x | fell back to bash | 69 / 0 / 0 | NO | 1.3 / 3.0 | 62 | 1.1 / 1.1 | 23/23 |
| osdi/oneliners-sort | 3146 | 27.70 | 9.48 | 2.92x | split | 3 / 3 / 3 | yes | 27.9 / 66.5 | 306 | 6.6 / 27.6 | 1/1 |
| osdi/oneliners-top-n | 1049 | 53.23 | 10.73 | 4.96x | split | 3 / 3 / 3 | yes | 59.9 / 88.6 | 306 | 8.3 / 23.5 | 1/1 |
| osdi/oneliners-wf | 3146 | 175.27 | 32.06 | 5.47x | split | 3 / 3 / 3 | yes | 195.4 / 279.6 | 311 | 8.9 / 40.1 | 1/1 |
| osdi/oneliners-spell | 1055 | 95.72 | 94.92 | 1.01x | fell back to bash | 3 / 0 / 0 | yes | 168.2 / 165.5 | 1001 | 1.8 / 2.5 | 1/1 |
| osdi/oneliners-diff | 3146 | 32.45 | 32.55 | 1.00x | fell back to bash | 9 / 0 / 0 | yes | 64.2 / 64.9 | 6001 | 2.0 / 2.6 | 3/3 |
| osdi/oneliners-bi-grams | 1049 | 73.66 | 74.11 | 0.99x | fell back to bash | 6 / 0 / 0 | yes | 95.4 / 95.8 | 6001 | 1.3 / 2.0 | 2/2 |
| osdi/oneliners-set-diff | 3146 | 53.08 | 53.53 | 0.99x | fell back to bash | 9 / 0 / 0 | yes | 63.5 / 64.0 | 6001 | 1.2 / 2.1 | 3/3 |
| osdi/oneliners-sort-sort | 1049 | 12.73 | 5.77 | 2.21x | split | 3 / 3 / 3 | yes | 14.0 / 45.0 | 6001 | 7.0 / 18.3 | 1/1 |
| osdi/oneliners-shortest-scripts | 5 | 19.64 | 19.79 | 0.99x | fell back to bash | 3 / 0 / 0 | yes | 19.9 / 20.2 | 6001 | 1.1 / 1.7 | 1/1 |
| osdi/analytics-mts-2 | 3590 | 18.34 | 18.64 | 0.98x | fell back to bash | 3 / 0 / 0 | yes | 29.5 / 29.8 | 6001 | 1.6 / 2.3 | 1/1 |
| osdi/analytics-mts-3 | 3590 | 26.70 | 27.00 | 0.99x | fell back to bash | 3 / 0 / 0 | yes | 39.0 / 39.4 | 6001 | 1.5 / 2.0 | 1/1 |
| osdi/analytics-mts-4 | 3590 | 21.49 | 21.79 | 0.99x | fell back to bash | 3 / 0 / 0 | yes | 33.5 / 33.8 | 6001 | 1.6 / 2.3 | 1/1 |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: PaSh repeat spread > 1.3: koala/oneliners/nfa-regex [2.968, 1.866, 1.867]
- RED: split but slower than bash: koala/unixfun/1 bash 0.11 s, PaSh 0.56 s (finding or fault; see input size)
- RED: PaSh traceback(s) in koala/nlp/count_words r1: 3000
- RED: PaSh traceback(s) in koala/nlp/count_words r2: 3000
- RED: PaSh traceback(s) in koala/nlp/count_words r3: 3000
- RED: PaSh traceback(s) in koala/weather/temp-analytics r1: 3
- RED: PaSh traceback(s) in koala/weather/temp-analytics r2: 3
- RED: PaSh traceback(s) in koala/weather/temp-analytics r3: 3
- RED: bash exit code 1: koala/weather/temp-analytics r1
- RED: bash exit code 1: koala/weather/temp-analytics r2
- RED: bash exit code 1: koala/weather/temp-analytics r3
- RED: split but slower than bash: osdi/unix50-1 bash 0.12 s, PaSh 0.61 s (finding or fault; see input size)
- RED: PaSh traceback(s) in osdi/analytics-mts-1 r1: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-1 r2: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-1 r3: 1
- RED: PaSh traceback(s) in osdi/nlp-1_1 r1: 1060
- RED: PaSh traceback(s) in osdi/nlp-1_1 r2: 1060
- RED: PaSh traceback(s) in osdi/nlp-1_1 r3: 1060
- RED: PaSh traceback(s) in osdi/max-temp-process r1: 1
- RED: PaSh traceback(s) in osdi/max-temp-process r2: 1
- RED: PaSh traceback(s) in osdi/max-temp-process r3: 1
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: PaSh traceback(s) in osdi/oneliners-diff r1: 1
- RED: PaSh traceback(s) in osdi/oneliners-diff r2: 1
- RED: PaSh traceback(s) in osdi/oneliners-diff r3: 1
- RED: PaSh traceback(s) in osdi/oneliners-bi-grams r1: 1
- RED: PaSh traceback(s) in osdi/oneliners-bi-grams r2: 1
- RED: PaSh traceback(s) in osdi/oneliners-bi-grams r3: 1
- RED: PaSh traceback(s) in osdi/oneliners-set-diff r1: 1
- RED: PaSh traceback(s) in osdi/oneliners-set-diff r2: 1
- RED: PaSh traceback(s) in osdi/oneliners-set-diff r3: 1
- RED: PaSh traceback(s) in osdi/oneliners-shortest-scripts r1: 1
- RED: PaSh traceback(s) in osdi/oneliners-shortest-scripts r2: 1
- RED: PaSh traceback(s) in osdi/oneliners-shortest-scripts r3: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-2 r1: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-2 r2: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-2 r3: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-3 r1: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-3 r2: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-3 r3: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-4 r1: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-4 r2: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-4 r3: 1
