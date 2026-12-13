<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm project document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Caruca Naive LLM

**Start reading at [`naive_llm_caruca/README.md`](naive_llm_caruca/README.md).** That page is the single
entry point to the experiment: what to read first, where every piece of evidence is, every chart, and the
operator notes. This file only says what the repository is, how it is laid out, and how to set up a
machine to use it.

**Latest report:** [Our bug-fixed PaSh, run with the naive LLM's and Caruca's annotations, report v1, 13 December 2026 (PDF)](analyses_and_reports/current/2026-12-13_pash_suite_jarvis_full_inputs_report_v1.pdf).
Every report and analysis, newest first, each marked current or superseded, is catalogued in
[`analyses_and_reports/README.md`](analyses_and_reports/README.md).

## 1. Where this comes from

[Caruca](https://arxiv.org/abs/2510.14279) (Lamprou, Jung, Keoliya, Lazarek, Kallas, Greenberg, Vasilakis,
2025) mines a *specification* of an opaque shell command: a grammar of its options and operands, and a
record of what the command does to its files, in formats that downstream tools such as PaSh consume. Its
pipeline is hand-written code, with one language-model step that reads a man page and writes the grammar.

Tiran Dagan's PhD project `caruca_v2` (public, [tirandagan/caruca_v2](https://github.com/tirandagan/caruca_v2))
asks how much of that hand-written pipeline a language model can replace. Prof. William Eiers asked that
the first comparison use a **deliberately simple control**: do not engineer a clever system, just give an
off-the-shelf coding agent the task and see what it produces. That control is this repository's subject,
the **naive LLM**.

The naive-LLM experiment began inside `caruca_v2` on 13 October 2026 (task 016) and grew into the bulk of
that repository: a hundred agent runs, a 79-command campaign, two rounds of scoring, real PaSh executions,
reports for the co-authors. On 28 November 2026 it was moved here, with its git history, so that the two
lines of work can develop on their own (task 023, the record of the move, is in
[`ai_docs/tasks/023_separate_naive_llm_repo.md`](ai_docs/tasks/023_separate_naive_llm_repo.md)).
`caruca_v2` keeps the pipeline rebuild; its last commit with the naive files is tagged
[`pre-naive-split`](https://github.com/tirandagan/caruca_v2/tree/pre-naive-split).

## 2. What the naive LLM does

A fresh Claude Code session (model Claude Fable 5.1), inside a throw-away Linux virtual machine with no
web access, is given four things and nothing else:

1. **A problem statement** (`naive_llm_caruca/PROMPT_v1.md`): write, for one named command, the two files
   Caruca produces.
2. **Two format descriptions** (`naive_llm_caruca/formats/`): Caruca's syntax-file format (a Python file
   naming each option, the kind of value it takes, and the operands) and PaSh's annotation format (a Python
   class saying which arguments are inputs and outputs and whether the command can be run in parallel).
3. **Four finished examples** (`naive_llm_caruca/samples/`: `tee`, `uniq`, `grep`, `rm`), so those four
   commands can never be test commands.
4. **The command itself**, installed in the VM, with its manual.

The agent reads the manual, runs the program, and writes the two files. Every program it runs is logged
(`auditd` for the command lines, `bpftrace` for exit status and error output). What comes back is the
two files, the session transcript, the cost and the time. Caruca, given the same command, produces the
same two files from its hand-written pipeline, so the two can be scored side by side against Caruca's
curated reference files, and both sets of PaSh files can be fed to the real PaSh to see what it
parallelises and whether the output stays correct.

The rule from Prof. Eiers stands throughout: the prompt is not tuned to win. A change to the prompt is
allowed only when it repairs something that made a correct answer impossible, and every prompt version
and every run is logged in the operator notes of `naive_llm_caruca/README.md`.

## 3. Layout

```
caruca-naive-llm/
├── README.md                      this file
├── CLAUDE.md                      instructions for a Claude Code session working here
├── analyses_and_reports/          THE READING ROOM: every report and analysis, dated copies, newest first
│   ├── README.md                  the catalogue: what is current, what superseded what, reading order
│   ├── current/                   the documents that stand today (the suite report, the addendum, figures)
│   ├── earlier/                   earlier documents, kept as the record of their runs
│   └── publish.sh                 copies the finished PDFs here from the experiment folders (--check for drift)
├── naive_llm_caruca/              THE EXPERIMENT (start at its README.md)
│   ├── README.md                  start page: what to read, where everything is, operator notes, run log
│   ├── observations.md            the short answer: naive LLM vs Caruca, with samples side by side
│   ├── latest_findings.md         every finding, dated, newest first, linked to its evidence
│   ├── white_paper_addendum_naive_llm.{md,pdf}   what the Caruca paper should add (for the co-authors)
│   ├── syntax_files_vs_v1.md      the agent's syntax files checked on the program, against Caruca's
│   ├── PROMPT_v1.md, PROMPT_v2.md the problem statements given to the agent
│   ├── formats/                   the two format descriptions the agent is shown
│   ├── samples/                   the four worked examples (tee, uniq, grep, rm)
│   ├── vm/                        what runs inside the VM: the launcher, the program logger, the watcher
│   ├── new_run_vm.sh, sync_to_vm.sh, collect_run.sh   clone a VM, load it, run, collect
│   ├── runs/                      one folder per agent run (101): files, transcript, logs, analysis
│   ├── fig7_campaign/             the 79-command campaign: ledger, costs, quality checks, figures
│   ├── scoring/                   the four-score comparison (task 018) and its results/
│   │   └── caruca_v2_vendored/    the two caruca_v2 modules the scorer needs, frozen copies
│   ├── comparisons/
│   │   ├── 2026-10-26_syntax_files_vs_v1/        grammar checks on the program (rm, cut, sort, convert)
│   │   ├── 2026-11-11_pash_annotations_v1_vs_naive/   PaSh files compared, then run in real PaSh
│   │   └── 2026-11-24_pash_suite_naive_vs_caruca/     PaSh's published suite under three annotation sets
│   ├── pash_annotations_latest/   the agent's latest PaSh file per command (84), rebuilt by refresh.py
│   ├── v1_pash_py/                how Caruca was made to write PaSh's Python format (task 020)
│   ├── diagrams/                  Excalidraw diagrams of the findings
│   └── output/                    scratch for new runs (empty in git)
├── ai_docs/
│   ├── tasks/                     task documents 016-024 (016 = the design record of this arm)
│   ├── docs/pash_vm_setup.md      how the PaSh virtual machine was built and is operated
│   ├── analysis/pash_work_scheduling.md   the October study of how PaSh divides work
│   └── dev_templates/task_template.md     the template the task-creator skill builds from
├── scripts/
│   ├── md-to-pdf.ts, md-to-pdf/   the Markdown-to-PDF converter, fonts, colour tokens, logo
│   └── pash/                      the October PaSh work-division scripts
├── eval/pash_scheduling/          data of that October study
├── videos/caruca-naive-run-1/     the HyperFrames edit of naive run 1 (media lives in ~/Documents)
├── memory/                        cross-session notes for Claude Code (MEMORY.md is the index)
├── DESIGN.md, .impeccable/        the document design record and the critiques of the built reports
├── .claude/skills/                six Claude Code skills (section 6)
├── pyproject.toml                 Python dependencies (uv sync → .venv)
├── package.json                   Node dependencies for the converter and the hand-built reports
└── LICENSE-TEMPLATES.md           the licence (PolyForm Noncommercial 1.0.0, repository-wide)
```

## 4. Where the results are

**Start with [`analyses_and_reports/README.md`](analyses_and_reports/README.md):** every report and
analysis, newest first, with its date and whether it is current or was superseded, and dated copies of the
PDFs. The table below says where each kind of result is produced.

| Question | Where |
|---|---|
| The current report for the co-authors | [Bug-fixed PaSh with the naive LLM's and Caruca's annotations, report v1 (PDF)](analyses_and_reports/current/2026-12-13_pash_suite_jarvis_full_inputs_report_v1.pdf) |
| The short answer: which is better, which is faster, how they differ | [`naive_llm_caruca/observations.md`](naive_llm_caruca/observations.md) |
| Every finding, dated | [`naive_llm_caruca/latest_findings.md`](naive_llm_caruca/latest_findings.md) |
| What the paper should add (for the co-authors) | [`naive_llm_caruca/white_paper_addendum_naive_llm.pdf`](naive_llm_caruca/white_paper_addendum_naive_llm.pdf) |
| One run, call by call | `naive_llm_caruca/runs/<run>/analysis/analysis.md` (and `.pdf`); the run table is in the start page |
| The four scores per command (task 018) | [`naive_llm_caruca/scoring/results/summary.md`](naive_llm_caruca/scoring/results/summary.md) |
| The 79-command campaign: cost, time, refused programs, quality | [`naive_llm_caruca/fig7_campaign/`](naive_llm_caruca/fig7_campaign/) (`costs.md`, `interim_comparison.md`, `ledger.jsonl`) |
| The agent's PaSh files vs Caruca's, then run in real PaSh | [`naive_llm_caruca/comparisons/2026-11-11_pash_annotations_v1_vs_naive/`](naive_llm_caruca/comparisons/2026-11-11_pash_annotations_v1_vs_naive/) (`report.md`, `pash_runs/observations.md`) |
| PaSh's published suite under the agent's, Caruca's and PaSh's own files; the report for Michael | [`naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/`](naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/) (`report/`, `numbers_full.md`, `full_run*/`) |
| The agent's latest PaSh file for each command | [`naive_llm_caruca/pash_annotations_latest/`](naive_llm_caruca/pash_annotations_latest/) |

Raw run output that git does not hold (program audit logs, session action logs, the VM-side PaSh
records) is described in each folder's README.

## 5. Setting up a machine

The experiment was built and run on a Mac (Apple silicon) with the Lima virtual machines; a WSL PC can
read, score and write but cannot run the VMs or Caruca's tracer. Paths: Mac `~/dev/stevens/…`, WSL
`~/stevens/…` (`memory/dev_machine_paths.md`).

1. **Clone beside Caruca.** The scripts expect Caruca's own checkout (private `binpash/caruca`) at
   `~/dev/stevens/caruca` with its virtual environment built (`caruca/.venv`, Python 3.12), and the PaSh
   clone at `~/dev/stevens/pash`. Nothing here copies Caruca's source; the scripts read it in place.
   `caruca_v2` is **not** needed: the two modules the scorer used from it are vendored.
2. **Python.** Install [`uv`](https://docs.astral.sh/uv/), then in this folder `uv sync`. The scripts'
   documented `.venv/bin/python` invocations then work. Eight comparison scripts under
   `comparisons/2026-10-26_syntax_files_vs_v1/scripts/` run with Caruca's interpreter instead
   (`~/dev/stevens/caruca/caruca/.venv/bin/python`), because they import Caruca's package.
3. **Node.** Install Node 20 or later, then `npm install` here. This gives the Markdown-to-PDF converter
   (`npx tsx scripts/md-to-pdf.ts <file.md>`) and the hand-built reports (`npx tsx <report>/build.ts`),
   both of which use Puppeteer's bundled Chromium.
4. **Keys.** `cp .env.example .env` and fill in the requesty.ai key (how the agent's runs are billed since
   24 November 2026) and, if the video project is used, the ElevenLabs key. `.env` is git-ignored.
5. **Virtual machines (Mac only).** Install [Lima](https://lima-vm.io/). Three VMs are used:
   `naive-golden`, a clean image with Claude Code and the program logger, cloned once per run
   (`naive_llm_caruca/new_run_vm.sh`; how it was built is in task 016 and the start page's operator notes);
   `pash`, with PaSh installed, which runs the PaSh comparisons (`ai_docs/docs/pash_vm_setup.md`); and
   `caruca`, which runs Caruca's tracer (Caruca's `annotate` step cannot run on macOS itself).
   `pash` and `caruca` mount the Mac home read-only and writable respectively, so a script inside them
   can name a Mac path directly.
6. **Claude Code.** The agent is Claude Code itself. A run uses the version installed in the golden VM;
   the sessions that drive runs, score and write use the Mac's. `CLAUDE.md` in this folder is read
   automatically by any session opened here, and `memory/MEMORY.md` with it.
7. **Diagrams (optional).** The Excalidraw skill has its own Python environment:
   `cd .claude/skills/excalidraw-diagram/references && uv sync && uv run playwright install chromium`.

To run one command through the agent end to end, follow `memory/reference_naive_run_playbook.md` and
the operator notes in the start page. To rebuild the PaSh suite comparison, start at
`naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/full_run/README.md`.

## 6. The Claude Code skills in `.claude/skills/`

Six skills are packaged with the repository, copied from `caruca_v2`. A skill is a folder with a
`SKILL.md` that Claude Code loads when the task matches.

| Skill | What it does | Used here for |
|---|---|---|
| `task-creator` | Creates the next numbered task document in `ai_docs/tasks/` from `ai_docs/dev_templates/task_template.md` when asked to "create a task"; numbering continues at 025 in this repo | Every multi-session piece of work gets a task document |
| `excalidraw-diagram` | Writes Excalidraw diagram files (JSON) that make a visual argument and renders them to PNG with its own Python environment | The run analyses and the findings diagrams |
| `diagram` | Generates flowcharts, sequence and architecture diagrams from a description and renders them through Kroki | Occasional pipeline sketches |
| `caruca-design` | The Caruca design system: colours, type, fonts, logo, UI kit; governs how documents and PDFs look | The converter's styling and the hand-built reports |
| `impeccable` | Designs, critiques and polishes front-end work: layout, hierarchy, readability, print rules; reads `DESIGN.md` at the repo root | The hand-built reports for the co-authors (third-party skill, its own licence) |
| `retrieve-caruca-run` | Retrieves and analyses `caruca_v2`'s recorded pipeline runs under `eval/runs/` | Inert here (those runs stay in `caruca_v2`); kept so the skill set matches |

## 7. Provenance

Everything below came from `tirandagan/caruca_v2` at commit `cddf39f` (tag `pre-naive-split`,
2026-11-28), extracted with its history by `git filter-repo`. Paths are unchanged, so a `caruca_v2` path
quoted in an older document, email or memory note is the same path here.

| Here | In `caruca_v2` before the split | Status |
|---|---|---|
| `naive_llm_caruca/` | `naive_llm_caruca/` | moved |
| `ai_docs/tasks/016` to `022` | same | moved |
| `ai_docs/tasks/023`, `024` | same | copied (both repos hold them) |
| `videos/caruca-naive-run-1/` | same | moved |
| `ai_docs/docs/pash_vm_setup.md`, `scripts/pash/`, `eval/pash_scheduling/`, `ai_docs/analysis/pash_work_scheduling.md` | same | moved (the October PaSh study) |
| `.impeccable/critique/`, `.impeccable/review/` | same | moved |
| `memory/` (24 notes) | same | moved |
| `memory/` (30 notes), `DESIGN.md`, `.impeccable/design.json` | same | copied; `memory/check_shared.sh` diffs the two copies |
| `.claude/skills/`, `scripts/md-to-pdf*`, `package.json`, `ai_docs/dev_templates/task_template.md`, `LICENSE-TEMPLATES.md` | same | copied |
| `naive_llm_caruca/scoring/caruca_v2_vendored/` | `src/caruca_v2/{v1.py, errors.py, harness/score.py}` | vendored copy |
| `README.md`, `CLAUDE.md`, `pyproject.toml`, `.gitignore`, `.env.example` | — | written for this repo |

Documents here that cite material still in `caruca_v2` (the September to October pipeline rebuild, the
paper transcription, the parity study) link to it on GitHub, pinned to that commit, so the links hold
whatever `caruca_v2` does next.
