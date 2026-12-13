# The paper's own scripts: our run against the paper's own measurements

Paper = the artifact's `data_final.csv` (64 Xeon E5-2683 cores at 2.1 GHz, 512 GB, width 16, PaSh-JIT flags). Ours = JARVIS `compute` node (64 Xeon Platinum 8358 cores at 2.6 GHz, 251 GB, width 16, same flags, inputs on GPFS), medians of three timed repeats. Speedup = bash seconds ÷ PaSh seconds. The last column is our speedup ÷ the paper's: 1.0 means the same gain.

## PaSh `42a8b87-fixed` (result folder `2026-12-10_114029_1325562_fixed`)

| group | script | input | paper: bash s | paper: PaSh-JIT speedup | ours: bash s | ours: PaSh s | ours: speedup | ours ÷ paper | PaSh did | output = bash |
|---|---|---|---|---|---|---|---|---|---|---|
| Classics | nfa-regex | 103 MB | 43.5 | 10.85x | 200.1 | 14.3 | 13.96x | 1.29 | split | yes |
| Classics | sort | 3,146 MB | 33.7 | 4.91x | 27.8 | 9.5 | 2.92x | 0.59 | split | yes |
| Classics | top-n | 1,049 MB | 36.4 | 4.46x | 53.2 | 10.8 | 4.94x | 1.11 | split | yes |
| Classics | wf | 3,146 MB | 118.7 | 6.43x | 175.2 | 32.1 | 5.46x | 0.85 | split | yes |
| Classics | spell | 1,055 MB | 43.7 | 5.13x | 94.9 | 96.7 | 0.98x | 0.19 | fell back to bash | yes |
| Classics | diff | 3,146 MB | 40.1 | 2.71x | 32.3 | 16.4 | 1.97x | 0.72 | split | yes |
| Classics | bi-grams | 1,049 MB | 66.5 | 6.39x | 74.0 | 74.4 | 0.99x | 0.16 | fell back to bash | yes |
| Classics | set-diff | 3,146 MB | 89.0 | 5.24x | 53.1 | 8.5 | 6.22x | 1.19 | split | yes |
| Classics | sort-sort | 1,049 MB | 17.0 | 2.89x | 12.7 | 6.0 | 2.13x | 0.74 | split | yes |
| Classics | shortest-scripts | 5 MB | 5.1 | 1.62x | 19.7 | 2.4 | 8.15x | 5.04 | split | yes |
| COVID-mts | 1 | 3,590 MB | 83.5 | 9.51x | 18.3 | 8.4 | 2.18x | 0.23 | split | yes |
| COVID-mts | 2 | 3,590 MB | 83.9 | 8.47x | 18.3 | 8.7 | 2.11x | 0.25 | split | yes |
| COVID-mts | 3 | 3,590 MB | 100.3 | 8.23x | 26.7 | 9.0 | 2.96x | 0.36 | split | yes |
| COVID-mts | 4 | 3,590 MB | 25.6 | 3.90x | 21.5 | 4.7 | 4.55x | 1.17 | split | yes |

- **Classics**: 10 scripts compared; geometric mean of ours ÷ paper = **0.76**; 7 of 10 reach at least two thirds of the paper's speedup (the pass rule); 4 of 10 exceed it.
- **COVID-mts**: 4 scripts compared; geometric mean of ours ÷ paper = **0.39**; 1 of 4 reach at least two thirds of the paper's speedup (the pass rule); 1 of 4 exceed it.

