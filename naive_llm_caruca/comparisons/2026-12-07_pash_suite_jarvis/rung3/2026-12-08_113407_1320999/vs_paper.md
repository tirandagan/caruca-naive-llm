# The paper's own scripts: our run against the paper's own measurements

Paper = the artifact's `data_final.csv` (64 Xeon E5-2683 cores at 2.1 GHz, 512 GB, width 16, PaSh-JIT flags). Ours = JARVIS `compute` node (64 Xeon Platinum 8358 cores at 2.6 GHz, 251 GB, width 16, same flags, inputs on GPFS), medians of three timed repeats. Speedup = bash seconds ÷ PaSh seconds. The last column is our speedup ÷ the paper's: 1.0 means the same gain.

## PaSh `osdi22-ae` (result folder `2026-12-08_113407_1320999`)

| group | script | input | paper: bash s | paper: PaSh-JIT speedup | ours: bash s | ours: PaSh s | ours: speedup | ours ÷ paper | PaSh did | output = bash |
|---|---|---|---|---|---|---|---|---|---|---|
| Classics | nfa-regex | 103 MB | 43.5 | 10.85x | 210.7 | 15.1 | 13.95x | 1.29 | split | yes |
| Classics | sort | 3,146 MB | 33.7 | 4.91x | 166.1 | 22.9 | 7.24x | 1.47 | split | yes |
| Classics | top-n | 1,049 MB | 36.4 | 4.46x | 147.5 | 20.4 | 7.24x | 1.62 | split | yes |
| Classics | wf | 3,146 MB | 118.7 | 6.43x | 463.4 | 61.0 | 7.60x | 1.18 | split | yes |
| Classics | spell | 1,055 MB | 43.7 | 5.13x | 187.7 | 21.1 | 8.88x | 1.73 | split | yes |
| Classics | diff | 3,146 MB | 40.1 | 2.71x | 170.9 | 25.7 | 6.65x | 2.45 | split | yes |
| COVID-mts | 1 | 3,590 MB | 83.5 | 9.51x | 109.7 | 7.3 | 14.95x | 1.57 | split | yes |

- **Classics**: 6 scripts compared; geometric mean of ours ÷ paper = **1.58**; 3 of 6 within a factor of 1.5 of the paper's speedup.
- **COVID-mts**: 1 scripts compared; geometric mean of ours ÷ paper = **1.57**; 0 of 1 within a factor of 1.5 of the paper's speedup.

