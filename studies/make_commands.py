#!/usr/bin/env python3
"""Every call of DDC on the article's projects, as command lines: studies/COMMANDS.md.

    python studies/make_commands.py

For each loader of the article it writes the command that profiles it through
its adapter (Studies 3 and 4), the check against the requirements of Study 4
where there are some, and the command that connects through the project's own
training command (Study 5), with what the study obtained. The training
commands are read from studies/wizard/run_trials.sh and run_heldout.sh, which
ran Study 5; the adapters are those of studies/adapters and studies/old_film.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data_1.14.0"
LOADERS = HERE / "loaders"
OUT = HERE / "COMMANDS.md"

# clone folder on the study machine -> the name of the repository a reader clones
CLONE = {"zKAIR": "KAIR", "zRestormer": "Restormer", "zGFPGAN": "GFPGAN", "zDDColor": "DDColor",
         "zBasicSR": "BasicSR", "zZero-DCE": "Zero-DCE", "zMPRNet": "MPRNet", "zUformer": "Uformer",
         "zpix2pix": "pytorch-CycleGAN-and-pix2pix", "zmmagic": "mmagic", "zLaMa": "lama",
         "zE2FGVI": "E2FGVI", "zProPainter": "ProPainter", "zDiffuEraser/repo": "DiffuEraser",
         "zMgfrOFR": "MgfrOFR", "zVRT": "VRT"}

# loader -> (study, task, project, repository, commit)
SUBJECTS = {
    "kair_video": ("3", "Video super-resolution", "KAIR", "https://github.com/cszn/KAIR", "fc1732f4a451"),
    "kair_blindsr": ("3, 4", "Blind image super-resolution", "KAIR", "https://github.com/cszn/KAIR", "fc1732f4a451"),
    "uformer": ("3", "Image restoration", "Uformer", "https://github.com/ZhendongWang6/Uformer", "65fc970a8ffc"),
    "mprnet": ("3", "Image restoration", "MPRNet", "https://github.com/swz30/MPRNet", "43feb2aed45f"),
    "zerodce": ("3, 4", "Low-light enhancement", "Zero-DCE", "https://github.com/Li-Chongyi/Zero-DCE", "e0f4adc54d0f"),
    "mmagic": ("3", "Video super-resolution", "MMagic", "https://github.com/open-mmlab/mmagic", "0a560bba9b79"),
    "pix2pix_colorization": ("3", "Colourisation", "pix2pix", "https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix", "2a7afba2895d"),
    "restormer": ("3", "Image restoration", "Restormer", "https://github.com/swz30/Restormer", "68dc6ac472db"),
    "ddcolor_lab": ("3, 4", "Colourisation", "DDColor", "https://github.com/piddnad/DDColor", "2adb63f2656a"),
    "basicsr_reds": ("3", "Video super-resolution", "BasicSR", "https://github.com/XPixelGroup/BasicSR", "8d56e3a045f9"),
    "diffueraser": ("3", "Video inpainting", "DiffuEraser", "https://github.com/lixiaowen-xw/DiffuEraser", "8e6f279ac753"),
    "e2fgvi": ("3", "Video inpainting", "E2FGVI", "https://github.com/MCG-NKU/E2FGVI", "709cbe319edc"),
    "gfpgan": ("3, 4", "Face restoration", "GFPGAN", "https://github.com/TencentARC/GFPGAN", "7552a7791caa"),
    "lama": ("3, 4", "Image inpainting", "LaMa", "https://github.com/advimman/lama", "786f5936b27f"),
    "propainter": ("3", "Video inpainting", "ProPainter", "https://github.com/sczhou/ProPainter", "e870e79321c3"),
    "vrt": ("3", "Video super-resolution (KAIR's loader)", "VRT", "https://github.com/JingyunLiang/VRT", "ed9498a9de21"),
    "rtn": ("4", "Old-film restoration", "RTN", "https://github.com/raywzy/Bringing-Old-Films-Back-to-Life", "54df59417c9c"),
    "rrtn": ("4", "Old-film restoration", "RRTN", "https://github.com/mountln/RRTN-old-film-restoration", "832495f24555"),
    "mambaofr": ("4", "Old-film restoration", "MambaOFR", "https://github.com/MaoAYD/MambaOFR", "0a53f6dc9379"),
    "mgfrofr": ("4", "Old-film restoration", "MgfrOFR", "https://github.com/wscffaa/MgfrOFR", "0302b90142d6"),
    "nafnet": ("5 (held out)", "Image restoration", "NAFNet", "https://github.com/megvii-research/NAFNet", "2b4af71ebe09"),
    "realesrgan": ("5 (held out)", "Blind super-resolution", "Real-ESRGAN", "https://github.com/xinntao/Real-ESRGAN", "a4abfb2979a7"),
    "codeformer": ("5 (held out)", "Face restoration", "CodeFormer", "https://github.com/sczhou/CodeFormer", "b33cc7d639d6"),
    "retinexformer": ("5 (held out)", "Low-light enhancement", "Retinexformer", "https://github.com/caiyuanhao1998/Retinexformer", "1e9a0efce4b3"),
    "hat": ("5 (held out)", "Image super-resolution", "HAT", "https://github.com/XPixelGroup/HAT", "1638a9a82258"),
    "edsr": ("5 (held out)", "Image super-resolution", "EDSR", "https://github.com/sanghyun-son/EDSR-PyTorch", "8dba5581a750"),
    "edsr_img": ("5 (held out)", "Image super-resolution, images read on demand", "EDSR", "https://github.com/sanghyun-son/EDSR-PyTorch", "8dba5581a750"),
    "mimounet": ("5 (held out)", "Deblurring", "MIMO-UNet", "https://github.com/chosj95/MIMO-UNet", "5c580135ed1c"),
    "srcnn": ("5 (held out)", "Image super-resolution", "SRCNN", "https://github.com/yjn870/SRCNN-pytorch", "064dbaac0985"),
}

# loader -> (adapter file, class, keyword of the clone folder, clone folder)
ADAPTERS = {
    "kair_video": ("studies/adapters/adapters_kair_video.py", "KairVideoTrainAdapter", "kair_root", "KAIR"),
    "kair_blindsr": ("studies/adapters/adapters_kair_blindsr.py", "KairBlindSRAdapter", "kair_root", "KAIR"),
    "uformer": ("studies/adapters/adapters_uformer.py", "UformerAdapter", "root", "Uformer"),
    "mprnet": ("studies/adapters/adapters_mprnet.py", "MprnetAdapter", "root", "MPRNet"),
    "zerodce": ("studies/adapters/adapters_zerodce.py", "ZeroDceAdapter", "root", "Zero-DCE/Zero-DCE_code"),
    "mmagic": ("studies/adapters/adapters_mmagic.py", "MmagicFramesAdapter", "root", "mmagic"),
    "pix2pix_colorization": ("studies/adapters/adapters_pix2pix_colorization.py", "Pix2pixColorizationAdapter",
                             "root", "pytorch-CycleGAN-and-pix2pix"),
    "restormer": ("studies/adapters/adapters_restormer.py", "RestormerAdapter", "root", "Restormer"),
    "ddcolor_lab": ("studies/adapters/adapters_ddcolor_lab.py", "DDColorLabAdapter", "root", "DDColor"),
    "basicsr_reds": ("studies/adapters/adapters_basicsr_reds.py", "BasicSRRedsAdapter", "basicsr_root", "BasicSR"),
    "diffueraser": ("studies/adapters/adapters_diffueraser.py", "DiffuEraserAdapter", "root", "DiffuEraser"),
    "e2fgvi": ("studies/adapters/adapters_e2fgvi.py", "E2fgviAdapter", "root", "E2FGVI"),
    "gfpgan": ("studies/adapters/adapters_gfpgan.py", "GfpganAdapter", "root", "GFPGAN"),
    "lama": ("studies/adapters/adapters_lama.py", "LamaAdapter", "root", "lama"),
    "propainter": ("studies/adapters/adapters_propainter.py", "ProPainterAdapter", "root", "ProPainter"),
    "vrt": ("studies/adapters/adapters_vrt.py", "VrtTrainAdapter", "kair_root", "KAIR"),
}
# the four old-film systems share one adapter; the texture bank of their degradation is the noise_data
# folder each of them ships (the study used MambaOFR's)
OLD_FILM = {
    "rtn": {"name": "RTN", "repo": "/path/to/Bringing-Old-Films-Back-to-Life", "channels": 3},
    "rrtn": {"name": "RRTN", "repo": "/path/to/RRTN-old-film-restoration", "channels": 1},
    "mambaofr": {"name": "MambaOFR", "repo": "/path/to/MambaOFR", "channels": 3},
    "mgfrofr": {"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3,
                "dataset_module": "basicofr.data.rtn_dataset",
                "degradation_module": "basicofr.data.degradations.core",
                "degradation_path": "basicofr/data/degradations/core.py"},
}
BANK = "/path/to/MambaOFR/noise_data"
STUDY4_CONTRACT = {"kair_blindsr", "gfpgan", "lama", "rtn", "rrtn", "mambaofr", "mgfrofr"}
NOT_RUN = {"mgfrofr": "Its training command does not run at the audited commit (its README names "
                      "scripts/train.py, which is absent, and train.py imports basicofr.archs, which the "
                      "repository does not contain), so it was not connected through the wizard.",
           "srcnn": "Its training data are one HDF5 file, for which the wizard has no stand-in: no profile."}


def path_of(token: str) -> str:
    """A path of the study machine, as a reader would write it."""
    token = token.replace("$Z/", "").replace("$O/", "").replace("$H/", "")
    for study, mine in sorted(CLONE.items(), key=lambda kv: -len(kv[0])):
        if token.startswith(study):
            token = mine + token[len(study):]
            break
    return f"/path/to/{token}"


def trials() -> dict[str, dict]:
    """The training command and environment of each loader, from the scripts that ran Study 5."""
    out = {}
    for script in (HERE / "wizard" / "run_trials.sh", HERE / "wizard" / "run_heldout.sh"):
        text = re.sub(r"\\\n\s*", " ", script.read_text())
        for line in text.splitlines():
            m = re.match(r"^((?:[A-Z_]+=\S+\s+)*)t (\S+) (\S+)((?:\s+[A-Z_]+=\S+)*)\s+--\s+(.*)$", line.strip())
            if not m:
                continue
            prefix, key, cwd, env, command = m.groups()
            command = re.sub(r"\$Z/(z[\w.-]+)", lambda k: path_of("$Z/" + k.group(1)), command)
            env_vars = [e for e in env.split() if e]
            out[key] = {"cwd": path_of(cwd), "command": re.sub(r"\s+", " ", command.strip()),
                        "env": " ".join(f"{e.split('=')[0]}={path_of(e.split('=', 1)[1])}" for e in env_vars),
                        "python": "open-mmlab" if "open-mmlab" in prefix else "diffueraser" if "diffueraser" in prefix
                        else "DART's own" if "zDART" in prefix else "ddc_ext",
                        "extra": "EXTRA_PATH" in prefix}
    return out


def read_json(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def fmt(cmd: str, width: int = 88) -> str:
    """Break a long command over lines, between its arguments (quoted ones kept whole)."""
    raw = re.findall(r"""'[^']*'|"[^"]*"|\S+""", cmd)
    tokens = []                                   # an option and its value stay together
    i = 0
    while i < len(raw):
        tok = raw[i]
        if (tok.startswith("-") and "=" not in tok and i + 1 < len(raw)
                and not raw[i + 1].startswith("-")):
            tok = f"{tok} {raw[i + 1]}"
            i += 1
        tokens.append(tok)
        i += 1
    lines, cur = [], ""
    for tok in tokens:
        if cur and len(cur) + 1 + len(tok) > width:
            lines.append(cur + " \\")
            cur = "    " + tok
        else:
            cur = f"{cur} {tok}" if cur else tok
    return "\n".join(lines + [cur])


def adapter_of(key: str):
    """(adapter file, class, JSON arguments) of a loader, or None."""
    if key in ADAPTERS:
        file, cls, kw, folder = ADAPTERS[key]
        return file, cls, json.dumps({kw: f"/path/to/{folder}"})
    if key in OLD_FILM:
        return "studies/old_film/vp_code.py", "VPCodeAdapter", json.dumps({**OLD_FILM[key], "texture_bank": BANK})
    return None


def commands_section(key: str, runs: dict, base: Path) -> list[str]:
    """The command lines of one loader, with links relative to ``base``."""
    def link(target: Path) -> str:
        import os
        return os.path.relpath(target, base).replace(os.sep, "/")
    md = []
    folder = LOADERS / key
    contract = folder / "contract.yml"
    ad = adapter_of(key)
    if ad:
        file, cls, args = ad
        md.append("**Through its adapter.** From the root of a clone of this repository:\n")
        md.append("```bash\n" + fmt(f"python -m treatment_identity profile --adapter {file}:{cls} "
                                    f"--adapter-args '{args}' --out ddc_out/{key}") + "\n```\n")
        if contract.exists() and key in STUDY4_CONTRACT:
            md.append(f"With its contract ([contract.yml]({link(contract)})):\n")
            md.append("```bash\n" + fmt(f"python -m treatment_identity check --adapter {file}:{cls} "
                                        f"--adapter-args '{args}' --contract studies/loaders/{key}/contract.yml "
                                        f"--out ddc_out/{key}") + "\n```\n")
    if key in runs:
        r = runs[key]
        env = f"{r['env']} " if r["env"] else ""
        k = (f" --contract /path/to/treatment-identity/studies/loaders/{key}/contract.yml"
             if contract.exists() else "")
        wiz = (f"python -m treatment_identity wizard --cwd . --answers ddc_{key}.json{k} --follow-config "
               f"--profile ddc_out/{key}/profile.json --certificate ddc_out/{key}/certificate.json -- {r['command']}")
        notes = [f"environment: `{r['python']}`"]
        if r["extra"]:
            notes.append("plus packages that environment lacked (see `studies/wizard/run_trials.sh`)")
        md.append("**Through its training command (wizard).** In the folder the project trains from, "
                  + ", ".join(notes) + ":\n")
        md.append("```bash\ncd " + r["cwd"] + "\n" + env + fmt(wiz) + "\n```\n")
        answers = folder / "answers.wizard.json"
        if answers.exists():
            md.append(f"The answers of the study: [answers.wizard.json]({link(answers)}).")
        if key in NOT_RUN:
            md.append(f" {NOT_RUN[key]}")
        md.append("\n")
    elif key in NOT_RUN:
        md.append(f"**Through its training command.** {NOT_RUN[key]}\n")
    return md


def main() -> int:
    runs = trials()
    effort = {r["subject"]: r for r in csv.DictReader(open(DATA / "P_effort.csv"))}
    md = ["# Every call of DDC on the article's projects\n",
          "The command lines that check each loader of the article, through its adapter (Studies 3 and 4) and "
          "through the project's own training command (Study 5). Each loader also has its own folder, "
          "`studies/loaders/<loader>/`, with its contract, its answers, its results and these commands. "
          "Written by `studies/make_commands.py` from the scripts that ran the studies.\n",
          "**Before you start.**\n",
          "- Clone each project at the commit given and replace `/path/to/<Project>` by where you cloned it.",
          "- Run DDC in the environment where the project runs, with DDC installed in it "
          "(`pip install \"git+https://github.com/uselessai/treatment-identity.git\"`). The adapter commands are "
          "run from a clone of this repository, which holds the adapters and the contracts.",
          "- Every command writes `<out>/<name>.json`, its report `<name>.md` and `<name>.trace.md`; every "
          "command has `--help`. See [docs/COMMAND_LINE.md](../docs/COMMAND_LINE.md); how to write a contract: "
          "[docs/CONTRACTS.md](../docs/CONTRACTS.md).",
          "- The `--answers` files of the study hold the absolute paths of the study machine. Copy one and change "
          "its paths, or start with a new file name: the wizard then asks what it needs and keeps your answers.",
          "- What the wizard asked on each project, how it was answered, what it printed and wrote: "
          "[wizard/README.md](wizard/README.md).",
          "- The study ran each command on one CPU core with no GPU (`taskset -c 4`, `OMP_NUM_THREADS=1`, "
          "`CUDA_VISIBLE_DEVICES=`).\n",
          "**Checked.** On 1 December 2026, with release 1.17.0, every adapter command of this page was run on "
          "clones of the projects at the commits given: the 16 profiles of Study 3 are equal to those of the "
          "study (content, window, input source, shapes), and the seven checks give the verdicts of Study 4 "
          "(sample size not delivered for KAIR BlindSR, GFPGAN and LaMa; a window that never moves for RTN, "
          "MambaOFR and MgfrOFR and one that moves for RRTN; one order of operations for all four).\n",
          "## The loaders\n",
          "| Loader | Study | Task | Contract | Adapter | Training command | Its folder |", "|---|---|---|---|---|---|---|"]
    for key, (study, task, project, url, commit) in SUBJECTS.items():
        md.append(f"| [{key}](#{key.replace('_', '-')}) | {study} | {task} | "
                  f"{'✅' if (LOADERS / key / 'contract.yml').exists() else '—'} | "
                  f"{'✅' if adapter_of(key) else '—'} | {'—' if key in NOT_RUN and key not in runs else '✅'} | "
                  f"[loaders/{key}](loaders/{key}/README.md) |")
    for key, (study, task, project, url, commit) in SUBJECTS.items():
        md.append(f"\n## {key}\n")
        md.append(f"**{project}** · {task} · Study {study} · [{url.split('github.com/')[1]}]({url}) at commit "
                  f"`{commit}` · its folder: [loaders/{key}](loaders/{key}/README.md)\n")
        md += commands_section(key, runs, HERE)
        if key in effort:
            md.append(f"Adapter: {effort[key]['adapter_loc']} lines.\n")
    OUT.write_text("\n".join(md) + "\n")
    print(f"wrote {OUT}: {len(SUBJECTS)} loaders")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
