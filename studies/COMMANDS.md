# Every call of DDC on the article's projects

For every project of the article, the four ways to run DDC on it, ready to copy. Written by `studies/make_commands.py` from the scripts that ran the studies. What happened when the study ran the wizard on each project (its questions, the answers, what it printed): [wizard/README.md](wizard/README.md).

## The four ways

| | Connected through | Contract | What you get |
|---|---|---|---|
| **A** | the wizard: the project's own training command, nothing to write | no | the profile (what the loader delivers) and a verdict on what the project's configuration states (`num_frame`, `gt_size`, `scale`, ...) |
| **B** | the wizard | yes | the same, plus a verdict on every requirement of your contract |
| **C** | an adapter: a small Python class that builds the loader | no | the profile only: a description, no verdict |
| **D** | an adapter | yes | the profile, plus a verdict on every requirement of your contract |

**The adapter does not need a contract**: without one (C) DDC describes what the loader delivers; the contract only adds the verdicts (D). The wizard needs neither an adapter nor a contract: it reads the requirements of the project's configuration by itself, and a contract adds what the configuration does not say (B). Some projects have no adapter (they were connected only through the wizard) and one (MgfrOFR) has no training command that runs.

## What each part of a call means

A wizard call (KAIR, video super-resolution):

```bash
python -m treatment_identity wizard \
    --cwd /path/to/KAIR \
    --answers ddc_answers/kair_video.json \
    --out ddc_out/kair_video/wizard \
    --contract my_contract.yml \
    -- python main_train_vrt.py --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json
```

| Part | What it is |
|---|---|
| `python -m treatment_identity wizard` | runs DDC's wizard |
| `--cwd /path/to/KAIR` | the project's folder: where you would run its training (where you cloned it) |
| `--answers ddc_answers/kair_video.json` | the file where the wizard keeps your answers to its questions. It is created the first time; the next run reads it and asks nothing |
| `--out ddc_out/kair_video/wizard` | the folder where DDC writes everything: `profile.json`, `certificate.json`, their reports (`.md`) and the step-by-step record (`.trace.md`) |
| `--contract my_contract.yml` | optional (B): what the loader must deliver |
| `--` | the end of DDC's options: what follows is the project's command |
| `python main_train_vrt.py --opt options/...json` | **the project's training command, literally**, as its README gives it. DDC does not train: it starts this command, catches the dataset when the code creates it, and stops before any training |

Optional: `--follow-config` also changes, one at a time, each value the configuration states (for example the patch size) and checks that what is delivered follows the change. The study ran every wizard call with it.

An adapter call (D; C is the same with `profile` and without `--contract`):

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_kair_video.py:KairVideoTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' \
    --contract my_contract.yml \
    --out ddc_out/kair_video/adapter
```

| Part | What it is |
|---|---|
| `check` (or `profile`) | with a contract, a verdict per requirement; without, only the description |
| `--adapter file.py:Class` | the adapter: the file and the class in it |
| `--adapter-args '{...}'` | what the adapter needs to know, here where the project is |
| `--contract my_contract.yml` | what the loader must deliver (D only) |
| `--out ddc_out/...` | the folder where DDC writes everything |

**Before you start.**

- Run every command from the folder of your clone of this repository (the adapters and the contracts are in it). Clone each project at the commit given and replace `/path/to/<Project>` by where you cloned it.
- Run DDC in the environment where the project trains, with DDC installed in it (`pip install "git+https://github.com/uselessai/treatment-identity.git"`).
- Every command has `--help`; all the options: [docs/COMMAND_LINE.md](../docs/COMMAND_LINE.md); how to write a contract: [docs/CONTRACTS.md](../docs/CONTRACTS.md).
- The study ran each command on one CPU core with no GPU (`taskset -c 4`, `OMP_NUM_THREADS=1`, `CUDA_VISIBLE_DEVICES=`).

**Checked.** On 1 December 2026, with release 1.17.0, every adapter command of this page was run on clones of the projects at the commits given: the 16 profiles of Study 3 are equal to those of the study (content, window, input source, shapes), and the seven checks with the study's contracts give the verdicts of Study 4 (sample size not delivered for KAIR BlindSR, GFPGAN and LaMa; a window that never moves for RTN, MambaOFR and MgfrOFR and one that moves for RRTN; one order of operations for all four).

## The loaders

| Loader | Study | Task | Wizard (A, B) | Adapter (C, D) | Contract of the study | Its folder |
|---|---|---|---|---|---|---|
| [kair_video](#kair_video) | 3 | Video super-resolution | ✅ | ✅ | — | [loaders/kair_video](loaders/kair_video/README.md) |
| [kair_blindsr](#kair_blindsr) | 3, 4 | Blind image super-resolution | ✅ | ✅ | ✅ | [loaders/kair_blindsr](loaders/kair_blindsr/README.md) |
| [uformer](#uformer) | 3 | Image restoration | ✅ | ✅ | — | [loaders/uformer](loaders/uformer/README.md) |
| [mprnet](#mprnet) | 3 | Image restoration | ✅ | ✅ | — | [loaders/mprnet](loaders/mprnet/README.md) |
| [zerodce](#zerodce) | 3, 4 | Low-light enhancement | ✅ | ✅ | — | [loaders/zerodce](loaders/zerodce/README.md) |
| [mmagic](#mmagic) | 3 | Video super-resolution | ✅ | ✅ | — | [loaders/mmagic](loaders/mmagic/README.md) |
| [pix2pix_colorization](#pix2pix_colorization) | 3 | Colourisation | ✅ | ✅ | — | [loaders/pix2pix_colorization](loaders/pix2pix_colorization/README.md) |
| [restormer](#restormer) | 3 | Image restoration | ✅ | ✅ | — | [loaders/restormer](loaders/restormer/README.md) |
| [ddcolor_lab](#ddcolor_lab) | 3, 4 | Colourisation | ✅ | ✅ | — | [loaders/ddcolor_lab](loaders/ddcolor_lab/README.md) |
| [basicsr_reds](#basicsr_reds) | 3 | Video super-resolution | ✅ | ✅ | — | [loaders/basicsr_reds](loaders/basicsr_reds/README.md) |
| [diffueraser](#diffueraser) | 3 | Video inpainting | ✅ | ✅ | — | [loaders/diffueraser](loaders/diffueraser/README.md) |
| [e2fgvi](#e2fgvi) | 3 | Video inpainting | ✅ | ✅ | — | [loaders/e2fgvi](loaders/e2fgvi/README.md) |
| [gfpgan](#gfpgan) | 3, 4 | Face restoration | ✅ | ✅ | ✅ | [loaders/gfpgan](loaders/gfpgan/README.md) |
| [lama](#lama) | 3, 4 | Image inpainting | ✅ | ✅ | ✅ | [loaders/lama](loaders/lama/README.md) |
| [propainter](#propainter) | 3 | Video inpainting | ✅ | ✅ | — | [loaders/propainter](loaders/propainter/README.md) |
| [vrt](#vrt) | 3 | Video super-resolution (KAIR's loader) | ✅ | ✅ | — | [loaders/vrt](loaders/vrt/README.md) |
| [rtn](#rtn) | 4 | Old-film restoration | ✅ | ✅ | ✅ | [loaders/rtn](loaders/rtn/README.md) |
| [rrtn](#rrtn) | 4 | Old-film restoration | ✅ | ✅ | ✅ | [loaders/rrtn](loaders/rrtn/README.md) |
| [mambaofr](#mambaofr) | 4 | Old-film restoration | ✅ | ✅ | ✅ | [loaders/mambaofr](loaders/mambaofr/README.md) |
| [mgfrofr](#mgfrofr) | 4 | Old-film restoration | ✅ | ✅ | ✅ | [loaders/mgfrofr](loaders/mgfrofr/README.md) |
| [nafnet](#nafnet) | 5 (held out) | Image restoration | ✅ | — | — | [loaders/nafnet](loaders/nafnet/README.md) |
| [realesrgan](#realesrgan) | 5 (held out) | Blind super-resolution | ✅ | — | — | [loaders/realesrgan](loaders/realesrgan/README.md) |
| [codeformer](#codeformer) | 5 (held out) | Face restoration | ✅ | — | — | [loaders/codeformer](loaders/codeformer/README.md) |
| [retinexformer](#retinexformer) | 5 (held out) | Low-light enhancement | ✅ | — | — | [loaders/retinexformer](loaders/retinexformer/README.md) |
| [hat](#hat) | 5 (held out) | Image super-resolution | ✅ | — | — | [loaders/hat](loaders/hat/README.md) |
| [edsr](#edsr) | 5 (held out) | Image super-resolution | ✅ | — | — | [loaders/edsr](loaders/edsr/README.md) |
| [edsr_img](#edsr_img) | 5 (held out) | Image super-resolution, images read on demand | ✅ | — | — | [loaders/edsr_img](loaders/edsr_img/README.md) |
| [mimounet](#mimounet) | 5 (held out) | Deblurring | ✅ | — | — | [loaders/mimounet](loaders/mimounet/README.md) |
| [srcnn](#srcnn) | 5 (held out) | Image super-resolution | ✅ | — | — | [loaders/srcnn](loaders/srcnn/README.md) |

## kair_video

**KAIR** · Video super-resolution · Study 3 · [cszn/KAIR](https://github.com/cszn/KAIR) at commit `fc1732f4a451` · its folder: [loaders/kair_video](loaders/kair_video/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/KAIR \
    --answers ddc_answers/kair_video.json --out ddc_out/kair_video/wizard \
    -- python main_train_vrt.py \
        --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/KAIR \
    --answers ddc_answers/kair_video.json --out ddc_out/kair_video/wizard \
    --contract my_contract.yml \
    -- python main_train_vrt.py \
        --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_kair_video.py](adapters/adapters_kair_video.py) (class `KairVideoTrainAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_kair_video.py:KairVideoTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/kair_video/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_kair_video.py:KairVideoTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --contract my_contract.yml \
    --out ddc_out/kair_video/adapter
```

Adapter: 79 lines.


## kair_blindsr

**KAIR** · Blind image super-resolution · Study 3, 4 · [cszn/KAIR](https://github.com/cszn/KAIR) at commit `fc1732f4a451` · its folder: [loaders/kair_blindsr](loaders/kair_blindsr/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`, with packages that environment lacked put ahead of it (`EXTRA_PATH` in `studies/wizard/run_trials.sh`).

```bash
python -m treatment_identity wizard --cwd /path/to/KAIR \
    --answers ddc_answers/kair_blindsr.json --out ddc_out/kair_blindsr/wizard \
    -- python main_train_psnr.py --opt options/train_bsrgan_x4_psnr.json
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/kair_blindsr/contract.yml), the one of the study.

```bash
python -m treatment_identity wizard --cwd /path/to/KAIR \
    --answers ddc_answers/kair_blindsr.json --out ddc_out/kair_blindsr/wizard \
    --contract studies/loaders/kair_blindsr/contract.yml \
    -- python main_train_psnr.py --opt options/train_bsrgan_x4_psnr.json
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_kair_blindsr.py](adapters/adapters_kair_blindsr.py) (class `KairBlindSRAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_kair_blindsr.py:KairBlindSRAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/kair_blindsr/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/kair_blindsr/contract.yml), the one of the study.

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_kair_blindsr.py:KairBlindSRAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' \
    --contract studies/loaders/kair_blindsr/contract.yml \
    --out ddc_out/kair_blindsr/adapter
```

Adapter: 108 lines.


## uformer

**Uformer** · Image restoration · Study 3 · [ZhendongWang6/Uformer](https://github.com/ZhendongWang6/Uformer) at commit `65fc970a8ffc` · its folder: [loaders/uformer](loaders/uformer/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/Uformer \
    --answers ddc_answers/uformer.json --out ddc_out/uformer/wizard \
    -- python train/train_denoise.py --arch Uformer_B --batch_size 32 --train_ps 128 \
        --train_dir ../datasets/denoising/sidd/train \
        --val_dir ../datasets/denoising/sidd/val
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/Uformer \
    --answers ddc_answers/uformer.json --out ddc_out/uformer/wizard \
    --contract my_contract.yml \
    -- python train/train_denoise.py --arch Uformer_B --batch_size 32 --train_ps 128 \
        --train_dir ../datasets/denoising/sidd/train \
        --val_dir ../datasets/denoising/sidd/val
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_uformer.py](adapters/adapters_uformer.py) (class `UformerAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_uformer.py:UformerAdapter \
    --adapter-args '{"root": "/path/to/Uformer"}' --out ddc_out/uformer/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_uformer.py:UformerAdapter \
    --adapter-args '{"root": "/path/to/Uformer"}' --contract my_contract.yml \
    --out ddc_out/uformer/adapter
```

Adapter: 61 lines.


## mprnet

**MPRNet** · Image restoration · Study 3 · [swz30/MPRNet](https://github.com/swz30/MPRNet) at commit `43feb2aed45f` · its folder: [loaders/mprnet](loaders/mprnet/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/MPRNet/Denoising \
    --answers ddc_answers/mprnet.json --out ddc_out/mprnet/wizard \
    -- python train.py
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/MPRNet/Denoising \
    --answers ddc_answers/mprnet.json --out ddc_out/mprnet/wizard \
    --contract my_contract.yml \
    -- python train.py
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_mprnet.py](adapters/adapters_mprnet.py) (class `MprnetAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_mprnet.py:MprnetAdapter \
    --adapter-args '{"root": "/path/to/MPRNet"}' --out ddc_out/mprnet/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_mprnet.py:MprnetAdapter \
    --adapter-args '{"root": "/path/to/MPRNet"}' --contract my_contract.yml \
    --out ddc_out/mprnet/adapter
```

Adapter: 40 lines.


## zerodce

**Zero-DCE** · Low-light enhancement · Study 3, 4 · [Li-Chongyi/Zero-DCE](https://github.com/Li-Chongyi/Zero-DCE) at commit `e0f4adc54d0f` · its folder: [loaders/zerodce](loaders/zerodce/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/Zero-DCE/Zero-DCE_code \
    --answers ddc_answers/zerodce.json --out ddc_out/zerodce/wizard \
    -- python lowlight_train.py --lowlight_images_path data/train_data/
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/Zero-DCE/Zero-DCE_code \
    --answers ddc_answers/zerodce.json --out ddc_out/zerodce/wizard \
    --contract my_contract.yml \
    -- python lowlight_train.py --lowlight_images_path data/train_data/
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_zerodce.py](adapters/adapters_zerodce.py) (class `ZeroDceAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_zerodce.py:ZeroDceAdapter \
    --adapter-args '{"root": "/path/to/Zero-DCE/Zero-DCE_code"}' \
    --out ddc_out/zerodce/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_zerodce.py:ZeroDceAdapter \
    --adapter-args '{"root": "/path/to/Zero-DCE/Zero-DCE_code"}' \
    --contract my_contract.yml --out ddc_out/zerodce/adapter
```

Adapter: 41 lines.


## mmagic

**MMagic** · Video super-resolution · Study 3 · [open-mmlab/mmagic](https://github.com/open-mmlab/mmagic) at commit `0a560bba9b79` · its folder: [loaders/mmagic](loaders/mmagic/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`, with packages that environment lacked put ahead of it (`EXTRA_PATH` in `studies/wizard/run_trials.sh`).

```bash
python -m treatment_identity wizard --cwd /path/to/mmagic \
    --answers ddc_answers/mmagic.json --out ddc_out/mmagic/wizard \
    -- python tools/train.py configs/basicvsr/basicvsr_2xb4_reds4.py
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/mmagic \
    --answers ddc_answers/mmagic.json --out ddc_out/mmagic/wizard \
    --contract my_contract.yml \
    -- python tools/train.py configs/basicvsr/basicvsr_2xb4_reds4.py
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_mmagic.py](adapters/adapters_mmagic.py) (class `MmagicFramesAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_mmagic.py:MmagicFramesAdapter \
    --adapter-args '{"root": "/path/to/mmagic"}' --out ddc_out/mmagic/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_mmagic.py:MmagicFramesAdapter \
    --adapter-args '{"root": "/path/to/mmagic"}' --contract my_contract.yml \
    --out ddc_out/mmagic/adapter
```

Adapter: 72 lines.


## pix2pix_colorization

**pix2pix** · Colourisation · Study 3 · [junyanz/pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) at commit `2a7afba2895d` · its folder: [loaders/pix2pix_colorization](loaders/pix2pix_colorization/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/pytorch-CycleGAN-and-pix2pix \
    --answers ddc_answers/pix2pix_colorization.json \
    --out ddc_out/pix2pix_colorization/wizard \
    -- python train.py --dataroot ./datasets/colorization --name color_pix2pix \
        --model colorization
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/pytorch-CycleGAN-and-pix2pix \
    --answers ddc_answers/pix2pix_colorization.json \
    --out ddc_out/pix2pix_colorization/wizard --contract my_contract.yml \
    -- python train.py --dataroot ./datasets/colorization --name color_pix2pix \
        --model colorization
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_pix2pix_colorization.py](adapters/adapters_pix2pix_colorization.py) (class `Pix2pixColorizationAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_pix2pix_colorization.py:Pix2pixColorizationAdapter \
    --adapter-args '{"root": "/path/to/pytorch-CycleGAN-and-pix2pix"}' \
    --out ddc_out/pix2pix_colorization/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_pix2pix_colorization.py:Pix2pixColorizationAdapter \
    --adapter-args '{"root": "/path/to/pytorch-CycleGAN-and-pix2pix"}' \
    --contract my_contract.yml --out ddc_out/pix2pix_colorization/adapter
```

Adapter: 51 lines.


## restormer

**Restormer** · Image restoration · Study 3 · [swz30/Restormer](https://github.com/swz30/Restormer) at commit `68dc6ac472db` · its folder: [loaders/restormer](loaders/restormer/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/Restormer \
    --answers ddc_answers/restormer.json --out ddc_out/restormer/wizard \
    -- python basicsr/train.py -opt Deraining/Options/Deraining_Restormer.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/Restormer \
    --answers ddc_answers/restormer.json --out ddc_out/restormer/wizard \
    --contract my_contract.yml \
    -- python basicsr/train.py -opt Deraining/Options/Deraining_Restormer.yml
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_restormer.py](adapters/adapters_restormer.py) (class `RestormerAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_restormer.py:RestormerAdapter \
    --adapter-args '{"root": "/path/to/Restormer"}' --out ddc_out/restormer/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_restormer.py:RestormerAdapter \
    --adapter-args '{"root": "/path/to/Restormer"}' --contract my_contract.yml \
    --out ddc_out/restormer/adapter
```

Adapter: 83 lines.


## ddcolor_lab

**DDColor** · Colourisation · Study 3, 4 · [piddnad/DDColor](https://github.com/piddnad/DDColor) at commit `2adb63f2656a` · its folder: [loaders/ddcolor_lab](loaders/ddcolor_lab/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/DDColor \
    --answers ddc_answers/ddcolor_lab.json --out ddc_out/ddcolor_lab/wizard \
    -- python basicsr/train.py -opt options/train/train_ddcolor.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/DDColor \
    --answers ddc_answers/ddcolor_lab.json --out ddc_out/ddcolor_lab/wizard \
    --contract my_contract.yml \
    -- python basicsr/train.py -opt options/train/train_ddcolor.yml
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_ddcolor_lab.py](adapters/adapters_ddcolor_lab.py) (class `DDColorLabAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_ddcolor_lab.py:DDColorLabAdapter \
    --adapter-args '{"root": "/path/to/DDColor"}' --out ddc_out/ddcolor_lab/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_ddcolor_lab.py:DDColorLabAdapter \
    --adapter-args '{"root": "/path/to/DDColor"}' --contract my_contract.yml \
    --out ddc_out/ddcolor_lab/adapter
```

Adapter: 166 lines.


## basicsr_reds

**BasicSR** · Video super-resolution · Study 3 · [XPixelGroup/BasicSR](https://github.com/XPixelGroup/BasicSR) at commit `8d56e3a045f9` · its folder: [loaders/basicsr_reds](loaders/basicsr_reds/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/BasicSR \
    --answers ddc_answers/basicsr_reds.json --out ddc_out/basicsr_reds/wizard \
    -- python basicsr/train.py -opt options/train/BasicVSR/train_BasicVSR_REDS.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/BasicSR \
    --answers ddc_answers/basicsr_reds.json --out ddc_out/basicsr_reds/wizard \
    --contract my_contract.yml \
    -- python basicsr/train.py -opt options/train/BasicVSR/train_BasicVSR_REDS.yml
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_basicsr_reds.py](adapters/adapters_basicsr_reds.py) (class `BasicSRRedsAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_basicsr_reds.py:BasicSRRedsAdapter \
    --adapter-args '{"basicsr_root": "/path/to/BasicSR"}' \
    --out ddc_out/basicsr_reds/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_basicsr_reds.py:BasicSRRedsAdapter \
    --adapter-args '{"basicsr_root": "/path/to/BasicSR"}' --contract my_contract.yml \
    --out ddc_out/basicsr_reds/adapter
```

Adapter: 93 lines.


## diffueraser

**DiffuEraser** · Video inpainting · Study 3 · [lixiaowen-xw/DiffuEraser](https://github.com/lixiaowen-xw/DiffuEraser) at commit `8e6f279ac753` · its folder: [loaders/diffueraser](loaders/diffueraser/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `diffueraser`, with packages that environment lacked put ahead of it (`EXTRA_PATH` in `studies/wizard/run_trials.sh`).

```bash
python -m treatment_identity wizard --cwd /path/to/DiffuEraser \
    --answers ddc_answers/diffueraser.json --out ddc_out/diffueraser/wizard \
    -- python train_DiffuEraser_stage1.py \
        --base_model_name_or_path=../weights/stable-diffusion-v1-5 \
        --brushnet_model_name_or_path=../weights/diffuEraser/brushnet \
        --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train \
        "--csv_file=['data/train/dataset1/metadata.csv']" --resolution=512 \
        --nframes=10 --mixed_precision=no --train_batch_size=1 \
        --dataloader_num_workers=2 --learning_rate=1e-05 \
        --resume_from_checkpoint=latest --validation_steps=2000 \
        --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/DiffuEraser \
    --answers ddc_answers/diffueraser.json --out ddc_out/diffueraser/wizard \
    --contract my_contract.yml \
    -- python train_DiffuEraser_stage1.py \
        --base_model_name_or_path=../weights/stable-diffusion-v1-5 \
        --brushnet_model_name_or_path=../weights/diffuEraser/brushnet \
        --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train \
        "--csv_file=['data/train/dataset1/metadata.csv']" --resolution=512 \
        --nframes=10 --mixed_precision=no --train_batch_size=1 \
        --dataloader_num_workers=2 --learning_rate=1e-05 \
        --resume_from_checkpoint=latest --validation_steps=2000 \
        --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_diffueraser.py](adapters/adapters_diffueraser.py) (class `DiffuEraserAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_diffueraser.py:DiffuEraserAdapter \
    --adapter-args '{"root": "/path/to/DiffuEraser"}' --out ddc_out/diffueraser/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_diffueraser.py:DiffuEraserAdapter \
    --adapter-args '{"root": "/path/to/DiffuEraser"}' --contract my_contract.yml \
    --out ddc_out/diffueraser/adapter
```

Adapter: 103 lines.


## e2fgvi

**E2FGVI** · Video inpainting · Study 3 · [MCG-NKU/E2FGVI](https://github.com/MCG-NKU/E2FGVI) at commit `709cbe319edc` · its folder: [loaders/e2fgvi](loaders/e2fgvi/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `open-mmlab`, with packages that environment lacked put ahead of it (`EXTRA_PATH` in `studies/wizard/run_trials.sh`).

```bash
python -m treatment_identity wizard --cwd /path/to/E2FGVI \
    --answers ddc_answers/e2fgvi.json --out ddc_out/e2fgvi/wizard \
    -- python train.py -c configs/train_e2fgvi.json
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/E2FGVI \
    --answers ddc_answers/e2fgvi.json --out ddc_out/e2fgvi/wizard \
    --contract my_contract.yml \
    -- python train.py -c configs/train_e2fgvi.json
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_e2fgvi.py](adapters/adapters_e2fgvi.py) (class `E2fgviAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_e2fgvi.py:E2fgviAdapter \
    --adapter-args '{"root": "/path/to/E2FGVI"}' --out ddc_out/e2fgvi/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_e2fgvi.py:E2fgviAdapter \
    --adapter-args '{"root": "/path/to/E2FGVI"}' --contract my_contract.yml \
    --out ddc_out/e2fgvi/adapter
```

Adapter: 109 lines.


## gfpgan

**GFPGAN** · Face restoration · Study 3, 4 · [TencentARC/GFPGAN](https://github.com/TencentARC/GFPGAN) at commit `7552a7791caa` · its folder: [loaders/gfpgan](loaders/gfpgan/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/GFPGAN \
    --answers ddc_answers/gfpgan.json --out ddc_out/gfpgan/wizard \
    -- python gfpgan/train.py -opt options/train_gfpgan_v1.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/gfpgan/contract.yml), the one of the study.

```bash
python -m treatment_identity wizard --cwd /path/to/GFPGAN \
    --answers ddc_answers/gfpgan.json --out ddc_out/gfpgan/wizard \
    --contract studies/loaders/gfpgan/contract.yml \
    -- python gfpgan/train.py -opt options/train_gfpgan_v1.yml
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_gfpgan.py](adapters/adapters_gfpgan.py) (class `GfpganAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' --out ddc_out/gfpgan/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/gfpgan/contract.yml), the one of the study.

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' \
    --contract studies/loaders/gfpgan/contract.yml --out ddc_out/gfpgan/adapter
```

Adapter: 143 lines.


## lama

**LaMa** · Image inpainting · Study 3, 4 · [advimman/lama](https://github.com/advimman/lama) at commit `786f5936b27f` · its folder: [loaders/lama](loaders/lama/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `open-mmlab`, with packages that environment lacked put ahead of it (`EXTRA_PATH` in `studies/wizard/run_trials.sh`).

```bash
TORCH_HOME=/path/to/lama python -m treatment_identity wizard --cwd /path/to/lama \
    --answers ddc_answers/lama.json --out ddc_out/lama/wizard \
    -- python bin/train.py -cn lama-fourier-celeba location=celeba_example \
        location.data_root_dir=/path/to/lama/celeba-hq-dataset/ \
        location.out_root_dir=/path/to/lama/experiments/ \
        location.tb_dir=/path/to/lama/tb_logs/ \
        location.pretrained_models=/path/to/lama/ trainer.kwargs.gpus=0 \
        trainer.kwargs.accelerator=null trainer.kwargs.num_sanity_val_steps=0
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/lama/contract.yml), the one of the study.

```bash
TORCH_HOME=/path/to/lama python -m treatment_identity wizard --cwd /path/to/lama \
    --answers ddc_answers/lama.json --out ddc_out/lama/wizard \
    --contract studies/loaders/lama/contract.yml \
    -- python bin/train.py -cn lama-fourier-celeba location=celeba_example \
        location.data_root_dir=/path/to/lama/celeba-hq-dataset/ \
        location.out_root_dir=/path/to/lama/experiments/ \
        location.tb_dir=/path/to/lama/tb_logs/ \
        location.pretrained_models=/path/to/lama/ trainer.kwargs.gpus=0 \
        trainer.kwargs.accelerator=null trainer.kwargs.num_sanity_val_steps=0
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_lama.py](adapters/adapters_lama.py) (class `LamaAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_lama.py:LamaAdapter \
    --adapter-args '{"root": "/path/to/lama"}' --out ddc_out/lama/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/lama/contract.yml), the one of the study.

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_lama.py:LamaAdapter \
    --adapter-args '{"root": "/path/to/lama"}' \
    --contract studies/loaders/lama/contract.yml --out ddc_out/lama/adapter
```

Adapter: 129 lines.


## propainter

**ProPainter** · Video inpainting · Study 3 · [sczhou/ProPainter](https://github.com/sczhou/ProPainter) at commit `e870e79321c3` · its folder: [loaders/propainter](loaders/propainter/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/ProPainter \
    --answers ddc_answers/propainter.json --out ddc_out/propainter/wizard \
    -- python train.py -c configs/train_propainter.json
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/ProPainter \
    --answers ddc_answers/propainter.json --out ddc_out/propainter/wizard \
    --contract my_contract.yml \
    -- python train.py -c configs/train_propainter.json
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_propainter.py](adapters/adapters_propainter.py) (class `ProPainterAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_propainter.py:ProPainterAdapter \
    --adapter-args '{"root": "/path/to/ProPainter"}' --out ddc_out/propainter/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_propainter.py:ProPainterAdapter \
    --adapter-args '{"root": "/path/to/ProPainter"}' --contract my_contract.yml \
    --out ddc_out/propainter/adapter
```

Adapter: 79 lines.


## vrt

**VRT** · Video super-resolution (KAIR's loader) · Study 3 · [JingyunLiang/VRT](https://github.com/JingyunLiang/VRT) at commit `ed9498a9de21` · its folder: [loaders/vrt](loaders/vrt/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/KAIR --answers ddc_answers/vrt.json \
    --out ddc_out/vrt/wizard \
    -- python main_train_vrt.py \
        --opt options/vrt/001_train_vrt_videosr_bi_reds_6frames.json
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/KAIR --answers ddc_answers/vrt.json \
    --out ddc_out/vrt/wizard --contract my_contract.yml \
    -- python main_train_vrt.py \
        --opt options/vrt/001_train_vrt_videosr_bi_reds_6frames.json
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/adapters/adapters_vrt.py](adapters/adapters_vrt.py) (class `VrtTrainAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_vrt.py:VrtTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/vrt/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_vrt.py:VrtTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --contract my_contract.yml \
    --out ddc_out/vrt/adapter
```

Adapter: 122 lines.


## rtn

**RTN** · Old-film restoration · Study 4 · [raywzy/Bringing-Old-Films-Back-to-Life](https://github.com/raywzy/Bringing-Old-Films-Back-to-Life) at commit `54df59417c9c` · its folder: [loaders/rtn](loaders/rtn/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/Bringing-Old-Films-Back-to-Life \
    --answers ddc_answers/rtn.json --out ddc_out/rtn/wizard \
    -- python VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 \
        --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/rtn/contract.yml), the one of the study.

```bash
python -m treatment_identity wizard --cwd /path/to/Bringing-Old-Films-Back-to-Life \
    --answers ddc_answers/rtn.json --out ddc_out/rtn/wizard \
    --contract studies/loaders/rtn/contract.yml \
    -- python VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 \
        --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/old_film/vp_code.py](old_film/vp_code.py) (class `VPCodeAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RTN", "repo": "/path/to/Bringing-Old-Films-Back-to-Life", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/rtn/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/rtn/contract.yml), the one of the study.

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RTN", "repo": "/path/to/Bringing-Old-Films-Back-to-Life", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/rtn/contract.yml --out ddc_out/rtn/adapter
```


## rrtn

**RRTN** · Old-film restoration · Study 4 · [mountln/RRTN-old-film-restoration](https://github.com/mountln/RRTN-old-film-restoration) at commit `832495f24555` · its folder: [loaders/rrtn](loaders/rrtn/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/RRTN-old-film-restoration \
    --answers ddc_answers/rrtn.json --out ddc_out/rrtn/wizard \
    -- python VP_code/main_gan.py --name rrtn --num_recursion 1 --epoch 30 --gpus 1
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/rrtn/contract.yml), the one of the study.

```bash
python -m treatment_identity wizard --cwd /path/to/RRTN-old-film-restoration \
    --answers ddc_answers/rrtn.json --out ddc_out/rrtn/wizard \
    --contract studies/loaders/rrtn/contract.yml \
    -- python VP_code/main_gan.py --name rrtn --num_recursion 1 --epoch 30 --gpus 1
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/old_film/vp_code.py](old_film/vp_code.py) (class `VPCodeAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RRTN", "repo": "/path/to/RRTN-old-film-restoration", "channels": 1, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/rrtn/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/rrtn/contract.yml), the one of the study.

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RRTN", "repo": "/path/to/RRTN-old-film-restoration", "channels": 1, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/rrtn/contract.yml --out ddc_out/rrtn/adapter
```


## mambaofr

**MambaOFR** · Old-film restoration · Study 4 · [MaoAYD/MambaOFR](https://github.com/MaoAYD/MambaOFR) at commit `0a53f6dc9379` · its folder: [loaders/mambaofr](loaders/mambaofr/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/MambaOFR \
    --answers ddc_answers/mambaofr.json --out ddc_out/mambaofr/wizard \
    -- python VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 \
        --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/mambaofr/contract.yml), the one of the study.

```bash
python -m treatment_identity wizard --cwd /path/to/MambaOFR \
    --answers ddc_answers/mambaofr.json --out ddc_out/mambaofr/wizard \
    --contract studies/loaders/mambaofr/contract.yml \
    -- python VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 \
        --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/old_film/vp_code.py](old_film/vp_code.py) (class `VPCodeAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MambaOFR", "repo": "/path/to/MambaOFR", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/mambaofr/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/mambaofr/contract.yml), the one of the study.

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MambaOFR", "repo": "/path/to/MambaOFR", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/mambaofr/contract.yml --out ddc_out/mambaofr/adapter
```


## mgfrofr

**MgfrOFR** · Old-film restoration · Study 4 · [wscffaa/MgfrOFR](https://github.com/wscffaa/MgfrOFR) at commit `0302b90142d6` · its folder: [loaders/mgfrofr](loaders/mgfrofr/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/MgfrOFR \
    --answers ddc_answers/mgfrofr.json --out ddc_out/mgfrofr/wizard \
    -- python train.py -opt options/train/mgfrofr_a3_full.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/mgfrofr/contract.yml), the one of the study.

```bash
python -m treatment_identity wizard --cwd /path/to/MgfrOFR \
    --answers ddc_answers/mgfrofr.json --out ddc_out/mgfrofr/wizard \
    --contract studies/loaders/mgfrofr/contract.yml \
    -- python train.py -opt options/train/mgfrofr_a3_full.yml
```

**C. Adapter, without a contract.** What the loader delivers, with no verdict. The adapter is [studies/old_film/vp_code.py](old_film/vp_code.py) (class `VPCodeAdapter`); `--adapter-args` tells it where the project is.

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/mgfrofr/adapter
```

**D. Adapter, with a contract.** The same, plus a verdict on every requirement of the contract; its contract, [contract.yml](loaders/mgfrofr/contract.yml), the one of the study.

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/mgfrofr/contract.yml --out ddc_out/mgfrofr/adapter
```


## nafnet

**NAFNet** · Image restoration · Study 5 (held out) · [megvii-research/NAFNet](https://github.com/megvii-research/NAFNet) at commit `2b4af71ebe09` · its folder: [loaders/nafnet](loaders/nafnet/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/NAFNet \
    --answers ddc_answers/nafnet.json --out ddc_out/nafnet/wizard \
    -- python basicsr/train.py -opt options/train/REDS/NAFNet-width64.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/NAFNet \
    --answers ddc_answers/nafnet.json --out ddc_out/nafnet/wizard \
    --contract my_contract.yml \
    -- python basicsr/train.py -opt options/train/REDS/NAFNet-width64.yml
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


## realesrgan

**Real-ESRGAN** · Blind super-resolution · Study 5 (held out) · [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) at commit `a4abfb2979a7` · its folder: [loaders/realesrgan](loaders/realesrgan/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/Real-ESRGAN \
    --answers ddc_answers/realesrgan.json --out ddc_out/realesrgan/wizard \
    -- python realesrgan/train.py -opt options/train_realesrnet_x4plus.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/Real-ESRGAN \
    --answers ddc_answers/realesrgan.json --out ddc_out/realesrgan/wizard \
    --contract my_contract.yml \
    -- python realesrgan/train.py -opt options/train_realesrnet_x4plus.yml
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


## codeformer

**CodeFormer** · Face restoration · Study 5 (held out) · [sczhou/CodeFormer](https://github.com/sczhou/CodeFormer) at commit `b33cc7d639d6` · its folder: [loaders/codeformer](loaders/codeformer/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/CodeFormer \
    --answers ddc_answers/codeformer.json --out ddc_out/codeformer/wizard \
    -- python basicsr/train.py -opt options/VQGAN_512_ds32_nearest_stage1.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/CodeFormer \
    --answers ddc_answers/codeformer.json --out ddc_out/codeformer/wizard \
    --contract my_contract.yml \
    -- python basicsr/train.py -opt options/VQGAN_512_ds32_nearest_stage1.yml
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


## retinexformer

**Retinexformer** · Low-light enhancement · Study 5 (held out) · [caiyuanhao1998/Retinexformer](https://github.com/caiyuanhao1998/Retinexformer) at commit `1e9a0efce4b3` · its folder: [loaders/retinexformer](loaders/retinexformer/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/Retinexformer \
    --answers ddc_answers/retinexformer.json --out ddc_out/retinexformer/wizard \
    -- python basicsr/train.py --opt Options/RetinexFormer_LOL_v1.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/Retinexformer \
    --answers ddc_answers/retinexformer.json --out ddc_out/retinexformer/wizard \
    --contract my_contract.yml \
    -- python basicsr/train.py --opt Options/RetinexFormer_LOL_v1.yml
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


## hat

**HAT** · Image super-resolution · Study 5 (held out) · [XPixelGroup/HAT](https://github.com/XPixelGroup/HAT) at commit `1638a9a82258` · its folder: [loaders/hat](loaders/hat/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/HAT --answers ddc_answers/hat.json \
    --out ddc_out/hat/wizard \
    -- python hat/train.py -opt options/train/train_HAT_SRx2_from_scratch.yml
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/HAT --answers ddc_answers/hat.json \
    --out ddc_out/hat/wizard --contract my_contract.yml \
    -- python hat/train.py -opt options/train/train_HAT_SRx2_from_scratch.yml
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


## edsr

**EDSR** · Image super-resolution · Study 5 (held out) · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at commit `8dba5581a750` · its folder: [loaders/edsr](loaders/edsr/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/EDSR-PyTorch/src \
    --answers ddc_answers/edsr.json --out ddc_out/edsr/wizard \
    -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 \
        --reset --dir_data ../dataset
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/EDSR-PyTorch/src \
    --answers ddc_answers/edsr.json --out ddc_out/edsr/wizard --contract my_contract.yml \
    -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 \
        --reset --dir_data ../dataset
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


## edsr_img

**EDSR** · Image super-resolution, images read on demand · Study 5 (held out) · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at commit `8dba5581a750` · its folder: [loaders/edsr_img](loaders/edsr_img/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/EDSR-PyTorch/src \
    --answers ddc_answers/edsr_img.json --out ddc_out/edsr_img/wizard \
    -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 \
        --reset --dir_data ../dataset --ext img
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/EDSR-PyTorch/src \
    --answers ddc_answers/edsr_img.json --out ddc_out/edsr_img/wizard \
    --contract my_contract.yml \
    -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 \
        --reset --dir_data ../dataset --ext img
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


## mimounet

**MIMO-UNet** · Deblurring · Study 5 (held out) · [chosj95/MIMO-UNet](https://github.com/chosj95/MIMO-UNet) at commit `5c580135ed1c` · its folder: [loaders/mimounet](loaders/mimounet/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/MIMO-UNet \
    --answers ddc_answers/mimounet.json --out ddc_out/mimounet/wizard \
    -- python main.py --model_name MIMO-UNet --mode train --data_dir dataset/GOPRO
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/MIMO-UNet \
    --answers ddc_answers/mimounet.json --out ddc_out/mimounet/wizard \
    --contract my_contract.yml \
    -- python main.py --model_name MIMO-UNet --mode train --data_dir dataset/GOPRO
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).


## srcnn

**SRCNN** · Image super-resolution · Study 5 (held out) · [yjn870/SRCNN-pytorch](https://github.com/yjn870/SRCNN-pytorch) at commit `064dbaac0985` · its folder: [loaders/srcnn](loaders/srcnn/README.md)

**A. Wizard, without a contract.** What the loader delivers, and a verdict on what the project's own configuration states. The study ran it in the environment `ddc_ext`.

```bash
python -m treatment_identity wizard --cwd /path/to/SRCNN-pytorch \
    --answers ddc_answers/srcnn.json --out ddc_out/srcnn/wizard \
    -- python train.py --train-file data/91-image_x3.h5 --eval-file data/Set5_x3.h5 \
        --outputs-dir outputs --scale 3 --lr 1e-4 --batch-size 16 --num-epochs 400 \
        --num-workers 8 --seed 123
```

**B. Wizard, with a contract.** The same, plus a verdict on every requirement of the contract; no contract was written for it in the study: write yours (`python -m treatment_identity requirements --template > my_contract.yml`).

```bash
python -m treatment_identity wizard --cwd /path/to/SRCNN-pytorch \
    --answers ddc_answers/srcnn.json --out ddc_out/srcnn/wizard \
    --contract my_contract.yml \
    -- python train.py --train-file data/91-image_x3.h5 --eval-file data/Set5_x3.h5 \
        --outputs-dir outputs --scale 3 --lr 1e-4 --batch-size 16 --num-epochs 400 \
        --num-workers 8 --seed 123
```

**C, D. Adapter.** No adapter was written for this project: it was connected only through its training command (A, B).

