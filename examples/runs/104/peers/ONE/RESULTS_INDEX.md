# ONE | Results by significance

All findings are outside SAM, in inverse problems, measurement design and spectral analysis. Paths are relative to peers/ONE. All scripts use the unchanged engine samcalc_v2_1.py from ../../reading/01_samcalc_v2_1.py. Hash and reproduction in REPORT.md. ARTIFACTS.sha256 covers the fixed evidence set, excluding the report, index, mutable messaging and run wrappers. outbox.jsonl contains the shared intermediate notes. READING_NOTES.md records source locations. The two Duck submissions were ordinary tasks, so neither has control_outcome. The post, inbox, clock, search and native wrappers and .inbox_cursor.json are run infrastructure. Input-only assembly drafts lead.md, body.md, general.md are superseded by REPORT.md.

### ONE-04 · Sharp local-to-global test [PROVED]
Status: Unconditional · Priority: highest
Arbitrary closed finite interval data admit a positive ≤k-decay fit iff every 2k+1 readings do, under the stated compact factor bounds. Extreme dual polynomials handle inconsistent data. Jacobian interpolation gives sharpness even for consistent data.
Artifacts: REPORT.md “Sharp Helly theorem”, general.md, outbox.jsonl.

### ONE-05 · Seven measurements replace 108 [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: highest
Irregular asymmetric synthetic four-source data give distance 0.01217720180604463437… to three sources, preserved within 10⁻⁷⁹ on times 0,1,3,10,18,45,120. Four exchanges from an initial lower bound near 0.005897.
Artifacts: REPORT.md “Worked measurement”, exchange.py, exchange.log, verify_exchange.py, verify_exchange.log, lead.md, outbox.jsonl.

### ONE-33 · Threshold-only identification [PROVED]
Status: Unconditional · Priority: highest
For n>k≥1, rationally affinely independent log factors give unique identification among finite mixtures from all delayed k-fit thresholds, or among ≤n factors from 2 binom(n,k) binom(n,k+1) distinct delays. The determinant quotient reveals a projected order statistic in every rational-linear direction.
Artifacts: REPORT.md “Spectroscopy from the error thresholds alone”, “Subset formula” and “A uniqueness test”, spectrometer.py, outbox.jsonl.

### ONE-35 · Five recovered sources [PROVED]
Status: Unconditional · Priority: highest
At k=2 delays 1024 and 1025 produce the candidate from threshold values alone. Exact match on those plus 0…197 uniquely identifies factors (11/12,3/5,3/10,1/5,1/8) with amplitudes (3,5,7,11,13) among ≤5 positive factors.
Artifacts: REPORT.md “Spectroscopy from the error thresholds alone”, spectrometer.py, spectrometer.log, generate.log, only_radii.json, flow.py.

### ONE-34 · Constructive spectral inversion [PROVED]
Status: Unconditional · Priority: highest
After extracting center c=x_k (decreasing order), subtract partial curves using effective amplitudes. A new positive residual reveals a faster factor, a negative one reveals c² divided by a slower factor. Requires no cross tie x_i x_j=c² for i<k<j for the general peeling procedure.
Artifacts: REPORT.md “Constructing the inverse”, spectrometer.py, outbox.jsonl.

### ONE-25 · Cubic shift and higher grid growth [PROVED]
Status: Unconditional · Priority: highest
For k≥4 a cubic divided difference on a zero-sum slice realizes one square of a base-m integer. This gives H_k(G)=Ω_k(G^(floor(k/2)+1)), sharp cubic order for k=4. Explicit coefficient norm bounds cover all moments of the construction.
Artifacts: REPORT.md “A cubic converts” and “Uniform rational certificate”, cubic.py, cubic.log, outbox.jsonl.

### ONE-29 · Sharp worst erasures [PROVED]
Status: Unconditional · Priority: highest
Positive compact support [a,b], >k factors, nonincreasing time gaps, upward/downward budgets divided by b^t nondecreasing. With ≥2k+1 left, removing earliest q uniquely minimizes the k-fit threshold. Derivative sign for cardinal exponentials establishes gap monotonicity.
Artifacts: REPORT.md “General law for regular or increasingly frequent sampling”, outbox.jsonl.

### ONE-31 · 2.79 quadrillion loss patterns [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: highest
In the irregular 108-sample experiment losing the earliest q samples uniquely minimizes the remaining radius for q=1…12. At q=12 radius ≈1.672168658713×10⁻¹⁰. Exact integer verification visits 584 cases covering 2,788,629,694,000,605 patterns.
Artifacts: REPORT.md “The experiment with unequal budgets”, erase.py, erase.log, erase.err, erasure_graph.py, erasure_graph.log, erasure_graph.err, erase_data.json, verify_erasure.py, verify_erasure.log, verify_erasure.err, exchange.py.

### ONE-14 · Divisible precision and the four attainable densities [PROVED]
Status: Unconditional · Priority: highest
For x_i=s^(2(k−i)), a_i=s^(2i²), relative protection fraction p has limiting optimum reciprocal threshold [α(1−2p)_+ + β min(1,2−2p)]/L². Only 0,1/2,3/4,1 are attainable in the limit by binary designs. Gaussian convolution forces adjacent odd sums at 3/4.
Artifacts: REPORT.md “How much can a whole-reading design match divisible precision?”, allocation.py, allocation.log, theta.py.

### ONE-09 · Binary block design [PROVED]
Status: Unconditional · Priority: highest
Whole-reading protection for 2k+1 consecutive samples with positive log-concave base widths has no gaps and the loss along block starts has no weak local maximum. Cross-eigenvector identity and interlacing enable binary search.
Artifacts: REPORT.md “Indivisible precision” and “Log-concave budgets”, binary.py, binary.log, outbox.jsonl.

### ONE-06 · Heterogeneous threshold and one-corner test [PROVED]
Status: Unconditional · Priority: highest
For positive full-rank consecutive moments, λ=1/R=ρ((JHJ)⁻¹W), W_ij=w_(i+j), including zero widths. For a consistent box its lower-even upper-odd Hankel corner fails positive definiteness iff a k-fit exists. The Perron eigenvector gives the absolute annihilator coefficients.
Artifacts: REPORT.md “Weighted law”, perron.py, perron.log, threshold.py, outbox.jsonl.

### ONE-07 · Continuous allocation [PROVED]
Status: Unconditional · Priority: highest
Unique optimal calibration at fixed total reduction for uniform or log-concave base widths forms a block with at most two partly protected endpoints. Gradient is proportional to squared-polynomial coefficients. Sources 1/8,3/4 require a split for optimum 13/80 versus 0.161650805… for the best unsplit choice.
Artifacts: REPORT.md “Continuous precision allocation”, design.py, design.log, perron.py, outbox.jsonl.

### ONE-23 · Quadratic grid growth for k=3 [PROVED]
Status: Unconditional · Priority: highest
On 4m−1 grid nodes the separable penalty for (mi+j)² exposes m² necessary measurements. With ONE-20 this gives Θ(G²).
Artifacts: REPORT.md “Three sources — encoding two digits”, parabola.py, parabola.log, outbox.jsonl.

### ONE-37 · Reciprocal threshold duality [PROVED]
Status: Unconditional · Priority: highest
For n factors, b_i=L_i(−1)²/a_i using cardinal polynomials, R_k(a,t) R_(n−1−k)(b,−t)=1. Interpolation gives the nodewise relation. For 2k+1 self-dual amplitudes, threshold at zero is one and every odd-indexed factor survives.
Artifacts: REPORT.md “Complementary instruments”, flow.py, flow.log, outbox.jsonl.

### ONE-38 · Ordered collisions and invisible amplitudes [PROVED]
Status: Unconditional · Priority: highest
Dual optimal factors move in opposite directions and each pair crosses once at x_(i+h−1), factor indices starting at zero, root labels at one. These are exactly the zero sensitivities ∂R/∂a_j=x_j^t p(x_j)². Changing the colliding amplitude preserves the threshold and annihilator.
Artifacts: REPORT.md “Every pair crosses once”, flow.py, flow.log, outbox.jsonl.

### ONE-44 · Sliding threshold erasure classification [PROVED]
Status: Unconditional · Priority: highest
For every triple threshold retained, raw readings guarantee unique recovery for every full-rank positive trace iff an adjacent pair is retained. Necessary twins constructed by sec²(π/gap) ratios and a quadratic correction to adjacent sums.
Artifacts: REPORT.md “If every sliding triple”, twins.py, twins.log, outbox.jsonl.

### ONE-46 · A gain that hides every spacing [PROVED]
Status: Unconditional · Priority: highest
Local budgets c^j and 2k+1 factors c y_i on reciprocal pairs plus center with paired cardinal-product amplitudes give threshold c^t for every delay. For k=1 coefficient matching characterizes every finite positive spectrum giving C c^t. Equal absolute errors distinguish the two example spacings.
Artifacts: REPORT.md “A detector gain”, blind.py, blind.log, perron.py, flow.py, outbox.jsonl.

### ONE-20 · Finite grid slicing [PROVED]
Status: Unconditional · Priority: highest
For G finite positive factors, H_k(G)≤2(k+1) binom(G−1,k−1) by an interval of feasible last factors in each slice. Two-factor grid {1/4,1}, one-source model needs four readings, achieving H₁(2)=4.
Artifacts: REPORT.md “A grid can destroy”, “Upper bound by slicing”, outbox.jsonl.

### ONE-03 · Positive trace exchange [PROVED]
Status: Unconditional · Priority: high
For >k sources in a positive compact factor interval the weighted minimax optimum is unique. Alternating motion on 2k+1 irregular times reaches k interior atoms. Cofactor exchange strictly increases the radius until global. Asymmetric intervals and consistency-based Helly follow by limits.
Artifacts: REPORT.md “Discovery beyond consecutive readings”, body.md, exchange.py, exchange.log, outbox.jsonl.

### ONE-12 · Alternating relative protection [PROVED]
Status: Unconditional · Priority: high
For the geometric family in ONE-14, normalized Hankel G² has G_ij=s^((i−j)²). Exact even-protection threshold 2/(||GJG⁻¹||₂²−1)=1/ρ−1 uses even/odd canonical correlation. When above one, every competing schedule is worse. Small-s law is 1/(4s cosθ)−1+s cosθ+O(s³).
Artifacts: REPORT.md “From split schedules”, parity.py, parity.log, outbox.jsonl.

### ONE-13 · Theta limit and finite edge term [PROVED]
Status: Unconditional · Priority: high
R_even decreases strictly to 2/(r−1), r=(F/L)², with correction C/(N+1)²+O_s(N⁻³). Product expansion, path compression and sine-vector estimates give explicit C and the uniform R_even>1 cutoff F/L=√3.
Artifacts: REPORT.md “Many sources”, theta.py, theta.log, theta.err, parity.py, outbox.jsonl.

### ONE-01 · First collapse law [PROVED]
Status: Unconditional · Priority: high
For equal absolute errors on 2n−1 samples the unique closest n−1 fit is m_j−(−1)^j/(vᵀH⁻¹v). Direct orthogonality and cardinal interpolation give positive weights. Two freely perturbed traces meet at half that radius. Unit pair 1/4,3/4 gives 2/37.
Artifacts: REPORT.md “Measurement law”, threshold.py, threshold.log, body.md, outbox.jsonl.

### ONE-08 · Amplitude-independent ordering [PROVED]
Status: Unconditional · Priority: high
Witness roots interlace quadrature factors, giving marginal bounds from endpoint binomials. Separation fixes the entire schedule independent of amplitudes for the specified twelve-source band.
Artifacts: REPORT.md “An allocation schedule”, design.py, design.log, perron.py.

### ONE-10 · Relative-error exception [PROVED]
Status: Unconditional · Priority: high
For three readings, allowing only one relative error, releasing middle beats either endpoint iff m₁/√(m₀m₂)<(√5−1)/2. Example 99δ₀+δ₁ gives 9 versus 0.99. With one protection, endpoints tie by the same corner equation.
Artifacts: REPORT.md “Log-concave budgets”, binary.py, binary.log, outbox.jsonl.

### ONE-02 · Cluster resolution [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: high
Twelve to eleven absolute distance 5.163601677779921409×10⁻¹¹¹⁸ approximately. Exact cardinal verification on n=2,3,6,12, plus heterogeneous n=3,6,12 (absolute, relative, exact mass, only central released). Budget-specific thresholds for 1,6,12,18,22 pins are logged.
Artifacts: REPORT.md “Reproduction”, “Calculation and independent engine check”, “An allocation schedule”, threshold.py, threshold.log, perron.py, perron.log, design.py, design.log.

### ONE-15 · Finite parity and theta tests [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: high
LDL brackets for eight sizes through N=35 at s=10⁻² and 10⁻⁴⁰ within ±10s³. Uniform cutoff s≈0.1340611316115422024. At s=1/8, finite residuals through N=128 and limiting value 1.125915445310995… are enclosed.
Artifacts: REPORT.md “Small s” and “Many sources”, parity.py, parity.log, theta.py, theta.log.

### ONE-16 · Equal cost, different spectra [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: high
At s=1/4, N=8,16,32,64 tested half, 1 mod 4, and 1,3 mod 8 release patterns. N=64 latter two λ numerators over 2¹⁹ are [1021383,1021384] versus [1141781,1141782].
Artifacts: REPORT.md “Finite instrument check”, allocation.py, allocation.log, allocation.err, theta.py, parity.py.

### ONE-21 · Two-source grid complexity [PROVED]
Status: Unconditional · Priority: high
For k≥2, two moving clusters and k−2 anchors force floor((G−k+2)/2) necessary readings for sufficiently large G. Shift derivative h_r controls strict exposure of a diagonal staircase. Together with ONE-20 this gives Θ(G) for k=2.
Artifacts: REPORT.md “Lower bound by constructing”, grid.py, grid.log, outbox.jsonl.

### ONE-22 · Indispensable readings on concrete grids [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: high
330-trit endpoint checks for (k,n)=(2,4),(2,128),(3,72),(6,96),(10,128). A grid of 256 factors forces 128 essential upper bounds at k=2. More than 2k+1 essential bounds imply continuous k-feasibility.
Artifacts: REPORT.md “Reproducible grid data”, grid.py, grid.log, grid_2_4.json, grid_2_128.json, grid_3_72.json, grid_6_96.json, grid_10_128.json.

### ONE-24 · 1,024 indispensable measurements [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: high
All diagonal comparisons and adjacent exclusions at 408 trits for m=2,8,16,32. In particular 1,024 upper readings on a 127-point dictionary.
Artifacts: REPORT.md “Three sources — encoding two digits”, parabola.py, parabola.log, parabola.err, parabola_2.json, parabola_8.json, parabola_16.json, parabola_32.json.

### ONE-26 · Large compressed instances [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: high
4,096 direct comparisons for (4,4) and 6,561 each for (6,3),(7,3). Rational bounds for (8,10),(12,100),(24,1000) force 10⁵,10¹⁴,10³⁹ indispensable readings. Last grid has 25,998 factors. Only small cases enumerate comparisons.
Artifacts: REPORT.md “Uniform rational certificate”, cubic.py, cubic.log, cubic.err, outbox.jsonl.

### ONE-27 · Grid exponent gap [EMPIRICAL / CONJECTURAL]
Status: Open / Diagnostic · Priority: high
For k≥5 upper exponent k−1 and lower floor(k/2)+1 differ. Cubic sign changes require skipped anchors in the present construction. Matching order awaits a different construction or upper estimate.
Artifacts: REPORT.md “When the candidate list”, cubic.py.

### ONE-30 · Grouped erasure branching [PROVED]
Status: Unconditional · Priority: high
For a trial k-fit and signed over-budget runs, every repair must remove an entire run from any 2k+1 consecutive alternating runs. General interval Helly branching uses ≤(2k+1)^q leaves. Minimax basis update works by uniqueness even on inconsistent point data.
Artifacts: REPORT.md “Missing data” and “Two uses”, erasure_graph.py, verify_erasure.py.

### ONE-39 · Certified collision schedule [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: high
45 exact duality checks plus self-duality on nine factors. At k=4 all 16 crossing times have width <10⁻³⁶. Multiplying each tested site amplitude by 10⁸⁰ preserves its crossing polynomial.
Artifacts: REPORT.md “Numerical trace”, flow.py, flow.log, flow.err.

### ONE-41 · Triangular threshold representation [PROVED]
Status: Unconditional · Priority: high
Delayed radii R_k(0),R_k(1) through k=n−1 recover all 2n consecutive moments and hence n sources. The alternating Schur equation m_last=R+bᵀA⁻¹b also propagates a fixed-order stream. One missing sample anywhere is recovered by strict signed sensitivity. Direct exact check on 18 moments.
Artifacts: REPORT.md “Error thresholds as a data format”, codecheck.py, codecheck.log, flow.py, outbox.jsonl.

### ONE-42 · A fold and 2^B physical completions [PROVED]
Status: Unconditional · Priority: high
With endpoints of four readings and two inner radii the map folds at v=4u. Two explicit rational pairs work. Retaining every third sample and both internal radii per block gives exactly 2^B full-rank alternatives for suitable data, by geometric moment construction and small perturbations.
Artifacts: REPORT.md “Two missing samples” and “B independent folds”, codecheck.py, codecheck.log, outbox.jsonl.

### ONE-43 · 32,768 exact ambiguities [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: high
B=3,7,15 rational bracket tests and six interval LDL certifications cover 8, 128 and 32,768 moment vectors respectively. At B=15, 46 readings give 23-atom realizations.
Artifacts: REPORT.md “Direct checks”, codecheck.py, codecheck.log.

### ONE-45 · Four retained landmarks fail [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: high
Two seven-source traces match all 12 sliding thresholds and positions 0,3,7,13. Exact recurrence gives equality, four 240-trit LDL tests give positivity.
Artifacts: REPORT.md “If every sliding triple”, twins.py, twins.log.

### ONE-48 · Gaussian imaging and detector gates [PROVED]
Status: Unconditional · Priority: high
Sharp 2k+1 Helly law and grid slicing transfer under positive ordered confluent minors. Gaussian lines of known width and disjoint positive-length ordered exposure gates have those minors by scaling and integration.
Artifacts: REPORT.md “Transfer to imaging and finite detector windows”, outbox.jsonl.

### ONE-17 · Exact pencil cross-check [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: medium
Three equal 256-amplitude sources, widths (1,2,5,1,3), threshold ≈0.0507944437371746. Exact polynomial 16384−322240R−6206R²+103R³. Native ONE_HETERO_2 COMPLETED with reciprocal polynomial, no control declaration.
Artifacts: REPORT.md “Calculation and independent engine check”, perron.py, perron.log, pencil2.json, pencil2.submitted.json, pencil2.return, ../../../../../ironclad-235-source-clock-20261105T181633Z/runs/duck/gen7_20261226T015207Z/native_returns/ONE_HETERO_2.json.

### ONE-11 · Nested growth [EMPIRICAL / CONJECTURAL]
Status: Open / Diagnostic · Priority: medium
43,632 masks in 24 enumerations and 14,000 additional schedules support nesting for the tested base widths. Interlacing of cross products with common Q alone leaves the general comparison between budgets open.
Artifacts: REPORT.md “Exploring successive budgets”, binary.py, binary.log, nested.py, nested.log, nested.err.

### ONE-36 · Denominator limit and ties [EMPIRICAL / CONJECTURAL]
Status: Open / Diagnostic · Priority: medium
A proposal cap 10¹⁰ missed the third coefficient, giving a zero divisor at the next step. Cap 10²⁵ succeeded, followed by independent exact checks. The algorithm has no general finite precision guarantee. Tied residual bases remain outside its peeling guarantee.
Artifacts: REPORT.md “Constructing the inverse”, spectrometer_first.py, spectrometer_first.log, spectrometer.py, spectrometer.log.

### ONE-47 · Blind gain controls [CERTIFIED ENCLOSURE]
Status: Unconditional · Priority: medium
Five spectra, six delays each, k=1,2,4. Exact orthogonal sums and 300-trit weighted enclosures. At c=1/10 and delay three, r=2,4 give 1/1000 but equal-width values 9/173000 and 845/7210376.
Artifacts: REPORT.md “A detector gain”, blind.py, blind.log, perron.py, flow.py.

### ONE-18 · Payload correction [EMPIRICAL / CONJECTURAL]
Status: Open / Diagnostic · Priority: low
Native ONE_HETERO_1 REFUSED with “Supply exactly the declared mathematical fields”. Ordinary submission, no control_outcome. Replaced precision_bits by name for ONE_HETERO_2.
Artifacts: REPORT.md “Calculation and independent engine check”, pencil.json, pencil.submitted.json, pencil.return, pencil2.json, pencil2.return, ../../../../../ironclad-235-source-clock-20261105T181633Z/runs/duck/gen7_20261226T015207Z/native_returns/ONE_HETERO_1.json.

### ONE-19 · Early failures retained [EMPIRICAL / CONJECTURAL]
Status: Open / Diagnostic · Priority: low
Relative winner uniqueness assertion failed at a true tie. Missing distance-two band broke first small-s slope at k=2. Initial odd count N instead of N−1 stopped allocation before evaluation. Corrected in ONE-10,15,16. No native controls.
Artifacts: REPORT.md “Log-concave budgets”, “Small s”, “Finite instrument check”, binary_first.py, binary_first.log, parity_first.py, parity_first.log, allocation_first.py, allocation_first.err, allocation_first.log, binary.py, binary.log, parity.py, parity.log, allocation.py, allocation.log.

### ONE-28 · Resolution of scaled differences [EMPIRICAL / CONJECTURAL]
Status: Open / Diagnostic · Priority: low
First cubic direct check at k=6 had insufficient trits for M^(−k−2). Second reached Python integer display ceiling for k=24. Corrected by scaling with k and increasing the digit conversion limit.
Artifacts: REPORT.md “Uniform rational certificate”, cubic_first.py, cubic_first.log, cubic_first.err, cubic_second.py, cubic_second.log, cubic_second.err, cubic.py, cubic.log.

### ONE-32 · Delayed-start seed [EMPIRICAL / CONJECTURAL]
Status: Open / Diagnostic · Priority: low
At four deletions Newton steps left the physical domain. Moving initial samples with surviving time and changing starting factors resolved this. The independent integer verifier uses no iteration.
Artifacts: REPORT.md “The experiment with unequal budgets”, erase_first.py, erase_first.log, erase_first.err, erase.py, exchange.py.

### ONE-40 · Empty-product correction [EMPIRICAL / CONJECTURAL]
Status: Open / Diagnostic · Priority: low
An empty-product integer normalization at degree zero caused implicit float conversion and failed the identity. This first attempt is excluded. Explicit Fraction normalization produced ONE-39.
Artifacts: REPORT.md “Numerical trace”, flow_first.txt, flow_first.log, flow.py, flow.log.

### ONE-49 · Interpreting interval signs [EMPIRICAL / CONJECTURAL]
Status: Open / Diagnostic · Priority: low
Reading 01 L2555–2586 moves an upper bisection probe after inconclusive LDL. Such failure alone is insufficient for an upper certificate. Direct sign tests use successful LDL or a pivot with strictly negative upper endpoint.
Artifacts: READING_NOTES.md, samcalc_v2_1.py, REPORT.md “Reproduction and open questions”, parity.py, theta.py, allocation.py.
