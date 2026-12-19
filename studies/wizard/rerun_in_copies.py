"""Run the wizard again on every project of Study 5, in copies of the projects, with the current DDC.

    python studies/wizard/rerun_in_copies.py SCRATCH [key ...]

SCRATCH is a folder for the copies (it can be large: files over 30 MB are linked, not copied).

Each project is copied (files over 30 MB linked, not copied) into MIRROR; the study's answers are
rewritten to point at the copy; the wizard writes into studies/loaders/<key>/results/rerun_<v>/wizard/.
The projects themselves are not touched."""
import json, os, re, shlex, shutil, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


def local_paths() -> dict:
    """Paths of this machine, from studies/wizard/paths.local.env (not in git)."""
    f = REPO / "studies/wizard/paths.local.env"
    if not f.exists():
        sys.exit(f"missing {f}: copy paths.example.env beside it and fill it in")
    found = {}
    for line in f.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            if v.strip():
                found[k.strip()] = v.strip().strip('"')
    missing = [k for k in ("Z", "O", "H", "C", "ENVS") if k not in found]
    if missing:
        sys.exit(f"{f} does not give {', '.join(missing)}")
    return found


LOCAL = local_paths()
S = Path(sys.argv[1]); MIRROR = S / "mirror"; MIRROR.mkdir(exist_ok=True)
ONLY = set(sys.argv[2:])
VER = "1.17.1"
VARS = {k: LOCAL[k] for k in ("Z", "O", "H", "C", "ENVS")}
VARS["P"] = VARS["C"] + "/ddc_ext/bin/python"
expand = lambda t: re.sub(r"\$(\w+)", lambda m: VARS.get(m.group(1), m.group(0)), t)  # noqa: E731

runs = []
for script in ("run_trials.sh", "run_heldout.sh"):
    text = re.sub(r"\\\n\s*", " ", (REPO / "studies/wizard" / script).read_text())
    for line in text.splitlines():
        m = re.match(r"^((?:[A-Z_]+=\S+\s+)*)t (\S+) (\S+)((?:\s+[A-Z_]+=\S+)*)\s+--\s+(.*)$", line.strip())
        if m:
            pre, key, d, env, cmd = m.groups()
            pre = dict(x.split("=", 1) for x in pre.split())
            runs.append((key, expand(d), {k: expand(v) for k, v in pre.items()},
                         dict(expand(x).split("=", 1) for x in env.split()), expand(cmd)))


def root_of(d):
    for base in (VARS["Z"], VARS["O"], VARS["H"]):
        if d.startswith(base + "/"):
            return base + "/" + d[len(base) + 1:].split("/")[0]
    raise ValueError(d)


TEXT = (".txt", ".json", ".csv", ".yml", ".yaml")
#: folders outside a project that its command reads (Uformer: --train_dir ../datasets/...)
OUTSIDE = {"uformer": [LOCAL["DATASETS"]]} if "DATASETS" in LOCAL else {}


def mirror(root):
    dst = MIRROR / Path(root).name
    if dst.exists():
        return dst
    src = os.path.realpath(root)
    subprocess.run(["rsync", "-a", "--max-size=30M", "--exclude=.venv", f"{src}/", f"{dst}/"], check=True)
    # lists of files and configurations are copied whatever their size: the wizard reads them
    subprocess.run(["rsync", "-a", "--exclude=.venv", "--include=*/"] + [f"--include=*{x}" for x in TEXT]
                   + ["--exclude=*", f"{src}/", f"{dst}/"], check=True)
    for dirpath, dirs, files in os.walk(src):
        dirs[:] = [x for x in dirs if x != ".venv"]
        for f in files:
            p = Path(dirpath) / f
            try:
                if p.is_symlink() or p.stat().st_size <= 30 * 2 ** 20 or p.suffix in TEXT:
                    continue
            except OSError:
                continue
            q = dst / p.relative_to(src)
            if not q.exists():
                q.parent.mkdir(parents=True, exist_ok=True)
                q.symlink_to(p)
    return dst


log = []
for key, d, pre, env_vars, cmd in runs:
    if ONLY and key not in ONLY:
        continue
    if key == "mgfrofr":
        log.append((key, "skipped: its training command does not run at the audited commit", 0)); continue
    folder = REPO / "studies/loaders" / key
    out = folder / "results" / f"rerun_{VER}" / "wizard"
    if out.exists():
        shutil.rmtree(out)          # our own earlier output of this same rerun, inside the DDC repository
    out.mkdir(parents=True)
    root = root_of(d); real = os.path.realpath(root)
    t0 = time.time()
    dst = mirror(root)
    pairs = {real: str(dst), root: str(dst)}
    if "Z_ALIAS" in LOCAL:          # the same project written under the folder's other name
        pairs[root.replace(VARS["Z"] + "/", LOCAL["Z_ALIAS"] + "/")] = str(dst)
    for extra in OUTSIDE.get(key, []):
        pairs[extra] = str(mirror(extra))
    order = sorted(pairs, key=len, reverse=True)

    def swap(t):
        for k in order:
            t = t.replace(k, pairs[k])
        return t
    cwd = swap(d)
    # lists the study's wizard wrote in the project name the project's own absolute paths
    for f in dst.rglob("*"):
        if f.suffix in TEXT and f.is_file() and not f.is_symlink() and ".git" not in f.parts:
            try:
                t = f.read_text()
            except (UnicodeDecodeError, OSError):
                continue
            if any(k in t for k in order):
                f.write_text(swap(t))
    answers = json.loads((folder / "answers.wizard.json").read_text())
    ans = out / "answers.json"
    ans.write_text(swap(json.dumps(answers, indent=2)) + "\n")
    python = pre.get("PY_FOR", VARS["P"])
    extra = [swap(x) for x in pre.get("EXTRA_PATH", "").split(":") if x]
    env = {"CUDA_VISIBLE_DEVICES": "", "OMP_NUM_THREADS": "1", "DDC_TRACE_IMAGES": "0",
           "PYTHONPATH": os.pathsep.join(extra + [str(REPO)]), "PATH": "/usr/bin:/bin",
           "HOME": str(Path.home()), "USER": os.environ.get("USER", ""),
           **{k: swap(v) for k, v in env_vars.items()}}
    contract = folder / "contract.yml"
    argv = ["taskset", "-c", "4", python, "-m", "treatment_identity.wizard", "--cwd", cwd, "--answers", str(ans),
            "--out", str(out), "--follow-config", *(["--contract", str(contract)] if contract.exists() else []),
            "--", *shlex.split(swap(cmd))]
    try:
        r = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=3600)
        (out / "console.txt").write_text(r.stdout[-20000:] + "\n--- stderr ---\n" + r.stderr[-20000:])
        q = re.search(r"QUESTION \[(.+?)\]", r.stdout)
        status = ("ok" if r.returncode == 0 else f"question {q.group(1)}" if q
                  else "error: " + ((r.stderr.strip().splitlines() or [""])[-1][:150]))
    except subprocess.TimeoutExpired:
        status = "timeout"
    log.append((key, status, round(time.time() - t0)))
    print(*log[-1], sep=" | ", flush=True)
    # the copies' location means nothing to a reader: written /path/to/, as elsewhere in the repository
    for f in out.iterdir():
        if f.is_file() and f.suffix in (".md", ".json", ".jsonl", ".txt", ".csv"):
            t = f.read_text(errors="replace")
            if str(MIRROR) + "/" in t:
                f.write_text(t.replace(str(MIRROR) + "/", "/path/to/"))
json.dump(log, open(S / f"log_{int(time.time())}.json", "w"), indent=1)
print("done", flush=True)
