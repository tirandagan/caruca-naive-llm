<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm analysis document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Today's PaSh against the 2022 PaSh: what is wrong, in one page

> **Numbers under review (2026-12-08).** The timings in the body were measured under a UTF-8 locale on JARVIS. Pinned to the C locale, the same node gives: COVID script 1, bash 18.3 s; today's PaSh 18.6 s (fell back, 0.99x); the 2022 PaSh 4.8 s (split, 3.8x). Which scripts split and which fall back is unchanged. The body, the PDF and the film still show the UTF-8 figures (108.5 s, 7.2 s, 15x) and will be refreshed.


**Tiran Dagan, 8 December 2026.** Measured on a JARVIS compute node with 64 cores, the OSDI'22 paper's core count. Details and code lines: `pash_2026_vs_2022.md`.

## What we saw

Same node, same inputs, same annotation files, width 16. Two PaSh versions.

| Paper script | Today's PaSh (`42a8b87`, Sep 2026) | 2022 artifact PaSh | The paper |
|---|---|---|---|
| nfa-regex, 100 MB | split, 14x | split, 14x | about 6 to 7x |
| COVID 1.sh, 3.6 GB | **plain bash, 1.0x** | **split, 15x** | 12 to 15x |
| AvgTemp step, 930 MB | **plain bash, 1.0x** | **split, 7.5x** | several x |
| NLP loop, 1,060 books | plain bash, 0.4x | split, 0.1x | 5x at full size |

Where both versions split, the speedups match. Where they differ, today's PaSh refused the script and ran it as bash. The 2022 code split it and hit the paper's number. The machine is fine. The code changed.

## Where today's PaSh fails to parallelize

1. **Any command that writes to a file: `… | uniq -c > out.txt`.** Every NLP script. The weather scripts.
2. **Options written in two common ways:** a value attached to its flag (`head -n1`, `head -1`, `tail -n 1`) and `awk -v NAME=VALUE`. The COVID scripts end in `awk -v`. The AvgTemp step ends in `head -n1`.

## What is wrong

1. **The file descriptor changed shape.** PaSh now parses scripts with the `shasta` library. It reports "standard output" as the pair `('fixed', 1)`. PaSh stores the pair and still asks `== 1`. The answer is never yes. So every output redirection is "unhandled" and the region falls back to bash. The 2022 parser gave the plain number 1. The rest of the code is identical.
2. **The option tables are incomplete, and attached values are not parsed.** The annotation package reads a command word by word. A flag counts only if its table lists it. A value counts only as a separate word. The first unknown word turns the rest into "input files". `-n1` is unknown. `-v` is missing from awk's table. The command then has no standard input. The compiler cannot join the pipeline and stops on its own assertion. In 2022 head and awk had a default rule: standard input in, standard output out, whatever the options.

## How to fix it

1. One line: read the number out of the pair before the `== 1` test (`src/pash/compiler/ir_defs/redirection.py`, line 16).
2. Two small changes in `pash-annotations`: add `-v` and `--assign` to `awk.json`, and let the parser accept a value attached to its flag (`-n1`, `-1`). A fallback of "standard input is used when no file operand is given" would also cover unknown options.

Both are written up for Tiran's review first, as faults B6 and B7 in the project's PaSh faults list. Nothing has been sent upstream.

## How it affected our work so far

- All November comparisons (PaSh's own files, the naive LLM, Caruca; 86 Koala scripts; the larger-input run) ran on today's PaSh. They are fair against each other. All three sets met the same PaSh.
- But the scripts where PaSh ran as bash under all three sets, mainly the NLP and weather groups, were refused by the compiler, not by any annotation file. The paper counts several of them as parallelized.
- The "PaSh slower than bash" result of the 8-core VM had two causes we already knew (1 MB batches on tiny inputs, start-up). These two refusals are a third, and they do not depend on the machine.
- Next: the paper's suite at full size under both PaSh versions. Then the three annotation sets on today's PaSh. The report will show all three side by side.

**Update, 2026-12-08 night.** Both fixes were tried in a separate copy of today's PaSh on JARVIS (the clone is untouched).
The four failing shapes (`head -n1`, `awk -v`, `> file`, `tail -n 1`) now compile and give bash's output. Rerun of the paper's six scripts under the copy: COVID 18.4 → 8.4 s (2.2x; 2022: 4.8 s), AvgTemp 1.6x (2022: 1.7x), the NLP loop
parallelized like 2022. The FileEnc loop still runs as bash (shell-function calls are treated as side-effectful today; a fourth difference). Diff: `rung2c/pash_fixed.diff`.
**Third difference (2026-12-08 late).** With both fixes, the COVID script splits but runs at half the 2022 speed (8.4 s against
4.8 s). Today's `sort` annotation stops parallelizing when `-u` is present; the 2022 one parallelized it and merged with `sort -u -m`,
which is correct. The script's biggest stage therefore runs as one copy. One line to change; listed as B8.

