# FOUR | How many measurements locate changed springs?

**Two endpoint impulse records can locate and measure up to k changed springs on a chain of any length.** Take k exponentially weighted integrals of each record. For a schedule chosen before seeing the data, k rates suffice and k−1 can fail. If the first reading guides later choices, k−1 suffice for k≥3. The distinction is operational. The same recordings can be reweighted after measurement.

The chain has positive known masses, known fixed-end wall springs and known baseline internal springs. Each change may stiffen or soften a link while keeping its stiffness positive. Use the linear lossless model starting from rest. Drive one end at a time with a unit impulse and record both endpoint displacements, giving two vector records. A rate s gives the response matrix by integrating against exp(−s t) for time t≥0. With m_min a mass floor and K_max a ceiling on final internal stiffness, take

    s_l = √(2·6^(l−1) K_max/m_min),     l=1,…,k.

These rates are in inverse seconds for SI inputs. F105-76 gives the proof, F105-77 the sharp fixed-schedule lower bound for at least 2k+1 masses, and F105-80 an error bound in transfer coordinates. Identifiability uses exact integrated data. Finite recording time and sampling error are outside the exact integral model. The method can lose resolution for deep interior defects when a high rate suppresses late signals. No common sensor tolerance across chain lengths is assumed.

**A worked adaptive experiment.** Put seven unit masses between unit wall springs. Increase internal compliances at positions 1 and 6 by 0.00001 and 0.00002 respectively, and decrease the one at position 3 by 0.00001. At rate 1 all 20 possible triples explain the full response. One more scalar, the left response to the left impulse at rate √2, separates every candidate. Its exact value is 18193992124564991/67900806622794973. F105-81–83 give the decoder and its generalization without a stiffness ceiling. The general adaptive bound uses algebraic dimension. The three-change experiment is a finite calculation.

## How the question changed

The first search found eight beads whose order cannot be heard from any natural frequency. An initially surprising pair at 24 led to an asymmetric chain with a completely invisible spring under equal endpoint forcing. Changing the input symmetry exposed the spring. A second surprise came when four sample rates were defeated by just four changes per candidate. The placement of the rates, and what was known when choosing them, became the main question.

| Experimental question | Result | Where to start |
|---|---|---|
| Can a single forced reading distinguish identical spectra? | Yes for the constructed 2^k family, with an exact spacing formula. | F105-1–10 |
| When does a spring disappear under common drive? | Exactly when the two disconnected arms have equal free-tip determinants. | F105-22–32 |
| What if the observations are frequency derivatives? | Five coefficients locate two changes of arbitrary strength. For k weak changes on a uniform chain, Taylor order k in squared frequency is sharp. | F105-33–44 |
| Can sinusoidal drives locate changes directly? | Yes in the given weak-change range. A quadrature input removes sensitivity nodes. One change has a global phase decoder. | F105-45–51, F105-56–61 |
| Do arbitrary Laplace rates work? | Any two work for two changes. For every k≥4 and every fixed set of k distinct positive rates one can construct a baseline on which those rates fail. | F105-62–75 |
| How should the experiment use prior information? | Use a stiffness bound to choose the fixed rates or use the measured first matrix to select further rates. | F105-76–83 |

**Most promising open question.** Do *any* three distinct positive Laplace rates suffice for three arbitrary internal changes on any known positive baseline? The high-rate design and the adaptive result answer different versions. F105-72–75 narrow the possible reflection obstruction. The small-grid extremum in F105-59 is another open question.

## Instrument and reproduction

Run 105, session duck_run_20261226T034032Z, peers/FOUR. This is mathematical mechanics outside SAM. All samcalc operations use the byte copy samcalc_v3_0.py from ../../reading/01_samcalc_v3_0.py. The import in probe.py checks the resolved path and both SHA-256 values against 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. The first line of each research log using that import records path and digest. The calculator supplies coefficient convolution, ordered products, complex balls, verified solves and a four-dimensional interval contraction certificate. Integers and exact fractions implement custom recurrences, polynomial interpolation, candidate enumeration and independent elimination. Core results use no floating-point comparisons.

Paths below are peer-relative. For a named script run python3 -B followed by its filename and any stated arguments, directing output to fresh files to preserve retained evidence. Randomized scripts specify seeds in source. RESULTS_INDEX.md maps IDs to evidence. Native Duck task keys and actual statuses are in F105-16–17. Neither was a declared control. For a short reproduction start with probe.py, laplace2.py, triples.py, bridge.py and high.py. The long census is separate.

## I. Strings with identical spectra
