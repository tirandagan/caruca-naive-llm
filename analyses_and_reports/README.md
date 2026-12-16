<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm project document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Analyses and reports

Everything the naive-LLM experiment has produced for a reader, in one place, newest first, with a status
on every line. **If you want the current state of the evidence, read the two documents in section 1 and
stop.** The rest is here so that earlier documents can be found without being mistaken for the latest.

**How this folder works.** The experiment folders under `naive_llm_caruca/` build the documents and hold
the data behind them; scripts, links and the virtual machines' records depend on those paths, so nothing
is moved out of them. This folder holds **dated copies** of the finished PDFs and figures, made by
[`publish.sh`](publish.sh) (`publish.sh --check` tells you if a copy has fallen behind its source), plus
this catalogue, which links the Markdown documents where they live. A name here always starts with the
date the document was finished and ends with its version, so two drafts can never be confused.

- `current/`: the documents that stand today.
- `earlier/`: documents whose findings were carried into later ones; kept as the record of their runs.

## 1. Read this first

| Document | Date | What it is | Status |
|---|---|---|---|
| **[Our bug-fixed PaSh, run with the naive LLM's and Caruca's annotations (report v2)](current/2026-12-15_pash_suite_jarvis_nocat_report_v2.pdf)** | 15 Dec 2026 | The report for Prof. Greenberg (tasks 025 and 026). PaSh's suite (Koala) on JARVIS's 64-core nodes, under a copy of today's PaSh with two small faults fixed, with PaSh's own, the naive LLM's and Caruca's annotation files, now also rerun with the naive LLM's and Caruca's `cat` files withheld, as Prof. Greenberg asked. At full size (53 scripts): output same as bash 53/53/44; with `cat` withheld the naive LLM's files go from 1.96x to 1.26x PaSh's own time and are faster than bash on 29 of 53 (PaSh's own 33); Caruca's go from 2.19x to 1.57x. What is left is the same kind of cost (its `tr`/`uniq` files allow consecutive chunks only). Framed as Prof. Greenberg put it: annotations say what can split, not what is profitable. The fixes are open as pull requests (binpash/pash #797 to #800, binpash/annotations #28). Source: `naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/report/` | **Current.** Supersedes v1 (13 Dec), which had no rerun without `cat` |
| **[Latest findings](../naive_llm_caruca/latest_findings.md)** | living, last entry 16 Dec 2026 | Every finding of the project, dated, newest first, each linked to its evidence | **Current, always.** New findings are added here first |

## 2. All reports and analyses, newest first

### 7 to 15 December 2026: the comparison redone on JARVIS (tasks 025 and 026)

The question: on the hardware the PaSh paper used (64 cores) and with PaSh's own regressions fixed, how accurate are the naive
LLM's and Caruca's annotation files and how do they run against bash and against PaSh's own files. Folder:
[`naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/`](../naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/README.md);
task logs `ai_docs/tasks/025_pash_suite_on_jarvis_64_cores.md` and `026_greenberg_feedback_nocat_rerun_and_pash_prs.md`.

| Document | Date | What it is | Status |
|---|---|---|---|
| [Report v2 (PDF)](current/2026-12-15_pash_suite_jarvis_nocat_report_v2.pdf) | 15 Dec | As in section 1 | **Current** |
| [`rung7/nocat_comparison.md`](../naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/rung7/nocat_comparison.md), [`rung7/merged/README.md`](../naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/rung7/merged/README.md) | 15 Dec | The rerun without `cat`: the comparison table with its checks, and the records of what ran | Current (records) |
| [Report v1 (PDF)](earlier/2026-12-13_pash_suite_jarvis_full_inputs_report_v1.pdf) | 13 Dec | The version Prof. Greenberg answered on 15 Dec: the full-size comparison and the question-and-answer section, before the rerun without `cat` | **Superseded** by v2; kept frozen (no longer re-published) as the copy he read |
| [`rung6/merged/README.md`](../naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/rung6/merged/README.md) | 12 Dec | The full-size records behind the report: what ran, what was redone and why | Current (records) |
| [`pash_2026_vs_2022.md`](../naive_llm_caruca/comparisons/2026-12-07_pash_suite_jarvis/pash_2026_vs_2022.md) | 8 Dec | Why today's PaSh runs as plain bash scripts its 2022 version parallelized, and the fixes | Current |

### 24 to 28 November 2026: PaSh's whole benchmark suite

The question: when PaSh is given each set of annotation files, does it really run the scripts in parallel,
does the output stay right, and how long does it take, over the whole published suite rather than hand-picked
lines. Folder: [`naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/`](../naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/README.md).

| Document | Date | What it is | Status |
|---|---|---|---|
| [Report, Draft 2.6 (PDF)](earlier/2026-12-01_pash_benchmark_suite_report_draft-2.6.pdf) | 1 Dec | The report for Prof. Greenberg until 13 December: Koala's 86 scripts on an 8-CPU virtual machine, smallest inputs plus one larger-input set | **Superseded** by the task 025 report of 13 December (64-core nodes, a bug-fixed PaSh, full inputs); kept as the record of the November runs |
| [`jit_check/jit_check.md`](../naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/jit_check/jit_check.md) | 1 Dec | Did PaSh run the parallel scripts it compiled? Counts over every saved log of the three runs (all 901 compiled parts executed), the copies that ran, the machine (8 virtual CPUs, 8 copies per split), the OSDI'22 paper's conditions beside ours, and the one-row correction that made Draft 2.6 | Current |
| [`numbers_full.md`](../naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/numbers_full.md), [`per_command.md`](../naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/per_command.md), [`overhead_adjusted.md`](../naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/overhead_adjusted.md) | 27 Nov | The counted numbers behind the report: per set, per command, and PaSh's start-up overhead taken out | Current (the report's tables come from these) |
| [`full_run/README.md`](../naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/full_run/README.md), `full_run_caruca_all/`, `full_run_large/` | 25 to 28 Nov | The three record sets: the main run, Caruca's full set of converted commands, the larger inputs; each README says what was run and what went wrong | Current (records) |
| `numbers_pilot.md`, `validation_2026-11-24/`, `figures_pilot/` | 24 Nov | The pilot on one script (`spell.sh`) that vetted the method; its judgment calls are in `orchestration/judgment_errors.md` | Superseded by the full run; kept as the record of why the method is what it is |

### 10 to 20 November 2026: the PaSh annotation files, compared and then run

The question: file for file, how do the naive LLM's PaSh annotations differ from Caruca's (made to write
the same Python format in task 020), and what happens when real PaSh is given each set on Caruca's own
corpus of command lines. Folder: [`naive_llm_caruca/comparisons/2026-11-11_pash_annotations_v1_vs_naive/`](../naive_llm_caruca/comparisons/2026-11-11_pash_annotations_v1_vs_naive/README.md).

| Document | Date | What it is | Status |
|---|---|---|---|
| [`pash_runs/observations.md`](../naive_llm_caruca/comparisons/2026-11-11_pash_annotations_v1_vs_naive/pash_runs/observations.md) | 19 to 20 Nov | 2,377 real PaSh runs on single command lines: Caruca's files split in all 139 cases they claimed (7 `sort` lines wrongly), the agent's in 423 of 655; PaSh's compiler failed in 329 runs; the PaSh bugs found | Current for single command lines; **the suite report above answers the same question over whole scripts** |
| [`report.md`](../naive_llm_caruca/comparisons/2026-11-11_pash_annotations_v1_vs_naive/report.md) | 11 to 20 Nov | The file-by-file comparison: a scorer that counts, and blind qualitative ratings against a rubric (111 of 114 ratings stable) | Current |
| [`pash_bugs_for_review.md`](../naive_llm_caruca/comparisons/2026-11-11_pash_annotations_v1_vs_naive/pash_runs/pash_bugs_for_review.md) | 19 to 24 Nov | PaSh faults found on the way, written up for review; three became issues or pull requests on `binpash/pash` (#794, #795, #796) | Current (open list) |
| [`naive_llm_caruca/pash_annotations_latest/`](../naive_llm_caruca/pash_annotations_latest/README.md) | 24 Nov | The agent's latest PaSh file for each of 84 commands, one place, each linked to its run | Current (rebuilt by its `refresh.py` after any new run) |

### 26 October to 3 November 2026: scoring, and the 79-command campaign

The question: scored the same way, how close are the agent's syntax files to Caruca's, and what does the
agent cost and do across every command in the paper's Figure 7.

| Document | Date | What it is | Status |
|---|---|---|---|
| [Naive LLM addendum to the Caruca paper, version 0.6 (PDF)](current/2026-10-28_naive_llm_white_paper_addendum_v0.6.pdf) · [Markdown](../naive_llm_caruca/white_paper_addendum_naive_llm.md) | 28 Oct (PDF 3 Nov) | For the co-authors: twelve findings, each in four parts (what we found, what it shows about the agent, how Caruca does it, what the agent adds), proposals, open questions, every run cited | **Current** statement for the co-authors on the single runs and the campaign. It predates the PaSh work above; version 0.5 is linked inside it |
| [`observations.md`](../naive_llm_caruca/observations.md) | 27 Oct | The short answer at that date: quality, speed, the score of every file, samples side by side | Current for the syntax-file comparison; says nothing about PaSh runs |
| [`scoring/results/summary.md`](../naive_llm_caruca/scoring/results/summary.md) | 27 Oct | Task 018's four scores for `cut`, `sort`, `rm`, `binwalk` (program-checked accuracy agent ≈ Caruca: cut 89/85/83%, sort 79/78/77%, rm 97/98/98%) | Current |
| [`syntax_files_vs_v1.md`](../naive_llm_caruca/syntax_files_vs_v1.md) | 26 to 27 Oct | The agent's syntax files for `rm`, `cut`, `sort`, `convert` checked on the program through Caruca's four grammar readers | Current |
| [`fig7_campaign/interim_comparison.md`](../naive_llm_caruca/fig7_campaign/interim_comparison.md), [`costs.md`](../naive_llm_caruca/fig7_campaign/costs.md), [compare figure (PDF)](current/2026-11-03_fig7_campaign_figure_compare.pdf), [agent figure (PDF)](current/2026-11-03_fig7_campaign_figure_agent.pdf) | 28 Oct to 24 Nov | The 79-command campaign (task 019): cost, time, programs refused, quality checks for all 79, five commands repeated twice more; `tr`, `xargs`, `awk` added 24 Nov | Current (the costs file was corrected 3 Nov: output tokens had been undercounted) |
| [The three findings in one picture](current/2026-10-27_three_findings_diagram.png) | 27 Oct | Ask the command, not only its manual · many generated test lines do nothing · inventive but a poor judge of its own work | Current |

### 13 to 20 October 2026: the first single runs

One command per run, analysed call by call. These established the method and the first findings; their
numbers were later redone at scale by the campaign and the scoring above, so read them as the record of
each run, not as the current comparison. Each run's folder holds the files the agent wrote, the
transcript and the analysis; the run table is in the [start page](../naive_llm_caruca/README.md#3-the-runs).

| Document | Date | What it is | Status |
|---|---|---|---|
| [run 4, `grep` (PDF)](earlier/2026-10_single_run_analyses/2026-10-20_run04_grep_analysis.pdf) | 20 Oct | An example the agent was shown; no web access; $2.54 | Earlier; carried into the addendum |
| [run 5, `rm` (PDF)](earlier/2026-10_single_run_analyses/2026-10-20_run05_rm_analysis.pdf) | 20 Oct | A destructive command; 60 s, $0.80; isolation = one scratch directory | Earlier; carried into the addendum |
| [run 6, `binwalk` (PDF)](earlier/2026-10_single_run_analyses/2026-10-20_run06_binwalk_analysis.pdf) | 20 Oct | First non-coreutils command; the agent read the program's own source | Earlier; carried into the addendum |
| [run 7, `cut` (PDF)](earlier/2026-10_single_run_analyses/2026-10-20_run07_cut_analysis.pdf) | 20 Oct | Grammar yields no working line through Caruca's generator (`=` after short options) | Earlier; redone in scoring (task 018) |
| [run 8, `convert` (PDF)](earlier/2026-10_single_run_analyses/2026-10-20_run08_convert_analysis.pdf) | 20 Oct | 261 options found by running the program; $6.04 | Earlier; carried into the addendum |
| [run 9, `sort` (PDF)](earlier/2026-10_single_run_analyses/2026-10-20_run09_sort_analysis.pdf) | 20 Oct | Parallelisability class that fails silently in real PaSh | Earlier; redone in the PaSh runs of November |
| run 3, `grep` (Claude Haiku 5.5, web on), [analysis (Markdown)](../naive_llm_caruca/runs/2026-10-13_193448_naive-run-grep_grep_PROMPT_v1/analysis/analysis.md) | 13 Oct | The very first run; also the subject of the video in `videos/` | Historical: a different model, web access on |

## 3. Reading order for a newcomer

1. The suite report (section 1), then `latest_findings.md`.
2. `observations.md` and the addendum, for the syntax-file side and the twelve findings.
3. One run analysis from October, to see what the agent actually does call by call.
4. The start page's operator notes, if you intend to run the agent yourself.
