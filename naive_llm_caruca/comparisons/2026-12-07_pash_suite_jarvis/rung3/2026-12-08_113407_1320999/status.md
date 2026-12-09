# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node c038; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | 103 | 210.67 | 15.10 | 13.95x | split | 3 / 3 / 3 | yes | 210.4 / 213.0 | 46 | 13.8 / 16.2 | 1/1 |
| osdi/analytics-mts-1 | 3590 | 109.66 | 7.33 | 14.95x | split | 3 / 3 / 3 | yes | 120.0 / 162.7 | 46 | 21.2 / 35.4 | 1/1 |
| osdi/oneliners-sort | 3146 | 166.10 | 22.94 | 7.24x | split | 3 / 3 / 3 | yes | 166.2 / 224.1 | 306 | 9.3 / 26.2 | 1/1 |
| osdi/oneliners-top-n | 1049 | 147.53 | 20.39 | 7.24x | split | 3 / 3 / 3 | yes | 154.1 / 205.1 | 306 | 10.2 / 23.9 | 1/1 |
| osdi/oneliners-wf | 3146 | 463.38 | 60.99 | 7.60x | split | 3 / 3 / 3 | yes | 483.3 / 626.9 | 306 | 10.5 / 28.9 | 1/1 |
| osdi/oneliners-spell | 1055 | 187.72 | 21.14 | 8.88x | split | 3 / 3 / 3 | yes | 258.3 / 327.6 | 1002 | 15.4 / 44.5 | 1/1 |
| osdi/oneliners-diff | 3146 | 170.92 | 25.70 | 6.65x | split | 9 / 3 / 3 | yes | 340.9 / 519.6 | 6002 | 21.0 / 52.0 | 3/3 |
| osdi/oneliners-bi-grams | 1049 | 267.065 | None | | | | | | | | |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: load above 2 before a run: osdi/oneliners-nfa-regex [0.98, 1.02, 1.0, 0.95, 4.28, 6.88]
- RED: load above 2 before a run: osdi/analytics-mts-1 [2.27, 1.23, 1.37, 1.33, 3.6, 5.92]
- RED: load above 2 before a run: osdi/oneliners-sort [1.43, 1.1, 1.04, 1.08, 4.47, 5.24]
- RED: load above 2 before a run: osdi/oneliners-top-n [1.62, 1.25, 1.18, 1.17, 3.49, 5.07]
- RED: load above 2 before a run: osdi/oneliners-wf [1.21, 1.25, 1.27, 1.14, 5.35, 7.2]
- RED: load above 2 before a run: osdi/oneliners-spell [1.57, 1.31, 1.49, 1.42, 5.28, 7.89]
- RED: load above 2 before a run: osdi/oneliners-diff [2.43, 2.2, 2.09, 2.06, 6.04, 9.29]
