# Contributing

[Home](README.md)

Start with a question a new reader might ask. A clearer example, a reproducible calculation and a small code change are all useful contributions.

- Put calculator code and its tests in [SAMcalc](SAMcalc/).
- Put coordination code and its tests in [Duck](Duck/).
- Put runnable teaching examples in [examples](examples/). Include a question, command, expected answer and explanation.
- Put background material in [docs](docs/). Define a technical word when you first use it.

## Sharing contributions

Contribute work you have the right to share under the [terms for that material](LICENSING.md). Identify any third-party material and include its source and applicable terms.

## Check a change

From the repository root on Linux with Python 3.12, run

```sh
(cd SAMcalc && python3 -B -m unittest discover -s tests)
python3 -I -B SAMcalc/samcalc_v3_0.py --verify
python3 examples/first-investigation/measure.py
python3 examples/first-investigation/demo.py
```

These checks run locally without a model account. Describe what changed, what you tested and how a reader can reproduce it. If a calculation failed, include the smallest input that shows the problem.

## Keep research work separate

Use `local/` for private experiments. Leave run folders, transcripts, credentials, resource profiles and machine-specific settings out of contributions. Check the staged file list and diff before committing. Use invented inputs or public data you have permission to share.

## Build all three editions

Use Python 3.12 on Linux with pip, setuptools 64+ and wheel installed. From a fresh checkout with an empty dist folder, run

```sh
python3 -m pip wheel . --no-index --no-deps --no-build-isolation -w dist
python3 tools/build_portable.py
python3 dist/Duck-Essential-0.3.0.pyz demo
python3 -B Duck/tests/test_essential.py
python3 -B Duck/tests/test_editions.py
python3 -B Duck/tests/test_exchange.py
```

The portable application takes its code from the wheel. The tests use a local scripted CLI stand-in, including during sign-in and investigation checks. To exercise an installed command instead of the source, set `TEST_DUCK` to its absolute path before running the tests.
