# Duck Research and Duck Native

Give several workers one question, compare their evidence and keep a readable record. A worker is called a **peer**. Each peer can use SAMcalc to do arithmetic. Duck gives peers a shared reading list, separate folders and a way to exchange notes.

| Choose | When you want to… | Installed command |
| --- | --- | --- |
| Essential | Try a short exercise or ask a question | `duck` |
| Research | Assign roles, keep evidence and repeat the arithmetic | `duck-research` |
| Native | Give Research peers access to an installed Substrate Ledger Computer (SLC) | `duck-native` |

## Start with one download

On Linux with Python 3.12 or later, download the portable file for your edition. From its folder run

```sh
python3 Duck-Research-0.3.0.pyz demo
```

This runs two scripted peers offline for ten seconds. It needs no account. Native has the same offline exercise and uses no SLC resources for the demo. Use `python3 Duck-Native-0.3.0.pyz` for Native. Substitute the appropriate Python command for the installed commands below.

Alternatively install all three commands in a dedicated environment using the wheel.

```sh
python3 -m venv .duck-env
. .duck-env/bin/activate
python3 -m pip install --no-index ./sam_duck-0.3.0-py3-none-any.whl
duck-research demo
```

The offline example prints the new study folder. Open **RESULTS_INDEX.md** inside it. One peer finds two journeys with the same endpoint. The other checks every four-digit record. Follow the links to see the reports and calculations.

All three editions accept `calc 'sqrt(2)' --digits 12` for local arithmetic. A Native calculation through this command uses SAMcalc. The SLC is attached when you launch a live Native study.

## Check the record

Replace the example path with the study folder printed by Duck.

```sh
duck-research verify "/path/to/study"
duck-research replay "/path/to/study"
```

**Verify** compares files with their recorded SHA-256 hashes. The manifest detects local changes. Keep a separate trusted copy if you need to establish provenance. **Replay** checks the manifest and recomputes logged SAMcalc expressions using the bundled calculator, comparing output, errors and exit status. Only replay studies you trust. Large expressions can use substantial resources. Replay excludes model conversations, arbitrary scripts and external SLC jobs.

## Plan a question

```sh
duck-research start "How does the sample spacing affect the measured peak?" \
  --role "ONE=Derive the relationship" \
  --role "TWO=Look for a counterexample" --seconds 600 --plan
```

A preview works offline. To run live, sign in with the Codex CLI and use `duck-research setup` to choose a workspace and supported model. Check `duck-research doctor`. Repeat the command without `--plan` and review the settings before typing **yes**. Peers can execute commands and share inputs with the model service. Charges may apply.

| Option | Meaning |
| --- | --- |
| `--target question.md` | Use a file in place of a quoted question |
| `--read paper.pdf` | Share one file, repeat for more. PDF search uses pdftotext |
| `--briefing background.md` | Explain relevant terms and context |
| `--method approach.md` | Give the peers a procedure |
| `--peers 3` | Choose 1–12 workers named ONE, TWO, THREE and so on |
| `--role "THREE=Check the data"` | Give that worker a focus |
| `--seconds 600 --grace 120` | Allow ten minutes of work and two minutes for closing. Reading takes additional time |
| `--model NAME --effort high` | Choose a model and supported effort |
| `--web` | Enable web search for this investigation |
| `--workspace DIR` | Select a parent folder for the new study |
| `--resources FILE` | Apply a trusted GEN7 resource assignment |

## What gets saved?

- **study.json** and **target.md** capture the plan and question. The timestamped run folder contains the actual inputs, reading copies, transcripts, notes and per-peer work.
- **DUCK_REPORT_…md** joins the reports. **RESULTS_INDEX.md** and **results.json** collect explicit findings, controls, failed approaches and open questions. Check warnings for missing reports and entries. The index depends on what peers record.
- **manifest.json** inventories the local files. Keep study folders private, including machine profiles and transcripts. Use a separate folder for notes after a run.

In each peer folder Duck provides `./calculate 'sqrt(2)' --digits 24` for logged arithmetic. A peer records a finding with `./record "Title" "Summary" --status finding --artifact calculations.jsonl`. Status can be `finding`, `open`, `control` or `failed`. The helper also accepts multiple artifact paths. Ordinary Python calculations are available independently of the log.

## Native on an SLC workstation

Native uses the GEN7 interface to a separately installed, trusted SLC engine. The portable file and wheel exclude the proprietary engine, its library and workstation configuration. Point to a verified installation containing the executable named sam.

```sh
export DUCK_ENGINE=/path/to/installed/engine
duck-native menu logarithm
duck-native doctor
duck-native start "Compare two ways of evaluating a logarithm" \
  --engine-memory 16 --helper-memory 6 --plan
```

**Menu** checks engine integrity and searches the operation descriptions. **Doctor** additionally checks the systemd user service and default allowances. Neither launches an investigation. A live run needs the SLC service configuration, authenticated Codex and available memory. Use the workstation's normal Linux session for the user service.

Native accepts the Research options plus `--engine DIR`, `--namespace NAME`, engine and helper memory in GiB, and `--menu-file FILE` for an operation list. A custom menu guides peers and does not restrict permissions. By default peers receive the full catalog. On a live run the engine handles native requests and returns. **native.json** records the identity, location, binding and outcome reported by the runner. External native returns stay in the engine's run directory and are outside the local file manifest.

## Optional machine assignments

Most readers can omit this. On Linux with user systemd resource controls, a file for two local peers might contain the following lines if CPUs 0–3 are available.

```text
ONE here 0-1 2
TWO here 2-3 2
```

The last column gives memory in GiB. For remote workers the GEN7 runner supports a line such as `machine worker user@worker.example.org key=/absolute/path/to/key` and assignments such as `TWO worker 0-1 2`. This requires a provisioned host, SSH access, a compatible shared workspace and resource controls. Live remote checks can transfer files, install a matching CLI on a configured worker and run commands there. Review the profile and use only authorized systems. Never put actual credentials in the profile.
