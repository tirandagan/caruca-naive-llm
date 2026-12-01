---
name: project_story_angle_2026_12
description: 2026-12-01 three-worker review (code, original paper, venues) for the publication plan; reports in ai_docs/story_angle_2026-12-01/; paper reviewer favours the revised Caruca paper with the naive control (angle d) then a hybrid follow-up; venue reviewer keeps ISSTA 2027 (11 Jan) first, ATC 2027 (19 Jan) alt, ASE 2027 (10 Mar) fallback; code reviewer lists the gaps a reviewer would attack (one model, one run per command, Mac VM timings, 4 commands scored)
metadata:
  type: project
---

**2026-12-01, Tiran:** "Launch a team of agents ... one should look at the code, another at our original white
paper, another at potential conferences ... what is the best story angle and conference?" Three Antigravity
workers ran in Herdr tab "publication story"; briefs and reports are in
`ai_docs/story_angle_2026-12-01/` (`brief_*.md`, `report_code.md`, `report_paper.md`, `report_venues.md`).

**What the reports say (read them for numbers; every figure there cites its file):**
- Code: the complete, defensible results are the PaSh suite run (86 scripts, 3 repeats: naive LLM 86/86 right
  and 43/177 parts split; Caruca 77/86 and 29/177; PaSh's own 86/86 and 41/177; the 43-script larger-input
  run) and the 79-command campaign ($109.43, 4.7 h, faster than Caruca on 62/79). Novel artefacts: the
  Caruca-to-PaSh Python writer (task 020), the suite harness with swapped annotation sets and three-signal
  split verification, the VM program audit logger, the program-checked four-score grammar scorer. Gaps: one
  model and one prompt, one run per command (5 commands × 3 repeats only), Apple-silicon Lima timings, only 4
  commands syntax-scored, task 019's quality pass unfinished, training-data contamination untested.
- Paper: the original's weak points are soundness (no baseline, no LLM cost, no repeatability) and
  positioning (KumQuat, KernelGPT, ProphetFuzz, GUIde uncited). Five angles; it recommends (d) the revised
  Caruca paper with the naive control as baseline, then (e) a hybrid "agent proposes, sandbox verifies"
  paper as Tiran's first-author follow-up; (c) a Caruca-audit paper would breach the framing rule.
- Venues (re-verified 2026-12-01): ISSTA 2027 paper 11 Jan (abstract 8 Jan), ATC 2027 19 Jan (rename the
  system), ASE 2027 10 Mar; new options EASE 2027 RENE (1 Mar), ACM REP 2027 (24 Feb), HotOS 2027 (1 Feb),
  ECOOP 2027 round 2 (11 Feb); ICSE 2028 (1 Jul 2027) after an April reject. OSDI, FORGE, LLM4Code, MLSys
  closed.

**Orchestrator's recommendation to Tiran (2026-12-01, not yet decided):** one first-author paper that merges
angles (a) and (b): the engineered miner and an off-the-shelf agent judged by the consumer, end to end inside
PaSh's suite, with the evaluation harness as the method contribution; target ISSTA 2027, go/no-go 5 Jan,
fallback ASE 2027; the revised Caruca paper (d) proceeds separately with the co-authors and cites it.
Related: [[project_venue_research_2026_11]] (in caruca_v2), [[project_pash_suite_comparison]],
[[feedback_v1_v2_framing]], [[feedback_herdr_worker_model_choice]].
