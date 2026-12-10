# JARVIS (node b001, 64 cores, width 16) next to the Mac VM (8 cores, width 8), PaSh's own files

Small inputs on both. Mac numbers: November 2026 run, `full_run/`, medians of the timed repeats through the report's record pipeline. Speedup = bash ÷ PaSh (above 1 means PaSh was faster).

| script | input MB Mac / JARVIS | bash s Mac / JARVIS | PaSh s Mac (w8) / JARVIS (w16) | speedup Mac / JARVIS | PaSh state Mac / JARVIS | parts sent→compiled Mac / JARVIS |
|---|---|---|---|---|---|---|
| oneliners/nfa-regex | 10 / 10 | 8.23 / 20.09 | 1.94 / 1.87 | 4.25x / 10.76x | split / split | 1→1 / 1→1 |
| unixfun/1 | 31 / 31 | 0.07 / 0.11 | 0.20 / 0.56 | 0.34x / 0.20x | split / split | 1→1 / 1→1 |
| covid/1 | 3590 / 3590 | 10.01 / 18.39 | 6.73 / 8.38 | 1.49x / 2.19x | split / split | 1→1 / 1→1 |
| nlp/count_words | 1119 / 1460 | 30.30 / 56.99 | 47.92 / 244.44 | 0.63x / 0.23x | fell back to bash / fell back to bash | 3002→0 / 3002→0 |
| weather/temp-analytics | 930 / 930 | 4.35 / 5.67 | 4.58 / 6.22 | 0.95x / 0.91x | fell back to bash / fell back to bash | 5→0 / 5→0 |
| analytics/nginx | 128 / 129 | 1.30 / 2.22 | 1.48 / 3.07 | 0.88x / 0.72x | fell back to bash / fell back to bash | 10→0 / 10→0 |

## The paper's own scripts (no Mac counterpart)

| script | input MB | bash s | PaSh s (w16) | speedup | PaSh state | parts sent→compiled |
|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | 103 | 200.30 | 14.28 | 14.03x | split | 1→1 |
| osdi/unix50-1 | 628 | 0.12 | 0.61 | 0.19x | split | 2→1 |
| osdi/analytics-mts-1 | 3590 | 18.29 | 18.64 | 0.98x | fell back to bash | 1→0 |
| osdi/nlp-1_1 | 1119 | 14.93 | 81.32 | 0.18x | fell back to bash | 1063→0 |
| osdi/max-temp-process | 930 | 2.87 | 3.17 | 0.90x | fell back to bash | 1→0 |
| osdi/encrypt_files | 628 | 1.37 | 2.97 | 0.46x | fell back to bash | 23→0 |
| osdi/oneliners-sort | 3146 | 27.70 | 9.48 | 2.92x | split | 1→1 |
| osdi/oneliners-top-n | 1049 | 53.23 | 10.73 | 4.96x | split | 1→1 |
| osdi/oneliners-wf | 3146 | 175.27 | 32.06 | 5.47x | split | 1→1 |
| osdi/oneliners-spell | 1055 | 95.72 | 94.92 | 1.01x | fell back to bash | 1→0 |
| osdi/oneliners-diff | 3146 | 32.45 | 32.55 | 1.00x | fell back to bash | 3→0 |
| osdi/oneliners-bi-grams | 1049 | 73.66 | 74.11 | 0.99x | fell back to bash | 2→0 |
| osdi/oneliners-set-diff | 3146 | 53.08 | 53.53 | 0.99x | fell back to bash | 3→0 |
| osdi/oneliners-sort-sort | 1049 | 12.73 | 5.77 | 2.21x | split | 1→1 |
| osdi/oneliners-shortest-scripts | 5 | 19.64 | 19.79 | 0.99x | fell back to bash | 1→0 |
| osdi/analytics-mts-2 | 3590 | 18.34 | 18.64 | 0.98x | fell back to bash | 1→0 |
| osdi/analytics-mts-3 | 3590 | 26.70 | 27.00 | 0.99x | fell back to bash | 1→0 |
| osdi/analytics-mts-4 | 3590 | 21.49 | 21.79 | 0.99x | fell back to bash | 1→0 |
