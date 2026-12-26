# ONE | Seven readings preserve a 108-reading detection threshold to within 10⁻⁷⁹

A detector sees the sum of four fading signals. How much measurement error would let three signals explain the same data? In a synthetic experiment with missing times and unequal, asymmetric error bars, the readings at **0, 1, 3, 10, 18, 45 and 120** preserve the entire 108-reading threshold to within 10⁻⁷⁹. The smallest error multiplier that allows three signals is between 0.01217720180604463437193062678797 and 0.01217720180604463437193062678798 in intensity units. No grid of possible decay rates was supplied.

The general finding is a sharp **2k+1 reading rule**. On a compact positive factor interval with arbitrary distinct sample times, if no positive mixture of at most k decays can fit, some 2k+1 or fewer readings already exclude every such mixture. This even handles mutually inconsistent readings. For a physically consistent central trace, an improving exchange finds the most informative readings. The first clue came from consecutive readings. The nearest fit missed them alternately above and below, a pattern that can certify a result independently of how the fit was found.

The most useful surprise is what happens when one discards the raw readings and keeps only the best-fit error. In **Spectroscopy from the error thresholds alone**, five decay factors and their five amplitudes are recovered from a sequence of two-source fit errors. No factor list is supplied. A later example gives an exact detector setting at which every such error hides the spacings.

| Question | Result and where to look |
|---|---|
| Which reading losses matter most? | **Missing data** shows the earliest losses are uniquely worst for equal spacing and equal absolute error budgets on a positive compact factor interval with more than k sources. A separate certificate handles 2,788,629,694,000,605 twelve-loss patterns in the irregular experiment. |
| Which samples should receive more precision? | **Instrument design** gives a contiguous block for equal absolute widths. **From split schedules** constructs relative-width cases where every other reading is uniquely optimal. |
| Should rates be restricted to a list? | **A grid can destroy the short-certificate theorem** gives a 256-factor grid requiring at least 128 readings to exclude two-factor fits. The same readings admit a fit if factors can vary continuously. |
| When can discarded raw data be recovered? | **Error thresholds as a data format** gives an exact adjacent-pair rule and 32,768 distinct physical completions for another format. |
| Which other instruments does the short-certificate rule cover? | **Transfer to imaging** covers known-width Gaussian sources and disjoint detector windows. |

All numerical inputs are synthetic. Time is in sampling units, x is the retained intensity fraction per unit time and a is the extrapolated intensity at zero. Positivity means nonnegative amplitudes with absent or repeated factors removed or combined. The first experiments allow a constant background x=1. Every result below is outside SAM. The algebra, algorithm and application are stated directly, with no claim of first publication. Reproduction commands run from GEN7/Run_104/duck_run_20261226T015207Z/peers/ONE using the unmodified copy of reading 01.

## Worked measurement and independently checkable certificate

At integer times t=0,…,150 excluding residues 2 and 5 modulo 7, take

    m(t) = 2(1/3)^t + 3(3/5)^t + 5(9/10)^t + 7(49/50)^t.

The admissible interval is [m(t)−R(1+t mod 3), m(t)+R(1+t mod 5)], where the remainder is taken before adding one. Factors range over [0,1]. The initial seven times 0,1,4,10,25,60,150 certified a lower bound near 0.005897. Four exchanges more than doubled it. A model with three positive amplitudes and three factors, recorded as integers divided by 3¹⁸⁰, gives an upper bound on all 108 readings. Its signed residuals m−fit on the seven selected times alternate +−+−+−+. Divide positive residuals by the downward budgets and negative magnitudes by the upward budgets. The smallest of those seven ratios is a lower bound. Any strictly better model must differ from this model with six sign changes, impossible for a sum of at most six powers by the cofactor argument below. A factor at zero follows by continuity since the changes would be strict.

Run `python3 -B exchange.py > exchange.log` then `python3 -B verify_exchange.py > verify_exchange.log`. The first script uses samcalc 2.1 BallMatrix solves for Newton corrections on each seven-reading set, rounding iterates to the 180-trit grid. Convergence of Newton is unnecessary for validity of a returned bound. The final TernaryBall residuals alone certify the answer. The second script independently reads just the witness and recomputes exact integer powers and Fraction differences. Outward rounding at 79 decimal places gives adjacent integers in verify_exchange.log. The implementation uses the positive-trace orientation and finite iteration caps. It is a demonstrator, while the finite-exchange theorem assumes exact subset optima.

## The opening calculation — exactly when a source disappears into measurement error

Twelve positive decays with irregular separations down to 3×10⁻⁵² can be distinguished from **every** eleven-source fit using 23 consecutive readings with sufficiently small absolute errors. The distance to the nearest eleven-source trace rounds to 5.163601677779921 × 10⁻¹¹¹⁸. A single linear solve measures this threshold without a candidate grid. At the threshold a physical positive fit exists.

### Measurement law

Let m_j = ∫x^j dμ on [0,1], j=0,…,2n−2, with finite positive μ of support size at least n≥2. Amplitudes are free, including total intensity. Put H_ij=m_{i+j} for 0≤i,j<n and v_i=(−1)^i. Then the smallest maximum absolute change to the readings that allows at most n−1 sources is

    r = 1/(vᵀH⁻¹v).

For a proposed fit use a monic polynomial p of degree n−1 vanishing at its factors, padding roots in [0,1] if needed. The fit integrates p² to zero. The absolute coefficient sum of p² is p(−1)² by alternating signs. Thus error ≥ ∫p² dμ / p(−1)² ≥ r by Cauchy–Schwarz in H. Equality forces coefficients proportional to H⁻¹v.

Normalize that minimizing polynomial q by q(−1)=1. Then ∫q f dμ = r f(−1) for every polynomial of degree ≤n−1. Consequently q is orthogonal through degree n−2 for (1+x)dμ. It has n−1 simple interior roots, since otherwise multiplying by its interior sign-change factors would give a nonzero one-signed integral against that measure. Define L(f)=∫f dμ−r f(−1). It annihilates q times every polynomial of degree ≤n−1. Divide any f of degree ≤2n−2 by q and interpolate the remainder at its roots. This represents L by weights L(ℓ_i) at these roots for the cardinal polynomials ℓ_i. Each weight equals L(ℓ_i²)>0 by strict Cauchy–Schwarz since ℓ_i is lower degree than q. This constructs the unique closest trace m_j−r(−1)^j (all coefficients of q² are nonzero). If both competing traces may move by ε around a common observation, their boxes first meet at ε=r/2.

Example with unit amplitudes at 1/4 and 3/4 gives (2,1,5/8), r=2/37. The closest single decay has amplitude 72/37 and factor 13/24.

### Reproduction

In a working copy of peers/ONE run `python3 -B threshold.py > threshold.log`. Unmodified reading 01 copied as samcalc_v2_1.py, SHA-256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480. The log records its loaded path. Deterministic Fraction inputs x_j=9/10−j²/(100·10^e), amplitude j for j=1,…,n. (n,e,trits)=(3,1,128),(6,10,576),(12,50,3000). BallMatrix.solve and TernaryBall enclose the reciprocal quadratic form. Independent exact verification uses H=V diag(a)Vᵀ for n atoms, giving 1/r=Σ ℓ_j(−1)²/a_j with ℓ_j now cardinal on the original factors. Arithmetic grid widths describe rounding alone. The modeled tolerance is the largest permitted change in detector intensity.

## Sharp Helly theorem for irregular, noisy or inconsistent measurements

**For arbitrary closed bounded measurement intervals, a single positive mixture of at most k decays fits all the readings iff each group of 2k+1 readings admits such a fit.** Here positive mixtures include zero, factors lie in a common compact interval [a,b], 0<a<b≤1, and times are arbitrary distinct real numbers. Assume N≥2k+1. No physical consistency assumption is needed. For [0,b] use nonnegative times including zero, with 0⁰=1. The number 2k+1 is sharp. The same equivalence gives the exact global minimax error as the maximum subset error, for arbitrary data and positive unequal two-sided budgets.

A box can miss the whole positive moment cone, or it can meet the cone but miss every k-atom representation. Both cases have short certificates. The consistency removal uses the positive-trace exchange lemma in the next section. In the zero-endpoint version distances on subsets omitting time zero are understood as infima. Enlarging the boxes by an arbitrarily small amount and passing to the global limit handles such subsets.

### Removing consistency

Suppose every 2k+1 subset admits a k-fit. Inflate all intervals equally by δ≥0 on both sides to the first δ admitting any positive spectrum. This minimum exists by closedness of the full moment cone. The consistent case below supplies a global k-fit z in those enlarged boxes. Assume δ>0. Separate the open enlarged box from the cone, obtaining nonzero coefficients c with P(x)=Σ c_i x^s_i ≥0 on [a,b] and max c·y over the enlarged box equal to c·z=0. Thus every nonzero c_i selects the upper end for positive sign or the lower for negative sign.

Choose an extreme ray of nonnegative polynomials with coefficients in this same closed orthant (original zeros fixed) and vanishing on the factors of z. Such a ray exists by slicing with coefficient ℓ¹ norm one. This new polynomial still has zero integral under z and selects the same ends wherever nonzero. If it has r terms it has exactly r−1 roots counting multiplicity on [a,b]. Otherwise one can perturb in both directions within its support by an independent polynomial vanishing to at least the same orders at all its roots. The perturbation divided by the extreme polynomial extends to a bounded function on the compact interval, and small perturbations preserve every strict coefficient sign. This contradicts extremality. Hence coefficients strictly alternate on the support by the zero-count lemma below.

If r≤2k+1, any original fit on those readings integrates the polynomial strictly negatively, impossible. Otherwise select 2k+1 consecutive nonzero terms. An original subset fit differs from z with strictly alternating signs there because the uninflated boxes lie strictly inside. A difference of two k-fits cannot have this many alternations, by the cofactor argument below. This contradiction gives δ=0. For a=0, first shift nodes below η to η in each of the finitely many subset fits, enlarging all boxes by the maximum change, which tends to zero. Apply the positive-endpoint result and pass to a convergent subsequence of global k-fits using the time-zero mass bound.

### Sharpness

Take k distinct interior factors with strictly positive amplitudes. Around their trace impose 2k+1 intervals asking for small strictly alternating changes. The full request is impossible by the same cofactor argument. On any 2k readings the Jacobian in amplitudes and factors is invertible. A left null vector would give a generalized polynomial with 2k terms and k double zeros. Thus sufficiently small changes are simultaneously achievable on each proper subset by local inversion. The construction may even use consistent data by taking any >k-atom trace sufficiently close to the original k-atom trace on 2k+1 readings. All proper subsets interpolate locally, while a double-root polynomial excludes the full fit.

## Discovery beyond consecutive readings — a local test for a global fit

For any finite list of distinct increasing real sample times, let m(t)=∫x^t dμ on [a,b], 0<a<b≤1. Take k≥1, N≥2k+1 and μ with more than k support points. Allow independent positive downward and upward error budgets D_i,U_i. Measure distance by the least t≥0 for which a fit lies in [m_i−tD_i,m_i+tU_i] at every reading. Then

**The distance to k positive decays is exactly the largest distance on any 2k+1 readings.** The global best trace is unique. A finite exchange procedure finds a witnessing subset by successively replacing readings.

A consequence for experimental data needs no prescribed central trace. Given any closed finite reading intervals admitting at least one positive spectrum, they admit a k-atom spectrum iff every 2k+1 of them separately admits one. The fitting spectra on different subsets may differ. This also holds on [0,b] for nonnegative times starting at zero (by approximation as detailed below). The preceding section removes the positive-consistency assumption using this lemma.

### Derivation

On any 2k+1 samples move even-index readings down by tD_i, odd-index readings up by tU_i (zero-based local indices). Follow the ray to its last point in the cone generated by the sample vectors (x^s_i)_i. This cone is closed since a coordinate bounds total mass and the convex hull of the compact curve is compact. Its dual is nonnegative generalized polynomials P=Σc_i x^s_i. An r-term nonzero polynomial has at most r−1 positive zeros counting multiplicity, by dividing by its lowest power, differentiating and using Rolle inductively. Thus prescribed positive zeros totaling r−1 determine it up to scale, with strictly alternating coefficients. Indeed each consecutive-power-ordered evaluation minor for ordered nodes is positive by nonvanishing and continuity from exponents 0,1,… (confluent rows by divided differences and the same zero count). Use alternating cofactors.

A boundary measure is supported on zeros of a nonzero dual polynomial, hence has at most k atoms unless both endpoints and k−1 interiors occur. In fact **any support with twice the interior count plus endpoint count ≤2k and fewer than k interiors** can be covered by simple roots at both endpoints and k−1 double interior roots, padding with distinct extra interiors. Use all 2k+1 powers. Orient this polynomial positive inside. Its first coefficient is negative because it changes sign at a and has no smaller positive root. The alternating motion strictly increases its integral. A trace supported on those roots would instead give zero, so this support is impossible at positive contact. The starting μ is interior except possibly for the two-endpoint pattern. In that case every supporting functional is a positive multiple of that same polynomial and motion enters the interior (compactness of unit dual vectors). Exit occurs in finite time by the first coordinate. At exit there are exactly k interior atoms.

For any k-atom competitor on this subset, pad its factors to k distinct positive points. Take the generalized polynomial having those k double roots, positive elsewhere, with coefficients +,−,…,+. The competitor integrates it to zero. At smaller radius every coordinate contributes strictly more than at exit, where the integral is nonnegative. At equal radius equality requires every coordinate at the specified extreme. The representing measure is unique by independence of up to 2k distinct columns.

If an omitted reading violates its box at the subset radius, insert it with the sign of m minus fit. Between neighbors replace the neighbor with the matching sign. Outside the range replace the nearest end if signs match. An opposite sign outside is impossible. It would give 2k+2 alternating residuals including a length 2k+1 subsequence starting negative. On that subsequence the positive double-root polynomial for the current fit would integrate strictly negatively against μ. On the exchanged subset the old fit now has residuals of alternating signs at least the current budgets scaled by the radius, one strictly larger. Any competing fit within that radius must differ from the old fit by a weakly alternating vector with one strict coordinate. This is impossible because the difference uses ≤2k factors. Pad those factors to 2k distinct positive points and annihilate the vector by a strictly alternating cofactor vector. Thus radius strictly increases at each exchange, ensuring finite termination and the maximum formula.

For the interval consequence, center at any feasible μ. If it already has ≤k atoms we are done. Enlarge the intervals by η>0 on both sides to ensure positive budgets. The maximum formula gives a global fit for each η if every original subset has one. Pass to a convergent subsequence of weights and nodes using the mass bound. For a=0 first shift every factor below δ to δ in the central spectrum and in each of the finitely many subset witnesses, using 0⁰=1. Continuity gives enlarged intervals for all of them and the same limiting argument applies. The mass bound for the global fit uses the time-zero sample.

Literature connection. [Kammler, Chebyshev Approximation of Completely Monotonic Functions by Sums of Exponentials](https://epubs.siam.org/doi/10.1137/0713062) gives the classical continuous interval alternation context. The derivation here treats finite asymmetric boxes, subset exchange and consistency-conditioned feasibility directly. Priority for these variants is unassessed.

## Transfer to imaging and finite detector windows

The 2k+1 result extends beyond power samples. It suffices that a unit source at x in a compact interval gives positive continuous readings K_i(x), and every ordered square evaluation minor is strictly positive including coalesced columns (successive derivatives in x, through the needed orders). Indeed the same arguments use only independence, the count of zeros with multiplicities and alternating cofactors for ordered rows. The sign on the interior between endpoint roots in the boundary argument follows by expanding the determinant with a test column. With all prescribed roots double the orientation is positive for first coefficient positive, while one simple root to the right reverses it. These signs also hold at endpoint limits by continuity. For the irregular-time proof replace generalized polynomials by Σ c_i K_i(x). Sharpness uses the same derivative determinant. Slicing over a finite grid also transfers.

For example a point of intensity a at x observed at position t through a Gaussian of known width σ contributes

    a exp(−(t−x)²/(2σ²)) = exp(−t²/(2σ²)) · a exp(−x²/(2σ²)) · exp(tx/σ²).

Positive row scaling preserves intervals after scaling their ends, and positive column scaling renormalizes unknown source amplitudes. Exponential minors have the required signs by the earlier zero count. The common positive column factor preserves confluent determinants by triangular differentiation. Thus seven spatial readings suffice to witness that no three equal-width positive Gaussian lines fit. The same statement holds for integrated intensities over disjoint ordered detector windows of positive length with positive sensitivity, because determinant multilinearity integrates a strictly positive pointwise minor over the product of the windows. It also works for finite-duration, nonoverlapping decay acquisition gates. For these applications the support range is compact and the response profiles known. Overlapping windows require their own minor signs.

## Two uses of the short certificates

For arbitrary scalar central readings with strictly positive asymmetric budgets, on a positive compact interval, the global minimax fit is unique when there are ≥2k+1 readings. At radius zero uniqueness follows by independence. At positive radius, if the open optimal box meets the positive cone, center on that interior feasible trace and use the asymmetric exchange argument with directed widths to the box ends. The resulting rescaled radius must be one, since a strict fit would reduce the original radius. Otherwise use the extreme separating polynomial. If it has ≤2k+1 terms every optimal trace matches the selected extreme coordinates and uses only its zeros, at most one fewer than its term count. Independence gives uniqueness. If longer, any 2k+1 consecutive supported coordinates alternate. The difference from any other fit has weakly alternating signs there and therefore vanishes there by the cofactor identity. This too forces identical fits.

Consequently one can keep a 2k+1-reading basis even for an arbitrary point record with unequal errors. Start with a subset minimizer. If another reading violates its radius, adjoining it strictly raises the optimum by uniqueness. The Helly theorem on that enlarged subset yields a replacement basis retaining the new optimum. This terminates by finiteness. The argument assumes exact subset minimization. With a fixed tolerance and up to q arbitrary outliers, branching on an infeasible subset costs at most (2k+1)^q leaves, since every repair must remove at least one of those readings. The alternating-run implementation in “Missing data” groups many such forced removals.

## Instrument design — which readings deserve precision?

The 12-source calculation led to a surprise. Holding the first reading exact barely affects the threshold. Giving a limited budget of absolute-error reduction to a **contiguous block** is always optimal for the consecutive-time problem if precision can be divided continuously. A second calculation below shows how to locate the block.

### Weighted law, including exact readings

For the broader interval-matrix setting see [Rohn, Checking Properties of Interval Matrices](https://www.cs.cas.cz/~rohn/publist/92.pdf). The question here also requires the singular perturbation to use one consistent value per anti-diagonal and to represent a positive mixture on the allowed factor interval.

Here n=k+1 is the size of H, regardless of the actual support size ≥n. Use the consecutive moments m₀ through m_{2k} and errors |Δm_j|≤R w_j with w≥0 nonzero. Put J=diag((−1)^i), W_ij=w_{i+j}, C=JHJ. The first possible fit with at most k sources occurs at

    1/R* = λ = max_{q≠0} (qᵀWq)/(qᵀCq) = ρ(C⁻¹W).

Here W need not be positive semidefinite. With all widths positive and a>0, the preceding contact argument gives the corner trace m_j−R(−1)^j w_j on k distinct interior nodes. Its signed Hankel form C−RW is positive semidefinite with rank k. The largest generalized eigenvalue of W against C is therefore 1/R. To include arbitrary zeros and a=0, approximate by positive weights and shift factors into [η,1]. The variational value varies continuously because C stays positive definite, and is strictly positive by testing a positive vector. Take limits of the k-atom witnesses, bounded in mass. Their endpoint form is C−W/λ. It is positive semidefinite and singular. Any competitor with k factors must annihilate the square of a polynomial with those roots. Its alternating coefficients give q≥0 after the J transformation and possible global sign. Thus qᵀCq ≤ R qᵀWq, proving sharpness also in the limit.

For clarity, C⁻¹ is entrywise strictly positive. Cofactors of H after removing the checkerboard signs are positive by expanding each minor as the integral of products of two ordered generalized Vandermonde determinants (expand both determinants and permute the k integration variables, then divide by k!). At least k distinct positive support points are available. Thus C⁻¹W has strictly positive columns wherever W has nonzero columns. The corresponding principal block is positive, all other columns zero. Perron–Frobenius gives a simple leading eigenvalue with strictly positive right vector q, which is the Rayleigh maximum by symmetric similarity. Alternatively simplicity follows by subtracting a maximal multiple of one positive eigenvector from another and using positivity on that block. It follows that C−W/λ has rank exactly k. Therefore the limiting witness has exactly k distinct factors, all positive because q has positive constant term. Its annihilator gives

    Q(z) = Σ q_i z^i ∝ ∏(z+u_i),

where u_i are the witness factors. In particular Q² has strictly log-concave positive coefficients by Newton inequalities.

A practical check for an arbitrary box of 2k+1 consecutive samples **known to contain some positive trace** now needs just one positive-definiteness test. Form the Hankel matrix from lower endpoints at even indices and upper endpoints at odd indices. A k-fit exists iff that matrix fails to be positive definite. Indeed choose a feasible central trace and the directed slacks to these endpoints as w. For full rank the weighted motion reaches its k-fit by R=1 iff the corner has lost definiteness (the null direction at first loss stays nonpositive). If the central trace already has ≤k atoms, test its annihilator directly. Zero directed slack everywhere is immediate. A failed interval pivot alone does not decide nonpositivity.

### Continuous precision allocation

Take initial widths one, and allow reductions b_j in [0,1], Σb_j=B<2k+1. Maximize R* by minimizing λ(1−b). This is convex as a supremum of affine functions. The maximum is simple, so differentiating the normalized eigenproblem gives

    ∂λ/∂w_j = [z^j]Q(z)² / (qᵀCq).

At the optimum moving any available protection from a smaller marginal to a larger one would improve the objective. Conversely this ordering suffices by the supporting affine function from that same q. Strict log-concavity forces a contiguous protected block, with complete protection above a cutoff and at most two partly protected readings tied at its edges. Different optima would share a maximizing q at their midpoint by equality in convexity. Their difference would transfer protection between two tied positions, and the difference of the two anti-diagonal basis matrices would have to kill q. Their nonzero row sets differ, making this impossible. Thus the allocation is unique.

A split can really be necessary. For unit sources at 1/8 and 3/4 and B=1, leave widths (1,7/26,19/26). At R=13/80 the alternating corner is (147/80,147/160,147/320), a single decay with factor 1/2. Q(z)=z+1/2 gives squared coefficients (1/4,1,1), certifying optimality. Protecting just one whole reading misses the optimum.

### Calculation and independent engine check

Run `python3 -B perron.py > perron.log`. BallMatrix solves build interval C⁻¹. For any point vector u>0, the ratios u_i/(C⁻¹Wu)_i bracket R* by comparison with a nonnegative left eigenvector. Point rounding during power iteration therefore costs no validity. For the same twelve factors, equal absolute widths give 5.163601677779921409×10⁻¹¹¹⁸, exact mass and other widths one give 5.163602052501541858×10⁻¹¹¹⁸, and relative widths w=m give 2.174914753164832918×10⁻¹¹¹⁹ (dimensionless). Only w_11=1 with all other readings exact gives 3.165258575002644499×10⁻¹¹¹⁷. The log includes smaller clusters with spacing multiplier 10⁻⁵² and explicit scale settings in code.

For factors 1/4,1/2,3/4 of amplitude 256 each and widths (1,2,5,1,3), the exact pencil polynomial det(H−R JWJ) is 16384−322240R−6206R²+103R³. The first root is near 0.0507944437371745988792467. The script checks opposite polynomial signs at the certified endpoints. Independent Duck 2.3.5/core 0.11.3 GEN3_EXACT_PENCIL_SPECTRUM return ONE_HETERO_2 in pencil2.return gives the reciprocal monic polynomial with determinant prefactor 16384. The initial ONE_HETERO_1 was REFUSED with “Supply exactly the declared mathematical fields” (pencil.return). Replacing precision_bits by name in the payload matched mathematical.py L498. Both were ordinary submissions without declared controls. Inputs are pencil.json, pencil2.json and their .submitted.json files.

### An allocation schedule independent of amplitudes

For exactly k+1 factors x_0<…<x_k, the witness factors strictly interlace them for **every** nonzero width pattern if x_0>0. Write C⁻¹=Σ l_i l_iᵀ/a_i by interpolation, where l_i is the vector of absolute coefficients of the cardinal polynomial at x_i. All entries are positive. Since q=C⁻¹Wq/λ, Q is a positive combination of ∏_{j≠i}(z+x_j). Substitution at −x_i gives strictly alternating signs. Consequently for monic Q, every marginal numerator lies between binom(2k,j)x_0^(2k−j) and binom(2k,j)x_k^(2k−j). When these bounds separate, a single sort gives the optimal schedule for **all budgets and all positive amplitudes**, including indivisible whole-reading choices at integer budgets.

`python3 -B design.py > design.log` checks rational separation for the twelve-source band. Protect readings in order

    12 11 13 10 14 9 15 8 16 7 17 6 18 5 19 4 3 20 2 21 1 22 0.

For amplitudes j as above, protecting 1, 6, 12, 18 or 22 readings fully gives thresholds about 6.19252×10⁻¹¹¹⁸, 2.58825×10⁻¹¹¹⁷, 5.90895×10⁻¹¹¹⁶, 1.36350×10⁻¹¹¹³ and 7.11536×10⁻¹¹¹¹ respectively. The script also checks the split example against all three indivisible choices, whose best threshold is about 0.161650805495171 versus 0.1625.

## Indivisible precision — no gaps, and a binary search

Now allow only widths zero or one, with exactly h readings protected (zero), 1≤h≤2k. **Every optimum is a contiguous block. Moreover the loss λ as that block slides is strictly decreasing then strictly increasing, allowing one adjacent tie at its minimum.** Comparing neighboring blocks therefore locates the best design in logarithmically many eigenvalue evaluations.

Here is the mechanism. Use k+1 quadrature factors x_0<…<x_k in [0,1] representing H. If the original support is larger, form the monic polynomial of degree k+1 orthogonal through degree k by solving in H using the next moment of μ. This is an existence argument for the proof. The allocation algorithm only needs H. The same sign-change and interpolation argument as above gives simple interior nodes and positive weights exact through degree 2k+1. The interlacing argument for Q then applies. If exactly k+1 original factors include zero, each cardinal absolute coefficient vector is nonnegative with positive leading term. The positive-combination argument can have a zero multiplier, so by shifting nodes and taking limits use weak interlacing. All interior x_i and all witness factors are still positive.

For two designs w,w′ with maximizing polynomials Q,Q′ the exact comparison is

    (λ′−λ) qᵀCq′ = Σ (w′_j−w_j) [z^j]QQ′.

The multiplier on the left is positive since Cq′=W′q′/λ′. Fix Q and put A=Q∏_{i=1}^{k−1}(z+x_i), with coefficients d_i extended by zero. As Q′ varies, coefficients of QQ′ lie between those of (1+z)A and zA in the sense that **every later/earlier coefficient ratio is at least the ratio for (1+z)A and at most that for zA** (cross multiply if zero). Indeed interlacing brackets the ordered roots in magnitude by (0,x_1,…,x_{k−1}) and (x_1,…,x_{k−1},1). Increasing a factor parameter u in (z+u)P decreases later/earlier ratios by log-concavity of the coefficients of P. This follows immediately by expanding (P_{i−1}+uP_i) at two indices.

Suppose an optimal design protects a,c but misses b with a<b<c. Swap a with b, then independently c with b. Optimality gives coefficient a at least b in the first cross product, and c at least b in the second. Log-concavity brings these comparisons to indices b−1 and b+1 respectively. The two extremal polynomials imply

    d_{b−2}+d_{b−1} ≥ d_{b−1}+d_b,      d_b ≥ d_{b−1}.

This contradicts strict log-concavity (including d_{−1}=0). Thus no gap exists. The key was comparing **cross products**. Bounding two unrelated squares loses the shared Q.

For a block starting at j, a weak local maximum of λ at an interior start would require the preceding cross product to have coefficient j−1 at least j+h−1, and the following cross product to have j at most j+h. Applying the same bounds with Q fixed at j gives

    d_{j−2}+d_{j−1} ≥ d_{j+h−2}+d_{j+h−1},      d_{j−1} ≤ d_{j+h−1}.

Strict log-concavity gives d_{j−2}<d_{j+h−2}, a contradiction. Excluding every weak local maximum gives the stated shape, including endpoints.

### Log-concave budgets, exhaustive checks and a golden-ratio exception

The two discrete arguments hold for any strictly positive log-concave base widths g_i, where protection changes g_i to zero. Compare scaled coefficients g_i[z^i]QQ′. In the local maximum argument, put R=g_j/g_{j+h}. Then d_{j+h−1}≥R d_{j−1}, hence d_{j+h−2}>R d_{j−2} by strict log-concavity (also true at j=1). Since R≥g_{j−1}/g_{j+h−1}, the preceding comparison is impossible. Taking j=b and h=1 in the same pair of inequalities handles a gap. Continuous protection by fractions of g_i likewise multiplies the marginal coefficients by g_i, preserving strict log-concavity.

`python3 -B binary.py > binary.log` enumerates 43,632 nontrivial masks for 24 deterministic experiments (seed 10401, k=1…6, four per k with uniform or quadratic log-concave base widths). All optimal masks were contiguous, with the predicted ordering of block losses. Integer-scaled cardinal inverses and positive-vector Fraction bounds separate the competing values. A first version binary_first.py finished this enumeration then stopped on the extra relative-error case because it demanded a unique winner. See binary_first.log. The corrected version separates the relative test, allowing ties. The current log combines the first enumeration and the corrected relative call.

Relative errors behave differently. For k=1 and 0<γ=m₁/√(m₀m₂)<1, give two of three readings exact precision, letting only the remaining one vary by its own size times R. Releasing either endpoint gives R=1−γ². Releasing the middle gives R=1/γ−1 by the rank-one equation m₁²=m₀m₂. Thus the unique best protected pair is **disconnected iff γ<(√5−1)/2**. At γ=1/10 from 99δ₀+δ₁ it achieves 9 versus 0.99. When only one reading is protected the two endpoint choices tie because (1−R)=γ²(1+R)² for either endpoint, while protecting the middle gives 1−γ. The logged example gives 0.961524227… versus 0.9. The relative output uses integer bounds scaled by 10¹⁰, with bit i indicating protection of reading i.

### Exploring successive budgets

In all 24 binary enumerations the winning blocks also grew by adding one neighbor at each step. `python3 -B nested.py > nested.log` screened 14,000 further deterministic cases (seed 13843, 2,000 for each k=2…8) using only the comparisons needed by unimodality. At budget one scan to the peak of R. Given the previous start j, exclude starts beyond j−1,j by the neighboring comparisons and pick the better of those two, respecting endpoints. The generated integer cardinal inverse uses unnormalized factors (1000z+t) for nodes t/1000. The positive multiplier pows_i absorbs the squared interpolation denominator and reciprocal amplitude, giving legitimate positive amplitudes. Geometric widths are log-concave. All comparisons separated, with no broken nesting. Universal nesting remains open. The no-gap argument does not directly compare crossings at different budgets because the two comparisons need not share Q.

## From split schedules to a discrete Gaussian spectrum

For N=k+1 sources indexed i=0,…,k, choose 0<s<1 and

    x_i = s^(2(k−i)),     a_i = s^(2i²).

These include one constant background. Multiplying every factor by a common positive constant below one scales both signal and allowed absolute deviation at reading j by its j-th power. This moves the background below one and preserves the optimal relative threshold when the fit domain is scaled with it. Protect k+1 readings out of 2k+1, allowing relative error R on the rest. For sufficiently small s **the unique optimal set is all even times**, with k gaps. The following gives the exact threshold for this schedule and a range uniform in N.

Write H=D G² D, where D_ii=s^(2ki−i²), G_ij=s^((i−j)²). This follows by completing the square in each term of the moment sum. After dividing out D on both sides, split G²=A+B into same-parity and opposite-parity entries. With J the diagonal parity matrix, the signed corner is A−(1+R)B. Thus

    ρ = max_v vᵀBv / vᵀAv,   R_even = 1/ρ−1 = 2/(σ_N²−1),
    σ_N = ||G J G⁻¹||₂.

Indeed (1+ρ)/(1−ρ) is the largest ratio ||Gv||²/||GJv||². Equivalently ρ is the largest normalized inner product of an even-power combination with an odd-power combination in L²(μ), by independently rescaling the two combinations to equal norms. Any other schedule of this size leaves an even reading unprotected, so testing its coordinate vector in the corner form gives R≤1. Consequently whenever R_even>1 the alternating schedule wins strictly.

### Small s, fixed N

For θ=π/(N+1), let P be adjacency on a path of N sites. G=I+sP+O(s⁴). Hence A=I+s²P²+O(s⁴), B=2sP+O(s⁵), since the distance-two band of G connects equal parities. The maximizing quotient differs by O(s⁵) from that of 2sP against I+s²P² by uniform bounds on unit vectors. Its maximum for small s is at the top path eigenvalue 2cosθ (sine eigenvectors). Thus

    R_even = 1/(4s cosθ) − 1 + s cosθ + O(s³).

The first attempt counted only the diagonal of P². parity_first.py and parity_first.log retain the resulting assertion failure at k=2,s=0.01. Including distance-two entries produced the cosine correction. `python3 -B parity.py > parity.log` uses native π and sine/cosine at 480 trits, then checks the two trial radii differing from the displayed three terms by ±10s³. Positive LDL pivots at the lower trial and a strictly negative pivot at the upper certify every bracket for k=1,2,3,5,8,13,21,34 and s=10⁻²,10⁻⁴⁰. For N=35 and s=0.01 the bracket is centered at the three-term expression (approximately 24.105457885564602), with half-width 0.00001. Every rival schedule gives at most one.

### Many sources at fixed s — a theta law with an edge correction

Put f(t)=1+2Σ_{j≥1}s^(j²)cos(jt), F=f(0), L=f(π), a=Σ j²s^(j²), b=Σ (−1)^(j+1)j²s^(j²) (both sums start at one), r=(F/L)². For fixed 0<s<1,

    R_even(N) = 2/(r−1) + C/(N+1)² + O_s(N⁻³),
    C = 4π² r (a/F+b/L)/(r−1)².

The limiting value is a lower bound at every finite size. Thus the disconnected schedule is uniquely optimal for **every** N≥2 when F/L≤√3. The crossing is at s≈0.13406113161154220243314159266717207. This is the sharp uniform cutoff for R_even>1. Optimality may persist for larger s.

Here is a derivation including the boundaries. With z=e^(it), f is proportional to the product over m≥1 of (1+s^(2m−1)z)(1+s^(2m−1)/z). Indeed replacing z by s²z divides the product by sz, forcing Laurent coefficients proportional to s^(j²) by comparison. Convergence on compact annuli justifies the expansion. Every paired factor is positive affine increasing in cos t, so f is convex increasing in that variable and L>0. The ratio F/L increases strictly from one to infinity by the product.

Let h=π/(N+1), X(t)=2−2cos t. The Fourier quadratic form of a zero-extended vector shows λ_min(G)≥L+bX(h), by the tangent bound f(π+t)≥L+bX(t) and the first Dirichlet eigenvalue X(h). Each symmetric j-th off-diagonal is a disjoint union of paths of maximum length ceil(N/j). Thus

    λ_max(G) ≤ 1 + 2Σ s^(j²) cos(π/(ceil(N/j)+1))
             = F − a h² + O_s(N⁻³).

For j≤N the angle differs from jh by O(j²/N²), so the cosine error is O(j³/N³). The Gaussian tail absorbs j>N. This bounds σ_N from above by the ratio of the two eigenvalue bounds, strictly below F/L.

For the matching lower bound, use the normalized first sine vector u in ||Gu||/||JGJu||. Zero-extend it to all integers. Its j-step difference norm is at most j times the one-step norm by telescoping, giving ||Gu||≥uᵀGu≥F−aX(h). For the denominator allow the full convolution, increasing the norm. Its squared multiplier f(π+t)² is bounded above by L²+2LbX(t)+O_s(X(t)²) uniformly. The average of X² against the normalized Fourier energy of u is X(h)²+4 sin²h/(N+1), obtained by squaring the discrete Laplacian on the extended vector including the two exterior sites. This gives ||JGJu||≤L+bh²+O_s(N⁻³). Expanding the two-sided ratio and 2/(σ_N²−1) gives the formula.

The finite thresholds decrease strictly with N. The inverse of G has checkerboard signs by positive ordered generalized Vandermonde minors after factoring its row and column scales. Inverting the extension by one row and column adds a rank-one correction to the old inverse with those same signs (the off-block inverse column is strictly checkerboard and the Schur complement positive). Hence G|G⁻¹|, whose norm is σ_N, strictly increases on its old leading block. Positive singular vectors give strict increase of the norm.

`python3 -B theta.py > theta.log` brackets the crossing with 180 bisections at scale 160, truncating the theta sums after 24 with a geometric bound from term 25. At s=1/8 the limiting radius is 1.1259154453109951887765755343… and C≈9.2398051475390667503650765955. Direct interval LDL on the normalized finite matrices at N=8,16,32,64,128 brackets (N+1)³ times the residual after the correction in [75/16,175/32], [75/32,25/8], [25/32,25/16], [0,25/32], [0,25/32], respectively. These are rounding enclosures for finite calculations. The asymptotic order follows from the argument above.

## How much can a whole-reading design match divisible precision?

The Gaussian family gives an allocation law at every budget and an exact restriction on when binary choices can attain it. Throughout this section take fixed 0<s<1 and N→∞. Protect a fraction p of total relative width, leaving fractions w_j∈[0,1] of the individual widths m_j. Write λ for reciprocal collapse radius (zero if every sample is exact). Define α=(F²+L²)/2 and β=(F²−L²)/2. The optimum λ tends to

    Λ(p) = [α max(1−2p,0) + β min(1,2−2p)] / L².

Thus each unit of calibration spent up to half the budget has a larger marginal effect than the rest. Uniformly shrink even widths to zero first, then odd widths. This asymptotic prescription holds even when finite optima have boundary adjustments.

**Only p=0, 1/2, 3/4, 1 can be attained by whole-reading schedules** in the sense of a sequence of binary designs approaching both the fraction and the divisible optimum. At 1/2 protect all even readings. At 3/4 leave just the readings 1 mod 4 (or 3 mod 4) unprotected. The four-step rule comes from a zero of a discrete Gaussian sampled halfway between sites. This restriction concerns the present family and relative widths.

### Finite bounds and proof

Write T=G², C=JTJ and W_ij=T_ij w_{i+j} in normalized coordinates. Then λ=max vᵀWv/vᵀCv. On the infinite integer lattice, T_ij depends only on i−j. Completing the square shows

    T_{i,2l−i} = E s^(2(i−l)²),       E=Σ_{n∈ℤ}s^(2n²),
    T_{i,2l+1−i} = O s^(2(i−l−1/2)²), O=Σ_{n∈ℤ}s^(2(n−1/2)²).

Thus an even anti-diagonal has sum E²=α and an odd one O²=β, also seen by taking full and parity-signed row sums F² and L². Finite truncation only decreases entries. For total remaining width M, put b=min(1,M/(N−1)) and a=(M−(N−1)b)/N. Uniform widths a on evens and b on odds give λ≤Λ_N=(αa+βb)/L² by row sums and C≥L²I. At three quarters, keeping precisely one odd residue class modulo four yields row sums ≤β/2, since reflection about the center of a half-integer Gaussian pairs opposite parities. This gives λ≤β/(2L²).

For a matching lower bound test the all-ones vector. Let D=4FΣ_{j≥1} j s^(j²). Across N rows the missing Gaussian mass of G is at most 2Σ j s^(j²). Therefore NF²−1ᵀT1≤D and |1ᵀC1−NL²|≤D by comparing squared row sums, ordinary and signed, with their infinite values. Total anti-diagonal loss is at most D−β since there are N even and N−1 odd anti-diagonals. If e=Σ_{even} w_j−Na≥0 is width left on evens beyond the prescription, then

    λ ≥ (N L² Λ_N + L² e − D)/(N L² + D)

whenever the numerator is positive (otherwise trivial). This gives the limit. For the half schedule M=N−1 **every** optimal binary design has at most D(1+Λ_N)/L² exceptions of each parity, independently of N. Indeed compare with the all-even protection bound. At any budget attaining the limit requires e=o(N).

### Why the other densities cannot tie

Let a binary sequence of designs attain the limit. Because λC−W is positive semidefinite with bounded operator norm (s fixed), the o(N) gap on the ones vector implies ||(λC−W)1||²=o(N) by diagonalization. Finite boundary losses in row sums have bounded ℓ¹ and ℓ² norms. The vanishing fraction of defects in the saturated parity also contributes o(N) squared norm by bounded Gaussian convolution. Thus on the unsaturated parity the deviations from its target constant must convolve to squared norm o(N) with its infinite kernel above. Here take deviations supported on the finite sample indices and zero outside. The omitted constant tails at both ends and convolution outside the row window have bounded ℓ² by Gaussian decay.

Below half protection the variable sequence is even. Its convolution multiplier E Σ s^(2n²)e^(int) is bounded away from zero by the product argument for f. Parseval forces mean-square convergence to 1−2p, impossible for binary values strictly between the endpoints. Above half, odd widths use a kernel whose Laurent series Σ s^(2(n−1/2)²) z^n equals

    const · (1+z) ∏_{j≥1}(1+s^(4j) z)(1+s^(4j)/z).

This follows by replacing z by z/s² in the earlier product with parameter s². The infinite product is bounded away from zero on the unit circle. Parseval now forces neighboring **sums** of odd widths to converge in mean square to 2(2−2p). These sums are integers 0,1,2. Only p=3/4 works in the open interval. There, all but o(N) adjacent odd pairs must have sum one. This also excludes a repeating pair of released odd readings followed by a pair of protected odd readings.

### Finite instrument check

`python3 -B allocation.py > allocation.log` uses 160-trit interval LDL to bracket λ with denominator 2¹⁹. At s=1/4,N=64 the half schedule has numerator between 2042220 and 2042221. With 16 of 127 readings free, residues 1 mod 4 give [1021383,1021384] while residues 1 and 3 mod 8 give [1141781,1141782]. The former passes the limiting upper bound β/(2L²)≈1.95417137314 and the latter exceeds it. N=8,16,32 are also logged. The first harness allocation_first.py expected N odd readings rather than N−1 and halted at its count assertion (allocation_first.err and allocation_first.log). The corrected count leaves all sample sets unchanged.

## A grid can destroy the short-certificate theorem

Restricting the possible factors to a finite list can **increase** the number of measurements required to diagnose infeasibility. With two continuous factors at most five readings are needed. With a 256-point list, the explicit example below needs at least 128. In general write H_k(G) for the worst, over positive grids of G distinct factors, of the size of a smallest infeasible subcollection of interval readings for ≤k atoms, where G≥k. Then

    H_1(G) ≤ 4 (sharp for G=2),
    floor((G−k+2)/2) ≤ H_k(G) ≤ 2(k+1) binom(G−1,k−1)   (k≥2, lower construction for even G−k+2).

For odd G−k+2 add one unused grid point in a sufficiently small neighborhood of an existing point. Infeasibility persists by compactness with bounded total mass, while all deletion witnesses remain. Thus the growth for two sources is linear. For k=1 take factors 1/4,1 and readings requiring m₀≥1, m₁≤1, m₂≤1/2, m₃≥1/8, capping all at 10 with lower bounds at least zero. Each factor separately fails, and deletion of any one bound lets one factor work. A factor 1/2 of amplitude one fits without a grid.

### Upper bound by slicing

Fix the smallest k−1 selected grid factors (zero weights may pad any support), and allow the last factor y to vary continuously above them. Each infeasible y admits a separating polynomial P with ≤k+1 terms. Indeed impose nonnegativity at the k nodes and take an extreme ray in the separating coefficient orthant. The maximum of the linear functional on the data box is linear in this orthant, so some extreme ray has negative maximum. With r nonzero coefficients, at least r−1 node constraints must bind for extremality. At most r−1 can bind by zero counting. If y is absent from the binding nodes, coefficient ratios and signs at y are constant in the sense of a fixed ray with unchanged evaluation sign. This witness then excludes the whole slice.

Otherwise the alternating cofactor vector depends on y and r−2 fixed nodes. Its coefficient signs and evaluation signs on all other fixed nodes remain unchanged as y varies. Its maximum on the box is a fixed linear combination of its cofactors, hence a generalized polynomial in y on the same r powers. It vanishes at the r−2 fixed binding nodes by repeated determinant rows. It has at most one further zero, so the infeasible region witnessed by that choice is a one-sided interval or the entire slice. Feasible y therefore form an interval. If no grid y is feasible, at most two of the excluding intervals cover all remaining grid choices (take the longest prefix and suffix). Each uses at most k+1 readings. Sum over the possible initial choices. This gives a practical pruning operation for a grid search.

### Lower bound by constructing many individually necessary readings

Take k anchors X=(M,M+1,…,M+k−1) with unit masses, using scale 2M for factors, so measurements in the construction are multiplied by (2M)^t. Fix the first k moments, degrees 0,…,k−1, exactly at their anchor values. Use n≥2 replacements near the first anchor and n near the second, retaining the remaining k−2 singleton anchors. Sufficiently small neighborhoods force one node in each cluster. Indeed the cardinal polynomial for any missing cluster has integral 1 at the anchors and tends uniformly to zero on all other clusters. Mass equals k. Weights for each selection are then unique, continuous and positive near the anchors.

Let P(z)=∏(z−X_l). Shift the first two nodes by η i/P′(X₀), η y_j/P′(X₁) for i,j=0,…,n−1. For degree t=k+r the first variation divided by η is

    i h_r(X,X₀) + y_j h_r(X,X₁),

where h_r denotes the complete homogeneous polynomial on the listed variables (one anchor repeated). Indeed subtract the degree <k interpolant of z^t on the original nodes. Its integral is fixed and the residual vanishes at each node, killing the weight derivatives. Division by P gives quotient h_r(X,z) by expanding ∏(1−X_l u)⁻¹, yielding the stated node derivatives.

Set a_i=h_{n−i}(X,X₀)/h_{n−i}(X,X₁). These increase strictly toward one with i and all can be made >1−1/(4n) by taking M large. To see strictness, h_r(X,z)=Σ_{l=0}^r h_{r−l}(X) z^l. The coefficients h_r(X) are log-concave by convolution of geometric sequences (all two-row ordered minors of each lower triangular Toeplitz matrix are nonnegative, hence so are those of their product). Increasing r thus shifts relative coefficient weight toward higher l, with a new last term. The evaluation ratio at smaller versus larger z strictly decreases.

Take y₀=0 and a_i<y_i−y_{i+1}<a_{i+1}. At degree k+n−i the diagonal choice (i,i) uniquely maximizes the moment among diagonal choices, by the signs of successive differences of a_i j+y_j. At degree k all diagonal variations i+y_i lie in [0,1/4], whereas i+y_{i+1}<0. These strict orders persist for sufficiently small η. Put an upper bound just below each unique maximum, above all other diagonal values, and a lower bound at degree k separating the two groups. Every diagonal choice violates its own upper bound alone. For fixed i, moments of degrees ≥k increase with y. Indeed the same interpolation derivative at the moved nodes multiplies the positive current weight by the ratio of the current and original P′ at node one, times a positive h_r. Therefore j<i fails the upper bound for i and j>i fails the lower bound. Deleting any one of the n upper bounds allows its own diagonal witness. Intersect each one-sided interval with the physical range [0,k] after undoing the scaling.

### Reproducible grid data

`python3 -B grid.py > grid.log` supplies k,n = (2,4), (2,128), (3,72), (6,96), (10,128). Files grid_k_n.json use decimal strings for exact rationals (including slash fractions), and integers divided by 3^trits for the bounds in scaled units. Divide nodes by 2M and readings at degree t by (2M)^t to obtain ordinary factors and readings. First k moments equal Σ_{l=0}^{k−1} (M+l)^t in scaled units. The lower bound follows at k and upper bounds run through k+n. The script checks the off-cluster cardinal bound kδ(k+1)^(k−2)<1 for maximum displacement δ. Positivity throughout the small rectangle follows by continuity from the anchors, since a first zero weight would contradict that bound. At 330 trits it solves the shifted-power Vandermonde systems and directly separates all required diagonal and adjacent comparisons, independently of the first-order approximation. SHA-256 values are in grid.log.

## When the candidate list needs more readings than it has entries

The linear lower bound above grows to **quadratic for three sources and cubic for four**, matching the slicing upper bound in order for each fixed k=2,3,4. More generally,

    H_k(G) ≥ c_k G^(floor(k/2)+1)    for fixed k≥4 and G sufficiently large.

Here c_k is positive. The orders apply to all sufficiently large grid sizes because a grid can be padded by factors arbitrarily close to existing ones. A sequence of fits as the extra factors converge would give a fit on the original grid by the fixed mass bound, while every deletion witness survives padding.

The construction can require vastly more readings than grid points. For k=24 a grid of 25,998 positive factors has a finite interval dataset requiring at least 10³⁹ readings to detect infeasibility. This is a compressed mathematical construction. Its extreme conditioning and time span are explicit. The proof uses integer sample times throughout. For k≥5 the gap between this exponent and k−1 is open.

### Three sources — encoding two digits

Take m≥2 and offsets X=(0,m−1,m), unit anchor masses, and true factors (1+X_i/M)/2. Keep degrees 0,1,2 fixed. Write P(z)=∏(z−X_i), and replace X_i by X_i+z_i/(M²P′(X_i)), choosing

    z₀ = −i − m(m−1)i²/(4M),    0≤i<m,
    z₁ = −j + (m−1)j²/(4M),     0≤j<m,
    z₂ = l − m l²/(4M),          0≤l≤2m−2.

At l=i+j their sum is −(mi+j)²/(4M). With fixed m, divide the moment change at 3+r for factors M+X by M⁻² binom(r+3,3) M^r. The interpolation derivative above and expansion of the complete homogeneous polynomial give

    Σ z_i + r/(4M) Σ z_i (Σ X_j + X_i) + O_m(M⁻²).

Indeed the normalized polynomial is an average of products of r terms 1+X/M over all weak compositions among four variables. The average exponent per variable is r/4. Displacements and changes in weights introduce O_m(M⁻²) in this normalized formula. At l=i+j put u=mi+j and r=2v. The expression becomes (−u²+2vu)/(4M)+O_m(M⁻²), uniquely largest for u=v when M is large. Choose an upper bound between the largest and second largest at each v=0,…,m²−1. A lower bound at degree three blocks l<i+j. Larger l violate the upper at v=u by monotonicity. Thus m² upper readings are individually essential with 4m−1 grid factors.

`python3 -B parabola.py > parabola.log` tests m=2,8,16,32 with samcalc at 408 trits. At m=32 the 127-point grid needs 1,024 upper readings. The script checks all diagonal maxima by separated endpoint comparisons, positivity, the cardinal bound and the adjacent lower comparison. Each parabola_m.json gives the offset clusters, M and the lower and upper values in units 2^(−t)3^(−408) at t=3 and t=3+2v respectively. Its first three readings are exact moments of the unit anchors. For every construction here with more than 2k+1 indispensable readings, the continuous-factor version actually admits a k-fit by the Helly theorem. Thus even a physically feasible input can exhibit this grid obstruction. m determines every row. The logs give hashes.

### A cubic converts interacting shifts to one square

For k≥4 set p=floor(k/2)+1, fix base m≥2 and put n=m^p. Among k increasing offsets X_i choose p+1 active positions J starting with indices k mod 2 through (k mod 2)+3, then every second position up to k−1. Put offsets −m^(p−1),…,−m,−1,0 there. Fill every skipped internal position by the midpoint, and an unused leading position one unit lower. Gaps are at least 1/2. Let d be the monic cubic with roots at the midpoints of the first three active gaps. With P(z)=∏(z−X_i) the signs of d(X_i) and P′(X_i) agree on every active position. This is why skipping alternate positions works. Use positive masses a_i=1/(P′(X_i)d(X_i)) there and unit masses elsewhere.

Keep the first k moments at anchor values. Use δ=1/M and factors (1+δY_i)/2, where

    Y_i = X_i + δ d(X_i) [z_i + δ d′(X_i) z_i²/2].

Index positions from zero. On the first p active positions choose digits z_i=0,…,m−1 independently. On the last choose an integer from −p(m−1) through zero. All other z_i=0. The grid has 2p(m−1)+k entries. If Σz_i=0, the last digit balances the others and D=−Σ X_i z_i is their distinct base-m integer 0,…,n−1.

At t=k+r let Δ_t be the change in the t-th moment from the anchor trace, multiplied by 2^t M^(k+1)/binom(t,k). Put Z_i=z_i+δ d′(X_i)z_i²/2. The exact formula is

    Δ_t = Σ_i Z_i ∏_{j≠i}(1−δ d(X_j)Z_j/(X_i−X_j))
            · h_r(1+δY₀,…,1+δY_{k−1},1+δX_i) / binom(t,k),

where the last factor is inside the sum. Here h_r is the sum of all monomials of total degree r in its k+1 arguments. To see it, interpolate the power at the **moved** nodes and subtract the interpolant. The old and moved measures agree on every polynomial of degree <k. Hence the difference is minus the integral of the residual on the old anchors. The quotient after dividing by the moved node polynomial is h_r, giving this expression without solving for the moved amplitudes.

The constant term is Σz_i. On the zero-sum slice the coefficient of δ is

    Σ d′(X_i) z_i²/2 + Σ_{i<j} [(d(X_i)−d(X_j))/(X_i−X_j)] z_i z_j − rD/(k+1)
      = D²/2 − rD/(k+1).

Indeed for d(x)=x³+bx²+cx+e the divided difference is x²+xy+y²+b(x+y)+c. Including the diagonal derivative at half weight, all terms except xy vanish against a zero sum. This mixed term supplies all digit interactions at once.

At times t=k+(k+1)v for 0≤v<n require

    Δ_t ≥ δ (−v²/2 + 1/4).

At t=k also impose Δ_k≤1/2. Positive digit sums violate the upper bound and negative sums violate the first lower bound. For balanced digits the difference above the lower bound is δ[(D−v)²/2−1/4] to first order. Thus exactly the row v=D excludes that candidate. Deleting that reading permits the candidate, even if the upper bound is retained. In the original unscaled readings every one-sided lower constraint can use total anchor mass as its upper endpoint.

### Uniform rational certificate

The following bounds avoid enumerating n² comparisons. Put Z=p(m−1), S=Σ_i(Z+|d′(X_i)|Z²/2), U=max_i(1,|X_i|,|d(X_i)|S) and ρ=1/[8(k+(k+1)(n−1)+1)U]. Choose M strictly larger than

    max(16S/ρ², 4U, (Σa_i/min a_i) 2U (4U+2)^(k−2)).

In the weighted coefficient norm Σ|c_j|ρ^j the polynomial for Δ_t has norm ≤2S. Each product factor has norm ≤1+2ρU, as does each argument of h_r. The binomial divisor averages exactly binom(t,k) monomials. The combined bound S(1+2ρU)^(k−1+r)≤2S follows. Hence the tail past the linear term is at most 2S(δ/ρ)²<δ/8 and the deviation from the constant at most 2Sδ/ρ<1/4. These bounds settle every sign used above. Displacements are ≤δU. The cardinal bound for a missing cluster is at most 2δU(4U+2)^(k−2) times total mass, strictly below the smallest anchor mass. As before, this forces all clusters and positive weights along each interpolation path. The digit map is injective because the quadratic correction cannot reverse a unit increment under the same bounds.

`python3 -B cubic.py > cubic.log` constructs the rational bounds for (k,m)=(4,4),(6,3),(7,3),(8,10),(12,100),(24,1000). It directly solves and compares every balanced candidate against every lower bound for the first three, with respectively 4,096, 6,561 and 6,561 interval comparisons. For the last three the uniform inequalities cover n=10⁵,10¹⁴,10³⁹. The last M has 5,273 decimal digits. The first script used a scale insufficient for the M^(−k−2) differences at k=6. The second corrected scale by k and reached Python’s 4,300-digit string conversion limit when printing the last M size. The retained cubic_first and cubic_second scripts, logs and error files distinguish these implementation limits. The final script raises the display limit.

## Missing data — a sharp worst-erasure theorem

The 108-reading example raised a practical question. If q readings are lost, which loss most weakens the search for a fourth source? A calculation with alternating runs gave a repeated answer that leads to a general theorem.

### The experiment with unequal budgets

For the exact asymmetric data at the start of the report, for **each q from 1 to 12 the unique worst loss is the earliest q sampled times**. Here worst means the smallest remaining three-source fit radius. With one loss the radius is about 0.003158163988647, with four 0.00002971994263923, with eight 8.286279862095×10⁻⁸ and with twelve 1.672168658713×10⁻¹⁰. Twelve losses have 2,788,629,694,000,605 possible patterns. A certificate with 584 visited cases covers them all.

For a proposed threshold and a trial three-source fit, keep the readings whose signed errors exceed the threshold times their respective budgets. Group them into consecutive same-sign runs after dropping the other readings. If seven alternating runs survive, any fit meeting the threshold must differ from the trial fit with at least six sign changes, impossible. Therefore a successful deletion must remove **every member of at least one run**. Branch on those seven options, discard branches over budget, and merge repeated deletion sets. Each partial deletion may use a different trial model. Thus a short sign certificate can handle vast numbers of correlated deletion patterns.

The exploratory search `python3 -B erase.py > erase.log` suggested the prefix pattern. An initial solve went outside the physical domain after four deletions (erase_first.py, erase_first.log, erase_first.err). Moving the seed times with the surviving start and using the slower three factors as initial guesses when that start is ≥3 corrected it. Search is separate from certification. Run `python3 -B erasure_graph.py > erasure_graph.log` for the 114-trit witness collection erase_data.json. Then `python3 -B verify_erasure.py > verify_erasure.log` independently checks every claimed comparison using exact integer powers and Fraction inputs, without a solve. Each row gives q, visited sets and the two bound numerators over 3¹¹⁴. On the prefix it verifies the feasible upper bound and alternating lower bound. Every other branch has seven runs strictly beyond the prefix upper bound, or is excluded by the deletion budget. The graph contains 591 distinct trial records shared across the thirteen budgets.

### General law for regular or increasingly frequent sampling

Let 1≤q≤N−(2k+1). Consider a finite positive mixture on [a,b] with 0<a<b≤1 and more than k distinct support points. Suppose sample times are strictly increasing with **nonincreasing gaps** and at least 2k+1 will remain. Suppose each positive error budget, upward and downward separately, divided by b^t is nondecreasing with time. Then deleting the first q samples uniquely minimizes the remaining k-source radius. Equal spacing and equal absolute errors are a special case. At a=0 with positive times or time zero included, a limiting non-strict version applies when the fit amplitudes remain bounded. The irregular, asymmetric experiment above has its own exact certificate because the theorem's schedule conditions need not apply to it.

Here is the proof. Divide observations and budgets by b^t so all factors are ≤1. For a 2k+1 tuple reverse the times and write d_j=T−t_j in increasing order, using the same T for all comparisons. Write z=−log(x/b) for an original factor x. Its column as a function of d is exp(zd), with positive amplitude multiplier exp(−zT). For k prescribed distinct candidate rates τ_l, take

    P(z)=Σ c_i exp(d_i z)

with double roots at those rates, positive elsewhere. Its coefficients alternate starting positive. The tuple optimum equals the **minimum** over candidate rates of

    ∫ exp(−Tz) P(z) dμ / Σ |c_i| w_i,

where μ here is pushed to z and w_i is the downward budget for positive c_i and upward for negative c_i. For each choice the quotient bounds from below the error of every fit on those factors, since the signed sum annihilates that fit. The tuple contact fit attains equality, establishing the minimum. Reversal leaves the sign pattern unchanged since the tuple length is odd.

Fix the rates and an evaluation point z distinct from them. Normalize P(z)=1. Form a square matrix V with column v(d_j) consisting of exp(τ_l d_j), d_j exp(τ_l d_j) for each l, and exp(z d_j) last. Then c=V⁻¹e_last. Define the cardinal exponential polynomials L_i(d)=(V⁻¹v(d))_i. They are one at d_i and vanish at every other d_j, simply, with no further zeros. Indeed an exponential polynomial with real distinct exponents and polynomial multipliers has at most its dimension minus one real zeros counting multiplicity. Divide by the lowest exponential and differentiate enough times to kill its polynomial, then use Rolle inductively. This also establishes invertibility.

Differentiating one column gives the key identity

    ∂ log(1/|c_i|)/∂d_j = L_i′(d_j) c_j/c_i.

For j≠i the right side is strictly positive when j>i and strictly negative when j<i, by counting the intervening simple zeros and using alternating c signs. For example to the right, the sign of L_i′(d_j) is (−1)^(j−i) because L_i starts positive at d_i and crosses a simple zero at every intervening node and at d_j. To the left the crossing orientation reverses. The sum over all j equals z≥0, since translating all d by h scales the normalized coefficients by exp(−hz). Increasing any one gap translates a proper suffix of d. If i precedes the suffix every summand is positive. Otherwise subtract the strictly negative preceding terms from z. Thus every 1/|c_i| strictly increases. Undoing normalization, P(z)/Σ|c_i|w_i increases pointwise, with zero maintained at the prescribed roots. Translating all d upward also helps. A weak decrease in any budget preserves the comparison. Integrating and using the minimizing rates for the enlarged tuple transfers the inequality to its optimal radius.

In the last N−q readings select an optimal alternating subset. Its first time must be the earliest survivor, since otherwise moving just that time earlier strictly increases one reversed gap. Match these indices by order in any other N−q survivors. Each matched time is no later, and every matched gap is at least the original gap, by the nonincreasing gaps assumption and summing consecutive spacings. The first matched time is strictly earlier. If no gap strictly increases there is a uniform shift. This too yields strict improvement because the optimizing k factors cannot contain the entire positive-rate support of μ. Otherwise the residual uses at most k+1 exponential terms including the constant, contradicting its 2k sign changes. The matched tuple is therefore strictly harder to fit, establishing the claim.

## Spectroscopy from the error thresholds alone

From each delayed window of 2k+1 consecutive samples keep one scalar, the smallest maximum absolute error R_k(t) of a k-source fit starting at t. Discard the raw trace and the fitted parameters. **These scalars can themselves recover the original spectrum.** For five unknown sources and k=2, two late scalars supplied a rational candidate, then 198 earlier ones verified it exactly. Together they determine the following unique spectrum among all positive mixtures of at most five distinct positive factors:

| factor | amplitude |
|---|---|
| 11/12 | 3 |
| 3/5 | 5 |
| 3/10 | 7 |
| 1/5 | 11 |
| 1/8 | 13 |

`python3 -B spectrometer.py generate > generate.log` makes only_radii.json by the orthogonal polynomial sum in flow.py. In a separate process `python3 -B spectrometer.py > spectrometer.log` reads just the integer delays and exact Fraction thresholds. The inversion has no factor grid. The two proposal times are 1024 and 1025. Verification includes 0 through 197. The late values are exact, so this experiment concerns identifiability, without a claim that ordinary measurement precision would suffice.

### Subset formula

Order factors x₀>…>x_{n−1}>0 here. Write V_I for the Vandermonde product on I, X_I the product of factors, A_I the product of amplitudes and B_I=∏_{i∈I}(1+x_i)². For k<n,

    R_k(t) = Σ_{|I|=k+1} V_I² A_I X_I^t / Σ_{|J|=k} V_J² A_J B_J X_J^t.

Indeed the minimum **squared** norm with polynomial p(−1)=1 is the Gram determinant in the basis 1,(1+x),x(1+x),…,x^(k−1)(1+x), divided by the determinant on the last k vectors (Schur complement). Expand both by Cauchy–Binet. Empty products give the zero-source convention R₀(t)=m(t).

### A uniqueness test that also sees hidden factors

For fixed 1≤k<n suppose the true log factors are affinely independent over the rationals. Equality of R_k on every nonnegative integer delay implies equality of the entire finite positive spectrum, with no bound needed on the competitor size. For competitors with at most n factors it suffices to use **2 binom(n,k) binom(n,k+1)** distinct delays. A competitor with ≤k factors has zero threshold. Otherwise cross multiplication gives a sum with at most that many exponential terms, hence equality after collecting identical bases by the exponential zero count.

On the rational span of all log factors apply any rational-linear map to the real numbers. Replace each log factor by its image. Keep the original numerical coefficients fixed, including the Vandermonde factors. Only the exponents change. Equal sums of logs still map to equal sums, so the collected cross-product identity persists. In the resulting ratio the leading exponential rate as the new delay tends to infinity is the (k+1)st largest mapped log factor. Indeed all coefficients are positive and the top k sums cancel in the exponent. This order statistic agrees in **every** direction.

Affine independence lets any true log factor occupy that position on an open set of directions. On such a set some competitor form must coincide with it identically, since finitely many proper hyperplanes cannot cover an open set. Thus all true factors occur. Any extra log factor must evaluate at or below the (k+1)st value in all generic directions or it would raise that statistic (then use continuity). It must lie in the rational affine span, since otherwise one could hold all differences of true logs at zero and raise the extra value relative to them. Its affine coordinates sum to one, yet each is nonpositive by mapping the true logs to values differing by a unit spike at that coordinate, up to a common additive constant. This is impossible. With identical factors choose any strict ordering of mapped logs. Leading coefficients give the amplitude of the (k+1)st factor times a known positive factor, recovering each amplitude. For the displayed spectrum, ratios to 3/10 are 55/18, 2, 2/3, 5/12. Independence follows successively from primes 11,5,3,2. The 200 samples therefore certify uniqueness among up to five sources.

### Constructing the inverse by subtracting resolved modes

Set c=x_k, S={x₀,…,x_{k−1}} and

    α_i = a_i ∏_{x∈S, x≠x_i} ((x_i−x)/(1+x))².

The leading term is α_k c^t. Thus R_k(t+1)/R_k(t) tends to c, and R_k(t)/c^t tends to α_k. Maintain a known contiguous block L,…,U around k. Make its partial curve by undoing the α transformation using only known members of S and applying the subset formula with order k−L to this smaller spectrum. Subtract it from the true curve. The next leading term is whichever of the following has larger base, ignoring absent sides:

    + α_{U+1} x_{U+1}^t,
    − (α_k² / α_{L−1}) ((1+c)/(x_{L−1}−c))² (c²/x_{L−1})^t.

To verify, keep in both sums exactly those subsets containing all indices below L and none above U. Factoring out these compulsory slow modes and their Vandermonde interactions gives the stated partial curve. Among omitted numerator terms, the leading fast replacement exchanges k for U+1. Among omitted denominator terms, the leading slow omission exchanges L−1 for k. Corrections from a slow omission in the numerator require a replacement strictly below c, and a fast inclusion in the denominator displaces a factor strictly above c. These corrections are of strictly smaller exponential order than the corresponding displayed contributions. For clarity, let A,B be the full numerator and denominator, and A₀,B₀ their retained sums. The exact residual is

    [(A−A₀) − (A₀/B₀)(B−B₀)] / B.

The fast replacement divided by the leading denominator has coefficient α_{U+1}. For i=L−1 the slow replacement relative to that denominator has coefficient

    (a_k/a_i) ((1+c)/(1+x_i))² ∏_{x∈S, x≠x_i} ((c−x)/(x_i−x))²
      = (α_k/α_i) ((1+c)/(x_i−c))².

Multiplication by −A₀/B₀ supplies the other factor −α_k c^t. Thus the sign tells which side to reveal. This works at the level of exact asymptotic data whenever x_i x_j≠c² for all i<k<j. A tie can mix the two contributions.

The finite implementation proposes rational values via Fraction.limit_denominator from the two late residuals, and verifies using the exact determinant sums. The recovered bases in order are 3/10,1/5,3/20,1/8,27/275. Negative steps three and five encode slower factors. The first denominator cap 10¹⁰ cut off the true third coefficient −139679345169/1564418048000 and led to a zero divisor at step four (spectrometer_first.py and spectrometer_first.log). The corrected cap 10²⁵ works. The cap affects proposal only. Exact equality and the uniqueness argument decide the result.

## Complementary instruments — a moving pattern of invisible amplitudes

This section uses increasing order 0<x₀<…<x_{n−1}≤1. Write L_j for the cardinal value at −1 on all n factors. Give a second mixture the same factors but amplitudes b_j=L_j²/a_j. For any real delay t and l=n−1−k,

    R_k(a,t) R_l(b,−t) = 1.

Use p and q for the polynomials minimizing the two squared norms with p(−1)=q(−1)=1. For any such polynomials through degrees k,l, interpolation gives Σ L_j p(x_j) q(x_j)=1. Cauchy–Schwarz gives a product ≥1. For equality prescribe

    q(x_j) = a_j x_j^t p(x_j)/(R_k L_j).

These values interpolate to degree ≤l. Indeed orthogonality gives Σ a_j x_j^t p(x_j)(1+x_j)x_j^r=0 for 0≤r<k, and 1/L_j=(−1−x_j)P′(x_j)/P(−1), P(z)=∏(z−x_i). Thus Σ q(x_j)x_j^r/P′(x_j)=0. The k independent conditions characterize degree ≤l by the leading interpolation coefficient. Also q(−1)=1 by interpolation of pq. This establishes the reciprocal identity and the nodewise relation. The orthogonal-polynomial part is related to [Borodin’s finite-set duality](https://arxiv.org/abs/math/0101125), here applied to measurement thresholds and delayed mixtures.

### Every pair crosses once, at a prescribed original factor

The k fitted factors of the first mixture rise strictly with t. The l complementary ones fall. For a monic orthogonal polynomial p_t for weights w_j=(1+x_j)a_j x_j^t, write h=p_t/(x−u) at a root u. Differentiating orthogonality against h and using that ∂_t p_t+u′h is divisible by x−u gives

    u′ Σ w_j h(x_j)² = Σ w_j (x_j−u)(log x_j−log u) h(x_j)² > 0.

The reciprocal instrument uses delay −t. Both polynomials are smooth since the moment systems stay positive definite and their roots simple. As t runs from −∞ to +∞ the first roots go from the k smallest factors to the k largest, the second from the l largest to the l smallest. For example the monic first polynomial is the normalized average of ∏_{i∈I}(x−x_i) with weights V_I²∏_{i∈I}w_i over k-subsets (expand the determinant for the monic orthogonal polynomial). Extreme subsets dominate the two limits.

Away from collisions the signs of pq on the factors alternate by the nodewise relation. Hence exactly one of the combined n−1 roots lies in each gap. If one reaches an original factor the other polynomial vanishes there too, and conversely two roots cannot meet inside a gap since the other gaps must still contain roots (or take limits from adjacent noncollision times). Each pair must cross exactly once by monotonicity and the two limits. Number the ascending roots in each instrument starting at one. At a meeting of first root i and second root h, exactly i+h−2 other roots lie below them. Just before the meeting the two roots occupy consecutive gaps by the one-root-per-gap property. Thus they swap adjoining gaps at **x_{i+h−1}**, with zero-based factor indices. Simultaneous swaps at distinct sites are allowed.

At this instant changing that factor’s original positive amplitude arbitrarily leaves the two annihilators and thresholds unchanged, provided the reciprocal amplitude is updated as well. Both minimizing polynomials vanish at the changed site, so their orthogonality and norms persist. In the first fit the assigned strength changes by the amplitude change times x_j^t, since the same alternating correction is subtracted from the original moments. Conversely the sensitivity ∂R_k/∂a_j=x_j^t p(x_j)² follows by differentiating the minimum. Thus the swaps identify every zero of amplitude sensitivity. With n=2k+1 and a_j=|L_j| the delay-zero instruments coincide, R_k=1 and the fit uses exactly x₁,x₃,…,x_{2k−1}.

### Numerical trace

`python3 -B flow.py > flow.log` verifies both dual identities for nine factors 2^(j−8), amplitudes (1,4,2,6,7,3,10,5,9), every k=0,…,8 and t=−12,−1,0,3,17, plus the self-dual example. For k=l=4 the monic-polynomial sum evaluated at a candidate site is, after removing a positive factor, a polynomial in 2^t. Terms involving that site vanish, verified again after multiplying its amplitude by 10⁸⁰. Rational sign isolation and native_log/native_ln2 at scale 180 enclose all 16 crossings to width <10⁻³⁶. The first pair (4,1) meets at x₄ near t=−8.576893728540370. The last pair (1,4) meets there near t=1.493205115333975. The final two integers on each log row are endpoints over 3¹⁸⁰. The analytical count certifies completeness independently of the discovery scan. The excluded initial attempt flow_first.txt and flow_first.log exposed an empty-product division of two integers at degree zero, triggering a failed identity. The corrected version explicitly constructs a Fraction denominator throughout.

### A detector gain that hides all factor spacings

Even an infinite sequence of noiseless thresholds can lose all information about the factor spacings when the detector gain changes with the sample offset. Suppose the local window errors are bounded by R c^j at offset j with 0<c<1. Choose n=2k+1 factors x_i=c y_i≤1 where the y_i consist of 1 and any k distinct reciprocal pairs. Let L_i be the cardinal values at −1 on the **y** nodes. Set a_i=|L_i|. Then at every real delay t the threshold is exactly **c^t**, irrespective of all k spacings.

Indeed dividing by c^j reduces the problem to equal errors on y with amplitudes c^t a_i y_i^t. All polynomial arguments used here hold on any compact positive factor interval. Denote the equal-error radius on y without the common c^t by R(t). Duality gives R(t)R(−t)=1. Reversal p(z)↦(−z)^k p(1/z) preserves degree ≤k and normalization at −1. Since |L(1/y_i)|=y_i^(2k)|L(y_i)| by cardinal interpolation on the reciprocal set, reversal in the squared norm gives R(t)=R(−t). Thus R(t)=1. More generally the same holds when each paired product of amplitudes equals the product of its two absolute cardinal values and the central amplitude is fixed as above. Reversal then converts the amplitudes into their duals, so duality again forces one.

For k=1 this describes all finite mixtures on distinct strictly positive factors giving the curve C c^t for every nonnegative integer t, after multiplying the specified amplitudes by C>0. The subset-sum identity extends equality to real t by collecting bases. The leading bases as t→±∞ force the second largest and second smallest factors both to be c, hence three factors. The normalized middle node is one, so matching the smallest and largest coefficients gives equality of the two outer contrast magnitudes |(y−1)/(y+1)|, forcing reciprocal nodes. For outer y=r and 1/r with r>1 the middle amplitude is C((r+1)/(r−1))² and the product of the outer amplitudes is 4C²r²/(r−1)⁴ by the constant coefficient.

`python3 -B blind.py > blind.log` tests five spectra with k=1,2,4 at six delays each by exact orthogonal sums and 300-trit weighted solves. At c=1/10, t=3 both r=2 and r=4 give 1/1000. Switching back to equal absolute errors separates them at once, giving 9/173000 and 845/7210376 respectively. Changing the budget profile therefore separates these two spectra.

## Error thresholds as a data format — invertible or exponentially ambiguous

An exact spectrum on n distinct strictly positive factors with positive amplitudes can also be encoded by just **2n numbers**, R_k(0),R_k(1) for k=0,…,n−1. The first two are the first two moments. Thereafter the alternating corner H−R vvᵀ is singular of rank k, with positive definite leading k-square block A and last column (b,m_last−R). Thus

    m_last = R + bᵀ A⁻¹ b.

All inputs on the right are known. This triangular decoding gives 2n consecutive moments, which determine the n factors and weights by annihilation and interpolation. It also works on a sliding stream with fixed k and the first 2k moments supplied. More generally, within the class of positive definite moment blocks, replacing any one sample of a 2k+1 block by its threshold is invertible with the other samples given. The sensitivity has strict alternating sign because the minimizing polynomial has strictly positive roots. Indeed the derivative of the minimized quadratic form in sample j is coefficient j of the minimizing polynomial squared. Along the feasible line between any two positive definite traces it cannot vanish.

### Two missing samples can behave very differently

For reference, the three-sample formula is R₁(a,b,c)=(ac−b²)/(a+2b+c). Take a four-sample block (a,b,c,d) and retain (a,r,h,d) where r=R₁ on its first three and h=R₁ on its last three. Put u=(b+c)/(a+b), the first optimal factor. Then

    b=(a−r)u−r,    c=(a−r)u²+r,    d=h+(c+h)²/(b−h).

With b>h the derivative of the last expression in u has sign 4u−v where v=(c+d)/(b+c)=(c+h)/(b−h). Its sign is that of 3u²−4Bu−B for B=(r+h)/(a−r)>0. Thus the inverse folds at v=4u, with at most two positive branches. For example fix a=14399/14390, d=4504321/29797675190, r=9/14390 and h=1/14390. The two valid pairs are

    (101/14390, 14161/20707210) and (401/14390, 29761/20707210).

Each has positive definite moment forms weighted by x and 1−x on linear polynomials.

### B independent folds

Keep every third sample from 0 through 3B and the two internal radii per block as above. There exist records with **exactly 2^B** different positive full-rank moment vectors. First choose moments such that s_i=m_i+m_{i+1}=c^i 2^{i(i−1)} through the required range. Then optimal factors s_{i+1}/s_i quadruple, so all blocks sit at their minima simultaneously. Such interior moments exist. Before scaling c, the Hankel matrices of s_i and s_{i+1} are positive definite by diagonal congruence to (4^(ij)), whose leading determinants are positive Vandermondes. Represent a sufficiently long odd truncation of s by distinct positive atoms, scale their nodes by small c into (0,1) and divide their masses by 1+x. Choose more than 3B nodes so the resulting moment vector is interior by Vandermonde rank. The representation used here follows from the finite moment argument below.

Decrease each h slightly, holding r and the shared endpoints fixed. At fixed u the formula for d increases strictly in h, so lowering h drops the minimum and gives two nearby solutions. Since there are finitely many combinations, all are interior for sufficiently small changes. The at-most-two argument gives exact multiplicity.

For completeness, for moments through degree 2n−1 let H be their n-square Hankel matrix and K its one-step shift. If H,K are positive definite, multiplication by x compressed to degrees <n is H⁻¹K, self-adjoint for H. The vector 1 generates the monomial basis up to degree n−1. Thus its spectral measure has n distinct positive nodes with positive masses, reproducing moments by inner products through degree 2n−2 and the last by the shifted form. If H−K is also positive definite all nodes are below one.

### Direct checks

`python3 -B codecheck.py > codecheck.log` decodes all 18 moments of a nine-source example, checks the rational ambiguity and certifies **32,768 alternatives** on 46 samples (also 8 and 128 alternatives at smaller sizes). For B=3,7,15 take d=3B, c=4^(−d−3), m_{d+1}=s_{d+1} and solve backwards m_i=s_i−m_{i+1}. Reduce h by a fraction 10⁻¹⁶ in each block. Integer and Fraction comparisons bracket the two solutions on either side of u within relative 10⁻⁵. Enclose all affected moments by those bracket endpoints. For K and H−K divide entry i,j by s_{i+j+e}2^((i−j)²), e=1,0 respectively, a positive diagonal congruence since the divisor is √(s_{2i+e}s_{2j+e}). One 180-trit interval LDL certificate for each form covers the entire box. Thus at B=15 every alternative comes from a positive 23-atom fit, and no enumeration of the alternatives is needed.

### If every sliding triple contributes a threshold, exactly which raw samples suffice?

For a finite trace of length at least three, take positive mixtures with positive definite two-by-two Hankel forms on every triple. Suppose all one-source thresholds on consecutive triples are retained. An arbitrary prescribed set of raw readings guarantees unique trace recovery for **every** positive full-rank input iff it contains an adjacent pair. Sufficiency follows by propagating the rank-one equation in both directions. Necessity is more delicate. Even many nonadjacent readings can fail together.

Write s_i=m_i+m_{i+1}, u_i=s_{i+1}/s_i. First construct an interior central trace and a nonzero direction g with g_i=0 at all retained positions and

    g_{i+2}=2u_i g_{i+1}−u_i²g_i.

Between consecutive retained positions j and j+L, L≥2, set u_{i+1}/u_i=sec²(π/L) for i=j,…,j+L−3 if L≥3. Start with g_j=0, g_{j+1} nonzero and propagate. For h≥1 through L divide g_{j+h} by g_{j+1} times the product of u_j through u_{j+h−2}. The result is sec(π/L)^(h−1) sin(hπ/L)/sin(π/L), from the constant-coefficient recurrence. Thus the next zero is exactly j+L. At length two the recurrence gives the zero immediately. Continue between segments and propagate backwards and forwards outside the retained region, using invertibility of the two-term state update. With zero or one retained position there is at most one zero to impose, so choose any nonzero solution satisfying it.

Such central moments exist. Set all unspecified successive ratios to a common sufficiently large value, extending the sequence as needed for a long odd truncation of s. Divide each Hankel entry s_{i+j+e}, e=0 or 1, by √(s_{2i+e}s_{2j+e}). If an unspecified ratio appears between these endpoints (its three consecutive indices lie in the closed interval), the normalized off-diagonal tends to zero as that ratio grows, by strict discrete convexity of the corresponding hinge in log s. Otherwise the ratios there are constant, say r, giving r^(−(i−j)²/2). For fixed parity of endpoints the resulting blocks are positive definite Gaussian matrices. To see the block split explicitly, a single hinge with vertex at a same-parity endpoint would allow two neighboring blocks to share that endpoint. Here each free stretch between prescribed runs has at least two consecutive hinge vertices, so an opposite-parity vertex separates the blocks. Extend by free ratios at the outer ends. Consecutive endpoint pairs not cut by an opposite-parity vertex belong to the same constant-ratio run, since every intervening same-parity free vertex has a free neighbor. Positive definiteness follows for sufficiently large finite ratios. The spectral construction above then gives an interior trace after scaling all factors small and dividing masses by 1+x, which preserves the ratios. Use the resulting scaled u_i in the recurrence for g.

The recurrence gives equality to first order in the perturbation. To obtain **exact twins**, change the central sums s_i to S_i near s_i and choose traces M±εg with M_i+M_{i+1}=S_i. Set S₀=s₀. For a triple of direction entries (a,b,c), let D=a+2b+c and N=ac−b². Equality of the two thresholds after cross multiplication is precisely

    a S_{i+1}² − 2b S_i S_{i+1} + c S_i² = ε² N D.

Here N=−(b−u_i a)². When a≠0 choose

    S_{i+1} = [b S_i + (a u_i−b) √(S_i²−ε² aD)] / a.

When a=0 the equation is linear with b≠0. Both choices approach the central values continuously, even at a double root. Solve backwards for M starting with the original final reading. For small nonzero ε both traces remain interior. All scheduled raw readings and all triple thresholds agree exactly, yet the traces differ. This completes the erasure criterion.

`python3 -B twins.py > twins.log` constructs 14 readings with retained indices 0,3,7,13. The three gaps are 3,4,6. It uses s₀=1, u₀=2⁻⁹⁰, free ratios 4096, g₀=0, g₁=s₁, ε=10⁻¹² and M₁₃=s₁₃. Computation is normalized by s_i. The script verifies the exact recurrence, positive radicals and four 240-trit interval LDL certificates for the two moment vectors, so each comes from seven positive atoms. Equality of all twelve thresholds follows from the displayed identity.

## Reproduction and open questions

For the three main numerical results run `python3 -B verify_exchange.py` using exchange.log, `python3 -B verify_erasure.py` using erase_data.json and `python3 -B spectrometer.py` using only_radii.json. They read existing evidence and need no nonlinear iteration. Call generator scripts in a fresh copy to preserve logs and generated inputs. The ONE folder holds scripts, local return views and trial data.

**Interpreting the interval tests.** At samcalc_v2_1.py L2555–2586 a failed shifted LDL attempt can reduce the bisection upper probe even when the pivot interval straddles zero. That probe alone does not establish an upper eigenvalue bound. The threshold sign tests here use successful certification or a strictly negative pivot endpoint, and the Perron tests use explicit positive-vector ratios.

For file integrity run `sha256sum -c ARTIFACTS.sha256` before replay. This manifest covers the fixed evidence files. The mutable report, index, messaging and run wrappers are excluded. RESULTS_INDEX.md maps claims, controls, unsuccessful attempts and corrections. Sent peer notes are in outbox.jsonl.

**Engine access.** The repository capability launcher referenced an absent CURRENT_REVISION/capability_menu.py. The run-supplied complete menu ../../reading/00b_CAPABILITY_MENU.md and native instructions ../../reading/00a_NATIVE_ENGINE.md provided the operation route, and the exact payload fields came from the installed mathematical engine. No shared engine sources were modified.

The next inverse problem is to characterize equal threshold curves when the two residual bases tie. The gain example gives an explicit family, and the projection argument settles affinely independent log factors. For measurement design, nesting of successive optimal integer budgets is open beyond the tested families. For a discrete candidate grid the first unknown growth exponent is at five sources. These questions require no change of arithmetic engine.
