# The paper's scripts: PaSh 42a8b87 (today) against PaSh osdi22-ae (the OSDI'22 artifact branch)

Same node class, same inputs, PaSh's own annotation files, width 16, medians of three. Parts = sent → compiled → executed from the compiled script. Flags for the 2022 branch: `--r_split --dgsh_tee --r_split_batch_size 1000000 --parallel_pipelines --profile_driven`.

| script | 42a8b87: PaSh did | parts | bash → PaSh | output = bash | osdi22-ae: PaSh did | parts | bash → PaSh | output = bash |
|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | split | 1→1→1 | 211.0 → 15.1 s (13.99x) | yes | split | 1→1→1 | 210.9 → 15.0 s (14.03x) | yes |
| osdi/unix50-1 | split | 2→1→1 | 0.1 → 0.7 s (0.17x) | yes | split | 2→1→1 | 0.1 → 0.6 s (0.19x) | yes |
| osdi/analytics-mts-1 | fell back to bash | 1→0→0 | 108.4 → 108.9 s (1.00x) | yes | split | 1→1→1 | 108.5 → 7.2 s (15.02x) | yes |
| osdi/nlp-1_1 | fell back to bash | 1063→0→0 | 48.6 → 114.7 s (0.42x) | yes | split | 1063→1061→1061 | 48.6 → 428.7 s (0.11x) | yes |
| osdi/max-temp-process | fell back to bash | 1→0→0 | 14.3 → 14.6 s (0.98x) | yes | split | 1→1→1 | 14.3 → 1.9 s (7.48x) | yes |
| osdi/encrypt_files | fell back to bash | 23→0→0 | 1.6 → 3.2 s (0.49x) | NO | split | 23→21→21 | 1.4 → 3.5 s (0.41x) | NO |
