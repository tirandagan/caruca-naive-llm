#!/usr/bin/env bash
# Copies the readable deliverables (PDF reports and analyses) from the experiment folders that build them
# into analyses_and_reports/, under dated, versioned names, so a reader finds every report in one place and
# can see at a glance which is current. The experiment folders stay the source of truth: scripts, links and
# the VM-side records depend on their paths, so nothing is moved, only copied. Re-run after rebuilding a
# report, then update the catalogue (README.md here) if a version changed.
#   analyses_and_reports/publish.sh          copy (overwrites)
#   analyses_and_reports/publish.sh --check  report copies that differ from their source (exit 1 if any)
set -e
here=$(cd "$(dirname "$0")" && pwd); root=$(cd "$here/.." && pwd); N=$root/naive_llm_caruca
# "source|published name" one per line; the published name says date, subject and version.
MAP="
$N/comparisons/2026-12-07_pash_suite_jarvis/report/report.pdf|current/2026-12-13_pash_suite_jarvis_full_inputs_report_v1.pdf
$N/comparisons/2026-11-24_pash_suite_naive_vs_caruca/report/report.pdf|earlier/2026-12-01_pash_benchmark_suite_report_draft-2.6.pdf
$N/white_paper_addendum_naive_llm.pdf|current/2026-10-28_naive_llm_white_paper_addendum_v0.6.pdf
$N/fig7_campaign/figures/fig7_compare.pdf|current/2026-11-03_fig7_campaign_figure_compare.pdf
$N/fig7_campaign/figures/fig7_agent.pdf|current/2026-11-03_fig7_campaign_figure_agent.pdf
$N/diagrams/003_naive_llm_three_findings.png|current/2026-10-27_three_findings_diagram.png
$N/runs/2026-10-20_112956_naive-run-grep-noweb_grep_PROMPT_v1/analysis/analysis.pdf|earlier/2026-10_single_run_analyses/2026-10-20_run04_grep_analysis.pdf
$N/runs/2026-10-20_121932_naive-run-rm_rm_PROMPT_v1/analysis/analysis.pdf|earlier/2026-10_single_run_analyses/2026-10-20_run05_rm_analysis.pdf
$N/runs/2026-10-20_133813_naive-run-binwalk_binwalk_PROMPT_v1/analysis/analysis.pdf|earlier/2026-10_single_run_analyses/2026-10-20_run06_binwalk_analysis.pdf
$N/runs/2026-10-20_135253_naive-run-cut_cut_PROMPT_v1/analysis/analysis.pdf|earlier/2026-10_single_run_analyses/2026-10-20_run07_cut_analysis.pdf
$N/runs/2026-10-20_135842_naive-run-convert_convert_PROMPT_v1/analysis/analysis.pdf|earlier/2026-10_single_run_analyses/2026-10-20_run08_convert_analysis.pdf
$N/runs/2026-10-20_160340_naive-run-sort_sort_PROMPT_v1/analysis/analysis.pdf|earlier/2026-10_single_run_analyses/2026-10-20_run09_sort_analysis.pdf
"
rc=0
while IFS='|' read -r src dst; do
  [ -z "$src" ] && continue
  if [ ! -f "$src" ]; then echo "MISSING source: ${src#$root/}"; rc=1; continue; fi
  if [ "$1" = "--check" ]; then
    if [ ! -f "$here/$dst" ]; then echo "NOT PUBLISHED: $dst"; rc=1
    elif ! cmp -s "$src" "$here/$dst"; then echo "STALE: $dst (source changed, re-run publish.sh)"; rc=1; fi
  else
    mkdir -p "$here/$(dirname "$dst")"; cp "$src" "$here/$dst"; echo "published $dst"
  fi
done <<< "$MAP"
[ "$1" = "--check" ] && [ $rc -eq 0 ] && echo "all published copies match their sources"
exit $rc
