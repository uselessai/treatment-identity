# Every call of DDC on the article's projects

The command lines that check each loader of the article, through its adapter (Studies 3 and 4) and through the project's own training command (Study 5). Each loader also has its own folder, `studies/loaders/<loader>/`, with its contract, its answers, its results and these commands. Written by `studies/make_commands.py` from the scripts that ran the studies.

**Before you start.**

- Clone each project at the commit given and replace `/path/to/<Project>` by where you cloned it.
- Run DDC in the environment where the project runs, with DDC installed in it (`pip install "git+https://github.com/uselessai/treatment-identity.git"`). The adapter commands are run from a clone of this repository, which holds the adapters and the contracts.
- Every command writes `<out>/<name>.json`, its report `<name>.md` and `<name>.trace.md`; every command has `--help`. See [docs/COMMAND_LINE.md](../docs/COMMAND_LINE.md); how to write a contract: [docs/CONTRACTS.md](../docs/CONTRACTS.md).
- The `--answers` files of the study hold the absolute paths of the study machine. Copy one and change its paths, or start with a new file name: the wizard then asks what it needs and keeps your answers.
- What the wizard asked on each project, how it was answered, what it printed and wrote: [wizard/README.md](wizard/README.md).
- The study ran each command on one CPU core with no GPU (`taskset -c 4`, `OMP_NUM_THREADS=1`, `CUDA_VISIBLE_DEVICES=`).

**Checked.** On 1 December 2026, with release 1.17.0, every adapter command of this page was run on clones of the projects at the commits given: the 16 profiles of Study 3 are equal to those of the study (content, window, input source, shapes), and the seven checks give the verdicts of Study 4 (sample size not delivered for KAIR BlindSR, GFPGAN and LaMa; a window that never moves for RTN, MambaOFR and MgfrOFR and one that moves for RRTN; one order of operations for all four).

## The loaders

| Loader | Study | Task | Contract | Adapter | Training command | Its folder |
|---|---|---|---|---|---|---|
| [kair_video](#kair-video) | 3 | Video super-resolution | — | ✅ | ✅ | [loaders/kair_video](loaders/kair_video/README.md) |
| [kair_blindsr](#kair-blindsr) | 3, 4 | Blind image super-resolution | ✅ | ✅ | ✅ | [loaders/kair_blindsr](loaders/kair_blindsr/README.md) |
| [uformer](#uformer) | 3 | Image restoration | — | ✅ | ✅ | [loaders/uformer](loaders/uformer/README.md) |
| [mprnet](#mprnet) | 3 | Image restoration | — | ✅ | ✅ | [loaders/mprnet](loaders/mprnet/README.md) |
| [zerodce](#zerodce) | 3, 4 | Low-light enhancement | — | ✅ | ✅ | [loaders/zerodce](loaders/zerodce/README.md) |
| [mmagic](#mmagic) | 3 | Video super-resolution | — | ✅ | ✅ | [loaders/mmagic](loaders/mmagic/README.md) |
| [pix2pix_colorization](#pix2pix-colorization) | 3 | Colourisation | — | ✅ | ✅ | [loaders/pix2pix_colorization](loaders/pix2pix_colorization/README.md) |
| [restormer](#restormer) | 3 | Image restoration | — | ✅ | ✅ | [loaders/restormer](loaders/restormer/README.md) |
| [ddcolor_lab](#ddcolor-lab) | 3, 4 | Colourisation | — | ✅ | ✅ | [loaders/ddcolor_lab](loaders/ddcolor_lab/README.md) |
| [basicsr_reds](#basicsr-reds) | 3 | Video super-resolution | — | ✅ | ✅ | [loaders/basicsr_reds](loaders/basicsr_reds/README.md) |
| [diffueraser](#diffueraser) | 3 | Video inpainting | — | ✅ | ✅ | [loaders/diffueraser](loaders/diffueraser/README.md) |
| [e2fgvi](#e2fgvi) | 3 | Video inpainting | — | ✅ | ✅ | [loaders/e2fgvi](loaders/e2fgvi/README.md) |
| [gfpgan](#gfpgan) | 3, 4 | Face restoration | ✅ | ✅ | ✅ | [loaders/gfpgan](loaders/gfpgan/README.md) |
| [lama](#lama) | 3, 4 | Image inpainting | ✅ | ✅ | ✅ | [loaders/lama](loaders/lama/README.md) |
| [propainter](#propainter) | 3 | Video inpainting | — | ✅ | ✅ | [loaders/propainter](loaders/propainter/README.md) |
| [vrt](#vrt) | 3 | Video super-resolution (KAIR's loader) | — | ✅ | ✅ | [loaders/vrt](loaders/vrt/README.md) |
| [rtn](#rtn) | 4 | Old-film restoration | ✅ | ✅ | ✅ | [loaders/rtn](loaders/rtn/README.md) |
| [rrtn](#rrtn) | 4 | Old-film restoration | ✅ | ✅ | ✅ | [loaders/rrtn](loaders/rrtn/README.md) |
| [mambaofr](#mambaofr) | 4 | Old-film restoration | ✅ | ✅ | ✅ | [loaders/mambaofr](loaders/mambaofr/README.md) |
| [mgfrofr](#mgfrofr) | 4 | Old-film restoration | ✅ | ✅ | ✅ | [loaders/mgfrofr](loaders/mgfrofr/README.md) |
| [nafnet](#nafnet) | 5 (held out) | Image restoration | — | — | ✅ | [loaders/nafnet](loaders/nafnet/README.md) |
| [realesrgan](#realesrgan) | 5 (held out) | Blind super-resolution | — | — | ✅ | [loaders/realesrgan](loaders/realesrgan/README.md) |
| [codeformer](#codeformer) | 5 (held out) | Face restoration | — | — | ✅ | [loaders/codeformer](loaders/codeformer/README.md) |
| [retinexformer](#retinexformer) | 5 (held out) | Low-light enhancement | — | — | ✅ | [loaders/retinexformer](loaders/retinexformer/README.md) |
| [hat](#hat) | 5 (held out) | Image super-resolution | — | — | ✅ | [loaders/hat](loaders/hat/README.md) |
| [edsr](#edsr) | 5 (held out) | Image super-resolution | — | — | ✅ | [loaders/edsr](loaders/edsr/README.md) |
| [edsr_img](#edsr-img) | 5 (held out) | Image super-resolution, images read on demand | — | — | ✅ | [loaders/edsr_img](loaders/edsr_img/README.md) |
| [mimounet](#mimounet) | 5 (held out) | Deblurring | — | — | ✅ | [loaders/mimounet](loaders/mimounet/README.md) |
| [srcnn](#srcnn) | 5 (held out) | Image super-resolution | — | — | ✅ | [loaders/srcnn](loaders/srcnn/README.md) |

## kair_video

**KAIR** · Video super-resolution · Study 3 · [cszn/KAIR](https://github.com/cszn/KAIR) at commit `fc1732f4a451` · its folder: [loaders/kair_video](loaders/kair_video/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_kair_video.py:KairVideoTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/kair_video
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_video.json \
    --follow-config --profile ddc_out/kair_video/profile.json \
    --certificate ddc_out/kair_video/certificate.json -- python main_train_vrt.py \
    --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json
```

The answers of the study: [answers.wizard.json](loaders/kair_video/answers.wizard.json).


Adapter: 79 lines.


## kair_blindsr

**KAIR** · Blind image super-resolution · Study 3, 4 · [cszn/KAIR](https://github.com/cszn/KAIR) at commit `fc1732f4a451` · its folder: [loaders/kair_blindsr](loaders/kair_blindsr/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_kair_blindsr.py:KairBlindSRAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/kair_blindsr
```

With its contract ([contract.yml](loaders/kair_blindsr/contract.yml)):

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_kair_blindsr.py:KairBlindSRAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' \
    --contract studies/loaders/kair_blindsr/contract.yml --out ddc_out/kair_blindsr
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_blindsr.json \
    --contract /path/to/treatment-identity/studies/loaders/kair_blindsr/contract.yml \
    --follow-config --profile ddc_out/kair_blindsr/profile.json \
    --certificate ddc_out/kair_blindsr/certificate.json -- python main_train_psnr.py \
    --opt options/train_bsrgan_x4_psnr.json
```

The answers of the study: [answers.wizard.json](loaders/kair_blindsr/answers.wizard.json).


Adapter: 108 lines.


## uformer

**Uformer** · Image restoration · Study 3 · [ZhendongWang6/Uformer](https://github.com/ZhendongWang6/Uformer) at commit `65fc970a8ffc` · its folder: [loaders/uformer](loaders/uformer/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_uformer.py:UformerAdapter \
    --adapter-args '{"root": "/path/to/Uformer"}' --out ddc_out/uformer
```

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

The answers of the study: [answers.wizard.json](loaders/uformer/answers.wizard.json).


Adapter: 61 lines.


## mprnet

**MPRNet** · Image restoration · Study 3 · [swz30/MPRNet](https://github.com/swz30/MPRNet) at commit `43feb2aed45f` · its folder: [loaders/mprnet](loaders/mprnet/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_mprnet.py:MprnetAdapter \
    --adapter-args '{"root": "/path/to/MPRNet"}' --out ddc_out/mprnet
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MPRNet/Denoising
python -m treatment_identity wizard --cwd . --answers ddc_mprnet.json --follow-config \
    --profile ddc_out/mprnet/profile.json --certificate ddc_out/mprnet/certificate.json \
    -- python train.py
```

The answers of the study: [answers.wizard.json](loaders/mprnet/answers.wizard.json).


Adapter: 40 lines.


## zerodce

**Zero-DCE** · Low-light enhancement · Study 3, 4 · [Li-Chongyi/Zero-DCE](https://github.com/Li-Chongyi/Zero-DCE) at commit `e0f4adc54d0f` · its folder: [loaders/zerodce](loaders/zerodce/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_zerodce.py:ZeroDceAdapter \
    --adapter-args '{"root": "/path/to/Zero-DCE/Zero-DCE_code"}' --out ddc_out/zerodce
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Zero-DCE/Zero-DCE_code
python -m treatment_identity wizard --cwd . --answers ddc_zerodce.json --follow-config \
    --profile ddc_out/zerodce/profile.json \
    --certificate ddc_out/zerodce/certificate.json -- python lowlight_train.py \
    --lowlight_images_path data/train_data/
```

The answers of the study: [answers.wizard.json](loaders/zerodce/answers.wizard.json).


Adapter: 41 lines.


## mmagic

**MMagic** · Video super-resolution · Study 3 · [open-mmlab/mmagic](https://github.com/open-mmlab/mmagic) at commit `0a560bba9b79` · its folder: [loaders/mmagic](loaders/mmagic/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_mmagic.py:MmagicFramesAdapter \
    --adapter-args '{"root": "/path/to/mmagic"}' --out ddc_out/mmagic
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/mmagic
python -m treatment_identity wizard --cwd . --answers ddc_mmagic.json --follow-config \
    --profile ddc_out/mmagic/profile.json --certificate ddc_out/mmagic/certificate.json \
    -- python tools/train.py configs/basicvsr/basicvsr_2xb4_reds4.py
```

The answers of the study: [answers.wizard.json](loaders/mmagic/answers.wizard.json).


Adapter: 72 lines.


## pix2pix_colorization

**pix2pix** · Colourisation · Study 3 · [junyanz/pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) at commit `2a7afba2895d` · its folder: [loaders/pix2pix_colorization](loaders/pix2pix_colorization/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_pix2pix_colorization.py:Pix2pixColorizationAdapter \
    --adapter-args '{"root": "/path/to/pytorch-CycleGAN-and-pix2pix"}' \
    --out ddc_out/pix2pix_colorization
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/pytorch-CycleGAN-and-pix2pix
python -m treatment_identity wizard --cwd . --answers ddc_pix2pix_colorization.json \
    --follow-config --profile ddc_out/pix2pix_colorization/profile.json \
    --certificate ddc_out/pix2pix_colorization/certificate.json -- python train.py \
    --dataroot ./datasets/colorization --name color_pix2pix --model colorization
```

The answers of the study: [answers.wizard.json](loaders/pix2pix_colorization/answers.wizard.json).


Adapter: 51 lines.


## restormer

**Restormer** · Image restoration · Study 3 · [swz30/Restormer](https://github.com/swz30/Restormer) at commit `68dc6ac472db` · its folder: [loaders/restormer](loaders/restormer/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_restormer.py:RestormerAdapter \
    --adapter-args '{"root": "/path/to/Restormer"}' --out ddc_out/restormer
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Restormer
python -m treatment_identity wizard --cwd . --answers ddc_restormer.json --follow-config \
    --profile ddc_out/restormer/profile.json \
    --certificate ddc_out/restormer/certificate.json -- python basicsr/train.py \
    -opt Deraining/Options/Deraining_Restormer.yml
```

The answers of the study: [answers.wizard.json](loaders/restormer/answers.wizard.json).


Adapter: 83 lines.


## ddcolor_lab

**DDColor** · Colourisation · Study 3, 4 · [piddnad/DDColor](https://github.com/piddnad/DDColor) at commit `2adb63f2656a` · its folder: [loaders/ddcolor_lab](loaders/ddcolor_lab/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_ddcolor_lab.py:DDColorLabAdapter \
    --adapter-args '{"root": "/path/to/DDColor"}' --out ddc_out/ddcolor_lab
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/DDColor
python -m treatment_identity wizard --cwd . --answers ddc_ddcolor_lab.json \
    --follow-config --profile ddc_out/ddcolor_lab/profile.json \
    --certificate ddc_out/ddcolor_lab/certificate.json -- python basicsr/train.py \
    -opt options/train/train_ddcolor.yml
```

The answers of the study: [answers.wizard.json](loaders/ddcolor_lab/answers.wizard.json).


Adapter: 166 lines.


## basicsr_reds

**BasicSR** · Video super-resolution · Study 3 · [XPixelGroup/BasicSR](https://github.com/XPixelGroup/BasicSR) at commit `8d56e3a045f9` · its folder: [loaders/basicsr_reds](loaders/basicsr_reds/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_basicsr_reds.py:BasicSRRedsAdapter \
    --adapter-args '{"basicsr_root": "/path/to/BasicSR"}' --out ddc_out/basicsr_reds
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/BasicSR
python -m treatment_identity wizard --cwd . --answers ddc_basicsr_reds.json \
    --follow-config --profile ddc_out/basicsr_reds/profile.json \
    --certificate ddc_out/basicsr_reds/certificate.json -- python basicsr/train.py \
    -opt options/train/BasicVSR/train_BasicVSR_REDS.yml
```

The answers of the study: [answers.wizard.json](loaders/basicsr_reds/answers.wizard.json).


Adapter: 93 lines.


## diffueraser

**DiffuEraser** · Video inpainting · Study 3 · [lixiaowen-xw/DiffuEraser](https://github.com/lixiaowen-xw/DiffuEraser) at commit `8e6f279ac753` · its folder: [loaders/diffueraser](loaders/diffueraser/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_diffueraser.py:DiffuEraserAdapter \
    --adapter-args '{"root": "/path/to/DiffuEraser"}' --out ddc_out/diffueraser
```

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

The answers of the study: [answers.wizard.json](loaders/diffueraser/answers.wizard.json).


Adapter: 103 lines.


## e2fgvi

**E2FGVI** · Video inpainting · Study 3 · [MCG-NKU/E2FGVI](https://github.com/MCG-NKU/E2FGVI) at commit `709cbe319edc` · its folder: [loaders/e2fgvi](loaders/e2fgvi/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_e2fgvi.py:E2fgviAdapter \
    --adapter-args '{"root": "/path/to/E2FGVI"}' --out ddc_out/e2fgvi
```

**Through its training command (wizard).** In the folder the project trains from, environment: `open-mmlab`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/E2FGVI
python -m treatment_identity wizard --cwd . --answers ddc_e2fgvi.json --follow-config \
    --profile ddc_out/e2fgvi/profile.json --certificate ddc_out/e2fgvi/certificate.json \
    -- python train.py -c configs/train_e2fgvi.json
```

The answers of the study: [answers.wizard.json](loaders/e2fgvi/answers.wizard.json).


Adapter: 109 lines.


## gfpgan

**GFPGAN** · Face restoration · Study 3, 4 · [TencentARC/GFPGAN](https://github.com/TencentARC/GFPGAN) at commit `7552a7791caa` · its folder: [loaders/gfpgan](loaders/gfpgan/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' --out ddc_out/gfpgan
```

With its contract ([contract.yml](loaders/gfpgan/contract.yml)):

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_gfpgan.py:GfpganAdapter \
    --adapter-args '{"root": "/path/to/GFPGAN"}' \
    --contract studies/loaders/gfpgan/contract.yml --out ddc_out/gfpgan
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/GFPGAN
python -m treatment_identity wizard --cwd . --answers ddc_gfpgan.json \
    --contract /path/to/treatment-identity/studies/loaders/gfpgan/contract.yml \
    --follow-config --profile ddc_out/gfpgan/profile.json \
    --certificate ddc_out/gfpgan/certificate.json -- python gfpgan/train.py \
    -opt options/train_gfpgan_v1.yml
```

The answers of the study: [answers.wizard.json](loaders/gfpgan/answers.wizard.json).


Adapter: 143 lines.


## lama

**LaMa** · Image inpainting · Study 3, 4 · [advimman/lama](https://github.com/advimman/lama) at commit `786f5936b27f` · its folder: [loaders/lama](loaders/lama/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_lama.py:LamaAdapter \
    --adapter-args '{"root": "/path/to/lama"}' --out ddc_out/lama
```

With its contract ([contract.yml](loaders/lama/contract.yml)):

```bash
python -m treatment_identity check \
    --adapter studies/adapters/adapters_lama.py:LamaAdapter \
    --adapter-args '{"root": "/path/to/lama"}' \
    --contract studies/loaders/lama/contract.yml --out ddc_out/lama
```

**Through its training command (wizard).** In the folder the project trains from, environment: `open-mmlab`, plus packages that environment lacked (see `studies/wizard/run_trials.sh`):

```bash
cd /path/to/lama
TORCH_HOME=/path/to/lama python -m treatment_identity wizard --cwd . --answers ddc_lama.json \
    --contract /path/to/treatment-identity/studies/loaders/lama/contract.yml \
    --follow-config --profile ddc_out/lama/profile.json \
    --certificate ddc_out/lama/certificate.json -- python bin/train.py \
    -cn lama-fourier-celeba location=celeba_example \
    location.data_root_dir=/path/to/lama/celeba-hq-dataset/ \
    location.out_root_dir=/path/to/lama/experiments/ \
    location.tb_dir=/path/to/lama/tb_logs/ location.pretrained_models=/path/to/lama/ \
    trainer.kwargs.gpus=0 trainer.kwargs.accelerator=null \
    trainer.kwargs.num_sanity_val_steps=0
```

The answers of the study: [answers.wizard.json](loaders/lama/answers.wizard.json).


Adapter: 129 lines.


## propainter

**ProPainter** · Video inpainting · Study 3 · [sczhou/ProPainter](https://github.com/sczhou/ProPainter) at commit `e870e79321c3` · its folder: [loaders/propainter](loaders/propainter/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_propainter.py:ProPainterAdapter \
    --adapter-args '{"root": "/path/to/ProPainter"}' --out ddc_out/propainter
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/ProPainter
python -m treatment_identity wizard --cwd . --answers ddc_propainter.json \
    --follow-config --profile ddc_out/propainter/profile.json \
    --certificate ddc_out/propainter/certificate.json -- python train.py \
    -c configs/train_propainter.json
```

The answers of the study: [answers.wizard.json](loaders/propainter/answers.wizard.json).


Adapter: 79 lines.


## vrt

**VRT** · Video super-resolution (KAIR's loader) · Study 3 · [JingyunLiang/VRT](https://github.com/JingyunLiang/VRT) at commit `ed9498a9de21` · its folder: [loaders/vrt](loaders/vrt/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile \
    --adapter studies/adapters/adapters_vrt.py:VrtTrainAdapter \
    --adapter-args '{"kair_root": "/path/to/KAIR"}' --out ddc_out/vrt
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_vrt.json --follow-config \
    --profile ddc_out/vrt/profile.json --certificate ddc_out/vrt/certificate.json \
    -- python main_train_vrt.py \
    --opt options/vrt/001_train_vrt_videosr_bi_reds_6frames.json
```

The answers of the study: [answers.wizard.json](loaders/vrt/answers.wizard.json).


Adapter: 122 lines.


## rtn

**RTN** · Old-film restoration · Study 4 · [raywzy/Bringing-Old-Films-Back-to-Life](https://github.com/raywzy/Bringing-Old-Films-Back-to-Life) at commit `54df59417c9c` · its folder: [loaders/rtn](loaders/rtn/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RTN", "repo": "/path/to/Bringing-Old-Films-Back-to-Life", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/rtn
```

With its contract ([contract.yml](loaders/rtn/contract.yml)):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RTN", "repo": "/path/to/Bringing-Old-Films-Back-to-Life", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/rtn/contract.yml --out ddc_out/rtn
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Bringing-Old-Films-Back-to-Life
python -m treatment_identity wizard --cwd . --answers ddc_rtn.json \
    --contract /path/to/treatment-identity/studies/loaders/rtn/contract.yml \
    --follow-config --profile ddc_out/rtn/profile.json \
    --certificate ddc_out/rtn/certificate.json -- python VP_code/main_gan.py \
    --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 \
    --discriminator_name discriminator_v2 --which_gan hinge
```

The answers of the study: [answers.wizard.json](loaders/rtn/answers.wizard.json).



## rrtn

**RRTN** · Old-film restoration · Study 4 · [mountln/RRTN-old-film-restoration](https://github.com/mountln/RRTN-old-film-restoration) at commit `832495f24555` · its folder: [loaders/rrtn](loaders/rrtn/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RRTN", "repo": "/path/to/RRTN-old-film-restoration", "channels": 1, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/rrtn
```

With its contract ([contract.yml](loaders/rrtn/contract.yml)):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "RRTN", "repo": "/path/to/RRTN-old-film-restoration", "channels": 1, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/rrtn/contract.yml --out ddc_out/rrtn
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/RRTN-old-film-restoration
python -m treatment_identity wizard --cwd . --answers ddc_rrtn.json \
    --contract /path/to/treatment-identity/studies/loaders/rrtn/contract.yml \
    --follow-config --profile ddc_out/rrtn/profile.json \
    --certificate ddc_out/rrtn/certificate.json -- python VP_code/main_gan.py \
    --name rrtn --num_recursion 1 --epoch 30 --gpus 1
```

The answers of the study: [answers.wizard.json](loaders/rrtn/answers.wizard.json).



## mambaofr

**MambaOFR** · Old-film restoration · Study 4 · [MaoAYD/MambaOFR](https://github.com/MaoAYD/MambaOFR) at commit `0a53f6dc9379` · its folder: [loaders/mambaofr](loaders/mambaofr/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MambaOFR", "repo": "/path/to/MambaOFR", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/mambaofr
```

With its contract ([contract.yml](loaders/mambaofr/contract.yml)):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MambaOFR", "repo": "/path/to/MambaOFR", "channels": 3, "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/mambaofr/contract.yml --out ddc_out/mambaofr
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MambaOFR
python -m treatment_identity wizard --cwd . --answers ddc_mambaofr.json \
    --contract /path/to/treatment-identity/studies/loaders/mambaofr/contract.yml \
    --follow-config --profile ddc_out/mambaofr/profile.json \
    --certificate ddc_out/mambaofr/certificate.json -- python VP_code/main_gan.py \
    --name RNN_Swin_4 --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 \
    --discriminator_name discriminator_v2 --which_gan hinge
```

The answers of the study: [answers.wizard.json](loaders/mambaofr/answers.wizard.json).



## mgfrofr

**MgfrOFR** · Old-film restoration · Study 4 · [wscffaa/MgfrOFR](https://github.com/wscffaa/MgfrOFR) at commit `0302b90142d6` · its folder: [loaders/mgfrofr](loaders/mgfrofr/README.md)

**Through its adapter.** From the root of a clone of this repository:

```bash
python -m treatment_identity profile --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --out ddc_out/mgfrofr
```

With its contract ([contract.yml](loaders/mgfrofr/contract.yml)):

```bash
python -m treatment_identity check --adapter studies/old_film/vp_code.py:VPCodeAdapter \
    --adapter-args '{"name": "MgfrOFR", "repo": "/path/to/MgfrOFR", "channels": 3, "dataset_module": "basicofr.data.rtn_dataset", "degradation_module": "basicofr.data.degradations.core", "degradation_path": "basicofr/data/degradations/core.py", "texture_bank": "/path/to/MambaOFR/noise_data"}' \
    --contract studies/loaders/mgfrofr/contract.yml --out ddc_out/mgfrofr
```

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MgfrOFR
python -m treatment_identity wizard --cwd . --answers ddc_mgfrofr.json \
    --contract /path/to/treatment-identity/studies/loaders/mgfrofr/contract.yml \
    --follow-config --profile ddc_out/mgfrofr/profile.json \
    --certificate ddc_out/mgfrofr/certificate.json -- python train.py \
    -opt options/train/mgfrofr_a3_full.yml
```

The answers of the study: [answers.wizard.json](loaders/mgfrofr/answers.wizard.json).
 Its training command does not run at the audited commit (its README names scripts/train.py, which is absent, and train.py imports basicofr.archs, which the repository does not contain), so it was not connected through the wizard.



## nafnet

**NAFNet** · Image restoration · Study 5 (held out) · [megvii-research/NAFNet](https://github.com/megvii-research/NAFNet) at commit `2b4af71ebe09` · its folder: [loaders/nafnet](loaders/nafnet/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/NAFNet
python -m treatment_identity wizard --cwd . --answers ddc_nafnet.json --follow-config \
    --profile ddc_out/nafnet/profile.json --certificate ddc_out/nafnet/certificate.json \
    -- python basicsr/train.py -opt options/train/REDS/NAFNet-width64.yml
```

The answers of the study: [answers.wizard.json](loaders/nafnet/answers.wizard.json).



## realesrgan

**Real-ESRGAN** · Blind super-resolution · Study 5 (held out) · [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) at commit `a4abfb2979a7` · its folder: [loaders/realesrgan](loaders/realesrgan/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Real-ESRGAN
python -m treatment_identity wizard --cwd . --answers ddc_realesrgan.json \
    --follow-config --profile ddc_out/realesrgan/profile.json \
    --certificate ddc_out/realesrgan/certificate.json -- python realesrgan/train.py \
    -opt options/train_realesrnet_x4plus.yml
```

The answers of the study: [answers.wizard.json](loaders/realesrgan/answers.wizard.json).



## codeformer

**CodeFormer** · Face restoration · Study 5 (held out) · [sczhou/CodeFormer](https://github.com/sczhou/CodeFormer) at commit `b33cc7d639d6` · its folder: [loaders/codeformer](loaders/codeformer/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/CodeFormer
python -m treatment_identity wizard --cwd . --answers ddc_codeformer.json \
    --follow-config --profile ddc_out/codeformer/profile.json \
    --certificate ddc_out/codeformer/certificate.json -- python basicsr/train.py \
    -opt options/VQGAN_512_ds32_nearest_stage1.yml
```

The answers of the study: [answers.wizard.json](loaders/codeformer/answers.wizard.json).



## retinexformer

**Retinexformer** · Low-light enhancement · Study 5 (held out) · [caiyuanhao1998/Retinexformer](https://github.com/caiyuanhao1998/Retinexformer) at commit `1e9a0efce4b3` · its folder: [loaders/retinexformer](loaders/retinexformer/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/Retinexformer
python -m treatment_identity wizard --cwd . --answers ddc_retinexformer.json \
    --follow-config --profile ddc_out/retinexformer/profile.json \
    --certificate ddc_out/retinexformer/certificate.json -- python basicsr/train.py \
    --opt Options/RetinexFormer_LOL_v1.yml
```

The answers of the study: [answers.wizard.json](loaders/retinexformer/answers.wizard.json).



## hat

**HAT** · Image super-resolution · Study 5 (held out) · [XPixelGroup/HAT](https://github.com/XPixelGroup/HAT) at commit `1638a9a82258` · its folder: [loaders/hat](loaders/hat/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/HAT
python -m treatment_identity wizard --cwd . --answers ddc_hat.json --follow-config \
    --profile ddc_out/hat/profile.json --certificate ddc_out/hat/certificate.json \
    -- python hat/train.py -opt options/train/train_HAT_SRx2_from_scratch.yml
```

The answers of the study: [answers.wizard.json](loaders/hat/answers.wizard.json).



## edsr

**EDSR** · Image super-resolution · Study 5 (held out) · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at commit `8dba5581a750` · its folder: [loaders/edsr](loaders/edsr/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/EDSR-PyTorch/src
python -m treatment_identity wizard --cwd . --answers ddc_edsr.json --follow-config \
    --profile ddc_out/edsr/profile.json --certificate ddc_out/edsr/certificate.json \
    -- python main.py --model EDSR --scale 2 --patch_size 96 --save edsr_baseline_x2 \
    --reset --dir_data ../dataset
```

The answers of the study: [answers.wizard.json](loaders/edsr/answers.wizard.json).



## edsr_img

**EDSR** · Image super-resolution, images read on demand · Study 5 (held out) · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at commit `8dba5581a750` · its folder: [loaders/edsr_img](loaders/edsr_img/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/EDSR-PyTorch/src
python -m treatment_identity wizard --cwd . --answers ddc_edsr_img.json --follow-config \
    --profile ddc_out/edsr_img/profile.json \
    --certificate ddc_out/edsr_img/certificate.json -- python main.py --model EDSR \
    --scale 2 --patch_size 96 --save edsr_baseline_x2 --reset --dir_data ../dataset \
    --ext img
```

The answers of the study: [answers.wizard.json](loaders/edsr_img/answers.wizard.json).



## mimounet

**MIMO-UNet** · Deblurring · Study 5 (held out) · [chosj95/MIMO-UNet](https://github.com/chosj95/MIMO-UNet) at commit `5c580135ed1c` · its folder: [loaders/mimounet](loaders/mimounet/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/MIMO-UNet
python -m treatment_identity wizard --cwd . --answers ddc_mimounet.json --follow-config \
    --profile ddc_out/mimounet/profile.json \
    --certificate ddc_out/mimounet/certificate.json -- python main.py \
    --model_name MIMO-UNet --mode train --data_dir dataset/GOPRO
```

The answers of the study: [answers.wizard.json](loaders/mimounet/answers.wizard.json).



## srcnn

**SRCNN** · Image super-resolution · Study 5 (held out) · [yjn870/SRCNN-pytorch](https://github.com/yjn870/SRCNN-pytorch) at commit `064dbaac0985` · its folder: [loaders/srcnn](loaders/srcnn/README.md)

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/SRCNN-pytorch
python -m treatment_identity wizard --cwd . --answers ddc_srcnn.json --follow-config \
    --profile ddc_out/srcnn/profile.json --certificate ddc_out/srcnn/certificate.json \
    -- python train.py --train-file data/91-image_x3.h5 --eval-file data/Set5_x3.h5 \
    --outputs-dir outputs --scale 3 --lr 1e-4 --batch-size 16 --num-epochs 400 \
    --num-workers 8 --seed 123
```

The answers of the study: [answers.wizard.json](loaders/srcnn/answers.wizard.json).
 Its training data are one HDF5 file, for which the wizard has no stand-in: no profile.


