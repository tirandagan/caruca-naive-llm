# Brief: what has actually been built and measured (code and data review)

You are one of three reviewers working in parallel on 2026-12-01. The orchestrating session will combine
your report with a review of the original Caruca paper and a survey of publication venues, to decide the
best story angle for a paper and where to submit it. Work read-only: do not edit, move or run anything that
writes into either repository. Write your report to
`/Users/tirandagan/dev/stevens/caruca-naive-llm/ai_docs/story_angle_2026-12-01/report_code.md` and nothing
else. Plain language, short sentences, no jargon; a reader who has never seen this project must follow it.

## Context in two paragraphs

Caruca (paper: arXiv 2510.14279, Greenberg's group) mines a specification of an opaque shell command: a
grammar of its options and operands, plus what the command does to its files, in formats that downstream
tools like PaSh (a shell parallelizer) consume. Its pipeline is hand-written code with one language-model
step (writing the grammar from the man page).

Tiran Dagan's PhD work asks how much of that an LLM can replace. Two lines exist. (1) `caruca_v2`
(`/Users/tirandagan/dev/stevens/caruca_v2`, public): a stage-by-stage replication of Caruca's four steps
with an LLM in place of the procedural code, plus a measurement harness and a console; built September to
October 2026, then parked. (2) The **naive-LLM experiment** (`/Users/tirandagan/dev/stevens/caruca-naive-llm`,
private, split out on 2026-11-28): a fresh Claude Code agent is given the task, two format descriptions and
four worked examples, and writes the two files itself; a hundred runs, a 79-command campaign, scoring against
Caruca's references, and real PaSh executions on PaSh's own benchmark suite under three sets of annotation
files (the agent's, Caruca's, PaSh's own). Start pages: `caruca-naive-llm/README.md`,
`caruca-naive-llm/naive_llm_caruca/README.md`, `caruca-naive-llm/analyses_and_reports/README.md`.

## What to find out

1. **Inventory of what exists and works.** For each of the two repos: what the code does, which parts ran
   for real and produced data (point at the data files), which parts are prototypes or abandoned. For the
   naive repo, map the experiment pipeline end to end: VM image, prompt and samples, the logger, the
   collection, the scorer (`naive_llm_caruca/scoring/score_t018.py`), the campaign
   (`naive_llm_caruca/fig7_campaign/`), the PaSh comparisons (`naive_llm_caruca/comparisons/*`), the report
   build. For caruca_v2: `src/caruca_v2/` stages, `harness/`, `console/`, `eval/` and `eval/_archive/`.
2. **The measurements we can defend.** List every quantitative result that has recorded evidence (command,
   model, cost, counts, dates), with the file that holds it. Start from
   `naive_llm_caruca/latest_findings.md`, `observations.md`, `scoring/results/summary.md`,
   `fig7_campaign/costs.md` and `interim_comparison.md`,
   `comparisons/2026-11-11_pash_annotations_v1_vs_naive/report.md` and `pash_runs/observations.md`,
   `comparisons/2026-11-24_pash_suite_naive_vs_caruca/numbers_full.md` and `report/report.html`. Say for each
   whether the evidence is complete (all commands, repeated runs) or partial.
3. **The novel pieces.** What here is new as an artefact or method, not just a measurement: e.g. making
   Caruca write PaSh's current Python annotation format (task 020, v1 branch `pash-python-annotations`),
   running PaSh's whole suite under swapped annotation sets with output checks, the program-level audit
   logger for an agent in a VM, the four-score program-checked grammar scorer, the real-world corpus matcher
   findings about Caruca's own oracle.
4. **Gaps a reviewer would attack.** Single model (Claude Fable 5.1) for the agent; small numbers of
   repeats; Mac/Lima hardware; what was never measured; where the agent's results depend on prompt
   repairs; anything that would need re-running for a paper.
5. **Size and effort facts** a paper might cite: lines of code in each repo (use `cloc` if present, else
   `wc -l` by language), number of runs, total agent cost, time span.

## Form of the report

Headings: 1 Inventory (table: component, repo, status, evidence file), 2 Defensible results (table: result,
number, evidence file, completeness), 3 Novel pieces (bullets), 4 Gaps (bullets), 5 Sizes and effort
(table), 6 Three sentences: what a paper could claim from the code and data as they stand. Under 900 lines.
Cite file paths relative to each repo root. Do not read run transcripts in full; sample.
