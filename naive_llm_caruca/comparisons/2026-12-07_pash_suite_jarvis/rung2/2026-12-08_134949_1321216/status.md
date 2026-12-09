# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node c012; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| koala/oneliners/nfa-regex | 10 | 20.09 | 1.87 | 10.76x | split | 3 / 3 / 3 | yes | 20.0 / 20.8 | 24 | 9.8 / 16.1 | 1/1 |
| koala/unixfun/1 | 31 | 0.12 | 0.56 | 0.20x | split | 3 / 3 / 3 | yes | 0.1 / 0.9 | 32 | 1.6 / 1.8 | 1/1 |
| koala/covid/1 | 3590 | 18.34 | 8.43 | 2.18x | split | 3 / 3 / 3 | yes | 29.4 / 69.5 | 32 | 8.4 / 18.3 | 1/1 |
| koala/nlp/count_words | 1460 | 56.79 | 244.59 | 0.23x | fell back to bash | 9006 / 0 / 0 | yes | 76.2 / 265.1 | 62 | 1.1 / 2.0 | 3002/3002 |
| koala/weather/temp-analytics | 930 | 5.73 | 6.29 | 0.91x | fell back to bash | 15 / 0 / 0 | yes | 7.4 / 8.1 | 62 | 1.3 / 1.4 | 5/5 |
| koala/analytics/nginx | 129 | 2.34 | 3.43 | 0.68x | fell back to bash | 30 / 0 / 0 | yes | 3.0 / 4.0 | 62 | 1.3 / 1.9 | 10/10 |
| osdi/oneliners-nfa-regex | 103 | 200.38 | 14.28 | 14.03x | split | 3 / 3 / 3 | yes | 200.2 / 201.9 | 62 | 14.0 / 16.8 | 1/1 |
| osdi/unix50-1 | 628 | 0.12 | 0.61 | 0.19x | split | 6 / 3 / 3 | yes | 0.1 / 1.0 | 62 | 1.4 / 1.5 | 2/2 |
| osdi/analytics-mts-1 | 3590 | 18.34 | 18.59 | 0.99x | fell back to bash | 3 / 0 / 0 | yes | 29.5 / 29.8 | 62 | 1.6 / 2.4 | 1/1 |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: PaSh repeat spread > 1.3: koala/oneliners/nfa-regex [2.918, 1.867, 1.866]
- RED: load above 2 before a run: koala/oneliners/nfa-regex [10.51, 7.81, 5.88, 4.49, 5.41, 5.41]
- RED: split but slower than bash: koala/unixfun/1 bash 0.12 s, PaSh 0.56 s (finding or fault; see input size)
- RED: load above 2 before a run: koala/unixfun/1 [5.41, 5.41, 5.41, 5.41, 5.06, 5.06]
- RED: load above 2 before a run: koala/covid/1 [3.97, 3.38, 2.93, 2.66, 2.53, 3.47]
- RED: PaSh traceback(s) in koala/nlp/count_words r1: 3000
- RED: PaSh traceback(s) in koala/nlp/count_words r2: 3000
- RED: PaSh traceback(s) in koala/nlp/count_words r3: 3000
- RED: PaSh traceback(s) in koala/weather/temp-analytics r1: 3
- RED: PaSh traceback(s) in koala/weather/temp-analytics r2: 3
- RED: PaSh traceback(s) in koala/weather/temp-analytics r3: 3
- RED: bash exit code 1: koala/weather/temp-analytics r1
- RED: bash exit code 1: koala/weather/temp-analytics r2
- RED: bash exit code 1: koala/weather/temp-analytics r3
- RED: load above 2 before a run: osdi/oneliners-nfa-regex [1.02, 1.01, 1.0, 1.01, 3.61, 5.07]
- RED: split but slower than bash: osdi/unix50-1 bash 0.12 s, PaSh 0.61 s (finding or fault; see input size)
- RED: load above 2 before a run: osdi/unix50-1 [6.91, 6.91, 6.35, 6.35, 6.35, 6.35]
- RED: PaSh traceback(s) in osdi/analytics-mts-1 r1: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-1 r2: 1
- RED: PaSh traceback(s) in osdi/analytics-mts-1 r3: 1
- RED: load above 2 before a run: osdi/analytics-mts-1 [4.98, 4.24, 3.32, 2.96, 2.75, 2.45]
