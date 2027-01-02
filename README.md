# Duck and SAMcalc

**Duck organizes an investigation. SAMcalc does the arithmetic.** You can use either tool on its own. You can also give several workers the same question and have them check their answers with the same calculator.

Both tools grew out of the Substrate Accumulation Model (SAM), a research project that asks how local interactions can store and transmit information. You can start with ordinary arithmetic.

[**Duck Research Exchange**](research/README.md) · [Browse studies](https://github.com/SAMresearchproject/Duck-Research-Exchange) · [Submit research](https://github.com/SAMresearchproject/Duck-Research-Exchange/blob/main/CONTRIBUTING.md)
[Lean Machine · Teaching and adaptive decisions](research/LeanMachine/README.md) — replay 63 Lean declarations from Runs 125 and 126.


[Play the Rényi–Ulam one-lie game and verify the exact 30-question limit](R%C3%A9nyi%E2%80%93Ulam%20liar%20game/README.md)

[Explore seven Duck runs and 64 manuscripts](examples/runs/README.md)

## SAMcalc 4.3

Try `contactdemo 1024` to reconstruct a hidden history, or `complexball 120 sqrt 3 4` for a high-precision complex result. [4.3 guide](UPGRADE43.md) · [Algebra and reconstruction](UPGRADE42.md)

What is the least you must spend to reach a decision when answers can be wrong? [Run the certificate demo](SAMcalc/demo_optimal.py) with `python3 SAMcalc/demo_optimal.py`.

Can four, nine and twenty-five possible worlds share one strategy? [Try the demonstration](SAMcalc/demo_information.py) with `python3 SAMcalc/demo_information.py`. The new calculator plans observations under error, reconstructs probability distributions and searches 766 Lean-checked declarations offline.

[Get started](SAMcalc/README.md) · [Python operations](SAMcalc/API.md)

## Duck Essentials 1.3.0

**Can Duck guess your number if you lie once?** Pick a number from 0 to 32,207,207. Give Duck up to 30 yes-or-no answers. You can lie on any one of them. Try it first, then [read the worked game on page 6](R%C3%A9nyi%E2%80%93Ulam%20liar%20game/paper/Duck_Ordered_Search.pdf).

[Download Duck Essentials](https://raw.githubusercontent.com/iwtbotiwtwot/samcalc_v3/main/downloads/Duck-Essential-1.3.0.pyz) · [Installable wheel](https://raw.githubusercontent.com/iwtbotiwtwot/samcalc_v3/main/downloads/sam_duck-1.3.0-py3-none-any.whl) · [Checksums](downloads/SHA256SUMS)

On Linux with Python 3.12 or newer, open a terminal in the download folder and run

```sh
python3 Duck-Essential-1.3.0.pyz
```

Already installed the wheel? Type `duck`. From a source checkout, run `python3 Duck/essential.py`. All three open the same interactive interface. The game, calculator, 141 lab entries (some require optional packages) and bundled research search work offline without an account.

### Your first session

At the **duck ›** prompt, type `guess 30` to play or `guess` for the eight-question version. When you finish, try these lines one at a time.

```text
digits 40
(3/2)^12 / 2^7
1200*log(ans)/log(2)
bounds
```

Twelve pure fifths overshoot seven octaves by about **23.46 cents**. SAMcalc 4.3 reuses the previous expression through `ans`. Check that both bounds are positive.

| Type inside Duck | What happens |
| --- | --- |
| `help` or `lab` | Browse commands or pick an experiment |
| `plot sin(x) from -7 to 7` | Draw a graph in your terminal |
| `guess levels` or `guess explain` | See the ranges and how the strategy works |
| `search Fourier` | Search the bundled DRX snapshot |
| `research Why do twelve fifths drift?` | Save a local research draft |
| `quit` | Return to the shell |

Duck saves history locally. Start with `duck --private` to skip history. Use `duck --help` for the multi-peer runner and `duck ui --help` for calculator options.

### Can one probability tell you what happened?

Try this pair in Duck Essentials 1.3.0. Imagine independent draws from the same continuous distribution. Each new draw goes up (U) or down (D) relative to the last one.

```text
forecast UUDU
historyof 35/54
```

The chance of changing direction next is exactly **35/54**. Working backward, Duck finds **UUDU** and **DDUD**. The probability preserves the pattern but leaves its orientation ambiguous. Type `lab` for all 141 experiments or [read the lab guide](Duck/ui/guides/Lab.md).

### Give your AI assistant the guide

1. Type `guide save` inside Duck. Open the printed folder, normally `~/Duck/Guides/`.
2. Attach **Duck.md** to ChatGPT or another assistant. Try asking “Why do twelve fifths drift? Give me a small Duck experiment and an independent check.”
3. Review the suggested commands and paste them into Duck one line at a time. Type `export last` for the latest calculation or `export` for this session. Review the file in `~/Duck/Exports/` before sharing it back. Duck uploads nothing in this workflow.

Use `guide` to read the [main guide](Duck/ui/guides/Duck.md) on screen. Add `guide lab` for experiments, `guide samcalc` for precision or `guide research` for planning. Use `export full` for complete lab tables.

### Built-in DI and optional local translation

Duck interprets supported requests such as `square root of 2` directly. The built-in DI integration can also translate plain-language questions into calculator expressions on your CPU. The Qwen3-8B model and llama.cpp runtime are separate. Without them the interface opens in calculator mode.

If you have the matching Q4_K_M model and Linux b11559 runtime, set these paths in your shell before launching Duck. The runtime folder must contain `llama-completion` and its libraries. Duck checks both the executable and model against the [pinned SHA-256 values](Duck/ui/di.py) before translation.

```sh
export DI_MODEL="$HOME/models/Qwen3-8B-Q4_K_M.gguf"
export DI_RUNTIME="$HOME/runtime/llama-b11559"
duck
```

Try `ask What is the diagonal of a rectangle with sides 5 and 12?` inside Duck. Check the suggested expression, then press `y` to let SAMcalc evaluate it. Use `duck --no-ai` to disable translation. The optional very large square-root feature requires the system library `libgmp.so.10`.

## Use, share and cite

Duck and SAMcalc are open source under [Apache 2.0](LICENSE). Original papers, guides and illustrations use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Original experimental data use [CC0](LICENSES/CC0-1.0.txt).

[How to reuse the work](LICENSING.md) · [Cite the software](CITATION.cff)

## Pick an edition

| I want to… | Start here |
| --- | --- |
| Learn how peers and the calculator work | [Essential](Duck/ESSENTIAL.md) |
| Assign roles, keep linked findings and replay calculations | [Research](Duck/EDITIONS.md) |
| Connect a separately installed SLC to a research session | [Native](Duck/EDITIONS.md#native-on-an-slc-workstation) |

## Run the two-peer demo

**Linux · Python 3.12+ · No account needed for the demo**

[Download and setup instructions](Duck/ESSENTIAL.md) · [How the example works](examples/first-investigation/README.md)

If you have the repository open, run the same example directly.

```sh
python3 Duck/essential.py demo
```

You will see two workers investigate a question in about ten seconds. For a preview of your own investigation, try `python3 Duck/essential.py start "What makes a bridge stable?" --plan`.

## Try a calculation

Open a terminal in this folder. The examples below use Python 3.12 on Linux. They run offline with the Python standard library.

```sh
python3 SAMcalc/samcalc.py --calc 'sqrt(2)' --digits 12
```

```text
[1.41421356237309, 1.41421356237310] * 10^0  (64 working trits)
```

The square root of two lies between those two numbers. **SAMcalc gives you both ends of the interval.** The last part tells you how many base-three digits the calculator used internally. Try replacing 12 with 30 and watch the bounds move closer together.

## Try an investigation

Imagine a wheel with 54 numbered positions. Moving 27 steps forward or backward from zero takes you to the same point. How much extra information would you need to tell the two journeys apart?

```sh
python3 examples/first-investigation/demo.py
```

In about ten seconds, **Duck** collects two reports. One worker shows the two journeys. The other uses **SAMcalc** to check all 81 possible four-digit records. Both workers are local scripts. This example needs no model, account or external engine.

[Follow the investigation step by step](examples/first-investigation/README.md) or [read the six-page illustrated introduction](docs/SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf).

## Where to go next

| I want to… | Open |
| --- | --- |
| Understand the ideas and vocabulary | [Start here](docs/README.md) |
| Calculate with small differences, solve equations or use Python | [SAMcalc](SAMcalc/README.md) |
| Give workers a question and collect their findings | [Duck](Duck/README.md) |
| Understand how the two tools work together | [First investigation](examples/first-investigation/README.md) |
| Check the code or improve an explanation | [Contributing](CONTRIBUTING.md) |

Duck Essentials 1.3.0 uses SAMcalc 4.3 in the interface and new peer sessions. The standalone samcalc command uses 4.3. Version 3.0 remains available for historical receipts. The research archive, model services and native compute engine are separate. [Source and release notes](docs/sources.md).

## Try a decision with one unreliable answer

At the Duck prompt, paste these lines separately.

```text
certify 1 | 00 10 01 11 | 0 1 1 0 | 1 2
export full
```

Four possible states have two observable bits. Learn whether the bits differ. Reading the first costs one unit and reading the second costs two. One reply may be wrong. The minimum worst-case cost is **7**. The full receipt includes a strategy and a certificate that a smaller budget cannot suffice.

Use `guide save` to share Duck.md with your LLM. Ask it to vary the reading costs, predict the effect and give you another Duck command. Use `guide lab` for all 141 experiments.
