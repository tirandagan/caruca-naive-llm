# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node c032; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| koala/oneliners/nfa-regex | 10 | 21.04 | 1.97 | 10.70x | split | 3 / 3 / 3 | yes | 21.0 / 21.9 | 25 | 10.9 / 16.2 | 1/1 |
| koala/unixfun/1 | 31 | 0.12 | 0.56 | 0.20x | split | 3 / 3 / 3 | yes | 0.1 / 1.0 | 32 | 1.7 / 1.8 | 1/1 |
| koala/covid/1 | 3590 | 26.89 | 13.93 | 1.93x | split | 3 / 3 / 3 | yes | 38.2 / 81.9 | 37 | 6.0 / 20.0 | 1/1 |
| koala/nlp/count_words | 1119 | 153.52 | 342.35 | 0.45x | fell back to bash | 9006 / 0 / 0 | yes | 177.7 / 368.0 | 49 | 1.2 / 2.0 | 3002/3002 |
| koala/weather/temp-analytics | 930 | 28.65 | 29.15 | 0.98x | fell back to bash | 15 / 0 / 0 | yes | 35.5 / 36.1 | 63 | 1.3 / 2.0 | 5/5 |
| koala/analytics/nginx | 128 | 4.57 | 5.42 | 0.84x | fell back to bash | 30 / 0 / 0 | yes | 5.4 / 6.4 | 63 | 1.2 / 1.4 | 10/10 |
| osdi/oneliners-nfa-regex | 103 | 210.96 | 15.08 | 13.99x | split | 3 / 3 / 3 | yes | 210.8 / 212.8 | 63 | 14.1 / 16.7 | 1/1 |
| osdi/unix50-1 | 628 | 0.11 | 0.67 | 0.17x | split | 6 / 3 / 3 | yes | 0.1 / 1.0 | 63 | 1.6 / 1.7 | 2/2 |
| osdi/analytics-mts-1 | 3590 | 108.39 | 108.87 | 1.00x | fell back to bash | 3 / 0 / 0 | yes | 119.6 / 120.0 | 63 | 1.1 / 1.9 | 1/1 |
| osdi/nlp-1_1 | 1119 | 48.58 | 114.71 | 0.42x | fell back to bash | 3189 / 0 / 0 | yes | 54.1 / 121.0 | 63 | 1.1 / 1.9 | 1063/1063 |
| osdi/max-temp-process | 930 | 14.33 | 14.63 | 0.98x | fell back to bash | 3 / 0 / 0 | yes | 17.8 / 18.1 | 63 | 1.3 / 2.2 | 1/1 |
| osdi/encrypt_files | 628 | 1.57 | 3.17 | 0.49x | fell back to bash | 69 / 0 / 0 | NO | 1.4 / 3.1 | 63 | 1.0 / 1.1 | 23/23 |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: split but slower than bash: koala/unixfun/1 bash 0.12 s, PaSh 0.56 s (finding or fault; see input size)
- RED: load above 2 before a run: koala/covid/1 [1.13, 1.3, 1.42, 1.48, 2.32, 3.3]
- RED: PaSh traceback(s) in koala/nlp/count_words r1: 3000
- RED: PaSh traceback(s) in koala/nlp/count_words r2: 3000
- RED: PaSh traceback(s) in koala/nlp/count_words r3: 3000
- RED: PaSh traceback(s) in koala/weather/temp-analytics r1: 3
- RED: PaSh traceback(s) in koala/weather/temp-analytics r2: 3
- RED: PaSh traceback(s) in koala/weather/temp-analytics r3: 3
- RED: bash exit code 1: koala/weather/temp-analytics r1
- RED: bash exit code 1: koala/weather/temp-analytics r2
- RED: bash exit code 1: koala/weather/temp-analytics r3
- RED: load above 2 before a run: osdi/oneliners-nfa-regex [1.01, 1.0, 1.01, 1.0, 4.4, 6.97]
- RED: split but slower than bash: osdi/unix50-1 bash 0.11 s, PaSh 0.67 s (finding or fault; see input size)
- RED: load above 2 before a run: osdi/unix50-1 [8.97, 8.97, 8.97, 8.97, 8.33, 8.33]
- RED: PaSh traceback(s) in osdi/analytics-mts-1 r1: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-1 r2: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-1 r3: 1
- RED: load above 2 before a run: osdi/analytics-mts-1 [2.19, 1.23, 1.11, 1.12, 1.12, 1.13]
- RED: PaSh traceback(s) in osdi/nlp-1_1 r1: 1060
- RED: PaSh traceback(s) in osdi/nlp-1_1 r2: 1060
- RED: PaSh traceback(s) in osdi/nlp-1_1 r3: 1060
- RED: PaSh traceback(s) in osdi/max-temp-process r1: 1
- RED: PaSh traceback(s) in osdi/max-temp-process r2: 1
- RED: PaSh traceback(s) in osdi/max-temp-process r3: 1
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
