# From numbers to decisions

[Three-page paper](study.pdf) · [51-task inventory](CAPABILITIES.md) · [Timing table](results.csv) · [Lean source](Verify.lean) · [Checksums](SHA256SUMS)

**Duck supplied a reusable optimal measurement strategy.** On the four-identity problem with five possible false answers, 12 adaptive readings suffice and 14 are necessary with a fixed schedule. The strict advantage starts at three errors. This compares methods. Either method can be implemented on another platform.

Try these at the Duck 0.6.0 prompt, one line at a time.

```text
certify 5
controller 5
controller 1000000
export full
```

The first produces a specific strategy and lower-bound certificate. The next two use a controller whose ten query states work for every budget. The decoder also tracks mismatches. [controller.json](controller.json) contains the policy. The proof applies only to the four identities and six unit-cost sensors described in the paper.

## What was compared

* The [capability inventory](CAPABILITIES.md) starts with every registered lab example. [lab.json](lab.json) records all outputs. One row is a lookup, another searches a catalog. No dedicated equivalent was identified in either installed comparison interface for 50 rows. This is a menu coverage finding, with no claim of computational impossibility or global market share. The reverse sample records [21 gmpy2 calls and ten y-cruncher probes](other.json), [public API names](gmpy2-api.txt) and [formula files](environment.json).
* All 99 cold trials matched. gmpy2 led the 11 shared decimal targets and all 35 warm tasks by median elapsed time. The latter include signed polynomial convolution against a custom packed implementation and histograms against a custom port. Results cover these versions, algorithms, host and sizes. Larger polynomial inputs exercise the bundled engine beyond the interactive multiply command's 128-coefficient limit. Cold trials include writing the native output file. Duck and gmpy2 produce rounded strings. y-cruncher writes 24 extra places, rounded by the harness after timing. Child peak RSS includes the effect of starting from the parent process. Do not infer private working memory from it.
* The warm radical comparison targets 50 digits using a ternary absolute grid and a 220-bit floating mantissa. Both stable formulas passed all six sizes. The direct subtraction control missed all six targets. Input representation and working precision differ. This is a test of complete recipes. The shared GMP dependency in Duck's large-root path is disclosed in the paper.
* Six alternating trials cover four ways to obtain the price at b=0 through 5. Uniform synthesis also ran through b=10^100. At b=5, synthesis took 0.953 ms versus 27.22 ms for a separate Python exhaustive search. The latter is a reference implementation, not a competitor's built-in solver. At this same budget Duck's larger explicit certificate occupied 104,682 bytes versus 858 for the serialized uniform controller. The former includes its own lower-bound evidence. The controller uses the separate proof. Arithmetic evaluation of a known formula is cheaper still.
* [Verify.lean](Verify.lean) combines the required LM09 Safety, Price and Solves definitions and the SAMcalc 3.6 Four36 proof with checks for rationalization, integer roots and fixed allocation. The final [axiom log](verify.log) contains no sorryAx. Development errors included the missing Solves definition and an arithmetic goal requiring residue cases. The bridge in bench.py checks the seven Lean data literals against the controller. The proof concerns mathematical specifications. Code, timer, serialization, benchmarks and menu coverage remain empirical.
* [PLAN.md](PLAN.md) was hashed locally before comparative timing, without external preregistration. [ADDENDUM.md](ADDENDUM.md) records follow-up choices. The first 1024 histogram trial set overlapped the first decision run. All 210 affected rows are in [overlap.jsonl](overlap.jsonl). Serial replacements are used in [samples.jsonl](samples.jsonl). No pooling or silent replacement. A changed certificate field was rejected. The histogram checks use exhaustive words through 10, a general band solver through 64 and the same quartic algorithm on different arithmetic through 1024. Per-call duration in nanoseconds is stored in ns. Repeats inside a batch are recorded in calls except the formula control, which uses 10,000 iterations. The inventory and fixed-cost comparison followed the timings.

## Reproduction

Linux x86-64, Python 3.12, libgmp.so.10, [gmpy2](https://pypi.org/project/gmpy2/2.2.1/) 2.2.1 and [y-cruncher](https://www.numberworld.org/y-cruncher/) static 0.8.7.9547. Review the [publisher license](https://www.numberworld.org/y-cruncher/license.html) before downloading. The binaries are external. Use an empty directory for dependencies. Commands below run from this directory.

```bash
sha256sum -c SHA256SUMS
export BENCH_DEPS="$(mktemp -d)"
python3 -m pip download --dest "$BENCH_DEPS" --only-binary=:all: --no-deps gmpy2==2.2.1
curl -fL 'https://cdn.numberworld.org/y-cruncher-downloads/y-cruncher%20v0.8.7.9547-static.tar.xz' -o "$BENCH_DEPS/yc.tar.xz"
(cd "$BENCH_DEPS" && sha256sum -c -) < installers.sha256
python3 -m pip install --no-index --no-deps --target "$BENCH_DEPS/py" "$BENCH_DEPS"/*.whl
mkdir "$BENCH_DEPS/yc"
tar -xJf "$BENCH_DEPS/yc.tar.xz" -C "$BENCH_DEPS/yc"
bash replay.sh
```

For this host, reuse the installed dependencies with `BENCH_DEPS="$HOME/SAM_Research_Overflow/SAMcalc_Benchmark/de6-deps" bash replay.sh`. Fresh runs use separate temporary output directories. Run `lake env lean /absolute/path/to/Verify.lean` inside a Mathlib project with Lean 4.37.1. Rebuild the paper using pdflatex. Timings will vary. Compare the answer digests and proof statements first.
