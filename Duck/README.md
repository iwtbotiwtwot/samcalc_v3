# Duck

**New here?** [Start with Duck Essential](ESSENTIAL.md) for setup, diagnostics and guided investigations. This page describes the lower-level runner.

[Home](../README.md) · [Offline demonstration](../examples/first-investigation/README.md)

Duck gives several workers the same question, lets them exchange notes during a timed window and gathers their reports. Each worker is called a **peer**. Duck manages the timing and files. The peers do the investigation.

## Review windows and output limits

Use `--mode review` to give each reviewer one assignment. A normal return with a nonempty REPORT.md finishes that peer. The controller does not send another research or polishing turn. When the last peer returns, Duck closes the clock and proceeds to resource release and report assembly. A deadline interruption still gets the usual closing allowance. Write findings incrementally, reconcile required artifacts before returning, and leave optional discoveries as handoffs.

The default `--mode auto` selects review when the target or output directory is named like `Run_117R` or `DRX-000117R` (uppercase R). Use `--mode discovery` to force the original full window. Replace any review brief's instructions to fill spare time. In review mode the clock is a ceiling on the work window. Reading, interruption closeout and engine shutdown take additional time.

Optional `--peer-output-limit N` stops a local peer when its reported cumulative output reaches N tokens, including reading and reasoning already counted in output. It is disabled by default. The controller samples the current thread's local Codex usage events. It checks completed turns too. Long responses and delayed or stalled telemetry can overshoot. No initial live sample within 60 seconds of peer activity stops a budgeted peer. Remote peers do not support this option. It does not meter input, money or weekly allowance. A budget stop preserves files and skips further paid calls including closing. Inspect `meter_latest` and `output_tokens_observed` in run.json for interrupted turns.

Exit 4 flags unfinished reviews or budget stops after the window opens. Check peer finish reasons and ledgers before treating the review as complete. A successful controller return establishes that peers submitted reports. Mathematical coverage remains a separate check. Completed peers do not reopen for later inbox messages.

## Start offline

From the repository root on Linux with Python 3.12, run

```sh
python3 Duck/duck --version
python3 Duck/duck --help
python3 examples/first-investigation/demo.py
```

The demonstration uses two scripted peers. One compares two records and the other checks every possible record. Look for **Peer ONE** and **Peer TWO** in the output. The program uses a temporary folder and makes no model requests.

## What goes into an investigation?

| Input | What it tells the peers | Option |
| --- | --- | --- |
| [Target](../examples/first-investigation/target.md) | The question to answer | `-t` |
| Readings | Material to consult | `-r` |
| Briefing | Background and definitions | `-b` |
| Method | How to approach the question | `-M` |
| [Shared instructions](AGENTS.starter.md) | How to collaborate and report | `-a` |

For a small investigation, start with a target. Add other inputs as needed. Duck automatically uses an adjacent `AGENTS.md` unless you supply another file or `-a none`. Review the files you share.

## Live peers

A live run uses an authenticated Codex CLI, an available model and a Linux environment. It can spend account credits, send inputs to the service and execute commands. Use a dedicated workspace and non-sensitive inputs. The offline demo exercises the runner separately from these services.

The following **live** example uses two peers for a 60-second work window. Reading and closing take extra time. Set `DUCK_MODEL` to a model your CLI supports before running it. Review the proposed settings before confirming.

```sh
mkdir -p local/first
cp examples/first-investigation/target.md local/first/target.md
python3 Duck/duck -t local/first/target.md -p 2 -s 60 \
  -m "${DUCK_MODEL:?Set DUCK_MODEL to a supported model}" -e high \
  --menu none --no-web -a none
```

This sends the question only. Live peers choose their own approach. The offline example explicitly imports SAMcalc in its scripts. A live run does not automatically supply the calculator to its peers.

- `--menu none` switches off the separate native compute engine. The default full menu requires an external installation configured via `--engine DIR` or `DUCK_ENGINE`.
- `--no-web` disables the peers' web search. Live model calls still use the network.
- The combined `DUCK_REPORT_*.md` and the detailed `duck_run_*/` folder appear beside the target. Keep both private by default. A combined report preserves the peers' statements, which may disagree.

Use `python3 Duck/duck --help` for the remaining options. The extended test under `tests/dry_run.sh` includes Linux resource allocation checks that require systemd and suitable CPU and memory limits. The introductory demo skips those checks.
