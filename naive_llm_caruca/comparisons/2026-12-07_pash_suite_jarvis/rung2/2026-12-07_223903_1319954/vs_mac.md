# JARVIS (node c032, 64 cores, width 16) next to the Mac VM (8 cores, width 8), PaSh's own files

Small inputs on both. Mac numbers: November 2026 run, `full_run/`, medians of the timed repeats through the report's record pipeline. Speedup = bash ÷ PaSh (above 1 means PaSh was faster).

| script | input MB Mac / JARVIS | bash s Mac / JARVIS | PaSh s Mac (w8) / JARVIS (w16) | speedup Mac / JARVIS | PaSh state Mac / JARVIS | parts sent→compiled Mac / JARVIS |
|---|---|---|---|---|---|---|
| oneliners/nfa-regex | 10 / 10 | 8.23 / 21.04 | 1.94 / 1.97 | 4.25x / 10.70x | split / split | 1→1 / 1→1 |
| unixfun/1 | 31 / 31 | 0.07 / 0.12 | 0.20 / 0.56 | 0.34x / 0.20x | split / split | 1→1 / 1→1 |
| covid/1 | 3590 / 3590 | 10.01 / 26.89 | 6.73 / 13.93 | 1.49x / 1.93x | split / split | 1→1 / 1→1 |
| nlp/count_words | 1119 / 1119 | 30.30 / 153.52 | 47.92 / 342.35 | 0.63x / 0.45x | fell back to bash / fell back to bash | 3002→0 / 3002→0 |
| weather/temp-analytics | 930 / 930 | 4.35 / 28.65 | 4.58 / 29.15 | 0.95x / 0.98x | fell back to bash / fell back to bash | 5→0 / 5→0 |
| analytics/nginx | 128 / 128 | 1.30 / 4.57 | 1.48 / 5.42 | 0.88x / 0.84x | fell back to bash / fell back to bash | 10→0 / 10→0 |

## The paper's own scripts (no Mac counterpart)

| script | input MB | bash s | PaSh s (w16) | speedup | PaSh state | parts sent→compiled |
|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | 103 | 210.96 | 15.08 | 13.99x | split | 1→1 |
| osdi/unix50-1 | 628 | 0.11 | 0.67 | 0.17x | split | 2→1 |
| osdi/analytics-mts-1 | 3590 | 108.39 | 108.87 | 1.00x | fell back to bash | 1→0 |
| osdi/nlp-1_1 | 1119 | 48.58 | 114.71 | 0.42x | fell back to bash | 1063→0 |
| osdi/max-temp-process | 930 | 14.33 | 14.63 | 0.98x | fell back to bash | 1→0 |
| osdi/encrypt_files | 628 | 1.57 | 3.17 | 0.49x | fell back to bash | 23→0 |
