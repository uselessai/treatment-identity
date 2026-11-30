# Validating the checks by mutation

Each row is a copy of `toy_project/data.py` with one line changed. Every copy is checked against the same requirements (`contract.yml`, plus distinct colour channels). A good check fails on the copy that breaks its property, and on no other; the unchanged loader passes everything.

Files: [mutants.csv](mutants.csv) · each copy's code, certificate and report in `mutants/<copy>/`.

| Copy | What the changed line does | Must fail | Failed | Result | Report |
|---|---|---|---|---|---|
| `original` | the loader as it is (control: everything must pass) | `nothing` | `nothing` | ✅ as expected | [report](mutants/original/certificate.md) |
| `frozen_window` | draws a start position, then always returns the first frames | `requirement:window` | `requirement:window` | ✅ as expected | [report](mutants/frozen_window/certificate.md) |
| `made_input` | ignores the stored input and blurs the ground truth instead | `requirement:input` | `requirement:input` | ✅ as expected | [report](mutants/made_input/certificate.md) |
| `reshape` | resizes the whole picture to the patch instead of cropping it | `requirement:content` | `requirement:content` | ✅ as expected | [report](mutants/reshape/certificate.md) |
| `no_rescale` | forgets to divide by 255: values in [0, 255] | `requirement:value_range` | `requirement:value_range` | ✅ as expected | [report](mutants/no_rescale/certificate.md) |
| `fixed_frames` | ignores the configured number of frames | `requirement:frames` | `requirement:frames` | ✅ as expected | [report](mutants/fixed_frames/certificate.md) |
| `grey` | turns every frame grey and copies it to three channels | `channel_content` | `channel_content` | ✅ as expected | [report](mutants/grey/certificate.md) |

## The changed lines

- `frozen_window`: `window = names[start:start + self.num_frame]  ->  window = names[:self.num_frame]`
- `made_input`: `lq = [cv2.imread(str(self.lq_root / clip / n)) for n in window]  ->  lq = [cv2.GaussianBlur(f, (5, 5), 2) for f in gt]`
- `reshape`: `gt, lq = ([f[top:top + p, left:left + p] for f in s] for s in (gt, lq))  ->  gt, lq = ([cv2.resize(f, (p, p)) for f in s] for s in (gt, lq))`
- `no_rescale`: `return torch.from_numpy(a.copy()).permute(0, 3, 1, 2).float() / 255.0  ->  return torch.from_numpy(a.copy()).permute(0, 3, 1, 2).float()`
- `fixed_frames`: `self.num_frame = opt["num_frame"]  ->  self.num_frame = 3`
- `grey`: `a = np.stack(frames)[..., ::-1]  ->  a = np.stack(frames).mean(axis=-1, keepdims=True).repeat(3, axis=-1)`
