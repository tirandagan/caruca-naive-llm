# Brief: the original Caruca paper, its review, and the story our findings allow

You are one of three reviewers working in parallel on 2026-12-01. The orchestrating session will combine
your report with a code-and-data review and a survey of publication venues, to decide the best story angle
for a paper and where to submit it. Work read-only. Write your report to
`/Users/tirandagan/dev/stevens/caruca-naive-llm/ai_docs/story_angle_2026-12-01/report_paper.md` and nothing
else. Plain language, short sentences; a reader who has never seen this project must follow it.

## Context

Caruca (Lamprou, Jung, Keoliya, Lazarek, Kallas, Greenberg, Vasilakis; arXiv 2510.14279, Oct 2025) mines
specifications of opaque shell commands: a grammar of options and operands written by GPT-4o from the man
page, then hand-written code that generates test invocations, runs and traces them in a sandbox, and derives
per-command annotations for downstream tools (PaSh, POSH, ShellCheck, Shseer). The paper was submitted and
**rejected** (venue and reviews unknown). Tiran Dagan (PhD student; advisors Michael Greenberg, who is
Caruca's PI and a co-author of PaSh, and William Eiers) is working toward a revised paper that adds his
findings. Framing rule for anything stakeholder-facing: present new work as extending Caruca's
capabilities, not as fixing its flaws; several intended readers are Caruca's authors.

What Tiran added (Oct to Nov 2026), in the private repo `/Users/tirandagan/dev/stevens/caruca-naive-llm`:
the **naive-LLM experiment**, a deliberately simple control asked for by Eiers: a fresh Claude Code agent
gets the task, two format descriptions and four worked examples, and writes a command's grammar and PaSh
annotation itself. A hundred runs, all 79 commands of the paper's Figure 7, program-checked scoring against
Caruca's references, and real PaSh runs on PaSh's own benchmark suite under three sets of annotation files
(the agent's, Caruca's, PaSh's own). Also, from the `caruca_v2` repo (`/Users/tirandagan/dev/stevens/caruca_v2`),
an earlier stage-by-stage LLM replication of Caruca's pipeline and a set of findings about Caruca's own
evaluation (its enumeration redundancy, its real-world coverage matcher, its unreproducible stage-1 score).

## Read

- The paper: `/Users/tirandagan/dev/stevens/caruca_v2/ai_docs/refs/caruca_white_paper.md` (full
  transcription; the PDF is beside it). Read it whole.
- The AI referee review of it and its scores: `caruca_v2/ai_docs/refs/caruca white paper-review.md`,
  `caruca white paper-review.scores.json`.
- The running list of changes to the paper that the findings justify:
  `caruca_v2/memory/caruca_paper_review_2026_11.md` (items W1-W7, Q1-Q6 mapped to evidence).
- Findings about Caruca's own evaluation (caruca_v2 memory): `caruca_v1_enumeration_redundancy.md`,
  `caruca_v1_stage1_baseline.md`, `caruca_paper_unmeasured_contributions.md`,
  `caruca_v1_matcher_behaviour.md`, `caruca_v1_class_combining_rule.md`,
  `project_greenberg_caruca_purpose.md` (what Greenberg says Caruca is for), and
  `caruca_v2/ai_docs/analysis/caruca_purpose_grep_case.md`.
- The naive-LLM findings (naive repo): `naive_llm_caruca/latest_findings.md` (every finding, dated),
  `naive_llm_caruca/observations.md`, `naive_llm_caruca/white_paper_addendum_naive_llm.md` (the proposed
  addendum, v0.6), and the current report `analyses_and_reports/current/2026-11-27_pash_benchmark_suite_report_draft-2.5.pdf`
  (its HTML source: `naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/report/report.html`).
- Related: SaSh (Lazarek et al.), which consumes command specifications, won a SOSP 2026 best paper
  award; the paper's PaSh claims came from curated grammars, never LLM output (see the memory notes).

## Answer

1. **What the paper claims and how it is evidenced** (one table: claim, evidence in the paper, our finding
   that strengthens, weakens or reframes it).
2. **Why it was probably rejected**, from the review and from the paper itself (the unmeasured LLM cost,
   no reproducibility test, the numbered-question structure, the claims about downstream use).
3. **Three to five candidate story angles** for a revised or new paper, each in five lines: title-style
   phrase, the one-sentence claim, which of our results carry it, what would have to be re-run or added,
   the biggest risk. Consider at least: (a) "engineered pipeline vs. off-the-shelf agent: what the
   procedure buys you"; (b) "specifications that downstream tools can actually consume: an end-to-end test
   on PaSh's suite"; (c) a measurement/reproducibility paper about LLM-written specifications; (d) the
   revised Caruca paper with the naive control as an added baseline (the co-authors' paper, Tiran as an
   added author); (e) anything the evidence suggests that these miss.
4. **Your recommendation**: which angle, why, and what it would take, in ten lines.

Form: Markdown, under 600 lines, headings as numbered above. Quote the paper by section number and cite
every finding by file. Do not invent numbers; copy them from the files with their denominators.
