# What can a user ask for directly?

Each row below has a working Duck lab receipt in [lab.json](lab.json), keyed by its full input. All 51 examples ran through the packaged lab interface. The table asks about the operation on its input family, not whether another product can print the example's particular number. A table lookup, a catalog search and a proof-producing solver are distinguished. These are product features, not 51 independent mathematical inventions.

**How to read the comparison.** For each row, no dedicated y-cruncher command for that task was located in the installed 0.8.7 custom compute menu, bundled formulas or command reference. For gmpy2 2.2.1, one direct counterpart was identified (atan2, with a different output guarantee). The other **50 rows** have no dedicated equivalent identified in the installed public API. The last column identifies what would be needed to obtain the output. “Port tested” means working comparison code is included. Other approaches are suggestions, not demonstrations. Some require only a few arithmetic operations. The list deliberately covers Duck's own menu, so its denominator does not measure the whole of mathematics.

## Observations and reconstruction

| Duck | Deliverable | gmpy2 route |
|---|---|---|
| forecast | Next reversal probability from a rise/fall history | Implement rank counting |
| historyof | Possible histories for a given probability | Invert rank counts |
| clockrates | Reconstruct rate masses and bounds from agreements | Implement the inverse |
| jumps | Correlations from systematic count errors | Implement the inverse |
| sensors | Recovery capacity by sensor drift radius | Implement capacity rule |
| readings | Signed cyclic channels of a ternary word | Rotate and sum |
| recover | Best word, ties and feasible count with errors | Implement decoding |
| settings | Lag and offset schedule for equal bins | Generate rational pairs |
| quarter | Reconstruct bin heights, gain and status | Solve the measurement system |
| observe | Minimal truthful observation sets and fixed/adaptive costs | Implement optimization |
| cyclic | Classes and distances under cyclic observations | Build observation classes |
| w8 | Joint orientation classes from masks | Implement the action |

## Decision design and fault tolerance

| Duck | Deliverable | gmpy2 route |
|---|---|---|
| capacity | Ordered one-lie capacity lookup through 49 | Supply table |
| split | Weighted comparison cut and normalized weights | Prefix sums |
| plan | Minimum expected remaining list and decision tree | Dynamic programming |
| update | Posterior after a noisy comparison | Bayes arithmetic |
| faults | Candidates compatible with answer history | Count discrepancies |
| certify | Optimal price, strategy and lower-bound certificate | Implement both searches and verifier |
| controller | Uniform query controller, bounds and replay | Price formula tested after derivation, policy still needed |
| resonance | Budget, advances and feedback rounds | Implement recurrence |
| sumcost | Verified modular-sum observation policy | Solve weighted search |
| weights | Bounds for distinguishing two possible weights | Implement weight formulas |
| seven | Next observation and surviving weights on seven sites | Implement decision rule |
| strategy | Fault-tolerant parity policy and search statistics | Implement policy synthesis |
| cube | Components of same-target cube edges | Graph traversal |

## Exact counting, algebra and probability

| Duck | Deliverable | gmpy2 route |
|---|---|---|
| floorsum | Sum of affine integer floors | Loop or Euclidean reduction |
| moment | Weighted powers of floors | Loop or moment recurrence |
| multiply | Integer polynomial coefficient list | Packed arithmetic port tested against engine convolution |
| poly | Batch interval polynomial values | Horner evaluation with error control |
| bivar | Selected sparse bivariate coefficient | Pair matching and products |
| recurrence | Transfer recurrence order, weights and vectors | Exact linear algebra |
| spectrum | Alternating miss histogram and optimum | Quartic port tested |
| bands | User-selected band histogram | Implement scan or enumerate |
| walk | Cyclic walk residue profile | Cyclic convolution |
| period | Walk onset and period | Implement period calculation |
| risk | Success and rare failure enclosures | Implement probability recurrence |
| probability | Paired enclosures through a supplied sequence | Compose rational operations |
| poisson | Strict count-tail enclosures | Special functions plus directed bounds |
| roundingplan | Exact allocation blocks by phase | Implement allocation breakpoints |
| sample | Sampling errors by sample size | Compute cyclic statistics |
| persist | Run statistics of a repeated word | Compose run summaries |
| rhword | Finite base-54 prefix and persistence statistics | Generate word and run summaries |

## Representation, phase and reference

| Duck | Deliverable | gmpy2 route |
|---|---|---|
| phase | Ninth-root sum, exact zero test and numerical bounds | Implement cyclotomic reduction |
| angle | Two-argument angle enclosure | Native atan2, directed evaluations for bounds |
| carry | Gaussian rotation carry step and emitted pair | Implement digit rule |
| states | Count rotation carry states | Enumerate states |
| ambiguity | Maximum histories for a carry observation schedule | Implement history counts |
| carrymap | Counts of compatible carry observations | Construct observation tables |
| decode | Balanced ternary to integer | Signed Horner evaluation |
| trits | Width-aware balanced ternary encoding | Centered division |
| lemmas | Local search of 334 Lean statements | Supply corpus and search |

## Starting from the other products

The reverse inventory used [the installed gmpy2 surface](gmpy2-api.txt), [y-cruncher formula names](environment.json), the distributed Command Lines.txt and [actual outputs](other.json). It is a sample of the other menus. No totals across differently sized menus are compared.

* **gmpy2.** We exercised 21 functions, including integer roots, Fibonacci and Lucas numbers, binomial coefficients, bit counts, extended gcd, Bessel functions, gamma, zeta, error functions and MPFR constants. Its callable numeric types, precision contexts and operations are valuable for writing new algorithms. The Duck lab menu has no direct Bessel function or bit-distance command. A standard base-3 string is different from signed balanced trits.
* **y-cruncher.** We captured 100-place outputs for square root, golden ratio, e, pi, log, lemniscate, Apéry, Catalan and Euler–Mascheroni constants. The brent probe exited with code zero without a matching plain decimal file. It is unscored. Custom formulas, multi-threaded constant computation, disk-backed operation and hardware stress testing are additional capabilities. Disk and stress modes were not timed here.
* **Common ground.** All three delivered matching square roots, pi and log(2) on the shared cases. A native function, a complete custom implementation, a mathematical proof and a printed decimal answer are different evidence.

References: [gmpy2 documentation](https://gmpy2.readthedocs.io/), [y-cruncher](https://www.numberworld.org/y-cruncher/), [Duck lab guide](../../Duck/ui/guides/Lab.md).
