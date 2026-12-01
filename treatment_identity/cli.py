"""The command line of DDC: run it on a loader without writing a script.

    python -m treatment_identity <command> [options]     (or: treatment-identity <command> ...)

Every command has its own --help, with examples.
"""
from __future__ import annotations

import argparse
import importlib
import importlib.util
import inspect
import json
import sys
from pathlib import Path

from ._version import __version__

MAIN_HELP = """\
DDC, the data-delivery checker: what does a training data loader deliver,
and does it meet what the experiment requires?

commands:
  profile    describe what a loader delivers (no requirement, no verdict)
  check      judge a loader against the requirements of a contract file
  wizard     connect through the project's own training command, no adapter
  report     write the readable report of a JSON written earlier
  selftest   check that DDC's checks discriminate in this environment
  requirements  every requirement a contract can declare, with its values (--template: a contract to fill in)

Every run writes JSON (the record), a Markdown report next to it (<name>.md)
and what DDC did, step by step (<name>.trace.md).

examples:
  python -m treatment_identity profile --adapter my_adapter.py:MyAdapter
  python -m treatment_identity check --adapter my_adapter.py:MyAdapter --contract contract.yml
  python -m treatment_identity wizard --cwd /path/to/project -- python train.py -opt options.yml
  python -m treatment_identity report out/certificate.json
  python -m treatment_identity selftest
  python -m treatment_identity requirements --template > contract.yml

  python -m treatment_identity <command> --help     help and examples of one command
"""

PROFILE_HELP = """\
examples:
  # the adapter class MyAdapter in the file my_adapter.py
  python -m treatment_identity profile --adapter my_adapter.py:MyAdapter

  # the only adapter class in a file, results in another folder
  python -m treatment_identity profile --adapter examples/toy_adapter.py --out results/toy

  # an adapter that takes arguments, and an importable module instead of a file
  python -m treatment_identity profile --adapter my_project.ddc:MyAdapter --adapter-args '{"root": "/data/repo"}'

writes <out>/<name>.json, <name>.md (the report) and <name>.trace.md (step by step)
"""

CHECK_HELP = """\
the contract is a YAML (or JSON) file of requirements (every one, with its values:
python -m treatment_identity requirements; guide: docs/CONTRACTS.md), for example:

  requirements:
    frames: 5             # frames per item
    window: moves         # 'moves' or 'fixed'
    input: stored         # 'stored' (read from disk) or 'made' (built by the loader)
    content: crop         # 'crop', 'rescale' or 'reshape'
    value_range: [0, 1]
    channels: 3
    patch: 128            # side of the delivered GT, or [height, width]
    operator_order: random   # needs an adapter with a CallRecorder
    operations: {sharpen: 1} # times per delivered frame

examples:
  python -m treatment_identity check --adapter my_adapter.py:MyAdapter --contract contract.yml

  # also run the checks with their own fixtures: frame window, value range with the
  # 0/255 anchors, distinct colour channels
  python -m treatment_identity check --adapter examples/toy_adapter.py --contract examples/contract.yml --strict

  # in a CI job: exit status 1 if any requirement is contradicted
  python -m treatment_identity check --adapter my_adapter.py --contract contract.yml --out ci/ddc || exit 1

exit status: 0 no requirement contradicted, 1 at least one FAIL, 2 the contract has a problem or the loader could not be run
writes <out>/<name>.json, <name>.md, <name>.checks.csv and <name>.trace.md
"""

WIZARD_NOTE = """\
The wizard has its own options: see  python -m treatment_identity wizard --help
"""


# ------------------------------------------------------------------ adapters
def load_adapter(spec: str, args_json: str | None = None):
    """An adapter from 'file.py:Class', 'file.py' (its only adapter class) or 'module:Class'."""
    target, _, cls_name = spec.partition(":")
    if target.endswith(".py") or Path(target).exists():
        path = Path(target).resolve()
        if not path.exists():
            raise SystemExit(f"no such file: {target}")
        sys.path.insert(0, str(path.parent))                    # its own helpers import
        mod_spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(mod_spec)
        sys.modules[path.stem] = module
        mod_spec.loader.exec_module(module)
    else:
        sys.path.insert(0, str(Path.cwd()))
        module = importlib.import_module(target)
    if cls_name:
        cls = getattr(module, cls_name, None)
        if cls is None:
            raise SystemExit(f"{target} has no class {cls_name}")
    else:
        found = [c for _, c in inspect.getmembers(module, inspect.isclass)
                 if c.__module__ == module.__name__ and hasattr(c, "build") and hasattr(c, "sample")]
        if len(found) != 1:
            names = ", ".join(c.__name__ for c in found) or "none"
            raise SystemExit(f"{target}: give the class as {target}:<Class> (adapter classes found: {names})")
        cls = found[0]
    kwargs = json.loads(args_json) if args_json else {}
    return cls(**kwargs)


def _add_adapter_args(p):
    p.add_argument("--adapter", required=True, metavar="FILE.py[:Class] | module:Class",
                   help="the adapter: a Python file and the class in it (the class may be omitted "
                        "when the file has only one), or an importable module and class")
    p.add_argument("--adapter-args", metavar="JSON",
                   help='keyword arguments for the adapter class, as JSON, e.g. \'{"root": "/data/repo"}\'')
    p.add_argument("--out", type=Path, default=Path("ddc_out"), help="folder for the results (default: ddc_out)")


# ------------------------------------------------------------------ commands
def cmd_profile(args) -> int:
    from .profile import describe_loader
    from .report import write_profile
    adapter = load_adapter(args.adapter, args.adapter_args)
    profile = describe_loader(adapter)
    files = write_profile(profile, args.out / f"{args.name}.json")
    for part in ("streams", "operators", "content", "window", "input_source"):
        p = profile.get(part) or {}
        note = p.get("note") if isinstance(p, dict) else None
        if part == "streams":
            note = "; ".join(f"{k}: {v['shape']} in {v['range']}, {v['channels']} channel(s)"
                             for k, v in p.items() if isinstance(v, dict) and "shape" in v)
        print(f"  {part:13s} {note or '-'}")
    print("wrote " + ", ".join(str(f) for f in files[:4]))
    return 0


def cmd_check(args) -> int:
    from .certificate import Certificate
    from .profile import describe_loader
    from .requirements import combine, judge, load_contract
    adapter = load_adapter(args.adapter, args.adapter_args)
    contract = load_contract(args.contract)
    try:
        requirements = combine({}, contract, str(args.contract))
    except ValueError as exc:
        print(f"{args.contract}: {exc}", file=sys.stderr)
        return 2
    if not requirements:
        raise SystemExit(f"{args.contract} declares no requirement (expected a 'requirements:' section)")
    cert = Certificate(getattr(adapter, "name", type(adapter).__name__), f"the requirements of {args.contract}")
    try:
        profile = describe_loader(adapter)
    except Exception as exc:                                    # noqa: BLE001
        print(f"the loader could not be run: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    for result in judge(profile, requirements):
        cert.add(result)
    if args.strict:
        import tempfile
        from .adapter import ContentContract, StreamContract
        from .checks import check_channel_content, check_temporal_window, check_value_range
        work = Path(tempfile.mkdtemp(prefix="ddc_check_"))
        declared = (contract.get("requirements") or {})
        if declared.get("window") == "moves" and int(declared.get("frames", 2)) > 1:
            cert.add(check_temporal_window(adapter, work, num_frames=int(declared.get("frames", 5))))
        if declared.get("value_range") or declared.get("channels"):
            lo_hi = tuple(declared["value_range"]) if declared.get("value_range") else None
            ch = int(declared["channels"]) if declared.get("channels") else None
            stream = StreamContract(value_range=lo_hi, require_range_extrema=lo_hi is not None,
                                    channels=ch, require_distinct_channels=bool(ch and ch > 1))
            content = ContentContract(lq=stream, gt=stream)
            if lo_hi:
                cert.add(check_value_range(adapter, work, content))
            if ch:
                cert.add(check_channel_content(adapter, work, content))
    cert.profile = profile
    path = cert.write(args.out / f"{args.name}.json")
    print(cert.summary())
    print(f"wrote {path}, {path.with_suffix('.md')}, {path.with_suffix('.checks.csv')}, "
          f"{path.with_suffix('')}.trace.md")
    return 1 if cert.status == "FAIL" else 0


def cmd_report(args) -> int:
    from .report import main as report_main
    return report_main([str(f) for f in args.files])


TEMPLATE = """\
# What the loader must deliver. Keep the lines you need, delete the others.
# Every requirement: python -m treatment_identity requirements
# Guide: https://github.com/uselessai/treatment-identity/blob/main/docs/CONTRACTS.md
requirements:
  frames: 5               # frames per item
  window: moves           # moves | fixed: does the frame window change between items?
  input: stored           # stored | made: is the degraded input read from disk, or made from the GT?
  content: crop           # crop | rescale | reshape: what happens to the picture
  patch: 256              # side of the delivered GT, or [height, width]
  scale: 1                # GT size / input size (super-resolution: 2, 4, ...)
  rotation: allowed       # none | present | allowed
  value_range: [0, 1]     # smallest and largest value allowed
  channels: 3             # channels of the GT
  # operator_order: random    # fixed | random   (needs recorded operations)
  # operations: {sharpen: 1}  # times per delivered frame (needs recorded operations)
"""


def cmd_requirements(args) -> int:
    from .requirements import CONTRACT_KEYS, SPEC
    if args.template:
        print(TEMPLATE, end="")
        return 0
    print("A contract is a YAML (or JSON) file. At its top level:\n")
    for k, v in CONTRACT_KEYS.items():
        print(f"  {k:13s} {v}")
    print("\nThe requirements, under 'requirements:':\n")
    for name, (values, example, rule, ways) in SPEC.items():
        print(f"  {name}: {example}")
        print(f"      values: {values}")
        print(f"      judged: {rule}")
        print(f"      by:     {ways}\n")
    print("A requirement the contract does not declare is not judged (its observation is in the profile).")
    print("Write a contract to start from:  python -m treatment_identity requirements --template > contract.yml")
    return 0


def cmd_selftest(args) -> int:
    try:
        import selftest
    except ImportError:
        root = Path(__file__).resolve().parents[1]
        sys.path.insert(0, str(root))
        import selftest
    return selftest.main()


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="python -m treatment_identity", description=MAIN_HELP,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", action="version", version=f"treatment-identity {__version__}")
    sub = ap.add_subparsers(dest="command", metavar="<command>")

    p = sub.add_parser("profile", help="describe what a loader delivers (no requirement, no verdict)",
                       description="Describe what a loader delivers: shapes, value ranges, channels, frame "
                                   "window, whether the input is read or made, crop/rescale/reshape, "
                                   "operations. No requirement and no verdict.",
                       epilog=PROFILE_HELP, formatter_class=argparse.RawDescriptionHelpFormatter)
    _add_adapter_args(p)
    p.add_argument("--name", default="profile", help="file name of the results, without extension (default: profile)")
    p.set_defaults(func=cmd_profile)

    p = sub.add_parser("check", help="judge a loader against the requirements of a contract file",
                       description="Describe what a loader delivers and judge it against every requirement "
                                   "of a contract file; write a certificate with its report.",
                       epilog=CHECK_HELP, formatter_class=argparse.RawDescriptionHelpFormatter)
    _add_adapter_args(p)
    p.add_argument("--contract", type=Path, required=True, help="YAML or JSON file of requirements")
    p.add_argument("--strict", action="store_true",
                   help="also run the checks that use their own fixtures (frame window; value range with "
                        "the 0/255 anchors; distinct colour channels), for the requirements declared")
    p.add_argument("--name", default="certificate", help="file name of the results, without extension "
                                                         "(default: certificate)")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("wizard", help="connect through the project's own training command, no adapter",
                       add_help=False, description=WIZARD_NOTE)
    p.set_defaults(func=None)

    p = sub.add_parser("report", help="write the readable report of a JSON written earlier",
                       description="Write <name>.md (and <name>.checks.csv for a certificate) next to "
                                   "profile or certificate JSON files written earlier.",
                       epilog="examples:\n  python -m treatment_identity report out/certificate.json\n"
                              "  python -m treatment_identity report studies/loaders/*/results/*.json\n",
                       formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+", type=Path, help="profile or certificate JSON files")
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("requirements", help="every requirement a contract can declare, with its values",
                       description="List every requirement a contract can declare: its values, how DDC "
                                   "judges it and the ways of connecting that can judge it.",
                       epilog="examples:\n  python -m treatment_identity requirements\n"
                              "  python -m treatment_identity requirements --template > contract.yml\n",
                       formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--template", action="store_true", help="print a commented contract to fill in")
    p.set_defaults(func=cmd_requirements)

    p = sub.add_parser("selftest", help="check that DDC's checks discriminate in this environment",
                       description="A reference loader must pass every delivery check, six loaders with "
                                   "one introduced defect each must fail exactly their own check, and "
                                   "separability and geometry must tell equal from different.",
                       epilog="example:\n  python -m treatment_identity selftest     # ends with SELF-TEST PASSED\n",
                       formatter_class=argparse.RawDescriptionHelpFormatter)
    p.set_defaults(func=cmd_selftest)
    return ap


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ["wizard"]:                       # the wizard parses its own options
        from .wizard import main as wizard_main
        return wizard_main(argv[1:])
    ap = build_parser()
    args = ap.parse_args(argv)
    if not getattr(args, "func", None):
        ap.print_help()
        return 0
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
