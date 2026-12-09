---
name: feedback_jarvis_locale_c
description: 2026-12-08 Tiran - every job on JARVIS runs with LC_ALL=C and LANG=C, never the inherited en_US.UTF-8; all JARVIS results measured before the pin (rungs 1, 2, 2b, 3 of task 025) are scrapped and redone
metadata:
  type: feedback
---
**Rule (Tiran, 2026-12-08):** every job on JARVIS is pinned to the C locale (`export LC_ALL=C LANG=C LANGUAGE=C` in the job
script, recorded in the run's `node.txt` and in every `results.jsonl` row, checked by `check_run.py`). All results measured
before the pin (task 025 rungs 1, 2, 2b and the first rung 3, job 1320999) are scrapped and redone; the folders stay in git for
the record, marked `SCRAPPED_utf8_locale.md`, and are not to be cited.

**Why:** `sbatch` copies the submitting shell's environment into the job, and macOS ssh forwards `LANG=en_US.UTF-8`, so every
job silently ran under a UTF-8 locale. GNU `sort`, `tr` and `grep` are several times slower in UTF-8 than in C, which inflated
bash times 4 to 5 times against the paper's machine and so inflated PaSh's speedup ratio. The paper's artifact does not set a
locale either, so matching it needs a known, recorded one.

**How to apply:** never submit a JARVIS job without the pin; the runner refuses to time anything when `LC_ALL` is not `C`
(override `ALLOW_LOCALE=1` only for a deliberate two-locale measurement). When comparing with the Mac VM runs of November
2026, check that VM's locale first: it is not recorded. See [[project_pash_suite_comparison]] and
[[reference_osdi22_pash_paper_numbers]].
