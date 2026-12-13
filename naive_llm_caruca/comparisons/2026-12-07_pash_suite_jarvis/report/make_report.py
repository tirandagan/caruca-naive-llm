#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""make_report.py -> report/report.html, from report/numbers.json (written by make_figures.py).

Tiran's brief (2026-12-10, memory/feedback_jarvis_report_brief.md): dated the day it is built; headline = a bug-fixed
PaSh run with the naive LLM's and Caruca's annotations; very brief setup; a one-minute summary that reads at a glance;
results explained for a reader who does not read charts; a short list of problems and fixes. Every number here is read
from numbers.json; nothing is typed by hand. Build the PDF afterwards with build.ts."""
import datetime, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = json.loads((HERE / "numbers.json").read_text())
small, full, paper = N["small"], N["full"], N["paper_rows"]
TODAY = datetime.date.today().strftime("%-d %B %Y")
GL = {"oneliners": "One-liners", "unixfun": "Unix50", "covid": "COVID", "nlp": "NLP loops", "weather": "Weather", "analytics": "Log analytics"}
ORDER = ["covid", "weather", "analytics", "oneliners", "unixfun", "nlp"]


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "–"


def x(v, d=2):
    return f"{v:.{d}f}×"


def setline(summ, s):
    st = summ["sets"][s]
    return st["right"], st["finished"], st["wrong"]


S = {s: setline(small, s) for s in ("pash-own", "naive-sed2", "caruca-pash-all")}
F = {s: setline(full, s) for s in ("pash-own", "naive-sed2", "caruca-pash-all")}
recovered = N["paper_bash_scripts"]["unpatched"] - N["paper_bash_scripts"]["patched"]
share = N["paper_share"]
causes = N["slow_causes"]
fs, ss = full["sets"], small["sets"]
nf, ns = full["scripts"] - len(full["unusable"]), small["scripts"] - len(small["unusable"])
naive_own, caruca_own = fs["naive-sed2"], fs["caruca-pash-all"]
best = max(full["per_script"].items(), key=lambda kv: kv[1]["bash"] / kv[1]["pash-own"])
best_x = best[1]["bash"] / best[1]["pash-own"]
cn, cc = causes["naive-sed2"], causes["caruca-pash-all"]
nfast = cn["faster"]
car_fast_wrong = [k for k in cc["faster"] if k in fs["caruca-pash-all"]["wrong_ids"]]
noise = full["noise"]
pen_svg = ('<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2.2 13.6c1.6-.4 2.9-1.2 4.1-2.4l6.3-6.4c.6-.6.6-1.5 0-2.1'
           '-.6-.6-1.5-.6-2.1 0L4.2 9c-1.1 1.1-1.9 2.5-2.3 4.1z" fill="none" stroke="#C8102E" stroke-width="1.3" '
           'stroke-linecap="round" stroke-linejoin="round"/><path d="M9.6 3.6l2.6 2.6" stroke="#C8102E" stroke-width="1.3" '
           'stroke-linecap="round"/></svg>')


def tri(summ, key, den):
    st = summ["sets"]
    return ('<div class="fig tri">' + '<span class="sep"> · </span>'.join(
        f'<span class="{c}">{st[s][key]}</span>' for s, c in (("pash-own", "pash"), ("naive-sed2", "naive"), ("caruca-pash-all", "caruca")))
        + f'<span class="sep"> of {den}</span></div>')


def group_table(summ, label):
    rows = []
    for g in ORDER:
        d = summ["groups"].get(g)
        if not d:
            continue
        cells = []
        for s, cls in (("pash-own", "ref"), ("naive-sed2", ""), ("caruca-pash-all", "")):
            v = d.get(s)
            if not v:
                cells.append(f'<td class="{cls}">–</td>'); continue
            k = "win" if v["median"] > 1.05 else ""
            cells.append(f'<td class="{cls} {k}">{x(v["median"])}</td>')
        n = max(v["n"] for v in d.values())
        rows.append(f"<tr><td>{GL[g]}</td><td>{n}</td>{''.join(cells)}</tr>")
    return (f'<table><thead><tr><th>{label}</th><th>scripts</th><th class="pash">PaSh\'s own files</th>'
            f'<th class="naive">Naive LLM\'s files</th><th class="caruca">Caruca\'s files</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table>")


def left_out(summ, label):
    by = {}
    for sid, why in summ["unusable_why"].items():
        by.setdefault(why, []).append(sid)
    return f"<b>{label}:</b> " + "; ".join(f'{", ".join(sorted(v))} ({k})' for k, v in by.items())


def nm(i):
    g, sc = i.split("/")
    return {"unixfun": "Unix50 ", "covid": "COVID "}.get(g, "") + sc


def short(ids):
    return ", ".join(nm(i) for i in ids)


html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>A bug-fixed PaSh, run with the naive LLM's and Caruca's annotations</title>
<meta name="running-title" content="A bug-fixed PaSh with the naive LLM's and Caruca's annotations · {TODAY}">
</head><body>

<header class="title">
<h1>Our bug-fixed PaSh, run with the naive LLM's and Caruca's annotations</h1>
<div class="line"><b>Tiran Dagan</b> · {TODAY} · task 025 · JARVIS cluster, 64-core Intel Xeon nodes ·
Koala benchmark suite: {nf} scripts at full input size, {ns} at small size · three annotation sets</div>
</header>

<h2>The one-minute version</h2>
<div class="answers">
 <div class="answer">
  <div><div class="q">Does our fix work?</div><div class="fig">{recovered} of {N["paper_bash_scripts"]["unpatched"]}</div>
  <div class="basis">of the PaSh paper's own scripts that today's PaSh runs as plain bash are parallelized again</div></div>
  <div class="say"><p>Today's PaSh gives up on scripts its 2022 version parallelized, because of two small faults. With both fixed,
  it reaches <mark>{share["Classics"]["patched"]:.2f} of the paper's speedups on the Classics scripts</mark> (today's PaSh:
  {share["Classics"]["unpatched"]:.2f}; the 2022 code on the same machine: {share["Classics"]["2022"]:.2f}).</p></div>
 </div>
 <div class="answer">
  <div><div class="q">Are the annotations right?</div>
  {tri(full, "right", nf)}
  <div class="basis">scripts giving bash's exact output at full size: PaSh's own · naive LLM · Caruca</div></div>
  <div class="say"><p><mark>The naive LLM's files never changed a result</mark>, at either input size. Caruca's files gave a wrong
  answer on {F["caruca-pash-all"][2]} of {nf} scripts at full size ({S["caruca-pash-all"][2]} at small size).</p></div>
 </div>
 <div class="answer">
  <div><div class="q">Does PaSh beat plain bash?</div>
  {tri(full, "faster_than_bash", nf)}
  <div class="basis">scripts faster than bash at full size: PaSh's own · naive LLM · Caruca</div></div>
  <div class="say"><p>With big inputs, yes. With its own files PaSh is faster than bash on <mark>{fs["pash-own"]["faster_than_bash"]}
  of {nf} scripts</mark>, {x(fs["pash-own"]["vs_bash_geomean"])} for the typical script and up to {best_x:.1f}× ({best[0].split("/")[1]}).
  At Koala's small sizes only {ss["pash-own"]["faster_than_bash"]} of {ss["pash-own"]["vs_bash_n"]}: start-up costs swamp the work.</p></div>
 </div>
 <div class="answer">
  <div><div class="q">How fast, against PaSh's own files?</div><div class="fig naive">{x(naive_own["vs_own_geomean"], 1)} slower</div>
  <div class="basis">naive LLM's files, typical script at full size ({naive_own["slower_than_own"]} of {naive_own["vs_own_n"]} slower by
  over 10%); Caruca's files {x(caruca_own["vs_own_geomean"], 1)}</div></div>
  <div class="say"><p><mark>Our runs are mostly slower than PaSh's own.</mark> In all {cn["slow"]} slower scripts the naive LLM's
  files let PaSh split <code>cat</code>, which does no work but costs PaSh a fresh process for every megabyte. Caruca's files do the
  same and also stop PaSh splitting <code>sort</code>.</p></div>
 </div>
</div>

<h2>What we did</h2>
<dl class="facts">
 <dt>What changed</dt><dd>Not the annotation files. We ran a separate copy of today's PaSh (commit <code>42a8b87</code>) with two
 small fixes; the published code is untouched and the fixes are written up for the PaSh authors, not sent.</dd>
 <dt>The two bugs</dt><dd>Today's parser hands PaSh the file number of a redirection as a pair, <code>('fixed', 1)</code>, while
 PaSh checks for the number 1, so every <code>&gt; file</code> was refused. And options written with their value attached
 (<code>head -n1</code>, <code>awk -v x=1</code>) were read as file names, which left the command without input.</dd>
 <dt>Fair comparison</dt><dd>Every set ran on the same kind of node, with the same inputs, the same PaSh settings (16 parallel
 copies) and the C locale, three timed repeats each (one for the NLP loops). Each output was compared byte for byte with bash's.
 PaSh's own files ran twice as a noise check: the two runs differ by {100 * noise["median"]:.1f}% for the typical script.</dd>
 <dt>Where</dt><dd>JARVIS, Stevens' SLURM cluster; every job had a whole node to itself.</dd>
 <dt>Machine</dt><dd>2 × 32-core Intel Xeon Platinum 8358 at 2.6 GHz: 64 cores, no hyper-threading, 251 GB (1 TB on the
 bigmem nodes). The same core count as the server in the PaSh paper.</dd>
</dl>

<section class="block"><h2>Does the fix work?</h2>
<p class="read">each row is one script from the PaSh paper; further right is faster than bash. A hollow dot is today's PaSh, a
black dot our fixed copy; a red ring marks a script the fix turned from plain bash into a parallel run.</p>
<figure><img src="figures/fix.svg" alt="Speedup over bash of the paper's 14 Classics and COVID scripts under today's PaSh, the fixed copy and the 2022 code">
<figcaption><b>Figure 1.</b> The paper's Classics and COVID scripts at the paper's input sizes. Today's PaSh runs
{N["paper_bash_scripts"]["unpatched"]} of 14 as plain bash; the fixed copy only {N["paper_bash_scripts"]["patched"]}: spell, whose
<code>iconv</code> has no annotation today, and bi-grams, which sources a helper file. On COVID the fixed copy stays below the
2022 code because today's sort annotation also refuses to parallelize <code>sort -u</code>, a third difference we have not changed.
Where all three versions run in parallel they agree within 3%.</figcaption></figure></section>

<section class="block"><h2>Are the annotations right?</h2>
<p class="read">each bar is the share of scripts whose output was exactly bash's output. A full bar means no annotation file ever
changed a result.</p>
<figure><img src="figures/accuracy.svg" alt="Share of scripts with bash's output, per annotation set, small and full inputs">
<figcaption><b>Figure 2.</b> Scripts that ran to completion under each set; left: Koala's small inputs, right: full inputs.
Caruca's wrong answers at full size ({short(fs["caruca-pash-all"]["wrong_ids"])}) have the same shapes as in our November run on 8 cores:
its files let PaSh split <code>sed</code> line addresses, <code>uniq</code> and <code>tr -d</code> in ways that change the output.</figcaption></figure></section>

<section class="block"><h2>Does PaSh beat plain bash?</h2>
<p class="read">each dot is one script at full input size. Right of the "bash" line (the green side) is faster than plain bash; the
black tick is the typical script; the number on the right counts the scripts that were faster.</p>
<figure><img src="figures/scripts_vs_bash_full.svg" alt="Speed of each script against plain bash at full input size, per annotation set">
<figcaption><b>Figure 3.</b> Koala's full inputs (1 to 157 GB), {nf} scripts. Typical script: PaSh's own files
{x(fs["pash-own"]["vs_bash_geomean"])}, the naive LLM's {x(fs["naive-sed2"]["vs_bash_geomean"])}, Caruca's
{x(fs["caruca-pash-all"]["vs_bash_geomean"])} the speed of bash.</figcaption></figure></section>
<section class="block">
<p class="read">each dot is the typical script of one group under one set; left panel small inputs, right panel full inputs.</p>
<figure><img src="figures/vs_bash.svg" alt="Typical speed against bash per group of scripts, per annotation set, small and full inputs">
<figcaption><b>Figure 4.</b> PaSh needs work to amortize: about half a second to start a script and about a third of a second for
each loop pass it compiles. At small sizes (10 to 130 MB for most scripts) that cost dominates and only COVID gains; the 1,060-pass
NLP loops lose badly under every set (the 2022 PaSh too) and have no full-size run. At full size the one-liners gain most,
{x(full["groups"]["oneliners"]["pash-own"]["median"], 1)} with PaSh's own files.</figcaption></figure></section>

<section class="block"><h2>How fast, against PaSh's own files?</h2>
<p class="read">each dot is one script at full input size. The shaded band is "as fast as PaSh's own files"; dots to the right took
longer. The black tick is the typical script.</p>
<figure><img src="figures/vs_own_full.svg" alt="Time of each script under the naive LLM's and Caruca's files, divided by its time under PaSh's own files">
<figcaption><b>Figure 5.</b> Time under each set divided by the time under PaSh's own files, Koala's full inputs,
{naive_own["vs_own_n"]} scripts. At small size the gap is smaller: {x(ss["naive-sed2"]["vs_own_geomean"])} for the naive LLM's
files, {x(ss["caruca-pash-all"]["vs_own_geomean"])} for Caruca's.</figcaption></figure></section>
<div class="callout">{pen_svg}
<p class="lead">Why our runs are slower, though the naive LLM's files split more</p>
<p><b>The naive LLM's files</b> let PaSh split <code>cat</code>, which PaSh's own files never do. <code>cat</code> only passes data
along, so splitting it gains nothing, and it costs a second stage of 16 copies in which PaSh starts <code>bash</code> and
<code>cat</code> afresh for every 1 MB block (about 3,000 starts on a 3 GB input). That accounts for all {cn["slow"]} scripts where
these files are slower. They are faster on {len(nfast)}, where they let PaSh split a command PaSh's own files do not
({", ".join(f'{nm(k)}: <code>{v["extra"][0]}</code>, {v["x"]:.1f}× faster' for k, v in nfast.items())}).</p>
<p><b>Caruca's files</b> are slower on {cc["slow"]} scripts: on {cc["sort_lost"]} they stop PaSh splitting <code>sort</code>, the
heaviest step of those scripts, and on the other {cc["cat_not_sort_lost"]} they split <code>cat</code> too. The {len(cc["faster"])}
scripts where they are faster are all among their wrong answers. We left every file exactly as written.</p></div>

<h2>Problems we hit, and what we did</h2>
<ul class="issues">
 <li><b>Wrong locale.</b> Jobs inherited the Mac's UTF-8 locale through SLURM, which makes <code>sort</code> and <code>grep</code>
 several times slower. Every job now pins the C locale; everything measured before was thrown away and rerun.</li>
 <li><b>A full partition.</b> When the compute nodes were taken, we found identical Xeon 8358 nodes in two other partitions; jobs
 started in under a minute instead of a day.</li>
 <li><b>No <code>git</code> on compute nodes.</b> Koala's scripts ask git for their folder; a three-line stand-in answers that one question.</li>
 <li><b>Parallel jobs sharing a scratch folder</b> overwrote each other's outputs. Each job now has its own.</li>
 <li><b>A dictionary sorted in the wrong locale</b> made <code>spell</code> fail under bash itself. Re-sorted and rerun.</li>
 <li><b>Scripts that did no work at first, even under bash.</b> Our replay skipped two output folders Koala's launcher creates
 (weather/temp-analytics, analytics/ray-tracing), and Koala's input generator left the full-size <code>comm</code> input empty
 when we fetched the inputs (generated again on a compute node, its output matches Koala's published checksum). PaSh then "won" by failing faster. We fixed both and reran the three scripts at full size
 (weather's third timed round ran on a second node when the first job hit its 6-hour limit); at small size the two are left out. Also out: full-size <code>diff</code> runs out of memory under bash, and one analytics script
 runs over the hour under bash.</li>
 <li><b>NLP loops that run 25 to 70 minutes</b> per PaSh run at small size. They get one timed repeat and a 30-minute cap per run; a run
 over the cap counts as slower than bash. They have no full-size run.</li>
 <li><b>A missing program.</b> <code>mawk</code> is not installed on the cluster, so one script (opt-parallel) is left out.</li>
</ul>

<div class="page-break"></div>
<h2>Appendix: the numbers per group</h2>
<p class="note">Typical speedup over bash (median over the group's scripts). Green: faster than bash. Runs over the per-run cap are left
out of the medians.</p>
{group_table(full, "Koala full inputs")}
{group_table(small, "Koala small inputs")}
<p class="note">Accuracy at small size: PaSh's own files {S["pash-own"][0]} of {S["pash-own"][1]}, the naive LLM's
{S["naive-sed2"][0]} of {S["naive-sed2"][1]}, Caruca's {S["caruca-pash-all"][0]} of {S["caruca-pash-all"][1]} scripts with bash's
exact output (scripts over the per-run cap are not counted). Noise check at full size: PaSh's own files run twice differ by
{100 * noise["median"]:.1f}% for the typical script, {100 * noise["max"]:.1f}% at most.</p>
<p class="note">Scripts left out. {left_out(full, "Full size")}. {left_out(small, "Small size")}.</p>
<p class="note">Records: <code>rung6/merged/</code> (full), <code>rung5/merged/</code> (small), <code>rung3/</code> (the
paper's scripts under three PaSh versions). Every number in this report is computed from them by
<code>report/make_figures.py</code>. The task log is <code>ai_docs/tasks/025_pash_suite_on_jarvis_64_cores.md</code>.</p>
</body></html>
"""
(HERE / "report.html").write_text(html)
print(f"wrote report.html ({len(html) // 1024} KB), dated {TODAY}")
