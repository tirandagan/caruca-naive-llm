#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm analysis script: did PaSh run the parallel scripts it compiled?
# Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""Did PaSh run the parallel scripts it compiled, and did the parallel copies do any work?

Counts, from the saved PaSh debug logs (`-d 2`) and the run records of the three suite runs (the first
session `full_run/`, the second `full_run_caruca_all/`, the larger inputs `full_run_large/`), what happened
to every part PaSh was sent: sent, compiled, executed from the compiled script or from the original text,
with which splitter; and, from the instrumented pass, how many copies of each split command actually
started. Writes jit_check.md (tables first, method last) and jit_check.jsonl (one row per log).

Count only. Standard library only; run from this folder:

    python3 -I count_jit.py

It runs ../prep_full_records.py for the two sessions (the same record fix-ups count_report.py uses) and
applies the larger run's redo rule itself. It stops with a message if, on any log that was copied to the
Mac whole, the recount of parts sent and compiled differs from the record the runner made in the VM.
"""
import collections
import gzip
import json
import math
import re
import statistics as S
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
C = HERE.parent
RUNS = [
    ("s1", "full_run", "first session, 24-25 Nov 2026, 86 scripts",
     ["pash-own", "naive", "naive-sed2", "caruca-pash", "caruca-main", "pash-own-copy"]),
    ("s2", "full_run_caruca_all", "second session, 26-27 Nov 2026, 86 scripts",
     ["pash-own", "caruca-pash-all", "caruca-main-all", "pash-own-copy"]),
    ("large", "full_run_large", "larger inputs, 27 Nov 2026, 43 scripts",
     ["pash-own", "naive-sed2", "caruca-pash-all", "pash-own-copy"]),
]
LABEL = {"pash-own": "PaSh's own files", "naive": "the naive LLM",
         "naive-sed2": "the naive LLM, second sed file", "caruca-pash": "Caruca, PaSh grammars (8 commands)",
         "caruca-main": "Caruca, main grammar where it has one", "caruca-pash-all": "Caruca, PaSh grammars (53 commands)",
         "caruca-main-all": "Caruca, full grammars where traceable", "pash-own-copy": "PaSh's own files, second copy (control)"}
# the report's three columns: PaSh's own, the naive LLM, Caruca
MAIN = {"s1": ["pash-own", "naive", "caruca-pash"], "s2": ["pash-own", "caruca-pash-all"],
        "large": ["pash-own", "naive-sed2", "caruca-pash-all"]}
BATCH = 1_000_000  # PaSh's round-robin batch, --r_split_batch_size default (compiler/arg_parser.py)

SENT = re.compile(r"Received data: Compile:(\S+?)\|")
COMPILED = re.compile(r"Optimized script saved in: (\S+)")
EXEC = re.compile(r"\(4\) Will execute script in (\S+?):")
WIDTH = re.compile(r"Selected width: (\d+)")
NODES = re.compile(r"Total nodes after optimization: (\d+)")
CUT = re.compile(r"^(?:=== \[cut for the Mac copy: (\d+) of (\d+) lines left out|\.\.\. \[(\d+) lines cut\] \.\.\.)", re.M)
NEXT_LOG_LINE = re.compile(r"\n(?:\d+: |Daemon: |PaSh Preprocessor)")
COMPILED_NAME = re.compile(r"/pash_\d+$")
ORIGINAL_NAME = re.compile(r"/tmp\w+$")


def norm(p):
    return p.replace("//", "/").rstrip(":")


def jl(p):
    p = Path(p)
    op = gzip.open if p.suffix == ".gz" else open
    with op(p, "rt") as f:
        return [json.loads(x) for x in f if x.strip()]


def gmean(xs):
    xs = [x for x in xs if x and x > 0]
    return math.exp(sum(map(math.log, xs)) / len(xs)) if xs else None


def fmt(x, nd=2):
    return "" if x is None else f"{x:.{nd}f}"


def parse_log(path):
    with gzip.open(path, "rt", errors="replace") as f:
        t = f.read()
    sent = [norm(m) for m in SENT.findall(t)]
    compiled = [norm(m) for m in COMPILED.findall(t)]
    execs = [(m.start(), norm(m.group(1))) for m in EXEC.finditer(t)]
    exec_paths = [p for _, p in execs]
    comp_set, exec_set = set(compiled), set(exec_paths)
    ran_compiled = [p for p in exec_paths if COMPILED_NAME.search(p)]
    ran_original = [p for p in exec_paths if ORIGINAL_NAME.search(p)]
    # what each executed compiled script contains: the script text follows the "(4)" line until the next log line
    rr, chunk = 0, 0
    for pos, p in execs:
        if not COMPILED_NAME.search(p):
            continue
        m = NEXT_LOG_LINE.search(t, pos + 1)
        body = t[pos: m.start() if m else len(t)]
        rr += "runtime/r_split " in body
        chunk += "runtime/auto-split.sh" in body
    cut = CUT.search(t)
    return {
        "sent": len(sent), "compiled": len(compiled), "exec_lines": len(execs),
        "ran_compiled": len(ran_compiled), "ran_compiled_known": sum(p in comp_set for p in ran_compiled),
        "ran_original": len(ran_original), "exec_other": len(execs) - len(ran_compiled) - len(ran_original),
        "compiled_not_executed": sum(p not in exec_set for p in compiled),
        "compiled_with_rr_split": rr, "compiled_with_chunk_split": chunk,
        "widths": dict(collections.Counter(WIDTH.findall(t))),
        "nodes_after": [int(x) for x in NODES.findall(t)],
        "cut": ([int(cut.group(1)), int(cut.group(2))] if cut.group(1) else [int(cut.group(3)), None]) if cut else None,
        "lines": t.count("\n"),
    }


def records(folder):
    """The run's result rows, with the record fix-ups the report's counts use."""
    if folder != "full_run_large":
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, "-I", str(C / "prep_full_records.py"), "--records", str(C / folder),
                            "--out", tmp], check=True, capture_output=True, text=True)
            return jl(Path(tmp) / "results.jsonl")
    rows = jl(C / folder / "results.jsonl.gz")
    redone = {(x["id"], x["mode"], x["repeat"]) for x in rows if str(x.get("phase", "")).startswith("redo")}
    rows = [x for x in rows if str(x.get("phase", "")).startswith("redo") or (x["id"], x["mode"], x["repeat"]) not in redone]
    for x in rows:
        x.setdefault("phase_recorded", x.get("phase"))
    return rows


def main():
    out_rows, by_run = [], {}
    machines = {}
    for key, folder, label, sets in RUNS:
        res = records(folder)
        mf = C / folder / "manifest.json"
        if mf.exists():
            m = json.load(open(mf))
            machines[key] = (m.get("machine", {}), (m.get("pash") or {}).get("commit", "")[:7],
                             (m.get("pash") or {}).get("settings", ""))
        rec = {(x["id"], x["set"], x["mode"], x["repeat"]): x for x in res}
        logs = {}
        for p in sorted((C / folder / "logs").glob("*.log.gz")):
            stem = p.name[:-len(".log.gz")]
            if stem.startswith("controls_"):
                continue
            gs, sname, mode = stem.split("__")
            group, script = gs.split("_", 1)
            sid = f"{group}/{script}"
            d = parse_log(p)
            d.update({"run": key, "id": sid, "set": sname, "mode": mode, "log": p.name})
            r = rec.get((sid, sname, mode, 1))
            d["record_sent"] = r.get("regions_sent") if r else None
            d["record_compiled"] = r.get("regions_parallel") if r else None
            d["record_state"] = r.get("state") if r else None
            logs[(sid, sname, mode)] = d
            out_rows.append(d)
        by_run[key] = {"folder": folder, "label": label, "sets": sets, "res": res, "rec": rec, "logs": logs}

    # ---- self-check: on every whole log, the recount equals the runner's record
    bad = []
    for d in out_rows:
        if d["cut"] or d["record_sent"] is None:
            continue
        if d["sent"] != d["record_sent"] or d["compiled"] != d["record_compiled"]:
            bad.append((d["run"], d["log"], d["sent"], d["record_sent"], d["compiled"], d["record_compiled"]))
    if bad:
        for b in bad[:20]:
            print("MISMATCH", b)
        sys.exit(f"{len(bad)} whole logs disagree with the records; stopping")
    (HERE / "jit_check.jsonl").write_text("".join(json.dumps(d) + "\n" for d in out_rows))

    L = []
    A = L.append
    A("<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->")
    A("<!-- caruca-naive-llm analysis document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.")
    A("     Licensed under the PolyForm Noncommercial License 1.0.0")
    A("     https://polyformproject.org/licenses/noncommercial/1.0.0")
    A("     Noncommercial use only. Commercial use is prohibited. -->")
    A("<!-- ATTRIBUTION-NOTICE:END -->")
    A("")
    A("# Did PaSh run the parallel scripts it compiled?")
    A("")
    A("Written 2026-12-01 by `count_jit.py` from the saved PaSh debug logs and run records of the three suite runs. "
      "Every number is a count; the prose between the tables says what each count means. Terms: a **part** is a piece "
      "of a script that PaSh sends to its compiler (a pipeline, a command, a loop body on each pass). A part is "
      "**compiled** when the compiler returns a parallel script for it. That script is **executed** when PaSh's "
      "runtime names it as the script it runs; otherwise PaSh runs the part's **original** text. A compiled script "
      "**splits** a command when it contains a splitter: `r_split` hands out round-robin batches of 1 MB, "
      "`auto-split` hands out consecutive chunks. A **copy** is one start of a split command's program.")
    A("")

    # ---- Table 1: machine
    A("## 1. The machine and PaSh's settings")
    A("")
    A("| | This run (all three sessions) | The OSDI'22 paper (Kallas et al., section 7) |")
    A("|---|---|---|")
    m1 = machines.get("s1", ({}, "", ""))[0]
    A(f"| Machine | Lima virtual machine `pash` on a Mac (Apple M5 Pro, 18 cores): **{m1.get('cpus', '?')} virtual CPUs**, 8 GiB, {m1.get('os', '')}, {m1.get('uname', '').split()[0] + ' ' + m1.get('uname', '').split()[1] if m1.get('uname') else ''}, aarch64 | 64 physical Intel Xeon E5-2683 cores at 2.1 GHz, 512 GB |")
    widths = collections.Counter()
    for d in out_rows:
        widths.update({int(k): v for k, v in d["widths"].items()})
    A(f"| PaSh's width (copies per split) | **8** in every log: {widths.get(8, 0):,} of {sum(widths.values()):,} `Selected width` lines say 8 | 16 (the artifact's `run.par.sh`) |")
    A(f"| PaSh version | commit `{machines.get('s1', ({}, '', ''))[1]}` (main, Sept 2026), annotations 0.2.4; `{machines.get('s1', ({}, '', ''))[2]}` | the 2022 artifact |")
    A("| Inputs | Koala's smallest sizes: one-liners 10 to 30 MB, Unix50 30 MB, COVID 3.6 GB; the larger run copies each input 10 or 30 times (about 1 GB) | Classics 14 GB, Unix50 21 GB, COVID 3.4 GB, NLP 1,060 books, weather 36 GB, the rest 2 to 100 GB (Table 1 of the paper) |")
    A("| Known-good speedup in this machine | 4.47x at width 8 on a CPU-bound `grep` over 2.6 M lines (`ai_docs/docs/pash_vm_setup.md`, 2026-10) | average 5.86x, maximum 33.7x over bash on 64 cores |")
    A("")
    A("So the machine could run 8 copies at once, PaSh asked for 8 every time, and the same machine has shown a 4.5x gain when a command has enough data to split.")
    A("")

    # ---- Table 2: per run, per set, per pass
    A("## 2. What happened to every part PaSh was sent")
    A("")
    A("One row per annotation set and pass. The **timed pass** is the one Table 1 of the report measures; the "
      "**instrumented pass** ran first with stand-in programs that count every program start. Only the first "
      "repeat's logs were kept; repeats 2 and 3 were timed with the same settings and their logs deleted. "
      "\"Cut logs\" are the loop scripts whose logs were shortened for the Mac copy (first 2,000 and last 500 lines "
      "kept; the first session marks the cut with `=== [cut for the Mac copy ...] ===`, the second with `... [N lines cut] ...`); for those, parts sent and compiled come from the runner's record (made in the VM from the "
      "whole log), and the executed count covers only the kept lines, so it is a lower bound.")
    A("")
    A("| Run | Annotation set | Pass | Parts sent | Compiled | Compiled and executed from the compiled script | Compiled, never executed (whole logs only) | Run as the original text (sent less compiled) | Compiled scripts with a round-robin splitter | With a chunk splitter | Scripts with a compiled part | Cut logs |")
    A("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    totals = {}
    for key, folder, label, sets in RUNS:
        info = by_run[key]
        for sname in sets:
            for mode in ("plain", "instrumented"):
                ds = [d for d in info["logs"].values() if d["set"] == sname and d["mode"] == mode]
                if not ds:
                    continue
                sent = sum(d["record_sent"] if d["cut"] and d["record_sent"] is not None else d["sent"] for d in ds)
                comp = sum(d["record_compiled"] if d["cut"] and d["record_compiled"] is not None else d["compiled"] for d in ds)
                ran = sum(d["ran_compiled"] for d in ds)
                never = sum(d["compiled_not_executed"] for d in ds if not d["cut"])
                orig = sent - comp
                seen_orig = sum(d["ran_original"] for d in ds if not d["cut"])
                whole_orig = sum((d["sent"] - d["compiled"]) for d in ds if not d["cut"])
                rr = sum(d["compiled_with_rr_split"] for d in ds)
                ch = sum(d["compiled_with_chunk_split"] for d in ds)
                scr = sum(1 for d in ds if (d["record_compiled"] if d["cut"] and d["record_compiled"] is not None else d["compiled"]) > 0)
                cut = sum(1 for d in ds if d["cut"])
                n = len(ds)
                totals[(key, sname, mode)] = dict(sent=sent, compiled=comp, ran=ran, never=never, orig=orig, rr=rr, ch=ch, scr=scr, n=n, cut=cut, seen_orig=seen_orig, whole_orig=whole_orig)
                passname = "timed" if mode == "plain" else "instrumented"
                note = " (logs kept for 40 of its 52 scripts)" if key == "s1" and sname == "naive-sed2" else ""
                A(f"| {label.split(',')[0]} | {LABEL[sname]}{note} | {passname} | {sent:,} | {comp:,} | {ran:,} | {never} | {orig:,} | {rr} | {ch} | {scr} of {n} | {cut} |")
    A("")
    never_total = sum(v["never"] for v in totals.values())
    comp_whole = sum(sum(d["compiled"] for d in by_run[k]["logs"].values() if not d["cut"]) for k in by_run)
    ran_whole = sum(sum(d["ran_compiled"] for d in by_run[k]["logs"].values() if not d["cut"]) for k in by_run)
    seen_o = sum(v["seen_orig"] for v in totals.values()); whole_o = sum(v["whole_orig"] for v in totals.values())
    A(f"**Reading.** Over every whole log of every run, pass and set, PaSh compiled {comp_whole:,} parts and its runtime "
      f"named the compiled script as the one to run for {ran_whole:,} of them: **no compiled part went unexecuted** "
      f"(this is counted only on whole logs, where it can be certain; {never_total} found). A part the compiler did not "
      f"compile runs as its original text by PaSh's design (its runtime runs the original fragment whenever the "
      f"compiler's reply is not `OK`, `jit_runtime/pash_prepare_call_compiler.sh`), which is the report's \"fell back "
      f"to bash\"; the runtime's line for those runs survives in the logs for only {seen_o:,} of {whole_o:,} such parts "
      f"in whole logs, because the compilation server's later writes overwrite the shell side's lines (section 7). "
      f"The compiled-but-no-splitter case is `oneliners/comm` in every set: compiled, nothing in it to split. Under "
      f"Caruca's 53-command set more parts compile (one per natural-language script, nothing split), hence 53 and 64.")
    A("")

    # ---- Table 3: instrumented pass, copies that ran
    A("## 3. Did the parallel copies really run?")
    A("")
    A("From the instrumented pass: for each split command, the number of times its program started under PaSh, "
      "less the number under bash (the stand-ins count every start; PaSh's own housekeeping calls are left out, "
      "`run_koala.py` `counts()`). A split command that started at least twice ran as more than one copy. The "
      "band is the largest such number in the script.")
    A("")
    A("| Run | Annotation set | Scripts with a split part | Of those, a split command started 2 times or more | 2 to 3 extra starts | 4 to 7 | 8 to 15 | 16 or more | Largest number of extra starts in one script |")
    A("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    copies_of = {}  # (run, set, id) -> max extra starts
    for key, folder, label, sets in RUNS:
        info = by_run[key]
        res = info["res"]
        bash_inst = {}
        for r in res:
            if r["set"] == "bash" and r["mode"] == "instrumented":
                bash_inst.setdefault((r["id"], r.get("phase_recorded")), r)
                bash_inst.setdefault((r["id"], None), r)
        for sname in sets:
            rows = [r for r in res if r["set"] == sname and r["mode"] == "instrumented"]
            if not rows:
                continue
            split_rows = [r for r in rows if r.get("state") == "split"]
            bands = collections.Counter()
            biggest = 0
            two_plus = 0
            for r in split_rows:
                b = bash_inst.get((r["id"], r.get("phase_recorded"))) or bash_inst.get((r["id"], None)) or {}
                base = b.get("starts_per_command") or {}
                more = r.get("more_starts_than_bash") or {}
                extra = {c: n - base.get(c, 0) for c, n in more.items()}
                sc = r.get("split_commands") or list(extra)
                mx = max([extra.get(c, 0) for c in sc] + [0])
                copies_of[(key, sname, r["id"])] = mx
                biggest = max(biggest, mx)
                if mx >= 2:
                    two_plus += 1
                bands["2-3" if mx <= 3 else "4-7" if mx <= 7 else "8-15" if mx <= 15 else "16+"] += mx >= 2
            A(f"| {label.split(',')[0]} | {LABEL[sname]} | {len(split_rows)} of {len(rows)} | {two_plus} of {len(split_rows)} | "
              f"{bands['2-3']} | {bands['4-7']} | {bands['8-15']} | {bands['16+']} | {biggest:,} |")
    A("")
    # worked examples
    A("**Worked examples** (first session, timed medians of three runs; input size from the run's invocation record):")
    A("")
    A("| Script | Input | 1 MB batches | PaSh's own files: commands split, extra starts | Seconds under bash | Under PaSh, own files | Under PaSh, naive LLM's files | Under PaSh, Caruca's files |")
    A("|---|---:|---:|---|---:|---:|---:|---:|")
    inv = {x["id"]: x for x in jl(C / "full_run/invocations.jsonl")}
    med = {}
    for key in by_run:
        for r in by_run[key]["res"]:
            if r["mode"] == "plain" and r.get("seconds") is not None:
                med.setdefault((key, r["set"], r["id"]), []).append(r["seconds"])
    med = {k: S.median(v) for k, v in med.items()}
    bash_inst1 = {r["id"]: r for r in by_run["s1"]["res"] if r["set"] == "bash" and r["mode"] == "instrumented"}
    own_inst1 = {r["id"]: r for r in by_run["s1"]["res"] if r["set"] == "pash-own" and r["mode"] == "instrumented"}
    for sid in ["oneliners/nfa-regex", "oneliners/sort", "unixfun/1", "unixfun/10", "covid/1", "covid/4"]:
        ib = inv.get(sid, {}).get("input_bytes")
        r = own_inst1.get(sid, {})
        base = (bash_inst1.get(sid) or {}).get("starts_per_command") or {}
        more = r.get("more_starts_than_bash") or {}
        ex = ", ".join(f"{c} +{n - base.get(c, 0)}" for c, n in sorted(more.items())) or "none"
        A(f"| `{sid}` | {ib / 1e6:,.1f} MB | {math.ceil(ib / BATCH):,} | {ex} | {fmt(med.get(('s1', 'bash', sid)))} | "
          f"{fmt(med.get(('s1', 'pash-own', sid)))} | {fmt(med.get(('s1', 'naive', sid)))} | {fmt(med.get(('s1', 'caruca-pash', sid)))} |")
    A("")
    A("Each extra start is one copy of the command working on one batch. The regular-expression one-liner's 10 MB "
      "input makes about 10 batches (the splitter cuts at line ends), so grep and tr each ran 10 times under PaSh "
      "against once under bash, and the script took a quarter of bash's time. A 30 MB Unix50 input makes 30 batches, but bash finishes those scripts in a "
      "fraction of a second, so the 30 copies cost more than they save.")
    A("")

    # ---- Table 4: where the data was
    A("## 4. Where there was data to divide, and where there was not")
    A("")
    A("Scripts with a split part, grouped by the size of the script's one input file (scripts that read many "
      "files, the natural-language and web-search ones, are in the last band). Time is the geometric mean over the "
      "band of each script's median PaSh time divided by its median bash time; below 1 is faster than bash.")
    A("")
    A("| Run | Annotation set | Input band | Scripts | Time ÷ bash time | Faster than bash | Bash median under 1 s |")
    A("|---|---|---|---:|---:|---:|---:|")
    large_bytes = {r["id"]: r.get("input_bytes") for r in by_run["large"]["res"] if r["set"] == "bash" and r["mode"] == "plain"}
    for key in ("s1", "large"):
        info = by_run[key]
        for sname in MAIN[key]:
            inst = {r["id"]: r for r in info["res"] if r["set"] == sname and r["mode"] == "instrumented"}
            bands = collections.OrderedDict((b, []) for b in ("under 1 MB (1 batch)", "1 to 8 MB (up to 8 batches)", "8 MB or more", "many files"))
            for sid, r in inst.items():
                if r.get("state") != "split":
                    continue
                ib = (inv.get(sid, {}).get("input_bytes") if key == "s1" else large_bytes.get(sid))
                b = "many files" if not ib else "under 1 MB (1 batch)" if ib < BATCH else "1 to 8 MB (up to 8 batches)" if ib < 8 * BATCH else "8 MB or more"
                pm, bm = med.get((key, sname, sid)), med.get((key, "bash", sid))
                if pm and bm:
                    bands[b].append((pm / bm, bm))
            for b, xs in bands.items():
                if not xs:
                    continue
                A(f"| {info['label'].split(',')[0]} | {LABEL[sname]} | {b} | {len(xs)} | {fmt(gmean([x for x, _ in xs]))} | "
                  f"{sum(x < 1 for x, _ in xs)} of {len(xs)} | {sum(bm < 1 for _, bm in xs)} of {len(xs)} |")
    A("")
    n_fast_bash = sum(1 for sid in inv if med.get(("s1", "bash", sid), 9) < 1)
    A(f"At the small size no script with a split part has an input under 1 MB, so every split did hand out "
      f"several batches; the problem is how little work each batch holds. {n_fast_bash} of 86 scripts finish in "
      f"under one second under bash, and PaSh pays about 0.11 s of start-up per script plus a compile per part "
      f"before any copy starts (the report's overhead model), so on those scripts the copies cannot pay for "
      f"themselves. With the inputs copied 10 or 30 times (the last rows) the same split decisions bring PaSh's own "
      f"files from 2.84 to 1.08 times bash's time over the 41 split scripts, 22 of them faster than bash; the report's "
      f"section 6 separates the 29 scripts that do real work (0.77 of bash's time) from the 14 that only split `cat`.")
    A("")

    # ---- Table 5: against the paper
    A("## 5. Against the OSDI'22 paper")
    A("")
    A("The paper (Kallas, Mustafa, Bielak, Karnikis, Dang, Greenberg, Vasilakis, *Practically Correct, "
      "Just-in-Time Shell Script Parallelization*, OSDI 2022) reports an average speedup of 5.86x and a maximum of "
      "33.7x over bash. Its conditions differ from this run's in four ways, and it describes the small-input "
      "effect itself.")
    A("")
    A("| | The paper | This run |")
    A("|---|---|---|")
    A("| Cores | 64 | 8 virtual CPUs |")
    A("| Copies per split | 16 | 8 |")
    A("| Classics / Unix50 inputs | 14 GB / 21 GB | 10 to 30 MB / 30 MB (small); about 1 GB in the larger run |")
    A("| COVID inputs (like for like) | 3.4 GB | 3.6 GB, the one group at the paper's size |")
    A("| Where the 20 to 33x come from | the loop scripts of Table 1 rows 8 to 13 (media conversion, log analysis, package builds, encryption): PaSh runs loop iterations concurrently (\"dependency untangling\"); the paper's Figure 7 gives 8.17x with it and 0.55x without, over rows 5, 6 and 8 to 13 | those scripts are not in this suite; Koala's file-mod, log-analysis and bio stand-ins ran but their parts are mostly single commands that no set splits |")
    A("| The paper on small inputs | \"Inputs that are smaller than c_split's block size lead to a single block and thus sequential execution\" (section 6.2; block size 1 MB). \"PaSh-JIT decelerates 14 scripts\" with \"short sequential running times (8ms-10s)\" or tight loops, e.g. Unix50's `20.sh` from 8 ms under bash to 1.3 s (section 7.2). JIT overhead \"about 47ms per JIT invocation\" (section 7.3) | 45 of 86 scripts under 1 s under bash; the natural-language scripts send thousands of loop-body parts |")
    A("")
    A("**The like-for-like group.** The five COVID scripts read a 3.6 GB file at both sizes (Koala's small input; the "
      "paper's input was 3.4 GB of the same kind of bus telemetry). Seconds, medians of three timed runs:")
    A("")
    A("| Script | Bash | PaSh's own files | Naive LLM's files | Caruca's files | Bash ÷ PaSh's own |")
    A("|---|---:|---:|---:|---:|---:|")
    for sid in ["covid/1", "covid/2", "covid/3", "covid/4", "covid/5"]:
        b, o = med.get(("s1", "bash", sid)), med.get(("s1", "pash-own", sid))
        A(f"| `{sid}` (first session) | {fmt(b, 1)} | {fmt(o, 1)} | {fmt(med.get(('s1', 'naive', sid)), 1)} | {fmt(med.get(('s1', 'caruca-pash', sid)), 1)} | {fmt(b / o if b and o else None)}x |")
    for sid in ["covid/1", "covid/2", "covid/3", "covid/4", "covid/5"]:
        b, o = med.get(("large", "bash", sid)), med.get(("large", "pash-own", sid))
        if not (b and o):
            continue
        A(f"| `{sid}` (larger-input run) | {fmt(b, 1)} | {fmt(o, 1)} | {fmt(med.get(('large', 'naive-sed2', sid)), 1)} | {fmt(med.get(('large', 'caruca-pash-all', sid)), 1)} | {fmt(b / o if b and o else None)}x |")
    A("")
    A("The paper's box plot (its Figure 6; it prints no per-group number) puts COVID-mts at roughly 12 to 15x on 64 "
      "cores with 16 copies. Here the same kind of data gives 1.4 to 2x on 8 virtual CPUs with 8 copies, and "
      "`covid/5` is not split by any set (`covid/5` was not in the larger-input run). The "
      "paper's conditions were not reproduced and were not the aim of this run, which compares annotation sets "
      "against each other under one setting.")
    A("")

    # ---- Table 6: the overhead row before and after the fix
    A("## 6. The report's \"start-up removed\" row, before and after the fix")
    A("")
    A("The row is computed by `../overhead_adjusted.py`. Before 2026-12-01 it kept only records tagged `main`, "
      "which in the first session is the first timed repeat alone (repeats 2 and 3 are tagged `repeats`, the "
      "redone runs `redo-r1` and `redo-r3`), and that first repeat includes web-search's broken run (bash 17.8 s, "
      "PaSh about 54 s without `node`). The second session tagged every repeat `main`. The fixed script uses the "
      "same records as the report's other numbers (`prep_full_records.py`: all repeats, broken runs replaced by "
      "the redone ones). Values are geometric means over the 72 scripts with a bash median over 0.05 s; "
      "the report pools PaSh's own files over the two sessions by geometric mean. The model's constants (0.11 s per "
      "script, 6 ms per part) are kept; refitted on all repeats they come out at 0.12 s and 6.3 ms, which would move "
      "every adjusted value by about the same small amount and change no comparison.")
    A("")
    before = {"pash-own": (1.69, 1.03, 11, 0.62), "naive": (1.95, 1.26, 11, 0.88), "pash-own-copy": (1.70, 1.04, 11, 0.62),
              "2:pash-own": (1.62, 0.92, 10, 0.64), "2:caruca-pash-all": (1.76, 1.05, 10, 0.85), "2:caruca-main-all": (1.77, 1.09, 10, 0.73)}
    after = {}
    for ln in (C / "overhead_adjusted.md").read_text().splitlines():
        m = re.match(r"\| (\S+) \| (\d+) \| ([\d.]+) \| ([\d.]+) \| (\d+) \| ([\d.]+) \|", ln)
        if m:
            after[m.group(1)] = (float(m.group(3)), float(m.group(4)), int(m.group(5)), float(m.group(6)))
    A("| Set (session) | Measured, before | Measured, after | Start-up removed, before | After | One-pass scripts, before | After |")
    A("|---|---:|---:|---:|---:|---:|---:|")
    for k, (bm, ba, bn, bo) in before.items():
        am, aa, an, ao = after.get(k, (None, None, None, None))
        A(f"| {k} | {bm:.2f} | {fmt(am)} | {ba:.2f} | {fmt(aa)} | {bo:.2f} ({bn}) | {fmt(ao)} ({an}) |")
    pooled_b = gmean([before["pash-own"][1], before["2:pash-own"][1]])
    pooled_a = gmean([after.get("pash-own", (0, 0))[1], after.get("2:pash-own", (0, 0))[1]]) if after else None
    pooled1_b = gmean([before["pash-own"][3], before["2:pash-own"][3]])
    pooled1_a = gmean([after.get("pash-own", (0, 0, 0, 0))[3], after.get("2:pash-own", (0, 0, 0, 0))[3]]) if after else None
    pm_b = gmean([before["pash-own"][0], before["2:pash-own"][0]])
    pm_a = gmean([after.get("pash-own", (0,))[0], after.get("2:pash-own", (0,))[0]]) if after else None
    A(f"| PaSh's own, pooled (the report's cell) | {pm_b:.2f} | {fmt(pm_a)} | {pooled_b:.2f} | {fmt(pooled_a)} | {pooled1_b:.2f} | {fmt(pooled1_a)} |")
    A("")
    A("The measured ratios say the plain fact: with every set PaSh took longer than bash at the small size. The "
      "0.97 was never a 3 % gain over bash; it is what is left after an estimated start-up cost is taken off, and "
      "it is reported so that the three sets can be compared on the work their splits do.")
    A("")

    # ---- Method
    A("## 7. Method")
    A("")
    A("**The log lines and what each proves.** PaSh was run as `pash -w 8 -d 2 --log_file <log> --local-annotations-dir "
      "<set> <script>` (`run_koala.py` line 541). At debug level 2 PaSh's compilation server logs `Received data: "
      "Compile:<file>` when a part arrives and `Optimized script saved in: <file>` when it has written a parallel "
      "script for it (PaSh `compiler/compilation_server.py:198`, `compiler/compilation.py:119`), and PaSh's runtime "
      "logs `(4) Will execute script in <path>:` followed by the script's text just before running it "
      "(`jit_runtime/pash_restore_state_and_execute.sh:19-20`). A path ending in `pash_<digits>` is the compiled "
      "script; a path ending in `tmp<letters>` is the part's original text, which PaSh runs when the compiler "
      "returned an error. The compiled script's text shows the splitter (`runtime/r_split` or "
      "`runtime/auto-split.sh`) and the copies (`runtime/r_wrap bash -c '<command>'`, 8 per split command).")
    A("")
    A("**Why the runtime's line is often missing for parts run as original text.** PaSh's compilation server opens "
      "the `--log_file` for writing from the start (Python logging, `filemode=\"w\"`, `compiler/config.py`) and keeps "
      "its own write position, while the shell side appends to the file's end (`>>`, `pa.sh`). After the shell appends, "
      "the server's next write lands at its own position and overwrites what the shell wrote. The logs show it: the "
      "preprocessor's first line ends mid-word in the server's first line (`...scrDaemon:  Received data:`). The "
      "shell's `(4)` line and the script text survive when nothing is written by the server after them, which is "
      "the case for a compiled part (it is run after the server's last message about it) and not for a run of the "
      "original text that another part follows. So `(4)` lines can only be lost, never invented: a compiled part "
      "with a surviving `(4)` line naming its compiled script was run from that script, and every compiled part in "
      "every whole log has one.")
    A("")
    A("**What is not used.** The server's `Process: N exited. Exec time was:` lines are sent before a foreground part "
      "runs, so they do not time it. `Got response from compilation-server: ERROR` does not appear for every "
      "failure (noted 2026-11-22). The warning PaSh prints at the default debug level only says whether any part "
      "at all was parallelized.")
    A("")
    A("**Copies that ran.** In the instrumented pass every program on the scripts' PATH is a stand-in that records "
      "its start and then runs the real program; the runner subtracts PaSh's own housekeeping calls and compares "
      "the per-command counts with bash's run of the same script (`run_koala.py`, `counts()` and the "
      "`more_starts_than_bash` field). The timed pass has no stand-ins, so there its evidence is the log alone.")
    A("")
    A("**Cut logs.** `full_run/copy_out.sh` kept the first 2,000 and last 500 lines of logs longer than 2,500 lines "
      "and wrote a marker line where the cut is; the full logs stay in the VM under `~/t024/out/logs/`, "
      "`~/t024/out_caruca_all/logs/` and `~/t024/out_large/logs/`. For those logs this script takes parts sent "
      "and compiled from the record the runner wrote in the VM, and counts executed compiled scripts only in the "
      "kept lines.")
    A("")
    A(f"**Self-check.** On every whole log ({sum(1 for d in out_rows if not d['cut']):,} of {len(out_rows):,}), the recount "
      f"of parts sent and compiled equals the runner's record; the script stops otherwise. Scripts with a compiled "
      f"part in the first session's timed pass: PaSh's own {totals[('s1', 'pash-own', 'plain')]['scr']}, the naive LLM "
      f"{totals[('s1', 'naive', 'plain')]['scr']}, Caruca {totals[('s1', 'caruca-pash', 'plain')]['scr']} of 86; the report's "
      f"\"scripts with a part split\" are 41, 43 and 29, one fewer each because `comm` compiles with nothing to split.")
    A("")
    A("**Files.** `jit_check.jsonl`: one row per log with every count above and the record it was checked against. "
      "`count_jit.py`: this script. Inputs: `../full_run/`, `../full_run_caruca_all/`, `../full_run_large/` "
      "(logs and records), `../overhead_adjusted.md` for section 6.")
    (HERE / "jit_check.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
