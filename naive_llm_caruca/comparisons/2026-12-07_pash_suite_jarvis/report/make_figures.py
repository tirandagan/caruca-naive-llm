#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""make_figures.py -> report/figures/*.svg and report/numbers.json

Every number the task 025 report quotes, and its four charts, from the records:
  small size  rung5/merged/results_all.jsonl          (79 Koala scripts, Koala --small inputs)
  full size   rung6/merged/results_all.jsonl          (Koala --full inputs; used when present)
  paper       rung2/2026-12-08_221413_1321705 (unpatched), rung3/*_1325562_fixed (patched),
              rung3/2026-12-08_142825_1321220 + the spell redo (2022 branch), rung3/paper_data_final.csv (the paper)
Run with the repo's virtual environment:  .venv/bin/python <this file>
Charts: one colour per annotation source (DESIGN.md), one annotation ink for the sketch-style circles and arrows the
brief asks for. Deterministic: every wobble comes from a fixed seed."""
import csv, json, math, statistics
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
import numpy as np

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent
REPO = RUNS.parents[2]
FIG = HERE / "figures"; FIG.mkdir(exist_ok=True)
for f in ("LexendDeca-Regular.ttf", "LexendDeca-SemiBold.ttf", "LexendDeca-Bold.ttf"):
    font_manager.fontManager.addfont(str(REPO / "scripts/md-to-pdf/fonts" / f))
plt.rcParams.update({"font.family": "Lexend Deca", "font.size": 8.6, "svg.fonttype": "path", "axes.edgecolor": "#D0D7DE",
                     "axes.linewidth": 0.8, "xtick.color": "#475569", "ytick.color": "#374151", "text.color": "#0B1F33",
                     "axes.labelcolor": "#475569", "xtick.major.size": 0, "ytick.major.size": 0, "axes.spines.top": False,
                     "axes.spines.right": False})
INK, GRAY6, GRAY5, RULE, TINT = "#0B1F33", "#475569", "#616B73", "#E5E7EB", "#F1F5F9"
SRC = {"pash-own": "#4a4a4a", "naive-sed2": "#2563EB", "caruca-pash-all": "#e8622b"}
NAME = {"pash-own": "PaSh's own files", "naive-sed2": "Naive LLM's files", "caruca-pash-all": "Caruca's files"}
PEN = "#C8102E"          # the annotation ink: sketch circles, arrows and their notes, nothing else
SETS = ["pash-own", "naive-sed2", "caruca-pash-all"]
CAP = 1799.0              # a run at or above this many seconds hit a per-run cap (30 min at small size)
DPI = 100


# ------------------------------------------------------------------ records
def jl(p):
    return [json.loads(l) for l in open(p) if l.strip()] if Path(p).exists() else []


def plain_by_script(path):
    by = defaultdict(lambda: defaultdict(list))
    for r in jl(path):
        if r.get("mode") == "plain":
            by[r["id"]][r["set"]].append(r)
    return by


def capped(rows, cap):
    return any(r.get("state") == "timed out" or r["seconds"] >= cap for r in rows)


def summarise(path, cap):
    """Per-set accuracy and speed from one merged results_all.jsonl."""
    by = plain_by_script(path)
    # unusable: bash itself never did the script's work (over the cap, a command missing, a file or folder of its own missing
    # because our replay skipped the group launcher's mkdir or Koala's input generator left it empty, diff out of memory)
    broken = ("No such file or directory", "memory exhausted")
    unusable = sorted(s for s, d in by.items() if capped(d["bash"], cap) or any(r.get("rc") == 127 for r in d["bash"])
                      or any(b in (r.get("stderr") or "") for r in d["bash"] for b in broken))
    def why(d):
        e = " ".join(r.get("stderr") or "" for r in d["bash"])
        if capped(d["bash"], cap): return f"bash itself ran over the {cap / 60:.0f}-minute cap"
        if any(r.get("rc") == 127 for r in d["bash"]): return "a program it needs is not installed on the cluster"
        if "memory exhausted" in e: return "diff ran out of memory under bash"
        return "a folder or input file of its own was missing, so bash never did the work"
    out = {"scripts": len(by), "unusable": unusable, "unusable_why": {s: why(by[s]) for s in unusable}, "sets": {}, "groups": {},
           "per_script": {}}
    for s in SETS + ["pash-own-copy"]:
        fin = wrong = cap_n = split = 0; wrong_ids = []
        for sid, d in by.items():
            if sid in unusable or not d.get(s):
                continue
            if capped(d[s], cap):
                cap_n += 1; continue
            fin += 1
            split += d[s][0]["state"] == "split"
            if not all(r["same_as_bash"] for r in d[s]):
                wrong += 1; wrong_ids.append(sid)
        out["sets"][s] = {"finished": fin, "right": fin - wrong, "wrong": wrong, "wrong_ids": sorted(wrong_ids),
                          "over_cap": cap_n, "split": split}
    for sid, d in by.items():
        if sid in unusable:
            continue
        bm = statistics.median(r["seconds"] for r in d["bash"])
        row = {"group": sid.split("/")[0], "bash": bm}
        for s in SETS + ["pash-own-copy"]:
            if d.get(s) and not capped(d[s], cap):
                row[s] = statistics.median(r["seconds"] for r in d[s])
        out["per_script"][sid] = row
    for s in SETS:
        ratios = [r[s] / r["pash-own"] for r in out["per_script"].values() if s in r and "pash-own" in r]
        vs_bash = [r["bash"] / r[s] for r in out["per_script"].values() if s in r]
        out["sets"][s].update({"vs_own_geomean": statistics.geometric_mean(ratios) if ratios else None,
                               "vs_own_n": len(ratios),
                               "slower_than_own": sum(x > 1.1 for x in ratios), "faster_than_own": sum(x < 1 / 1.1 for x in ratios),
                               "vs_bash_geomean": statistics.geometric_mean(vs_bash) if vs_bash else None,
                               "faster_than_bash": sum(x > 1.05 for x in vs_bash), "vs_bash_n": len(vs_bash)})
    dev = [abs(r["pash-own-copy"] / r["pash-own"] - 1) for r in out["per_script"].values() if "pash-own-copy" in r and "pash-own" in r]
    out["noise"] = {"median": statistics.median(dev), "max": max(dev), "n": len(dev)} if dev else None
    for sid, row in out["per_script"].items():
        row["split_commands"] = {s: sorted({c for r in by[sid].get(s, []) for c in (r.get("split_commands") or [])}) for s in SETS}
    groups = defaultdict(lambda: defaultdict(list))
    for r in out["per_script"].values():
        for s in SETS:
            if s in r:
                groups[r["group"]][s].append(r["bash"] / r[s])
    out["groups"] = {g: {s: {"median": statistics.median(v), "n": len(v), "faster": sum(x > 1.05 for x in v)} for s, v in d.items()}
                     for g, d in groups.items()}
    return out


def slow_causes(summ):
    """Why a set is slower than PaSh's own files, script by script: the commands it lets PaSh split that PaSh's own files do not
    (each split cat is a second stage of 16 copies, and PaSh's r_wrap starts bash and cat anew for every 1 MB block), and the
    commands PaSh's own files split that it does not."""
    out = {}
    for s in ("naive-sed2", "caruca-pash-all"):
        slow = [k for k, r in summ["per_script"].items() if s in r and r[s] / r["pash-own"] > 1.1]
        fast = [k for k, r in summ["per_script"].items() if s in r and r[s] / r["pash-own"] < 1 / 1.1]
        sc = {k: summ["per_script"][k]["split_commands"] for k in slow + fast}
        cat = [k for k in slow if "cat" in sc[k][s] and "cat" not in sc[k]["pash-own"]]
        sort_lost = [k for k in slow if "sort" in sc[k]["pash-own"] and "sort" not in sc[k][s]]
        out[s] = {"slow": len(slow), "cat_added": len(cat), "sort_lost": len(sort_lost), "either": len(set(cat) | set(sort_lost)),
                  "sort_lost_not_cat": len(set(sort_lost) - set(cat)), "cat_not_sort_lost": len(set(cat) - set(sort_lost)),
                  "faster": {k: {"x": summ["per_script"][k]["pash-own"] / summ["per_script"][k][s],
                                 "extra": sorted(set(sc[k][s]) - set(sc[k]["pash-own"]))} for k in fast}}
    return out


def paper_rows():
    def load(d):
        by = defaultdict(lambda: defaultdict(list))
        for r in jl(Path(d) / "results.jsonl"):
            if "error" in r or r.get("warmup"):
                continue
            by[r["id"]][r["mode"]].append(r)
        return by
    fixed = sorted(RUNS.glob("rung3/*_1325562_fixed"))
    v = {"unpatched": load(RUNS / "rung2/2026-12-08_221413_1321705"),
         "patched": load(fixed[0]) if fixed else {},
         "2022": load(RUNS / "rung3/2026-12-08_142825_1321220")}
    spell = load(RUNS / "rung3/2026-12-08_221414_1321709_spell")
    v["2022"]["osdi/oneliners-spell"] = spell["osdi/oneliners-spell"]
    paper = {}
    for g, s, mode, val in csv.reader(open(RUNS / "rung3/paper_data_final.csv")):
        if mode == "pash_jit":
            paper[(g, s)] = float(val)
    order = [("osdi/oneliners-nfa-regex", "Classics", "nfa-regex"), ("osdi/oneliners-sort", "Classics", "sort"),
             ("osdi/oneliners-top-n", "Classics", "top-n"), ("osdi/oneliners-wf", "Classics", "wf"),
             ("osdi/oneliners-spell", "Classics", "spell"), ("osdi/oneliners-diff", "Classics", "diff"),
             ("osdi/oneliners-bi-grams", "Classics", "bi-grams"), ("osdi/oneliners-set-diff", "Classics", "set-diff"),
             ("osdi/oneliners-sort-sort", "Classics", "sort-sort"), ("osdi/oneliners-shortest-scripts", "Classics", "shortest-scripts"),
             ("osdi/analytics-mts-1", "COVID-mts", "1"), ("osdi/analytics-mts-2", "COVID-mts", "2"),
             ("osdi/analytics-mts-3", "COVID-mts", "3"), ("osdi/analytics-mts-4", "COVID-mts", "4")]
    rows = []
    for sid, g, s in order:
        row = {"id": sid, "group": g, "script": s, "paper": paper.get((g, s))}
        for k, by in v.items():
            if not by or not by[sid]["pash"]:
                continue
            b, p = by[sid]["bash"], by[sid]["pash"]
            bm, pm = statistics.median(x["seconds"] for x in b), statistics.median(x["seconds"] for x in p)
            row[k] = {"speedup": bm / pm, "split": p[0]["state"] == "split", "right": all(x.get("same_as_bash") for x in p)}
        rows.append(row)
    return rows


# ------------------------------------------------------------------ sketch marks (display coordinates, seeded)
def _px(ax, x, y):
    return ax.transData.transform((x, y))


def sketch_ring(ax, x, y, rx_px, ry_px, seed, lw=1.5, loops=1.12):
    """A hand-drawn ring around a data point: one and a bit loops, gently uneven radius, slight tilt."""
    rng = np.random.default_rng(seed)
    cx, cy = _px(ax, x, y)
    t = np.linspace(0, 2 * np.pi * loops, 160)
    ph = rng.uniform(0, 2 * np.pi, 2)
    wob = 1 + 0.045 * np.sin(2 * t + ph[0]) + 0.03 * np.sin(3 * t + ph[1]) + np.linspace(0, 0.06, t.size)
    tilt = rng.uniform(-0.12, 0.12)
    xs, ys = rx_px * wob * np.cos(t), ry_px * wob * np.sin(t)
    X = cx + xs * math.cos(tilt) - ys * math.sin(tilt)
    Y = cy + xs * math.sin(tilt) + ys * math.cos(tilt)
    D = ax.transData.inverted().transform(np.column_stack([X, Y]))
    ax.add_line(Line2D(D[:, 0], D[:, 1], color=PEN, lw=lw, alpha=0.9, solid_capstyle="round", clip_on=False, zorder=7))


def sketch_arrow(ax, start, end, seed, bend=0.22, lw=1.3):
    """A slightly curved, slightly uneven arrow from start to end (data coordinates), head drawn as two strokes."""
    rng = np.random.default_rng(seed)
    p0, p2 = np.array(_px(ax, *start)), np.array(_px(ax, *end))
    d = p2 - p0; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-9)
    p1 = (p0 + p2) / 2 + n * bend * np.linalg.norm(d)
    t = np.linspace(0, 1, 60)[:, None]
    P = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2
    P += rng.normal(0, 0.35, P.shape) * np.sin(np.pi * t)
    inv = ax.transData.inverted()
    D = inv.transform(P)
    ax.add_line(Line2D(D[:, 0], D[:, 1], color=PEN, lw=lw, alpha=0.9, solid_capstyle="round", clip_on=False, zorder=7))
    tang = P[-1] - P[-4]; tang /= np.linalg.norm(tang) + 1e-9
    for a in (0.45, -0.45):
        R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        h = inv.transform([P[-1], P[-1] - 8 * (R @ tang)])
        ax.add_line(Line2D(h[:, 0], h[:, 1], color=PEN, lw=lw, alpha=0.9, solid_capstyle="round", clip_on=False, zorder=7))


def pen_note(ax, x, y, text, ha="left", va="center", size=8.2):
    ax.text(x, y, text, color=PEN, fontsize=size, fontweight=600, ha=ha, va=va, linespacing=1.25, zorder=6)


def finish(fig, name):
    fig.savefig(FIG / name, dpi=DPI, transparent=True)
    plt.close(fig)


# ------------------------------------------------------------------ chart 1: accuracy
def chart_accuracy(small, full):
    panels = [("Koala small inputs", small)] + ([("Koala full inputs", full)] if full else [])
    fig, axes = plt.subplots(1, len(panels), figsize=(6.6 if full else 6.2, 1.9), dpi=DPI, squeeze=False)
    fig.subplots_adjust(left=0.2, right=0.97, top=0.86, bottom=0.24, wspace=0.12)
    for k, (title, summ) in enumerate(panels):
        ax = axes[0][k]
        ys = [2, 1, 0]
        for y, s in zip(ys, SETS):
            st = summ["sets"][s]
            frac = st["right"] / st["finished"] if st["finished"] else 0
            ax.barh(y, 1, height=0.56, color=TINT, zorder=1)
            ax.barh(y, frac, height=0.56, color=SRC[s], zorder=2)
            ax.text(1.03, y, f"{st['right']} of {st['finished']}", va="center", ha="left", fontsize=8.6, fontweight=600, color=INK)
        ax.set_yticks(ys, [NAME[s] for s in SETS] if k == 0 else ["", "", ""])
        ax.set_xlim(0, 1.32); ax.set_ylim(-0.6, 2.6)
        ax.set_xticks([])
        ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False)
        ax.set_title(title, fontsize=8.6, color=GRAY6, loc="left", fontweight=600, pad=4)
        c = summ["sets"]["caruca-pash-all"]
        if c["wrong"]:
            frac = c["right"] / c["finished"]
            fig.canvas.draw()
            sketch_ring(ax, frac + (1 - frac) / 2, 0, 14, 12, seed=11 + k)
            pen_note(ax, frac + (1 - frac) / 2, -0.55, f"{c['wrong']} wrong answers", ha="center", va="top", size=7.8)
    finish(fig, "accuracy.svg")


# ------------------------------------------------------------------ chart 2: time against PaSh's own files
def chart_vs_own(summ, tag, fname):
    fig, ax = plt.subplots(figsize=(6.6, 2.1), dpi=DPI)
    lo, hi = 1 / 8, 8
    ax.axvspan(1 / 1.1, 1.1, color=TINT, zorder=0)
    ax.axvline(1, color="#9AA4AE", lw=0.8, zorder=1)
    rows = {"naive-sed2": 1, "caruca-pash-all": 0}
    rng = np.random.default_rng(7)
    for s, y in rows.items():
        xs = [r[s] / r["pash-own"] for r in summ["per_script"].values() if s in r and "pash-own" in r]
        xs = np.clip(xs, lo, hi)
        ax.scatter(xs, y + rng.uniform(-0.17, 0.17, len(xs)), s=13, color=SRC[s], alpha=0.75, lw=0, zorder=3)
        gm = summ["sets"][s]["vs_own_geomean"]
        ax.plot([gm, gm], [y - 0.3, y + 0.3], color=INK, lw=2.2, zorder=4, solid_capstyle="butt")
        ax.text(gm, y + 0.36, f"typical {gm:.2f}×", ha="center", va="bottom", fontsize=8.2, fontweight=600, color=INK)
    ax.set_xscale("log"); ax.set_xlim(lo, hi); ax.set_ylim(-0.6, 1.75)
    ticks = [0.125, 0.25, 0.5, 1, 2, 4, 8]
    ax.set_xticks(ticks, ["8× faster", "4×", "2×", "same", "2×", "4×", "8× slower"])
    ax.minorticks_off()
    ax.set_yticks([1, 0], [NAME["naive-sed2"], NAME["caruca-pash-all"]])
    ax.spines["left"].set_visible(False)
    ax.text(1, -0.56, "band: same speed as PaSh's own files, ±10%", ha="center", va="bottom", fontsize=7.4, color=GRAY6)
    fig.subplots_adjust(left=0.2, right=0.93, top=0.97, bottom=0.18)
    fig.canvas.draw()
    n = summ["sets"]["naive-sed2"]
    sketch_ring(ax, 2.1, 1, 52, 17, seed=23)
    sketch_arrow(ax, (3.9, 1.58), (3.0, 1.2), seed=5, bend=-0.3)
    pen_note(ax, 4.05, 1.6, f"slower on {n['slower_than_own']}\nof {n['vs_own_n']} scripts", va="center", size=7.8)
    finish(fig, fname)


# ------------------------------------------------------------------ chart 3: against bash, per group
GROUP_LABEL = {"oneliners": "One-liners", "unixfun": "Unix50", "covid": "COVID", "nlp": "NLP loops", "weather": "Weather",
               "analytics": "Log analytics"}


def chart_vs_bash(small, full):
    panels = [("Koala small inputs (10 MB to 3.6 GB)", small)] + ([("Koala full inputs (1 GB to 157 GB)", full)] if full else [])
    groups = ["covid", "weather", "analytics", "oneliners", "unixfun", "nlp"]
    fig, axes = plt.subplots(1, len(panels), figsize=(6.6, 2.8), dpi=DPI, squeeze=False, sharey=True)
    for k, (title, summ) in enumerate(panels):
        ax = axes[0][k]
        ax.axvspan(1, 40, color="#F3FAF5", zorder=0)
        ax.axvline(1, color="#9AA4AE", lw=0.9, zorder=1)
        for gi, g in enumerate(groups):
            y = len(groups) - 1 - gi
            for j, s in enumerate(SETS):
                v = summ["groups"].get(g, {}).get(s)
                if not v:
                    continue
                yy = y + (1 - j) * 0.22
                ax.plot([1, v["median"]], [yy, yy], color=SRC[s], lw=1.1, alpha=0.5, zorder=2)
                ax.scatter([v["median"]], [yy], s=22, color=SRC[s], zorder=3, lw=0)
        ax.set_xscale("log"); ax.set_xlim(1 / 40, 40); ax.minorticks_off()
        ax.set_xticks([1 / 20, 1 / 4, 1, 4, 20], ["20× slower", "4× slower", "bash", "4× faster", "20× faster"])
        ax.set_yticks(range(len(groups) - 1, -1, -1), [GROUP_LABEL[g] for g in groups])
        ax.spines["left"].set_visible(False)
        ax.set_title(title, fontsize=8.6, color=GRAY6, loc="left", fontweight=600, pad=4)
        ax.text(39, -0.75, "PaSh beats bash", ha="right", va="bottom", fontsize=7.6, color="#2F7A4A")
        ax.set_ylim(-0.8, len(groups) - 0.4)
    fig.subplots_adjust(left=0.13, right=0.98, top=0.9, bottom=0.14, wspace=0.08)
    fig.canvas.draw()
    ax = axes[0][0]
    cv = small["groups"]["covid"]["pash-own"]["median"]
    sketch_ring(ax, cv, 5.2, 18, 14, seed=31)
    if full:
        ax = axes[0][1]
        g = max(groups, key=lambda g: full["groups"].get(g, {}).get("pash-own", {}).get("median", 0))
        y = len(groups) - 1 - groups.index(g)
        sketch_ring(ax, full["groups"][g]["pash-own"]["median"], y + 0.2, 16, 12, seed=37)
    finish(fig, "vs_bash.svg")


def chart_scripts_vs_bash(summ, fname):
    """One dot per script: its speed against plain bash under each set (full inputs)."""
    fig, ax = plt.subplots(figsize=(6.6, 2.5), dpi=DPI)
    lo, hi = 1 / 40, 20
    ax.axvspan(1, hi, color="#F3FAF5", zorder=0)
    ax.axvline(1, color="#9AA4AE", lw=0.9, zorder=1)
    rng = np.random.default_rng(3)
    for s, y in zip(SETS, (2, 1, 0)):
        xs = np.clip([r["bash"] / r[s] for r in summ["per_script"].values() if s in r], lo * 1.15, hi)
        ax.scatter(xs, y + rng.uniform(-0.17, 0.17, len(xs)), s=13, color=SRC[s], alpha=0.75, lw=0, zorder=3)
        gm = summ["sets"][s]["vs_bash_geomean"]
        ax.plot([gm, gm], [y - 0.3, y + 0.3], color=INK, lw=2.2, zorder=4, solid_capstyle="butt")
        st = summ["sets"][s]
        ax.text(hi * 1.08, y, f"{st['faster_than_bash']} of {st['vs_bash_n']}", ha="left", va="center", fontsize=8.6, fontweight=600,
                color=INK)
    ax.text(hi * 1.08, 2.62, "faster", ha="left", va="center", fontsize=7.4, color=GRAY6)
    ax.set_xscale("log"); ax.set_xlim(lo, hi); ax.set_ylim(-0.6, 2.75); ax.minorticks_off()
    ax.set_xticks([1 / 32, 1 / 8, 1, 4, 16], ["32× slower", "8× slower", "bash", "4× faster", "16× faster"])
    ax.set_yticks([2, 1, 0], [NAME[s] for s in SETS])
    ax.spines["left"].set_visible(False)
    ax.text(hi * 0.95, -0.56, "PaSh beats bash", ha="right", va="bottom", fontsize=7.6, color="#2F7A4A")
    fig.subplots_adjust(left=0.2, right=0.88, top=0.97, bottom=0.14)
    fig.canvas.draw()
    best = max(summ["per_script"].items(), key=lambda kv: kv[1]["bash"] / kv[1]["pash-own"])
    bx = best[1]["bash"] / best[1]["pash-own"]
    sketch_ring(ax, bx, 2, 11, 10, seed=41)
    sketch_arrow(ax, (bx * 0.42, 2.62), (bx * 0.8, 2.2), seed=9, bend=0.25)
    pen_note(ax, bx * 0.40, 2.62, f"{best[0].split('/')[1]}: {bx:.1f}×", ha="right", va="center", size=7.8)
    finish(fig, fname)


# ------------------------------------------------------------------ chart 4: the fix, on the paper's own scripts
def chart_fix(rows):
    fig, ax = plt.subplots(figsize=(6.6, 3.8), dpi=DPI)
    n = len(rows)
    ax.axvline(1, color="#9AA4AE", lw=0.9, zorder=1)
    ax.axvspan(1, 20, color="#F3FAF5", zorder=0)
    for i, r in enumerate(rows):
        y = n - 1 - i
        if r.get("paper"):
            ax.plot([r["paper"]] * 2, [y - 0.28, y + 0.28], color=GRAY5, lw=1.1, zorder=2)
        u, p, o = r.get("unpatched"), r.get("patched"), r.get("2022")
        if u and p:
            ax.plot([u["speedup"], p["speedup"]], [y, y], color=INK, lw=0.9, alpha=0.35, zorder=2)
        if o:
            ax.scatter([o["speedup"]], [y], marker="D", s=20, facecolor="#C9D1D9", edgecolor="#8B96A2", lw=0.6, zorder=3)
        if u:
            ax.scatter([u["speedup"]], [y], s=26, facecolor="white", edgecolor="#8B96A2", lw=1.0, zorder=4)
        if p:
            ax.scatter([p["speedup"]], [y], s=30, color=INK, zorder=5, lw=0)
    ax.set_xscale("log"); ax.set_xlim(0.6, 20); ax.minorticks_off()
    ax.set_xticks([1, 2, 4, 8, 16], ["bash", "2×", "4×", "8×", "16×"])
    ax.set_yticks(range(n - 1, -1, -1), [("COVID " + r["script"]) if r["group"] == "COVID-mts" else r["script"] for r in rows])
    ax.spines["left"].set_visible(False)
    ax.set_ylim(-0.7, n - 0.3)
    handles = [Line2D([], [], marker="o", ls="", markerfacecolor="white", markeredgecolor="#8B96A2", label="today's PaSh"),
               Line2D([], [], marker="o", ls="", color=INK, label="our fixed PaSh"),
               Line2D([], [], marker="D", ls="", markerfacecolor="#C9D1D9", markeredgecolor="#8B96A2", label="PaSh as published in 2022"),
               Line2D([], [], marker="|", ls="", color=GRAY5, markersize=9, label="the paper's number")]
    ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=4, frameon=False, fontsize=7.6,
              handletextpad=0.3, columnspacing=0.9, borderaxespad=0.2)
    fig.subplots_adjust(left=0.2, right=0.98, top=0.92, bottom=0.07)
    fig.canvas.draw()
    for i, r in enumerate(rows):
        u, p = r.get("unpatched"), r.get("patched")
        if u and p and not u["split"] and p["split"]:
            sketch_ring(ax, p["speedup"], n - 1 - i, 11, 9, seed=100 + i, lw=1.2)
    i_sp = next(i for i, r in enumerate(rows) if r["script"] == "spell")
    pen_note(ax, 0.66, n - 1 - i_sp + 0.02, "still bash", va="center", size=7.6)
    i_bg = next(i for i, r in enumerate(rows) if r["script"] == "bi-grams")
    pen_note(ax, 0.66, n - 1 - i_bg + 0.02, "still bash", va="center", size=7.6)
    finish(fig, "fix.svg")


# ------------------------------------------------------------------ the question-and-answer section (2026-12-13)
def explain(summ):
    """The facts behind the report's "what is faster, what is slower, and why": the naive LLM's permission to split cat, what
    it costs per gigabyte of input, the scripts without it (the control), where its other permissions win, and why 64 cores
    give the typical script only 1.5x. Input sizes come from the merged invocations (recorded for the one-file groups only)."""
    ps = summ["per_script"]
    size = {r["id"]: r.get("input_bytes") for r in jl(RUNS / "rung6/merged/invocations.jsonl")}
    both = {k: r for k, r in ps.items() if "naive-sed2" in r and "pash-own" in r}

    def extra(r):  # the commands the naive LLM's files let PaSh split that PaSh's own files do not
        return sorted(set(r["split_commands"]["naive-sed2"]) - set(r["split_commands"]["pash-own"]))

    ratio = {k: r["naive-sed2"] / r["pash-own"] for k, r in both.items()}
    cat = sorted(k for k, r in both.items() if "cat" in extra(r))
    slow_cat = [k for k in cat if ratio[k] > 1.1]
    per_gb = {k: (both[k]["naive-sed2"] - both[k]["pash-own"]) / (size[k] / 1e9) for k in slow_cat if size.get(k)}
    no_cat = {k: ratio[k] for k in both if k not in cat}
    level = [v for v in no_cat.values() if 1 / 1.1 <= v <= 1.1]
    examples = {}
    for k in ("oneliners/wf", "covid/1", "weather/temp-analytics", "oneliners/nfa-regex"):
        if k in both:
            r, gb = both[k], size[k] / 1e9 if size.get(k) else None
            examples[k] = {"bash": r["bash"], "pash-own": r["pash-own"], "naive-sed2": r["naive-sed2"], "extra": extra(r),
                           "gb": gb, "work_per_gb": r["pash-own"] / gb if gb else None}
    wins = sorted(((r["bash"] / r["pash-own"], k) for k, r in ps.items() if "pash-own" in r), reverse=True)[:5]
    u50 = [r for r in ps.values() if r["group"] == "unixfun" and "pash-own" in r]
    rest = [r for r in ps.values() if r["group"] != "unixfun" and "pash-own" in r]
    own_only = Counter(c for r in both.values() for c in set(r["split_commands"]["pash-own"]) - set(r["split_commands"]["naive-sed2"]))
    # the naive LLM's files not faster than bash (the 5% cutoff the counts use): how many of those PaSh's own files miss too
    miss = [k for k, r in both.items() if r["bash"] / r["naive-sed2"] <= 1.05]
    miss_only = [k for k in miss if both[k]["bash"] / both[k]["pash-own"] > 1.05]
    wf_extra = both["oneliners/wf"]["naive-sed2"] - both["oneliners/wf"]["pash-own"]
    return {"tax_per_gb": statistics.median(per_gb.values()), "tax_per_gb_n": len(per_gb), "per_gb": per_gb,
            "per_gb_min": min(per_gb.values()), "per_gb_max": max(per_gb.values()),
            "naive_miss": len(miss), "naive_miss_own_too": len(miss) - len(miss_only), "naive_miss_only": len(miss_only),
            "naive_miss_only_cat": sum(1 for k in miss_only if k in cat), "cat_split_not_slower": len(cat) - len(slow_cat),
            "unix50_geomean_own": statistics.geometric_mean(r["bash"] / r["pash-own"] for r in u50),
            "rest_geomean_own": statistics.geometric_mean(r["bash"] / r["pash-own"] for r in rest), "rest_n": len(rest),
            "wf_extra_s": wf_extra, "wf_extra_per_gb": wf_extra / (size["oneliners/wf"] / 1e9),
            "cat_split_scripts": len(cat), "cat_split_slower": len(slow_cat), "slower": sum(v > 1.1 for v in ratio.values()),
            "worst": max(ratio.values()), "worst_id": max(ratio, key=ratio.get), "spell": ratio.get("oneliners/spell"),
            "cat_slow_quartiles": statistics.quantiles([ratio[k] for k in slow_cat], n=4),
            "no_cat": no_cat, "no_cat_level": len(level),
            "no_cat_level_pct": math.ceil(max(abs(v - 1) for v in level) * 100) if level else 0,
            "examples": examples, "big_wins": [{"id": k, "x": v} for v, k in wins],
            "unix50_short": sum(r["bash"] <= 15 for r in u50), "unix50_n": len(u50),
            "naive_only_splits": dict(Counter(c for r in both.values() for c in extra(r)).most_common()),
            "own_only_splits": dict(own_only.most_common()), "starts_per_3gb": 3e9 / 1e6}


def chart_cat_stage(ex):
    """Where the extra time goes: what PaSh did with wf's input under PaSh's own files and under the naive LLM's, as its two
    compiled scripts show (rung5/*_r6-one-inst/logs/oneliners_wf__{pash-own,naive-sed2}__instrumented.log.gz). A sketch, not
    a chart: the boxes are PaSh's runtime stages, the lanes its 16 copies; the pen ring marks the stage only the naive LLM's
    files add."""
    wf = ex["examples"]["oneliners/wf"]
    fig, ax = plt.subplots(figsize=(6.6, 2.55), dpi=DPI)
    ax.set_xlim(-6, 100); ax.set_ylim(0, 100); ax.axis("off")  # room at the left for the row labels
    EDGE = "#C9D1D9"
    Y1, Y2 = 80, 22

    def box(x0, x1, y, text, sub=None, h=11, fc=TINT):
        ax.add_patch(Rectangle((x0, y - h / 2), x1 - x0, h, fc=fc, ec=EDGE, lw=0.8, zorder=2))
        ax.text((x0 + x1) / 2, y + (2.4 if sub else 0), text, ha="center", va="center", fontsize=7.4, fontweight=600,
                color=INK, zorder=3)
        if sub:
            ax.text((x0 + x1) / 2, y - 2.9, sub, ha="center", va="center", fontsize=6.3, color=GRAY6, zorder=3)

    def lanes(x0, x1, y, text, sub=None, n=4, h=4.4, g=1.0, label_x=None):
        top = y + (n * h + (n - 1) * g) / 2
        for i in range(n):
            yc = top - h / 2 - i * (h + g)
            ax.add_patch(Rectangle((x0, yc - h / 2), x1 - x0, h, fc="white", ec=EDGE, lw=0.8, zorder=2))
            ax.text((x0 + x1) / 2, yc, text, ha="center", va="center", fontsize=6.6, color=INK, zorder=3)
        ax.text(label_x if label_x is not None else (x0 + x1) / 2, top + 1.0, "16 copies" + (f", {sub}" if sub else ""),
                ha="center", va="bottom", fontsize=6.3, color=GRAY6)

    def arrow(x0, x1, y):
        ax.annotate("", xy=(x1, y), xytext=(x0, y), zorder=1,
                    arrowprops=dict(arrowstyle="-|>", color=GRAY5, lw=0.8, mutation_scale=7, shrinkA=0, shrinkB=0))

    for y, s in ((Y1, "pash-own"), (Y2, "naive-sed2")):
        ax.text(12.5, y, NAME[s], ha="right", va="center", fontsize=7.8, fontweight=600, color=SRC[s])
        box(14, 23, y, f"{wf['gb']:.1f} GB", "wf's input", fc="white")
        arrow(23, 27, y)
        box(27, 35, y, "split", "1 MB blocks")
        lanes(70, 79, y, "tr … sort")
        arrow(79, 82, y); box(82, 88, y, "join"); arrow(88, 91, y)
        ax.add_patch(Rectangle((91, y - 5.5), 9, 11, fc="white", ec=SRC[s], lw=1.0, zorder=2))
        ax.text(95.5, y, f"{wf[s]:.0f} s", ha="center", va="center", fontsize=8.6, fontweight=700, color=SRC[s], zorder=3)
    arrow(35, 70, Y1)
    arrow(35, 38, Y2)
    lanes(38, 45.5, Y2, "cat", "one cat start per block", label_x=51.5)  # the label sits inside the ring, over the join box
    arrow(45.5, 48.5, Y2); box(48.5, 55, Y2, "join"); arrow(55, 58, Y2); box(58, 65, Y2, "split", "again"); arrow(65, 70, Y2)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    fig.canvas.draw()
    ux = _px(ax, 1, 0)[0] - _px(ax, 0, 0)[0]
    uy = _px(ax, 0, 1)[1] - _px(ax, 0, 0)[1]
    sketch_ring(ax, 51.5, 23, 16 * ux, 17.5 * uy, seed=61, lw=1.4, loops=1.08)  # the added stage only; clear of the other boxes
    pen_note(ax, 51.5, 52, "does no work: cat only passes data along\n"
             f"3 extra passes over every byte, about {ex['starts_per_3gb']:,.0f} starts per 3 GB\n"
             f"wf: {ex['wf_extra_s']:.0f} s more for {wf['gb']:.1f} GB, about {ex['wf_extra_per_gb']:.0f} s per GB",
             ha="center", va="center", size=7.2)
    finish(fig, "cat_stage.svg")


# ------------------------------------------------------------------ main
# ------------------------------------------------------------------ chart: rung 7, the cat files withheld (task 026)
def chart_nocat(nc):
    """Time against PaSh's own files per script, with cat (13 December run) and with cat withheld (rung 7), each ratio taken
    within its own run. Only scripts present in both runs."""
    per = nc["per_script"]
    rows = [("naive-sed2", "r6", "Naive LLM, with cat", 3), ("naive-sed2-nocat", "r7", "Naive LLM, cat withheld", 2),
            ("caruca-pash-all", "r6", "Caruca, with cat", 1), ("caruca-pash-all-nocat", "r7", "Caruca, cat withheld", 0)]
    fig, ax = plt.subplots(figsize=(6.6, 2.5), dpi=DPI)
    lo, hi = 1 / 4, 8
    ax.axvspan(1 / 1.1, 1.1, color=TINT, zorder=0)
    ax.axvline(1, color="#9AA4AE", lw=0.8, zorder=1)
    rng = np.random.default_rng(17)
    both = [k for k, r in per.items() if r.get("naive-sed2-nocat") and r.get("pash-own")]
    gms = {}
    for s, run, label, y in rows:
        col = SRC[s.replace("-nocat", "")]
        if run == "r6":
            xs = [per[k]["r6_" + s] / per[k]["r6_pash-own"] for k in both if per[k].get("r6_" + s) and per[k].get("r6_pash-own")]
        else:
            xs = [per[k][s] / per[k]["pash-own"] for k in both if per[k].get(s)]
        if not xs:
            continue
        gm = statistics.geometric_mean(xs); gms[s] = gm
        xs = np.clip(xs, lo, hi)
        ax.scatter(xs, y + rng.uniform(-0.16, 0.16, len(xs)), s=12, color=col, alpha=0.32 if run == "r6" else 0.8, lw=0, zorder=3)
        ax.plot([gm, gm], [y - 0.3, y + 0.3], color=INK, lw=2.2, zorder=4, solid_capstyle="butt")
        ax.text(gm, y + 0.33, f"{gm:.2f}×", ha="center", va="bottom", fontsize=8.0, fontweight=600, color=INK)
    ax.set_xscale("log"); ax.set_xlim(lo, hi); ax.set_ylim(-1.0, 3.75)
    ax.set_xticks([0.25, 0.5, 1, 2, 4, 8], ["4× faster", "2×", "same", "2×", "4×", "8× slower"])
    ax.minorticks_off()
    ax.set_yticks([r[3] for r in rows], [r[2] for r in rows])
    ax.spines["left"].set_visible(False)
    ax.text(1, -0.98, f"time against PaSh's own files in the same run; {len(both)} scripts; band ±10%", ha="center",
            va="bottom", fontsize=7.4, color=GRAY6)
    fig.subplots_adjust(left=0.24, right=0.95, top=0.97, bottom=0.15)
    fig.canvas.draw()
    if "naive-sed2-nocat" in gms:
        sketch_ring(ax, gms["naive-sed2-nocat"], 2, 30, 15, seed=31)
        sketch_arrow(ax, (0.62, 2.5), (gms["naive-sed2-nocat"] * 0.88, 2.15), seed=9, bend=0.25)
        pen_note(ax, 0.3, 2.55, "cat withheld:\nlevel with PaSh's own" if gms["naive-sed2-nocat"] < 1.1
                 else f"cat withheld: {gms['naive-sed2-nocat']:.2f}×", va="center", size=7.8)
    finish(fig, "nocat.svg")


def main():
    small = summarise(RUNS / "rung5/merged/results_all.jsonl", 1799.0)
    full_path = RUNS / "rung6/merged/results_all.jsonl"
    full = summarise(full_path, 3599.0) if full_path.exists() else None
    paper = paper_rows()
    chart_accuracy(small, full)
    chart_vs_own(small, "small", "vs_own_small.svg")
    if full:
        chart_vs_own(full, "full", "vs_own_full.svg")
    chart_vs_bash(small, full)
    if full:
        chart_scripts_vs_bash(full, "scripts_vs_bash_full.svg")
    chart_fix(paper)
    ex = explain(full) if full else None
    if ex:
        chart_cat_stage(ex)
    nc_path = RUNS / "rung7/nocat_comparison.json"
    nc = json.loads(nc_path.read_text()) if nc_path.exists() else None
    if nc:
        chart_nocat(nc)
    def gm(rows, k):
        xs = [r[k]["speedup"] / r["paper"] for r in rows if r.get(k) and r.get("paper")]
        return statistics.geometric_mean(xs) if xs else None
    numbers = {"small": small, "full": full, "paper_rows": paper, "slow_causes": slow_causes(full or small), "explain": ex,
               "paper_share": {g: {k: gm([r for r in paper if r["group"] == g], k) for k in ("unpatched", "patched", "2022")}
                               for g in ("Classics", "COVID-mts")},
               "paper_bash_scripts": {k: sum(1 for r in paper if r.get(k) and not r[k]["split"]) for k in ("unpatched", "patched", "2022")}}
    # how far the three PaSh versions agree where all three ran a paper script in parallel (max speedup over min, as a percentage)
    three = ("unpatched", "patched", "2022")
    agree = [max(r[k]["speedup"] for k in three) / min(r[k]["speedup"] for k in three)
             for r in paper if all(r.get(k) and r[k]["split"] for k in three)]
    numbers["paper_agree_pct"] = (max(agree) - 1) * 100 if agree else None
    numbers["nocat"] = nc
    rg = RUNS / "rung7/residual_gap.json"
    numbers["residual"] = json.loads(rg.read_text()) if rg.exists() else None
    (HERE / "numbers.json").write_text(json.dumps(numbers, indent=1, sort_keys=True, default=str))
    s = small["sets"]
    print("small:", {k: (v["right"], v["finished"], round(v["vs_own_geomean"] or 0, 2), round(v["vs_bash_geomean"] or 0, 2)) for k, v in s.items() if k in SETS})
    print("unusable small:", small["unusable"])
    print("paper share:", {g: {k: round(v or 0, 2) for k, v in d.items()} for g, d in numbers["paper_share"].items()},
          "bash scripts:", numbers["paper_bash_scripts"])
    print("full present:", bool(full))
    if ex:
        print("explain:", {k: ex[k] for k in ("tax_per_gb", "tax_per_gb_n", "cat_split_scripts", "cat_split_slower", "slower",
                                                "worst", "worst_id", "no_cat", "no_cat_level", "no_cat_level_pct", "unix50_short",
                                                "unix50_n", "naive_only_splits", "own_only_splits")})


if __name__ == "__main__":
    main()
