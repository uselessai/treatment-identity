# Running DDC with an AI coding assistant

An AI coding assistant that can read files and run terminal commands (Claude
Code, Codex CLI, Cursor's agent, Gemini CLI, Aider or similar) can connect DDC
to your project and run it for you. The instructions it follows are in
[AGENTS.md](../AGENTS.md) at the root of this repository. That file sets the
rules that keep the result meaningful: your project is not modified, the
requirements come from what you declare and not from what DDC observes, and
failures are reported instead of being made to pass.

## What you need

* This repository, cloned somewhere on your machine:
  `git clone https://github.com/uselessai/treatment-identity.git`
* Your project, installed and working in its Python environment (DDC builds
  your loader, so it needs what your training script needs to start). Your
  data, a GPU and trained weights are **not** needed.
* Your training command, exactly as you run it.
* What your paper or README says the training data are: frames per item, patch
  size, whether the degraded input is stored or made on the fly, value range,
  augmentations... These become the requirements DDC checks. Without them you
  still get the profile (what the loader delivers), but no verdicts.

## The prompt

Open the assistant in a folder that contains both your project and the DDC
clone (or give it access to both), and paste this, with the parts in angle
brackets filled in:

```text
I want to check the training data loader of my project with DDC, the
data-delivery checker.

- DDC is cloned at: <path to treatment-identity>
  Read <path to treatment-identity>/AGENTS.md first and follow its rules.
- My project is at: <path to your project>
- It runs in this Python environment: <e.g. "conda activate myenv">
- I train it with this command, from the project folder:
  <e.g. python train.py -opt options/train.yml>
- What my paper/README declares about the training data:
  <e.g. "5 consecutive frames per item, windows sampled anywhere in the clip,
  256x256 random crops, degraded input generated on the fly, values in [0, 1],
  horizontal flips">
  (If you leave this out: "read it from my README and configuration and ask me
  before using it.")

Write everything in a ddc_work folder next to my project, do not change my
project, and when you finish tell me where the report is and explain every
verdict in plain words.
```

You do not choose between the wizard and an adapter, and you write no code:
the assistant reads your project, decides how to connect DDC, and writes the
adapter itself when one is needed.

### The shortest prompt

If you would rather fill in nothing, the assistant can find the environment,
the training command and the declared requirements on its own:

```text
Run DDC (cloned at <path to treatment-identity>) on my project at
<path to your project>, following <path to treatment-identity>/AGENTS.md.
Find the training command and environment in my README, and take the
requirements from my README, configuration and paper (<path to the PDF>,
if you have it), quoting the sentence each one comes from. Tell me where
the report is and explain every verdict in plain words.
```

What it cannot know is whether those sentences are what you meant to claim:
the requirements are what the delivery is compared against, so read the
contract it writes (each line quotes its source) before trusting a verdict.

## What you get

In `ddc_work/out/`:

* `profile.md`: what the loader delivered (shapes, value range, channels,
  whether the input was read or built, the frame window, the operations and
  their order).
* `certificate.md` and `certificate.checks.csv`: a verdict for each
  requirement, with what was declared, what was observed and the evidence.
* `*.trace.md`: the step-by-step record of the run (what DDC asked the loader
  for, what came back, the files opened).

[READING_THE_RESULTS.md](READING_THE_RESULTS.md) explains each part.

## What to check before trusting the result

The assistant writes two things that are themselves part of the check. Read
them:

1. **The adapter** (`ddc_work/*_adapter.py`), if one was needed. It must import
   your own class or functions, build them with your configuration's values,
   and take the right entry of each item as the input and as the target. If
   your data preparation is a set of functions rather than a class, the
   adapter calls them in an order it copied from your training script: check
   that order against the lines it cites.
2. **The contract** (`ddc_work/contract.yml`). Each requirement should say
   where it comes from. A requirement whose source you do not recognise, or
   that simply repeats what the profile shows, checks nothing.

If the assistant tells you that your data preparation is written inside the
training loop with no function to call, DDC cannot reach it until those lines
are moved into a function. The assistant should propose that change and wait
for you to accept it.

## Which projects work

| Your project | How the assistant connects DDC |
|---|---|
| PyTorch, training script creates a `DataLoader`, data in folders of images, videos or ZIPs | the wizard: no code written |
| PyTorch with HDF5/LMDB data, or a dataset that reads everything when it is built | an adapter |
| TensorFlow, Keras, JAX, plain NumPy | an adapter (the wizard needs PyTorch) |
| data preparation written inline in the training loop | not reachable until it is moved into a function |

DDC fixes the seeds of Python, NumPy and PyTorch. A loader that draws its
random numbers from another library (TensorFlow's `tf.random`,
albumentations' own generator) will show different items for the same seed in
the profile's `repeat` part; an adapter can seed that library itself in
`build`.
