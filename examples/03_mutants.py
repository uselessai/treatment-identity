"""Step 3: validate the validation on your own loader, by mutation.

    python examples/03_mutants.py

A check is only worth something if it fails when the property it checks is
broken, and passes when it is not. This script makes copies of the toy
project's data.py with ONE line changed, each line a realistic defect, and runs
the same requirements on every copy. Each defect should make exactly its own
requirement fail, and the unchanged loader should pass everything. The same
procedure, with eleven defects, is Study 1 of the article; with your own loader,
write the mutations that matter for your experiment.

Writes examples/out/mutants.md (the table), mutants.csv, and for every copy
out/mutants/<name>/data.py and its certificate with report.
"""
import argparse
import csv
import importlib.util
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from toy_adapter import ToyAdapter                                       # noqa: E402
from treatment_identity import (Certificate, ContentContract,            # noqa: E402
                                StreamContract, check_channel_content)
from treatment_identity.profile import describe_loader                   # noqa: E402
from treatment_identity.requirements import combine, judge, load_contract  # noqa: E402

ORIGINAL = (HERE / "toy_project" / "data.py").read_text()

# name: (line in data.py, the line that replaces it, check that must fail, what it does)
MUTANTS = {
    "frozen_window": (
        "        window = names[start:start + self.num_frame]",
        "        window = names[:self.num_frame]",
        "requirement:window", "draws a start position, then always returns the first frames"),
    "made_input": (
        "        lq = [cv2.imread(str(self.lq_root / clip / n)) for n in window]",
        "        lq = [cv2.GaussianBlur(f, (5, 5), 2) for f in gt]",
        "requirement:input", "ignores the stored input and blurs the ground truth instead"),
    "reshape": (
        "        gt, lq = ([f[top:top + p, left:left + p] for f in s] for s in (gt, lq))",
        "        gt, lq = ([cv2.resize(f, (p, p)) for f in s] for s in (gt, lq))",
        "requirement:content", "resizes the whole picture to the patch instead of cropping it"),
    "no_rescale": (
        "        return torch.from_numpy(a.copy()).permute(0, 3, 1, 2).float() / 255.0",
        "        return torch.from_numpy(a.copy()).permute(0, 3, 1, 2).float()",
        "requirement:value_range", "forgets to divide by 255: values in [0, 255]"),
    "fixed_frames": (
        '        self.num_frame = opt["num_frame"]',
        "        self.num_frame = 3",
        "requirement:frames", "ignores the configured number of frames"),
    "grey": (
        "        a = np.stack(frames)[..., ::-1]",
        "        a = np.stack(frames).mean(axis=-1, keepdims=True).repeat(3, axis=-1)",
        "channel_content", "turns every frame grey and copies it to three channels"),
}

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                             epilog="examples:\n  python examples/03_mutants.py\n"
                                    "  DDC_TRACE_IMAGES=0 python examples/03_mutants.py      # traces without thumbnails\n"
                                    "  python examples/03_mutants.py --only frozen_window reshape")
ap.add_argument("--only", nargs="+", metavar="COPY", help=f"run only these copies (and the original): {', '.join(MUTANTS)}")
args = ap.parse_args()

requirements = combine({}, load_contract(HERE / "contract.yml"), "contract.yml")
distinct = ContentContract(lq=StreamContract(channels=3, require_distinct_channels=True),
                           gt=StreamContract(channels=3, require_distinct_channels=True))


def run(name: str, source: str) -> Certificate:
    folder = HERE / "out" / "mutants" / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "data.py").write_text(source)
    spec = importlib.util.spec_from_file_location(f"toy_data_{name}", folder / "data.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    adapter = ToyAdapter(dataset_class=module.ClipDataset)
    cert = Certificate(f"{adapter.name} [{name}]", "contract.yml, and distinct colour channels")
    profile = describe_loader(adapter)
    for r in judge(profile, requirements):
        cert.add(r)
    cert.add(check_channel_content(adapter, Path(tempfile.mkdtemp()), distinct))
    cert.profile = profile
    cert.write(folder / "certificate.json")
    return cert


rows = []
copies = {"original": (None, None, None, "the loader as it is (control: everything must pass)")}
copies.update({k: v for k, v in MUTANTS.items() if not args.only or k in args.only})
for name, (line, new, target, what) in copies.items():
    if line is not None:
        assert ORIGINAL.count(line) == 1, f"{name}: the line to change is not in data.py"
    cert = run(name, ORIGINAL if line is None else ORIGINAL.replace(line, new))
    failed = {g["gate"] for g in cert.gates if g["status"] == "FAIL"}
    wanted = set() if target is None else {target}
    verdict = "as expected" if failed == wanted else "MISSED" if not failed >= wanted else "EXTRA FAILURE"
    rows.append({"copy": name, "what the changed line does": what,
                 "line changed": "" if line is None else f"{line.strip()}  ->  {new.strip()}",
                 "must fail": target or "nothing", "failed": ", ".join(sorted(failed)) or "nothing",
                 "result": verdict})
    print(f"{name:14s} must fail: {target or 'nothing':26s} failed: {', '.join(sorted(failed)) or 'nothing':26s} {verdict}")

out = HERE / "out"
with open(out / "mutants.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
md = ["# Validating the checks by mutation\n",
      "Each row is a copy of `toy_project/data.py` with one line changed. Every copy is checked against the "
      "same requirements (`contract.yml`, plus distinct colour channels). A good check fails on the copy that "
      "breaks its property, and on no other; the unchanged loader passes everything.\n",
      "Files: [mutants.csv](mutants.csv) · each copy's code, certificate and report in `mutants/<copy>/`.\n",
      "| Copy | What the changed line does | Must fail | Failed | Result | Report |", "|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| `{r['copy']}` | {r['what the changed line does']} | `{r['must fail']}` | `{r['failed']}` | "
              f"{'✅' if r['result'] == 'as expected' else '❌'} {r['result']} | [report](mutants/{r['copy']}/certificate.md) |")
md.append("\n## The changed lines\n")
for r in rows[1:]:
    md.append(f"- `{r['copy']}`: `{r['line changed']}`")
(out / "mutants.md").write_text("\n".join(md) + "\n")
print("wrote out/mutants.md and out/mutants.csv")
sys.exit(0 if all(r["result"] == "as expected" for r in rows) else 1)
