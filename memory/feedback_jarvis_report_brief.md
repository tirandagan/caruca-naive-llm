---
name: feedback_jarvis_report_brief
description: 2026-12-10 Tiran's brief for the JARVIS three-set report (task 025): headline the bug-fixed PaSh vs naive LLM vs Caruca, very brief setup, a glance-readable executive summary, designed charts with hand-drawn-style callouts, a short issues-and-fixes section; 2026-12-13: plus a question-and-answer section of his own questions, counter-intuitive results explained, the naive LLM shown for better or worse (no guidance by design), audited by an external Codex agent before shipping
metadata:
  type: feedback
---
**Tiran's brief (2026-12-10, `/goal`), to apply when the task 025 full-size data is in:**

- Dated the day it is written. Headline: we run a **bug-fixed version of PaSh** and compare it against the annotations of the
  **naive LLM** and **Caruca** (he says "Quokka" for Caruca when dictating).
- Very briefly (a line each): the changes we made; the two bugs fixed (B6 attached option values, B7 the `('fixed', 1)`
  descriptor) in under two sentences; how the runs were set up to be comparable (same node class, C locale, same inputs, same
  width, three sets side by side, second copy as control); that we use JARVIS; what machine (64-core Xeon Platinum 8358 nodes).
- An **executive summary Michael can read at a glance**, then the results laid out for someone who does not know how to read
  them: the information must jump out. Say plainly that our speed is mostly slower than PaSh's own, and why.
- Charts and tables **beautifully designed**: colour, callouts, highlights, subtle hand-drawn-looking arrows, lines and circles
  pointing at what is interesting (how accurate our annotations are; how they ran compared with PaSh's own and bash).
- A short bulleted section on the issues faced and how they were fixed or overcome (locale, git on compute nodes, shadow-folder
  collisions, bash-version helper, NLP loop caps, dictionary sort).
- Everything brief; his standing report rules still apply: [[feedback_greenberg_report_style]], [[feedback_report_pdf_hand_built]],
  [[feedback_report_metrics_in_pdf]], [[feedback_findings_answer_next_question]], [[feedback_single_results]].

**2026-12-13 addition (Tiran, after reading the 12 December report):** the report must carry *his own questions and the
answers* as an executive question-and-answer section; explain the results that contradict intuition where they appear (level
at small size yet 2× at full size; 64 cores and big inputs still slower than bash; only 1.48× typical); and show the naive LLM's
performance *for better or worse*, with the framing that it got no specific guidance by design, "and that's fine". He wants a
planned writeup audited for readability by an external Herdr agent (Codex, model `gpt-6.3-astra`) before it ships. Applied as
the section "What is faster, what is slower, and why" (five questions, a scorecard, Figure 1: the two compiled plans as stages).

**Why:** most of the earlier reports were too dense; this one is for a glance.
**How to apply:** build it as a hand-built HTML + CSS report (impeccable, `DESIGN.md`) with an executive summary first; keep
method in an appendix; one number per cell; callouts drawn as SVG overlays.
