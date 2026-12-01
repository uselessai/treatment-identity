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



### The wizard on this project, step by step

#### What had to be answered

The wizard asked 3 question(s): 1 answered by the person typing, 2 by pressing Enter to accept its proposal. The table also lists what was written before the run and what the wizard found without asking. All the answers are kept in [answers.wizard.json](answers.wizard.json); the person's own answers in [person.wizard.json](person.wizard.json).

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


#### What it printed at the end

What DDC printed after the project's own start-up messages (Python warnings left out; the whole output, with the profile, is in [console.wizard.txt](results/console.wizard.txt)):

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


#### What it wrote

| File | What it holds |
|---|---|
| [questions.wizard.json](results/questions.wizard.json) | every question and how it was answered |
| [console.wizard.txt](results/console.wizard.txt) | everything the run printed |
| [created.wizard.txt](results/created.wizard.txt) | what the run created in the project (stand-in data, copies); nothing was deleted |


## 3. Results

| Result | What it holds | Readable report |
|---|---|---|
| [questions.wizard.json](results/questions.wizard.json) | every question the wizard asked, and how it was answered |  |
| [console.wizard.txt](results/console.wizard.txt) | everything the wizard printed |  |
| [created.wizard.txt](results/created.wizard.txt) | what the wizard created in the project (nothing was deleted) |  |


## 4. Its rows in the tables of the studies


**Study 5: projects held out from the wizard's development**, from [W_heldout.csv](../../data_1.14.0/W_heldout.csv):

| configuration | profile | person_loader | person_layout_absent_data | wizard_seconds_per_run | configured_met | configured_not_met | changed_followed | changed_not_followed |
|---|---|---|---|---|---|---|---|---|
| Options | not written | 1 | 0 |  | 0 |  | 0 |  |

