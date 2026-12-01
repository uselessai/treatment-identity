# srcnn: SRCNN

Image super-resolution · Study 5 (held out) · [yjn870/SRCNN-pytorch](https://github.com/yjn870/SRCNN-pytorch) at commit `064dbaac0985`

Everything DDC used and wrote for this loader: what it must deliver, how DDC was connected, the commands to run it again, and the results. The results are those of DDC 1.14.0, the release the article's studies were run with.

## 1. What it must deliver

No contract was written for this loader: DDC described what it delivers (the profile, with no verdict) and, through the wizard, judged the requirements its own configuration states. How to write one: [docs/CONTRACTS.md](../../../docs/CONTRACTS.md).


## 2. How DDC was connected, and the commands to run it again

**Through its training command (wizard).** In the folder the project trains from, environment: `ddc_ext`:

```bash
cd /path/to/SRCNN-pytorch
python -m treatment_identity wizard --cwd . --answers ddc_srcnn.json --follow-config \
    --profile ddc_out/srcnn/profile.json --certificate ddc_out/srcnn/certificate.json \
    -- python train.py --train-file data/91-image_x3.h5 --eval-file data/Set5_x3.h5 \
    --outputs-dir outputs --scale 3 --lr 1e-4 --batch-size 16 --num-epochs 400 \
    --num-workers 8 --seed 123
```

The answers of the study: [answers.wizard.json](answers.wizard.json).
 Its training data are one HDF5 file, for which the wizard has no stand-in: no profile.



## 3. Results

| Result | What it holds | Readable report |
|---|---|---|
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| Options | not written | 1 | 0 |  | 0 |  | 0 |  |

