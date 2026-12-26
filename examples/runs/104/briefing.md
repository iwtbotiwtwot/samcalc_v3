# Run 104 briefing | A general-purpose mathematical instrument

## Research direction

Run 103 explored writable lattices, octahedral states and information recovery in depth. Run 104 opens the search across disciplines. Start from the mathematics of an outside problem. A geophysicist, statistician, astronomer, engineer or pure mathematician should be able to understand the result in the language of that field.

Use the calculator to seek positive results. A win can be an exact answer where approximation was expected, a measurement extracted from a difficult mixture, a new relation between familiar objects, a useful scientific prediction, or a construction that makes a whole class of problems tractable. A comparison is useful when it illuminates the accomplishment. A head-to-head benchmark is optional. A sharp negative result—such as an exact identifiability limit or an impossibility proof backed by certified bounds—also counts when it teaches something concrete.

The four starting directions in `method.md` are invitations. Every peer can leave the suggested examples immediately. FOUR has an independent open search from the beginning. Preserve diversity of questions as discoveries are shared.

## What is already in hand

Reading `01` is the `samcalc 2.1` engine (`samcalc_v2_1.py`). Search it by function or class before writing boilerplate. Its general-purpose primitives fall into three groups:

- **Exact zero-error types:** Arbitrary-precision `int` and `Fraction`, balanced ternary (`int_to_trits`, `trits_to_int`), exact integer roots (`isqrt_floor`, `isqrt_ceil`, `icbrt_floor`), `LinearRecurrence`, `GaussianInt`, and `GaussianRational` (`GQ`, supporting exact zero-drift $\mathbb{Q}(i)$ arithmetic, non-closing unitary steps like `U345 = (3-4i)/5`, exact gates like `w9_octave_gate`, and the `Ring3kRegister` $p$-adic CRT tower). Whenever a problem can be cast directly in exact `Fraction` or `GaussianRational` intermediates, conservation laws hold with zero rounding error and zero interval widening.
- **Certified `3^(-k)` ball arithmetic & transcendentals:** `TernaryBall` (outward-rounded integer endpoints on a grid of spacing $3^{-k}$ with selectable scale), `GaussianBall`, and `QuaternionBall`. Built-in certified transcendentals (`native_pi`, `native_ln2`, `native_exp`, `native_log`, `native_sin_cos`) use fast argument reduction and run cleanly even at 1,024–4,096 trits. `with_adaptive_scale` automates precision escalation, and `balanced_product` performs order-preserving balanced binary-tree grouping for long noncommuting or high-degree products.
- **Linear algebra, calculus & receipts:** `BallMatrix` provides exact/ball matrix products, linear solves (`solve`), certified interval $LDL^T$ positive-definiteness checks (`ldlt_certify`), and rigorous eigenvalue lower bounds (`lambda_min_bound`). `native_simpson`, `native_simpson_zones`, and `native_rk4_integrate` support certified quadrature and ODE integration. `ReceiptLog` emits deterministic SHA-256 JSON receipts.

The earlier calculator already reached a million-place square-root enclosure, recovered a known solution on a 64 by 64 Hilbert system, and evaluated an ordered history of 65,536 quaternion rotations using balanced grouping (now built in as `balanced_product`). Readings `02–03` describe those experiments. In the chaotic-map tests, rewriting into an algebraically equivalent expression roughly doubled the useful evolution horizon.

One useful lesson from Run 103 travels well: in the connected five-terminal graph census, inspecting two rows together and changing the elimination procedure resolved all 509,036 negative cases that had remained undecided after precision escalation. **When an enclosure stalls, reformulate the algebra before cranking the scale.**

## Four recent starting observations

These were exploratory calculations with unmodified `samcalc 2.1`. They are supplied as leads, not assignments to repeat.

- **Overlapping decays.** For $y(t) = \sum a_j \lambda_j^t$, 24 exact samples recovered 12 distinct factors and 12 positive integer amplitudes. The candidate factors lay on the known grid $0.9 - j/10^{50}$ for $1 \le j \le 99$. A Hankel solve supplied the recurrence, sign changes isolated the factors, and a Vandermonde solve recovered the amplitudes. What can be inferred if the spacing or the number of sources is unknown, or if the samples carry explicit uncertainty intervals?
- **Stochastic transport.** A particle moves left, stays, or moves right with equal probability ($1/3$). Starting at zero with absorbing walls at $\pm 51$, all 101 surviving masses and the absorbed mass after 4,096 steps were exact at 4,096 trits; the absorbed probability began `0.65140036394721575453`. What exact laws or transitions appear when the boundaries move, the medium varies, or several walkers interact?
- **Nonlinear mechanics.** For a pendulum released $\delta$ radians from the inverted position, the period ratio is $1/\mathrm{AGM}(1, \sin(\delta/2))$. With $\delta = 10^{-3000}$, 18 arithmetic-geometric mean iterations enclosed a ratio near `4398.93740687748` to better than 50 relative decimal places. Which other singular limits hide simple subleading scaling laws or universal constants?
- **Integer recovery.** Rounding an enclosed irrational expression involving the golden ratio recovered the 104,494-digit Fibonacci number $F(500000)$, checked by exact integer doubling. Which other families encode discrete quantities in analytic expressions, and when is the nearest integer provably forced?

## Practical discipline & freedom to explore

Possible destinations include acoustics, celestial mechanics, combinatorics, differential equations, materials, optics, special functions, networks, probability, geometry, spectral theory and completely unfamiliar subjects. Introduce your own objects or questions. A connection back to SAM is optional. Keep a promising outside investigation alive even if another peer finds a compelling result elsewhere.

- **Import hygiene:** Use reading `01` (`samcalc_v2_1.py`) for all new work; reading `12` (`samcalc.py`) is retained solely to replay legacy scripts. Verify which module file actually loaded (print `__file__` and record its SHA-256). The runner numbers its reading copies; a peer-local copy with the original import name is convenient.
- **Wrapping-effect hygiene:** Sequential ball operations widen intervals. Prefer exact `int`/`Fraction`/`GaussianRational` intermediates, `balanced_product`, and algebraic simplification before escalating `scale`.
- **Workspace hygiene:** Keep calculator sources, repository files and prior records unchanged. Store all new scripts, data and receipts under the run directory.
