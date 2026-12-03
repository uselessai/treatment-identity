# Instructions for AI coding assistants

You have been asked to run DDC (the data-delivery checker in this repository)
on someone else's project and produce its report. DDC checks what a training
data loader actually delivers to the model against what the project declares.
It trains nothing, needs no GPU and needs none of the project's real data.

The person usually gives you: the folder of their project, the Python
environment it runs in, the training command, and what their paper or README
says the training data are. If any of these is missing, ask for it before you
start; do not guess the training command or the requirements.

Read these first, in this order:
[docs/GETTING_STARTED.md](docs/GETTING_STARTED.md),
[docs/CONTRACTS.md](docs/CONTRACTS.md),
[examples/TEMPLATE_adapter.py](examples/TEMPLATE_adapter.py),
[docs/COMMAND_LINE.md](docs/COMMAND_LINE.md).
The worked adapters in `studies/adapters/` and the per-project pages in
`studies/loaders/<name>/README.md` show real cases.

## Rules

These are not style preferences. Breaking any of them makes the report wrong
or harms the person's project.

1. **Do not modify the project.** Do not edit, move or delete any of its files.
   Put everything you write (adapter, contract, answers, outputs) in a separate
   folder, `ddc_work/` next to the project unless the person says otherwise.
   Run the wizard on a **copy** of the project's code (without its data
   folders), never on the original: the training script may write or clean
   files before it builds its loader.

2. **Use the project's own environment.** Install DDC there
   (`pip install -e <this repository>`) and run
   `python -m treatment_identity selftest`. If it does not end with
   `SELF-TEST PASSED`, stop and report the output. If the person does not want
   anything installed in that environment, run DDC from the clone instead,
   with `PYTHONPATH=<this repository>` (its dependencies, NumPy, OpenCV,
   jsonschema and PyYAML, must then already be there).

3. **The contract states what the project declares, never what DDC observed.**
   Every requirement in `contract.yml` must come from a source the person can
   check: their paper, README, configuration file or their own answer. Write
   that source as a YAML comment on the line (`# README, "Training" section`).
   If you do not know a requirement, leave it out and say so; do not fill it in
   from the profile. **Never change the contract after seeing the results**
   to make a verdict pass. A contract fitted to the observation checks nothing.

4. **Do not make failures go away.** A `FAIL` is a finding. Do not change the
   adapter, the contract, the answers or the project to turn it into a `PASS`.
   If you believe a `FAIL` comes from your own adapter (wrong entry taken as
   input, wrong folder), fix the adapter, rerun, and report both runs and why.

5. **Build the loader the way the training script does.** Read the training
   command, then the configuration it loads, then the code that builds the
   training dataset. Use the project's original class or functions, imported,
   never copied or rewritten. Use the configuration's values. If the project
   prepares data with separate functions instead of a class, call them in
   `sample` **in the order the training script calls them**, and cite the file
   and lines of the training script that give that order in a comment.

6. **Stop and ask when the data preparation has no name.** If the preparation
   is written inline inside the training loop (no class or function that
   builds one item), DDC cannot reach it. Tell the person, show the lines,
   and propose the smallest change that moves them into a function. Do not
   apply that change without their explicit consent, and if they agree, apply
   it in their project only, not in a copy that DDC alone would see.

7. **Nothing heavy.** Do not train, do not download datasets or weights, do
   not use a GPU. A DDC run takes seconds to a few minutes on a CPU.

## Procedure

1. **Find the loader.** From the training command, locate the code that builds
   the *training* dataset and one item of it (`__getitem__`, a generator, a
   `tf.data` pipeline, a function). Note the framework (PyTorch, TensorFlow,
   JAX, plain NumPy).

2. **Choose how to connect.**
   - **Wizard**: the project is PyTorch, its training script creates a
     `torch.utils.data.DataLoader`, and it reads images, videos or ZIPs of
     frames from folders. No code to write.
   - **Adapter**: anything else (TensorFlow, Keras, JAX, HDF5 or LMDB data,
     datasets that read everything when built), or when the wizard cannot reach
     the loader. Copy `examples/TEMPLATE_adapter.py` to `ddc_work/` and fill in
     its TODOs.

3. **Write the contract.** `python -m treatment_identity requirements --template`
   prints every requirement with its values. Keep only those you have a source
   for (rule 3).

4. **Run.**
   - Wizard, from the copy of the project:
     ```bash
     python -m treatment_identity wizard --cwd <copy> --answers ddc_work/answers.json \
         --out ddc_work/out --follow-config --contract ddc_work/contract.yml \
         -- <training command, exactly as the person runs it>
     ```
     Without a terminal, the wizard stops with exit status 2 and prints a
     question. Answer it in `ddc_work/answers.json` (`"detected"` accepts its
     proposal) only when the answer follows from the code, the configuration
     or a listing of the project's data folders; otherwise ask the person.
     The key of each answer is the one the question names; for a data folder
     the copy does not have, it is `layout:<absolute path of that folder>`,
     e.g. `{"layout:/abs/copy/data/gt": {"clips": 2, "frames": 20, "ext": ".png"}}`.
     These answers only tell DDC how to lay out its stand-in files; they are
     not requirements and rule 3 does not apply to them. Keep a note of each
     answer and where it came from.
   - Adapter:
     ```bash
     python -m treatment_identity profile --adapter ddc_work/my_adapter.py:MyAdapter --out ddc_work/out
     python -m treatment_identity check   --adapter ddc_work/my_adapter.py:MyAdapter \
         --contract ddc_work/contract.yml --out ddc_work/out
     ```
   Exit status: 0 all requirements met, 1 at least one `FAIL`, 2 a usage or
   contract error (read the message and fix your input, not the project).

5. **Report back to the person**, in plain words:
   - where the report is (`ddc_work/out/*.md`) and the step-by-step record
     (`*.trace.md`);
   - how DDC was connected (wizard or adapter), which class or functions of
     their project it used, and the file and line where the training script
     uses them;
   - each requirement of the contract with its source, and its verdict;
   - every `FAIL`, `UNDECLARED` or `SKIP`, explained with the evidence the
     report gives (what was declared, what was observed);
   - every answer you gave the wizard and why;
   - what could not be checked, and why.

   Remind the person that the adapter and the contract you wrote are part of
   what was checked: they should read both before trusting the verdicts.
