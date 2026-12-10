# The paper's scripts under 3 PaSh versions: `42a8b87`, `42a8b87-fixed`, `osdi22-ae`

Same node class, same inputs, PaSh's own annotation files, width 16, medians of three. Parts = sent → compiled → executed from the compiled script. `42a8b87`: flags defaults, locale C, folder `2026-12-08_221413_1321705`; `42a8b87-fixed`: flags defaults, locale C, folder `2026-12-08_221413_1321740`; `osdi22-ae`: flags --r_split --dgsh_tee --r_split_batch_size 1000000 --parallel_pipelines --profile_driven, locale C, folder `2026-12-08_140047_1321218`.

| script | 42a8b87: PaSh did | parts | bash → PaSh | output = bash | 42a8b87-fixed: PaSh did | parts | bash → PaSh | output = bash | osdi22-ae: PaSh did | parts | bash → PaSh | output = bash |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | split | 1→1→1 | 200.3 → 14.3 s (14.03x) | yes | split | 1→1→1 | 200.5 → 14.3 s (13.99x) | yes | split | 1→1→1 | 200.2 → 14.2 s (14.07x) | yes |
| osdi/unix50-1 | split | 2→1→1 | 0.1 → 0.6 s (0.19x) | yes | split | 2→1→1 | 0.1 → 0.6 s (0.19x) | yes | split | 2→1→1 | 0.1 → 0.6 s (0.20x) | yes |
| osdi/analytics-mts-1 | fell back to bash | 1→0→0 | 18.3 → 18.6 s (0.98x) | yes | split | 1→1→1 | 18.4 → 8.4 s (2.18x) | yes | split | 1→1→1 | 18.3 → 4.8 s (3.80x) | yes |
| osdi/nlp-1_1 | fell back to bash | 1063→0→0 | 14.9 → 81.3 s (0.18x) | yes | split | 1063→1060→1011 | 14.8 → 356.4 s (0.04x) | yes | split | 1063→1061→1061 | 15.7 → 363.9 s (0.04x) | yes |
| osdi/max-temp-process | fell back to bash | 1→0→0 | 2.9 → 3.2 s (0.90x) | yes | split | 1→1→1 | 2.9 → 1.8 s (1.62x) | yes | split | 1→1→1 | 2.9 → 1.7 s (1.72x) | yes |
| osdi/encrypt_files | fell back to bash | 23→0→0 | 1.4 → 3.0 s (0.46x) | NO | fell back to bash | 23→0→0 | 1.4 → 3.1 s (0.46x) | NO | split | 23→21→21 | 2.1 → 3.4 s (0.60x) | NO |
| osdi/oneliners-sort | split | 1→1→1 | 27.7 → 9.5 s (2.92x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/oneliners-top-n | split | 1→1→1 | 53.2 → 10.7 s (4.96x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/oneliners-wf | split | 1→1→1 | 175.3 → 32.1 s (5.47x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/oneliners-spell | fell back to bash | 1→0→0 | 95.7 → 94.9 s (1.01x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/oneliners-diff | fell back to bash | 3→0→0 | 32.5 → 32.6 s (1.00x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/oneliners-bi-grams | fell back to bash | 2→0→0 | 73.7 → 74.1 s (0.99x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/oneliners-set-diff | fell back to bash | 3→0→0 | 53.1 → 53.5 s (0.99x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/oneliners-sort-sort | split | 1→1→1 | 12.7 → 5.8 s (2.21x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/oneliners-shortest-scripts | fell back to bash | 1→0→0 | 19.6 → 19.8 s (0.99x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/analytics-mts-2 | fell back to bash | 1→0→0 | 18.3 → 18.6 s (0.98x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/analytics-mts-3 | fell back to bash | 1→0→0 | 26.7 → 27.0 s (0.99x) | yes | not run |  |  |  | not run |  |  |  |
| osdi/analytics-mts-4 | fell back to bash | 1→0→0 | 21.5 → 21.8 s (0.99x) | yes | not run |  |  |  | not run |  |  |  |
