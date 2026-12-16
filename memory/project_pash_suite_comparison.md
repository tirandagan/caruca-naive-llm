---
name: project-pash-suite-comparison
description: 2026-11-24 goal set by Tiran: run PaSh's whole published benchmark suite (Koala stand-ins) three ways, naive LLM's files vs Caruca's vs PaSh's own, with PaSh's own files filling in for commands a set lacks; pilot = one script, then all
metadata:
  type: project
---
**2026-12-15 EVENING, RUNG 7 DONE:** naive no-cat 1.26x PaSh's own (with cat 1.96x), faster than bash 29/53 (own 33); 20 still >1.10x, 19 = its tr/uniq offers consecutive chunks only (PaSh adds auto-split + join/resplit), spell = refuses col; Caruca no-cat 1.57x (2.19x), lost sort splits, same 9 wrong; records `rung7/merged/`, report rebuilt 15 Dec, reply draft `reply_to_michael_draft.txt` (not sent); the runner's split label lists cat where cat only JOINS consecutive chunks (not a split).

**2026-12-15, GREENBERG'S REPLY + RUNG 7 (task 026):** Michael: annotations describe what *can* split, not what is *profitable*;
performance annotations deferred; rerun without the naive LLM's and Caruca's `cat` annotations. Done as rung 7 on JARVIS (jobs
1347162/64/66 timed, 1347168/70 instrumented; sets bash, pash-own, `naive-sed2-nocat`, `caruca-pash-all-nocat` = the bundles minus
`cat`, PaSh's own IO-only `cat` fills in, never split; same node class, width 16, C locale, 1 h cap as rung 6; prep `~/t025/rung7_prep`;
results `rung7/`, comparison `rung7/compare_nocat.py`). First rows: naive no-cat 1.00-1.07x PaSh's own on Unix50 (rung 6: 1.34-2.74);
Caruca unchanged where it loses the `sort` split. The 13 Dec report's "for the worse" framing of the cat split must follow Michael's reading.

**2026-12-13, THE CAT TAX MEASURED + Q&A SECTION:** the naive LLM's `cat` split costs about 2 s per GB of input (median 2.1 over 12 scripts with a recorded size; paid per megabyte, so big inputs never amortize it; invisible on nfa-regex at 128 s of work per GB); PaSh's compiled plan for wf shows the stage (r_split → 16 `r_wrap bash -c cat` → `cat` of 16 streams → r_split again → the tr copies; 26 s → 36 s); control: 48 of 53 scripts split `cat`, 44 slower, the 5 without run level (4 within 1%) or faster; Unix50 25 of 34 within 15 s under bash explains the 1.48× typical. Report re-dated 13 December with "What is faster, what is slower, and why" (five of Tiran's questions) and Figure 1 (`figures/cat_stage.svg`, `make_figures.py` `explain`/`chart_cat_stage`); untested next step: a diagnostic set = the naive LLM's files minus the `cat` permission.

**2026-12-12, RUNG 6 COMPLETE (53 usable scripts):** weather/temp-analytics, ray-tracing, comm rerun at full size (jobs 1330692, 1330701, 1330700 timed out at 6 h, 1330940 = weather's third round on a second node, merged as phase `extra-round`); own/naive/Caruca output = bash 53/53/44, faster than bash 32/20/8, vs own 1/1.96/2.19; weather 2.77x own, 0.90x naive; weather part records lost in the kill (runner buffers regions/occurrences: a SIGTERM loses them); report re-dated 12 December. Supersedes the 50-script line below.

**2026-12-11, RUNG 6 DONE + REPORT BUILT (Koala full inputs, 50 usable of 56 scripts):** `rung6/merged/`, report
`report/report.pdf` (6 pp, dated 11 Dec, built by make_figures.py -> make_report.py -> build.ts). Own / naive / Caruca: output =
bash 50 / 50 / 41; faster than bash 31 / 20 / 8; geomean vs bash 1.48x / 0.74x / 0.66x (nfa-regex 15.7x); vs own 1 / 1.99 / 2.24.
Cause of naive's slowdown: in all 42 slower scripts its files split `cat` (PaSh's own never do); `r_wrap` forks bash+cat per 1 MB
block. Caruca: loses the `sort` split (19) or splits `cat` (19). **Harness fault found:** weather/temp-analytics and
analytics/ray-tracing never did their work at either size (replay skips Koala execute.sh's `mkdir` of output subfolders), so
rung 5's weather 2.2x is an artefact (corrected); comm_full input empty; diff full = memory exhausted; all dropped by
make_figures.py. Rerun of the three setup-broken scripts offered, not submitted.

**2026-12-10 03:45, RUNG 5 DONE (all 79 scripts, patched PaSh, C locale, 64 cores):** merged `rung5/merged/`
(`three_sets_by_script.md`, `numbers_jarvis.md` on 63 pairable scripts, `excluded.json` = 16 NLP scripts over the cap in the
instrumented pass, `results_all.jsonl`). Own / naive / Caruca: output = bash 63/63 / 63/63 / 53/63; scripts with a parallel part
47 / 50 / 33; uses split 148 / 237 / 133 of 422; geomean speedup 0.24x / 0.18x / 0.22x; time vs own 1.00 / 1.30 / 1.10; covid 2.19x /
1.29x / 0.98x; weather 2.17x / 2.12x / 0.90x; NLP hopeless under all (23 of 66 PaSh runs over the 30-min cap). NLP logs pulled are
large (~500 MB .log.gz under rung5/*nlp*/logs): trim before commit. Next decision: full-size run (oneliners/unixfun), with or
without B8.

**2026-12-09 11:30, NLP replanned:** the instrumented pass (stand-ins) makes a 1,060-iteration loop exceed 30 min per run under
the patched copy (plain: ~6 min), so the NLP slices were split into plain timed jobs (1322618/20/22, REPS=3, `RUNG5_MODES=plain`)
and instrumented jobs (1322619/21/23, REPS=1, `RUN_TIMEOUT=5400`), 22 h each; first-try folders set aside in
`rung5/cancelled_nlp_first_try/`. Rule: on loop scripts, run the instrumented pass as its own job.

**2026-12-09 09:30, rung 5 gotchas:** the November runner's PaSh-side helper reads PaSh's variable dump per bash version
(default 5.2.21 = the VM); JARVIS bash is 5.1.8 → every region's "as PaSh passes them" answers were lost in the first slices
(`count_report.py` dies: "no rows with method 'as PaSh passes them'"); fixed by `PASH_BASH_VERSION` from the node; instrumented-only
reruns 1322556-1322559 (`RUNG5_MODES=instrumented`), merged per (script, pass) by `rung5/merge_slices.py`. Koala's dict.txt was
UTF-8-sorted by the fetch → spell's comm exit 1 → re-sorted under C, spell redone (1322555: own 1.87x, naive 0.79x, Caruca wrong).
opt-parallel cannot run (no mawk on the cluster). `preemptable` also holds compute-v2 nodes (b005-b010, Xeon Gold 6444Y): exclude them.

**2026-12-09 11:00, rung 5 mix slice (1322405, 51 scripts):** at small size all sets lose to bash (geomean 0.19 / 0.14 / 0.18
own / naive / Caruca); weather splits 2.1x under own and naive (fell back unpatched); Caruca wrong output on 10 of 51 (spell,
diff, unixfun 23, 26, 28-33), own and naive 51/51 correct; 4 scripts exit non-zero under bash (ray-tracing, opt-parallel, spell,
temp-analytics). NLP slices due ~21:00.

**2026-12-09 09:00, rung 5 covid slice (1322406):** PaSh's own splits covid 1-4 (2.1-4.6x), naive splits all five but at 1.2-1.6x,
Caruca falls back on all five (sort/sed classes answer nothing; pipe_append on 1 and 4). Why naive is slower: its sort file
withholds commutativity with -u/-s → PaSh funnels the stream through r_merge + auto-split.sh (which COPIES the whole stream to a
temp file and counts lines before splitting) before each parallel sort; its cat file lets PaSh run 16 useless cat copies. Lesson for
the "what accelerates well" question: a non-commutative parallel stage costs a full serialization of the stream; splitting a
pass-through command (cat) is pure overhead. Tested 2026-12-09 (GNU sort 8.32): `sort -u` is order-dependent with -f/-n/-k and `sort -s` with ties, order-independent only bare; the naive file is correct and conservative (missing refinement: bare -u is commutative), PaSh's own refuses -u (B8), 2022 was unsafe. Tiran: never change the naive files retroactively; note it as a finding.

**2026-12-09 08:05, RUNG 5 RUNNING (Tiran's word):** the Koala suite (79 scripts, 6 groups) under `~/pash-fixed` with sets
bash / pash-own / naive-sed2 / caruca-pash-all / pash-own-copy, C locale, width 16, instrumented + 3 repeats; five jobs
1322405 (mix: oneliners+unixfun+weather+analytics), 1322406 (covid), 1322409, 1322411, 1322412 (nlp in three slices, each with its own shadow copy after 1322407/8 collided; the first try 1322396-1322400 died on `git status`, compute nodes have no git); results under
`rung5/<stamp>_<jobid>_<slice>/`; runner `rung5/run_koala_jarvis.py` (= run_koala_caruca_all.py + 21 "# jarvis" changes),
sets built from the PATCHED package + `rung5/bundles/` (naive 82 cmds, Caruca 53). Login-node prep must use real git; the
stand-in git now walks up to the nearest .git. B8 not in the copy. Counting scripts of the November folder still to be adapted.

**2026-12-09 07:40, rung 2 rerun in (1321705, b001, C locale, 24 scripts):** today's PaSh vs the paper on the full Classics +
COVID: 0.49 / 0.14 (2022 branch 1.11 / 0.58); falls back on spell (iconv unannotated: the library shrank 84 → 22 commands, B9),
diff/set-diff (B7 `> fifo`), bi-grams (`.` sourcing + the `Arg` NameError), shortest-scripts (`head -15`, B6), COVID 1-4 (B6);
script-defined functions are side-effectful (B10: encrypt_files, nginx). Where it splits it equals 2022. Next job on Tiran's word:
rung 3 under `~/pash-fixed` (B8 added first if he wants). Runner: output-folder rule widened (`.small` is not a file suffix).

**2026-12-08 23:00, rung 2c result (job 1321740, bigmem b002 = same Xeon 8358):** with B6/B7 fixed, COVID 1.sh splits 2.2x
(2022: 3.8x, gap = B8 `sort -u`), max-temp 1.6x (2022 1.7x), nlp 1_1 1,060/1,063 parts (as slow as 2022, 0.04x at this size);
encrypt_files STILL falls back: "InputOutputInformation for run_tests not provided so considered side-effectful" (a script-defined
shell function; 2022 compiled 21/23) = fourth difference, untraced. Spell redo 7.85x with the C-sorted dict. Three-way table
`rung2c/…/vs_versions.md`. Rung 2 rerun 1321705 still running (Classics under 42a8b87). Jobs ran on `bigmem` after
`jarvis modify ... Partition=compute-short,bigmem,preemptable` (same CPU; see the Jarvis skill's cluster facts).

**2026-12-08 night, way 2 chosen by Tiran:** `~/pash-fixed` on JARVIS = `cp -a ~/pash` (42a8b87) + B7 (`_fd_number()` in
`redirection.py`) + B6 (attached-value branch in BOTH `src/pash/compiler/annotations_utils/util_parsing.py`, which the
daemon runs, and the package's `parser.py`; `awk.json` -v/-F and `tail.json` -n/-c/-s as options); venv repointed; `~/pash`
untouched. Four failing shapes compile under it. Build script `rung2c/patch_pash_fixed.sh`, diff `rung2c/pash_fixed.diff`.
Smoke of the six paper scripts = job 1321740 (rung 2c); `compare_versions.py` now takes N folders → `vs_versions.md`.

**2026-12-08 16:30, pinned to the C locale (all earlier JARVIS numbers scrapped):** rung 3 = the 2022 branch on the paper's
Classics and COVID scripts at the paper's inputs: all 14 split, outputs = bash; Classics matches the paper (8 of 10 scripts at
or above two thirds of the paper's per-script speedup, geometric mean of ours ÷ paper 1.11); COVID 3.6-4.8x vs the paper's
8.2-9.5x because bash here takes 18-27 s vs the paper's 84-100 s while PaSh's seconds (4.9-5.5) beat the paper's (8.8-12.2).
Today's PaSh on the same node: COVID 1.sh fell back (0.99x) where 2022 split (3.8x). Locale effect on bash: sort 3 GB 166 s
(UTF-8) → 27.5 s (C); nfa-regex unchanged (200 s, grep back-references; 4.6× the paper's machine under both). Rung 1 pinned
identical (27.7x at width 64). Rung 2 pinned crashed at script 7 (GPFS "Directory not empty" between repeats; runner retries
now) and is requeued as 1321705 (also runs Classics + COVID under 42a8b87); spell redo (dict re-sorted under C) = 1321709.
Folders: `rung3/2026-12-08_142825_1321220/vs_paper.md`, `rung2b/2026-12-08_140047_1321218/`, `smoke/2026-12-08_134453_1321214/`.

**2026-12-08 11:40: every naive LLM and Caruca result so far ran under `42a8b87`, which falls back where the 2022
artifact splits; the three-way comparison has NOT yet run on a correctly parallelizing PaSh.** Our files are Python
classes; the 2022 branch reads JSON only. Two ways forward recorded in task 025 §12 (translate to 2022 JSON, or a
patched copy of today's PaSh on JARVIS with B6/B7 fixed, never the clone). Tiran's order: first a small benchmark on
the 2022 branch that reproduces the paper's exact numbers (rung 3: Classics + COVID at the paper's inputs,
`jobs/rung3_paper_classics_covid.sbatch`), then our files against PaSh's own. The paper's exact per-script numbers are
in the artifact branch's `evaluation/osdi22-eval/logs/data_final.csv` (copied to `rung3/paper_data_final.csv`).

**TASK 025 PLANNED 2026-12-07 (`ai_docs/tasks/025_pash_suite_on_jarvis_64_cores.md`): rerun every PaSh
comparison on JARVIS.** Tiran's order: first PaSh's own benchmark + own files at the paper's input sizes on
hardware like the paper's (64 cores, width 16), confirm the paper's 5.86x / 33.7x, then Koala full size, then
the three sets. Live probe 2026-12-07: JARVIS `compute` nodes c010-c040 = 2 × 32 Xeon Platinum 8358, no SMT,
251 GB, no local disk (GPFS home; use `/dev/shm`) = the core-for-core match; `compute-v2` is 32 cores × 2
threads (not a match); two nodes idle, whole-node dry run starts at once. Cluster lacks Python ≥ 3.12 (PaSh
needs it; 3.9 system, 3.11 module), ffmpeg, convert, samtools, makedeb; no root, no fakeroot; atlas reachable,
pac-n4 dead. Four of the paper's five 20-33x loop scripts run with tools present (nginx/pcap/encrypt/compress).
Expectation stated in the task: generated files will not beat PaSh's own; the measurement is what fraction of
PaSh's own speedup each set recovers. Plan = gated ladder of 8 rungs with 12 automatic traps
(`check_run.py`). Decisions a-g open (install method, width, PaSh version, whole node, scope, genomics, a
Caruca v2 set). **For Michael 2026-12-08:** `pash_2026_vs_2022.md` (full), `_one_pager.md` + PDFs in the JARVIS run folder, and a HyperFrames film
`videos/pash-2026-vs-2022/` (71 s, silent; renders git-ignored). **Rung 2b done 2026-12-08 (job 1320324, 49 min):** the 2022 artifact branch splits what `42a8b87` refuses: COVID analytics-mts/1 15.0x
(paper 12-15x) vs 1.00x fallback; max-temp 7.5x vs 0.98x; nfa-regex 14x both; loop scripts (nlp 1_1, encrypt_files) slower under
both at small size (~0.4 s JIT cost per iteration). Conclusion: machine capable, gap = PaSh regression (combine_pipe exception,
`> file` in loops). Phase 1 should run under both PaSh versions; phase 3 stays on 42a8b87. Table: rung2/…_1319954/vs_osdi22.md.
**Rung 2 done 2026-12-08 (job 1319954):** PaSh's own files on today's PaSh do NOT reproduce the paper: nfa-regex 14x (100 MB) but
COVID/NLP/AvgTemp/FileEnc scripts fall back (compiler exception in `combine_pipe`; `> file` redirections in loop bodies); same Koala
scripts as the Mac VM: splits rise 4.3x→10.7x (nfa) and 1.5x→1.9x (covid), fallbacks identical; Xeon core 2.5-5x slower than M5 Pro so
bash is slower and ratios rise. Rung 2b = `osdi22-ae` branch installed at `~/pash-osdi22` (system py3.9, `pa.sh`, 2022 log format),
same six paper scripts, job 1320324. Runner `rung2/run_rung2.py` drives either PaSh via env (PASH_LAUNCH/PASH_TOP_OVERRIDE/PASH_FLAGS/
PASH_OLD_LOG); outputs kept as hashes only. **Rung 0+1 done 2026-12-07 evening:** PaSh `42a8b87` installed at `~/pash` (venv on python-build-standalone 3.12.16 under
`~/.local/python3.12`), Koala at `~/koala`; rung 1 job 1319921 on c032 (started in 1 s): 546 MB back-reference grep 68.6 s bash →
2.48 s PaSh w64 (27.7x; w8 7.4x, w16 13.6x, w32 22.3x), GPFS = /dev/shm, all traps green; 27 MB input tops out 4.3x at w16
(1 MB batches). Gate for rung 2 passed. Jarvis tool bug (`submit` with no options) fixed as 1.2.1, PR #2 merged; two skill clones
on the Mac (`~/.claude/skills/jarvis` loaded by Claude Code, repo `.claude/skills/jarvis` on the PATH), both on main.

**LARGER-INPUT RUN DONE 2026-11-27 (`full_run_large/`, runner `run_koala_large.py`, plan
`orchestration/plan_large_inputs.md`).** 43 scripts (group A 29, B 14), inputs = small input x k (k=10/30 from a
bash-only pilot; COVID k=1 because its own input is already 3.6 GB, VM disk 6.6 GB free), sets bash / pash-own /
naive-sed2 / caruca-pash-all / pash-own-copy (caruca-main-all left out: projected 127 min > 2 h). Observed: naive
right 43/43, Caruca wrong 10 (its 9 + uniq-ips, which was right at small size: split `uniq` errors are
data-dependent); time vs PaSh's own: naive 1.33 (A) / 1.57 (B), Caruca 1.52 / 1.23; naive faster than PaSh's own
only on Unix50 12, 14, 16; vs Caruca naive 0.88 (A) / 1.28 (B). Every script where naive > 1.4x Caruca has a naive
`tr` split whose file offers only CONSEC_CHUNKS (PaSh's own/Caruca's also offer round robin) - association, not
tested. Gotchas: a `limactl shell` that starts a nohup job stays open until the job ends (use setsid + </dev/null);
regions/occurrences files are flushed only when each script finishes.

**Goal (Tiran, 2026-11-24).** Run the benchmark scripts PaSh itself ships ("not one-liners, 7 or 13 of
them": the OSDI'22 paper's Table 1 rows 2–13, which the Caruca paper names as its PaSh check) under PaSh
with three annotation sources, and compare: the **naive LLM's** PaSh files, **Caruca's** (v1's) PaSh files,
and **PaSh's own** ("organic") annotations. For commands a source has no files for, PaSh's own files are
used, so the comparison is "ours where we have them, PaSh's elsewhere". Start with one script; the goal is
all of them. Koala (`kbensh/koala`) stands in for the published suite because its inputs are gone.

**Setup.** Work folder `naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/` (briefs in
`orchestration/`). Sets per script: `bash`, `pash-own`, `naive` (first Fig. 7 run per command, 79
commands), `caruca-pash` and `caruca-main` (v1's 8 commands `cat cp cut grep rm sort split wc`, paths from
task 021's `sides.jsonl`). Pilot script: Koala `oneliners/scripts/spell.sh` (naive covers 6 of its 7
commands, Caruca 2: `cat`, `sort`). Run by Claude Code worker panes under Herdr (Opus, medium effort):
`pash-builder`, `pash-inventory` (maps the 12 published sets to Koala groups and command coverage), then an
independent `pash-checker`. Orchestrator = the main session.

**Metrics (Tiran's note + answers, 2026-11-24; spec in `orchestration/metrics_spec.md`):** per command
occurrence, where its annotation came from (ours / PaSh's own / none: his "case 1 vs case 2"); per region
(PaSh's compile requests, plus distinct-region counts), the outcome (parallelized, refused by annotation,
missing annotation, annotation raised, unsupported construct, PaSh crash, other); **rate = parallelized /
all regions, and every unparallelized region counts against the source whatever the cause** (causes
listed alongside); wall-clock with **3 timed repeats** (median, min–max); **all of a source's commands
swapped in at once**, no one-command-at-a-time runs, and the report must say so; naive files = **first
run per command**. Scripts with no "ours" command are the noise control for that set.

**Inventory (pash-inventory worker, 2026-11-24, read from the VM's Koala `ccf25a57`; details in
`orchestration/coverage.md` + `coverage.jsonl`).** The 12 published sets map to 10 Koala groups
(Classics→`oneliners`, Unix50→`unixfun`, COVID-mts→`covid`, NLP→`nlp`, AvgTemp→`weather`,
WebIndex→`web-search`, MediaConv+FileEnc→`file-mod`, ProgInf+AurPkg→`pkg`, LogAnalysis→`analytics`,
Genomics→`bio`), which run 92 scripts; 82 have a published original, mostly near-identical. The naive
LLM fully covers only 17 of 92 because it has **no `tr` (54 scripts), `xargs` (24), `awk` (18)**: not in
the 79 Fig. 7 commands. Naive + PaSh's own together cover 52 of 92. **The VM is aarch64:** Koala's
installers fetch Intel-only Go (analytics `zannotate`), `STAR`, `seqkit` and `liftOver` (bio). bio's
TERA-Seq scripts can't run there (fetch.sh pulls ~15 GB at every non-min size, `STAR` index ~33 GB RAM);
`bio.sh` at min only. `pkg` has nothing any source lets PaSh split. Command lists came from parsing
with PaSh's bundled libdash + shasta (`~/pash/python_pkgs/bin/python3`), then hand checks.

**Inputs set up 2026-11-24 (pash-inventory; `orchestration/inputs_setup.md`).** analytics small
(nginx, pcaps, ray-tracing), file-mod small (all 5), bio.sh min are installed and fetched in the VM and
run under bash. pkg skipped (installer needs proget.makedeb.org + npm; pacaur fetches keys/sources at
run time). Koala-hash mismatches, each stable across two runs, so use VM bash output as the reference:
pcaps 35/69 (tcpdump 4.99.4 vs Koala's Debian 12; untested), img_convert 1/508, thumbnail 460/508,
to_mp3 40/40. to_mp3's check also can't work as shipped: validate.sh uses `ffmpeg` from PATH, and only
execute.sh adds `/usr/local/legacy-bin`. minimap2 fails to build on ARM (Koala uses `-msse` flags);
bio.sh doesn't need it. Free disk afterwards: 9.3 GB.

**Why Koala groups, not PaSh's `evaluation/benchmarks`:** those scripts exist in the VM but their
inputs can't be fetched ([[reference-pash-annotations-runtime]]).
Related: [[feedback-pash-runs-test-our-annotations]], [[reference-pash-comparison-scorer]].

**Progress 2026-11-24 (afternoon).** Pilot `spell.sh` done and accepted (see
[[reference-pash-annotations-runtime]] for the numbers). Report design by an Opus-xhigh agent:
`orchestration/report_plan.md` (3-page body: 4 tables, 3 charts; section 5 = record changes, given to the
builder as Amendment 2; section 5.4 = a count-only `count_report.py` → `numbers.md`, every report number
copied from it; delivery = Markdown → PDF, no results page). Tiran's decisions: naive LLM run on
`tr`/`xargs`/`awk` (worker `naive-runs`, new tab); scope = six ready groups + `analytics` (no port-scan)
+ `file-mod`, `bio.sh` at min, `pkg` once at min (worker `pash-inventory` setting up inputs). Checker
(`pash-checker`) verifying the pilot. Full-suite batch waits for the three naive files.

**Report tooling ready (counter worker, 2026-11-24, in the run folder):** `count_report.py` (count-only,
standard library, writes `numbers.md` + `numbers.json`; fails loudly on missing fields or a bad timing
window), `make_charts.py` (`figures/chart{A,B,C}.png`, dataviz-skill palette), `timing_check.py` (Mac side:
reads `run_windows.jsonl` + `pmset -g log`, writes `timing_check.jsonl` per window with sleep events, power
source, VM clock offset; run it soon after the batch, the Mac keeps only a few days of power log; a snapshot
is in `orchestration/pmset_log_snapshot_*.txt`), `count_report.md` (how to run). Pilot outputs carry a
`_pilot` suffix. **Full batch launched 12:05 on 2026-11-24** (73 scripts × bash/pash-own/pash-own-copy/
naive/caruca-pash/caruca-main × 3 timed repeats, plus instrumented passes; ~9 h). Then: fresh checker →
count → charts → `report.md` from the plan's skeleton → PDF.

**Vetted pilot differences (worker, 2026-11-24, `orchestration/judgment_errors.md`):** naive `sed` =
instrument gap (repaired, re-run, PaSh rerun pending); naive `col` = safe refusal, **naive file right in
general, PaSh's own `col` unsafe** (`\v` at a piece boundary changes `col -bx` output; safe in spell.sh only
because `sed` strips it first) — the report's "col: wrong judgment" needs correcting; `cat` (naive + Caruca)
= correct but useless split (task 022: 0.27 s split vs 0.10 s whole on 64 MB; inside spell.sh not measurable,
one control run 0.877 vs 0.89 s); Caruca `sort` = method limit (only end-to-end joins). PaSh's own `sed` also
wrongly splits `N;s/\n/ /`. No source's file is wrong about a command on spell.sh.

**First full-run numbers, the 46 quick scripts (oneliners 12 + unixfun 34), 2026-11-24 15:00, one timed
repeat, `full_run/numbers.md` (builder's `summarise.py`):** every PaSh run's output = bash = Koala's hash
for all five sources (46 of 46). Scripts with any part parallelized: PaSh's own 37 of 46, naive 39, Caruca
PaSh-grammar 29, Caruca main-grammar 37, PaSh's own second copy 37. Distinct parts (51): naive 39 (gained 2,
lost 0 vs PaSh's own), Caruca main = PaSh's own exactly (37, 0/0), Caruca PaSh-grammar 29 (lost 8; PaSh
compiler crashes 11 vs 3: the `sort -rn` read as a file). Naive's gains: `cat` split in 39 scripts, `awk`
2; loss: `col` 1. Method check: in 747 of 748 uses PaSh split exactly when the files (asked with PaSh's
words) allowed a split PaSh can carry out. One naive file raised: `wc` (AssertionError).

**Checker's review of the full run (86 scripts), 2026-11-25, `orchestration/review_checker_full.md`:** 10 of
11 checks pass. Every number in `numbers.md` sections 1, 3, 5, 6 and the per-script table was recomputed from
the raw rows with independent code: 0 cells differ. PaSh's logs agree with the recorded splits in 396 of 396
instrumented runs. The README fails on these points:
- **"same as bash" covers printed output only.** Of 588 timed rows from the 32 scripts that write files, 211
  checked the files as the same as bash's, 352 were not checked and 25 differ. **web-search's written files
  differ between two plain-bash runs** (redo-r1 vs redo-r3 file hashes), so file comparison cannot judge it.
- The power statement misses short battery stretches in 13:10–17:31 and at 10:15 on 11-25. There was also an
  unlogged 61 s lid-closed dark wake at 10:43 on 11-25 (on mains power, caffeinate held, not a sleep).
- The naive LLM's 2 gained parts (unixfun/12, /16) are parts where PaSh's own files crash PaSh's compiler.
- `numbers.md`'s "sed2 run only on scripts that use sed" is false: 27 of 52 have no sed.

Facts about where things are and how they were built:
- Full PaSh logs are in the VM at `~/t024/out/logs/`, not `~/t024/runs/`.
- The runner rebuilds the set folders at each start. The first 46 scripts' main runs (13:10–13:50) used a build
  with no record; the current build dates from 13:54.
- The checker's scripts are in the VM at `~/t024-check/full/`.

## Report refresh to the full run (2026-11-26, worker under `orchestration/brief_report_refresh.md`)

Established by counting the records in `full_run/`:
- **The naive LLM's second sed file DID recover the sed splits**: it splits `sed` in 5 of the 5 scripts where the
  first file lost it (covid/1-4, oneliners/spell); against PaSh's own it gains and loses nothing on `sed`. The
  brief's "did not recover (0 gained of 5 lost)" was wrong; the report follows the records.
- Independent recount (`count_report.py` + new `prep_full_records.py`, output `numbers_full.md/.json`): 0 headline
  cells differ from `full_run/numbers.md` sections 1, 3, 5, 6.
- Written-file check after both fix-ups: 211 same / 347 not checked / 18 different, of 576 timed rows (32 scripts).
  The checker's 211/352/25 of 588 counts before fix-up 2 (12 web-search rows: 7 different, 5 not checked).
- The naive LLM's 2 gained parts (unixfun/12, /16) are both PaSh-own compiler crashes; all 29 of Caruca PaSh
  grammar's filled-in differences sit in parts its own files broke (23 crash, 6 "other").
- Full-run figures: `make_figures_interim.py --records full_run --numbers numbers_full.json --out figures_full`.

## Full run complete (2026-11-25 12:53; report Draft 1.0 built 2026-11-26)

Established by running (records in `naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/full_run/`,
checked independently in `orchestration/review_checker_full.md`, 10 of 11 checks pass):

- 86 Koala scripts, six annotation sets (PaSh's own; naive; naive with sed file v2 on the 52 scripts that
  were rerun; Caruca PaSh grammar; Caruca main grammar; a second copy of PaSh's own files as timing control),
  three timed repeats, medians. Printed output identical to bash in 86 of 86 under every source; Koala's
  stored answer matched in 46 of 46. Written files were compared in only 211 of 576 timed runs (347 no
  reference, 18 differ: web-search 12, whose files differ even between two bash runs, bio 6).
- Scripts with a parallel part: PaSh own 41, naive 43, Caruca main 41, Caruca PaSh grammar 29 (of 86).
  Naive gained cat 43, awk 6, tr 3, cut 2, sort 2, grep 1 scripts; lost sed 5, col 1. Caruca main lost sort 17;
  Caruca PaSh grammar lost sort 17, cut 9, tr 5, sed 5, grep 4 and gained cat 29. The sed v2 file did not
  recover the sed splits. The naive LLM's two gained parts are parts where PaSh's own files crash PaSh's compiler.
- Time: PaSh slower than bash under every source on small inputs (0.37x to 0.43x geometric mean). Naive files
  1.15 times PaSh's own (34 of 86 scripts slower by >10%); noise band of the identical second copy 0.83 to 1.13.
- Instrument faults, records untouched, fixed in the counting: repeats recorder compared sources run before
  bash (rotated order) against a missing reference (482 rows); web-search's timed runs lacked `node` (7 rows
  redone); Mac slept four times (two NLP scripts rerun, web-search repeat 3 redone on mains).
- Report: `report/report.pdf` Draft 1.0, 12 pages, built from `numbers_full.json` (`count_report.py --tag full`
  on records expanded by `prep_full_records.py`), figures in `figures_full/`. Not committed as of the build.
- Parallel panes cannot speed up the timed repeats: PaSh uses all 8 VM cores per script, so concurrent scripts
  distort each other's times (Tiran asked 2026-11-25; answer: wait or cut repeats, he chose to wait).
- **PaSh compiler crashes in the suite (read from PaSh logs 2026-11-26):** two exceptions only. `NameError: name 'Arg'
  is not defined` (PaSh's Jan 2026 refactor, issue #794) in one part of `oneliners/bi-grams` under every source;
  and an `AssertionError` at `src/pash/compiler/ir.py` ~line 596 (`assert not other_in is None`, when PaSh pipes one
  command into the next and the next command's annotation says it reads a file named by one of its own words,
  not stdin): `tail -n 1`, `awk` with PaSh's own files (unixfun/12, 16, covid/5); `fmt -w1`, `sed` with the naive
  files (unixfun/34, 36, covid/5); `sort -r/-n/-rn` with Caruca's PaSh-grammar files (10 more parts than PaSh's
  own). Parts crashed per source: PaSh own 4, naive 4, Caruca PaSh grammar 14, Caruca main 4, of 177. PaSh falls
  back to bash, so output stays right.
- **Report Draft 1.0 final shape (2026-11-26):** 23 pages; body 6 pages (Table 1 incl. crash row, Table 2, Fig 1,
  causes, "When PaSh itself failed", Fig 2, Table 3, limits); addendum A1 script, A2 words, A3 setup + Fig 3,
  A4 reasons per part, A5 per-script parts/crashes/times with min–max, A6 every differing use (135), A7 all 86
  scripts, A8 records. Tiran's rule: the metrics he specified (crashes with reasons, per-script rates and times)
  must appear in the PDF's addendum, not only in numbers.md (he flagged their absence 2026-11-26).

**Report round 3 (2026-11-26, brief `orchestration/brief_report_round3.md`): Draft 1.1, 10 pages (was 23).**
Body 4½ pp, addendum A1–A8 (A5 = one-page chart, A6/A7 one page). Facts established from the records that day:
- The naive LLM's 31 parts in Table A4's "other, not classified / only here" are **30 single-`mkdir` parts and 1
  single-`mogrify` part**: PaSh's own has no file for them ("missing annotation"); the naive file declares a
  non-stream output and PaSh logs "Command X has outputs other than streaming". Correct answer, nothing lost.
  (Read from `full_run/regions.jsonl.gz`, `reason` field.)
- **Scripts with a split command other than `cat`**: PaSh's own 41, naive 43, Caruca small grammar 27, full
  grammar 39 of 86; second sed file 14 of 52 — so the naive LLM's +2 gain does **not** come from `cat`.
- **Time ÷ bash time** (geometric mean = 1 / `speedup_gmean`): 2.35, 2.70, 2.47, 2.49; second sed file 1.96.
- Excalidraw renderer cannot use Lexend Deca (built-in Excalidraw fonts only); Figure 3 is now drawn by
  `figures_interim/make_figures_interim.py` (`full_setup`), which also draws A5's chart (`full_a5`).
- **Report Draft 1.1 (2026-11-26, after /impeccable critique 22/36):** 10 pages. Body 4 pages: question + one-line
  finding, "How it was run" with Figure 1 (setup) before Table 1, Table 1 with crash row, "without cat" counts and
  time as "n × bash (lower is better)"; Figure 2 splits by command with PaSh's own counts as grey labels; five vetted
  causes; three-sentence crash note; Figure 3 time with per-source "slower than bash: n of 86"; Table 3 paper
  comparison; threats to validity. Addendum: A1 script, A2 words, A3 setup, A4 reasons per part (merged table; the
  naive LLM's 31 "other" parts = mkdir in 30 scripts and mogrify in 1, whose naive files say they write something
  other than a stream, so PaSh runs them as bash), A5 scripts (one page, run-in lists), A6 by command (old Table 2 +
  command-line counts), A7 every-script chart (Figure A7: time ÷ bash, parts split, hollow = crash) + crash list, A8
  records table. Rules learned: figures numbered in reading order; the Excalidraw renderer cannot use Lexend Deca, so
  Figure 1 is drawn by the figure script; Chromium multicol blocks must be `break-inside: avoid` or they straddle pages.
- **Framing rule (Tiran, 2026-11-26):** the one thing the report must show is how the naive LLM fared against
  Caruca (correctness, reach, splits, crashes it caused, files that failed, wrong decisions, wall-clock), with
  PaSh's own files as the yardstick for both. Draft 1.1 was retitled "How a naive LLM's annotation files fare
  against Caruca's on PaSh's benchmark suite", opens with that question and a finding line in those terms, and
  section 1 is a head-to-head Table 2 (naive | Caruca full | Caruca small): 82 vs 8 commands with own files;
  523 vs 304 of 609 uses decided by own files; output equal; splits 43/41/29 of 86; compiler stops beyond PaSh's
  own 2/0/10; files that fail to load 2/0/0; time vs PaSh's own 1.15 (1.07 with fixed sed)/1.06/1.05, i.e. naive
  8 % slower than Caruca, 1 % once sed is fixed. Every figure caption must say why its items were chosen (Figure 2's
  eight commands = every command that differed under any source).
- **Per-command test vs PaSh's own (2026-11-26, per_command.py):** naive 82 files, PaSh's own 30, overlap 20; 18 of
  the 20 met a part; on those 484 uses PaSh split 126 with its own files, 192 with the naive files (mostly `cat`;
  also more tr/sort/awk/cut; fewer sed (quoting gap) and col (safer refusal)). 5 naive-only commands met a part
  (mkdir 31, join 3, fmt 2, rev 2, mogrify 1), none split; 53 naive files never called. **Time correction:** naive is
  9 % slower than Caruca full over 86 scripts; ~40 % of the log-gap from splitting a plain `cat` (25 cat-only scripts,
  1.21×), ~26 % from COVID 1-4 (sed whole); the fixed sed file must be compared on its 52 scripts (8 % -> 3 %), not
  against the 86-script mean. An earlier draft wrongly said "almost all in COVID" and "1 % with the fixed sed".
- **Why Caruca has only 8 commands in this run (checked 2026-11-26):** current PaSh reads only Python annotation
  classes; Caruca's 54 PaSh annotations in `caruca/save/*.json` (2024, old JSON) cannot be loaded. The task-020
  converter (`run_pash_py.sh`, branch `pash-python-annotations`, `caruca/save_pash_py/`) was run for 8 commands only
  (cat cp cut grep rm sort split wc, small grammar) and 3 with the full grammar (cut rm sort); tracing the rest was
  deferred (task 022: "Default: the eight v1 has finished"). Caruca's repo has 54 small grammars
  (`pash_syntax_specs/`) and ~120 full grammars (`syntax_specs/`). The paper's PaSh figure is 52 of 52 commands
  (Tab. 1; 88 ground truths incl. 52 PaSh). **The report's "Caruca's full grammar" set is mixed:** full-grammar files
  for cut, rm, sort only; small-grammar files for cat, cp, grep, split, wc (manifest.json source_per_command).
  Tiran (2026-11-26) questioned the 8 ("there were 72 in the white paper"); 72 does not appear in the paper.
- **Caruca conversion, 2026-11-26:** 45 more small grammars converted (53 of 54 now; `gzip` grammar broken:
  defines gunzip_syntax_spec), 18 more full grammars at max-count 2 (21 total). Full-grammar `grep` (154K runs) and
  `ls` were OOM-killed at 8 GB VM memory (tracer holds all traces in RAM, 7.7 GB at kill); grep retried alone at 16 GB.
  Timeouts (2 s limit) inherent for rev/pandoc/grep (rev retraced idle: same 67 of 1,364, identical files). Record:
  comparisons/2026-11-24_pash_suite_naive_vs_caruca/caruca_conversion/README.md. caruca VM now 16 GB (was 8).
- **Converter fault found and repaired (2026-11-26 14:30):** our task-020 converter (`annotator/pash_py.py`
  `_comment()`, branch pash-python-annotations, uncommitted edit) copied a traced example with a literal newline/tab
  into a comment, so 3 of 106 new files (paste small+full, awk full) raised TabError and made PaSh's compiler server
  die at start-up. Instrument fault (ours, not Caruca's method): escaped \n \t \r, regenerated the 3 files from
  existing traces (logic lines identical, 14 converter tests pass). Rerun sets: caruca-pash-all 53 commands
  (all small grammars but gzip), caruca-main-all full grammar for 22 commands, small for the rest.
- **Rerun in progress (started ~15:15 2026-11-26, records in full_run_caruca_all/, runner copy run_koala_caruca_all.py).**
  Not yet verified, reported by the builder at 54 of 86 scripts: with Caruca's expanded files PaSh's printed output is
  wrong in 9 (caruca-pash-all) and 10 (caruca-main-all) of 54 scripts, identical across repeats; causes named: `sed`
  with a line address (1d, 4d, 100q) split per chunk, `uniq` split with plain concatenation, unixfun/23 undiagnosed.
  Consistent with v1's class-combining rule (keeps the most parallelizable label). Verify from the records before use.
- **Pushed 2026-11-26 (Tiran's request):** binpash/caruca branch pash-python-annotations commit be33389a5 (522 files):
  53 PaSh-grammar + 22 main-grammar conversions, save_pash_py/README.md table of all 75, and the `_comment()` escape fix.
- **Caruca expanded rerun DONE 2026-11-27 04:37** (builder session; records in
  `naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/full_run_caruca_all/`, start at its README):
  86/86 scripts, mains power, no sleep. Printed output wrong in 9/86 (caruca-pash-all) and 10/86 (caruca-main-all),
  11 distinct; PaSh's own 86/86. unixfun/23 diagnosed from the records: Caruca allows splitting `tr -d '\n'`
  (PaSh's own allows only an unimplemented split, which ends the parallel chain), so 8 `tr` copies feed 8
  `cut -c 1-4` copies directly, each printing its own first 4 chars. Parallel distinct parts 41 / 29 / 40 of 177;
  time vs pash-own 1.09 / 1.10 (noise copy 1.00, range 0.83-1.46). Same-session pash-own reproduces the first run
  (41 parallel parts, 126 split uses, 4 compiler stops). Counting: `full_run_caruca_all/summarise.py`,
  `../per_command_caruca.py <set>`.
- **Gotchas found in that rerun:** (1) PaSh's AnnotationGeneration exec-imports every name-table generator at
  start-up and catches only ModuleNotFoundError, so ONE file with a SyntaxError stops PaSh's compiler server and no
  script runs (rc 1); always compile-check swapped-in files. (2) `limactl shell pash -- bash -lc 'pgrep -f "X"'` /
  `pkill -f "X"` match the wrapping shell's own command line (pgrep loops never end; pkill kills the session) —
  kill by PID or anchor the pattern (`^python3 ...`). (3) run_koala.py's `run` repeats the instrumented pass
  `--repeats` times; the first run used one instrumented pass (fixed in run_koala_caruca_all.py only).
- **Caruca rerun finished 2026-11-27 04:37 (full_run_caruca_all/, builder-counted, verification pending):** output
  same as bash: PaSh's own 86/86, Caruca small (53 cmds) 77/86, Caruca full where traced (22) 76/86; 11 distinct
  scripts wrong, same in every repeat; causes per builder: sed with a line address split (8), uniq split (2),
  tr -d '\n' split before cut -c (unixfun/23). Scripts with a part split: own 41, Caruca small 29, full 40; parts
  41/29/40 of 177, Caruca gains none. Time vs own, same session: 1.09 / 1.10 (second copy 1.00). Rerun's pash-own
  reproduced the first run exactly (41 parts, 126 uses). Report Draft 2.0 being written (report-v2-opus pane).
- **Verified 2026-11-27 (independent check, full_run_caruca_all/wrong_outputs_verified.md):** all 11 wrong-output
  scripts confirmed (19 script-set pairs, identical wrong output in all 4 runs). Causes: 8 sed scripts (1d..5d, 100q):
  sed grammar `choices=("s/a/b/g")` is a string so Caruca traced one-char scripts; `sed b` stateless + `sed g` non-pure
  merged under the same (flags, n) with max -> stateless. 1 tr -d script: stateless in 1 of 3 split-capable inputs
  (MATH, a no-op), non-pure in 2, max won. 2 uniq scripts: all 3 split inputs agreed stateless because none has a
  repeated line at the split point. So 9 of 11 = Caruca's max-wins combining rule; 2 of 11 = test-input coverage.
  Note: Parallelizability generator comments always show `# v1: stateless` (filtered before _comment).

**Report Draft 2.0 (2026-11-27), Caruca at full reach.** Caruca's columns come from the second session
(`full_run_caruca_all/`, counted into `numbers_caruca_all.md/.json` via `prep_full_records.py` + `count_report.py
--sleep-events <empty>`); times are ratios to PaSh's own of the same session. Verified 2026-11-27 by per-use
comparison: PaSh's own split the identical 126 of 609 uses in both sessions. Headlines: output naive 86/86, Caruca
small 77, full 76; scripts split 43 / 29 / 40; parts lost: small 12 (10 compiler stops on sort options + 2 where its
sort file gave no answer), full 1 (spell, its tr file gave no answer); compiler stops 4 / 11 / 3 (Caruca full's 2 own
= fmt -w1 in unixfun/34, 36, same as the naive LLM's); time vs own 1.15 / 1.09 / 1.10. Caruca's tr files say
"no split" only for tr -c (33 uses); its 24 "refused" parts = 23 single echo + 1 comm. **unixfun/23 explained (2026-11-27, orchestrator's log check + both tr files re-read):** both
sources allow `tr -d '\n'` to split, but the naive LLM's tr file offers only consecutive chunks when newlines may be
touched (round robin regroups by line), so PaSh rejoined before `cut` and output stayed right; Caruca's converted
files offer round robin for every splittable case, so PaSh ran tr and cut per 1 MB block (155 bytes instead of 5).
- **unixfun/23 explained (checked 2026-11-27 in PaSh logs + both tr files):** naive and Caruca both allow `tr -d '\n'`
  and `cut -c 1-4` to split, but the naive LLM's tr file offers only consecutive chunks (comment: round robin regroups by
  line, unsafe when newlines are deleted/created), so PaSh rejoined before cut -> right output; Caruca's converter emits
  cc+rr for every stateless case, so PaSh r_wrap-ed all 7 commands per 1 MB block -> cut printed 4 chars per block.
  A careful judgment by the naive LLM, not luck.
- **Report Draft 2.0 built 2026-11-27 ~05:15 (14 pages):** Caruca at full reach (53 small / 22 full grammars, rerun
  session), new section 2 "Where Caruca's files give wrong output" (Table 3, 11 scripts), Table 4 command by command for
  all three sources vs PaSh's own, two-session timing (ratios to same-session PaSh's own), footnote 1 restored on page 1.
  Headline: naive 86/86 correct, Caruca 77 and 76 of 86; splits naive 43, Caruca full 40, small 29 scripts; time vs
  own 1.15 (naive), 1.09/1.10 (Caruca). Not committed.

**2026-11-27, Draft 2.2 (15 pages):** the naive LLM's 2 compiler stops beyond PaSh's own (Unix50 34 and 36) are both
`fmt -w1` — PaSh's log for `unixfun_36__naive__instrumented` shows `filedes name: -w1` before the `pipe_append`
assertion, and the second sed file stops there too — not its quoted `sed` script (earlier drafts said so). Same 2 parts as
Caruca's full grammar. Stop overlap (both runs' regions, instrumented/main/repeat 1): bi-grams all 4 sources; covid/5
PaSh own + naive; unixfun/12,16 PaSh own only; 34,36 naive + Caruca full; 10 parts Caruca small only.
**2026-11-27, Draft 2.2 second pass (16 pp):** PaSh overhead model (`overhead_adjusted.py`): 0.11 s/script + 6 ms/part
compiled; with it removed PaSh's own ≈ ties bash over 72 scripts (0.97 pooled) and is ≈1.6× faster on one-pass
scripts (0.63). Web search sends 7,003 parts (`regions_sent` in `full_run/results.jsonl.gz`) → ≈42 s overhead by that
model, not the 36 s the orchestrator first quoted. Report cross-references are live PDF links (116 `/Link` with `/Dest`).
**2026-11-27, Draft 2.3 (17 pp):** critique fixes done; the report build (`report/build.ts`) now does lettered table
notes, two-pass ", p. N" page numbers, a pdf-lib outline, a per-section running head and the PDF title (conventions in
`report/README.md`, "Draft 2.3"). Title line (Tiran): "The naive LLM's files never changed PaSh's output; Caruca's
changed it in 11 of 86 scripts." Caruca's wrong-output scripts: 11 different, 9 of 86 small grammar, 10 of 86 full,
8 under both. Old Table 2 merged into Table 1; setup figure moved to A.3 (Figure A.3).
- **Decision 2026-11-27 (Tiran):** the report body shows ONE Caruca column = small (PaSh) grammars, as Caruca's paper
  ran it for PaSh; the full-grammar variant goes to one appendix part. Both grammar sets are hand-written (syntax_specs =
  human ground truth; pash_syntax_specs = hand-trimmed for PaSh), not Caruca's LLM output; the paper never mentions the
  reduced set. So the comparison is naive-LLM files vs Caruca traces of hand-written grammars (favours Caruca).
  Caruca (small): wrong in 9 of 86 scripts, splits 29, compiler stops 11, time 1.09 of PaSh's own.
**2026-11-27, Draft 2.4 (17 pp), Tiran's decision:** the body shows ONE Caruca column = the small (PaSh, hand-trimmed)
grammars, as Caruca's paper ran it for PaSh (wrong in 9 of 86); the full-grammar run is appendix A.8 only (wrong in 10,
8 shared). Both grammar sets are hand-written. Caruca small `cat`-only time = 1.14 on 13 scripts (full 1.13); earlier
drafts had them swapped. Figure scripts: `--no-caruca-full`.
- **Time explanation, checked 2026-11-27:** naive 1.15 vs Caruca(small) 1.09 of PaSh's own; the naive LLM's extra time
  vs Caruca comes almost entirely from the 34 tiny Unix50 scripts (bash 0.03-0.3 s, every split costs more than it
  saves; naive splits more), COVID ~1/4 (first sed file), Classics go the other way; Caruca sometimes faster because its
  sort file stops PaSh's compiler and the part runs as plain bash (unixfun/10, 11 at 0.5x own). One-pass real-work
  scripts with start-up removed: naive 0.88, Caruca 0.85 of bash. **No large script (bash >= 1 s) gains from the naive
  LLM's extra splits:** only 6 of 41 differ from PaSh's own (covid/1-4: slower, sed whole; spell, nfa-regex: cat split
  adds nothing). Lower naive times elsewhere have identical splits = noise. Larger Koala inputs not tested (proposed).
- **Large-input plan written 2026-11-27 (orchestration/plan_large_inputs.md), not run yet:** pre-registered: 29 scripts
  whose split decisions differ beyond cat (group A) + 14 cat-only (group B); inputs = each small input concatenated k
  times, k from a bash-only pilot (smallest of 10/30 reaching 3 s, cap 30 ~1 GB), built and deleted per script (pash VM
  has 6.6 GB free); sources bash, PaSh own, naive with second sed file, Caruca small, own copy; ~1-1.5 h. Only time can
  move with size; correctness/splits/stops are per command line. Unix50/10 under bash: 0.16 s at 30 MB, 0.76 s at 300 MB.
- **Larger-input run done 2026-11-27 ~10:05 (full_run_large/, plan pre-registered):** 43 scripts (A 29 differing
  beyond cat, B 14 cat-only), inputs x10/x30 (~1 GB), COVID own 3.6 GB. Speed vs bash A/B: PaSh own 1.30x/0.47x, naive
  0.97x/0.30x, Caruca 0.85x/0.38x. Output right: naive 43/43, own 43/43, Caruca 33/43 (new: uniq-ips wrong at 30x, right
  at small: data-dependent uniq split). Naive vs own: faster only Unix50 12/14/16 (0.59-0.71); A 1.33, B 1.57. Naive vs
  Caruca A 0.88 (faster where Caruca can't split sort), B 1.28. Naive's tr file offers consecutive chunks only (no rr):
  every script >1.4x Caruca has such a tr use (observed, not isolated). Tiran's insight (to report, Draft 2.5): PaSh's own
  files are hand-written by PaSh's authors for this suite and carry cost knowledge (split worth it), the naive LLM only
  safety knowledge; it says yes to every safe split (cat, tr cc-only), Caruca splits too little.
- **JIT check + Draft 2.6 (2026-12-01):** Tiran suspected the 0.97/1.26/1.05 "start-up removed" row meant compiled
  parallel regions were not being executed, or the VM too small. `jit_check/count_jit.py` (stdlib, `python3 -I`) recounts
  every saved `-d 2` log of the three runs: all 901 compiled parts in whole logs ran from the compiled script (the `(4) Will
  execute script in …/pash_N` line), 0 unexecuted; instrumented pass shows copies at work (nfa-regex 10 MB: grep/tr +9
  starts, covid 3.6 GB: cut +3,596); VM 8 vCPU, `Selected width: 8` in 32,997/32,997 lines. Cause of no speedup = 1 MB
  batches + 45/86 scripts under 1 s under bash + raw PaSh/bash 1.65-1.92; OSDI'22 used 64 cores, 16 copies, 14-100 GB,
  its 20-33x are loop scripts not in this suite ([[reference_osdi22_pash_paper_numbers]]). **Defect found and fixed:**
  `overhead_adjusted.py` filtered `phase == "main"`, which in session 1 is repeat 1 alone incl. web-search's broken run;
  now reads records through `prep_full_records.py` (all repeats) and prints a pooled PaSh-own row. Naive 1.26 → 1.14
  (measured 1.95 → 1.92, one-pass 0.88 → 0.93), own pooled one-pass 0.63 → 0.64, Caruca unchanged; report republished as
  **Draft 2.6 (1 Dec 2026)**, Draft 2.5's published copy removed per the catalogue rule. Logs: session 2's cut marker is
  `... [N lines cut] ...` (session 1: `=== [cut for the Mac copy …] ===`); large-run logs are whole. Tiran chose records
  only (no VM started).
