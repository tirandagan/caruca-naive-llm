# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node c038; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | 103 | 200.24 | 14.23 | 14.07x | split | 3 / 3 / 3 | yes | 200.0 / 202.3 | 46 | 14.3 / 16.2 | 1/1 |
| osdi/unix50-1 | 628 | 0.12 | 0.57 | 0.20x | split | 6 / 3 / 3 | yes | 0.1 / 1.0 | 46 | 1.8 / 1.9 | 2/2 |
| osdi/analytics-mts-1 | 3590 | 18.34 | 4.82 | 3.80x | split | 3 / 3 / 3 | yes | 29.5 / 70.3 | 46 | 14.2 / 19.1 | 1/1 |
| osdi/nlp-1_1 | 1119 | 15.73 | 363.88 | 0.04x | split | 3189 / 3183 / 3183 | yes | 19.3 / 647.2 | 135 | 1.9 / 2.8 | 1063/1063 |
| osdi/max-temp-process | 930 | 2.87 | 1.67 | 1.72x | split | 3 / 3 / 3 | yes | 3.7 / 12.0 | 136 | 6.8 / 11.1 | 1/1 |
| osdi/encrypt_files | 628 | 2.07 | 3.42 | 0.60x | split | 69 / 63 / 63 | NO | 1.3 / 3.5 | 136 | 1.1 / 1.1 | 23/23 |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: load above 2 before a run: osdi/oneliners-nfa-regex [1.2, 1.07, 1.0, 1.05, 4.36, 6.94]
- RED: split but slower than bash: osdi/unix50-1 bash 0.12 s, PaSh 0.57 s (finding or fault; see input size)
- RED: load above 2 before a run: osdi/unix50-1 [8.95, 8.95, 8.95, 8.95, 8.95, 8.95]
- RED: load above 2 before a run: osdi/analytics-mts-1 [6.83, 5.24, 4.46, 3.76, 5.94, 6.99]
- RED: split but slower than bash: osdi/nlp-1_1 bash 15.73 s, PaSh 363.88 s (finding or fault; see input size)
- RED: load above 2 before a run: osdi/nlp-1_1 [5.19, 4.15, 3.6, 3.11, 2.03, 1.33]
- RED: bash repeat spread > 1.2: osdi/max-temp-process [3.472, 2.867, 2.817]
- RED: load above 2 before a run: osdi/max-temp-process [2.75, 2.61, 2.61, 2.56, 2.56, 2.56]
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: bash repeat spread > 1.2: osdi/encrypt_files [2.167, 1.366, 2.067]
- RED: split but slower than bash: osdi/encrypt_files bash 2.07 s, PaSh 3.42 s (finding or fault; see input size)
- RED: load above 2 before a run: osdi/encrypt_files [3.48, 3.28, 3.28, 3.1, 2.85, 2.85]
