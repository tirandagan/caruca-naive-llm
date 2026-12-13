<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm records note. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# rung6/merged: the joined records of rung 6 (Koala at full input size)

Rebuilt on 2026-12-12 by `python3 -I rung5/merge_slices.py rung6/merged rung5/*_r6-*` from the twelve slice folders (jobs 1325827 to
1325831 and 1326073 to 1326079, all COMPLETED, exit 0) and the redo folders of 2026-12-11 (below), then
`python3 -I ../2026-11-24_pash_suite_naive_vs_caruca/count_report.py --records rung6/merged --out rung6/merged --tag jarvis --sleep-events rung5/no_sleeps.jsonl`
(the three inventory checks fail as at small size; two part-count checks fail because weather/temp-analytics has no part records, below).

56 scripts, 15 timed rows each (5 sets x 3 repeats) and 4 instrumented rows each; per-run cap one hour. `analytics/pcaps` is out of
the counting records (`excluded.json`): bash and every set ran over the hour.

**Runs that did no work, even under bash** (found 2026-12-11): `weather/temp-analytics` and `analytics/ray-tracing` (our replay
skipped the `mkdir` of `statistics.<size>` and `ray_tracing_<size>` that Koala's `execute.sh` does; PaSh "won" by failing faster),
`oneliners/comm` (Koala's `gen_comm.py` left `inputs/comm_full/` empty), `oneliners/diff` (`diff: memory exhausted` under bash).

**Redone at full size on 2026-12-11** after the runner fix (it now makes those folders) and with `comm_full` regenerated on a
compute node (matches Koala's published checksum): job 1330692 (comm; its ray-tracing rows are superseded), 1330701 (ray-tracing),
1330700 (weather; hit its 6-hour limit after rounds 1 and 2 and most of round 3) and 1330940 (weather's third timed round alone on
another node, rows tagged phase `extra-round`; `merge_slices.py` adds them and drops 1330700's partial round 3; both copies of round 3
agree within 2%). Job 1330691 was cancelled (path bug in the first fix) and holds no rows. Weather's part records (`regions`,
`occurrences`) were lost when 1330700 was killed (the runner buffers them); its results and answers are complete. `diff`,
`opt-parallel` and `pcaps` stay out of the report, so 53 scripts are usable.

Not kept in git: `answers.jsonl`, `answers/` and `logs/` (derived, or links into the slices). The two weather answers files are
gzipped in their slices (16 MB each raw). Job 1326073 (unix-p1) ran with NumCPUs 48 and 64 GB after a failed attempt to widen it to
the H100 partitions; it still had a whole node and PaSh width 16.
