# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Session memory

@memory/MEMORY.md

The file above is this project's persistent cross-session memory index. It is `@`-referenced here so it
loads automatically every session; each line links to a topic file under `memory/`. Open a topic file
only when the task touches what it covers.

## What this repository is

`caruca-naive-llm` holds the **naive-LLM experiment** of Tiran Dagan's PhD project on
**Caruca** (Lamprou, Jung, Keoliya, Lazarek, Kallas, Greenberg, Vasilakis; arXiv:2510.14279): a miner of
partial specifications for opaque shell commands. Lead: Tiran Dagan (PhD student). Advisors: Prof. Michael
Greenberg (also Caruca's PI and a co-author of PaSh) and Prof. William Eiers (a PhD advisor to Tiran, not
involved in Caruca). **Start any orientation at `naive_llm_caruca/README.md`** (the start page) and
`naive_llm_caruca/latest_findings.md`, not here.

The experiment, as Prof. Eiers asked for it (email thread, Aug 2026): a **deliberately minimal,
non-agentic control**. A fresh Claude Code session gets a problem statement, two format descriptions and
four worked examples, and writes a command's Caruca syntax file and PaSh annotation file itself. Eiers
was explicit: *"we don't want to have Claude try to min-max the perfect specification synthesizer... it
would be another experiment."* **Do not engineer this to be good.** Its purpose is to show how much
better, or not, Caruca's engineered pipeline is than an off-the-shelf agent. The comparison is three-way:
Caruca (v1) vs. the naive LLM vs. ground truth (Caruca's curated reference files and PaSh's own
annotations). A prompt change is allowed only when it repairs something that made a correct answer
impossible (`memory/feedback_instrument_defect_vs_tuning.md`), and every prompt version and run is
logged in the start page's operator notes in the same turn (`memory/feedback_readme_is_prompt_variant_log.md`).

**Two different things are called "naive".** This repository is the naive *Claude Code arm*. The v2
pipeline in `caruca_v2` also has a stage option called `naive-llm` (a single-prompt syntax-spec step);
that is pipeline code and lives in `caruca_v2`, not here.

## The split from `caruca_v2` (2026-11-28, task 023)

This repository was extracted, with history, from the public repo `tirandagan/caruca_v2` at commit
`cddf39f` (tag `pre-naive-split`). `caruca_v2` keeps the other line of work: using an LLM as a
substitute for Caruca's pipeline stages (`src/caruca_v2`, the measurement harness, the console, the
planning documents, the paper transcription, the September to October rebuild archive). Rules that follow:

- **The two repos share nothing on disk.** Only Caruca's checkout, PaSh's clone and the Lima VMs are
  shared, and they are outside both. Do not symlink one repo into the other. The `.env` keys are typed
  twice.
- **Paths are unchanged.** `naive_llm_caruca/` is kept as a subfolder, so every path quoted in documents,
  memory notes, run records and VM-side scripts is still right here. Eleven scripts find the repo root by
  walking up from their own file; they land on this folder.
- **Links to `caruca_v2` material** are GitHub permalinks pinned to `cddf39f`
  (`https://github.com/tirandagan/caruca_v2/blob/cddf39f…/…`). The paper's PDF and Markdown transcription
  stay in `caruca_v2/ai_docs/refs/` and are linked, not copied.
- **Memory notes link across the boundary.** A `[[name]] (in caruca_v2)` link points at a note that lives
  only in `caruca_v2/memory/`; `caruca_v2`'s notes use `(in caruca-naive-llm)` the other way. A note
  ending with the "Shared copy" paragraph exists in both repos: the newer edit wins and must be copied to
  the other; `memory/check_shared.sh` diffs the shared files against the sibling checkout.
- **Task numbering.** Both repos hold tasks 016 to 024. **This repo continues at 025**; `caruca_v2`
  restarts at 101. Say which repo when citing a task number below 025 to someone outside.
- **Attribution notices** in moved files still say "caruca_v2 …": that names their origin and is left as
  is. New files here say "caruca-naive-llm" in their notice. `LICENSE-TEMPLATES.md` explains.
- Claude Code's own session transcripts for the pre-split work are under
  `~/.claude/projects/-Users-tirandagan-dev-stevens-caruca-v2/`; this folder starts fresh. In-repo
  `memory/` is the real memory, so nothing is lost.
- The record of the move, and what differed from the plan, is `ai_docs/tasks/023_separate_naive_llm_repo.md`
  (section 13).

## Caruca (v1) lives outside this repo

Tiran calls the original hand-written implementation **v1**; "baseline" means the same thing. It is at
`~/dev/stevens/caruca` on the Mac, `~/stevens/caruca` on the WSL PC (git root; remote `binpash/caruca`,
private, unlicensed, fork-restricted). **Never edit v1's checkout** (`memory/feedback_never_modify_v1_source.md`);
the one exception is the local branch `pash-python-annotations` (task 020). v1 issues are captured as
findings. Referencing paths and reproducing behaviour is fine; do not copy its source into a public place
(this repo is private; `caruca_v2` is public and Tiran decided its v1-derived content stays public,
`memory/project_v1_content_public_ok.md`).

Read `~/dev/stevens/caruca/caruca/CLAUDE.md` and `CODE_INSIGHTS.md` before touching v1 behaviour (they
exist only on the WSL clone; `memory/caruca_v1_pipeline_reference.md` summarises them). Running v1:

```sh
CARUCA=~/dev/stevens/caruca/caruca
source $CARUCA/.venv/bin/activate      # Python 3.12.9; or call $CARUCA/.venv/bin/caruca directly
caruca generate CMD --number           # count invocations first; counts explode
caruca trace CMD                       # execute + strace in a sandbox → outputs/CMD.json (Linux only)
caruca annotate pash CMD               # cannot run on macOS at all; use the Lima VM "caruca"
caruca syntax-spec --fetch CMD         # the committed reference syntax file
echo 'rm -rf /tmp/x' | caruca oracle   # can the grammar parse this real invocation?
```

Evaluation assets to reuse: `~/dev/stevens/caruca/benchmarks/annotations/` (ground truth),
`~/dev/stevens/caruca/eval/cmp_specs.py` (v1's own spec diff), `outputs/llm-dsl-generation/*.py` (v1's
GPT-4o output), `caruca/save/*.json` and the task-020 branch's `caruca/save_pash_py/` (v1's PaSh files).

## Machines, VMs and tools

**Two machines; resolve paths by platform** (`memory/dev_machine_paths.md`): this Mac uses
`~/dev/stevens/…`, the WSL PC `~/stevens/…`. Mac shell is zsh (quote globs). The WSL PC cannot run the
VMs or v1's tracer; it can read, score and write.

Lima VMs on the Mac (`memory/mac_lima_tracing_env.md`, `ai_docs/docs/pash_vm_setup.md`):

- `naive-golden`: clean image with Claude Code and the program logger; **cloned per run** by
  `naive_llm_caruca/new_run_vm.sh`; mounts nothing (files are copied in by `sync_to_vm.sh`).
- `pash`: PaSh installed; runs the PaSh comparisons; mounts the Mac home **read-only** at `/Users/tirandagan`.
- `caruca` and its clone `caruca2`: run v1's tracer (one tracing lane per VM,
  `memory/feedback_caruca_trace_no_oversubscription.md`); mount the Mac home **writable**.
- Because `pash`, `caruca` and `caruca2` see the Mac home at the same path, scripts inside them can name
  this repo's absolute path; the VM-side folders of the PaSh suite run (`~/t024/`, `~/t024-check/` in
  `pash`) do so. Timings measured inside a VM include Mac sleep; keep the Mac on AC and check `pmset -g log`.

Tools: `uv` (this repo's `.venv` via `uv sync`; v1's venv separately), `limactl`, `node`/`npm` (the PDF
converter and the hand-built reports), `gh`, `git-filter-repo` (used once, for the split). Python
third-party: `pydantic`, `matplotlib`, `numpy`, `python-dotenv` from `pyproject.toml`; `pash_annotations`
from the `uv` cache or the `pash` VM; v1's `caruca` package from v1's own interpreter (eight scripts in
`comparisons/2026-10-26_syntax_files_vs_v1/scripts/` put v1's absolute Mac path on `sys.path`; Mac only).

Billing: the agent's runs go through requesty.ai since 2026-11-24 (`memory/project_requesty_llm_billing.md`);
the OpenRouter key is dead. Keys live in `.env` (git-ignored, never printed).

## How to run things

- One command through the agent end to end: `memory/reference_naive_run_playbook.md`, then the operator
  notes in `naive_llm_caruca/README.md`. Prompts, formats and samples are what the agent sees; it never
  sees the README or `observations.md`.
- Scoring (task 018): `.venv/bin/python naive_llm_caruca/scoring/score_t018.py --table`. The two
  `caruca_v2` modules it needs are vendored in `naive_llm_caruca/scoring/caruca_v2_vendored/` (frozen at
  `cddf39f`; the header of each file says so).
- The 79-command campaign: `naive_llm_caruca/fig7_campaign/run_campaign.py` (reads `.env`),
  `quality/quality.py --table`.
- PaSh comparisons: `comparisons/2026-11-11_…/score_pash.py`; the suite runners
  `comparisons/2026-11-24_pash_suite_naive_vs_caruca/run_koala*.py` run inside the `pash` VM and are
  started by the launchers under `~/t024/` there.
- PDFs: `npx tsx scripts/md-to-pdf.ts <file.md>` for analyses and the addendum; reports for Michael are
  hand-built HTML + CSS with a per-report `build.ts` (`memory/feedback_report_pdf_hand_built.md`),
  designed with the `impeccable` skill against `DESIGN.md`.
- Diagrams: the `excalidraw-diagram` skill (`naive_llm_caruca/excalidraw_fill.py` fills templates).

## Conventions

- **Task documents**: `ai_docs/tasks/NNN_snake_case.md`, created by the `task-creator` skill from
  `ai_docs/dev_templates/task_template.md`; next number **025**. Use them for multi-session work.
- **Where findings live**: everything about the experiment lives in `naive_llm_caruca/` (`memory/feedback_single_entry_point.md`):
  the start page (top of its README), `observations.md`, `latest_findings.md` (add every new finding
  there, dated, newest first), the addendum, `syntax_files_vs_v1.md`, `diagrams/`, and each comparison's
  own folder under `comparisons/`.
- **Attribution notices** are mandatory and self-enforcing (`LICENSE-TEMPLATES.md`, PolyForm
  Noncommercial 1.0.0, repository-wide). Never strip one; keep it right after the frontmatter. Moved
  files keep their "caruca_v2" credit text; new files say "caruca-naive-llm".
- **Framing**: in prose for the advisors and co-authors, frame the work as extending Caruca's
  capabilities, not fixing its flaws; Greenberg co-authored Caruca and PaSh
  (`memory/feedback_v1_v2_framing.md`). Reports for Michael are very simple, tables and charts first,
  method in an appendix (`memory/feedback_greenberg_report_style.md`), and every metric Tiran specified
  appears in the PDF (`memory/feedback_report_metrics_in_pdf.md`).
- **Plain language** with Tiran: no bare shorthand, every rate with its denominator, questions that stand
  alone (`memory/feedback_plain_language.md`); be brief (`memory/feedback_be_brief.md`).
- **Measurement discipline**: every comparative claim has recorded evidence (command, model id,
  seed/temperature, tokens, wall-clock, hardware, v1 commit). Write results to files, not only to chat.
- **PaSh**: a PaSh run tests our annotation files against PaSh's own; state the annotation sets before
  running (`memory/feedback_pash_runs_test_our_annotations.md`). PaSh bugs are written up for Tiran's
  review before any issue or PR (`memory/feedback_pash_bugs_annotate_first.md`). Never modify PaSh's source.
- **No AI credit** in commits, PRs or any outward artifact (`memory/feedback_no_ai_credit.md`).
- **Large media stays out of git** (`memory/feedback_large_media_out_of_git.md`): recordings and renders
  live in `~/Documents`, symlinked and ignored; `*.log` is ignored; nothing over GitHub's 100 MB limit.
- **Persistent memory lives in-repo** at `memory/`, not in Claude Code's global store. Update it
  proactively, in the same turn you learn something a future session would otherwise re-research
  (`user`, `feedback`, `project`, `reference` types; `name`/`description`/`metadata.type` frontmatter),
  and update its line in `memory/MEMORY.md`. Store only facts read from source or observed in a run,
  dated, with the machine or version. Shared notes (the "Shared copy" paragraph) must be copied to
  `caruca_v2/memory/` after editing; run `memory/check_shared.sh`.
