#!/usr/bin/env python3
# ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove
# caruca-naive-llm script. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
# Licensed under the PolyForm Noncommercial License 1.0.0
# https://polyformproject.org/licenses/noncommercial/1.0.0
# Noncommercial use only. Commercial use is prohibited.
# ATTRIBUTION-NOTICE:END
"""run_rung2.py RESULT_DIR - task 025 rung 2: one script per group, small inputs, bash and PaSh's own files.

Koala side (6 groups): the exact command lines the November run recorded for these scripts
(full_run/invocations.jsonl, written in the Lima VM) with the VM's paths rewritten to this machine; the
scripts and inputs are Koala's own checkout, output folders are private scratch. Paper side (6 groups):
PaSh's evaluation/benchmarks scripts at 42a8b87, inputs built from Koala's (section 5 of the task).

Per script: one warm-up run under bash (rep 0, recorded, left out of medians), then REPS bash runs and
REPS PaSh runs (width WIDTH, `-d 2 --log_file`, stderr captured as well). Every run appends one row to
RESULT_DIR/results.jsonl as soon as it ends: time, CPU seconds and peak RSS of the whole process tree,
output hashes (stdout and files written), what PaSh's log and stderr say about parts sent, compiled and
executed, and the node's load before the run. Standard library only; run with python3 -I.
"""
import hashlib, json, os, re, resource, shutil, signal, subprocess, sys, time
from pathlib import Path

RES = Path(sys.argv[1]).resolve(); RES.mkdir(parents=True, exist_ok=True)  # absolute: PaSh opens --log_file from the script's cwd, not ours
HOME = Path.home()
KOALA = Path(os.environ.get("KOALA", HOME / "koala"))
PASH_SRC = Path(os.environ.get("PASH_SRC", HOME / "pash"))
PASH = Path(os.environ.get("PASH_BIN", PASH_SRC / "python_pkgs/bin/pash"))
T025 = Path(os.environ.get("T025", HOME / "t025"))
WIDTH = int(os.environ.get("WIDTH", "16"))
PASH_LAUNCH = os.environ.get("PASH_LAUNCH", "").split() or [str(PASH)]   # e.g. "bash /home/x/pash-osdi22/pa.sh" for the 2022 branch
PASH_TOP = os.environ.get("PASH_TOP_OVERRIDE", str(PASH_SRC / "src/pash"))
PASH_FLAGS = os.environ.get("PASH_FLAGS", "").split()                      # e.g. the artifact's "--r_split --dgsh_tee --r_split_batch_size 1000000 --parallel_pipelines --profile_driven"
PASH_LABEL = os.environ.get("PASH_LABEL", "42a8b87")
OLD_LOG = os.environ.get("PASH_OLD_LOG", "0") == "1"                        # 2022 log format: no "Received data"/"(4) Will execute" lines
REPS = int(os.environ.get("REPS", "3"))
LOCALE = os.environ.get("LC_ALL") or os.environ.get("LANG") or "(unset)"
if LOCALE != "C" and os.environ.get("ALLOW_LOCALE", "0") != "1":   # Tiran 2026-12-08: JARVIS runs are pinned to the C locale; UTF-8 runs were scrapped
    sys.exit(f"refusing to run: LC_ALL/LANG is {LOCALE!r}, not 'C' (set ALLOW_LOCALE=1 only for a deliberate two-locale measurement)")
TIMEOUT = int(os.environ.get("TIMEOUT", "1200"))
ONLY = set(filter(None, os.environ.get("ONLY", "").split(",")))
INVOCATIONS = Path(os.environ.get("INVOCATIONS", HOME / "caruca-naive-llm/naive_llm_caruca/comparisons/2026-11-24_pash_suite_naive_vs_caruca/full_run/invocations.jsonl"))
VM_HOME = "/home/tirandagan.guest"
SCRATCH = T025 / "scratch"; LOGS = RES / "logs"; LOGS.mkdir(exist_ok=True)
DROP_ENV = {"PATH", "HOME", "USER", "LOGNAME", "SHELL", "PWD", "OLDPWD", "SHLVL", "_", "TERM", "KOALA_SHELL", "KOALA_RECORD",
            "STANDIN_LOG", "PASH_ANNOTATIONS", "MAIL", "MOTD_SHOWN", "LS_COLORS"}
KOALA_IDS = ["oneliners/nfa-regex", "unixfun/1", "covid/1", "nlp/count_words", "weather/temp-analytics", "analytics/nginx"]
NOT_RUN = {"web-search": "needs pandoc and Koala's Node.js install (sudo apt)", "file-mod": "needs ffmpeg and ImageMagick built with sudo",
           "bio": "needs samtools built with sudo", "web-index (paper)": "needs pandoc", "pkg": "excluded by Tiran (needs makedeb, root)"}
BENCH = Path(os.environ.get("BENCH_DIR", PASH_SRC / "evaluation/benchmarks"))   # rung 3: the artifact branch's own copy of the scripts
PAPER = [  # id, cwd, argv, env
    ("osdi/oneliners-nfa-regex", BENCH / "oneliners", ["./nfa-regex.sh"], {"IN": str(T025 / "paper_inputs/100M.txt")}),
    ("osdi/unix50-1", BENCH / "unix50", ["./1.sh"], {"IN_PRE": str(T025 / "paper_inputs/unix50")}),
    ("osdi/analytics-mts-1", BENCH / "analytics-mts", ["./1.sh"], {"IN": str(KOALA / "covid/inputs/in_small.csv")}),
    ("osdi/nlp-1_1", BENCH / "nlp", ["./1_1.sh"], {"IN": str(KOALA / "nlp/inputs/pg-small/"), "OUT": "SCRATCH/nlp_1_1/", "ENTRIES": "1060"}),
    ("osdi/max-temp-process", BENCH / "max-temp", ["./max-temp-process.sh"], {"IN": str(KOALA / "weather/inputs/temperatures.small.txt")}),
    ("osdi/encrypt_files", BENCH / "dependency_untangling", ["./encrypt_files.sh"], {"IN": str(KOALA / "unixfun/inputs"), "OUT": "SCRATCH/encrypt"}),
    # rung 3 (2026-12-08): the paper's Classics group at the artifact's full inputs (run.par.sh: nfa-regex 100M, top-n/spell/bi-grams/sort-sort 1G,
    # sort/wf/diff/set-diff 3G, shortest-scripts all_cmdsx100) and the COVID group's other three scripts (1.sh is above; 5.sh is skipped by the artifact too)
    ("osdi/oneliners-sort", BENCH / "oneliners", ["./sort.sh"], {"IN": str(T025 / "paper_inputs/3G.txt")}),
    ("osdi/oneliners-top-n", BENCH / "oneliners", ["./top-n.sh"], {"IN": str(T025 / "paper_inputs/1G.txt")}),
    ("osdi/oneliners-wf", BENCH / "oneliners", ["./wf.sh"], {"IN": str(T025 / "paper_inputs/3G.txt")}),
    ("osdi/oneliners-spell", BENCH / "oneliners", ["./spell.sh"], {"IN": str(T025 / "paper_inputs/1G.txt"), "dict": str(T025 / "paper_inputs/dict.txt")}),
    ("osdi/oneliners-diff", BENCH / "oneliners", ["./diff.sh"], {"IN": str(T025 / "paper_inputs/3G.txt")}),
    ("osdi/oneliners-bi-grams", BENCH / "oneliners", ["./bi-grams.sh"], {"IN": str(T025 / "paper_inputs/1G.txt")}),
    ("osdi/oneliners-set-diff", BENCH / "oneliners", ["./set-diff.sh"], {"IN": str(T025 / "paper_inputs/3G.txt")}),
    ("osdi/oneliners-sort-sort", BENCH / "oneliners", ["./sort-sort.sh"], {"IN": str(T025 / "paper_inputs/1G.txt")}),
    ("osdi/oneliners-shortest-scripts", BENCH / "oneliners", ["./shortest-scripts.sh"], {"IN": str(T025 / "paper_inputs/all_cmdsx100.txt")}),
    ("osdi/analytics-mts-2", BENCH / "analytics-mts", ["./2.sh"], {"IN": str(KOALA / "covid/inputs/in_small.csv")}),
    ("osdi/analytics-mts-3", BENCH / "analytics-mts", ["./3.sh"], {"IN": str(KOALA / "covid/inputs/in_small.csv")}),
    ("osdi/analytics-mts-4", BENCH / "analytics-mts", ["./4.sh"], {"IN": str(KOALA / "covid/inputs/in_small.csv")}),
]
SENT = re.compile(r"Received data: Compile:"); COMPILED = re.compile(r"Optimized script saved in:")
EXEC_C = re.compile(r"\(4\) Will execute script in \S*/pash_\d+:"); EXEC_O = re.compile(r"\(4\) Will execute script in \S*/tmp\w+:")
WIDTHL = re.compile(r"Selected width: (\d+)")

def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""): h.update(b)
    return h.hexdigest()

def rewrite(s, group, scratch):
    s = s.replace(f"{VM_HOME}/t024/shadow/{group}/outputs", str(scratch))
    s = s.replace(f"{VM_HOME}/t024/shadow", str(KOALA)).replace(f"{VM_HOME}/koala", str(KOALA)).replace(f"{VM_HOME}/pash", str(PASH_SRC))
    s = s.replace(VM_HOME, str(HOME))
    if s.startswith("./outputs/") or s == "./outputs": s = str(scratch) + s[len("./outputs"):]
    return s

def koala_cases():
    rows = {r["id"]: r for r in map(json.loads, INVOCATIONS.read_text().splitlines()) if r.strip() if False} if False else {}
    for line in INVOCATIONS.read_text().splitlines():
        if line.strip(): r = json.loads(line); rows[r["id"]] = r
    for sid in KOALA_IDS:
        r = rows[sid]; g = r["group"]; scratch = SCRATCH / g / "outputs"
        argv = [rewrite(a, g, scratch) for a in r["argv"]]; cwd = rewrite(r["cwd"], g, scratch)
        env = {k: rewrite(v, g, scratch) for k, v in r["env"].items() if k not in DROP_ENV and not k.startswith(("SLURM_", "DBUS_", "XDG_", "SSH_", "LC_", "LESS"))}
        yield ("koala/" + sid, g, Path(cwd), argv, env, scratch, r.get("expected_hash"))

def paper_cases():
    for sid, cwd, argv, env in PAPER:
        scratch = SCRATCH / sid.replace("/", "_")
        env = {k: v.replace("SCRATCH", str(scratch)) for k, v in env.items()}
        yield (sid, sid.split("/")[1], cwd, argv, env, scratch, None)

def files_sha(root):
    rows = []
    if root.exists():
        for p in sorted(x for x in root.rglob("*") if x.is_file()):
            rows.append([str(p.relative_to(root)), p.stat().st_size, sha_file(p)])
    return hashlib.sha256(json.dumps(rows).encode()).hexdigest()[:16], len(rows), sum(r[1] for r in rows)

def input_bytes(argv, env):
    n, seen = 0, set()
    for w in list(argv[1:]) + [v for k, v in env.items() if k in ("IN", "IN_PRE", "dict", "input_file", "BENCHMARK_INPUT_FILE")]:
        p = Path(w)
        if not p.exists() or p.resolve() in seen: continue
        seen.add(p.resolve())
        if p.is_file(): n += p.stat().st_size
        elif p.is_dir(): n += sum(x.stat().st_size for x in p.rglob("*") if x.is_file() or x.is_symlink() and x.exists())
    return n

def run(argv, cwd, env, out_path, err_path):
    r0 = resource.getrusage(resource.RUSAGE_CHILDREN); load = os.getloadavg()[0]; t0 = time.time(); c0 = time.perf_counter()
    with open(out_path, "wb") as o, open(err_path, "wb") as e:
        p = subprocess.Popen(argv, cwd=cwd, stdout=o, stderr=e, stdin=subprocess.DEVNULL, env=env, start_new_session=True)
        try: rc, timed_out = p.wait(timeout=TIMEOUT), False
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL); p.wait(); rc, timed_out = None, True
    secs = time.perf_counter() - c0; r1 = resource.getrusage(resource.RUSAGE_CHILDREN)
    return {"rc": rc, "timed_out": timed_out, "seconds": round(secs, 3), "user_s": round(r1.ru_utime - r0.ru_utime, 2),
            "sys_s": round(r1.ru_stime - r0.ru_stime, 2), "maxrss_kb": r1.ru_maxrss, "load1_before": load, "start_epoch": t0, "end_epoch": t0 + secs}

OLD_SENT = re.compile(r"\(2\) Before asking the daemon for compilation"); OLD_EXEC_C = re.compile(r"\(2\) Compiler exited with code: 0\b"); OLD_EXEC_O = re.compile(r"\(2\) Compiler exited with code: [1-9]")

def pash_signals(log, err):
    lt = log.read_text(errors="replace") if log.exists() else ""; et = err.read_text(errors="replace") if err.exists() else ""
    both = lt + "\n" + et; widths = [int(x) for x in WIDTHL.findall(both)]
    if OLD_LOG:
        return {"regions_sent": len(OLD_SENT.findall(both)), "regions_parallel": len(COMPILED.findall(both)),
                "executed_compiled_err": len(OLD_EXEC_C.findall(et)), "executed_compiled_log": len(OLD_EXEC_C.findall(lt)), "executed_original_err": len(OLD_EXEC_O.findall(both)),
                "r_split": len(re.findall(r"r_split ", both)), "width_lines": f"{sum(1 for w in widths if w == WIDTH)}/{len(widths)}",
                "no_region_warning": "Compiler failed, no need to worry" in both, "tracebacks": len(re.findall(r"Traceback \(most recent call last\)", both)),
                "log_bytes": len(lt), "err_bytes": len(et)}
    return {"regions_sent": len(SENT.findall(lt)) or len(SENT.findall(et)), "regions_parallel": len(COMPILED.findall(lt)) or len(COMPILED.findall(et)),
            "executed_compiled_err": len(EXEC_C.findall(et)), "executed_compiled_log": len(EXEC_C.findall(lt)), "executed_original_err": len(EXEC_O.findall(et)),
            "r_split": len(re.findall(r"runtime/r_split ", both)), "width_lines": f"{sum(1 for w in widths if w == WIDTH)}/{len(widths)}",
            "no_region_warning": "No region was parallelized" in both, "tracebacks": len(re.findall(r"Traceback \(most recent call last\)", both)),
            "log_bytes": len(lt), "err_bytes": len(et)}

def state_of(sig, res):
    if res["timed_out"]: return "timed out"
    if sig["regions_parallel"] > 0 and sig["r_split"] > 0: return "split"
    if sig["regions_parallel"] > 0: return "compiled, nothing split"
    return "fell back to bash" if sig["regions_sent"] else "nothing sent to PaSh"

def main():
    base_env = {k: v for k, v in os.environ.items()}
    base_env["PATH"] = f"{T025 / 'shim'}:{PASH.parent}:{base_env.get('PATH', '/usr/bin:/bin')}"; base_env["PASH_TOP"] = PASH_TOP
    out = open(RES / "results.jsonl", "a"); node = os.uname().nodename
    (RES / "not_run.json").write_text(json.dumps(NOT_RUN, indent=1))
    for sid, group, cwd, argv, env, scratch, expected in list(koala_cases()) + list(paper_cases()):
        if ONLY and sid not in ONLY: continue
        tag = sid.replace("/", "_"); full_env = dict(base_env); full_env.update(env)
        script = Path(argv[0]) if argv[0].startswith("/") else cwd / argv[0]
        if not script.exists() or not cwd.exists():
            out.write(json.dumps({"id": sid, "group": group, "error": f"missing {script if not script.exists() else cwd}"}) + "\n"); out.flush(); print("MISSING", sid, flush=True); continue
        missing = [w for w in list(argv[1:]) + [v for k, v in env.items() if k in ("IN", "IN_PRE", "dict", "input_file", "BENCHMARK_INPUT_FILE")]
                   if w.startswith("/") and ("/inputs" in w or "paper_inputs" in w) and not Path(w).exists()]
        if missing:  # never time a script whose inputs are absent (rung 2's first job did: every run was a 1 ms failure)
            out.write(json.dumps({"id": sid, "group": group, "error": "missing inputs: " + ", ".join(missing)}) + "\n"); out.flush(); print("MISSING INPUTS", sid, missing, flush=True); continue
        ib = input_bytes(argv, env); bash_sha = None; bash_files = None
        print(f"=== {sid} ({ib/1e6:.1f} MB) {time.strftime('%H:%M:%S')}", flush=True)
        for mode, reps in (("bash", range(0, REPS + 1)), ("pash", range(1, REPS + 1))):
            for rep in reps:
                for attempt in range(5):   # GPFS can report "Directory not empty" while the previous run's files are still being released (job 1321216 died here)
                    try:
                        if scratch.exists(): shutil.rmtree(scratch)
                        break
                    except OSError as ex:
                        print(f"  scratch delete attempt {attempt + 1} failed: {ex}", flush=True); time.sleep(2)
                else:
                    scratch = scratch.with_name(scratch.name + f"_r{rep}_{int(time.time())}"); env = {k: v.replace(str(SCRATCH / sid.replace('/', '_')), str(scratch)) for k, v in env.items()}
                    print(f"  using fresh scratch {scratch}", flush=True)
                scratch.mkdir(parents=True, exist_ok=True)
                for v in list(env.values()) + list(argv[1:]):  # folders the script expects to exist (weather: statistics_dir; nlp: ./outputs/<script>/)
                    if v.startswith(str(scratch)) and Path(v).suffix.lower() not in (".txt", ".csv", ".out", ".log", ".json", ".gz", ".sh"): Path(v).mkdir(parents=True, exist_ok=True)   # weather's statistics_dir ends in ".small", which is not a file suffix (rung 2 reruns had bash rc=1 there)
                o = LOGS / f"{tag}__{mode}_r{rep}.out"; e = LOGS / f"{tag}__{mode}_r{rep}.err"; lg = LOGS / f"{tag}__{mode}_r{rep}.log"
                cmd = ["bash"] + argv if mode == "bash" else PASH_LAUNCH + ["-w", str(WIDTH), "-d", "2", "--log_file", str(lg)] + PASH_FLAGS + argv
                res = run(cmd, str(cwd), full_env, o, e)
                fsha, nfiles, fbytes = files_sha(scratch); osha = sha_file(o)
                row = {"id": sid, "group": group, "side": sid.split("/")[0], "mode": mode, "width": WIDTH if mode == "pash" else 0, "rep": rep,
                       "pash_version": PASH_LABEL, "pash_flags": PASH_FLAGS, "locale": LOCALE,
                       "warmup": rep == 0, "node": node, "input_bytes": ib, "argv": argv, "cwd": str(cwd), **res,
                       "out_sha256": osha, "out_bytes": o.stat().st_size, "files_sha": fsha, "files_n": nfiles, "files_bytes": fbytes,
                       "expected_hash": expected}
                if mode == "bash" and rep == 1: bash_sha, bash_files = osha, fsha
                if mode == "pash":
                    sig = pash_signals(lg, e); row.update(sig); row["state"] = state_of(sig, res)
                    row["same_as_bash"] = (osha == bash_sha and fsha == bash_files)
                    for d in Path("/tmp").glob("pash_*"): shutil.rmtree(d, ignore_errors=True)
                elif rep >= 1:
                    row["same_as_bash"] = (osha == bash_sha and fsha == bash_files)
                out.write(json.dumps(row) + "\n"); out.flush()
                if os.environ.get("KEEP_OUTPUTS", "0") != "1" and o.stat().st_size > 1_000_000: o.write_bytes(b"")  # hash recorded above; the bytes are not kept
                extra = f" state={row.get('state')} sent={row.get('regions_sent')} compiled={row.get('regions_parallel')} exec={row.get('executed_compiled_err')}/{row.get('executed_compiled_log')} same={row.get('same_as_bash')}" if mode == "pash" else ""
                print(f"  {mode:4s} r{rep} {res['seconds']:8.2f}s rc={res['rc']} out={row['out_bytes']}B files={nfiles}{extra}", flush=True)
    out.close()

if __name__ == "__main__":
    main()
