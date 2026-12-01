# Venue Report for the Revised Caruca Paper (as of 2026-12-01)

This report builds on the 2026-11-24 venue study (`venue_recommendation_2026-11.md`) and re-checks official pages on **2026-12-01**. Every date names the official page checked. Anything not readable on a live 2027/2028 call page today is marked **not verified**. "AoE" means Anywhere on Earth (UTC−12).

---

## 1. Re-verification of the three recommended venues

All deadlines for ISSTA 2027, ATC 2027, and ASE 2027 are unchanged since 2026-11-24. Today's check surfaced three operational details not in the 24 November report:

- **ISSTA 2027 submission cap and review stages:** Starting in 2027, each author may submit **at most 7 papers**. Papers enter a two-phase review (two initial reviewers; early reject if both are negative, else a third reviewer). Note #4 on the call locks the **title and author list** at submission, so do not put a throwaway anonymized system name in the title.
- **ATC 2027 short-paper and screening format:** `atc.sigops.org` lists long papers (12 pages) and short papers (6 pages), plus a 2-page initial screening / extended-abstract step and a mandatory HotCRP attestation against substantively AI-generated text. A prior-rejection revision summary may be up to 1 page. The "max 2 submissions per author" cap noted on 24 November was **not verified** in today's search snippets; confirm on the live CFP before committing co-authors.
- **ASE 2027 live CFP details:** All 2027 dates are confirmed on Researchr. Exact 2027 template wording (IEEE `IEEEtran` vs. ACM `sigconf`, which ASE has alternated) and any per-author submission cap were **not verified** on the 2027 track page today; verify the downloadable template before reformatting.

| Venue | Abstract / paper deadline | Length & format | Review model | Key restrictions (arXiv, naming, caps, AI) | Notification | Conference | Official page |
|---|---|---|---|---|---|---|---|
| **ISSTA 2027** (ACM SIGSOFT Int. Symp. on Software Testing and Analysis; PACMSE) | Abstract Fri **8 Jan 2027**, paper Mon **11 Jan 2027** (AoE) | **18 pp** single-column ACM `acmsmall` (`screen,review,anonymous`); appendix counts; Data Availability & unlimited refs excluded; over-length desk-rejected | Double-blind; 2-phase review (early reject after 2 negative reviews); rebuttal **22–25 Mar**; **major revision due 20 May** | arXiv allowed under ACM preprint policy (third-person self-citation; anonymous artifact required); **title & author list cannot change** after submission (Note #4); **max 7 papers/author** (new in 2027); ACM AI authorship policy | First **20 Apr 2027**; final **17 Jun 2027** | **7–10 Sep 2027**, Singapore | https://conf.researchr.org/track/issta-2027/issta-2027-research-papers |
| **ATC 2027** (ACM SIGOPS Annual Technical Conference) | No abstract deadline; paper Tue **19 Jan 2027** (AoE; 20 Jan 11:59 UTC), no extensions | **12 pp** long / **6 pp** short (refs & appendices excluded); ACM `acmart` two-column `sigplan` (matches current draft) | Double-blind; 2-page initial screening; 72-hr author response **3–5 Apr 2027**; conditional accept / shepherd (no major revision) | arXiv allowed, but known system names **must be anonymized** (rename "Caruca"); prior-rejection summary ≤1 page; papers substantively by generative AI forbidden (HotCRP attestation); 2-papers/author cap from 24 Nov **not verified** today | **27 Apr 2027** | **28 Jun–1 Jul 2027**, Rennes, France | https://atc.sigops.org/2027/call-for-papers/ |
| **ASE 2027** (IEEE/ACM Int. Conf. on Automated Software Engineering) | Abstract Thu **4 Mar 2027**, paper Wed **10 Mar 2027** (AoE) | **10 pp** (incl. appendices) + **2 pp** refs only; 24 Nov read noted IEEE `IEEEtran` (2027 template **not verified** today) | Double-blind; early reject **19 May**; rebuttal **19–24 May**; **major revision due 8 Jul** | arXiv allowed (do not name ASE submission; different preprint title advised); max submissions/author **not verified** on 2027 page | Early **19 May**; initial **10 Jun**; final **27 Jul 2027** | **24–28 Oct 2027**, El Paso, TX | https://conf.researchr.org/track/ase-2027/ase-2027-research-track |

---

## 2. Widened search: open 2027 venues and tracks beyond the 24 November shortlist

We searched LLM-for-SE venues/tracks, systems venues, programming-tools venues, measurement/reproducibility venues, and ML-systems venues. Below are all newly examined venues that are **still open for 2027** (or have a posted 2027 portal).

| Venue & track | Story fit (what it rewards) | Deadline (2027) | Notification & conf | Format & length | Rejected arXiv paper allowed? | Official page |
|---|---|---|---|---|---|---|
| **EASE 2027 — Research Papers** (Eval. & Assessment in SE) | Empirical comparison of pipeline vs. LLM agent; cost & variance measurement | Abs **15 Jan**, paper **22 Jan 2027** (AoE) | Notif **12 Mar 2027**; conf **15–18 Jun 2027**, Hanoi | **10 pp** (incl. appendices) + **2 pp** refs; ACM `sigconf` (`review,anonymous`); double-blind | **Yes** under ACM/SIGSOFT policy (third-person self-cite, anonymous artifacts; explicit arXiv clause not on page) | https://conf.researchr.org/home/ease-2027 |
| **EASE 2027 — Reproducibility & Negative Results (RENE)** | Directly rewards LLM robustness, repeatability, failure analysis, or a negative result against Caruca | Abs **22 Feb**, paper **1 Mar 2027** (AoE) | Notif **12 Apr 2027**; conf **15–18 Jun 2027**, Hanoi | **10 pp** + **2 pp** refs; ACM `sigconf`; double-blind | **Yes** (same as EASE Research above; prior rejection not barred) | https://conf.researchr.org/home/ease-2027 |
| **ACM REP 2027** (ACM Conf. on Reproducibility & Replicability) | Rewards 100-run repeatability, program-checked scoring, cost/variance methodology | Abs **17 Feb**, paper **24 Feb 2027** | Notif **20 Apr 2027**; conf **12–15 Jul 2027**, Salt Lake City | **10 pp** long / **4 pp** short (refs & appendices excluded); ACM 2-col; double-blind | **Caution — verify with chairs:** double-blind rules warn against non-anonymized preprints | https://acm-rep.github.io/2027/ |
| **FSE 2027 — Industry Papers** | Rewards practical tooling and real-world engineering impact (archival) | **23 Jan 2027** | Notif **20 Mar 2027**; conf **12–16 Jul 2027**, Shenzhen | **10+2 pp** (long) or **5+1 pp** (short); ACM `sigconf`; anonymity optional | **Yes** (arXiv allowed; do not state FSE 2027 submission) | https://conf.researchr.org/track/fse-2027/fse-2027-industry |
| **FSE 2027 — Tool Demonstrations** | Rewards runnable spec-mining / PaSh integration tool only (archival short paper) | **26 Jan 2027** | Notif **17 Mar 2027**; conf **12–16 Jul 2027**, Shenzhen | **4 pp** + **1 pp** refs + demo walkthrough appendix + video; ACM `sigconf`; double-blind | **Yes** (arXiv allowed; do not name FSE submission) | https://conf.researchr.org/track/fse-2027/fse-2027-demonstrations |
| **FSE 2027 — Workshops & IVR** (Ideas, Visions & Reflections) | Early ideas or LLM-for-SE workshop angle; archival (blocks later full paper if overlapping) | Workshops **11 Feb**; IVR **12 Feb 2027** | IVR notif **12 Mar 2027**; conf **12–16 Jul 2027**, Shenzhen | IVR **4+1 pp** (24 Nov read; exact 2027 IVR limit **not verified** today); ACM `sigconf`; double-blind | **Yes** (arXiv allowed; do not name FSE submission) | https://conf.researchr.org/track/fse-2027/fse-2027-ideas-visions-and-reflections |
| **HotOS XXI 2027** (ACM SIGOPS Workshop) | Bold systems position paper ("do agents replace hand-built spec pipelines?") | **1 Feb 2027** (TZ not stated) | Notif **9 Apr 2027**; workshop **24–26 May 2027**, Burghausen | **5 pp** + unlimited refs; ACM `sigconf` 10pt; double-blind; **archival** | **Yes**, but **must rename** known system ("Caruca") | https://www.sigops.org/s/conferences/hotos/2027/cfp.html |
| **ECOOP 2027 — Round 2** (Experience / Replication categories) | Explicitly welcomes tools, experience, replication, and negative results | **11 Feb 2027** (AoE) | Notif **8 Apr 2027** (rebuttal 22–26 Mar); conf **28 Jun–2 Jul 2027**, Turin | No submission limit (final ≤**25 pp** LIPIcs excl. refs); double-blind + Artifact track | **Yes** — explicitly allowed under any title; no renaming needed | https://2027.ecoop.org/track/ecoop-2027-technical-papers |
| **ICML 2027** (Int. Conf. on Machine Learning) | Rewards empirical LLM measurement only if framed as ML evaluation/benchmarking | Abs **14 Jan**, paper **22 Jan 2027** (AoE) | Stage-1 reject **23 Feb**; final **3 May 2027**; conf **31 Jul–6 Aug 2027**, Rio | **8 pp** + unlimited refs/appendices; `icml2027.sty` 2-col; double-blind (OpenReview) | **Yes** (preprints allowed; keep submission anonymous) | https://icml.cc/Conferences/2027/CallForPapers |
| **ICLR 2027 Workshops** | Non-archival / short-paper exposure for LLM measurement & agent evals | Suggested **1 Feb 2027** (accepted list posted **7 Dec 2026**) | Mandatory notif **26 Feb 2027** (AoE); workshops **29–30 Apr 2027**, San Francisco | Per-workshop (**not verified** until 7 Dec 2026); typically 4–8 pp ICLR style | Per-workshop (**not verified**); ICLR workshops generally allow arXiv | https://iclr.cc |
| **‹Programming› Journal — Issue 2** | Programming tools & developer-facing systems experience | **1 Feb** (standard Issue 2 cycle; 2027 exact Vol. 12 date **not verified**) | First notif **1 Apr**; final **15 May** (standard schedule) | Journal article (no strict short cap); double-blind | **Not verified** on 2027 page | https://programming-journal.org |
| **ICSE 2028** (Research Track; later-round anchor) | Broadest SE audience; best stop if a January submission is rejected in April | Abs **24 Jun**, paper **1 Jul 2027** (AoE; single cycle) | First **21 Oct**; final **19 Dec 2027**; conf **3–5 May 2028**, Waikoloa | **10 pp** + **2 pp** refs; ACM `sigconf`; double-blind; major revision | **Yes** (must not state submission to ICSE 2028) | https://conf.researchr.org/track/icse-2028/icse-2028-papers |

**Checked and closed for 2027 (do not target):**
- **OSDI 2027**: abstract due **today, 1 Dec 2026** (5:59 pm EST), paper **8 Dec 2026** — too early (`https://www.usenix.org/conference/osdi27/call-for-papers`).
- **FORGE 2027** (AI Foundation Models & SE): Research closed **30 Oct 2026**; Data & Benchmarking closed **15 Nov 2026** (`https://conf.researchr.org/home/forge-2027`).
- **LLM4Code 2027**: closed **13 Nov 2026** (`https://llm4code.github.io/`).
- **ICSE 2027 NIER & SEIP**: closed **24 Oct / 23 Oct 2026** (`https://conf.researchr.org/home/icse-2027`).
- **MLSys 2027**: closed **30 Oct 2026** (`https://mlsys.org/`).
- **ISSTA 2027 Tool Demo / NIER / Industry**: not offered in 2027; only Research, Workshops (proposals 15 Dec 2026), and Journal-First exist (`https://conf.researchr.org/home/issta-2027`).

**Checked and not yet posted for 2027/2028 (all dates not verified):**
- **SOSP 2027** (expected late Mar / early Apr 2027; no official CFP posted), **EuroSys 2028** (expected May 2027 spring / Sep 2027 fall; not posted), **PLOS 2027** (2026 ran with SOSP '26; 2027 not posted), **SYSTOR 2027** (not posted), **AIware 2027** (portal live at `https://aiware2027.conf.researchr.org/` with Main, Benchmark/Dataset, ArXiv, and Industry Demo tracks; dates not posted), **ASE 2027 NIER / Tool Demo / Industry** (not scheduled yet), **ICSE 2028 NIER / SEIP / Demo** (not posted), **Onward! 2027** (at `https://2027.splashcon.org/`; not posted), **SLE 2027** (`https://www.sleconf.org/`; not posted), **ESEM 2027** (`https://www.esem-conferences.org/`; not posted), **NeurIPS 2027** (not posted; historically mid-May), **COLM 2027** (not posted; historically late Mar).

---

## 3. Ranking by fit to the three story angles

Angles: **(a)** engineered pipeline vs. off-the-shelf agent (what the procedure buys); **(b)** specifications downstream tools can consume, tested end to end on PaSh's suite; **(c)** measurement of LLM-written specifications (cost, repeatability, where they fail). Ranked best overall fit first.

| Rank & Venue | Paper deadline | Fit (a) | Fit (b) | Fit (c) | Main risk |
|---|---|---|---|---|---|
| 1. **ISSTA 2027** (Research) | 11 Jan 2027 (abs 8 Jan) | high | high | high | Tight 6-week holiday schedule; strict 18-pp cut; title/authors locked at submission |
| 2. **ATC 2027** (Long) | 19 Jan 2027 | medium | high | medium | No major revision; 2-pp first-round cut; must rename Caruca; ARM VM / small PaSh inputs scrutinized |
| 3. **ASE 2027** (Research) | 10 Mar 2027 (abs 4 Mar) | high | medium | high | Heavy cut to 10+2 pp; mutually exclusive with January venues (April decisions arrive too late) |
| 4. **ICSE 2028** (Research) | 1 Jul 2027 (abs 24 Jun) | high | high | high | Seven months away; 10+2 pp cut; best used only after a January rejection |
| 5. **EASE 2027 — RENE** | 1 Mar 2027 (abs 22 Feb) | high | low | high | Lower tier than ISSTA/ATC/ASE; fits best only if naive LLM matches/beats Caruca |
| 6. **EASE 2027 — Research** | 22 Jan 2027 (abs 15 Jan) | high | medium | high | Lower tier than ISSTA/ASE; 10+2 pp cut; overlaps January window |
| 7. **ACM REP 2027** | 24 Feb 2027 (abs 17 Feb) | medium | low | high | Narrow audience; double-blind preprint rule conflicts with public arXiv unless chairs clear it |
| 8. **ECOOP 2027 — R2** (Exp./Repl.) | 11 Feb 2027 | medium | medium | medium | PL-oriented committee may view shell spec mining and LLM eval as out of core PL scope |
| 9. **HotOS XXI 2027** | 1 Feb 2027 | high | low | medium | Position paper only (5 pp, archival); burns novelty without publishing full evaluation |
| 10. **FSE 2027 — Demo / IVR / Ind.** | 23 Jan–12 Feb 2027 | low | medium | low | Short/specialized archival tracks; Industry lacks a company deployment; wrong container for full paper |
| 11. **ICLR 2027 Workshops** | ~1 Feb 2027 (list 7 Dec) | medium | low | medium | Workshop scope unverified until 7 Dec; systems/PaSh evaluation has little ML-venue pull |
| 12. **ICML 2027** | 22 Jan 2027 (abs 14 Jan) | low | low | medium | ML reviewers expect new ML methods/benchmarks; high stage-1 desk/early-reject risk |

---

## 4. Recommendation

**First choice:** Submit to **ISSTA 2027** (abstract 8 Jan, paper 11 Jan 2027); it scores high on all three angles and offers a major-revision round. **Backup:** Pivot to **ATC 2027** (19 Jan 2027, current template, +8 days) if advisors favor a systems pitch, or slip cleanly to **ASE 2027** (10 Mar 2027) on 5 Jan if the draft is not ready.

| Weeks / Dates | Deliverable & owner |
|---|---|
| **Wk 1 (1–6 Dec)** | Ask Greenberg for prior rejection venue & reviews; freeze all PaSh & 100-run numbers; lock story angle & author list. |
| **Wk 2 (7–14 Dec)** | Draft new sections (naive LLM, cost/repeatability, PaSh eval), port to 18-pp `acmsmall`, anonymize artifact & Data Availability. |
| **Wk 3–5 (15 Dec–3 Jan)** | Full draft to advisors on **15 Dec**; get structural feedback on intro & eval by **22 Dec**; finish review across holidays. |
| **Wk 6 (4–7 Jan)** | Apply advisor edits; hold **go / no-go decision on 5 Jan** (ISSTA 11 Jan vs. ATC 19 Jan vs. ASE 10 Mar); lock final title. |
| **Wk 6–7 (8–11 Jan)** | Register mandatory ISSTA abstract **Fri 8 Jan (AoE)**; verify ≤18 pp & blind PDF; **submit ISSTA Mon 11 Jan (AoE)**. |
| **Wk 8 (12–19 Jan)** | *Only if pivoted to ATC:* rename "Caruca", tune first 2 pages for screening, check 2-paper cap, **submit ATC Tue 19 Jan (AoE)**. |
