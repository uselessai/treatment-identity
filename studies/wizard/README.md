# The wizard on every project of the article: every call

For each project: the call, what the wizard asked and how it was answered, what it printed at the end, and the files it wrote. These are the runs of Study 5, with DDC 1.14.0: the twenty-one loaders used while the wizard was developed, then the eight held out from its development. Each project's folder, `studies/loaders/<loader>/`, holds the same and the rest of its results. Written by `studies/make_reports.py`.

## How the questions are answered

Run in a terminal, the wizard asks each question with its proposal in brackets. **Enter** accepts the proposal; otherwise type the answer (a number, a word, or JSON). Every answer is saved in the `--answers` file, so the next run asks nothing:

```
Which folders hold the training data, and which stream does each hold ("gt" for the target, "lq" for a stored input)? Found in the configuration: [...] [{"/path/to/data/train/target": "gt", "/path/to/data/train/input": "lq"}]: ⏎
```

With no terminal (a script, a CI job) it stops at the first question it cannot answer alone and prints it, with its proposal; add the answer to the `--answers` file under its key and run again:

```
QUESTION [min_frame_size]: The smallest picture side the loader accepts (the patch it crops), in target pixels
  add it to ddc_mprnet.json and run again
```

That is how Study 5 ran them: `studies/wizard/trial.py` accepted every proposal and gave the person's answers (`person.wizard.json`) only when the wizard asked. Paths of the study machine are written `/path/to/...`, and files of this repository at their present place.

## All the calls

Every project of the article, one after the other, as Study 5 ran it. Run each in the project's environment, with DDC installed in it, after cloning the project at the commit given below (`/path/to/` is where you cloned it). `--out ddc_out/<project>` receives everything DDC writes: `profile.json`, `certificate.json`, their reports (`.md`, `.checks.csv`) and what DDC did, step by step (`.trace.md`). `--answers` keeps your answers, so that the next run asks nothing. Projects that need an environment variable or extra packages say so in their section.

```bash
# kair_video (KAIR) · certificate: ✅ PASS
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_video.json \
    --out ddc_out/kair_video --follow-config -- python main_train_vrt.py \
    --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json

# kair_blindsr (KAIR) · certificate: ❌ FAIL
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_blindsr.json \
    --out ddc_out/kair_blindsr \
    --contract /path/to/treatment-identity/studies/loaders/kair_blindsr/contract.yml \
    --follow-config -- python main_train_psnr.py --opt options/train_bsrgan_x4_psnr.json

# uformer (Uformer) · certificate: ✅ PASS
cd /path/to/Uformer
python -m treatment_identity wizard --cwd . --answers ddc_uformer.json \
    --out ddc_out/uformer --follow-config -- python train/train_denoise.py \
    --arch Uformer_B --batch_size 32 --train_ps 128 \
    --train_dir ../datasets/denoising/sidd/train \
    --val_dir ../datasets/denoising/sidd/val

# mprnet (MPRNet) · certificate: ✅ PASS
cd /path/to/MPRNet/Denoising
python -m treatment_identity wizard --cwd . --answers ddc_mprnet.json \
    --out ddc_out/mprnet --follow-config -- python train.py

# zerodce (Zero-DCE) · certificate: ➖ INCONCLUSIVE
cd /path/to/Zero-DCE/Zero-DCE_code
python -m treatment_identity wizard --cwd . --answers ddc_zerodce.json \
    --out ddc_out/zerodce --follow-config -- python lowlight_train.py \
    --lowlight_images_path data/train_data/

# mmagic (MMagic) · certificate: ✅ PASS
cd /path/to/mmagic
python -m treatment_identity wizard --cwd . --answers ddc_mmagic.json \
    --out ddc_out/mmagic --follow-config -- python tools/train.py \
    configs/basicvsr/basicvsr_2xb4_reds4.py

# pix2pix_colorization (pix2pix) · certificate: ➖ INCONCLUSIVE
cd /path/to/pytorch-CycleGAN-and-pix2pix
python -m treatment_identity wizard --cwd . --answers ddc_pix2pix_colorization.json \
    --out ddc_out/pix2pix_colorization --follow-config -- python train.py \
    --dataroot ./datasets/colorization --name color_pix2pix --model colorization

# restormer (Restormer) · certificate: ✅ PASS
cd /path/to/Restormer
python -m treatment_identity wizard --cwd . --answers ddc_restormer.json \
    --out ddc_out/restormer --follow-config -- python basicsr/train.py \
    -opt Deraining/Options/Deraining_Restormer.yml

# ddcolor_lab (DDColor) · certificate: ❌ FAIL
cd /path/to/DDColor
python -m treatment_identity wizard --cwd . --answers ddc_ddcolor_lab.json \
    --out ddc_out/ddcolor_lab --follow-config -- python basicsr/train.py \
    -opt options/train/train_ddcolor.yml

# basicsr_reds (BasicSR) · certificate: ✅ PASS
cd /path/to/BasicSR
python -m treatment_identity wizard --cwd . --answers ddc_basicsr_reds.json \
    --out ddc_out/basicsr_reds --follow-config -- python basicsr/train.py \
    -opt options/train/BasicVSR/train_BasicVSR_REDS.yml

# diffueraser (DiffuEraser) · certificate: ✅ PASS
cd /path/to/DiffuEraser
python -m treatment_identity wizard --cwd . --answers ddc_diffueraser.json \
    --out ddc_out/diffueraser --follow-config -- python train_DiffuEraser_stage1.py \
    --base_model_name_or_path=../weights/stable-diffusion-v1-5 \
    --brushnet_model_name_or_path=../weights/diffuEraser/brushnet \
    --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train \
    "--csv_file=['data/train/dataset1/metadata.csv']" --resolution=512 --nframes=10 \
    --mixed_precision=no --train_batch_size=1 --dataloader_num_workers=2 \
    --learning_rate=1e-05 --resume_from_checkpoint=latest --validation_steps=2000 \
    --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1

# e2fgvi (E2FGVI) · certificate: ➖ INCONCLUSIVE
cd /path/to/E2FGVI
python -m treatment_identity wizard --cwd . --answers ddc_e2fgvi.json \
    --out ddc_out/e2fgvi --follow-config -- python train.py -c configs/train_e2fgvi.json

# gfpgan (GFPGAN) · certificate: ❌ FAIL
cd /path/to/GFPGAN
python -m treatment_identity wizard --cwd . --answers ddc_gfpgan.json \
    --out ddc_out/gfpgan \
    --contract /path/to/treatment-identity/studies/loaders/gfpgan/contract.yml \
    --follow-config -- python gfpgan/train.py -opt options/train_gfpgan_v1.yml

# lama (LaMa) · certificate: ❌ FAIL
cd /path/to/lama
TORCH_HOME=/path/to/lama python -m treatment_identity wizard --cwd . --answers ddc_lama.json --out ddc_out/lama \
    --contract /path/to/treatment-identity/studies/loaders/lama/contract.yml \
    --follow-config -- python bin/train.py -cn lama-fourier-celeba \
    location=celeba_example location.data_root_dir=/path/to/lama/celeba-hq-dataset/ \
    location.out_root_dir=/path/to/lama/experiments/ \
    location.tb_dir=/path/to/lama/tb_logs/ location.pretrained_models=/path/to/lama/ \
    trainer.kwargs.gpus=0 trainer.kwargs.accelerator=null \
    trainer.kwargs.num_sanity_val_steps=0

# propainter (ProPainter) · certificate: ➖ INCONCLUSIVE
cd /path/to/ProPainter
python -m treatment_identity wizard --cwd . --answers ddc_propainter.json \
    --out ddc_out/propainter --follow-config -- python train.py \
    -c configs/train_propainter.json

# vrt (VRT) · certificate: ✅ PASS
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_vrt.json --out ddc_out/vrt \
    --follow-config -- python main_train_vrt.py \
    --opt options/vrt/001_train_vrt_videosr_bi_reds_6frames.json

# rtn (RTN) · certificate: ❌ FAIL
cd /path/to/Bringing-Old-Films-Back-to-Life
python -m treatment_identity wizard --cwd . --answers ddc_rtn.json --out ddc_out/rtn \
    --contract /path/to/treatment-identity/studies/loaders/rtn/contract.yml \
    --follow-config -- python VP_code/main_gan.py --name RNN_Swin_4 \
    --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 \
    --discriminator_name discriminator_v2 --which_gan hinge

# rrtn (RRTN) · certificate: ❌ FAIL
cd /path/to/RRTN-old-film-restoration
python -m treatment_identity wizard --cwd . --answers ddc_rrtn.json --out ddc_out/rrtn \
    --contract /path/to/treatment-identity/studies/loaders/rrtn/contract.yml \
    --follow-config -- python VP_code/main_gan.py --name rrtn --num_recursion 1 \
    --epoch 30 --gpus 1

# mambaofr (MambaOFR) · certificate: ❌ FAIL
cd /path/to/MambaOFR
python -m treatment_identity wizard --cwd . --answers ddc_mambaofr.json \
    --out ddc_out/mambaofr \
    --contract /path/to/treatment-identity/studies/loaders/mambaofr/contract.yml \
    --follow-config -- python VP_code/main_gan.py --name RNN_Swin_4 \
    --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 \
    --discriminator_name discriminator_v2 --which_gan hinge

# mgfrofr (MgfrOFR) · certificate: stopped: error
cd /path/to/MgfrOFR
python -m treatment_identity wizard --cwd . --answers ddc_mgfrofr.json \
    --out ddc_out/mgfrofr \
    --contract /path/to/treatment-identity/studies/loaders/mgfrofr/contract.yml \
    --follow-config -- python train.py -opt options/train/mgfrofr_a3_full.yml

# nafnet (NAFNet) · held out · certificate: ✅ PASS
cd /path/to/NAFNet
python -m treatment_identity wizard --cwd . --answers ddc_nafnet.json \
    --out ddc_out/nafnet --follow-config -- python basicsr/train.py \
    -opt options/train/REDS/NAFNet-width64.yml

# realesrgan (Real-ESRGAN) · held out · certificate: ❌ FAIL
cd /path/to/Real-ESRGAN
python -m treatment_identity wizard --cwd . --answers ddc_realesrgan.json \
    --out ddc_out/realesrgan --follow-config -- python realesrgan/train.py \
    -opt options/train_realesrnet_x4plus.yml

# codeformer (CodeFormer) · held out · certificate: ❌ FAIL
cd /path/to/CodeFormer
python -m treatment_identity wizard --cwd . --answers ddc_codeformer.json \
    --out ddc_out/codeformer --follow-config -- python basicsr/train.py \
    -opt options/VQGAN_512_ds32_nearest_stage1.yml

# retinexformer (Retinexformer) · held out · certificate: ✅ PASS
cd /path/to/Retinexformer
python -m treatment_identity wizard --cwd . --answers ddc_retinexformer.json \
    --out ddc_out/retinexformer --follow-config -- python basicsr/train.py \
    --opt Options/RetinexFormer_LOL_v1.yml

# hat (HAT) · held out · certificate: ✅ PASS
cd /path/to/HAT
python -m treatment_identity wizard --cwd . --answers ddc_hat.json --out ddc_out/hat \
    --follow-config -- python hat/train.py \
    -opt options/train/train_HAT_SRx2_from_scratch.yml

# edsr (EDSR) · held out · certificate: ❌ FAIL
cd /path/to/EDSR-PyTorch/src
python -m treatment_identity wizard --cwd . --answers ddc_edsr.json --out ddc_out/edsr \
    --follow-config -- python main.py --model EDSR --scale 2 --patch_size 96 \
    --save edsr_baseline_x2 --reset --dir_data ../dataset

# edsr_img (EDSR) · held out · certificate: ⏭️ PARTIAL
cd /path/to/EDSR-PyTorch/src
python -m treatment_identity wizard --cwd . --answers ddc_edsr_img.json \
    --out ddc_out/edsr_img --follow-config -- python main.py --model EDSR --scale 2 \
    --patch_size 96 --save edsr_baseline_x2 --reset --dir_data ../dataset --ext img

# mimounet (MIMO-UNet) · held out · certificate: ➖ INCONCLUSIVE
cd /path/to/MIMO-UNet
python -m treatment_identity wizard --cwd . --answers ddc_mimounet.json \
    --out ddc_out/mimounet --follow-config -- python main.py --model_name MIMO-UNet \
    --mode train --data_dir dataset/GOPRO

# srcnn (SRCNN) · held out · certificate: stopped: error
cd /path/to/SRCNN-pytorch
python -m treatment_identity wizard --cwd . --answers ddc_srcnn.json --out ddc_out/srcnn \
    --follow-config -- python train.py --train-file data/91-image_x3.h5 \
    --eval-file data/Set5_x3.h5 --outputs-dir outputs --scale 3 --lr 1e-4 \
    --batch-size 16 --num-epochs 400 --num-workers 8 --seed 123

# dart (dart) · certificate: ✅ PASS
cd /path/to/zDART/repo
python -m treatment_identity wizard --cwd . --answers ddc_dart.json --out ddc_out/dart \
    --follow-config -- python scripts/train.py +trainer.num_sanity_val_steps=0 '~logger'
```

## The projects

Questions answered with Enter accepted the wizard's proposal; the others the person typed, about the loader or about the layout of data absent from the study machine (the two counts of the article's Study 5 tables, `data_1.14.0/W_wizard.csv` and `W_heldout.csv`).

| Project | Set | Written before the run | Questions | Enter | Typed: loader | Typed: absent data | Certificate |
|---|---|---|---|---|---|---|---|
| [kair_video](#kair_video) | development | 0 | 5 | 5 | 0 | 0 | ✅ PASS |
| [kair_blindsr](#kair_blindsr) | development | 0 | 2 | 0 | 1 | 1 | ❌ FAIL |
| [uformer](#uformer) | development | 1 | 4 | 0 | 2 | 2 | ✅ PASS |
| [mprnet](#mprnet) | development | 1 | 4 | 0 | 2 | 2 | ✅ PASS |
| [zerodce](#zerodce) | development | 0 | 5 | 0 | 4 | 1 | ➖ INCONCLUSIVE |
| [mmagic](#mmagic) | development | 1 | 3 | 0 | 1 | 2 | ✅ PASS |
| [pix2pix_colorization](#pix2pix_colorization) | development | 1 | 5 | 0 | 4 | 1 | ➖ INCONCLUSIVE |
| [restormer](#restormer) | development | 1 | 2 | 0 | 0 | 2 | ✅ PASS |
| [ddcolor_lab](#ddcolor_lab) | development | 1 | 1 | 1 | 0 | 0 | ❌ FAIL |
| [basicsr_reds](#basicsr_reds) | development | 0 | 2 | 2 | 0 | 0 | ✅ PASS |
| [diffueraser](#diffueraser) | development | 0 | 2 | 2 | 0 | 0 | ✅ PASS |
| [e2fgvi](#e2fgvi) | development | 2 | 4 | 0 | 3 | 1 | ➖ INCONCLUSIVE |
| [gfpgan](#gfpgan) | development | 2 | 1 | 0 | 0 | 1 | ❌ FAIL |
| [lama](#lama) | development | 0 | 1 | 1 | 0 | 0 | ❌ FAIL |
| [propainter](#propainter) | development | 2 | 4 | 1 | 3 | 0 | ➖ INCONCLUSIVE |
| [vrt](#vrt) | development | 0 | 5 | 5 | 0 | 0 | ✅ PASS |
| [rtn](#rtn) | development | 1 | 2 | 2 | 0 | 0 | ❌ FAIL |
| [rrtn](#rrtn) | development | 1 | 2 | 2 | 0 | 0 | ❌ FAIL |
| [mambaofr](#mambaofr) | development | 1 | 2 | 2 | 0 | 0 | ❌ FAIL |
| [mgfrofr](#mgfrofr) | development | 0 | 0 | 0 | 0 | 0 | stopped: error |
| [nafnet](#nafnet) | held out | 1 | 3 | 1 | 0 | 2 | ✅ PASS |
| [realesrgan](#realesrgan) | held out | 1 | 3 | 2 | 1 | 0 | ❌ FAIL |
| [codeformer](#codeformer) | held out | 1 | 3 | 1 | 1 | 1 | ❌ FAIL |
| [retinexformer](#retinexformer) | held out | 1 | 2 | 0 | 0 | 2 | ✅ PASS |
| [hat](#hat) | held out | 1 | 2 | 2 | 0 | 0 | ✅ PASS |
| [edsr](#edsr) | held out | 0 | 5 | 0 | 3 | 2 | ❌ FAIL |
| [edsr_img](#edsr_img) | held out | 0 | 5 | 0 | 3 | 2 | ⏭️ PARTIAL |
| [mimounet](#mimounet) | held out | 0 | 6 | 0 | 4 | 2 | ➖ INCONCLUSIVE |
| [srcnn](#srcnn) | held out | 0 | 3 | 2 | 1 | 0 | stopped: error |
| [dart](#dart) | not in the article | 1 | 2 | 2 | 0 | 0 | ✅ PASS |


## kair_video

KAIR · Video super-resolution · [cszn/KAIR](https://github.com/cszn/KAIR) at `fc1732f4a451` · its folder: [loaders/kair_video/](../loaders/kair_video/README.md)

### The call

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_video.json \
    --out ddc_out/kair_video --follow-config -- python main_train_vrt.py \
    --opt options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json
```

### What had to be answered

The wizard asked 5 question(s): 0 answered by the person typing, 5 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/kair_video/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/kair_video/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | The data are read from LMDB: which configuration values should change to read folders? | `set_lmdb` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/trainsets/REDS/train_sharp_with_val) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 3 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 4 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/trainsets/REDS/train_sharp_with_val.lmdb) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 5 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val.lmdb) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/testsets/REDS4/GT) | `layout` | `{"names": ["000", "001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012", "013", "014", "015", "016", "017", "0…` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/testsets/REDS4/sharp_bicubic) | `layout` | `{"names": ["000", "001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012", "013", "014", "015", "016", "017", "0…` | not asked: the wizard was sure and used what it detected |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `4` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"H"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"L"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/home/laura/KAIR/trainsets/REDS/train_sharp_with_val": "gt", "/home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val": "lq", "/home…` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/kair_video/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/kair_video/results/created.wizard.txt):
  /home/laura/KAIR/options/rvrt/.ddc_wizard_001_train_rvrt_videosr_bi_reds_30frames.json
  /home/laura/KAIR/testsets/REDS4/GT (stand-in files added)
  /home/laura/KAIR/testsets/REDS4/sharp_bicubic (stand-in files added)
  /home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val (stand-in files added)
  /home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val.lmdb (stand-in files added)
  /home/laura/KAIR/trainsets/REDS/train_sharp_with_val (stand-in files added)
  /home/laura/KAIR/trainsets/REDS/train_sharp_with_val.lmdb (stand-in files added)
used without asking (see the answers file): layout:/home/laura/KAIR/testsets/REDS4/GT, layout:/home/laura/KAIR/testsets/REDS4/sharp_bicubic, lq_scale, min_frame_size, target_key, input_key
options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale changed to 2: the delivery follows
options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame changed to 15: the delivery follows
options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size changed to 128: the delivery follows
options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot changed to False: the delivery follows
5 true/false setting(s) in the loader's part of the configuration (data folders: /home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val.lmdb, /home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val, /home/laura/KAIR/trainsets/REDS/train_sharp_with_val.lmdb, /home/laura/KAIR/trainsets/REDS/train_sharp_with_val, /home/laura/KAIR/testsets/REDS4/sharp_bicubic, /home/laura/KAIR/testsets/REDS4/GT)
options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.test_mode switched to True: run failed
options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.random_reverse switched to True: changes the delivery
options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_hflip switched to False: changes the delivery
PASS  scale: declared 4 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale); target [256, 256], input [64, 64]
PASS  input: declared 'stored' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  frames: declared 30 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame); 30 frame(s) per item
PASS  patch: declared 256 (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
PASS  rotation: declared 'allowed' (options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot); 3 of 5 probes rotated
PASS  options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: scale changed to 2: the delivery follows
PASS  options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.num_frame changed to 15: the delivery follows
PASS  options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.gt_size changed to 128: the delivery follows
PASS  options/rvrt/001_train_rvrt_videosr_bi_reds_30frames.json: datasets.train.use_rot changed to False: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (9 PASS); 29.4 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/kair_video/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/kair_video/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/kair_video/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/kair_video/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/kair_video/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/kair_video/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## kair_blindsr

KAIR · Blind image super-resolution · [cszn/KAIR](https://github.com/cszn/KAIR) at `fc1732f4a451` · its folder: [loaders/kair_blindsr/](../loaders/kair_blindsr/README.md)

### The call

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_kair_blindsr.json \
    --out ddc_out/kair_blindsr \
    --contract /path/to/treatment-identity/studies/loaders/kair_blindsr/contract.yml \
    --follow-config -- python main_train_psnr.py --opt options/train_bsrgan_x4_psnr.json
```

### What had to be answered

The wizard asked 2 question(s): 2 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/kair_blindsr/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/kair_blindsr/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/KAIR/trainsets/trainH": "gt"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/KAIR/trainsets/trainH) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `320` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"H"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"L"` | not asked: the wizard was sure and used what it detected |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/kair_blindsr/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/kair_blindsr/results/created.wizard.txt):
  /path/to/KAIR/trainsets/trainH (stand-in files added)
used without asking (see the answers file): min_frame_size, target_key, input_key
options/train_bsrgan_x4_psnr.json: scale changed to 2: the delivery follows
options/train_bsrgan_x4_psnr.json: datasets.train.H_size changed to 240: the run failed: ValueError: img size (240X240) is too small!
2 true/false setting(s) in the loader's part of the configuration (data folders: /home/laura/KAIR/trainsets/trainH)
options/train_bsrgan_x4_psnr.json: datasets.train.use_sharp switched to True: changes nothing in the delivery
PASS  scale: declared 4 (options/train_bsrgan_x4_psnr.json: scale); target [288, 288], input [72, 72]
FAIL  patch: declared 320 (options/train_bsrgan_x4_psnr.json: datasets.train.H_size); stored stream fixture delivered [288, 288]; stored [480, 854] delivered [288, 288]; stored [480, 640] delivered [288, 288]; stored [480, 480] delivered [288, 288]; stored [640, 480] delivered [288, 288]; stored [854, 480] delivered [288, 288]
PASS  options/train_bsrgan_x4_psnr.json: scale changed to 2: the delivery follows
SKIP  options/train_bsrgan_x4_psnr.json: datasets.train.H_size changed to 240: the run failed: ValueError: img size (240X240) is too small!
```


### What it wrote

Certificate: ❌ FAIL (1 FAIL, 2 PASS, 1 SKIP); 13.1 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/kair_blindsr/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/kair_blindsr/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/kair_blindsr/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/kair_blindsr/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/kair_blindsr/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/kair_blindsr/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## uformer

Uformer · Image restoration · [ZhendongWang6/Uformer](https://github.com/ZhendongWang6/Uformer) at `65fc970a8ffc` · its folder: [loaders/uformer/](../loaders/uformer/README.md)

### The call

```bash
cd /path/to/Uformer
python -m treatment_identity wizard --cwd . --answers ddc_uformer.json \
    --out ddc_out/uformer --follow-config -- python train/train_denoise.py \
    --arch Uformer_B --batch_size 32 --train_ps 128 \
    --train_dir ../datasets/denoising/sidd/train \
    --val_dir ../datasets/denoising/sidd/val
```

### What had to be answered

The wizard asked 4 question(s): 4 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/uformer/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/uformer/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys; sys.path.insert(0, '/path/to/envextra')"]` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/datasets/denoising/sidd/train/groundtruth) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/datasets/denoising/sidd/train/input) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 3 | Which entry of a dataset item is the target? | `target_key` | `0` | **typed by the person** |
| 4 | Which entry of a dataset item is the model input? | `input_key` | `1` | **typed by the person** |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/datasets/denoising/sidd/train/groundtruth": "gt", "/path/to/datasets/denoising/sidd/train/input": "lq"}` | not asked: found by the wizard and written to the answers file |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/datasets/denoising/sidd/val) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: found by the wizard and written to the answers file |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `1` | not asked: found by the wizard and written to the answers file |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `128` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/uformer/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/uformer/results/created.wizard.txt):
  /path/to/datasets/denoising/sidd/train/groundtruth (stand-in files added)
  /path/to/datasets/denoising/sidd/train/input (stand-in files added)
  /path/to/datasets/denoising/sidd/val (stand-in files added)
command line: train_ps changed to 64: the delivery follows
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/datasets/denoising/sidd/train/groundtruth, /path/to/datasets/denoising/sidd/train/input, /path/to/datasets/denoising/sidd/val)
PASS  patch: declared 128 (command line: train_ps); all 6 stored sizes delivered as [128, 128]
PASS  command line: train_ps changed to 64: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (2 PASS); 11.1 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/uformer/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/uformer/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/uformer/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/uformer/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/uformer/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/uformer/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## mprnet

MPRNet · Image restoration · [swz30/MPRNet](https://github.com/swz30/MPRNet) at `43feb2aed45f` · its folder: [loaders/mprnet/](../loaders/mprnet/README.md)

### The call

```bash
cd /path/to/MPRNet/Denoising
python -m treatment_identity wizard --cwd . --answers ddc_mprnet.json \
    --out ddc_out/mprnet --follow-config -- python train.py
```

### What had to be answered

The wizard asked 4 question(s): 4 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/mprnet/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/mprnet/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys; sys.path.insert(0, '/path/to/envextra')"]` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MPRNet/Denoising/Datasets/SIDD/train/input) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MPRNet/Denoising/Datasets/SIDD/train/target) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 3 | Which entry of a dataset item is the target? | `target_key` | `0` | **typed by the person** |
| 4 | Which entry of a dataset item is the model input? | `input_key` | `1` | **typed by the person** |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/MPRNet/Denoising/Datasets/SIDD/train/input": "lq", "/path/to/MPRNet/Denoising/Datasets/SIDD/train/target": "gt"}` | not asked: found by the wizard and written to the answers file |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MPRNet/Denoising/Datasets/SIDD/val) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: found by the wizard and written to the answers file |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `1` | not asked: found by the wizard and written to the answers file |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `128` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/mprnet/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/mprnet/results/created.wizard.txt):
  /path/to/MPRNet/Denoising/Datasets/SIDD/train/input (stand-in files added)
  /path/to/MPRNet/Denoising/Datasets/SIDD/train/target (stand-in files added)
  /path/to/MPRNet/Denoising/Datasets/SIDD/val (stand-in files added)
training.yml: TRAINING.TRAIN_PS changed to 64: the delivery follows
1 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/MPRNet/Denoising/Datasets/SIDD/train/target, /path/to/MPRNet/Denoising/Datasets/SIDD/train/input, /path/to/MPRNet/Denoising/Datasets/SIDD/val)
training.yml: TRAINING.RESUME switched to True: run failed
PASS  patch: declared 128 (training.yml: TRAINING.TRAIN_PS); all 6 stored sizes delivered as [128, 128]
PASS  training.yml: TRAINING.TRAIN_PS changed to 64: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (2 PASS); 10.4 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/mprnet/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/mprnet/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/mprnet/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/mprnet/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/mprnet/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/mprnet/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## zerodce

Zero-DCE · Low-light enhancement · [Li-Chongyi/Zero-DCE](https://github.com/Li-Chongyi/Zero-DCE) at `e0f4adc54d0f` · its folder: [loaders/zerodce/](../loaders/zerodce/README.md)

### The call

```bash
cd /path/to/Zero-DCE/Zero-DCE_code
python -m treatment_identity wizard --cwd . --answers ddc_zerodce.json \
    --out ddc_out/zerodce --follow-config -- python lowlight_train.py \
    --lowlight_images_path data/train_data/
```

### What had to be answered

The wizard asked 5 question(s): 5 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/zerodce/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/zerodce/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/Zero-DCE/Zero-DCE_code/data/train_data": "lq"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Zero-DCE/Zero-DCE_code/data/train_data) | `layout` | `{"images": 16, "ext": ".jpg"}` | **typed by the person** |
| 3 | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `0` | **typed by the person** |
| 4 | Which entry of a dataset item is the target? | `target_key` | `null` | **typed by the person** |
| 5 | Which entry of a dataset item is the model input? | `input_key` | `0` | **typed by the person** |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `1` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/zerodce/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/zerodce/results/created.wizard.txt):
  /path/to/Zero-DCE/Zero-DCE_code/data/train_data (stand-in files added)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/Zero-DCE/Zero-DCE_code/data/train_data)
```


### What it wrote

Certificate: ➖ INCONCLUSIVE (); 17.0 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/zerodce/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/zerodce/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/zerodce/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/zerodce/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/zerodce/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/zerodce/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## mmagic

MMagic · Video super-resolution · [open-mmlab/mmagic](https://github.com/open-mmlab/mmagic) at `0a560bba9b79` · its folder: [loaders/mmagic/](../loaders/mmagic/README.md)

### The call

```bash
cd /path/to/mmagic
python -m treatment_identity wizard --cwd . --answers ddc_mmagic.json \
    --out ddc_out/mmagic --follow-config -- python tools/train.py \
    configs/basicvsr/basicvsr_2xb4_reds4.py
```

### What had to be answered

The wizard asked 3 question(s): 3 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/mmagic/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/mmagic/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Files to write in the project before the run | `files` | `{"data/REDS/meta_info_reds4_train.txt": "000 100 (720,1280,3)\n001 100 (720,1280,3)\n"}` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/mmagic/data/REDS/train_sharp": "gt", "/path/to/mmagic/data/REDS/train_sharp_bicubic/X4": "lq"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/mmagic/data/REDS/train_sharp) | `layout` | `{"names": ["000", "001"], "frames": 100, "ext": ".png", "template": "{:08d}"}` | **typed by the person** |
| 3 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/mmagic/data/REDS/train_sharp_bicubic/X4) | `layout` | `{"names": ["000", "001"], "frames": 100, "ext": ".png", "template": "{:08d}"}` | **typed by the person** |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `4` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"data_samples.gt_img"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"inputs"` | not asked: the wizard was sure and used what it detected |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/mmagic/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/mmagic/results/created.wizard.txt):
  /path/to/mmagic/data/REDS/train_sharp (stand-in files added)
  /path/to/mmagic/data/REDS/train_sharp_bicubic/X4 (stand-in files added)
used without asking (see the answers file): lq_scale, min_frame_size, target_key, input_key
configs/basicvsr/basicvsr_2xb4_reds4.py: scale changed to 2: the delivery follows
configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size changed to 128: the delivery follows
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/mmagic/data/REDS/train_sharp_bicubic/X4, /path/to/mmagic/data/REDS/train_sharp)
PASS  scale: declared 4 (configs/basicvsr/basicvsr_2xb4_reds4.py: scale); target [256, 256], input [64, 64]
PASS  patch: declared 256 (configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size); all 6 stored sizes delivered as [256, 256]
PASS  configs/basicvsr/basicvsr_2xb4_reds4.py: scale changed to 2: the delivery follows
PASS  configs/basicvsr/basicvsr_2xb4_reds4.py: gt_patch_size changed to 128: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (4 PASS); 23.4 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/mmagic/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/mmagic/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/mmagic/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/mmagic/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/mmagic/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/mmagic/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## pix2pix_colorization

pix2pix · Colourisation · [junyanz/pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) at `2a7afba2895d` · its folder: [loaders/pix2pix_colorization/](../loaders/pix2pix_colorization/README.md)

### The call

```bash
cd /path/to/pytorch-CycleGAN-and-pix2pix
python -m treatment_identity wizard --cwd . --answers ddc_pix2pix_colorization.json \
    --out ddc_out/pix2pix_colorization --follow-config -- python train.py \
    --dataroot ./datasets/colorization --name color_pix2pix --model colorization
```

### What had to be answered

The wizard asked 5 question(s): 5 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/pix2pix_colorization/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/pix2pix_colorization/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types; sys.modules['wandb'] = types.ModuleType('wandb')", "import sys, types\nfor n in ('dominate', 'dominate.tags'):\n    sy…` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/pytorch-CycleGAN-and-pix2pix/datasets/colorization": "gt"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/pytorch-CycleGAN-and-pix2pix/datasets/colorization) | `layout` | `{"clips": 1, "names": ["train"], "frames": 16, "ext": ".jpg", "template": "{:08d}"}` | **typed by the person** |
| 3 | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | **typed by the person** |
| 4 | Which entry of a dataset item is the target? | `target_key` | `"B"` | **typed by the person** |
| 5 | Which entry of a dataset item is the model input? | `input_key` | `"A"` | **typed by the person** |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/pix2pix_colorization/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/pix2pix_colorization/results/created.wizard.txt):
  /path/to/pytorch-CycleGAN-and-pix2pix/datasets/colorization (stand-in files added)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/pytorch-CycleGAN-and-pix2pix/datasets/colorization)
```


### What it wrote

Certificate: ➖ INCONCLUSIVE (); 16.6 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/pix2pix_colorization/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/pix2pix_colorization/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/pix2pix_colorization/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/pix2pix_colorization/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/pix2pix_colorization/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/pix2pix_colorization/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## restormer

Restormer · Image restoration · [swz30/Restormer](https://github.com/swz30/Restormer) at `68dc6ac472db` · its folder: [loaders/restormer/](../loaders/restormer/README.md)

### The call

```bash
cd /path/to/Restormer
python -m treatment_identity wizard --cwd . --answers ddc_restormer.json \
    --out ddc_out/restormer --follow-config -- python basicsr/train.py \
    -opt Deraining/Options/Deraining_Restormer.yml
```

### What had to be answered

The wizard asked 2 question(s): 2 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/restormer/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/restormer/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types, os; m = types.ModuleType('basicsr'); m.__path__ = [os.path.abspath('basicsr')]; sys.modules['basicsr'] = m", "import s…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Restormer/Deraining/Datasets/train/Rain13K/target) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Restormer/Deraining/Datasets/train/Rain13K/input) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Restormer/Deraining/Datasets/test/Rain100L/target) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Restormer/Deraining/Datasets/test/Rain100L/input) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `1` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `384` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/Restormer/Deraining/Datasets/train/Rain13K/target": "gt", "/path/to/Restormer/Deraining/Datasets/train/Rain13K/input": "lq"}` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/restormer/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/restormer/results/created.wizard.txt):
  /path/to/Restormer/Deraining/Datasets/test/Rain100L/input (stand-in files added)
  /path/to/Restormer/Deraining/Datasets/test/Rain100L/target (stand-in files added)
  /path/to/Restormer/Deraining/Datasets/train/Rain13K/input (stand-in files added)
  /path/to/Restormer/Deraining/Datasets/train/Rain13K/target (stand-in files added)
  /path/to/Restormer/experiments/Deraining_Restormer_archived_20261103_143945
  /path/to/Restormer/tb_logger/Deraining_Restormer_archived_20261103_143945
used without asking (see the answers file): layout:/path/to/Restormer/Deraining/Datasets/test/Rain100L/target, layout:/path/to/Restormer/Deraining/Datasets/test/Rain100L/input, lq_scale, min_frame_size, target_key, input_key
Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size changed to 192: the delivery follows
2 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/Restormer/Deraining/Datasets/test/Rain100L/target, /path/to/Restormer/Deraining/Datasets/train/Rain13K/target, /path/to/Restormer/Deraining/Datasets/test/Rain100L/input, /path/to/Restormer/Deraining/Datasets/train/Rain13K/input)
Deraining/Options/Deraining_Restormer.yml: datasets.train.geometric_augs switched to False: changes the delivery
PASS  scale: declared 1 (Deraining/Options/Deraining_Restormer.yml: scale); target [384, 384], input [384, 384]
PASS  input: declared 'stored' (Deraining/Options/Deraining_Restormer.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  patch: declared 384 (Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size); all 6 stored sizes delivered as [384, 384]
PASS  Deraining/Options/Deraining_Restormer.yml: datasets.train.gt_size changed to 192: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (4 PASS); 11.0 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/restormer/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/restormer/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/restormer/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/restormer/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/restormer/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/restormer/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## ddcolor_lab

DDColor · Colourisation · [piddnad/DDColor](https://github.com/piddnad/DDColor) at `2adb63f2656a` · its folder: [loaders/ddcolor_lab/](../loaders/ddcolor_lab/README.md)

### The call

```bash
cd /path/to/DDColor
python -m treatment_identity wizard --cwd . --answers ddc_ddcolor_lab.json \
    --out ddc_out/ddcolor_lab --follow-config -- python basicsr/train.py \
    -opt options/train/train_ddcolor.yml
```

### What had to be answered

The wizard asked 1 question(s): 0 answered by the person typing, 1 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/ddcolor_lab/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/ddcolor_lab/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import numpy as np; np.int = int", "import sys, types; v = types.ModuleType('basicsr.version'); v.__version__ = v.__gitsha__ = 'unknown';…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/DDColor/.ddc_wizard_imagenet) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/ddcolor_lab/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/ddcolor_lab/results/created.wizard.txt):
  /path/to/DDColor/.ddc_wizard_imagenet (stand-in files added)
  /path/to/DDColor/experiments/train_ddcolor_l_archived_20261103_144153
  /path/to/DDColor/tb_logger/train_ddcolor_l_archived_20261103_144153
used without asking (see the answers file): min_frame_size, target_key, input_key
options/train/train_ddcolor.yml: datasets.train.gt_size changed to 128: the delivery follows
options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 probes rotated')
5 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/DDColor/.ddc_wizard_imagenet, /path/to/DDColor/data_list/imagenet.txt)
options/train/train_ddcolor.yml: datasets.train.use_hflip switched to False: changes nothing in the delivery
options/train/train_ddcolor.yml: datasets.train.do_cutmix switched to True: changes the delivery
options/train/train_ddcolor.yml: datasets.train.do_fmix switched to True: changes the delivery
PASS  scale: declared 1 (options/train/train_ddcolor.yml: scale); target [256, 256], input [256, 256]
PASS  patch: declared 256 (options/train/train_ddcolor.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
PASS  rotation: declared 'none' (options/train/train_ddcolor.yml: datasets.train.use_rot); 0 of 5 probes rotated
PASS  options/train/train_ddcolor.yml: datasets.train.gt_size changed to 128: the delivery follows
FAIL  options/train/train_ddcolor.yml: datasets.train.use_rot changed to True: the delivery does not follow (observed '0 of 5 probes rotated')
```


### What it wrote

Certificate: ❌ FAIL (1 FAIL, 4 PASS); 17.8 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/ddcolor_lab/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/ddcolor_lab/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/ddcolor_lab/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/ddcolor_lab/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/ddcolor_lab/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/ddcolor_lab/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## basicsr_reds

BasicSR · Video super-resolution · [XPixelGroup/BasicSR](https://github.com/XPixelGroup/BasicSR) at `8d56e3a045f9` · its folder: [loaders/basicsr_reds/](../loaders/basicsr_reds/README.md)

### The call

```bash
cd /path/to/BasicSR
python -m treatment_identity wizard --cwd . --answers ddc_basicsr_reds.json \
    --out ddc_out/basicsr_reds --follow-config -- python basicsr/train.py \
    -opt options/train/BasicVSR/train_BasicVSR_REDS.yml
```

### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/basicsr_reds/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/basicsr_reds/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/BasicSR/datasets/REDS/train_sharp) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/BasicSR/datasets/REDS/train_sharp_bicubic/X4) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/BasicSR/datasets/REDS4/GT) | `layout` | `{"names": ["000", "001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012", "013", "014", "015", "016", "017", "0…` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/BasicSR/datasets/REDS4/sharp_bicubic) | `layout` | `{"names": ["000", "001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012", "013", "014", "015", "016", "017", "0…` | not asked: the wizard was sure and used what it detected |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `4` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/BasicSR/datasets/REDS/train_sharp": "gt", "/path/to/BasicSR/datasets/REDS/train_sharp_bicubic/X4": "lq"}` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/basicsr_reds/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/basicsr_reds/results/created.wizard.txt):
  /path/to/BasicSR/datasets/REDS/train_sharp (stand-in files added)
  /path/to/BasicSR/datasets/REDS/train_sharp_bicubic/X4 (stand-in files added)
  /path/to/BasicSR/datasets/REDS4/GT (stand-in files added)
  /path/to/BasicSR/datasets/REDS4/sharp_bicubic (stand-in files added)
  /path/to/BasicSR/experiments/BasicVSR_REDS_archived_20261103_143553
  /path/to/BasicSR/tb_logger/BasicVSR_REDS_archived_20261103_143553
used without asking (see the answers file): layout:/path/to/BasicSR/datasets/REDS4/GT, layout:/path/to/BasicSR/datasets/REDS4/sharp_bicubic, lq_scale, min_frame_size, target_key, input_key
options/train/BasicVSR/train_BasicVSR_REDS.yml: scale changed to 2: the delivery follows
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame changed to 7: the delivery follows
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size changed to 128: the delivery follows
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot changed to False: the delivery follows
4 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/BasicSR/datasets/REDS/train_sharp_bicubic/X4, /path/to/BasicSR/datasets/REDS4/sharp_bicubic, /path/to/BasicSR/datasets/REDS/train_sharp, /path/to/BasicSR/datasets/REDS4/GT)
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.test_mode switched to True: changes the delivery
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.random_reverse switched to True: changes the delivery
options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_hflip switched to False: changes the delivery
PASS  scale: declared 4 (options/train/BasicVSR/train_BasicVSR_REDS.yml: scale); target [256, 256], input [64, 64]
PASS  input: declared 'stored' (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  frames: declared 15 (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame); 15 frame(s) per item
PASS  patch: declared 256 (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
PASS  rotation: declared 'allowed' (options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot); 3 of 5 probes rotated
PASS  options/train/BasicVSR/train_BasicVSR_REDS.yml: scale changed to 2: the delivery follows
PASS  options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.num_frame changed to 7: the delivery follows
PASS  options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.gt_size changed to 128: the delivery follows
PASS  options/train/BasicVSR/train_BasicVSR_REDS.yml: datasets.train.use_rot changed to False: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (9 PASS); 22.9 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/basicsr_reds/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/basicsr_reds/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/basicsr_reds/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/basicsr_reds/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/basicsr_reds/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/basicsr_reds/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## diffueraser

DiffuEraser · Video inpainting · [lixiaowen-xw/DiffuEraser](https://github.com/lixiaowen-xw/DiffuEraser) at `8e6f279ac753` · its folder: [loaders/diffueraser/](../loaders/diffueraser/README.md)

### The call

```bash
cd /path/to/DiffuEraser
python -m treatment_identity wizard --cwd . --answers ddc_diffueraser.json \
    --out ddc_out/diffueraser --follow-config -- python train_DiffuEraser_stage1.py \
    --base_model_name_or_path=../weights/stable-diffusion-v1-5 \
    --brushnet_model_name_or_path=../weights/diffuEraser/brushnet \
    --vae_path=../weights/sd-vae-ft-mse --train_data_dir=data/train \
    "--csv_file=['data/train/dataset1/metadata.csv']" --resolution=512 --nframes=10 \
    --mixed_precision=no --train_batch_size=1 --dataloader_num_workers=2 \
    --learning_rate=1e-05 --resume_from_checkpoint=latest --validation_steps=2000 \
    --output_dir=diffuEraser-model-stage1 --logging_dir=logs-stage1
```

### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/diffueraser/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/diffueraser/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/DiffuEraser/data/train) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `512` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"pixel_values"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"conditioning_pixel_values"` | not asked: the wizard was sure and used what it detected |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/diffueraser/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/diffueraser/results/created.wizard.txt):
  /path/to/DiffuEraser/data/train (stand-in files added)
used without asking (see the answers file): min_frame_size, target_key, input_key
command line: resolution changed to 256: the delivery follows
command line: nframes changed to 5: the delivery follows
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/DiffuEraser/data/train)
PASS  short_side: declared 512 (command line: resolution); all 6 stored sizes delivered with shorter side 512
PASS  frames: declared 10 (command line: nframes); 10 frame(s) per item
PASS  command line: resolution changed to 256: the delivery follows
PASS  command line: nframes changed to 5: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (4 PASS); 28.1 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/diffueraser/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/diffueraser/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/diffueraser/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/diffueraser/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/diffueraser/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/diffueraser/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## e2fgvi

E2FGVI · Video inpainting · [MCG-NKU/E2FGVI](https://github.com/MCG-NKU/E2FGVI) at `709cbe319edc` · its folder: [loaders/e2fgvi/](../loaders/e2fgvi/README.md)

### The call

```bash
cd /path/to/E2FGVI
python -m treatment_identity wizard --cwd . --answers ddc_e2fgvi.json \
    --out ddc_out/e2fgvi --follow-config -- python train.py -c configs/train_e2fgvi.json
```

### What had to be answered

The wizard asked 4 question(s): 4 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/e2fgvi/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/e2fgvi/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Files to write in the project before the run | `files` | `{"datasets/youtube-vos/train.json": {"vid0": 40, "vid1": 40}}` | written by the person before the run |
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import torch; torch.cuda.device_count = lambda: 1  # the run divides its batch by the GPU count"]` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/E2FGVI/datasets/youtube-vos/JPEGImages": "gt"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/E2FGVI/datasets/youtube-vos/JPEGImages) | `layout` | `{"zips": ["vid0", "vid1"]}` | **typed by the person** |
| 3 | Which entry of a dataset item is the target? | `target_key` | `0` | **typed by the person** |
| 4 | Which entry of a dataset item is the model input? | `input_key` | `{"masked_by": 1}` | **typed by the person** |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `240` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/e2fgvi/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/e2fgvi/results/created.wizard.txt):
  /path/to/E2FGVI/datasets/youtube-vos/JPEGImages (stand-in files added)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/E2FGVI/datasets/youtube-vos/JPEGImages)
```


### What it wrote

Certificate: ➖ INCONCLUSIVE (); 23.9 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/e2fgvi/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/e2fgvi/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/e2fgvi/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/e2fgvi/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/e2fgvi/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/e2fgvi/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## gfpgan

GFPGAN · Face restoration · [TencentARC/GFPGAN](https://github.com/TencentARC/GFPGAN) at `7552a7791caa` · its folder: [loaders/gfpgan/](../loaders/gfpgan/README.md)

### The call

```bash
cd /path/to/GFPGAN
python -m treatment_identity wizard --cwd . --answers ddc_gfpgan.json \
    --out ddc_out/gfpgan \
    --contract /path/to/treatment-identity/studies/loaders/gfpgan/contract.yml \
    --follow-config -- python gfpgan/train.py -opt options/train_gfpgan_v1.yml
```

### What had to be answered

The wizard asked 1 question(s): 1 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/gfpgan/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/gfpgan/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Configuration values to set before the run (key path: value), such as the data folders | `set` | `{"datasets.train.crop_components": false}` | written by the person before the run |
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types\nfor name in ('facexlib', 'facexlib.utils', 'facexlib.utils.face_restoration_helper', 'facexlib.detection', 'facexlib.p…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/GFPGAN/datasets/ffhq/ffhq_512) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/GFPGAN/datasets/faces/validation/input) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/GFPGAN/datasets/faces/validation/reference) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `512` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/GFPGAN/datasets/ffhq/ffhq_512": "gt"}` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/gfpgan/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/gfpgan/results/created.wizard.txt):
  /path/to/GFPGAN/datasets/faces/validation/input (stand-in files added)
  /path/to/GFPGAN/datasets/faces/validation/reference (stand-in files added)
  /path/to/GFPGAN/datasets/ffhq/ffhq_512 (stand-in files added)
  /path/to/GFPGAN/experiments/train_GFPGANv1_512_archived_20261103_144043
  /path/to/GFPGAN/options/.ddc_wizard_train_gfpgan_v1.yml
  /path/to/GFPGAN/tb_logger/train_GFPGANv1_512_archived_20261103_144043
used without asking (see the answers file): layout:/path/to/GFPGAN/datasets/faces/validation/input, layout:/path/to/GFPGAN/datasets/faces/validation/reference, min_frame_size, target_key, input_key
options/train_gfpgan_v1.yml: datasets.train.out_size changed to 256: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [512, 512]}, {'stored': [480, 854], 'delivered': [480, 854]}, {'stored': [480, 640], 'delivered': [480, 640]}, {'stored': [480, 480], 'delivered': [480, 480]}, {'stored': [640, 480], 'delivered': [640, 480]}, {'stored': [854, 480], 'delivered': [854, 480]}])
3 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/GFPGAN/datasets/faces/validation/reference, /path/to/GFPGAN/datasets/faces/validation/input, /path/to/GFPGAN/datasets/ffhq/ffhq_512)
options/train_gfpgan_v1.yml: datasets.train.use_hflip switched to False: changes the delivery
FAIL  patch: declared 512 (options/train_gfpgan_v1.yml: datasets.train.out_size); stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]
FAIL  options/train_gfpgan_v1.yml: datasets.train.out_size changed to 256: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [512, 512]}, {'stored': [480, 854], 'delivered': [480, 854]}, {'stored': [480, 640], 'delivered': [480, 640]}, {'stored': [480, 480], 'delivered': [480, 480]}, {'stored': [640, 480], 'delivered': [640, 480]}, {'stored': [854, 480], 'delivered': [854, 480]}])
```


### What it wrote

Certificate: ❌ FAIL (2 FAIL); 13.3 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/gfpgan/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/gfpgan/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/gfpgan/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/gfpgan/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/gfpgan/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/gfpgan/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## lama

LaMa · Image inpainting · [advimman/lama](https://github.com/advimman/lama) at `786f5936b27f` · its folder: [loaders/lama/](../loaders/lama/README.md)

### The call

```bash
cd /path/to/lama
TORCH_HOME=/path/to/lama python -m treatment_identity wizard --cwd . --answers ddc_lama.json --out ddc_out/lama \
    --contract /path/to/treatment-identity/studies/loaders/lama/contract.yml \
    --follow-config -- python bin/train.py -cn lama-fourier-celeba \
    location=celeba_example location.data_root_dir=/path/to/lama/celeba-hq-dataset/ \
    location.out_root_dir=/path/to/lama/experiments/ \
    location.tb_dir=/path/to/lama/tb_logs/ location.pretrained_models=/path/to/lama/ \
    trainer.kwargs.gpus=0 trainer.kwargs.accelerator=null \
    trainer.kwargs.num_sanity_val_steps=0
```

### What had to be answered

The wizard asked 1 question(s): 0 answered by the person typing, 1 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/lama/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/lama/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/02ImproveData/zLaMa/celeba-hq-dataset/train_256) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/02ImproveData/zLaMa/celeba-hq-dataset/val_256) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"image"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `{"masked_by": "mask"}` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/home/laura/02ImproveData/zLaMa/celeba-hq-dataset/train_256": "gt"}` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/lama/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/lama/results/created.wizard.txt):
  /path/to/lama/experiments/laura_2026-11-03_14-59-32_train_lama-fourier-celeba_
  /path/to/lama/tb_logs/laura_2026-11-03_14-59-32_train_lama-fourier-celeba_
  /home/laura/02ImproveData/zLaMa/celeba-hq-dataset/train_256 (stand-in files added)
  /home/laura/02ImproveData/zLaMa/celeba-hq-dataset/val_256 (stand-in files added)
used without asking (see the answers file): layout:/home/laura/02ImproveData/zLaMa/celeba-hq-dataset/val_256, min_frame_size, target_key, input_key
configs/training/data/abl-04-256-mh-dist-celeba.yaml: train.out_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [512, 512]}, {'stored': [480, 854], 'delivered': [480, 854]}, {'stored': [480, 640], 'delivered': [480, 640]}, {'stored': [480, 480], 'delivered': [480, 480]}, {'stored': [640, 480], 'delivered': [640, 480]}, {'stored': [854, 480], 'delivered': [854, 480]}])
1 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/lama/celeba-hq-dataset/train_256, /path/to/lama/celeba-hq-dataset/val_256)
FAIL  patch: declared 256 (configs/training/data/abl-04-256-mh-dist-celeba.yaml: train.out_size); stored stream fixture delivered [512, 512]; stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]
FAIL  configs/training/data/abl-04-256-mh-dist-celeba.yaml: train.out_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [512, 512]}, {'stored': [480, 854], 'delivered': [480, 854]}, {'stored': [480, 640], 'delivered': [480, 640]}, {'stored': [480, 480], 'delivered': [480, 480]}, {'stored': [640, 480], 'delivered': [640, 480]}, {'stored': [854, 480], 'delivered': [854, 480]}])
```


### What it wrote

Certificate: ❌ FAIL (2 FAIL); 14.1 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/lama/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/lama/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/lama/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/lama/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/lama/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/lama/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## propainter

ProPainter · Video inpainting · [sczhou/ProPainter](https://github.com/sczhou/ProPainter) at `e870e79321c3` · its folder: [loaders/propainter/](../loaders/propainter/README.md)

### The call

```bash
cd /path/to/ProPainter
python -m treatment_identity wizard --cwd . --answers ddc_propainter.json \
    --out ddc_out/propainter --follow-config -- python train.py \
    -c configs/train_propainter.json
```

### What had to be answered

The wizard asked 4 question(s): 3 answered by the person typing, 1 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/propainter/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/propainter/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Configuration values to set before the run (key path: value), such as the data folders | `set` | `{"train_data_loader.video_root": "datasets/youtube-vos/JPEGImages", "train_data_loader.flow_root": "datasets/youtube-vos/flows", "train_dat…` | written by the person before the run |
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys; sys.path.insert(0, '/path/to/envpropainter')", "import torch; torch.cuda.device_count = lambda: 1  # the run divides its batc…` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ProPainter/datasets/youtube-vos/JPEGImages": "gt"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ProPainter/datasets/youtube-vos/JPEGImages) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 3 | Which entry of a dataset item is the target? | `target_key` | `0` | **typed by the person** |
| 4 | Which entry of a dataset item is the model input? | `input_key` | `{"masked_by": 1}` | **typed by the person** |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `240` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/propainter/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/propainter/results/created.wizard.txt):
  /path/to/ProPainter/configs/.ddc_wizard_train_propainter.json
  /path/to/ProPainter/datasets/youtube-vos/JPEGImages (stand-in files added)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ProPainter/datasets/youtube-vos/JPEGImages)
```


### What it wrote

Certificate: ➖ INCONCLUSIVE (); 24.6 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/propainter/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/propainter/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/propainter/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/propainter/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/propainter/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/propainter/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## vrt

VRT · Video super-resolution (KAIR's loader) · [JingyunLiang/VRT](https://github.com/JingyunLiang/VRT) at `ed9498a9de21` · its folder: [loaders/vrt/](../loaders/vrt/README.md)

### The call

```bash
cd /path/to/KAIR
python -m treatment_identity wizard --cwd . --answers ddc_vrt.json --out ddc_out/vrt \
    --follow-config -- python main_train_vrt.py \
    --opt options/vrt/001_train_vrt_videosr_bi_reds_6frames.json
```

### What had to be answered

The wizard asked 5 question(s): 0 answered by the person typing, 5 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/vrt/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/vrt/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | The data are read from LMDB: which configuration values should change to read folders? | `set_lmdb` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/trainsets/REDS/train_sharp_with_val) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 3 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 4 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/trainsets/REDS/train_sharp_with_val.lmdb) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 5 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val.lmdb) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/testsets/REDS4/GT) | `layout` | `{"names": ["000", "001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012", "013", "014", "015", "016", "017", "0…` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/home/laura/KAIR/testsets/REDS4/sharp_bicubic) | `layout` | `{"names": ["000", "001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012", "013", "014", "015", "016", "017", "0…` | not asked: the wizard was sure and used what it detected |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `4` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"H"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"L"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/home/laura/KAIR/trainsets/REDS/train_sharp_with_val": "gt", "/home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val": "lq", "/home…` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/vrt/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/vrt/results/created.wizard.txt):
  /home/laura/KAIR/options/vrt/.ddc_wizard_001_train_vrt_videosr_bi_reds_6frames.json
  /home/laura/KAIR/testsets/REDS4/GT (stand-in files added)
  /home/laura/KAIR/testsets/REDS4/sharp_bicubic (stand-in files added)
  /home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val (stand-in files added)
  /home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val.lmdb (stand-in files added)
  /home/laura/KAIR/trainsets/REDS/train_sharp_with_val (stand-in files added)
  /home/laura/KAIR/trainsets/REDS/train_sharp_with_val.lmdb (stand-in files added)
used without asking (see the answers file): layout:/home/laura/KAIR/testsets/REDS4/GT, layout:/home/laura/KAIR/testsets/REDS4/sharp_bicubic, lq_scale, min_frame_size, target_key, input_key
options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: scale changed to 2: the delivery follows
options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.num_frame changed to 3: the delivery follows
options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.gt_size changed to 128: the delivery follows
options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.use_rot changed to False: the delivery follows
5 true/false setting(s) in the loader's part of the configuration (data folders: /home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val.lmdb, /home/laura/KAIR/trainsets/REDS/train_sharp_bicubic_with_val, /home/laura/KAIR/trainsets/REDS/train_sharp_with_val.lmdb, /home/laura/KAIR/trainsets/REDS/train_sharp_with_val, /home/laura/KAIR/testsets/REDS4/sharp_bicubic, /home/laura/KAIR/testsets/REDS4/GT)
options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.test_mode switched to True: run failed
options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.random_reverse switched to True: changes the delivery
options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.use_hflip switched to False: changes the delivery
PASS  scale: declared 4 (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: scale); target [256, 256], input [64, 64]
PASS  input: declared 'stored' (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  frames: declared 6 (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.num_frame); 6 frame(s) per item
PASS  patch: declared 256 (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
PASS  rotation: declared 'allowed' (options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.use_rot); 3 of 5 probes rotated
PASS  options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: scale changed to 2: the delivery follows
PASS  options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.num_frame changed to 3: the delivery follows
PASS  options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.gt_size changed to 128: the delivery follows
PASS  options/vrt/001_train_vrt_videosr_bi_reds_6frames.json: datasets.train.use_rot changed to False: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (9 PASS); 20.4 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/vrt/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/vrt/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/vrt/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/vrt/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/vrt/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/vrt/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## rtn

RTN · Old-film restoration · [raywzy/Bringing-Old-Films-Back-to-Life](https://github.com/raywzy/Bringing-Old-Films-Back-to-Life) at `54df59417c9c` · its folder: [loaders/rtn/](../loaders/rtn/README.md)

### The call

```bash
cd /path/to/Bringing-Old-Films-Back-to-Life
python -m treatment_identity wizard --cwd . --answers ddc_rtn.json --out ddc_out/rtn \
    --contract /path/to/treatment-identity/studies/loaders/rtn/contract.yml \
    --follow-config -- python VP_code/main_gan.py --name RNN_Swin_4 \
    --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 \
    --discriminator_name discriminator_v2 --which_gan hinge
```

### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/rtn/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/rtn/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Configuration values to set before the run (key path: value), such as the data folders | `set` | `{"datasets.train.dataroot_gt": "datasets/REDS/train_sharp", "datasets.train.dataroot_lq": "datasets/REDS/train_sharp", "datasets.val.dataro…` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Bringing-Old-Films-Back-to-Life/datasets/REDS/train_sharp) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/Bringing-Old-Films-Back-to-Life/datasets/old_film_val) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `640` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | The same, in a named configuration file | `set_in` | `{"/path/to/Bringing-Old-Films-Back-to-Life/configs/RNN_Swin_4.yaml:datasets.train.dataroot_gt": "datasets/REDS/train_sharp", "/path/to/Brin…` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/rtn/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/rtn/results/created.wizard.txt):
  /path/to/Bringing-Old-Films-Back-to-Life/OUTPUT/RNN_Swin_4_archived_20261103_151243
  /path/to/Bringing-Old-Films-Back-to-Life/datasets/REDS/train_sharp (stand-in files added)
  /path/to/Bringing-Old-Films-Back-to-Life/datasets/old_film_val (stand-in files added)
used without asking (see the answers file): layout:/path/to/Bringing-Old-Films-Back-to-Life/datasets/old_film_val, min_frame_size, target_key, input_key
configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows
configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows
configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows
6 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/Bringing-Old-Films-Back-to-Life/datasets/REDS/train_sharp, /path/to/Bringing-Old-Films-Back-to-Life/datasets/old_film_val)
configs/RNN_Swin_4.yaml: datasets.train.is_train switched to False: changes the delivery
configs/RNN_Swin_4.yaml: datasets.train.random_reverse switched to True: changes the delivery
configs/RNN_Swin_4.yaml: datasets.train.use_flip switched to False: changes the delivery
configs/RNN_Swin_4.yaml: datasets.train.normalizing switched to False: changes nothing the profile measures
PASS  frames: declared 7 (configs/RNN_Swin_4.yaml: datasets.train.num_frame); 7 frame(s) per item
PASS  scale: declared 1 (configs/RNN_Swin_4.yaml: datasets.train.scale); target [256, 256], input [256, 256]
PASS  rotation: declared 'allowed' (configs/RNN_Swin_4.yaml: datasets.train.use_rot); 4 of 5 probes rotated
PASS  patch: declared [256, 256] (configs/RNN_Swin_4.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
FAIL  window: declared 'moves' (studies/loaders/rtn/contract.yml); 7 frame(s) per item; the same window in all 8 draws
FAIL  operator_order: declared 'random' (studies/loaders/rtn/contract.yml); each of 28 functions made its calls in the same order in every draw
PASS  configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows
PASS  configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows
PASS  configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows
```


### What it wrote

Certificate: ❌ FAIL (2 FAIL, 7 PASS); 47.4 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/rtn/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/rtn/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/rtn/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/rtn/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/rtn/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/rtn/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## rrtn

RRTN · Old-film restoration · [mountln/RRTN-old-film-restoration](https://github.com/mountln/RRTN-old-film-restoration) at `832495f24555` · its folder: [loaders/rrtn/](../loaders/rrtn/README.md)

### The call

```bash
cd /path/to/RRTN-old-film-restoration
python -m treatment_identity wizard --cwd . --answers ddc_rrtn.json --out ddc_out/rrtn \
    --contract /path/to/treatment-identity/studies/loaders/rrtn/contract.yml \
    --follow-config -- python VP_code/main_gan.py --name rrtn --num_recursion 1 \
    --epoch 30 --gpus 1
```

### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/rrtn/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/rrtn/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Configuration values to set before the run (key path: value), such as the data folders | `set` | `{"datasets.train.dataroot_gt": "datasets/REDS/train_sharp", "datasets.train.dataroot_lq": "datasets/REDS/train_sharp", "datasets.val.dataro…` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/RRTN-old-film-restoration/datasets/REDS/train_sharp) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/RRTN-old-film-restoration/datasets/old_film_val) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `640` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | The same, in a named configuration file | `set_in` | `{"/path/to/RRTN-old-film-restoration/configs/rrtn.yaml:datasets.train.dataroot_gt": "datasets/REDS/train_sharp", "/path/to/RRTN-old-film-re…` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/rrtn/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/rrtn/results/created.wizard.txt):
  /path/to/RRTN-old-film-restoration/OUTPUT/rrtn_archived_20261103_152216
  /path/to/RRTN-old-film-restoration/datasets/REDS/train_sharp (stand-in files added)
  /path/to/RRTN-old-film-restoration/datasets/old_film_val (stand-in files added)
used without asking (see the answers file): layout:/path/to/RRTN-old-film-restoration/datasets/old_film_val, min_frame_size, target_key, input_key
configs/rrtn.yaml: datasets.train.num_frame changed to 3: the delivery follows
configs/rrtn.yaml: datasets.train.use_rot changed to False: the delivery follows
configs/rrtn.yaml: datasets.train.gt_size changed to [64, 64]: the delivery follows
6 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/RRTN-old-film-restoration/datasets/REDS/train_sharp, /path/to/RRTN-old-film-restoration/datasets/old_film_val)
configs/rrtn.yaml: datasets.train.is_train switched to False: changes the delivery
configs/rrtn.yaml: datasets.train.random_reverse switched to True: changes the delivery
configs/rrtn.yaml: datasets.train.use_flip switched to False: changes the delivery
configs/rrtn.yaml: datasets.train.normalizing switched to False: changes nothing the profile measures
PASS  frames: declared 7 (configs/rrtn.yaml: datasets.train.num_frame); 7 frame(s) per item
PASS  scale: declared 1 (configs/rrtn.yaml: datasets.train.scale); target [128, 128], input [128, 128]
PASS  rotation: declared 'allowed' (configs/rrtn.yaml: datasets.train.use_rot); 2 of 5 probes rotated
PASS  patch: declared [128, 128] (configs/rrtn.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128]
PASS  window: declared 'moves' (studies/loaders/rrtn/contract.yml); 7 frame(s) per item; 7 distinct windows over 8 draws
FAIL  operator_order: declared 'random' (studies/loaders/rrtn/contract.yml); each of 28 functions made its calls in the same order in every draw
PASS  configs/rrtn.yaml: datasets.train.num_frame changed to 3: the delivery follows
PASS  configs/rrtn.yaml: datasets.train.use_rot changed to False: the delivery follows
PASS  configs/rrtn.yaml: datasets.train.gt_size changed to [64, 64]: the delivery follows
```


### What it wrote

Certificate: ❌ FAIL (1 FAIL, 8 PASS); 26.8 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/rrtn/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/rrtn/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/rrtn/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/rrtn/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/rrtn/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/rrtn/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## mambaofr

MambaOFR · Old-film restoration · [MaoAYD/MambaOFR](https://github.com/MaoAYD/MambaOFR) at `0a53f6dc9379` · its folder: [loaders/mambaofr/](../loaders/mambaofr/README.md)

### The call

```bash
cd /path/to/MambaOFR
python -m treatment_identity wizard --cwd . --answers ddc_mambaofr.json \
    --out ddc_out/mambaofr \
    --contract /path/to/treatment-identity/studies/loaders/mambaofr/contract.yml \
    --follow-config -- python VP_code/main_gan.py --name RNN_Swin_4 \
    --model_name RNN_Swin_4 --epoch 20 --nodes 1 --gpus 1 \
    --discriminator_name discriminator_v2 --which_gan hinge
```

### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/mambaofr/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/mambaofr/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Configuration values to set before the run (key path: value), such as the data folders | `set` | `{"datasets.train.dataroot_gt": "datasets/REDS/train_sharp", "datasets.train.dataroot_lq": "datasets/REDS/train_sharp", "datasets.val.dataro…` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MambaOFR/datasets/REDS/train_sharp) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MambaOFR/datasets/old_film_val) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `640` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | The same, in a named configuration file | `set_in` | `{"/path/to/MambaOFR/configs/RNN_Swin_4.yaml:datasets.train.dataroot_gt": "datasets/REDS/train_sharp", "/path/to/MambaOFR/configs/RNN_Swin_4…` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/mambaofr/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/mambaofr/results/created.wizard.txt):
  /path/to/MambaOFR/OUTPUT/RNN_Swin_4_archived_20261103_152849
  /path/to/MambaOFR/datasets/REDS/train_sharp (stand-in files added)
  /path/to/MambaOFR/datasets/old_film_val (stand-in files added)
used without asking (see the answers file): layout:/path/to/MambaOFR/datasets/old_film_val, min_frame_size, target_key, input_key
configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows
configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows
configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows
6 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/MambaOFR/datasets/REDS/train_sharp, /path/to/MambaOFR/datasets/old_film_val)
configs/RNN_Swin_4.yaml: datasets.train.is_train switched to False: changes the delivery
configs/RNN_Swin_4.yaml: datasets.train.random_reverse switched to True: changes the delivery
configs/RNN_Swin_4.yaml: datasets.train.use_flip switched to False: changes the delivery
configs/RNN_Swin_4.yaml: datasets.train.normalizing switched to False: changes nothing the profile measures
PASS  frames: declared 7 (configs/RNN_Swin_4.yaml: datasets.train.num_frame); 7 frame(s) per item
PASS  scale: declared 1 (configs/RNN_Swin_4.yaml: datasets.train.scale); target [256, 256], input [256, 256]
PASS  rotation: declared 'allowed' (configs/RNN_Swin_4.yaml: datasets.train.use_rot); 4 of 5 probes rotated
PASS  patch: declared [256, 256] (configs/RNN_Swin_4.yaml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
FAIL  window: declared 'moves' (studies/loaders/mambaofr/contract.yml); 7 frame(s) per item; the same window in all 8 draws
FAIL  operator_order: declared 'random' (studies/loaders/mambaofr/contract.yml); each of 28 functions made its calls in the same order in every draw
PASS  configs/RNN_Swin_4.yaml: datasets.train.num_frame changed to 3: the delivery follows
PASS  configs/RNN_Swin_4.yaml: datasets.train.use_rot changed to False: the delivery follows
PASS  configs/RNN_Swin_4.yaml: datasets.train.gt_size changed to [128, 128]: the delivery follows
```


### What it wrote

Certificate: ❌ FAIL (2 FAIL, 7 PASS); 46.8 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/mambaofr/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/mambaofr/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/mambaofr/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/mambaofr/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/mambaofr/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/mambaofr/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## mgfrofr

MgfrOFR · Old-film restoration · [wscffaa/MgfrOFR](https://github.com/wscffaa/MgfrOFR) at `0302b90142d6` · its folder: [loaders/mgfrofr/](../loaders/mgfrofr/README.md)

### The call

```bash
cd /path/to/MgfrOFR
python -m treatment_identity wizard --cwd . --answers ddc_mgfrofr.json \
    --out ddc_out/mgfrofr \
    --contract /path/to/treatment-identity/studies/loaders/mgfrofr/contract.yml \
    --follow-config -- python train.py -opt options/train/mgfrofr_a3_full.yml
```

### What had to be answered

The wizard asked 0 question(s): 0 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/mgfrofr/answers.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | not asked: found by the wizard and written to the answers file |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MgfrOFR/datasets/OldFilmRestoration/train/REDS/train_sharp) | `layout` | its proposal | not asked: found by the wizard and written to the answers file |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MgfrOFR/datasets/OldFilmRestoration/val/miniREDS/GT/val_sharp) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: found by the wizard and written to the answers file |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/MgfrOFR/datasets/OldFilmRestoration/val/miniREDS/LQ/val_sharp_degraded) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: found by the wizard and written to the answers file |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: found by the wizard and written to the answers file |


**The run stopped with an error**:

```
  File "train.py", line 144, in <module>
    import basicofr.archs  # noqa: F401,E402
ModuleNotFoundError: No module named 'basicofr.archs'
```


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/mgfrofr/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/mgfrofr/results/created.wizard.txt):
  /path/to/MgfrOFR/datasets/OldFilmRestoration/train/REDS/train_sharp (stand-in files added)
  /path/to/MgfrOFR/datasets/OldFilmRestoration/val/miniREDS/GT/val_sharp (stand-in files added)
  /path/to/MgfrOFR/datasets/OldFilmRestoration/val/miniREDS/LQ/val_sharp_degraded (stand-in files added)
Traceback (most recent call last):
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 196, in _run_module_as_main
    return _run_code(code, main_globals, None,
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 86, in _run_code
    exec(code, run_globals)
  File "treatment_identity/wizard.py", line 1423, in <module>
    raise SystemExit(_main())
  File "treatment_identity/wizard.py", line 1199, in main
    adapter = connect(cwd, command, answers)
  File "treatment_identity/wizard.py", line 1118, in connect
    dataset = capture_dataset(cwd, command, data, answers.data.get("setup"), others)
  File "treatment_identity/wizard.py", line 400, in capture_dataset
    runpy.run_path(command[0], run_name="__main__")
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 289, in run_path
    return _run_module_code(code, init_globals, run_name,
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 96, in _run_module_code
    _run_code(code, mod_globals, init_globals,
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 86, in _run_code
    exec(code, run_globals)
  File "train.py", line 144, in <module>
    import basicofr.archs  # noqa: F401,E402
ModuleNotFoundError: No module named 'basicofr.archs'
```


### What it wrote

| File | What it holds |
|---|---|
| [questions.wizard.json](../loaders/mgfrofr/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/mgfrofr/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/mgfrofr/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## nafnet

NAFNet · Image restoration · [megvii-research/NAFNet](https://github.com/megvii-research/NAFNet) at `2b4af71ebe09` · its folder: [loaders/nafnet/](../loaders/nafnet/README.md)

### The call

```bash
cd /path/to/NAFNet
python -m treatment_identity wizard --cwd . --answers ddc_nafnet.json \
    --out ddc_out/nafnet --follow-config -- python basicsr/train.py \
    -opt options/train/REDS/NAFNet-width64.yml
```

### What had to be answered

The wizard asked 3 question(s): 2 answered by the person typing, 1 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/nafnet/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/nafnet/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types, os; m = types.ModuleType('basicsr'); m.__path__ = [os.path.abspath('basicsr')]; sys.modules['basicsr'] = m"]` | written by the person before the run |
| 1 | The data are read from LMDB: which configuration values should change to read folders? | `set_lmdb` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/NAFNet/datasets/REDS/train/train_sharp) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 3 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/NAFNet/datasets/REDS/train/train_blur_jpeg) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `1` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/NAFNet/datasets/REDS/train/train_sharp": "gt", "/path/to/ddc_wizard_heldout/NAFNet/datasets/REDS/train/train_…` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/nafnet/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/nafnet/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/NAFNet/datasets/REDS/train/train_blur_jpeg (stand-in files added)
  /path/to/ddc_wizard_heldout/NAFNet/datasets/REDS/train/train_sharp (stand-in files added)
  /path/to/ddc_wizard_heldout/NAFNet/experiments/NAFNet-REDS-width64_archived_20261103_153748
  /path/to/ddc_wizard_heldout/NAFNet/options/train/REDS/.ddc_wizard_NAFNet-width64.yml
  /path/to/ddc_wizard_heldout/NAFNet/tb_logger/NAFNet-REDS-width64_archived_20261103_153748
used without asking (see the answers file): lq_scale, min_frame_size, target_key, input_key
options/train/REDS/NAFNet-width64.yml: datasets.train.gt_size changed to 128: the delivery follows
options/train/REDS/NAFNet-width64.yml: datasets.train.use_rot changed to False: the delivery follows
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/NAFNet/datasets/REDS/train/train_blur_jpeg, /path/to/ddc_wizard_heldout/NAFNet/datasets/REDS/train/train_sharp)
PASS  scale: declared 1 (options/train/REDS/NAFNet-width64.yml: scale); target [256, 256], input [256, 256]
PASS  input: declared 'stored' (options/train/REDS/NAFNet-width64.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  patch: declared 256 (options/train/REDS/NAFNet-width64.yml: datasets.train.gt_size); all 6 stored sizes delivered as [256, 256]
PASS  rotation: declared 'allowed' (options/train/REDS/NAFNet-width64.yml: datasets.train.use_rot); 3 of 5 probes rotated
PASS  options/train/REDS/NAFNet-width64.yml: datasets.train.gt_size changed to 128: the delivery follows
PASS  options/train/REDS/NAFNet-width64.yml: datasets.train.use_rot changed to False: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (6 PASS); 15.2 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/nafnet/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/nafnet/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/nafnet/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/nafnet/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/nafnet/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/nafnet/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## realesrgan

Real-ESRGAN · Blind super-resolution · [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) at `a4abfb2979a7` · its folder: [loaders/realesrgan/](../loaders/realesrgan/README.md)

### The call

```bash
cd /path/to/Real-ESRGAN
python -m treatment_identity wizard --cwd . --answers ddc_realesrgan.json \
    --out ddc_out/realesrgan --follow-config -- python realesrgan/train.py \
    -opt options/train_realesrnet_x4plus.yml
```

### What had to be answered

The wizard asked 3 question(s): 1 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/realesrgan/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/realesrgan/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types; v = types.ModuleType('realesrgan.version'); v.__version__ = v.__gitsha__ = 'unknown'; sys.modules['realesrgan.version'…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | Which entry of a dataset item is the target? | `target_key` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 3 | Which entry of a dataset item is the model input? | `input_key` | `"gt"` | **typed by the person** |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/realesrgan/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/realesrgan/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub (stand-in files added)
  /path/to/ddc_wizard_heldout/Real-ESRGAN/experiments/train_RealESRNetx4plus_1000k_B12G4_archived_20261103_153912
  /path/to/ddc_wizard_heldout/Real-ESRGAN/tb_logger/train_RealESRNetx4plus_1000k_B12G4_archived_20261103_153912
options/train_realesrnet_x4plus.yml: scale changed to 2: the delivery does not follow (observed 1.0)
options/train_realesrnet_x4plus.yml: gt_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [400, 400]}, {'stored': [480, 854], 'delivered': [400, 400]}, {'stored': [480, 640], 'delivered': [400, 400]}, {'stored': [480, 480], 'delivered': [400, 400]}, {'stored': [640, 480], 'delivered': [400, 400]}, {'stored': [854, 480], 'delivered': [400, 400]}])
options/train_realesrnet_x4plus.yml: datasets.train.use_rot changed to True: the delivery follows
3 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/Real-ESRGAN/.ddc_wizard_meta_info_DF2Kmultiscale+OST_sub, /path/to/ddc_wizard_heldout/Real-ESRGAN/datasets/DF2K/meta_info/meta_info_DF2Kmultiscale+OST_sub.txt)
options/train_realesrnet_x4plus.yml: datasets.train.use_hflip switched to False: changes the delivery
FAIL  scale: declared 4 (options/train_realesrnet_x4plus.yml: scale); target [400, 400], input [400, 400]
FAIL  patch: declared 256 (options/train_realesrnet_x4plus.yml: gt_size); stored stream fixture delivered [400, 400]; stored [480, 854] delivered [400, 400]; stored [480, 640] delivered [400, 400]; stored [480, 480] delivered [400, 400]; stored [640, 480] delivered [400, 400]; stored [854, 480] delivered [400, 400]
PASS  rotation: declared 'none' (options/train_realesrnet_x4plus.yml: datasets.train.use_rot); 0 of 5 probes rotated
FAIL  options/train_realesrnet_x4plus.yml: scale changed to 2: the delivery does not follow (observed 1.0)
FAIL  options/train_realesrnet_x4plus.yml: gt_size changed to 128: the delivery does not follow (observed [{'stored': 'stream fixture', 'delivered': [400, 400]}, {'stored': [480, 854], 'delivered': [400, 400]}, {'stored': [480, 640], 'delivered': [400, 400]}, {'stored': [480, 480], 'delivered': [400, 400]}, {'stored': [640, 480], 'delivered': [400, 400]}, {'stored': [854, 480], 'delivered': [400, 400]}])
PASS  options/train_realesrnet_x4plus.yml: datasets.train.use_rot changed to True: the delivery follows
```


### What it wrote

Certificate: ❌ FAIL (4 FAIL, 2 PASS); 15.8 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/realesrgan/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/realesrgan/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/realesrgan/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/realesrgan/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/realesrgan/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/realesrgan/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## codeformer

CodeFormer · Face restoration · [sczhou/CodeFormer](https://github.com/sczhou/CodeFormer) at `b33cc7d639d6` · its folder: [loaders/codeformer/](../loaders/codeformer/README.md)

### The call

```bash
cd /path/to/CodeFormer
python -m treatment_identity wizard --cwd . --answers ddc_codeformer.json \
    --out ddc_out/codeformer --follow-config -- python basicsr/train.py \
    -opt options/VQGAN_512_ds32_nearest_stage1.yml
```

### What had to be answered

The wizard asked 3 question(s): 2 answered by the person typing, 1 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/codeformer/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/codeformer/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types, os; m = types.ModuleType('basicsr'); m.__path__ = [os.path.abspath('basicsr')]; sys.modules['basicsr'] = m", "import s…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/CodeFormer/datasets/ffhq/ffhq_512) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 2 | Which entry of a dataset item is the target? | `target_key` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 3 | Which entry of a dataset item is the model input? | `input_key` | `"in"` | **typed by the person** |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/CodeFormer/datasets/ffhq/ffhq_512": "gt"}` | not asked: found by the wizard and written to the answers file |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `512` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/codeformer/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/codeformer/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/CodeFormer/datasets/ffhq/ffhq_512 (stand-in files added)
  /path/to/ddc_wizard_heldout/CodeFormer/experiments/20261103_154109_VQGAN-512-ds32-nearest-stage1
  /path/to/ddc_wizard_heldout/CodeFormer/tb_logger/20261103_154109_VQGAN-512-ds32-nearest-stage1
options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size changed to 384: the run failed: AssertionError: Wrong setting.
2 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/CodeFormer/datasets/ffhq/ffhq_512)
options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.use_hflip switched to False: changes the delivery
options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.use_corrupt switched to True: run failed
FAIL  patch: declared 512 (options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size); stored [480, 854] delivered [480, 854]; stored [480, 640] delivered [480, 640]; stored [480, 480] delivered [480, 480]; stored [640, 480] delivered [640, 480]; stored [854, 480] delivered [854, 480]
SKIP  options/VQGAN_512_ds32_nearest_stage1.yml: datasets.train.gt_size changed to 384: the run failed: AssertionError: Wrong setting.
```


### What it wrote

Certificate: ❌ FAIL (1 FAIL, 1 SKIP); 12.5 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/codeformer/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/codeformer/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/codeformer/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/codeformer/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/codeformer/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/codeformer/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## retinexformer

Retinexformer · Low-light enhancement · [caiyuanhao1998/Retinexformer](https://github.com/caiyuanhao1998/Retinexformer) at `1e9a0efce4b3` · its folder: [loaders/retinexformer/](../loaders/retinexformer/README.md)

### The call

```bash
cd /path/to/Retinexformer
python -m treatment_identity wizard --cwd . --answers ddc_retinexformer.json \
    --out ddc_out/retinexformer --follow-config -- python basicsr/train.py \
    --opt Options/RetinexFormer_LOL_v1.yml
```

### What had to be answered

The wizard asked 2 question(s): 2 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/retinexformer/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/retinexformer/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys, types, os; m = types.ModuleType('basicsr'); m.__path__ = [os.path.abspath('basicsr')]; sys.modules['basicsr'] = m"]` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Train/target) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Train/input) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Test/target) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Test/input) | `layout` | `{"images": 16, "ext": ".png"}` | not asked: the wizard was sure and used what it detected |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `1` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `384` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Train/target": "gt", "/path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Train/inp…` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/retinexformer/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/retinexformer/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Test/input (stand-in files added)
  /path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Test/target (stand-in files added)
  /path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Train/input (stand-in files added)
  /path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Train/target (stand-in files added)
used without asking (see the answers file): layout:/path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Test/target, layout:/path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Test/input, lq_scale, min_frame_size, target_key, input_key
Options/RetinexFormer_LOL_v1.yml: datasets.train.gt_size changed to 64: the delivery follows
2 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Train/target, /path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Test/target, /path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Train/input, /path/to/ddc_wizard_heldout/Retinexformer/data/LOLv1/Test/input)
Options/RetinexFormer_LOL_v1.yml: datasets.train.geometric_augs switched to False: changes the delivery
PASS  scale: declared 1 (Options/RetinexFormer_LOL_v1.yml: scale); target [128, 128], input [128, 128]
PASS  input: declared 'stored' (Options/RetinexFormer_LOL_v1.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  patch: declared 128 (Options/RetinexFormer_LOL_v1.yml: datasets.train.gt_size); all 6 stored sizes delivered as [128, 128]
PASS  Options/RetinexFormer_LOL_v1.yml: datasets.train.gt_size changed to 64: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (4 PASS); 10.6 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/retinexformer/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/retinexformer/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/retinexformer/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/retinexformer/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/retinexformer/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/retinexformer/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## hat

HAT · Image super-resolution · [XPixelGroup/HAT](https://github.com/XPixelGroup/HAT) at `1638a9a82258` · its folder: [loaders/hat/](../loaders/hat/README.md)

### The call

```bash
cd /path/to/HAT
python -m treatment_identity wizard --cwd . --answers ddc_hat.json --out ddc_out/hat \
    --follow-config -- python hat/train.py \
    -opt options/train/train_HAT_SRx2_from_scratch.yml
```

### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/hat/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/hat/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import basicsr.utils.matlab_functions as m, basicsr.utils.color_util as c; m.rgb2ycbcr = c.rgb2ycbcr  # moved there after basicsr 1.3.4.9…` | written by the person before the run |
| 1 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_HR_sub) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_bicx2_sub) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/Set5/GTmod2) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/Set5/LRbicx2) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/Set14/GTmod2) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/HAT/datasets/Set14/LRbicx2) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `2` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `128` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"gt"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"lq"` | not asked: the wizard was sure and used what it detected |
| — | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_HR_sub": "gt", "/path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_bicx2_sub": "lq"}` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/hat/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/hat/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_HR_sub (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_bicx2_sub (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/Set14/GTmod2 (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/Set14/LRbicx2 (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/Set5/GTmod2 (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/datasets/Set5/LRbicx2 (stand-in files added)
  /path/to/ddc_wizard_heldout/HAT/experiments/train_HAT_SRx2_from_scratch_archived_20261103_154312
  /path/to/ddc_wizard_heldout/HAT/tb_logger/train_HAT_SRx2_from_scratch_archived_20261103_154312
used without asking (see the answers file): layout:/path/to/ddc_wizard_heldout/HAT/datasets/Set5/GTmod2, layout:/path/to/ddc_wizard_heldout/HAT/datasets/Set5/LRbicx2, layout:/path/to/ddc_wizard_heldout/HAT/datasets/Set14/GTmod2, layout:/path/to/ddc_wizard_heldout/HAT/datasets/Set14/LRbicx2, lq_scale, min_frame_size, target_key, input_key
options/train/train_HAT_SRx2_from_scratch.yml: scale changed to 4: the delivery follows
options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot changed to False: the delivery follows
3 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_bicx2_sub, /path/to/ddc_wizard_heldout/HAT/datasets/DF2K/DF2K_HR_sub, /path/to/ddc_wizard_heldout/HAT/datasets/Set14/LRbicx2, /path/to/ddc_wizard_heldout/HAT/datasets/Set5/LRbicx2, /path/to/ddc_wizard_heldout/HAT/datasets/Set14/GTmod2, /path/to/ddc_wizard_heldout/HAT/datasets/Set5/GTmod2)
options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_hflip switched to False: changes the delivery
PASS  scale: declared 2 (options/train/train_HAT_SRx2_from_scratch.yml: scale); target [128, 128], input [64, 64]
PASS  input: declared 'stored' (options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.dataroot_lq); the stored checkerboard was delivered in all 8 draws
PASS  rotation: declared 'allowed' (options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot); 3 of 5 probes rotated
PASS  options/train/train_HAT_SRx2_from_scratch.yml: scale changed to 4: the delivery follows
PASS  options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.use_rot changed to False: the delivery follows
not required: the configuration states patch more than once, differently: [{'declared': 128, 'source': 'options/train/train_HAT_SRx2_from_scratch.yml: datasets.train.gt_size'}, {'declared': 64, 'source': 'options/train/train_HAT_SRx2_from_scratch.yml: network_g.img_size'}]
```


### What it wrote

Certificate: ✅ PASS (5 PASS); 11.5 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/hat/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/hat/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/hat/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/hat/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/hat/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/hat/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## edsr

EDSR · Image super-resolution · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at `8dba5581a750` · its folder: [loaders/edsr/](../loaders/edsr/README.md)

### The call

```bash
cd /path/to/EDSR-PyTorch/src
python -m treatment_identity wizard --cwd . --answers ddc_edsr.json --out ddc_out/edsr \
    --follow-config -- python main.py --model EDSR --scale 2 --patch_size 96 \
    --save edsr_baseline_x2 --reset --dir_data ../dataset
```

### What had to be answered

The wizard asked 5 question(s): 5 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/edsr/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/edsr/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR": "gt", "/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV…` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 3 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic) | `layout` | `{"names": ["X2"], "frames": 16, "template": "{:08d}x2", "ext": ".png"}` | **typed by the person** |
| 4 | Which entry of a dataset item is the target? | `target_key` | `1` | **typed by the person** |
| 5 | Which entry of a dataset item is the model input? | `input_key` | `0` | **typed by the person** |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `2` | not asked: found by the wizard and written to the answers file |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `96` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/edsr/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/edsr/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR (stand-in files added)
  /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic (stand-in files added)
command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000002x4.png'
command line: patch_size changed to 48: the delivery does not follow (observed None)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic, /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR)
N/A   scale: declared 2 (command line: scale); no stored input and target pair is delivered
SKIP  patch: declared 96 (command line: patch_size); no delivered size was read
SKIP  command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000002x4.png'
FAIL  command line: patch_size changed to 48: the delivery does not follow (observed None)
```


### What it wrote

Certificate: ❌ FAIL (1 FAIL, 1 N/A, 2 SKIP); 4.6 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/edsr/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/edsr/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/edsr/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/edsr/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/edsr/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/edsr/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## edsr_img

EDSR · Image super-resolution, images read on demand · [sanghyun-son/EDSR-PyTorch](https://github.com/sanghyun-son/EDSR-PyTorch) at `8dba5581a750` · its folder: [loaders/edsr_img/](../loaders/edsr_img/README.md)

### The call

```bash
cd /path/to/EDSR-PyTorch/src
python -m treatment_identity wizard --cwd . --answers ddc_edsr_img.json \
    --out ddc_out/edsr_img --follow-config -- python main.py --model EDSR --scale 2 \
    --patch_size 96 --save edsr_baseline_x2 --reset --dir_data ../dataset --ext img
```

### What had to be answered

The wizard asked 5 question(s): 5 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/edsr_img/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/edsr_img/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR": "gt", "/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV…` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 3 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic) | `layout` | `{"names": ["X2"], "frames": 16, "template": "{:08d}x2", "ext": ".png"}` | **typed by the person** |
| 4 | Which entry of a dataset item is the target? | `target_key` | `1` | **typed by the person** |
| 5 | Which entry of a dataset item is the model input? | `input_key` | `0` | **typed by the person** |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `2` | not asked: found by the wizard and written to the answers file |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `96` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/edsr_img/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/edsr_img/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR (stand-in files added)
  /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic (stand-in files added)
command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000000x4.png'
command line: patch_size changed to 48: the delivery follows
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic, /path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_HR)
PASS  scale: declared 2 (command line: scale); target [96, 96], input [48, 48]
PASS  patch: declared 96 (command line: patch_size); all 6 stored sizes delivered as [96, 96]
SKIP  command line: scale changed to 4: the run failed: FileNotFoundError: No such file: '/path/to/ddc_wizard_heldout/EDSR-PyTorch/dataset/DIV2K/DIV2K_train_LR_bicubic/X4/00000000x4.png'
PASS  command line: patch_size changed to 48: the delivery follows
```


### What it wrote

Certificate: ⏭️ PARTIAL (3 PASS, 1 SKIP); 10.5 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/edsr_img/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/edsr_img/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/edsr_img/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/edsr_img/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/edsr_img/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/edsr_img/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## mimounet

MIMO-UNet · Deblurring · [chosj95/MIMO-UNet](https://github.com/chosj95/MIMO-UNet) at `5c580135ed1c` · its folder: [loaders/mimounet/](../loaders/mimounet/README.md)

### The call

```bash
cd /path/to/MIMO-UNet
python -m treatment_identity wizard --cwd . --answers ddc_mimounet.json \
    --out ddc_out/mimounet --follow-config -- python main.py --model_name MIMO-UNet \
    --mode train --data_dir dataset/GOPRO
```

### What had to be answered

The wizard asked 6 question(s): 6 answered by the person typing, 0 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/mimounet/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/mimounet/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | `{"/path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/sharp": "gt", "/path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/blur":…` | **typed by the person** |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/sharp) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 3 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/blur) | `layout` | `{"images": 16, "ext": ".png"}` | **typed by the person** |
| 4 | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | **typed by the person** |
| 5 | Which entry of a dataset item is the target? | `target_key` | `1` | **typed by the person** |
| 6 | Which entry of a dataset item is the model input? | `input_key` | `0` | **typed by the person** |
| — | How many times smaller is the stored input than the target? | `lq_scale` | `1` | not asked: found by the wizard and written to the answers file |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/mimounet/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/mimounet/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/blur (stand-in files added)
  /path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/sharp (stand-in files added)
0 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/sharp, /path/to/ddc_wizard_heldout/MIMO-UNet/dataset/GOPRO/train/blur)
```


### What it wrote

Certificate: ➖ INCONCLUSIVE (); 15.7 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/mimounet/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/mimounet/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/mimounet/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/mimounet/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/mimounet/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/mimounet/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## srcnn

SRCNN · Image super-resolution · [yjn870/SRCNN-pytorch](https://github.com/yjn870/SRCNN-pytorch) at `064dbaac0985` · its folder: [loaders/srcnn/](../loaders/srcnn/README.md)

### The call

```bash
cd /path/to/SRCNN-pytorch
python -m treatment_identity wizard --cwd . --answers ddc_srcnn.json --out ddc_out/srcnn \
    --follow-config -- python train.py --train-file data/91-image_x3.h5 \
    --eval-file data/Set5_x3.h5 --outputs-dir outputs --scale 3 --lr 1e-4 \
    --batch-size 16 --num-epochs 400 --num-workers 8 --seed 123
```

### What had to be answered

The wizard asked 3 question(s): 1 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/srcnn/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/srcnn/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/ddc_wizard_heldout/SRCNN-pytorch/data/91-image_x3.h5) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 3 | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `33` | **typed by the person** |


**The run stopped with an error**:

```
  File "h5py/h5f.pyx", line 102, in h5py.h5f.open
IsADirectoryError: [Errno 21] Unable to synchronously open file (file read failed: time = Tue Nov  3 15:46:28 2026
, filename = 'data/91-image_x3.h5', file descriptor = 9, errno = 21, error message = 'Is a directory', buf = 0x7ffcef1625a8, total read size = 8, bytes this sub-read = 8, offset = 0)
```


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/srcnn/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/srcnn/results/created.wizard.txt):
  /path/to/ddc_wizard_heldout/SRCNN-pytorch/data/91-image_x3.h5 (stand-in files added)
Traceback (most recent call last):
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 196, in _run_module_as_main
    return _run_code(code, main_globals, None,
  File "<conda envs>/ddc_ext/lib/python3.10/runpy.py", line 86, in _run_code
    exec(code, run_globals)
  File "treatment_identity/wizard.py", line 1423, in <module>
    raise SystemExit(_main())
  File "treatment_identity/wizard.py", line 1199, in main
    adapter = connect(cwd, command, answers)
  File "treatment_identity/wizard.py", line 1124, in connect
    adapter.keys(dataset[0])
  File "/path/to/ddc_wizard_heldout/SRCNN-pytorch/datasets.py", line 12, in __getitem__
    with h5py.File(self.h5_file, 'r') as f:
  File "<conda envs>/ddc_ext/lib/python3.10/site-packages/h5py/_hl/files.py", line 564, in __init__
    fid = make_fid(name, mode, userblock_size, fapl, fcpl, swmr=swmr)
  File "<conda envs>/ddc_ext/lib/python3.10/site-packages/h5py/_hl/files.py", line 238, in make_fid
    fid = h5f.open(name, flags, fapl=fapl)
  File "h5py/_objects.pyx", line 56, in h5py._objects.with_phil.wrapper
  File "h5py/_objects.pyx", line 57, in h5py._objects.with_phil.wrapper
  File "h5py/h5f.pyx", line 102, in h5py.h5f.open
IsADirectoryError: [Errno 21] Unable to synchronously open file (file read failed: time = Tue Nov  3 15:46:28 2026
, filename = 'data/91-image_x3.h5', file descriptor = 9, errno = 21, error message = 'Is a directory', buf = 0x7ffcef1625a8, total read size = 8, bytes this sub-read = 8, offset = 0)
```


### What it wrote

| File | What it holds |
|---|---|
| [questions.wizard.json](../loaders/srcnn/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/srcnn/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/srcnn/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## dart

dart · its folder: [loaders/dart/](../loaders/dart/README.md)

### The call

```bash
cd /path/to/zDART/repo
python -m treatment_identity wizard --cwd . --answers ddc_dart.json --out ddc_out/dart \
    --follow-config -- python scripts/train.py +trainer.num_sanity_val_steps=0 '~logger'
```

### What had to be answered

The wizard asked 2 question(s): 0 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](../loaders/dart/answers.wizard.json); the person's own answers in [person.wizard.json](../loaders/dart/person.wizard.json).

| # | The wizard asks | Key | Answer | How it was answered |
|---|---|---|---|---|
| — | Python lines to run before the training command (such as a folder of extra packages) | `setup` | `["import sys; sys.path.insert(0, '/path/to/zDART/AbsoluteDegradation')"]` | written by the person before the run |
| 1 | Which folders hold the training data, and which stream does each hold ("gt" the target, "lq" a stored input)? | `data_roots` | its proposal | **Enter**: the person accepted what the wizard proposed |
| 2 | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/zDART/repo/data/REDS/train_sharp) | `layout` | its proposal | **Enter**: the person accepted what the wizard proposed |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/zDART/repo/data/synthetic_eval/degraded) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | This data folder does not exist here: what is its layout (clips, frames per clip, extension), or how many images does it hold? (/path/to/zDART/repo/data/synthetic_eval/gt) | `layout` | `{"clips": 4, "frames": 100, "ext": ".png", "template": "{:08d}"}` | not asked: the wizard was sure and used what it detected |
| — | The smallest picture side the loader accepts (the patch it crops), in target pixels | `min_frame_size` | `256` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the target? | `target_key` | `"clean"` | not asked: the wizard was sure and used what it detected |
| — | Which entry of a dataset item is the model input? | `input_key` | `"degraded"` | not asked: the wizard was sure and used what it detected |


### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](../loaders/dart/results/console.wizard.txt)):

```
created by this run (not removed; listed in studies/loaders/dart/results/created.wizard.txt):
  /path/to/zDART/repo/data/REDS/train_sharp (stand-in files added)
  /path/to/zDART/repo/data/synthetic_eval/degraded (stand-in files added)
  /path/to/zDART/repo/data/synthetic_eval/gt (stand-in files added)
used without asking (see the answers file): layout:/path/to/zDART/repo/data/synthetic_eval/degraded, layout:/path/to/zDART/repo/data/synthetic_eval/gt, min_frame_size, target_key, input_key
configs/train.yaml: data.crop_size changed to 128: the delivery follows
configs/train.yaml: data.num_frames changed to 3: the delivery follows
1 true/false setting(s) in the loader's part of the configuration (data folders: /path/to/zDART/repo/data/synthetic_eval/degraded, /path/to/zDART/repo/data/synthetic_eval/gt, /path/to/zDART/repo/data/REDS/train_sharp)
configs/train.yaml: data.preload switched to True: not observable: with this value the dataset loaded its data when it was built
PASS  patch: declared 256 (configs/train.yaml: data.crop_size); all 6 stored sizes delivered as [256, 256]
PASS  frames: declared 7 (configs/train.yaml: data.num_frames); 7 frame(s) per item
PASS  configs/train.yaml: data.crop_size changed to 128: the delivery follows
PASS  configs/train.yaml: data.num_frames changed to 3: the delivery follows
```


### What it wrote

Certificate: ✅ PASS (4 PASS); 55.0 s per run of the wizard.

| File | What it holds |
|---|---|
| [profile.wizard.md](../loaders/dart/results/profile.wizard.md) | what the loader delivers (readable) |
| [certificate.wizard.md](../loaders/dart/results/certificate.wizard.md) | the verdicts: configuration, contract, values changed, switches (readable) |
| [certificate.wizard.checks.csv](../loaders/dart/results/certificate.wizard.checks.csv) | one row per verdict |
| [questions.wizard.json](../loaders/dart/results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](../loaders/dart/results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](../loaders/dart/results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |

