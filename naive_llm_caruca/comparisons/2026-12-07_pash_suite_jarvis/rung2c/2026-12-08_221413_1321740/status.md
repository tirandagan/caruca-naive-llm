# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node b002; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-nfa-regex | 103 | 200.55 | 14.33 | 13.99x | split | 3 / 3 / 3 | yes | 200.3 / 202.0 | 46 | 13.7 / 16.7 | 1/1 |
| osdi/unix50-1 | 628 | 0.11 | 0.61 | 0.19x | split | 6 / 3 / 3 | yes | 0.1 / 1.0 | 46 | 1.6 / 1.8 | 2/2 |
| osdi/analytics-mts-1 | 3590 | 18.39 | 8.43 | 2.18x | split | 3 / 3 / 3 | yes | 29.5 / 69.5 | 46 | 8.5 / 18.3 | 1/1 |
| osdi/nlp-1_1 | 1119 | 14.78 | 356.36 | 0.04x | split | 3189 / 3180 / 3033 | yes | 19.4 / 498.1 | 88 | 1.5 / 2.5 | 1063/1063 |
| osdi/max-temp-process | 930 | 2.87 | 1.77 | 1.62x | split | 3 / 3 / 3 | yes | 3.8 / 12.2 | 88 | 6.2 / 9.2 | 1/1 |
| osdi/encrypt_files | 628 | 1.42 | 3.07 | 0.46x | fell back to bash | 69 / 0 / 0 | NO | 1.4 / 3.1 | 88 | 1.1 / 1.2 | 23/23 |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: split but slower than bash: osdi/unix50-1 bash 0.11 s, PaSh 0.61 s (finding or fault; see input size)
- RED: compiled parts not all executed: osdi/nlp-1_1 r1: 1060 compiled, 0 executed (stderr), 1011 (log)
- RED: compiled parts not all executed: osdi/nlp-1_1 r2: 1060 compiled, 0 executed (stderr), 1011 (log)
- RED: compiled parts not all executed: osdi/nlp-1_1 r3: 1060 compiled, 0 executed (stderr), 1011 (log)
- RED: split but slower than bash: osdi/nlp-1_1 bash 14.78 s, PaSh 356.36 s (finding or fault; see input size)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
- RED: NOTE (not a PaSh fault): osdi/encrypt_files output differs between bash runs too (non-deterministic, e.g. openssl's random salt)
