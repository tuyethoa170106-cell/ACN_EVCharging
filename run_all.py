"""Run the whole project again, in order, with the Python that runs this script:
    Notebook_A -> Notebook_B -> src/export_cd_inputs.py -> Notebook_C -> Notebook_D -> src/diag_feature_sets.py -> src/audit_data.py -> report/gallery.html

    python run_all.py            every step (about 70 minutes on a 2-core laptop; Notebook_D takes most of it)
    python run_all.py C D        only the steps named (A, B, export, C, D, diag, audit, gallery)

Use the same Python as the notebook kernel (in VS Code: Terminal > New Terminal, then for the Microsoft Store Python: py -3.12 run_all.py).
Each notebook is saved in place with its outputs and every figure inside it. Progress and any error are printed and written to
report/run_log.txt; if a step fails, the run stops there (later steps need its output) and the log names the cell and the error.
"""
import os, sys, json, time, tempfile, pathlib, subprocess, datetime

ROOT = pathlib.Path(__file__).resolve().parent
# same native-thread caps as Ô 0 of the notebooks, set here so every kernel started below inherits them
for _v in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")
os.environ.setdefault("OMP_NUM_THREADS", str(max(1, min(4, os.cpu_count() or 1))))
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
os.chdir(ROOT)
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
LOG = ROOT / "report" / "run_log.txt"; LOG.parent.mkdir(exist_ok=True)

def log(msg=""):
    print(msg, flush=True)
    with open(LOG, "a", encoding="utf-8") as f: f.write(msg + "\n")

NOTEBOOKS = {"A": "Notebook_A_ACN_EVCharging.ipynb", "B": "Notebook_B_ACN_EVCharging.ipynb",
             "C": "Notebook_C_ACN_EVCharging.ipynb", "D": "Notebook_D_ACN_EVCharging.ipynb"}
SCRIPTS = {"export": "src/export_cd_inputs.py", "diag": "src/diag_feature_sets.py", "audit": "src/audit_data.py"}
ORDER = ["A", "B", "export", "C", "D", "diag", "audit", "gallery"]
steps = [s for s in ORDER if s in sys.argv[1:]] or ORDER

log(f"\n===== run_all {datetime.datetime.now():%Y-%m-%d %H:%M} | Python {sys.version.split()[0]} | {sys.executable}")
log(f"steps: {' -> '.join(steps)}")

# tools that execute notebooks (installed into this Python if missing; they do not change any analysis library)
for mod in ["nbformat", "nbclient", "ipykernel"]:
    try: __import__(mod)
    except ImportError:
        log(f"installing {mod} ..."); subprocess.check_call([sys.executable, "-m", "pip", "install", "--disable-pip-version-check", mod])
import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

# a kernel that is exactly this Python: a kernel called python3 registered by another Python would otherwise be used
kroot = pathlib.Path(tempfile.mkdtemp(prefix="acn_kernel_")); kdir = kroot / "kernels" / "acn-run"; kdir.mkdir(parents=True)
json.dump({"argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"], "display_name": "ACN run_all", "language": "python"},
          open(kdir / "kernel.json", "w", encoding="utf-8"))
os.environ["JUPYTER_PATH"] = str(kroot) + os.pathsep + os.environ.get("JUPYTER_PATH", "")

def run_notebook(tag):
    path = ROOT / NOTEBOOKS[tag]; nb = nbformat.read(path, as_version=4)
    code = [c for c in nb.cells if c.cell_type == "code"]; t0 = time.time()
    def on_start(cell, cell_index, **kw):
        k = next((i for i, c in enumerate(code, 1) if c is cell), 0)
        first = (cell.source.strip().splitlines() or [""])[0][:70]
        print(f"   {tag} cell {k}/{len(code)} ({time.time() - t0:5.0f} s) {first}", flush=True)
    client = NotebookClient(nb, timeout=None, kernel_name="acn-run", resources={"metadata": {"path": str(ROOT)}}, on_cell_start=on_start)
    died = None
    try:
        client.execute(); ok = True
    except CellExecutionError:
        ok = False
    except Exception as e:                                   # DeadKernelError and the like: the kernel process stopped (usually out of RAM)
        ok = False; died = f"{type(e).__name__}: {e}"
    nbformat.write(nb, path)
    figs = sum(1 for c in code for o in c.get("outputs", []) if "image/png" in o.get("data", {}))
    errs = [(i, c, o) for i, c in enumerate(code, 1) for o in c.get("outputs", []) if o.get("output_type") == "error"]
    if ok and not errs:
        log(f"OK  {NOTEBOOKS[tag]}: {len(code)} code cells, {figs} figures shown, {time.time() - t0:.0f} s"); return True
    if died:
        done = sum(1 for c in code if c.get("execution_count"))
        log(f"ERROR in {NOTEBOOKS[tag]}: the kernel stopped after {done} of {len(code)} code cells ({died}). This almost always means the computer ran out of RAM: "
            "close the browser and other programs, then run again (python run_all.py {tag}).".replace("{tag}", tag))
        return False
    i, c, o = errs[0] if errs else (0, None, {"ename": "error", "evalue": "see the notebook"})
    log(f"ERROR in {NOTEBOOKS[tag]}, code cell {i} of {len(code)}: {o.get('ename')}: {o.get('evalue')}")
    if c is not None: log("   cell starts with: " + "\n   ".join(c.source.splitlines()[:4]))
    return False

def run_script(tag):
    t0 = time.time(); p = subprocess.run([sys.executable, SCRIPTS[tag]], capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = "\n   ".join((p.stdout + p.stderr).strip().splitlines()[-4:])
    if p.returncode == 0: log(f"OK  {SCRIPTS[tag]} ({time.time() - t0:.0f} s)\n   {tail}"); return True
    log(f"ERROR in {SCRIPTS[tag]} (exit {p.returncode}):\n   {tail}"); return False

def gallery():
    """report/gallery.html: every figure of report/ and report/cd/ on one page, in the order of the pipeline."""
    groups = [("Notebook_A và B (report/)", sorted((ROOT / "report").glob("fig_*.png"))), ("Notebook_C và D (report/cd/)", sorted((ROOT / "report" / "cd").glob("fig_*.png")))]
    html = ["<!DOCTYPE html><html lang='vi'><meta charset='utf-8'><title>ACN EV charging: figures</title>",
            "<style>body{font-family:system-ui,sans-serif;margin:24px;color:#1f2430;background:#fcfcfb}h1{color:#2a78d6}h2{color:#d55181;border-bottom:2px solid #f2a7c3;padding-bottom:4px}"
            ".g{display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:18px}figure{margin:0;background:#fff;border:1px solid #e3e8f2;border-radius:8px;padding:10px}"
            "img{width:100%;height:auto}figcaption{font-size:13px;color:#4a5160;margin-top:6px;font-family:ui-monospace,monospace}</style>",
            f"<h1>ACN EV charging: {sum(len(g) for _, g in groups)} figures</h1><p>Generated by run_all.py on {datetime.datetime.now():%Y-%m-%d %H:%M}. Every file is also in the folder shown in the caption.</p>"]
    for title, files in groups:
        html.append(f"<h2>{title}: {len(files)} figures</h2><div class='g'>")
        html += [f"<figure><img src='{f.relative_to(ROOT / 'report').as_posix()}' loading='lazy'><figcaption>{f.relative_to(ROOT).as_posix()}</figcaption></figure>" for f in files]
        html.append("</div>")
    (ROOT / "report" / "gallery.html").write_text("\n".join(html), encoding="utf-8")
    log(f"OK  report/gallery.html: {sum(len(g) for _, g in groups)} figures"); return True

t_all = time.time()
for s in steps:
    log(f"--- {s} start {datetime.datetime.now():%H:%M:%S}")
    ok = run_notebook(s) if s in NOTEBOOKS else run_script(s) if s in SCRIPTS else gallery()
    if not ok:
        log(f"STOPPED at {s}. Send report/run_log.txt (and a screenshot of the red cell) to get help."); sys.exit(1)
log(f"===== ALL STEPS OK in {(time.time() - t_all) / 60:.0f} minutes")
