# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node b002; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | 103 | 200.09 | 14.33 | 13.96x | split | 3 / 3 / 3 | yes | 199.9 / 202.2 | 48 | 13.6 / 16.2 | 1/1 |
| osdi/analytics-mts-1 | 3590 | 18.28 | 8.38 | 2.18x | split | 3 / 3 / 3 | yes | 29.4 / 69.7 | 48 | 8.1 / 18.2 | 1/1 |
| osdi/oneliners-sort | 3146 | 27.80 | 9.53 | 2.92x | split | 3 / 3 / 3 | yes | 28.0 / 70.7 | 311 | 6.5 / 27.4 | 1/1 |
| osdi/oneliners-top-n | 1049 | 53.22 | 10.78 | 4.94x | split | 3 / 3 / 3 | yes | 59.8 / 88.9 | 311 | 8.3 / 23.4 | 1/1 |
| osdi/oneliners-wf | 3146 | 175.16 | 32.06 | 5.46x | split | 3 / 3 / 3 | yes | 195.1 / 280.2 | 311 | 8.8 / 38.5 | 1/1 |
| osdi/oneliners-spell | 1055 | 94.87 | 96.72 | 0.98x | fell back to bash | 3 / 0 / 0 | yes | 166.3 / 170.0 | 1001 | 1.8 / 2.8 | 1/1 |
| osdi/oneliners-diff | 3146 | 32.30 | 16.44 | 1.97x | split | 9 / 3 / 0 | yes | 64.3 / 198.3 | 6001 | 12.5 / 47.4 | 3/3 |
| osdi/oneliners-bi-grams | 1049 | 73.96 | 74.36 | 0.99x | fell back to bash | 6 / 0 / 0 | yes | 95.6 / 96.1 | 6001 | 1.3 / 2.0 | 2/2 |
| osdi/oneliners-set-diff | 3146 | 53.07 | 8.53 | 6.22x | split | 9 / 3 / 0 | yes | 63.5 / 131.8 | 6001 | 15.4 / 33.7 | 3/3 |
| osdi/oneliners-sort-sort | 1049 | 12.73 | 5.97 | 2.13x | split | 3 / 3 / 3 | yes | 14.0 / 45.5 | 6001 | 7.0 / 18.4 | 1/1 |
| osdi/oneliners-shortest-scripts | 5 | 19.69 | 2.42 | 8.15x | split | 3 / 3 / 3 | yes | 20.0 / 23.4 | 6001 | 8.9 / 16.2 | 1/1 |
| osdi/analytics-mts-2 | 3590 | 18.33 | 8.68 | 2.11x | split | 3 / 3 / 3 | yes | 29.5 / 70.2 | 6001 | 8.2 / 18.3 | 1/1 |
| osdi/analytics-mts-3 | 3590 | 26.69 | 9.03 | 2.96x | split | 3 / 3 / 3 | yes | 38.9 / 83.6 | 6001 | 9.4 / 21.4 | 1/1 |
| osdi/analytics-mts-4 | 3590 | 21.49 | 4.72 | 4.55x | split | 3 / 3 / 3 | yes | 33.4 / 76.1 | 6001 | 17.2 / 21.9 | 1/1 |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: compiled parts not all executed: osdi/oneliners-diff r1: 1 compiled, 0 executed (stderr), 0 (log)
- RED: compiled parts not all executed: osdi/oneliners-diff r2: 1 compiled, 0 executed (stderr), 0 (log)
- RED: compiled parts not all executed: osdi/oneliners-diff r3: 1 compiled, 0 executed (stderr), 0 (log)
- RED: PaSh traceback(s) in osdi/oneliners-bi-grams r1: 1
- RED: PaSh traceback(s) in osdi/oneliners-bi-grams r2: 1
- RED: PaSh traceback(s) in osdi/oneliners-bi-grams r3: 1
- RED: compiled parts not all executed: osdi/oneliners-set-diff r1: 1 compiled, 0 executed (stderr), 0 (log)
- RED: compiled parts not all executed: osdi/oneliners-set-diff r2: 1 compiled, 0 executed (stderr), 0 (log)
- RED: compiled parts not all executed: osdi/oneliners-set-diff r3: 1 compiled, 0 executed (stderr), 0 (log)
