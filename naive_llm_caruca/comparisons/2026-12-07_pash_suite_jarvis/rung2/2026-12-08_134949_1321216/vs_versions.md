# The paper's scripts under 3 PaSh versions: `42a8b87`, `42a8b87-fixed`, `osdi22-ae`

Same node class, same inputs, PaSh's own annotation files, width 16, medians of three. Parts = sent → compiled → executed from the compiled script. `42a8b87`: flags defaults, locale C, folder `2026-12-08_134949_1321216`; `42a8b87-fixed`: flags defaults, locale C, folder `2026-12-08_221413_1321740`; `osdi22-ae`: flags --r_split --dgsh_tee --r_split_batch_size 1000000 --parallel_pipelines --profile_driven, locale C, folder `2026-12-08_140047_1321218`.

| script | 42a8b87: PaSh did | parts | bash → PaSh | output = bash | 42a8b87-fixed: PaSh did | parts | bash → PaSh | output = bash | osdi22-ae: PaSh did | parts | bash → PaSh | output = bash |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | split | 1→1→1 | 200.4 → 14.3 s (14.03x) | yes | split | 1→1→1 | 200.5 → 14.3 s (13.99x) | yes | split | 1→1→1 | 200.2 → 14.2 s (14.07x) | yes |
| osdi/unix50-1 | split | 2→1→1 | 0.1 → 0.6 s (0.19x) | yes | split | 2→1→1 | 0.1 → 0.6 s (0.19x) | yes | split | 2→1→1 | 0.1 → 0.6 s (0.20x) | yes |
| osdi/analytics-mts-1 | fell back to bash | 1→0→0 | 18.3 → 18.6 s (0.99x) | yes | split | 1→1→1 | 18.4 → 8.4 s (2.18x) | yes | split | 1→1→1 | 18.3 → 4.8 s (3.80x) | yes |
| osdi/nlp-1_1 | not run |  |  |  | split | 1063→1060→1011 | 14.8 → 356.4 s (0.04x) | yes | split | 1063→1061→1061 | 15.7 → 363.9 s (0.04x) | yes |
| osdi/max-temp-process | not run |  |  |  | split | 1→1→1 | 2.9 → 1.8 s (1.62x) | yes | split | 1→1→1 | 2.9 → 1.7 s (1.72x) | yes |
| osdi/encrypt_files | not run |  |  |  | fell back to bash | 23→0→0 | 1.4 → 3.1 s (0.46x) | NO | split | 23→21→21 | 2.1 → 3.4 s (0.60x) | NO |
