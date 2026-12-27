# Duck and SAMcalc

**Duck organizes an investigation. SAMcalc does the arithmetic.** You can use either tool on its own. You can also give several workers the same question and have them check their answers with the same calculator.

Both tools grew out of the Substrate Accumulation Model (SAM), a research project that asks how local interactions can store and transmit information. You can start with ordinary arithmetic.

[Explore seven Duck runs and 64 manuscripts](examples/runs/README.md)

## Share research results

[Portable results indexes and the proposed public exchange](docs/RESULTS_EXCHANGE.md) let you cite and reuse selected findings, open questions and controls. Exports are local and explicitly reviewed before sharing.

## Use, share and cite

Duck and SAMcalc are open source under [Apache 2.0](LICENSE). Original papers, guides and illustrations use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Original experimental data use [CC0](LICENSES/CC0-1.0.txt).

[How to reuse the work](LICENSING.md) · [Cite the software](CITATION.cff)

## Pick an edition

| I want to… | Start here |
| --- | --- |
| Learn how peers and the calculator work | [Essential](Duck/ESSENTIAL.md) |
| Assign roles, keep linked findings and replay calculations | [Research](Duck/EDITIONS.md) |
| Connect a separately installed SLC to a research session | [Native](Duck/EDITIONS.md#native-on-an-slc-workstation) |

## Start with Duck Essential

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

Duck Essential 0.2.0 includes the Duck 7.5.3 runner and SAMcalc 3.0.0. The research archive, model services and native compute engine are separate. [Source and release notes](docs/sources.md).
