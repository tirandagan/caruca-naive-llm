---
name: feedback_analyses_and_reports_folder
description: 2026-11-28 Tiran - every finished report and analysis is published to the top-level analyses_and_reports/ (dated copies via publish.sh) and catalogued newest first with a current/superseded status, so earlier findings are never mistaken for recent ones; the root README links the latest report PDF
metadata:
  type: feedback
---

**Tiran, 2026-11-28**, right after the repo split: "a top level folder called analyses_and_reports and place all
outputs and reports there ... find a clever way to organize the outputs, analyses and reports to make it easy to
find the findings, making sure that earlier findings do not confuse the viewer vs. more recent runs/findings.
update the top README.md file and link the key most recent report pdf there as well."

**How it was done:** the experiment folders under `naive_llm_caruca/` remain the source of truth (scripts,
links and VM-side records depend on their paths), and `analyses_and_reports/` is a reading room of **dated
copies**: `publish.sh` copies each finished PDF or figure to `current/` or `earlier/` under a name
`<date>_<subject>_<version>` (`--check` reports a copy behind its source); `analyses_and_reports/README.md` is
the catalogue, section 1 = the two things to read now, then every document by period, newest first, each
marked current, superseded by what, or earlier; the root `README.md` links the latest report PDF.

**Why:** readers (Tiran, the advisors) must find the latest evidence in one click and never take an October
single-run analysis for the current comparison.

**How to apply:** after finishing or re-building a report: add its source → published-name line to
`publish.sh`, run it, add or update the catalogue row (move the superseded one's status), and update the
"Latest report" line in the root README if the headline document changed. Never edit the copies in
`analyses_and_reports/` by hand. Related: [[feedback_single_entry_point]] (in caruca-naive-llm), [[feedback_greenberg_report_style]] (in caruca-naive-llm).
