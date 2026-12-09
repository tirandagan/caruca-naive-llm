# The paper's own scripts: our run against the paper's own measurements

Paper = the artifact's `data_final.csv` (64 Xeon E5-2683 cores at 2.1 GHz, 512 GB, width 16, PaSh-JIT flags). Ours = JARVIS `compute` node (64 Xeon Platinum 8358 cores at 2.6 GHz, 251 GB, width 16, same flags, inputs on GPFS), medians of three timed repeats. Speedup = bash seconds ÷ PaSh seconds. The last column is our speedup ÷ the paper's: 1.0 means the same gain.

## PaSh `osdi22-ae` (result folder `2026-12-08_142825_1321220`)

| group | script | input | paper: bash s | paper: PaSh-JIT speedup | ours: bash s | ours: PaSh s | ours: speedup | ours ÷ paper | PaSh did | output = bash |
|---|---|---|---|---|---|---|---|---|---|---|
| Classics | nfa-regex | 103 MB | 43.5 | 10.85x | 200.1 | 14.2 | 14.11x | 1.30 | split | yes |
| Classics | sort | 3,146 MB | 33.7 | 4.91x | 27.5 | 9.3 | 2.95x | 0.60 | split | yes |
| Classics | top-n | 1,049 MB | 36.4 | 4.46x | 53.2 | 10.6 | 5.00x | 1.12 | split | yes |
| Classics | wf | 3,146 MB | 118.7 | 6.43x | 175.1 | 32.1 | 5.46x | 0.85 | split | yes |
| Classics | spell | 1,055 MB | 43.7 | 5.13x | 94.4 | 12.0 | 7.88x | 1.53 | split | yes |
| Classics | diff | 3,146 MB | 40.1 | 2.71x | 32.0 | 14.0 | 2.28x | 0.84 | split | yes |
| Classics | bi-grams | 1,049 MB | 66.5 | 6.39x | 73.8 | 19.6 | 3.76x | 0.59 | split | yes |
| Classics | set-diff | 3,146 MB | 89.0 | 5.24x | 53.1 | 8.4 | 6.34x | 1.21 | split | yes |
| Classics | sort-sort | 1,049 MB | 17.0 | 2.89x | 12.7 | 5.8 | 2.19x | 0.76 | split | yes |
| Classics | shortest-scripts | 5 MB | 5.1 | 1.62x | 19.4 | 2.3 | 8.55x | 5.29 | split | yes |
| COVID-mts | 1 | 3,590 MB | 83.5 | 9.51x | 18.3 | 4.9 | 3.75x | 0.39 | split | yes |
| COVID-mts | 2 | 3,590 MB | 83.9 | 8.47x | 18.4 | 5.2 | 3.55x | 0.42 | split | yes |
| COVID-mts | 3 | 3,590 MB | 100.3 | 8.23x | 26.7 | 5.5 | 4.82x | 0.59 | split | yes |
| COVID-mts | 4 | 3,590 MB | 25.6 | 3.90x | 21.5 | 4.9 | 4.42x | 1.13 | split | yes |

- **Classics**: 10 scripts compared; geometric mean of ours ÷ paper = **1.11**; 8 of 10 reach at least two thirds of the paper's speedup (the pass rule); 5 of 10 exceed it.
- **COVID-mts**: 4 scripts compared; geometric mean of ours ÷ paper = **0.58**; 1 of 4 reach at least two thirds of the paper's speedup (the pass rule); 1 of 4 exceed it.

