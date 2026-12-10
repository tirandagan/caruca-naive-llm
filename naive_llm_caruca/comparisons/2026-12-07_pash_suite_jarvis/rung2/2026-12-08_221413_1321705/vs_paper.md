# The paper's own scripts: our run against the paper's own measurements

Paper = the artifact's `data_final.csv` (64 Xeon E5-2683 cores at 2.1 GHz, 512 GB, width 16, PaSh-JIT flags). Ours = JARVIS `compute` node (64 Xeon Platinum 8358 cores at 2.6 GHz, 251 GB, width 16, same flags, inputs on GPFS), medians of three timed repeats. Speedup = bash seconds ÷ PaSh seconds. The last column is our speedup ÷ the paper's: 1.0 means the same gain.

## PaSh `42a8b87` (result folder `2026-12-08_221413_1321705`)

| group | script | input | paper: bash s | paper: PaSh-JIT speedup | ours: bash s | ours: PaSh s | ours: speedup | ours ÷ paper | PaSh did | output = bash |
|---|---|---|---|---|---|---|---|---|---|---|
| Classics | nfa-regex | 103 MB | 43.5 | 10.85x | 200.3 | 14.3 | 14.03x | 1.29 | split | yes |
| Classics | sort | 3,146 MB | 33.7 | 4.91x | 27.7 | 9.5 | 2.92x | 0.60 | split | yes |
| Classics | top-n | 1,049 MB | 36.4 | 4.46x | 53.2 | 10.7 | 4.96x | 1.11 | split | yes |
| Classics | wf | 3,146 MB | 118.7 | 6.43x | 175.3 | 32.1 | 5.47x | 0.85 | split | yes |
| Classics | spell | 1,055 MB | 43.7 | 5.13x | 95.7 | 94.9 | 1.01x | 0.20 | fell back to bash | yes |
| Classics | diff | 3,146 MB | 40.1 | 2.71x | 32.5 | 32.6 | 1.00x | 0.37 | fell back to bash | yes |
| Classics | bi-grams | 1,049 MB | 66.5 | 6.39x | 73.7 | 74.1 | 0.99x | 0.16 | fell back to bash | yes |
| Classics | set-diff | 3,146 MB | 89.0 | 5.24x | 53.1 | 53.5 | 0.99x | 0.19 | fell back to bash | yes |
| Classics | sort-sort | 1,049 MB | 17.0 | 2.89x | 12.7 | 5.8 | 2.21x | 0.76 | split | yes |
| Classics | shortest-scripts | 5 MB | 5.1 | 1.62x | 19.6 | 19.8 | 0.99x | 0.61 | fell back to bash | yes |
| COVID-mts | 1 | 3,590 MB | 83.5 | 9.51x | 18.3 | 18.6 | 0.98x | 0.10 | fell back to bash | yes |
| COVID-mts | 2 | 3,590 MB | 83.9 | 8.47x | 18.3 | 18.6 | 0.98x | 0.12 | fell back to bash | yes |
| COVID-mts | 3 | 3,590 MB | 100.3 | 8.23x | 26.7 | 27.0 | 0.99x | 0.12 | fell back to bash | yes |
| COVID-mts | 4 | 3,590 MB | 25.6 | 3.90x | 21.5 | 21.8 | 0.99x | 0.25 | fell back to bash | yes |
| Unix50 | 1 | 628 MB | 2.7 | 1.52x | 0.1 | 0.6 | 0.19x | 0.12 | split | yes |
| NLP | 1syllable_words | 1,119 MB | 22.8 | 3.93x | 14.9 | 81.3 | 0.18x | 0.05 | fell back to bash | yes |
| AvgTemp | AvgTemp | 930 MB | 1217.2 | 3.46x | 2.9 | 3.2 | 0.90x | 0.26 | fell back to bash | yes |
| for-loops | FileEnc1 | 628 MB | 71.7 | 4.25x | 1.4 | 3.0 | 0.46x | 0.11 | fell back to bash | NO |

- **Classics**: 10 scripts compared; geometric mean of ours ÷ paper = **0.49**; 4 of 10 reach at least two thirds of the paper's speedup (the pass rule); 2 of 10 exceed it.
- **COVID-mts**: 4 scripts compared; geometric mean of ours ÷ paper = **0.14**; 0 of 4 reach at least two thirds of the paper's speedup (the pass rule); 0 of 4 exceed it.
- **Unix50**: 1 scripts compared; geometric mean of ours ÷ paper = **0.12**; 0 of 1 reach at least two thirds of the paper's speedup (the pass rule); 0 of 1 exceed it.
- **NLP**: 1 scripts compared; geometric mean of ours ÷ paper = **0.05**; 0 of 1 reach at least two thirds of the paper's speedup (the pass rule); 0 of 1 exceed it.
- **AvgTemp**: 1 scripts compared; geometric mean of ours ÷ paper = **0.26**; 0 of 1 reach at least two thirds of the paper's speedup (the pass rule); 0 of 1 exceed it.
- **for-loops**: 1 scripts compared; geometric mean of ours ÷ paper = **0.11**; 0 of 1 reach at least two thirds of the paper's speedup (the pass rule); 0 of 1 exceed it.

