<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm analysis document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Rung 7 records: the full-size comparison with the `cat` files withheld (task 026)

**Built 2026-12-15** by `python3 -I rung5/merge_slices.py rung7/merged rung7/2026-12-15_*` from five slice folders, which stay
next to this one unchanged. Rung 5 and rung 6 records are untouched.

| Job | Slice folder | Node | Pass | Elapsed | Exit |
|---|---|---|---|---|---|
| 1347162 | 2026-12-15_110106_1347162_r7-one-p | b003 (bigmem) | timed, oneliners (12) | 5 h 24 | 0 |
| 1347164 | 2026-12-15_110109_1347164_r7-unix-p | b004 (bigmem) | timed, unixfun (34) | 2 h 12 | 0 |
| 1347166 | 2026-12-15_110109_1347166_r7-cwa-p | c022 (compute-short) | timed, covid, analytics nginx/ray-tracing, weather (9) | 4 h 02 | 0 |
| 1347168 | 2026-12-15_111744_1347168_r7-inst-ou | c011 | instrumented, oneliners + unixfun (46) | 3 h 17 | 0 |
| 1347170 | 2026-12-15_131333_1347170_r7-inst-cwa | b004 | instrumented, as 1347166 (9) | 1 h 39 | 0 |

All nodes: 2 x 32-core Xeon Platinum 8358, whole node, C locale, width 16, PaSh `~/pash-fixed` (42a8b87 + B6/B7), per-run cap
3,600 s, job script `jobs/rung7_nocat.sbatch`, prep folder `~/t025/rung7_prep` (a copy of `rung6_prep` with the two sets built).
Sets: bash, pash-own, `naive-sed2-nocat`, `caruca-pash-all-nocat` (the rung 5 bundles with `cat`'s three files withheld; PaSh's own
`cat`, input/output only, fills in). 880 rows: 660 timed (55 x 4 x 3), 220 instrumented (55 x 4); 0 batch errors; 0 runs over the cap.

**Counted:** the 53 scripts the 13 December report counted. **Not counted, as in that report:**
analytics/pcaps (bash itself ran over the 60-minute cap), oneliners/diff (diff ran out of memory under bash), oneliners/opt-parallel (a program it needs is not installed on the cluster). `analytics/pcaps` was not run (every rung 6 run hit the cap).

**Copied with changes:** files over 5 MB were not copied by rsync; the two `answers/weather_tuft-weather.jsonl` files (11.9 MB each)
were copied gzipped (`.jsonl.gz`, compressed on the fly, nothing written on the cluster). Logs and answers in this folder are
links or copies of the slice folders' files.

**Checks** (`rung7/compare_nocat.py`, `nocat_comparison.md`): timed rows missing 0, short 0,
capped 0, no instrumented pass 0; `cat` split under a no-cat set 0
(answers allowing it, or `cat` copies in PaSh's plan). The runner's own `split_commands` label lists `cat` on
20 script-and-set pairs where PaSh only uses `cat` to join consecutive chunks; checked on all of them
(0 `cat` copies, 0 answers allowing a split), so that label is not a `cat` split. PaSh's own time, rung 7 / rung 6: geometric mean
0.991 (0.57 to 1.08); the low
end is unixfun/10, whose PaSh's own runs take 6.4 or 11.2 s with the same plan in both runs (all split, none fell back).

**Analyses:** `rung7/nocat_comparison.md/.json` (counts with the report's cutoffs), `rung7/residual_gap.json` (why each script is
still over 1.10x, from PaSh's compiled plans and the split recipes PaSh received).
