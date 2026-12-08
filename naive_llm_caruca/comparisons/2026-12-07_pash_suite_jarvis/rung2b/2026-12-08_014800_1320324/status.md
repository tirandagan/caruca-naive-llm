# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node c032; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | 103 | 210.86 | 15.03 | 14.03x | split | 3 / 3 / 3 | yes | 210.6 / 213.1 | 46 | 14.1 / 16.3 | 1/1 |
| osdi/unix50-1 | 628 | 0.11 | 0.61 | 0.19x | split | 6 / 3 / 3 | yes | 0.1 / 1.1 | 46 | 1.6 / 1.6 | 2/2 |
| osdi/analytics-mts-1 | 3590 | 108.54 | 7.22 | 15.02x | split | 3 / 3 / 3 | yes | 119.8 / 162.8 | 46 | 22.2 / 35.2 | 1/1 |
| osdi/nlp-1_1 | 1119 | 48.62 | 428.70 | 0.11x | split | 3189 / 3183 / 3183 | yes | 54.0 / 762.6 | 135 | 1.9 / 2.9 | 1063/1063 |
| osdi/max-temp-process | 930 | 14.33 | 1.92 | 7.48x | split | 3 / 3 / 3 | yes | 17.8 / 27.1 | 135 | 13.6 / 18.1 | 1/1 |
| osdi/encrypt_files | 628 | 1.42 | 3.47 | 0.41x | split | 69 / 63 / 63 | NO | 1.3 / 3.5 | 135 | 1.0 / 1.2 | 23/23 |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: load above 2 before a run: osdi/oneliners-nfa-regex [1.08, 1.01, 1.22, 1.0, 5.41, 6.82]
- RED: split but slower than bash: osdi/unix50-1 bash 0.11 s, PaSh 0.61 s (finding or fault; see input size)
- RED: load above 2 before a run: osdi/unix50-1 [7.29, 7.29, 7.29, 7.29, 7.29, 7.29]
- RED: load above 2 before a run: osdi/analytics-mts-1 [2.11, 1.3, 1.1, 1.13, 3.76, 6.68]
- RED: split but slower than bash: osdi/nlp-1_1 bash 48.62 s, PaSh 428.70 s (finding or fault; see input size)
- RED: load above 2 before a run: osdi/nlp-1_1 [3.68, 2.26, 1.54, 1.55, 1.28, 3.34]
- RED: load above 2 before a run: osdi/max-temp-process [1.5, 1.39, 1.33, 1.32, 4.1, 4.1]
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: split but slower than bash: osdi/encrypt_files bash 1.42 s, PaSh 3.47 s (finding or fault; see input size)
- RED: load above 2 before a run: osdi/encrypt_files [3.85, 3.62, 3.62, 3.62, 3.22, 3.22]
