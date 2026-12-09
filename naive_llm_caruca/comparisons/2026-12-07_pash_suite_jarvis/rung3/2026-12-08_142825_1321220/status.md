# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node c012; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | 103 | 200.14 | 14.18 | 14.11x | split | 3 / 3 / 3 | yes | 199.9 / 201.9 | 46 | 14.3 / 17.0 | 1/1 |
| osdi/analytics-mts-1 | 3590 | 18.34 | 4.89 | 3.75x | split | 3 / 3 / 3 | yes | 29.5 / 70.6 | 46 | 12.7 / 19.4 | 1/1 |
| osdi/oneliners-sort | 3146 | 27.50 | 9.33 | 2.95x | split | 3 / 3 / 3 | yes | 27.8 / 66.5 | 306 | 6.7 / 29.2 | 1/1 |
| osdi/oneliners-top-n | 1049 | 53.18 | 10.63 | 5.00x | split | 3 / 3 / 3 | yes | 59.9 / 89.0 | 306 | 8.3 / 23.6 | 1/1 |
| osdi/oneliners-wf | 3146 | 175.12 | 32.06 | 5.46x | split | 3 / 3 / 3 | yes | 195.0 / 275.1 | 306 | 8.9 / 38.3 | 1/1 |
| osdi/oneliners-spell | 1055 | 94.37 | 11.98 | 7.88x | split | 3 / 3 / 3 | yes | 164.5 / 214.3 | 1001 | 17.9 / 36.3 | 1/1 |
| osdi/oneliners-diff | 3146 | 31.95 | 14.03 | 2.28x | split | 9 / 3 / 3 | yes | 64.2 / 199.9 | 6002 | 15.1 / 43.7 | 3/3 |
| osdi/oneliners-bi-grams | 1049 | 73.81 | 19.64 | 3.76x | split | 6 / 3 / 3 | yes | 95.5 / 133.4 | 6002 | 7.0 / 29.7 | 2/2 |
| osdi/oneliners-set-diff | 3146 | 53.08 | 8.38 | 6.34x | split | 9 / 3 / 3 | yes | 63.4 / 131.3 | 6002 | 15.4 / 33.1 | 3/3 |
| osdi/oneliners-sort-sort | 1049 | 12.73 | 5.82 | 2.19x | split | 3 / 3 / 3 | yes | 14.0 / 44.5 | 6002 | 7.0 / 17.0 | 1/1 |
| osdi/oneliners-shortest-scripts | 5 | 19.39 | 2.27 | 8.55x | split | 3 / 3 / 3 | yes | 19.7 / 23.4 | 6002 | 11.2 / 16.2 | 1/1 |
| osdi/analytics-mts-2 | 3590 | 18.39 | 5.17 | 3.55x | split | 3 / 3 / 3 | yes | 29.6 / 71.1 | 6002 | 14.1 / 19.3 | 1/1 |
| osdi/analytics-mts-3 | 3590 | 26.70 | 5.54 | 4.82x | split | 3 / 3 / 3 | yes | 38.9 / 85.8 | 6002 | 15.3 / 22.1 | 1/1 |
| osdi/analytics-mts-4 | 3590 | 21.54 | 4.87 | 4.42x | split | 3 / 3 / 3 | yes | 33.6 / 76.4 | 6002 | 16.0 / 21.1 | 1/1 |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: PaSh repeat spread > 1.3: osdi/analytics-mts-1 [6.466, 4.89, 4.873]
- RED: bash exit code 1: osdi/oneliners-spell r1
- RED: bash exit code 1: osdi/oneliners-spell r2
- RED: bash exit code 1: osdi/oneliners-spell r3
