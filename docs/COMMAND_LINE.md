# The command line

Everything DDC does can be run from a terminal, with no script of your own:

```bash
python -m treatment_identity <command> [options]      # from a clone, or once installed
treatment-identity <command> [options]                # the same, once installed with pip
```

| Command | What it does | You give it |
|---|---|---|
| `profile` | describes what a loader delivers: no requirement, no verdict | an adapter |
| `check` | judges the loader against the requirements of a contract file; exit status 1 if one is contradicted | an adapter and a contract |
| `wizard` | the same through the project's own training command, with no adapter | the training command |
| `report` | writes the readable report of a JSON written earlier | JSON files |
| `selftest` | checks that DDC's checks discriminate in this environment | nothing |
| `requirements` | lists every requirement a contract can declare; `--template` writes a contract to fill in | nothing |

Every run writes the record (`<name>.json`), its report (`<name>.md`) and what
DDC did, step by step (`<name>.trace.md`); a check also writes
`<name>.checks.csv`. Each report ends with **how to run it again**: the exact
command and the folder it ran from.

## Try it in five minutes

From a clone of the repository (`git clone https://github.com/uselessai/treatment-identity.git`
and `cd treatment-identity`), in an environment with NumPy, OpenCV, PyTorch and PyYAML:

```bash
# 1. DDC works here?                                      ends with SELF-TEST PASSED
python -m treatment_identity selftest

# 2. what the small example loader delivers               writes ddc_out/profile.md
python -m treatment_identity profile --adapter examples/toy_adapter.py

# 3. against requirements it meets                        exit status 0
python -m treatment_identity check --adapter examples/toy_adapter.py \
    --contract examples/contract.yml --strict --out ddc_out/pass

# 4. against requirements it does not meet                exit status 1: FAIL
python -m treatment_identity check --adapter examples/toy_adapter.py \
    --contract examples/contract_wrong.yml --out ddc_out/fail
echo $?

# 5. with no adapter: the project's own training command
cd examples/toy_project && python make_data.py && cd ../..
python -m treatment_identity wizard --cwd examples/toy_project --answers ddc_out/answers.json \
    --contract examples/contract_wizard.yml --follow-config --out ddc_out/wizard \
    -- python train.py -opt options.yml
```

Then open `ddc_out/pass/certificate.md`, `ddc_out/fail/certificate.md` and
their `.trace.md`. The same steps, with their outputs already written, are in
[`examples/06_command_line.sh`](../examples/06_command_line.sh) and
[`examples/sample_output/cli/`](../examples/sample_output/cli/).

## The article's projects

[`studies/COMMANDS.md`](../studies/COMMANDS.md) gives the command lines of every
loader of the article: through its adapter (`profile`, and `check` with the
requirements of Study 4), and through its own training command (`wizard`),
with what the study obtained.

## On your own project

```bash
# copy the template next to your project and fill in its four TODOs
cp examples/TEMPLATE_adapter.py my_adapter.py

# what your loader delivers
python -m treatment_identity profile --adapter my_adapter.py:MyAdapter --out ddc_out

# your requirements (every one, with its values: docs/CONTRACTS.md;
# "python -m treatment_identity requirements --template" prints one to fill in), e.g.
cat > contract.yml <<'EOF'
requirements:
  frames: 5
  window: moves
  input: stored
  content: crop
  value_range: [0, 1]
  channels: 3
EOF
python -m treatment_identity check --adapter my_adapter.py:MyAdapter --contract contract.yml --out ddc_out

# or with no adapter, through your training command
python -m treatment_identity wizard --cwd /path/to/project --answers ddc.json --out ddc_out \
    -- python train.py -opt options/train.yml
```

In a CI job, `check` fails the job when a requirement is contradicted:

```bash
python -m treatment_identity check --adapter my_adapter.py --contract contract.yml --out ci/ddc || exit 1
```

## Exit status

| Command | 0 | 1 | 2 |
|---|---|---|---|
| `check` | no requirement contradicted | at least one `FAIL` | the contract has a problem, or the loader could not be run |
| `wizard` | done | — | a question needs an answer (it is printed; add it to the answers file and run again) |
| `selftest` | the checks discriminate | at least one check did not | — |

## Environment variables

| Variable | Effect |
|---|---|
| `DDC_TRACE=0` | record no steps (no `.trace.md`) |
| `DDC_TRACE_IMAGES=0` | record the steps without thumbnails |
| `DDC_REPORT_SELFTEST=0` | write reports without running the self-test |

## The help of every command

These are printed by the commands themselves (`--help`).

### `python -m treatment_identity --help`

```
usage: python -m treatment_identity [-h] [--version] <command> ...

DDC, the data-delivery checker: what does a training data loader deliver,
and does it meet what the experiment requires?

commands:
  profile    describe what a loader delivers (no requirement, no verdict)
  check      judge a loader against the requirements of a contract file
  wizard     connect through the project's own training command, no adapter
  report     write the readable report of a JSON written earlier
  selftest   check that DDC's checks discriminate in this environment
  requirements  every requirement a contract can declare, with its values (--template: a contract to fill in)

Every run writes JSON (the record), a Markdown report next to it (<name>.md)
and what DDC did, step by step (<name>.trace.md).

examples:
  python -m treatment_identity profile --adapter my_adapter.py:MyAdapter
  python -m treatment_identity check --adapter my_adapter.py:MyAdapter --contract contract.yml
  python -m treatment_identity wizard --cwd /path/to/project -- python train.py -opt options.yml
  python -m treatment_identity report out/certificate.json
  python -m treatment_identity selftest
  python -m treatment_identity requirements --template > contract.yml

  python -m treatment_identity <command> --help     help and examples of one command

positional arguments:
  <command>
    profile     describe what a loader delivers (no requirement, no verdict)
    check       judge a loader against the requirements of a contract file
    wizard      connect through the project's own training command, no adapter
    report      write the readable report of a JSON written earlier
    requirements
                every requirement a contract can declare, with its values
    selftest    check that DDC's checks discriminate in this environment

options:
  -h, --help    show this help message and exit
  --version     show program's version number and exit
```

### `profile --help`

```
usage: python -m treatment_identity profile [-h] --adapter FILE.py[:Class] | module:Class
                                            [--adapter-args JSON] [--out OUT] [--name NAME]

Describe what a loader delivers: shapes, value ranges, channels, frame window, whether the input is read or made, crop/rescale/reshape, operations. No requirement and no verdict.

options:
  -h, --help            show this help message and exit
  --adapter FILE.py[:Class] | module:Class
                        the adapter: a Python file and the class in it (the class may be omitted
                        when the file has only one), or an importable module and class
  --adapter-args JSON   keyword arguments for the adapter class, as JSON, e.g. '{"root":
                        "/data/repo"}'
  --out OUT             folder for the results (default: ddc_out)
  --name NAME           file name of the results, without extension (default: profile)

examples:
  # the adapter class MyAdapter in the file my_adapter.py
  python -m treatment_identity profile --adapter my_adapter.py:MyAdapter

  # the only adapter class in a file, results in another folder
  python -m treatment_identity profile --adapter examples/toy_adapter.py --out results/toy

  # an adapter that takes arguments, and an importable module instead of a file
  python -m treatment_identity profile --adapter my_project.ddc:MyAdapter --adapter-args '{"root": "/data/repo"}'

writes <out>/<name>.json, <name>.md (the report) and <name>.trace.md (step by step)
```

### `check --help`

```
usage: python -m treatment_identity check [-h] --adapter FILE.py[:Class] | module:Class
                                          [--adapter-args JSON] [--out OUT] --contract CONTRACT
                                          [--strict] [--name NAME]

Describe what a loader delivers and judge it against every requirement of a contract file; write a certificate with its report.

options:
  -h, --help            show this help message and exit
  --adapter FILE.py[:Class] | module:Class
                        the adapter: a Python file and the class in it (the class may be omitted
                        when the file has only one), or an importable module and class
  --adapter-args JSON   keyword arguments for the adapter class, as JSON, e.g. '{"root":
                        "/data/repo"}'
  --out OUT             folder for the results (default: ddc_out)
  --contract CONTRACT   YAML or JSON file of requirements
  --strict              also run the checks that use their own fixtures (frame window; value range
                        with the 0/255 anchors; distinct colour channels), for the requirements
                        declared
  --name NAME           file name of the results, without extension (default: certificate)

the contract is a YAML (or JSON) file of requirements (every one, with its values:
python -m treatment_identity requirements; guide: docs/CONTRACTS.md), for example:

  requirements:
    frames: 5             # frames per item
    window: moves         # 'moves' or 'fixed'
    input: stored         # 'stored' (read from disk) or 'made' (built by the loader)
    content: crop         # 'crop', 'rescale' or 'reshape'
    value_range: [0, 1]
    channels: 3
    patch: 128            # side of the delivered GT, or [height, width]
    operator_order: random   # needs an adapter with a CallRecorder
    operations: {sharpen: 1} # times per delivered frame

examples:
  python -m treatment_identity check --adapter my_adapter.py:MyAdapter --contract contract.yml

  # also run the checks with their own fixtures: frame window, value range with the
  # 0/255 anchors, distinct colour channels
  python -m treatment_identity check --adapter examples/toy_adapter.py --contract examples/contract.yml --strict

  # in a CI job: exit status 1 if any requirement is contradicted
  python -m treatment_identity check --adapter my_adapter.py --contract contract.yml --out ci/ddc || exit 1

exit status: 0 no requirement contradicted, 1 at least one FAIL, 2 the contract has a problem or the loader could not be run
writes <out>/<name>.json, <name>.md, <name>.checks.csv and <name>.trace.md
```

### `wizard --help`

```
usage: python -m treatment_identity wizard [-h] --cwd CWD [--answers ANSWERS] [--out OUT]
                                           [--profile PROFILE] [--contract CONTRACT]
                                           [--certificate CERTIFICATE] [--follow-config]
                                           ...

Connect DDC to a loader without writing an adapter.

The wizard runs the project's own training command, stops it when the training
``DataLoader`` is created, and keeps the dataset that the project built from
its own configuration. The data the dataset reads are replaced at read time:
every image file under a data folder is served from the current DDC fixture,
so the project's paths, file lists, option names and framework need no
translation, and none of the user's own pixels are read. What it cannot work
out, it asks; the answers are kept in a JSON file so that the next run asks
nothing.

    python -m treatment_identity.wizard --cwd <project> --answers ddc.json \
        -- python train.py -opt options/train.yml

A question without an answer is printed with what the wizard detected, and the
run stops with exit status 2 until the answer is added.

positional arguments:
  command

options:
  -h, --help            show this help message and exit
  --cwd CWD             the project's folder (where you run its training)
  --answers ANSWERS     file where the answers are kept, so that the next run asks nothing
                        (default: ddc_wizard.json)
  --out OUT             folder for everything DDC writes: profile.json (what the loader delivers)
                        and certificate.json (a verdict for every requirement), each with its
                        report (.md) and what DDC did, step by step (.trace.md)
  --profile PROFILE     write the loader profile to this file instead (and its report next to it)
  --contract CONTRACT   requirements to add to, or replace, those the configuration states
  --certificate CERTIFICATE
                        write the certificate to this file instead: the profile, and a verdict for
                        every requirement
  --follow-config       change each value the configuration states for the loader, and check that
                        the delivery follows it

after the options, -- and the training command exactly as you run it in the project's folder.

examples:
  # everything into one folder: profile.json and certificate.json (the requirements
  # the configuration states, judged), each with its report (.md) and its trace
  python -m treatment_identity wizard --cwd /path/to/project --answers ddc.json --out ddc_out \
      -- python train.py -opt options/train.yml

  # with a contract for what the configuration does not state, and checking that
  # the delivery follows each configured value when it is changed
  python -m treatment_identity wizard --cwd /path/to/project --answers ddc.json --out ddc_out \
      --contract contract.yml --follow-config -- python train.py -opt options/train.yml

  # a project configured on the command line
  python -m treatment_identity wizard --cwd /path/to/Zero-DCE_code --answers zerodce.json \
      --out ddc_out -- python lowlight_train.py --lowlight_images_path data/train_data/

  # only the profile, to a file of your choice (--profile and --certificate name each file)
  python -m treatment_identity wizard --cwd /path/to/project --profile profile.json \
      -- python train.py

questions: what the wizard cannot read it asks in the terminal (Enter accepts its proposal);
without a terminal it stops with exit status 2 and prints the question: add the answer to
the answers file ("detected" accepts the proposal) and run again.
```

### `requirements --help`

```
usage: python -m treatment_identity requirements [-h] [--template]

List every requirement a contract can declare: its values, how DDC judges it and the ways of connecting that can judge it.

options:
  -h, --help  show this help message and exit
  --template  print a commented contract to fill in

examples:
  python -m treatment_identity requirements
  python -m treatment_identity requirements --template > contract.yml
```

### `report --help`

```
usage: python -m treatment_identity report [-h] files [files ...]

Write <name>.md (and <name>.checks.csv for a certificate) next to profile or certificate JSON files written earlier.

positional arguments:
  files       profile or certificate JSON files

options:
  -h, --help  show this help message and exit

examples:
  python -m treatment_identity report out/certificate.json
  python -m treatment_identity report studies/loaders/*/results/*.json
```

### `selftest --help`

```
usage: python -m treatment_identity selftest [-h]

A reference loader must pass every delivery check, six loaders with one introduced defect each must fail exactly their own check, and separability and geometry must tell equal from different.

options:
  -h, --help  show this help message and exit

example:
  python -m treatment_identity selftest     # ends with SELF-TEST PASSED
```
