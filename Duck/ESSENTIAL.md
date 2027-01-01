# Duck Essentials 1.3.0

Run `duck` to open the interactive calculator. Try `help`, `guess 30`, or `guide save`. See the [interface and local DI walkthrough](../README.md#duck-essentials-040). Use `duck --help` for the runner and `duck ui --help` for calculator options.

Duck gives several workers the same question, lets them share findings and collects their reports. Each worker is a **peer**. SAMcalc is the numerical calculator available to each peer.

Start with the example. You need a Linux machine with Python 3.12 or newer. The example uses two short programs as peers. It runs offline without signing in or spending model credits.

## Choose how to run it

**One file.** In the folder containing the download, run

```sh
python3 Duck-Essential-1.3.0.pyz demo
```

For any command below, replace `duck` with `python3 Duck-Essential-1.3.0.pyz`. You can move or delete the file. Your saved investigations stay in your workspace.

**Installed commands.** If you have Python's venv and pip available, create a dedicated environment so your other tools keep their names.

```sh
python3 -m venv .duck-env
. .duck-env/bin/activate
python3 -m pip install --no-index ./sam_duck-1.3.0-py3-none-any.whl
duck demo
```

The wheel also installs `sam-duck` and `samcalc`. Activate the environment in each new terminal. Run `deactivate` to leave it. If your machine lacks venv or pip, use the single file.

## What just happened?

On a wheel with 54 positions, moving 27 steps forward or backward lands at position 27. A second dial turns a quarter revolution at each step. It points in opposite directions for these two journeys.

Peer ONE shows the two journeys. Peer TWO checks all 81 four-digit records. The line **All 81 records recovered** means that the wheel and the second dial together distinguished every record. Duck prints both reports and cleans up the temporary demo folder.

Try the calculator yourself.

```sh
duck calc 'sqrt(2)' --digits 12
```

The two numbers inside brackets are lower and upper bounds. Use `duck calc --help` for more options.

## Prepare an investigation

```sh
duck setup
duck doctor
duck start "Which shapes enclose the most area for a fixed perimeter?" --plan
```

- **setup** asks for a workspace and an optional Codex model name. Enter accepts the suggested values. Settings go in `~/.config/sam-duck/settings.json` or under `XDG_CONFIG_HOME`. To accept defaults without prompts, use `duck setup --defaults`.
- **doctor** checks the runner, calculator, demo files, workspace, Codex login status and optional PDF text utility. A login check cannot confirm access to a particular model.
- **--plan** prints a preview without creating a job or calling a model. Use it on any question.

## Start live peers

Live investigations require the Codex CLI on your path, a signed-in account and a model available to that account. Use `codex login` and `codex login status` separately. Duck stores no login credentials in its settings.

Run `duck start` for a guided setup. You can also supply a question directly.

```sh
duck "How can I estimate the area of a pond from a grid?" --peers 2 --seconds 120
```

To share a document, add `--read notes.md` for each file. Essential treats each file literally. The default work window is 300 seconds with two peers. Reading and closing take extra time. The clock limits time, not spending. Review the plan before typing **yes**.

Live peers can run commands and send material to the model service. Charges may apply. Use trusted inputs in a dedicated workspace. Web search and the separate native engine are off in Essential. Each peer receives the SAMcalc Python file and can choose when to use it.

## Find the result

Open the timestamped folder inside your workspace (by default `~/Duck`). Start with **DUCK_REPORT_…md**. It contains each peer's account. Compare their evidence and conclusions. The detailed folder contains inputs, messages, transcripts and peer work. Treat it as private. The question is saved in `target.md`.

## If something goes wrong

| Symptom | Next step |
| --- | --- |
| A different Duck opens | Use `sam-duck` in the activated environment or run the single file. |
| Codex is unavailable | Use `duck demo`, `duck calc` or a preview while configuring Codex. |
| The model is rejected | Specify a supported model with `--model`. Essential requests high reasoning effort. |
| PDF search is unavailable | Install Poppler's `pdftotext` or share a text file. |
| The workspace is unwritable | Run `duck setup --workspace ~/Duck --defaults`. |

## Try a decision with one unreliable answer

At the Duck prompt, paste these lines separately.

```text
certify 1 | 00 10 01 11 | 0 1 1 0 | 1 2
export full
```

Four possible states have two observable bits. Learn whether the bits differ. Reading the first costs one unit and reading the second costs two. One reply may be wrong. The minimum worst-case cost is **7**. The full receipt includes a strategy and a certificate that a smaller budget cannot suffice.

Use `guide save` to share Duck.md with your LLM. Ask it to vary the reading costs, predict the effect and give you another Duck command. Use `guide lab` for all 141 experiments.

## Scientific calculations in 1.0

At the desk use `guide science` for special functions, integer operations and optional GMP modes. Try `gamma 1/3`, `iroot 513 3` and `pihex 1000 64`. Use `export full` to retain long results. The lab has 139 built-in entries and two optional ones. Set DUCK_GMP to a trusted absolute directory containing gmpy2 if needed. The separate `duck yc` shell command invokes a user-supplied y-cruncher executable at DUCK_YC. Neither external engine ships with Duck.

Run `duck pi-job 10000 --workers 2 --dir ./work` in a terminal. Repeat with the same arguments to reuse saved blocks. Use your own trusted working directory. Bounds cover 1 to 1,000,000 decimal places. The program checks unique rounding before writing pi.txt.
