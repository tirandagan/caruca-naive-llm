# rung5/merged: the joined records of rung 5

Built by `rung5/merge_slices.py` from the ten slice folders (`rung5/<stamp>_<job>_<slice>/`), then `count_report.py` of the
November comparison folder with `--records rung5/merged --sleep-events rung5/no_sleeps.jsonl`. Kept here: `results.jsonl`
(the 63 pairable scripts), `results_all.jsonl` (every timed row of all 79), `regions.jsonl`, `occurrences.jsonl`, `commands.jsonl`,
`invocations.jsonl`, `manifest.json`, `sets.json`, `excluded.json`, `numbers_jarvis.md` and `.json` (the counting script's output),
`three_sets_by_script.md` (every script under every set). Not kept: `answers.jsonl` and `answers/` (386 MB and 679 MB, derived; the
slices' per-script answers files are kept gzipped where under 5 MB, see each slice's `DROPPED_ANSWERS.txt`) and `logs/` (links into
the slices). Rebuilding `numbers_jarvis.md` exactly needs the dropped NLP answers files, which stay on the cluster.
