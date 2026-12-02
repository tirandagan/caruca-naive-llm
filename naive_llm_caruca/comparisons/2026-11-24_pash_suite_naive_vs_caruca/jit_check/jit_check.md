<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm analysis document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Did PaSh run the parallel scripts it compiled?

Written 2026-12-01 by `count_jit.py` from the saved PaSh debug logs and run records of the three suite runs. Every number is a count; the prose between the tables says what each count means. Terms: a **part** is a piece of a script that PaSh sends to its compiler (a pipeline, a command, a loop body on each pass). A part is **compiled** when the compiler returns a parallel script for it. That script is **executed** when PaSh's runtime names it as the script it runs; otherwise PaSh runs the part's **original** text. A compiled script **splits** a command when it contains a splitter: `r_split` hands out round-robin batches of 1 MB, `auto-split` hands out consecutive chunks. A **copy** is one start of a split command's program.

## 1. The machine and PaSh's settings

| | This run (all three sessions) | The OSDI'22 paper (Kallas et al., section 7) |
|---|---|---|
| Machine | Lima virtual machine `pash` on a Mac (Apple M5 Pro, 18 cores): **8 virtual CPUs**, 8 GiB, Ubuntu 24.04.4 LTS, Linux 6.8.0-147-generic, aarch64 | 64 physical Intel Xeon E5-2683 cores at 2.1 GHz, 512 GB |
| PaSh's width (copies per split) | **8** in every log: 32,997 of 32,997 `Selected width` lines say 8 | 16 (the artifact's `run.par.sh`) |
| PaSh version | commit `42a8b87` (main, Sept 2026), annotations 0.2.4; `pash -w 8 -d 2 --log_file <file> --local-annotations-dir <set> <script> <args>` | the 2022 artifact |
| Inputs | Koala's smallest sizes: one-liners 10 to 30 MB, Unix50 30 MB, COVID 3.6 GB; the larger run copies each input 10 or 30 times (about 1 GB) | Classics 14 GB, Unix50 21 GB, COVID 3.4 GB, NLP 1,060 books, weather 36 GB, the rest 2 to 100 GB (Table 1 of the paper) |
| Known-good speedup in this machine | 4.47x at width 8 on a CPU-bound `grep` over 2.6 M lines (`ai_docs/docs/pash_vm_setup.md`, 2026-10) | average 5.86x, maximum 33.7x over bash on 64 cores |

So the machine could run 8 copies at once, PaSh asked for 8 every time, and the same machine has shown a 4.5x gain when a command has enough data to split.

## 2. What happened to every part PaSh was sent

One row per annotation set and pass. The **timed pass** is the one Table 1 of the report measures; the **instrumented pass** ran first with stand-in programs that count every program start. Only the first repeat's logs were kept; repeats 2 and 3 were timed with the same settings and their logs deleted. "Cut logs" are the loop scripts whose logs were shortened for the Mac copy (first 2,000 and last 500 lines kept; the first session marks the cut with `=== [cut for the Mac copy ...] ===`, the second with `... [N lines cut] ...`); for those, parts sent and compiled come from the runner's record (made in the VM from the whole log), and the executed count covers only the kept lines, so it is a lower bound.

| Run | Annotation set | Pass | Parts sent | Compiled | Compiled and executed from the compiled script | Compiled, never executed (whole logs only) | Run as the original text (sent less compiled) | Compiled scripts with a round-robin splitter | With a chunk splitter | Scripts with a compiled part | Cut logs |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first session | PaSh's own files | timed | 88,900 | 42 | 42 | 0 | 88,858 | 41 | 0 | 42 of 86 | 25 |
| first session | PaSh's own files | instrumented | 88,900 | 42 | 42 | 0 | 88,858 | 41 | 0 | 42 of 86 | 25 |
| first session | the naive LLM | timed | 88,900 | 44 | 44 | 0 | 88,856 | 43 | 23 | 44 of 86 | 25 |
| first session | the naive LLM | instrumented | 88,900 | 44 | 44 | 0 | 88,856 | 43 | 23 | 44 of 86 | 25 |
| first session | the naive LLM, second sed file (logs kept for 40 of its 52 scripts) | timed | 88,849 | 4 | 4 | 0 | 88,845 | 4 | 4 | 4 of 40 | 25 |
| first session | the naive LLM, second sed file (logs kept for 40 of its 52 scripts) | instrumented | 88,849 | 4 | 4 | 0 | 88,845 | 4 | 4 | 4 of 40 | 25 |
| first session | Caruca, PaSh grammars (8 commands) | timed | 88,900 | 30 | 30 | 0 | 88,870 | 29 | 0 | 30 of 86 | 25 |
| first session | Caruca, PaSh grammars (8 commands) | instrumented | 88,900 | 30 | 30 | 0 | 88,870 | 29 | 0 | 30 of 86 | 25 |
| first session | Caruca, main grammar where it has one | timed | 88,900 | 42 | 42 | 0 | 88,858 | 41 | 0 | 42 of 86 | 25 |
| first session | Caruca, main grammar where it has one | instrumented | 88,900 | 42 | 42 | 0 | 88,858 | 41 | 0 | 42 of 86 | 25 |
| first session | PaSh's own files, second copy (control) | timed | 88,900 | 42 | 42 | 0 | 88,858 | 41 | 0 | 42 of 86 | 25 |
| second session | PaSh's own files | timed | 88,900 | 42 | 42 | 0 | 88,858 | 41 | 0 | 42 of 86 | 25 |
| second session | PaSh's own files | instrumented | 88,900 | 42 | 42 | 0 | 88,858 | 41 | 0 | 42 of 86 | 25 |
| second session | Caruca, PaSh grammars (53 commands) | timed | 88,900 | 53 | 53 | 0 | 88,847 | 29 | 0 | 53 of 86 | 25 |
| second session | Caruca, PaSh grammars (53 commands) | instrumented | 88,900 | 53 | 53 | 0 | 88,847 | 29 | 0 | 53 of 86 | 25 |
| second session | Caruca, full grammars where traceable | timed | 88,900 | 64 | 64 | 0 | 88,836 | 40 | 0 | 64 of 86 | 25 |
| second session | Caruca, full grammars where traceable | instrumented | 88,900 | 64 | 64 | 0 | 88,836 | 40 | 0 | 64 of 86 | 25 |
| second session | PaSh's own files, second copy (control) | timed | 88,900 | 42 | 42 | 0 | 88,858 | 41 | 0 | 42 of 86 | 25 |
| larger inputs | PaSh's own files | timed | 43 | 41 | 41 | 0 | 2 | 41 | 0 | 41 of 43 | 0 |
| larger inputs | PaSh's own files | instrumented | 43 | 41 | 41 | 0 | 2 | 41 | 0 | 41 of 43 | 0 |
| larger inputs | the naive LLM, second sed file | timed | 43 | 43 | 43 | 0 | 0 | 43 | 23 | 43 of 43 | 0 |
| larger inputs | the naive LLM, second sed file | instrumented | 43 | 43 | 43 | 0 | 0 | 43 | 23 | 43 of 43 | 0 |
| larger inputs | Caruca, PaSh grammars (53 commands) | timed | 43 | 29 | 29 | 0 | 14 | 29 | 0 | 29 of 43 | 0 |
| larger inputs | Caruca, PaSh grammars (53 commands) | instrumented | 43 | 29 | 29 | 0 | 14 | 29 | 0 | 29 of 43 | 0 |
| larger inputs | PaSh's own files, second copy (control) | timed | 43 | 41 | 41 | 0 | 2 | 41 | 0 | 41 of 43 | 0 |

**Reading.** Over every whole log of every run, pass and set, PaSh compiled 901 parts and its runtime named the compiled script as the one to run for 901 of them: **no compiled part went unexecuted** (this is counted only on whole logs, where it can be certain; 0 found). A part the compiler did not compile runs as its original text by PaSh's design (its runtime runs the original fragment whenever the compiler's reply is not `OK`, `jit_runtime/pash_prepare_call_compiler.sh`), which is the report's "fell back to bash"; the runtime's line for those runs survives in the logs for only 50 of 5,292 such parts in whole logs, because the compilation server's later writes overwrite the shell side's lines (section 7). The compiled-but-no-splitter case is `oneliners/comm` in every set: compiled, nothing in it to split. Under Caruca's 53-command set more parts compile (one per natural-language script, nothing split), hence 53 and 64.

## 3. Did the parallel copies really run?

From the instrumented pass: for each split command, the number of times its program started under PaSh, less the number under bash (the stand-ins count every start; PaSh's own housekeeping calls are left out, `run_koala.py` `counts()`). A split command that started at least twice ran as more than one copy. The band is the largest such number in the script.

| Run | Annotation set | Scripts with a split part | Of those, a split command started 2 times or more | 2 to 3 extra starts | 4 to 7 | 8 to 15 | 16 or more | Largest number of extra starts in one script |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| first session | PaSh's own files | 41 of 86 | 41 of 41 | 0 | 1 | 4 | 36 | 3,677 |
| first session | the naive LLM | 43 of 86 | 43 of 43 | 0 | 2 | 2 | 39 | 3,589 |
| first session | the naive LLM, second sed file | 14 of 52 | 14 of 14 | 0 | 0 | 0 | 14 | 3,678 |
| first session | Caruca, PaSh grammars (8 commands) | 29 of 86 | 29 of 29 | 0 | 3 | 1 | 25 | 90 |
| first session | Caruca, main grammar where it has one | 41 of 86 | 41 of 41 | 1 | 2 | 1 | 37 | 3,677 |
| second session | PaSh's own files | 41 of 86 | 41 of 41 | 0 | 1 | 4 | 36 | 3,677 |
| second session | Caruca, PaSh grammars (53 commands) | 29 of 86 | 29 of 29 | 0 | 3 | 1 | 25 | 150 |
| second session | Caruca, full grammars where traceable | 40 of 86 | 40 of 40 | 0 | 3 | 1 | 36 | 3,677 |
| larger inputs | PaSh's own files | 41 of 43 | 41 of 41 | 0 | 1 | 3 | 37 | 3,677 |
| larger inputs | the naive LLM, second sed file | 43 of 43 | 43 of 43 | 0 | 2 | 0 | 41 | 3,678 |
| larger inputs | Caruca, PaSh grammars (53 commands) | 29 of 43 | 29 of 29 | 0 | 2 | 0 | 27 | 4,710 |

**Worked examples** (first session, timed medians of three runs; input size from the run's invocation record):

| Script | Input | 1 MB batches | PaSh's own files: commands split, extra starts | Seconds under bash | Under PaSh, own files | Under PaSh, naive LLM's files | Under PaSh, Caruca's files |
|---|---:|---:|---|---:|---:|---:|---:|
| `oneliners/nfa-regex` | 10.3 MB | 11 | grep +9, tr +9 | 8.23 | 1.94 | 1.90 | 1.87 |
| `oneliners/sort` | 30.8 MB | 31 | sort +14 | 0.12 | 0.24 | 0.25 | 0.23 |
| `unixfun/1` | 31.5 MB | 32 | cut +30 | 0.07 | 0.20 | 0.21 | 0.21 |
| `unixfun/10` | 31.5 MB | 32 | cut +60, grep +90, sort +28, tr +30 | 0.06 | 0.33 | 0.47 | 0.17 |
| `covid/1` | 3,589.5 MB | 3,590 | cut +3596, sed +3589, sort +14 | 10.01 | 6.73 | 13.19 | 10.37 |
| `covid/4` | 3,589.5 MB | 3,590 | cut +3596, sed +3589, sort +14 | 12.15 | 6.67 | 16.75 | 12.49 |

Each extra start is one copy of the command working on one batch. The regular-expression one-liner's 10 MB input makes about 10 batches (the splitter cuts at line ends), so grep and tr each ran 10 times under PaSh against once under bash, and the script took a quarter of bash's time. A 30 MB Unix50 input makes 30 batches, but bash finishes those scripts in a fraction of a second, so the 30 copies cost more than they save.

## 4. Where there was data to divide, and where there was not

Scripts with a split part, grouped by the size of the script's one input file (scripts that read many files, the natural-language and web-search ones, are in the last band). Time is the geometric mean over the band of each script's median PaSh time divided by its median bash time; below 1 is faster than bash.

| Run | Annotation set | Input band | Scripts | Time ÷ bash time | Faster than bash | Bash median under 1 s |
|---|---|---|---:|---:|---:|---:|
| first session | PaSh's own files | 1 to 8 MB (up to 8 batches) | 1 | 2.54 | 0 of 1 | 1 of 1 |
| first session | PaSh's own files | 8 MB or more | 40 | 2.84 | 11 of 40 | 34 of 40 |
| first session | the naive LLM | 1 to 8 MB (up to 8 batches) | 1 | 2.93 | 0 of 1 | 1 of 1 |
| first session | the naive LLM | 8 MB or more | 42 | 3.71 | 6 of 42 | 36 of 42 |
| first session | Caruca, PaSh grammars (8 commands) | 1 to 8 MB (up to 8 batches) | 1 | 2.83 | 0 of 1 | 1 of 1 |
| first session | Caruca, PaSh grammars (8 commands) | 8 MB or more | 28 | 4.60 | 1 of 28 | 26 of 28 |
| larger inputs | PaSh's own files | 8 MB or more | 41 | 1.08 | 22 of 41 | 7 of 41 |
| larger inputs | the naive LLM, second sed file | 8 MB or more | 43 | 1.51 | 17 of 43 | 7 of 43 |
| larger inputs | Caruca, PaSh grammars (53 commands) | 8 MB or more | 29 | 1.86 | 8 of 29 | 7 of 29 |

At the small size no script with a split part has an input under 1 MB, so every split did hand out several batches; the problem is how little work each batch holds. 45 of 86 scripts finish in under one second under bash, and PaSh pays about 0.11 s of start-up per script plus a compile per part before any copy starts (the report's overhead model), so on those scripts the copies cannot pay for themselves. With the inputs copied 10 or 30 times (the last rows) the same split decisions bring PaSh's own files from 2.84 to 1.08 times bash's time over the 41 split scripts, 22 of them faster than bash; the report's section 6 separates the 29 scripts that do real work (0.77 of bash's time) from the 14 that only split `cat`.

## 5. Against the OSDI'22 paper

The paper (Kallas, Mustafa, Bielak, Karnikis, Dang, Greenberg, Vasilakis, *Practically Correct, Just-in-Time Shell Script Parallelization*, OSDI 2022) reports an average speedup of 5.86x and a maximum of 33.7x over bash. Its conditions differ from this run's in four ways, and it describes the small-input effect itself.

| | The paper | This run |
|---|---|---|
| Cores | 64 | 8 virtual CPUs |
| Copies per split | 16 | 8 |
| Classics / Unix50 inputs | 14 GB / 21 GB | 10 to 30 MB / 30 MB (small); about 1 GB in the larger run |
| COVID inputs (like for like) | 3.4 GB | 3.6 GB, the one group at the paper's size |
| Where the 20 to 33x come from | the loop scripts of Table 1 rows 8 to 13 (media conversion, log analysis, package builds, encryption): PaSh runs loop iterations concurrently ("dependency untangling"); the paper's Figure 7 gives 8.17x with it and 0.55x without, over rows 5, 6 and 8 to 13 | those scripts are not in this suite; Koala's file-mod, log-analysis and bio stand-ins ran but their parts are mostly single commands that no set splits |
| The paper on small inputs | "Inputs that are smaller than c_split's block size lead to a single block and thus sequential execution" (section 6.2; block size 1 MB). "PaSh-JIT decelerates 14 scripts" with "short sequential running times (8ms-10s)" or tight loops, e.g. Unix50's `20.sh` from 8 ms under bash to 1.3 s (section 7.2). JIT overhead "about 47ms per JIT invocation" (section 7.3) | 45 of 86 scripts under 1 s under bash; the natural-language scripts send thousands of loop-body parts |

**The like-for-like group.** The five COVID scripts read a 3.6 GB file at both sizes (Koala's small input; the paper's input was 3.4 GB of the same kind of bus telemetry). Seconds, medians of three timed runs:

| Script | Bash | PaSh's own files | Naive LLM's files | Caruca's files | Bash ÷ PaSh's own |
|---|---:|---:|---:|---:|---:|
| `covid/1` (first session) | 10.0 | 6.7 | 13.2 | 10.4 | 1.49x |
| `covid/2` (first session) | 10.1 | 7.1 | 14.5 | 10.6 | 1.42x |
| `covid/3` (first session) | 14.8 | 7.5 | 17.9 | 14.8 | 1.98x |
| `covid/4` (first session) | 12.2 | 6.7 | 16.8 | 12.5 | 1.82x |
| `covid/5` (first session) | 11.1 | 11.1 | 11.4 | 11.0 | 1.00x |
| `covid/1` (larger-input run) | 10.4 | 7.2 | 10.6 | 10.5 | 1.43x |
| `covid/2` (larger-input run) | 10.6 | 7.5 | 11.1 | 10.9 | 1.40x |
| `covid/3` (larger-input run) | 15.3 | 8.1 | 10.1 | 15.8 | 1.87x |
| `covid/4` (larger-input run) | 13.2 | 7.2 | 10.1 | 12.7 | 1.82x |

The paper's box plot (its Figure 6; it prints no per-group number) puts COVID-mts at roughly 12 to 15x on 64 cores with 16 copies. Here the same kind of data gives 1.4 to 2x on 8 virtual CPUs with 8 copies, and `covid/5` is not split by any set (`covid/5` was not in the larger-input run). The paper's conditions were not reproduced and were not the aim of this run, which compares annotation sets against each other under one setting.

## 6. The report's "start-up removed" row, before and after the fix

The row is computed by `../overhead_adjusted.py`. Before 2026-12-01 it kept only records tagged `main`, which in the first session is the first timed repeat alone (repeats 2 and 3 are tagged `repeats`, the redone runs `redo-r1` and `redo-r3`), and that first repeat includes web-search's broken run (bash 17.8 s, PaSh about 54 s without `node`). The second session tagged every repeat `main`. The fixed script uses the same records as the report's other numbers (`prep_full_records.py`: all repeats, broken runs replaced by the redone ones). Values are geometric means over the 72 scripts with a bash median over 0.05 s; the report pools PaSh's own files over the two sessions by geometric mean. The model's constants (0.11 s per script, 6 ms per part) are kept; refitted on all repeats they come out at 0.12 s and 6.3 ms, which would move every adjusted value by about the same small amount and change no comparison.

| Set (session) | Measured, before | Measured, after | Start-up removed, before | After | One-pass scripts, before | After |
|---|---:|---:|---:|---:|---:|---:|
| pash-own | 1.69 | 1.68 | 1.03 | 1.03 | 0.62 (11) | 0.65 (10) |
| naive | 1.95 | 1.92 | 1.26 | 1.14 | 0.88 (11) | 0.93 (10) |
| pash-own-copy | 1.70 | 1.66 | 1.04 | 1.02 | 0.62 (11) | 0.64 (10) |
| 2:pash-own | 1.62 | 1.62 | 0.92 | 0.92 | 0.64 (10) | 0.64 (10) |
| 2:caruca-pash-all | 1.76 | 1.76 | 1.05 | 1.05 | 0.85 (10) | 0.85 (10) |
| 2:caruca-main-all | 1.77 | 1.77 | 1.09 | 1.09 | 0.73 (10) | 0.73 (10) |
| PaSh's own, pooled (the report's cell) | 1.65 | 1.65 | 0.97 | 0.97 | 0.63 | 0.64 |

The measured ratios say the plain fact: with every set PaSh took longer than bash at the small size. The 0.97 was never a 3 % gain over bash; it is what is left after an estimated start-up cost is taken off, and it is reported so that the three sets can be compared on the work their splits do.

## 7. Method

**The log lines and what each proves.** PaSh was run as `pash -w 8 -d 2 --log_file <log> --local-annotations-dir <set> <script>` (`run_koala.py` line 541). At debug level 2 PaSh's compilation server logs `Received data: Compile:<file>` when a part arrives and `Optimized script saved in: <file>` when it has written a parallel script for it (PaSh `compiler/compilation_server.py:198`, `compiler/compilation.py:119`), and PaSh's runtime logs `(4) Will execute script in <path>:` followed by the script's text just before running it (`jit_runtime/pash_restore_state_and_execute.sh:19-20`). A path ending in `pash_<digits>` is the compiled script; a path ending in `tmp<letters>` is the part's original text, which PaSh runs when the compiler returned an error. The compiled script's text shows the splitter (`runtime/r_split` or `runtime/auto-split.sh`) and the copies (`runtime/r_wrap bash -c '<command>'`, 8 per split command).

**Why the runtime's line is often missing for parts run as original text.** PaSh's compilation server opens the `--log_file` for writing from the start (Python logging, `filemode="w"`, `compiler/config.py`) and keeps its own write position, while the shell side appends to the file's end (`>>`, `pa.sh`). After the shell appends, the server's next write lands at its own position and overwrites what the shell wrote. The logs show it: the preprocessor's first line ends mid-word in the server's first line (`...scrDaemon:  Received data:`). The shell's `(4)` line and the script text survive when nothing is written by the server after them, which is the case for a compiled part (it is run after the server's last message about it) and not for a run of the original text that another part follows. So `(4)` lines can only be lost, never invented: a compiled part with a surviving `(4)` line naming its compiled script was run from that script, and every compiled part in every whole log has one.

**What is not used.** The server's `Process: N exited. Exec time was:` lines are sent before a foreground part runs, so they do not time it. `Got response from compilation-server: ERROR` does not appear for every failure (noted 2026-11-22). The warning PaSh prints at the default debug level only says whether any part at all was parallelized.

**Copies that ran.** In the instrumented pass every program on the scripts' PATH is a stand-in that records its start and then runs the real program; the runner subtracts PaSh's own housekeeping calls and compares the per-command counts with bash's run of the same script (`run_koala.py`, `counts()` and the `more_starts_than_bash` field). The timed pass has no stand-ins, so there its evidence is the log alone.

**Cut logs.** `full_run/copy_out.sh` kept the first 2,000 and last 500 lines of logs longer than 2,500 lines and wrote a marker line where the cut is; the full logs stay in the VM under `~/t024/out/logs/`, `~/t024/out_caruca_all/logs/` and `~/t024/out_large/logs/`. For those logs this script takes parts sent and compiled from the record the runner wrote in the VM, and counts executed compiled scripts only in the kept lines.

**Self-check.** On every whole log (1,307 of 1,757), the recount of parts sent and compiled equals the runner's record; the script stops otherwise. Scripts with a compiled part in the first session's timed pass: PaSh's own 42, the naive LLM 44, Caruca 30 of 86; the report's "scripts with a part split" are 41, 43 and 29, one fewer each because `comm` compiles with nothing to split.

**Files.** `jit_check.jsonl`: one row per log with every count above and the record it was checked against. `count_jit.py`: this script. Inputs: `../full_run/`, `../full_run_caruca_all/`, `../full_run_large/` (logs and records), `../overhead_adjusted.md` for section 6.
