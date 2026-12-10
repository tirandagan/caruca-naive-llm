# Rung 2: one script per group, small inputs, bash vs PaSh's own files

Width 16 on node b003; medians of the timed repeats; speedup = bash ÷ PaSh.

| script | input MB | bash s | PaSh s | speedup | PaSh state | parts sent / compiled / executed | output = bash | CPU s bash / PaSh | peak RSS MB | cores busy mean / peak | width lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| osdi/oneliners-spell | 1055 | 96.37 | 12.28 | 7.85x | split | 3 / 3 / 3 | yes | 169.9 / 214.4 | 1001 | 17.8 / 36.3 | 1/1 |

## Not run on the bare install

- web-search: needs pandoc and Koala's Node.js install (sudo apt)
- file-mod: needs ffmpeg and ImageMagick built with sudo
- bio: needs samtools built with sudo
- web-index (paper): needs pandoc
- pkg: excluded by Tiran (needs makedeb, root)

## Traps

- RED: load above 2 before a run, not from our own previous run (tenant?): osdi/oneliners-spell [2.11]
