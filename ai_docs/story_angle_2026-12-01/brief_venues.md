# Brief: where to publish (venues, deadlines, fit), as of 2026-12-01

You are one of three reviewers working in parallel on 2026-12-01. The orchestrating session will combine
your report with a code-and-data review and a review of the original paper, to decide the best story angle
and venue. Work read-only in the repositories. You may use the web. Write your report to
`/Users/tirandagan/dev/stevens/caruca-naive-llm/ai_docs/story_angle_2026-12-01/report_venues.md` and nothing
else. Plain language, short sentences; every date must be read from the venue's own page and the page
named; say "not verified" where you could not read it.

## Context

The work: Caruca (arXiv 2510.14279, Greenberg's group) mines specifications of opaque shell commands with
a mostly hand-written pipeline and one LLM step; it was rejected once (venue unknown). Tiran Dagan (PhD
student, advisors Michael Greenberg and William Eiers) has since run a **naive-LLM control**: a fresh
Claude Code agent writes the same specifications from the task and four examples; a hundred runs, the
paper's 79 commands, program-checked scoring against Caruca's references, and real runs of PaSh's benchmark
suite under the agent's, Caruca's and PaSh's own annotation files, with output correctness checked. The
findings mix software engineering (specification mining, test generation, LLM agents as tools), systems
(shell parallelization, PaSh), and measurement (cost, reproducibility of LLM output).

Earlier venue research exists and must be your starting point, not redone from scratch:
`/Users/tirandagan/dev/stevens/caruca_v2/ai_docs/analysis/venue_recommendation_2026-11.md` (216 lines,
2026-11-24) and its brief `venue_research_brief_2026-11-24.md`, plus the memory note
`/Users/tirandagan/dev/stevens/caruca_v2/memory/project_venue_research_2026_11.md`. That research
recommended ISSTA 2027 (paper 11 Jan 2027), with ATC 2027 (19 Jan; now run by ACM SIGOPS) as alternative
and ASE 2027 (10 Mar) as fallback, and listed what was closed or unverifiable. Constraint then: the paper
would not be ready before mid-December 2026. Today is 2026-12-01, so January deadlines are six to seven
weeks away.

## Answer

1. **Re-verify the three recommended venues** on their official pages today: deadline, page limit and
   format, review model (double-blind? major revision?), restrictions that matter (arXiv prior version,
   system name public, max submissions per author), notification date, conference date. Note anything
   that changed since 24 November.
2. **Widen the search** for venues that the earlier research did not cover and that fit the mixed story,
   with the same verified facts for each that is still open for 2027: LLM-for-software-engineering venues
   and tracks (e.g. ICSE/FSE industry or NIER tracks, ASE NIER, ISSTA tool/demo), systems venues that take
   shell/tooling work (EuroSys 2028 if posted, OSDI/SOSP 2027 if any cycle is open, HotOS 2027, PLOS),
   programming-tools venues (ECOOP/ISSTA tool papers, Onward!), measurement and reproducibility venues
   (e.g. ACM REP, workshops at ICSE/FSE on LLMs for SE such as LLM4Code, FORGE), and ML-systems venues
   (MLSys, NeurIPS/ICLR workshops with 2027 calls). For each: fit (which part of our story it rewards),
   deadline, format, and whether a rejected arXiv-published paper may be resubmitted.
3. **Rank by fit to three possible story angles**: (a) engineered pipeline vs. off-the-shelf agent, what the
   procedure buys; (b) specifications downstream tools can consume, tested end to end on PaSh's suite;
   (c) measurement of LLM-written specifications (cost, repeatability, where they fail). One table: venue,
   deadline, fit to a / b / c (high, medium, low, one word each), main risk.
4. **Recommendation**: the one venue to aim for first, the backup if it slips, and the calendar (what must
   be done by which date) for the next eight weeks. Ten lines.

Form: Markdown, under 400 lines, a table per numbered section. Name the URL you read for every date.
