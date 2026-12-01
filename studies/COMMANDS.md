# Every call of DDC on the article's projects

The command lines that check each loader of the article, through its adapter (Studies 3 and 4) and through the project's own training command (Study 5), with what the study obtained. Written by `studies/make_commands.py` from the scripts that ran the studies.

**Before you start.**

- Clone each project at the commit given and replace `/path/to/<Project>` by where you cloned it.
- Run DDC in the environment where the project runs, with DDC installed in it (`pip install "git+https://github.com/uselessai/treatment-identity.git"`). The adapter commands are run from a clone of this repository, which holds the adapters and the contracts.
- Every command writes `<out>/<name>.json`, its report `<name>.md` and `<name>.trace.md`; every command has `--help`. See [docs/COMMAND_LINE.md](../docs/COMMAND_LINE.md).
- The `--answers` files of the study hold the absolute paths of the study machine. Copy one and change its paths, or start with a new file name: the wizard then asks what it needs and keeps your answers.
- The study ran each command on one CPU core with no GPU (`taskset -c 4`, `OMP_NUM_THREADS=1`, `CUDA_VISIBLE_DEVICES=`).

**Checked.** On 1 December 2026, with release 1.17.0, every adapter command of this page was run on clones of the projects at the commits given: the 16 profiles of Study 3 are equal to those of the study (content, window, input source, shapes), and the seven checks give the verdicts of Study 4 (sample size not delivered for KAIR BlindSR, GFPGAN and LaMa; a window that never moves for RTN, MambaOFR and MgfrOFR and one that moves for RRTN; one order of operations for all four).

## The loaders

| Loader | Study | Task | Adapter | Training command | Results of the study |
|---|---|---|---|---|---|
| [kair_video](#kair-video) | 3 | Video super-resolution | ✅ | ✅ | [page](data_1.14.0/loaders/kair_video/README.md) |
| [kair_blindsr](#kair-blindsr) | 3, 4 | Blind image super-resolution | ✅ | ✅ | [page](data_1.14.0/loaders/kair_blindsr/README.md) |
| [uformer](#uformer) | 3 | Image restoration | ✅ | ✅ | [page](data_1.14.0/loaders/uformer/README.md) |
| [mprnet](#mprnet) | 3 | Image restoration | ✅ | ✅ | [page](data_1.14.0/loaders/mprnet/README.md) |
| [zerodce](#zerodce) | 3, 4 | Low-light enhancement | ✅ | ✅ | [page](data_1.14.0/loaders/zerodce/README.md) |
| [mmagic](#mmagic) | 3 | Video super-resolution | ✅ | ✅ | [page](data_1.14.0/loaders/mmagic/README.md) |
| [pix2pix_colorization](#pix2pix-colorization) | 3 | Colourisation | ✅ | ✅ | [page](data_1.14.0/loaders/pix2pix_colorization/README.md) |
| [restormer](#restormer) | 3 | Image restoration | ✅ | ✅ | [page](data_1.14.0/loaders/restormer/README.md) |
| [ddcolor_lab](#ddcolor-lab) | 3, 4 | Colourisation | ✅ | ✅ | [page](data_1.14.0/loaders/ddcolor_lab/README.md) |
| [basicsr_reds](#basicsr-reds) | 3 | Video super-resolution | ✅ | ✅ | [page](data_1.14.0/loaders/basicsr_reds/README.md) |
| [diffueraser](#diffueraser) | 3 | Video inpainting | ✅ | ✅ | [page](data_1.14.0/loaders/diffueraser/README.md) |
| [e2fgvi](#e2fgvi) | 3 | Video inpainting | ✅ | ✅ | [page](data_1.14.0/loaders/e2fgvi/README.md) |
| [gfpgan](#gfpgan) | 3, 4 | Face restoration | ✅ | ✅ | [page](data_1.14.0/loaders/gfpgan/README.md) |
| [lama](#lama) | 3, 4 | Image inpainting | ✅ | ✅ | [page](data_1.14.0/loaders/lama/README.md) |
| [propainter](#propainter) | 3 | Video inpainting | ✅ | ✅ | [page](data_1.14.0/loaders/propainter/README.md) |
| [vrt](#vrt) | 3 | Video super-resolution (KAIR's loader) | ✅ | ✅ | [page](data_1.14.0/loaders/vrt/README.md) |
| [rtn](#rtn) | 4 | Old-film restoration | ✅ | ✅ | [page](data_1.14.0/loaders/rtn/README.md) |
| [rrtn](#rrtn) | 4 | Old-film restoration | ✅ | ✅ | [page](data_1.14.0/loaders/rrtn/README.md) |
| [mambaofr](#mambaofr) | 4 | Old-film restoration | ✅ | ✅ | [page](data_1.14.0/loaders/mambaofr/README.md) |
| [mgfrofr](#mgfrofr) | 4 | Old-film restoration | ✅ | — | [page](data_1.14.0/loaders/mgfrofr/README.md) |
| [nafnet](#nafnet) | 5 (held out) | Image restoration | — | ✅ | [page](data_1.14.0/loaders/nafnet/README.md) |
| [realesrgan](#realesrgan) | 5 (held out) | Blind super-resolution | — | ✅ | [page](data_1.14.0/loaders/realesrgan/README.md) |
| [codeformer](#codeformer) | 5 (held out) | Face restoration | — | ✅ | [page](data_1.14.0/loaders/codeformer/README.md) |
| [retinexformer](#retinexformer) | 5 (held out) | Low-light enhancement | — | ✅ | [page](data_1.14.0/loaders/retinexformer/README.md) |
| [hat](#hat) | 5 (held out) | Image super-resolution | — | ✅ | [page](data_1.14.0/loaders/hat/README.md) |
| [edsr](#edsr) | 5 (held out) | Image super-resolution | — | ✅ | [page](data_1.14.0/loaders/edsr/README.md) |
| [edsr_img](#edsr-img) | 5 (held out) | Image super-resolution, images read on demand | — | ✅ | [page](data_1.14.0/loaders/edsr_img/README.md) |
| [mimounet](#mimounet) | 5 (held out) | Deblurring | — | ✅ | [page](data_1.14.0/loaders/mimounet/README.md) |
| [srcnn](#srcnn) | 5 (held out) | Image super-resolution | — | — | [page](data_1.14.0/loaders/srcnn/README.md) |

## kair_video

**KAIR** · Video super-resolution · Study 3 · [cszn/KAIR](https://github.com/cszn/KAIR) at commit `fc1732f4a451` · results: [data_1.14.0/loaders/kair_video](data_1.14.0/loaders/kair_video/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_kair_video.py:KairVideoTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/kair_video
```

What the study obtained through the adapter: window — 5 frame(s) per item; 8 distinct windows over 8 draws; input — the stored checkerboard was delivered in all 8 draws; content — crop; 79 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_video.json \
    --follow-config --profile ddc_out/kair_video/profile.json \
    --certificate ddc_out/kair_video/certificate.json -- python main_train_vrt.py \
    --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json
```

The answers of the study: [data_1.14.0/loaders/kair_video/answers.wizard.json](data_1.14.0/loaders/kair_video/answers.wizard.json). What the study obtained: **PASS** — `requirement:scale` PASS, `requirement:input` PASS, `requirement:frames` PASS, `requirement:patch` PASS, `requirement:rotation` PASS, `follows:scale` PASS, `follows:frames` PASS, `follows:patch` PASS, `follows:rotation` PASS.


## kair_blindsr

**KAIR** · Blind image super-resolution · Study 3, 4 · [cszn/KAIR](https://github.com/cszn/KAIR) at commit `fc1732f4a451` · results: [data_1.14.0/loaders/kair_blindsr](data_1.14.0/loaders/kair_blindsr/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_kair_blindsr.py:KairBlindSRAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/kair_blindsr
```

With the requirements of Study 4 ([contracts/kair_blindsr.yml](contracts/kair_blindsr.yml): `patch: 320`):

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_kair_blindsr.py:KairBlindSRAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' \
    --contract studies/contracts/kair_blindsr.yml --out ddc_out/kair_blindsr
```

What the study obtained through the adapter: window — 1 frame(s) per item; single image: there is no window to move; input — the stored checkerboard was delivered in none of 8 draws; content — crop; 108 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_blindsr.json \
    --follow-config --profile ddc_out/kair_blindsr/profile.json \
    --certificate ddc_out/kair_blindsr/certificate.json -- python main_train_psnr.py \
    --opt options/train_bsrgan_x4_psnr.json
```

The answers of the study: [data_1.14.0/loaders/kair_blindsr/answers.wizard.json](data_1.14.0/loaders/kair_blindsr/answers.wizard.json). What the study obtained: **FAIL** — `requirement:scale` PASS, `requirement:patch` FAIL, `follows:scale` PASS, `follows:patch` SKIP.


## uformer

**Uformer** · Image restoration · Study 3 · [ZhendongWang6/Uformer](https://github.com/ZhendongWang6/Uformer) at commit `65fc970a8ffc` · results: [data_1.14.0/loaders/uformer](data_1.14.0/loaders/uformer/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_uformer.py:UformerAdapter \
    --adapter-args '{"root": "/path/to/Uformer"}' --out ddc_out/uformer
```

What the study obtained through the adapter: window — 1 frame(s) per item; single image: there is no window to move; input — the stored checkerboard was delivered in all 8 draws; content — crop; 61 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Uformer
python -m treatment_identity wizard --cwd . --answers ddc_uformer.json --follow-config \
    --profile ddc_out/uformer/profile.json \
    --certificate ddc_out/uformer/certificate.json -- python train/train_denoise.py \
    --arch Uformer_B --batch_size 32 --train_ps 128 \
    --train_dir ../datasets/denoising/sidd/train \
    --val_dir ../datasets/denoising/sidd/val
```

The answers of the study: [data_1.14.0/loaders/uformer/answers.wizard.json](data_1.14.0/loaders/uformer/answers.wizard.json). What the study obtained: **PASS** — `requirement:patch` PASS, `follows:patch` PASS.


## mprnet

**MPRNet** · Image restoration · Study 3 · [swz30/MPRNet](https://github.com/swz30/MPRNet) at commit `43feb2aed45f` · results: [data_1.14.0/loaders/mprnet](data_1.14.0/loaders/mprnet/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_mprnet.py:MprnetAdapter \
    --adapter-args '{"root": "/path/to/MPRNet"}' --out ddc_out/mprnet
```

What the study obtained through the adapter: window — 1 frame(s) per item; single image: there is no window to move; input — the stored checkerboard was delivered in all 8 draws; content — crop; 40 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MPRNet/Denoising
python -m treatment_identity wizard --cwd . --answers ddc_mprnet.json --follow-config \
    --profile ddc_out/mprnet/profile.json --certificate ddc_out/mprnet/certificate.json \
    -- python train.py
```

The answers of the study: [data_1.14.0/loaders/mprnet/answers.wizard.json](data_1.14.0/loaders/mprnet/answers.wizard.json). What the study obtained: **PASS** — `requirement:patch` PASS, `follows:patch` PASS.


## zerodce

**Zero-DCE** · Low-light enhancement · Study 3, 4 · [Li-Chongyi/Zero-DCE](https://github.com/Li-Chongyi/Zero-DCE) at commit `e0f4adc54d0f` · results: [data_1.14.0/loaders/zerodce](data_1.14.0/loaders/zerodce/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_zerodce.py:ZeroDceAdapter \
    --adapter-args '{"root": "/path/to/Zero-DCE/Zero-DCE_code"}' --out ddc_out/zerodce
```

What the study obtained through the adapter: window — 1 frame(s) per item; single image: there is no window to move; input — zero-reference: no target exists for the comparison; content — reshape; 41 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Zero-DCE/Zero-DCE_code
python -m treatment_identity wizard --cwd . --answers ddc_zerodce.json --follow-config \
    --profile ddc_out/zerodce/profile.json \
    --certificate ddc_out/zerodce/certificate.json -- python lowlight_train.py \
    --lowlight_images_path data/train_data/
```

The answers of the study: [data_1.14.0/loaders/zerodce/answers.wizard.json](data_1.14.0/loaders/zerodce/answers.wizard.json). What the study obtained: **INCONCLUSIVE** — no requirement judged.


## mmagic

**MMagic** · Video super-resolution · Study 3 · [open-mmlab/mmagic](https://github.com/open-mmlab/mmagic) at commit `0a560bba9b79` · results: [data_1.14.0/loaders/mmagic](data_1.14.0/loaders/mmagic/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_mmagic.py:MmagicFramesAdapter \
    --adapter-args '{"root": "/path/to/mmagic"}' --out ddc_out/mmagic
```

What the study obtained through the adapter: window — 5 frame(s) per item; 7 distinct windows over 8 draws; input — the stored checkerboard was delivered in all 8 draws; content — crop; 72 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/mmagic
python -m treatment_identity wizard --cwd . --answers ddc_mmagic.json --follow-config \
    --profile ddc_out/mmagic/profile.json --certificate ddc_out/mmagic/certificate.json \
    -- python tools/train.py configs/basicvsr/basicvsr_2xb4_reds4.py
```

The answers of the study: [data_1.14.0/loaders/mmagic/answers.wizard.json](data_1.14.0/loaders/mmagic/answers.wizard.json). What the study obtained: **PASS** — `requirement:scale` PASS, `requirement:patch` PASS, `follows:scale` PASS, `follows:patch` PASS.


## pix2pix_colorization

**pix2pix** · Colourisation · Study 3 · [junyanz/pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) at commit `2a7afba2895d` · results: [data_1.14.0/loaders/pix2pix_colorization](data_1.14.0/loaders/pix2pix_colorization/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_pix2pix_colorization.py:Pix2pixColorizationAdapter \
    --adapter-args '{"root": "/path/to/pytorch-CycleGAN-and-pix2pix"}' \
    --out ddc_out/pix2pix_colorization
```

What the study obtained through the adapter: window — 1 frame(s) per item; single image: there is no window to move; input — the stored checkerboard was delivered in none of 8 draws; content — reshape; 51 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/pytorch-CycleGAN-and-pix2pix
python -m treatment_identity wizard --cwd . --answers ddc_pix2pix_colorization.json \
    --follow-config --profile ddc_out/pix2pix_colorization/profile.json \
    --certificate ddc_out/pix2pix_colorization/certificate.json -- python train.py \
    --dataroot ./datasets/colorization --name color_pix2pix --model colorization
```

The answers of the study: [data_1.14.0/loaders/pix2pix_colorization/answers.wizard.json](data_1.14.0/loaders/pix2pix_colorization/answers.wizard.json). What the study obtained: **INCONCLUSIVE** — no requirement judged.


## restormer

**Restormer** · Image restoration · Study 3 · [swz30/Restormer](https://github.com/swz30/Restormer) at commit `68dc6ac472db` · results: [data_1.14.0/loaders/restormer](data_1.14.0/loaders/restormer/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_restormer.py:RestormerAdapter \
    --adapter-args '{"root": "/path/to/Restormer"}' --out ddc_out/restormer
```

What the study obtained through the adapter: window — 1 frame(s) per item; single image: there is no window to move; input — the stored checkerboard was delivered in all 8 draws; content — crop; 83 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Restormer
python -m treatment_identity wizard --cwd . --answers ddc_restormer.json --follow-config \
    --profile ddc_out/restormer/profile.json \
    --certificate ddc_out/restormer/certificate.json -- python basicsr/train.py \
    -opt Deraining/Options/Deraining_Restormer.yml
```

The answers of the study: [data_1.14.0/loaders/restormer/answers.wizard.json](data_1.14.0/loaders/restormer/answers.wizard.json). What the study obtained: **PASS** — `requirement:scale` PASS, `requirement:input` PASS, `requirement:patch` PASS, `follows:patch` PASS.


## ddcolor_lab

**DDColor** · Colourisation · Study 3, 4 · [piddnad/DDColor](https://github.com/piddnad/DDColor) at commit `2adb63f2656a` · results: [data_1.14.0/loaders/ddcolor_lab](data_1.14.0/loaders/ddcolor_lab/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_ddcolor_lab.py:DDColorLabAdapter \
    --adapter-args '{"root": "/path/to/DDColor"}' --out ddc_out/ddcolor_lab
```

What the study obtained through the adapter: window — 1 frame(s) per item; single image: there is no window to move; input — the stored checkerboard was delivered in none of 8 draws; content — reshape; 166 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/DDColor
python -m treatment_identity wizard --cwd . --answers ddc_ddcolor_lab.json \
    --follow-config --profile ddc_out/ddcolor_lab/profile.json \
    --certificate ddc_out/ddcolor_lab/certificate.json -- python basicsr/train.py \
    -opt options/train/train_ddcolor.yml
```

The answers of the study: [data_1.14.0/loaders/ddcolor_lab/answers.wizard.json](data_1.14.0/loaders/ddcolor_lab/answers.wizard.json). What the study obtained: **FAIL** — `requirement:scale` PASS, `requirement:patch` PASS, `requirement:rotation` PASS, `follows:patch` PASS, `follows:rotation` FAIL.


## basicsr_reds

**BasicSR** · Video super-resolution · Study 3 · [XPixelGroup/BasicSR](https://github.com/XPixelGroup/BasicSR) at commit `8d56e3a045f9` · results: [data_1.14.0/loaders/basicsr_reds](data_1.14.0/loaders/basicsr_reds/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_basicsr_reds.py:BasicSRRedsAdapter \
    --adapter-args '{"basicsr_root": "/path/to/BasicSR"}' --out ddc_out/basicsr_reds
```

What the study obtained through the adapter: window — 5 frame(s) per item; 8 distinct windows over 8 draws; input — the stored checkerboard was delivered in all 8 draws; content — crop; 93 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/BasicSR
python -m treatment_identity wizard --cwd . --answers ddc_basicsr_reds.json \
    --follow-config --profile ddc_out/basicsr_reds/profile.json \
    --certificate ddc_out/basicsr_reds/certificate.json -- python basicsr/train.py \
    -opt options/train/BasicVSR/train_BasicVSR_REDS.yml
```

The answers of the study: [data_1.14.0/loaders/basicsr_reds/answers.wizard.json](data_1.14.0/loaders/basicsr_reds/answers.wizard.json). What the study obtained: **PASS** — `requirement:scale` PASS, `requirement:input` PASS, `requirement:frames` PASS, `requirement:patch` PASS, `requirement:rotation` PASS, `follows:scale` PASS, `follows:frames` PASS, `follows:patch` PASS, `follows:rotation` PASS.


## diffueraser

**DiffuEraser** · Video inpainting · Study 3 · [lixiaowen-xw/DiffuEraser](https://github.com/lixiaowen-xw/DiffuEraser) at commit `8e6f279ac753` · results: [data_1.14.0/loaders/diffueraser](data_1.14.0/loaders/diffueraser/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_diffueraser.py:DiffuEraserAdapter \
    --adapter-args '{"root": "/path/to/DiffuEraser"}' --out ddc_out/diffueraser
```

What the study obtained through the adapter: window — 5 frame(s) per item; 8 distinct windows over 8 draws; input — the stored checkerboard was delivered in none of 8 draws; content — rescale; 103 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `diffueraser`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/DiffuEraser
python -m treatment_identity wizard --cwd . --answers ddc_diffueraser.json \
    --follow-config --profile ddc_out/diffueraser/profile.json \
    --certificate ddc_out/diffueraser/certificate.json -- python \
    train_DiffuEraser_stage1.py \
    --base_model_name_or_path=../weights/stable-diffusion-v1-5 \
    --brushnet_model_name_or_path=../weights/diffuEraser/brushnet \
    --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train \
    "--csv_file=['data/train/dataset1/metadata.csv']" --resolution=512 --nframes=10 \
    --mixed_precision=no --train_batch_size=1 --dataloader_num_workers=2 \
    --learning_rate=1e-05 --resume_from_checkpoint=latest --validation_steps=2000 \
    --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1
```

The answers of the study: [data_1.14.0/loaders/diffueraser/answers.wizard.json](data_1.14.0/loaders/diffueraser/answers.wizard.json). What the study obtained: **PASS** — `requirement:short_side` PASS, `requirement:frames` PASS, `follows:short_side` PASS, `follows:frames` PASS.


## e2fgvi

**E2FGVI** · Video inpainting · Study 3 · [MCG-NKU/E2FGVI](https://github.com/MCG-NKU/E2FGVI) at commit `709cbe319edc` · results: [data_1.14.0/loaders/e2fgvi](data_1.14.0/loaders/e2fgvi/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_e2fgvi.py:E2fgviAdapter \
    --adapter-args '{"root": "/path/to/E2FGVI"}' --out ddc_out/e2fgvi
```

What the study obtained through the adapter: window — 8 frame(s) per item; 8 distinct windows over 8 draws; input — the stored checkerboard was delivered in none of 8 draws; content — reshape; 109 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `open-mmlab`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/E2FGVI
python -m treatment_identity wizard --cwd . --answers ddc_e2fgvi.json --follow-config \
    --profile ddc_out/e2fgvi/profile.json --certificate ddc_out/e2fgvi/certificate.json \
    -- python train.py -c configs/train_e2fgvi.json
```

The answers of the study: [data_1.14.0/loaders/e2fgvi/answers.wizard.json](data_1.14.0/loaders/e2fgvi/answers.wizard.json). What the study obtained: **INCONCLUSIVE** — no requirement judged.


## gfpgan

**GFPGAN** · Face restoration · Study 3, 4 · [TencentARC/GFPGAN](https://github.com/TencentARC/GFPGAN) at commit `7552a7791caa` · results: [data_1.14.0/loaders/gfpgan](data_1.14.0/loaders/gfpgan/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' --out ddc_out/gfpgan
```

With the requirements of Study 4 ([contracts/gfpgan.yml](contracts/gfpgan.yml): `patch: 512`):

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' --contract studies/contracts/gfpgan.yml \
    --out ddc_out/gfpgan
```

What the study obtained through the adapter: window — 1 frame(s) per item; single image: there is no window to move; input — the stored checkerboard was delivered in none of 8 draws; content — crop; 143 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/GFPGAN
python -m treatment_identity wizard --cwd . --answers ddc_gfpgan.json --follow-config \
    --profile ddc_out/gfpgan/profile.json --certificate ddc_out/gfpgan/certificate.json \
    -- python gfpgan/train.py -opt options/train_gfpgan_v1.yml
```

The answers of the study: [data_1.14.0/loaders/gfpgan/answers.wizard.json](data_1.14.0/loaders/gfpgan/answers.wizard.json). What the study obtained: **FAIL** — `requirement:patch` FAIL, `follows:patch` FAIL.


## lama

**LaMa** · Image inpainting · Study 3, 4 · [advimman/lama](https://github.com/advimman/lama) at commit `786f5936b27f` · results: [data_1.14.0/loaders/lama](data_1.14.0/loaders/lama/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_lama.py:LamaAdapter \
    --adapter-args '{"root": "/path/to/lama"}' --out ddc_out/lama
```

With the requirements of Study 4 ([contracts/lama.yml](contracts/lama.yml): `patch: 256`):

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_lama.py:LamaAdapter \
    --adapter-args '{"root": "/path/to/lama"}' --contract studies/contracts/lama.yml \
    --out ddc_out/lama
```

What the study obtained through the adapter: window — 1 frame(s) per item; single image: there is no window to move; input — the stored checkerboard was delivered in none of 8 draws; content — crop; 129 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `open-mmlab`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/lama
TORCH_HOME=/path/to/lama python -m treatment_identity wizard --cwd . --answers ddc_lama.json --follow-config \
    --profile ddc_out/lama/profile.json --certificate ddc_out/lama/certificate.json \
    -- python bin/train.py -cn lama-fourier-celeba location=celeba_example \
    location.data_root_dir=/path/to/lama/celeba-hq-dataset/ \
    location.out_root_dir=/path/to/lama/experiments/ \
    location.tb_dir=/path/to/lama/tb_logs/ location.pretrained_models=/path/to/lama/ \
    trainer.kwargs.gpus=0 trainer.kwargs.accelerator=null \
    trainer.kwargs.num_sanity_val_steps=0
```

The answers of the study: [data_1.14.0/loaders/lama/answers.wizard.json](data_1.14.0/loaders/lama/answers.wizard.json). What the study obtained: **FAIL** — `requirement:patch` FAIL, `follows:patch` FAIL.


## propainter

**ProPainter** · Video inpainting · Study 3 · [sczhou/ProPainter](https://github.com/sczhou/ProPainter) at commit `e870e79321c3` · results: [data_1.14.0/loaders/propainter](data_1.14.0/loaders/propainter/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_propainter.py:ProPainterAdapter \
    --adapter-args '{"root": "/path/to/ProPainter"}' --out ddc_out/propainter
```

What the study obtained through the adapter: window — 16 frame(s) per item; 8 distinct windows over 8 draws; input — the stored checkerboard was delivered in none of 8 draws; content — reshape; 79 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/ProPainter
python -m treatment_identity wizard --cwd . --answers ddc_propainter.json \
    --follow-config --profile ddc_out/propainter/profile.json \
    --certificate ddc_out/propainter/certificate.json -- python train.py \
    -c configs/train_propainter.json
```

The answers of the study: [data_1.14.0/loaders/propainter/answers.wizard.json](data_1.14.0/loaders/propainter/answers.wizard.json). What the study obtained: **INCONCLUSIVE** — no requirement judged.


## vrt

**VRT** · Video super-resolution (KAIR's loader) · Study 3 · [JingyunLiang/VRT](https://github.com/JingyunLiang/VRT) at commit `ed9498a9de21` · results: [data_1.14.0/loaders/vrt](data_1.14.0/loaders/vrt/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_vrt.py:VrtTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/vrt
```

What the study obtained through the adapter: window — 5 frame(s) per item; 8 distinct windows over 8 draws; input — the stored checkerboard was delivered in all 8 draws; content — crop; 122 lines of adapter.

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_vrt.json --follow-config \
    --profile ddc_out/vrt/profile.json --certificate ddc_out/vrt/certificate.json \
    -- python main_train_vrt.py \
    --opt options/vrt/001_train_vrt_videosr_bi_reds_6frames.json
```

The answers of the study: [data_1.14.0/loaders/vrt/answers.wizard.json](data_1.14.0/loaders/vrt/answers.wizard.json). What the study obtained: **PASS** — `requirement:scale` PASS, `requirement:input` PASS, `requirement:frames` PASS, `requirement:patch` PASS, `requirement:rotation` PASS, `follows:scale` PASS, `follows:frames` PASS, `follows:patch` PASS, `follows:rotation` PASS.


## rtn

**RTN** · Old-film restoration · Study 4 · [raywzy/Bringing-Old-Films-Back-to-Life](https://github.com/raywzy/Bringing-Old-Films-Back-to-Life) at commit `54df59417c9c` · results: [data_1.14.0/loaders/rtn](data_1.14.0/loaders/rtn/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RTN", "repo": "/path/to/Bringing-Old-Films-Back-to-Life", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/rtn
```

With the requirements of Study 4 ([contracts/rtn.yml](contracts/rtn.yml): `window: moves`, `operator_order: random`):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RTN", "repo": "/path/to/Bringing-Old-Films-Back-to-Life", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/contracts/rtn.yml --out ddc_out/rtn
```

What the study obtained: the certificate [old_film/certificates/released/rtn.md](old_film/certificates/released/rtn.md).

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Bringing-Old-Films-Back-to-Life
python -m treatment_identity wizard --cwd . --answers ddc_rtn.json \
    --contract /path/to/treatment-identity/studies/contracts/rtn.yml --follow-config \
    --profile ddc_out/rtn/profile.json --certificate ddc_out/rtn/certificate.json \
    -- python VP_code/main_gan.py --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 \
    --nodes 1 --gpus 1 --discriminator_name discriminator_v2 --which_gan hinge
```

The answers of the study: [data_1.14.0/loaders/rtn/answers.wizard.json](data_1.14.0/loaders/rtn/answers.wizard.json). What the study obtained: **FAIL** — `requirement:frames` PASS, `requirement:scale` PASS, `requirement:rotation` PASS, `requirement:patch` PASS, `requirement:window` FAIL, `requirement:operator_order` FAIL, `follows:frames` PASS, `follows:rotation` PASS, `follows:patch` PASS.


## rrtn

**RRTN** · Old-film restoration · Study 4 · [mountln/RRTN-old-film-restoration](https://github.com/mountln/RRTN-old-film-restoration) at commit `832495f24555` · results: [data_1.14.0/loaders/rrtn](data_1.14.0/loaders/rrtn/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RRTN", "repo": "/path/to/RRTN-old-film-restoration", "channels": 1, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/rrtn
```

With the requirements of Study 4 ([contracts/rrtn.yml](contracts/rrtn.yml): `window: moves`, `operator_order: random`):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RRTN", "repo": "/path/to/RRTN-old-film-restoration", "channels": 1, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/contracts/rrtn.yml --out ddc_out/rrtn
```

What the study obtained: the certificate [old_film/certificates/released/rrtn.md](old_film/certificates/released/rrtn.md).

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/RRTN-old-film-restoration
python -m treatment_identity wizard --cwd . --answers ddc_rrtn.json \
    --contract /path/to/treatment-identity/studies/contracts/rrtn.yml --follow-config \
    --profile ddc_out/rrtn/profile.json --certificate ddc_out/rrtn/certificate.json \
    -- python VP_code/main_gan.py --name rrtn --num_recursion 1 --epoch 30 --gpus 1
```

The answers of the study: [data_1.14.0/loaders/rrtn/answers.wizard.json](data_1.14.0/loaders/rrtn/answers.wizard.json). What the study obtained: **FAIL** — `requirement:frames` PASS, `requirement:scale` PASS, `requirement:rotation` PASS, `requirement:patch` PASS, `requirement:window` PASS, `requirement:operator_order` FAIL, `follows:frames` PASS, `follows:rotation` PASS, `follows:patch` PASS.


## mambaofr

**MambaOFR** · Old-film restoration · Study 4 · [MaoAYD/MambaOFR](https://github.com/MaoAYD/MambaOFR) at commit `0a53f6dc9379` · results: [data_1.14.0/loaders/mambaofr](data_1.14.0/loaders/mambaofr/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MambaOFR", "repo": "/path/to/MambaOFR", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/mambaofr
```

With the requirements of Study 4 ([contracts/mambaofr.yml](contracts/mambaofr.yml): `window: moves`, `operator_order: random`):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MambaOFR", "repo": "/path/to/MambaOFR", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/contracts/mambaofr.yml --out ddc_out/mambaofr
```

What the study obtained: the certificate [old_film/certificates/released/mambaofr.md](old_film/certificates/released/mambaofr.md).

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MambaOFR
python -m treatment_identity wizard --cwd . --answers ddc_mambaofr.json \
    --contract /path/to/treatment-identity/studies/contracts/mambaofr.yml \
    --follow-config --profile ddc_out/mambaofr/profile.json \
    --certificate ddc_out/mambaofr/certificate.json -- python VP_code/main_gan.py \
    --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 \
    --discriminator_name discriminator_v2 --which_gan hinge
```

The answers of the study: [data_1.14.0/loaders/mambaofr/answers.wizard.json](data_1.14.0/loaders/mambaofr/answers.wizard.json). What the study obtained: **FAIL** — `requirement:frames` PASS, `requirement:scale` PASS, `requirement:rotation` PASS, `requirement:patch` PASS, `requirement:window` FAIL, `requirement:operator_order` FAIL, `follows:frames` PASS, `follows:rotation` PASS, `follows:patch` PASS.


## mgfrofr

**MgfrOFR** · Old-film restoration · Study 4 · [wscffaa/MgfrOFR](https://github.com/wscffaa/MgfrOFR) at commit `0302b90142d6` · results: [data_1.14.0/loaders/mgfrofr](data_1.14.0/loaders/mgfrofr/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/mgfrofr
```

With the requirements of Study 4 ([contracts/mgfrofr.yml](contracts/mgfrofr.yml): `window: moves`, `operator_order: random`):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/contracts/mgfrofr.yml --out ddc_out/mgfrofr
```

What the study obtained: the certificate [old_film/certificates/released/mgfrofr.md](old_film/certificates/released/mgfrofr.md).

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MgfrOFR
python -m treatment_identity wizard --cwd . --answers ddc_mgfrofr.json \
    --contract /path/to/treatment-identity/studies/contracts/mgfrofr.yml --follow-config \
    --profile ddc_out/mgfrofr/profile.json \
    --certificate ddc_out/mgfrofr/certificate.json -- python train.py \
    -opt options/train/mgfrofr_a3_full.yml
```

The answers of the study: [data_1.14.0/loaders/mgfrofr/answers.wizard.json](data_1.14.0/loaders/mgfrofr/answers.wizard.json). Its training command does not run at the audited commit (its README names scripts/train.py, which is absent, and train.py imports basicofr.archs, which the repository does not contain), so it was not connected through the wizard.


## nafnet

**NAFNet** · Image restoration · Study 5 (held out) · [megvii-research/NAFNet](https://github.com/megvii-research/NAFNet) at commit `2b4af71ebe09` · results: [data_1.14.0/loaders/nafnet](data_1.14.0/loaders/nafnet/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/NAFNet
python -m treatment_identity wizard --cwd . --answers ddc_nafnet.json --follow-config \
    --profile ddc_out/nafnet/profile.json --certificate ddc_out/nafnet/certificate.json \
    -- python basicsr/train.py -opt options/train/REDS/NAFNet-width64.yml
```

The answers of the study: [data_1.14.0/loaders/nafnet/answers.wizard.json](data_1.14.0/loaders/nafnet/answers.wizard.json). What the study obtained: **PASS** — `requirement:scale` PASS, `requirement:input` PASS, `requirement:patch` PASS, `requirement:rotation` PASS, `follows:patch` PASS, `follows:rotation` PASS.


## realesrgan

**Real-ESRGAN** · Blind super-resolution · Study 5 (held out) · [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) at commit `a4abfb2979a7` · results: [data_1.14.0/loaders/realesrgan](data_1.14.0/loaders/realesrgan/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Real-ESRGAN
python -m treatment_identity wizard --cwd . --answers ddc_realesrgan.json \
    --follow-config --profile ddc_out/realesrgan/profile.json \
    --certificate ddc_out/realesrgan/certificate.json -- python realesrgan/train.py \
    -opt options/train_realesrnet_x4plus.yml
```

The answers of the study: [data_1.14.0/loaders/realesrgan/answers.wizard.json](data_1.14.0/loaders/realesrgan/answers.wizard.json). What the study obtained: **FAIL** — `requirement:scale` FAIL, `requirement:patch` FAIL, `requirement:rotation` PASS, `follows:scale` FAIL, `follows:patch` FAIL, `follows:rotation` PASS.


## codeformer

**CodeFormer** · Face restoration · Study 5 (held out) · [sczhou/CodeFormer](https://github.com/sczhou/CodeFormer) at commit `b33cc7d639d6` · results: [data_1.14.0/loaders/codeformer](data_1.14.0/loaders/codeformer/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/CodeFormer
python -m treatment_identity wizard --cwd . --answers ddc_codeformer.json \
    --follow-config --profile ddc_out/codeformer/profile.json \
    --certificate ddc_out/codeformer/certificate.json -- python basicsr/train.py \
    -opt options/VQGAN_512_ds32_nearest_stage1.yml
```

The answers of the study: [data_1.14.0/loaders/codeformer/answers.wizard.json](data_1.14.0/loaders/codeformer/answers.wizard.json). What the study obtained: **FAIL** — `requirement:patch` FAIL, `follows:patch` SKIP.


## retinexformer

**Retinexformer** · Low-light enhancement · Study 5 (held out) · [caiyuanhao1998/Retinexformer](https://github.com/caiyuanhao1998/Retinexformer) at commit `1e9a0efce4b3` · results: [data_1.14.0/loaders/retinexformer](data_1.14.0/loaders/retinexformer/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Retinexformer
python -m treatment_identity wizard --cwd . --answers ddc_retinexformer.json \
    --follow-config --profile ddc_out/retinexformer/profile.json \
    --certificate ddc_out/retinexformer/certificate.json -- python basicsr/train.py \
    --opt Options/RetinexFormer_LOL_v1.yml
```

The answers of the study: [data_1.14.0/loaders/retinexformer/answers.wizard.json](data_1.14.0/loaders/retinexformer/answers.wizard.json). What the study obtained: **PASS** — `requirement:scale` PASS, `requirement:input` PASS, `requirement:patch` PASS, `follows:patch` PASS.


## hat

**HAT** · Image super-resolution · Study 5 (held out) · [XPixelGroup/HAT](https://github.com/XPixelGroup/HAT) at commit `1638a9a82258` · results: [data_1.14.0/loaders/hat](data_1.14.0/loaders/hat/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/HAT
python -m treatment_identity wizard --cwd . --answers ddc_hat.json --follow-config \
    --profile ddc_out/hat/profile.json --certificate ddc_out/hat/certificate.json \
    -- python hat/train.py -opt options/train/train_HAT_SRx2_from_scratch.yml
```

The answers of the study: [data_1.14.0/loaders/hat/answers.wizard.json](data_1.14.0/loaders/hat/answers.wizard.json). What the study obtained: **PASS** — `requirement:scale` PASS, `requirement:input` PASS, `requirement:rotation` PASS, `follows:scale` PASS, `follows:rotation` PASS.


## edsr

**EDSR** · Image super-resolution · Study 5 (held out) · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at commit `8dba5581a750` · results: [data_1.14.0/loaders/edsr](data_1.14.0/loaders/edsr/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/EDSR-PyTorch/src
python -m treatment_identity wizard --cwd . --answers ddc_edsr.json --follow-config \
    --profile ddc_out/edsr/profile.json --certificate ddc_out/edsr/certificate.json \
    -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 \
    --reset --dir_data ../dataset
```

The answers of the study: [data_1.14.0/loaders/edsr/answers.wizard.json](data_1.14.0/loaders/edsr/answers.wizard.json). What the study obtained: **FAIL** — `requirement:scale` N/A, `requirement:patch` SKIP, `follows:scale` SKIP, `follows:patch` FAIL.


## edsr_img

**EDSR** · Image super-resolution, images read on demand · Study 5 (held out) · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at commit `8dba5581a750` · results: [data_1.14.0/loaders/edsr_img](data_1.14.0/loaders/edsr_img/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/EDSR-PyTorch/src
python -m treatment_identity wizard --cwd . --answers ddc_edsr_img.json --follow-config \
    --profile ddc_out/edsr_img/profile.json \
    --certificate ddc_out/edsr_img/certificate.json -- python main.py --model EDSR \
    --scale 2 --patch_size 96 --save edsr_baseline_x2 --reset --dir_data ../dataset \
    --ext img
```

The answers of the study: [data_1.14.0/loaders/edsr_img/answers.wizard.json](data_1.14.0/loaders/edsr_img/answers.wizard.json). What the study obtained: **PARTIAL** — `requirement:scale` PASS, `requirement:patch` PASS, `follows:scale` SKIP, `follows:patch` PASS.


## mimounet

**MIMO-UNet** · Deblurring · Study 5 (held out) · [chosj95/MIMO-UNet](https://github.com/chosj95/MIMO-UNet) at commit `5c580135ed1c` · results: [data_1.14.0/loaders/mimounet](data_1.14.0/loaders/mimounet/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MIMO-UNet
python -m treatment_identity wizard --cwd . --answers ddc_mimounet.json --follow-config \
    --profile ddc_out/mimounet/profile.json \
    --certificate ddc_out/mimounet/certificate.json -- python main.py \
    --model_name MIMO-UNet --mode train --data_dir dataset/GOPRO
```

The answers of the study: [data_1.14.0/loaders/mimounet/answers.wizard.json](data_1.14.0/loaders/mimounet/answers.wizard.json). What the study obtained: **INCONCLUSIVE** — no requirement judged.


## srcnn

**SRCNN** · Image super-resolution · Study 5 (held out) · [yjn870/SRCNN-pytorch](https://github.com/yjn870/SRCNN-pytorch) at commit `064dbaac0985` · results: [data_1.14.0/loaders/srcnn](data_1.14.0/loaders/srcnn/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/SRCNN-pytorch
python -m treatment_identity wizard --cwd . --answers ddc_srcnn.json --follow-config \
    --profile ddc_out/srcnn/profile.json --certificate ddc_out/srcnn/certificate.json \
    -- python train.py --train-file data/91-image_x3.h5 --eval-file data/Set5_x3.h5 \
    --outputs-dir outputs --scale 3 --lr 1e-4 --batch-size 16 --num-epochs 400 \
    --num-workers 8 --seed 123
```

The answers of the study: [data_1.14.0/loaders/srcnn/answers.wizard.json](data_1.14.0/loaders/srcnn/answers.wizard.json). Its training data are one HDF5 file, for which the wizard has no stand-in: no profile.

