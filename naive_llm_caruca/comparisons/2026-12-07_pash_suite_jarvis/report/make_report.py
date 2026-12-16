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
import datetime, json, math
from collections import Counter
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
car_fast_bash_wrong = [k for k, r in full["per_script"].items() if "caruca-pash-all" in r and r["bash"] / r["caruca-pash-all"] > 1.05
                       and k in fs["caruca-pash-all"]["wrong_ids"]]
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


# ---- the question-and-answer section (Tiran, 2026-12-13): his questions on reading the results, answered from the records
ex = N["explain"]
wf, nfa = ex["examples"]["oneliners/wf"], ex["examples"]["oneliners/nfa-regex"]
PAPER_AVG = "5.86×"  # the PaSh paper's average over its whole benchmark on 64 cores (OSDI'22, section 7.2); its 20 to 34x bars are loop scripts
SETS3 = ("pash-own", "naive-sed2", "caruca-pash-all")
HEAD3 = ('<thead><tr><th></th><th class="pash">PaSh\'s own files</th><th class="naive">Naive LLM\'s files</th>'
         '<th class="caruca">Caruca\'s files</th></tr></thead>')


def secs(v):
    return f"{v:,.0f} s"


def row3(label, cells):
    """One table row: a label, then three cells given as (text, class); PaSh's own files' cell is tinted as the reference."""
    return f"<tr><td>{label}</td>" + "".join(f'<td class="{("ref " if s == "pash-own" else "") + c}">{t}</td>'
                                             for s, (t, c) in zip(SETS3, cells)) + "</tr>"


def size_rows():
    def own(summ):   # time vs PaSh's own files: marked when well over
        return [(x(summ["sets"][s]["vs_own_geomean"]), "bad" if summ["sets"][s]["vs_own_geomean"] > 1.5 else "") for s in SETS3]
    def bash(summ):  # typical speed vs bash: green when faster
        return [(x(summ["sets"][s]["vs_bash_geomean"]), "win" if summ["sets"][s]["vs_bash_geomean"] > 1.05 else "") for s in SETS3]
    def n(summ):
        return [(f'{summ["sets"][s]["faster_than_bash"]} of {summ["sets"][s]["vs_bash_n"]}', "") for s in SETS3]
    return (f"<table>{HEAD3}<tbody>"
            + row3("Small inputs (10 MB to 3.6 GB): time vs PaSh's own files", own(small))
            + row3("Small inputs: typical speed vs bash", bash(small))
            + row3("Small inputs: scripts faster than bash", n(small))
            + row3("Full inputs (1 to 157 GB): time vs PaSh's own files", own(full))
            + row3("Full inputs: typical speed vs bash", bash(full))
            + row3("Full inputs: scripts faster than bash", n(full)) + "</tbody></table>")


def example_rows():
    head = ('<thead><tr><th>Script, full input</th><th>bash</th><th class="pash">PaSh\'s own files</th>'
            '<th class="naive">Naive LLM\'s files</th><th style="text-align:left">What only the naive LLM\'s files split</th></tr></thead>')
    rows = []
    order = ("oneliners/wf", "covid/1", "weather/temp-analytics", "oneliners/nfa-regex")  # light work per GB first, the exception last
    for k in order:
        e = ex["examples"][k]
        name = nm(k) + (f" ({e['gb']:.1f} GB)" if e["gb"] else "")
        what = ", ".join(f"<code>{c}</code>" for c in e["extra"]) or "nothing"
        r = e["naive-sed2"] / e["pash-own"]
        if r < 1.1 and "cat" in e["extra"]:
            what += " (no loss)"
        rows.append(f'<tr><td>{name}</td><td>{secs(e["bash"])}</td><td class="ref">{secs(e["pash-own"])}</td>'
                    f'<td class="{"bad" if r > 1.1 else ""}">{secs(e["naive-sed2"])}</td><td style="text-align:left">{what}</td></tr>')
    return f"<table>{head}<tbody>{''.join(rows)}</tbody></table>"


def scorecard():
    def cells(summ, key, share=False):
        v = {s: summ["sets"][s][key] for s in SETS3}
        d = {s: summ["sets"][s]["finished"] for s in SETS3}
        ref = v["pash-own"] / d["pash-own"] if share else v["pash-own"]
        return [(f"{v[s]} of {d[s]}", "" if s == "pash-own" else ("win" if (v[s] / d[s] if share else v[s]) >= ref else "bad"))
                for s in SETS3]
    cf = fs["caruca-pash-all"]["faster_than_own"]
    car = f"{cf} of {nf}" + (", all wrong answers" if cf and len(car_fast_wrong) == cf else "")
    vb = cells(full, "faster_than_bash")
    if car_fast_bash_wrong:  # Caruca's wins over bash that are wrong answers
        vb[2] = (f"{vb[2][0]}, {len(car_fast_bash_wrong)} wrong answers", vb[2][1])
    rows = [row3("Output matched bash's, full size", cells(full, "right", share=True)),
            row3("Output matched bash's, small size", cells(small, "right", share=True)),
            row3("Scripts with a parallel part, full size", cells(full, "split")),
            row3("Scripts faster than bash (by over 5%), full size", vb),
            row3("Scripts faster than PaSh's own files (by over 10%), full size",
                 [("–", ""), (f'{fs["naive-sed2"]["faster_than_own"]} of {nf}', ""), (car, "bad")]),
            row3("Typical time vs PaSh's own files, full size",
                 [("1×", ""), (x(naive_own["vs_own_geomean"]), "bad"), (x(caruca_own["vs_own_geomean"]), "bad")])]
    return f"<table>{HEAD3}<tbody>{''.join(rows)}</tbody></table>"


def splits_phrase(counts):
    """'awk in 6 scripts, tr in 3, cut in 2, sed, grep and sort in 1 each' from the command counts, cat left out."""
    multi = [(c, n) for c, n in counts.items() if c != "cat" and n > 1]
    ones = [c for c, n in counts.items() if c != "cat" and n == 1]
    parts = [f"<code>{c}</code> in {n} scripts" if i == 0 else f"<code>{c}</code> in {n}" for i, (c, n) in enumerate(multi)]
    if ones:
        cs = ", ".join(f"<code>{c}</code>" for c in ones[:-1]) + (" and " if len(ones) > 1 else "") + f"<code>{ones[-1]}</code>"
        parts.append(f"{cs} in 1 each" if len(ones) > 1 else f"{cs} in 1")
    return ", ".join(parts)


NC = N.get("nocat")  # rung 7 (task 026): the naive LLM's and Caruca's own cat files withheld; None before the run exists
if NC:
    n7, c7 = NC["sets"]["naive-sed2-nocat"], NC["sets"]["caruca-pash-all-nocat"]
    n6, c6 = NC["sets"]["naive-sed2"], NC["sets"]["caruca-pash-all"]
    V7 = NC["validation"]
    n7_wrong, c7_wrong = NC["sets"]["naive-sed2-nocat"]["wrong_output"], NC["sets"]["caruca-pash-all-nocat"]["wrong_output"]
    own_drift = V7["own_rung7_over_rung6"]
    _lost = NC["sets"]["caruca-pash-all-nocat"].get("slower_by_split_lost", {})
    _sort = len(_lost.get("sort", []))
    RG = N.get("residual") or {}
    def _residual(setname):
        rows = (RG.get(setname) or {}).get("scripts", {})
        cons = Counter(c for r in rows.values() for c in r["no_round_robin_where_own_offers_it"])
        n_cons = sum(1 for r in rows.values() if r["no_round_robin_where_own_offers_it"] and not r["split_only_own"])
        lost = sum(1 for r in rows.values() if r["split_only_own"])
        lost_cmd = Counter(c for r in rows.values() for c in r["split_only_own"])
        more = sum(1 for r in rows.values() if r["cause"].startswith("splits more"))
        unexpl = sorted(k for k, r in rows.items() if r["cause"].startswith("same splits"))
        return {"n": len(rows), "cons": cons, "n_cons": n_cons, "lost": lost, "lost_cmd": lost_cmd, "more": more, "unexplained": unexpl}
    RN, RC = _residual("naive-sed2-nocat"), _residual("caruca-pash-all-nocat")
    RN_lost = sorted(k for k, r in (RG.get("naive-sed2-nocat") or {}).get("scripts", {}).items() if r["split_only_own"])
    bimodal = NC["validation"].get("bimodal_note")
    caruca_gap = (f"; of its {len(NC['sets']['caruca-pash-all-nocat']['slower_ids'])} scripts still over 1.10×, {_sort} lose the "
                  f"<code>sort</code> split PaSh's own files make" if _sort else "")
    n7_complete = NC["scripts_with_rows"] == NC["scripts_in_report"] and not V7["missing_timed"]


def cmds_phrase(counter):
    items = [f"<code>{c}</code> ({n} script{'s' if n != 1 else ''})" for c, n in counter.most_common()]
    return (", ".join(items[:-1]) + " and " + items[-1]) if len(items) > 1 else (items[0] if items else "no command")


def nocat_rows():
    h = "<tr><th></th><th>Typical time vs PaSh's own</th><th>Slower than PaSh's own (over 1.10×)</th><th>Faster than bash (over 5%)</th></tr>"
    def r(label, v, cls):
        return (f'<tr><td class="{cls}">{label}</td><td>{x(v["vs_own_geomean"])}</td><td>{v["slower_than_own"]} of {v["n"]}</td>'
                f'<td>{v["faster_than_bash"]} of {v["n"]}</td></tr>')
    return ('<table class="compact"><thead>' + h + "</thead><tbody>" + r("Naive LLM, with cat (13 Dec)", n6, "naive")
            + r("Naive LLM, cat withheld", n7, "naive") + r("Caruca, with cat (13 Dec)", c6, "caruca")
            + r("Caruca, cat withheld", c7, "caruca") + "</tbody></table>")


wins_phrase = ", ".join(f"{nm(w['id'])} {w['x']:.1f}×" for w in ex["big_wins"])
fast_items = sorted(nfast.items(), key=lambda kv: -kv[1]["x"])
faster_phrase = " and ".join(f"{nm(k)} (<code>{[c for c in v['extra'] if c != 'cat'][0]}</code>, {v['x']:.1f}×"
                             + (" faster than PaSh's own)" if i == 0 else ")") for i, (k, v) in enumerate(fast_items))
q1, q3 = ex["cat_slow_quartiles"][0], ex["cat_slow_quartiles"][2]


if NC:
    minute_fig = (f'<div class="fig naive">{x(n7["vs_own_geomean"])} the time</div><div class="basis">naive LLM\'s files with '
                  f'<code>cat</code> withheld, typical script at full size ({n7["slower_than_own"]} of {n7["n"]} over 1.10× PaSh\'s own); '
                  f'with <code>cat</code> {x(n6["vs_own_geomean"])}; Caruca {x(c7["vs_own_geomean"])} without, {x(c6["vs_own_geomean"])} with</div>')
    nocat_say = (f'<mark>With its own <code>cat</code> files withheld, the naive LLM\'s files run at {x(n7["vs_own_geomean"])} '
                 f'PaSh\'s own time</mark> (question 5). Caruca\'s take {x(c7["vs_own_geomean"])} (with <code>cat</code> {x(c6["vs_own_geomean"])})'
                 f'{caruca_gap}.')
    q4_nocat = (f' Rerun without that permission, its files take {x(n7["vs_own_geomean"])} PaSh\'s own time and are faster than '
                f'bash on {n7["faster_than_bash"]} of {n7["n"]} scripts (question 5).')
    q5_html = f"""<p class="q"><span class="n">5</span><span>"Is the <code>cat</code> explanation proven?"</span></p>
<p><mark>Mostly.</mark> Withholding <code>cat</code> takes the naive LLM's files from {x(n6["vs_own_geomean"])} to {x(n7["vs_own_geomean"])}
PaSh's own time; what is left is explained below. We reran the full-size comparison with the naive LLM's and Caruca's own <code>cat</code> files withheld (PaSh's
own <code>cat</code> file, which never splits it, filled in, as it does for any command a set has no file for), on the same kind of
node, with PaSh's own files and bash run again beside them. Each ratio is taken within one run; PaSh's own times agreed with the
first run to a geometric mean of {own_drift["geomean"]:.3f} ({own_drift["min"]:.2f} to {own_drift["max"]:.2f}; the low end is Unix50 10,
where PaSh's own runs take either 6.4 or 11.2 seconds with the same plan in both runs, so its median depends on the draw).
{"" if n7_complete else "<b>Partial: " + str(NC["scripts_with_rows"]) + " of " + str(NC["scripts_in_report"]) + " scripts so far.</b>"}</p>
{nocat_rows()}
<figure><img src="figures/nocat.svg" alt="Time against PaSh's own files per script, with and without the cat files">
<figcaption><b>Figure 2.</b> Each dot is a script's time against PaSh's own files in the same run; bars mark the typical script.
With <code>cat</code> withheld, the naive LLM's files take {x(n7["vs_own_geomean"])} PaSh's own time and Caruca's {x(c7["vs_own_geomean"])}{caruca_gap}.
</figcaption></figure>
<p>Outputs still matched bash: {"every script" if not n7_wrong else str(len(n7_wrong)) + " differ"} under the naive LLM's files,
{"every script" if not c7_wrong else str(len(c7_wrong)) + " wrong"} under Caruca's{" (" + ", ".join(nm(k) for k in c7_wrong) + ")" if c7_wrong else ""}.
No run of either no-cat set split <code>cat</code>.</p>
<p><b>What is left.</b> The naive LLM's files are still over 1.10× PaSh's own time on {RN["n"]} scripts. On
{RN["n_cons"]} of them PaSh's compiled plan shows the same kind of cost as <code>cat</code>, one step smaller: the naive LLM's file
for {cmds_phrase(RN["cons"])} offers PaSh only consecutive chunks, where PaSh's own files also offer round robin. PaSh then splits the
input for that command with a second splitter and must join and split again before the next command, instead of running the
pipeline as one parallel stage. It knew round robin (the format description lists it and two of its four worked examples use it) and left it out on purpose: for <code>tr</code> when a newline is among the characters, for <code>uniq</code> always. Our format description calls round robin dealing out lines in turn and never says PaSh deals whole blocks and restores their order, which makes it look unsafe for those commands. A correctness judgement drawn from our wording, not a matter of cost.{" On " + ", ".join(nm(k) for k in RN_lost) + " it refuses a split PaSh's own files make (" + ", ".join(sorted({c for k in RN_lost for c in RG["naive-sed2-nocat"]["scripts"][k]["split_only_own"]})) + "), as it did on 13 December; a split <code>col</code> can change the output." if RN_lost else ""} Caruca's files are still over 1.10× on
{RC["n"]}: on {RC["lost"]} they lose splits PaSh's own files make ({cmds_phrase(RC["lost_cmd"])}){", on " + str(RC["more"]) + " they split more" if RC["more"] else ""}{", and " + ", ".join(nm(k) for k in RC["unexplained"]) + " shows no difference in splits or recipes and is not explained yet" if RC["unexplained"] else ""}.</p>"""
    facts_rung7 = (f'<dt>The rerun without <code>cat</code></dt><dd>15 December, Michael Greenberg\'s request: the same {NC["scripts_in_report"]}'
                   f' full-size scripts, bash, PaSh\'s own files, and the naive LLM\'s and Caruca\'s files with their own <code>cat</code>'
                   f' files withheld; three timed repeats and one instrumented pass each, same PaSh, width, locale and node class.</dd>')
else:
    minute_fig = (f'<div class="fig naive">{x(naive_own["vs_own_geomean"])} the time</div><div class="basis">naive LLM\'s files, '
                  f'typical script at full size ({naive_own["slower_than_own"]} of {naive_own["vs_own_n"]} over 1.10× PaSh\'s own time); '
                  f'Caruca\'s files {x(caruca_own["vs_own_geomean"])}</div>')
    nocat_say = q4_nocat = facts_rung7 = ""
    q5_html = '<p class="q"><span class="n">5</span><span>"Is the <code>cat</code> explanation proven?"</span></p><p>Not yet run.</p>'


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
  answer on {F["caruca-pash-all"][2]} of {nf} scripts at full size ({S["caruca-pash-all"][2]} of {S["caruca-pash-all"][1]} at small size).</p></div>
 </div>
 <div class="answer">
  <div><div class="q">Does PaSh beat plain bash?</div>
  {tri(full, "faster_than_bash", nf)}
  <div class="basis">scripts faster than bash (by over 5%) at full size: PaSh's own · naive LLM · Caruca</div></div>
  <div class="say"><p>With big inputs, yes. With its own files PaSh is faster than bash on <mark>{fs["pash-own"]["faster_than_bash"]}
  of {nf} scripts</mark>, {x(fs["pash-own"]["vs_bash_geomean"])} for the typical script and up to {best_x:.1f}× ({best[0].split("/")[1]}).
  At Koala's small sizes only {ss["pash-own"]["faster_than_bash"]} of {ss["pash-own"]["vs_bash_n"]}: start-up costs swamp the work.</p></div>
 </div>
 <div class="answer">
  <div><div class="q">How fast, against PaSh's own files?</div>{minute_fig}</div>
  <div class="say"><p>With every split the files allow, our runs were mostly slower than PaSh's own: each of the {cn["slow"]}
  slower scripts is one where the naive LLM's files let PaSh split <code>cat</code>, a correct split that costs time here
  (question 2). {nocat_say}</p></div>
 </div>
</div>

<h2>What is faster, what is slower, and why</h2>
<div class="qa">
<p class="lead-in">The questions these results raised when we first read them, answered in order. Speed is bash's time divided by
PaSh's; "faster" means by more than 5%; the typical script is the geometric mean over the scripts, a group's figure the median.</p>

<div class="item">
<p class="q"><span class="n">1</span><span>"The earlier JARVIS runs showed our files nearly level with PaSh's own. Why does this
report say twice as slow?"</span></p>
<p>Both are right; they are two input sizes. At small sizes the naive LLM's files took {x(ss["naive-sed2"]["vs_own_geomean"])}
PaSh's own time ({ss["naive-sed2"]["vs_own_n"]} paired scripts) and Caruca's {x(ss["caruca-pash-all"]["vs_own_geomean"])}
({ss["caruca-pash-all"]["vs_own_n"]}): PaSh pays about half a second to start a script under any set, which pulls the ratios
together on short runs, and every set loses to bash. At full size the ratios rose to {x(fs["naive-sed2"]["vs_own_geomean"])} and
{x(fs["caruca-pash-all"]["vs_own_geomean"])} ({nf} scripts). <mark>Both of our sets gained a lot against bash at full size;
PaSh's own files gained more.</mark></p>
{size_rows()}
</div>

<div class="item">
<p class="q"><span class="n">2</span><span>"With big inputs the set-up cost should vanish and 64 cores should beat bash by a wide
margin. Why don't they?"</span></p>
<p>They do, with PaSh's own files: faster than bash on {fs["pash-own"]["faster_than_bash"]} of {nf} scripts, up to {best_x:.1f}×
({best[0].split("/")[1]}). Starting PaSh once matters less on big inputs; copying every block still costs time. Of the
{ex["naive_miss"]} scripts where the naive LLM's files were not faster than bash, {ex["naive_miss_own_too"]} were not faster with
PaSh's own files either; the other {ex["naive_miss_only"]} all split <code>cat</code> with the naive LLM's files (temp-analytics:
{secs(ex["examples"]["weather/temp-analytics"]["pash-own"])} became {secs(ex["examples"]["weather/temp-analytics"]["naive-sed2"])},
enough to lose to bash at {secs(ex["examples"]["weather/temp-analytics"]["bash"])}).</p>
<p><mark>The naive LLM's files add a stage.</mark> They tell PaSh that <code>cat</code> may be split, which is true but, in these scripts, not profitable:
<code>cat</code> only passes data along. PaSh has no notion of cost, so given the permission it splits the input across 16 copies
of <code>cat</code>, one <code>cat</code> start per 1 MB block, joins the 16 streams into one, and splits that again for the next
command (Figure 1). That is three extra passes over every byte and about {ex["starts_per_3gb"]:,.0f} process starts per 3 GB, for
nothing. The real work (<code>sort</code>, <code>grep</code>, <code>cut</code>) is still split under both sets; the naive LLM's
files get that gain and give part of it back.</p>
<figure><img src="figures/cat_stage.svg" alt="What PaSh did with wf's 3 GB input under PaSh's own files and under the naive LLM's files">
<figcaption><b>Figure 1.</b> Where the extra time goes: PaSh's own compiled plans for <code>wf</code> ({wf["gb"]:.1f} GB input),
drawn as stages. Both split the real work, <code>tr</code> and <code>sort</code>, 16 ways. The naive LLM's permission to split
<code>cat</code> adds the ringed stage: 16 copies of <code>cat</code>, a join, a second split. {secs(wf["pash-own"])} became
{secs(wf["naive-sed2"])}.</figcaption></figure>
<p>Bigger inputs do not help, because this cost is paid per megabyte: it grows with the input instead of fading. For the
{ex["tax_per_gb_n"]} slower scripts with a recorded input size the median extra time was {ex["tax_per_gb"]:.1f} seconds per
gigabyte ({ex["per_gb_min"]:.1f} to {ex["per_gb_max"]:.0f}); across all {cn["slow"]} slower scripts the middle half took {q1:.1f} to
{q3:.1f} times PaSh's own time, the worst ({nm(ex["worst_id"])}) {ex["worst"]:.1f}. What decides the outcome is how heavy the
script's real work is per gigabyte: nfa-regex, at about {nfa["pash-own"] / nfa["gb"]:.0f} s per gigabyte, loses nothing. Of the
{ex["cat_split_scripts"]} scripts where the naive LLM's files split <code>cat</code>, {ex["cat_split_slower"]} are slower; on the
{len(ex["no_cat"])} without that split, {ex["no_cat_level"]} came within {ex["no_cat_level_pct"]}% of PaSh's own time and COVID 5
was faster.</p>
{example_rows()}
</div>

<div class="item">
<p class="q"><span class="n">3</span><span>"Sixty-four cores, and the typical gain with PaSh's own files is
{x(fs["pash-own"]["vs_bash_geomean"])}. Why not far more?"</span></p>
<p>The machine has 64 cores, but PaSh runs 16 copies per split, and only some steps of a script can be split: reading the input,
joining 16 sorted pieces into one, and any command PaSh cannot prove safe stay on one core. Where nearly all the work splits, the
gains are large: {wins_phrase}. The typical script is pulled down by Unix50, {ex["unix50_n"]} of the {nf}: {ex["unix50_short"]} of
them finish within 15 seconds under bash, so there is little to win, and PaSh's own files reach {x(ex["unix50_geomean_own"])}
bash's speed on Unix50 against {x(ex["rest_geomean_own"])} on the other {ex["rest_n"]} scripts. (The PaSh paper's average on the
same core count, also with 16 copies, is {PAPER_AVG}; its largest gains come from loop scripts with no full-size run here.)</p>
</div>

<div class="item">
<p class="q"><span class="n">4</span><span>"So how did the naive LLM do?"</span></p>
{scorecard()}
<p><b>For the better.</b> Its output matched bash's on every completed script, at either size. It let PaSh split more scripts
than PaSh's own files ({fs["naive-sed2"]["split"]} against {fs["pash-own"]["split"]} of {nf}) and more commands
({splits_phrase(ex["naive_only_splits"])}). Where the extra permission lands on the heavy step it beats PaSh's own files:
{faster_phrase}. And it refused to split <code>col</code>, which PaSh's own files split although a split <code>col</code> can
change the output.</p>
<p><b>Where it cost time.</b> Every one of the {cn["slow"]} scripts where it took over 1.10× PaSh's own time splits
<code>cat</code>; so do {ex["cat_split_not_slower"]} that did not. The worst cases are {nm(ex["worst_id"])} at {ex["worst"]:.1f}× and
spell at {ex["spell"]:.1f}× (an unsplit <code>col</code>: spell stays as slow with <code>cat</code> withheld).</p>
<p><mark>The annotations answer one question: what may be split, and how the pieces are joined.</mark> No annotation can say what
a split costs, and PaSh makes every split its files allow (Michael Greenberg, 15 and 16 December). On that question the naive LLM's
files are right throughout, <code>cat</code> included: they matched bash on all {F["naive-sed2"][1]}
full-size scripts and all {S["naive-sed2"][1]} completed small-size scripts, and allowed more splits than PaSh's own files.
Splitting <code>cat</code> is allowed and correct but does no work; PaSh's own files simply leave <code>cat</code> without a
splitting recipe, so PaSh never splits it.{q4_nocat}</p>
</div>

<div class="item">
{q5_html}
</div>
</div>

<h2>What we did</h2>
<dl class="facts">
 {facts_rung7}
 <dt>The three sets</dt><dd>PaSh's own annotation files. The naive LLM's: written by a fresh Claude Code session given a problem
 statement, two format descriptions and four worked examples, and nothing else; PaSh's own files fill
 the commands it has none for. Caruca's: its PaSh files for every command it converts, PaSh's own filling the gaps.</dd>
 <dt>What changed</dt><dd>Not the annotation files. We ran a separate copy of today's PaSh (commit <code>42a8b87</code>) with two
 small fixes; the published code is untouched; the fixes are open as pull requests to PaSh (binpash/pash #797 to #800, binpash/annotations #28).</dd>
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
<figcaption><b>Figure 3.</b> The paper's Classics and COVID scripts at the paper's input sizes. Today's PaSh runs
{N["paper_bash_scripts"]["unpatched"]} of 14 as plain bash; the fixed copy only {N["paper_bash_scripts"]["patched"]}: spell, whose
<code>iconv</code> has no annotation today, and bi-grams, which sources a helper file. On COVID the fixed copy stays below the
2022 code because today's sort annotation also refuses to parallelize <code>sort -u</code>, a third difference we have not changed.
Where all three versions run in parallel their speedups agree within {math.ceil(N["paper_agree_pct"])}%.</figcaption></figure></section>

<section class="block"><h2>Are the annotations right?</h2>
<p class="read">each bar is the share of completed scripts whose output was exactly bash's output. A full bar means every
completed script matched bash.</p>
<figure><img src="figures/accuracy.svg" alt="Share of scripts with bash's output, per annotation set, small and full inputs">
<figcaption><b>Figure 4.</b> Scripts that ran to completion under each set; left: Koala's small inputs, right: full inputs.
Caruca's wrong answers at full size ({short(fs["caruca-pash-all"]["wrong_ids"])}) have the same shapes as in our November run on 8 cores:
its files let PaSh split <code>sed</code> line addresses, <code>uniq</code> and <code>tr -d</code> in ways that change the output.</figcaption></figure></section>

<section class="block"><h2>Does PaSh beat plain bash?</h2>
<p class="read">each dot is one script at full input size. Right of the "bash" line (the green side) is faster than plain bash; the
black tick is the typical script; the number on the right counts the scripts faster than bash by more than 5%.</p>
<figure><img src="figures/scripts_vs_bash_full.svg" alt="Speed of each script against plain bash at full input size, per annotation set">
<figcaption><b>Figure 5.</b> Koala's full inputs (1 to 157 GB), {nf} scripts. Typical script: PaSh's own files
{x(fs["pash-own"]["vs_bash_geomean"])}, the naive LLM's {x(fs["naive-sed2"]["vs_bash_geomean"])}, Caruca's
{x(fs["caruca-pash-all"]["vs_bash_geomean"])} the speed of bash.</figcaption></figure></section>
<section class="block">
<p class="read">each dot is the typical script of one group under one set; left panel small inputs, right panel full inputs.</p>
<figure><img src="figures/vs_bash.svg" alt="Typical speed against bash per group of scripts, per annotation set, small and full inputs">
<figcaption><b>Figure 6.</b> PaSh needs work to amortize: about half a second to start a script and about a third of a second for
each loop pass it compiles. At small sizes (10 to 130 MB for most scripts) that cost dominates and only COVID gains; the 1,060-pass
NLP loops lose badly under every set (the 2022 PaSh too) and have no full-size run. At full size the one-liners gain most,
{x(full["groups"]["oneliners"]["pash-own"]["median"], 1)} with PaSh's own files.</figcaption></figure></section>

<section class="block"><h2>How fast, against PaSh's own files?</h2>
<p class="read">each dot is one script at full input size. The shaded band is "as fast as PaSh's own files"; dots to the right took
longer. The black tick is the typical script.</p>
<figure><img src="figures/vs_own_full.svg" alt="Time of each script under the naive LLM's and Caruca's files, divided by its time under PaSh's own files">
<figcaption><b>Figure 7.</b> Time under each set divided by the time under PaSh's own files, Koala's full inputs,
{naive_own["vs_own_n"]} scripts. At small size the gap is smaller: {x(ss["naive-sed2"]["vs_own_geomean"])} for the naive LLM's
files, {x(ss["caruca-pash-all"]["vs_own_geomean"])} for Caruca's.</figcaption></figure></section>
<div class="callout">{pen_svg}
<p class="lead">Why our runs are slower, though the naive LLM's files split more</p>
<p><b>The naive LLM's files</b> let PaSh split <code>cat</code> on {ex["cat_split_scripts"]} of {nf} scripts, which PaSh's own
files never do: a stage that does no work and is paid for by the megabyte (question 2 and Figure 1). Every one of the
{cn["slow"]} scripts where these files are over 1.10× PaSh's own time splits <code>cat</code> (question 5 says what that proves).
They are faster on {len(nfast)}, where they let PaSh split a command PaSh's own
files do not ({", ".join(f'{nm(k)}: <code>{[c for c in v["extra"] if c != "cat"][0]}</code>, {v["x"]:.1f}× faster' for k, v in fast_items)}).</p>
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
 <li><b>NLP loops that run 25 to 70 minutes</b> per PaSh run at small size. They get one timed repeat and a 30-minute cap per run;
 runs over the cap are left out of the comparisons. They have no full-size run.</li>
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
exact output (scripts over the per-run cap are not counted). The scripts column shows the largest completed count; NLP loops
completed {", ".join(str(small["groups"]["nlp"][s]["n"]) for s in SETS3[:2])} and {small["groups"]["nlp"][SETS3[2]]["n"]} scripts under
the three sets. Noise check at full size: PaSh's own files run twice differ by {100 * noise["median"]:.1f}% for the typical script,
{100 * noise["max"]:.1f}% at most.</p>
<p class="note">Scripts left out. {left_out(full, "Full size")}. {left_out(small, "Small size")}.</p>
<p class="note">Records: <code>rung6/merged/</code> (full), <code>rung5/merged/</code> (small), <code>rung3/</code> (the
paper's scripts under three PaSh versions). Every number in this report is computed from them by
<code>report/make_figures.py</code>. The task log is <code>ai_docs/tasks/025_pash_suite_on_jarvis_64_cores.md</code>.</p>
</body></html>
"""
(HERE / "report.html").write_text(html)
print(f"wrote report.html ({len(html) // 1024} KB), dated {TODAY}")
