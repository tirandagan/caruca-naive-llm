# The paper's own scripts: our run against the paper's own measurements

Paper = the artifact's `data_final.csv` (64 Xeon E5-2683 cores at 2.1 GHz, 512 GB, width 16, PaSh-JIT flags). Ours = JARVIS `compute` node (64 Xeon Platinum 8358 cores at 2.6 GHz, 251 GB, width 16, same flags, inputs on GPFS), medians of three timed repeats. Speedup = bash seconds ÷ PaSh seconds. The last column is our speedup ÷ the paper's: 1.0 means the same gain.

## PaSh `osdi22-ae` (result folder `2026-12-08_221414_1321709_spell`)

| group | script | input | paper: bash s | paper: PaSh-JIT speedup | ours: bash s | ours: PaSh s | ours: speedup | ours ÷ paper | PaSh did | output = bash |
|---|---|---|---|---|---|---|---|---|---|---|
| Classics | spell | 1,055 MB | 43.7 | 5.13x | 96.4 | 12.3 | 7.85x | 1.53 | split | yes |

- **Classics**: 1 scripts compared; geometric mean of ours ÷ paper = **1.53**; 1 of 1 reach at least two thirds of the paper's speedup (the pass rule); 1 of 1 exceed it.

