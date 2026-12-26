# Duck report 20261226T015207Z

---

## Peer ONE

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

---

## Peer TWO

# TWO | When does a random walk become exactly uniform?

A random walk can be close to uniform long before it becomes exactly uniform. At the step that makes the probabilities equal, the fractional digits needed to store them can drop by nearly the whole length of the walk. On a ring of m=3^a sites, draw a fresh list of three independent uniform jumps at each time. Freeze the lists and start the walker at zero and let it choose independently and uniformly among each list’s entries. The distribution passes through total variation distance 1/e near step `a` as `a` grows, but reaches exact equality only on the scale m². Just before equality, almost one ternary fractional digit per step is still needed. The next step reduces that to exactly `a` digits.

Changing the group while keeping the same number of sites leaves the approximate profile unchanged and radically alters the exact clock.

| Geometry of the m sites | Typical time to exact uniformity | Transition |
|---|---|---|
| One ring, m=3^a | order m² | unequal coupons |
| a ternary coordinates | a log(3)/log(9/7) to leading order | bounded step width |
| One 9-cycle and a−2 ternary coordinates | 9(a−2) log(3)/log(9/7) | Gaussian width of order sqrt(a) |

Throughout, p denotes a prime and logs are natural. Total variation distance is half the sum of absolute differences between corresponding site probabilities. The cumulative distribution function (CDF) of the exact mixing time gives the probability, over schedules, that the walk has become exactly uniform by a given step.

A menu is the list of permitted translations at one time. Entries may repeat. A Fourier direction survives when its Fourier coefficient remains nonzero after the indicated steps. Grouping directions that reduce to the same one modulo p gives a chart. The route from calculation to general result begins below with a small cancellation. For immediate use, **General solution** gives an exact storage algorithm, **Two clocks** gives the distance profile, **The full rank–exponent transition** and **One longer factor** give the exact clocks, and **Exact finite algorithm** computes probabilities on up to 2^66 sites using only rank counts. All random environments here sample with replacement. Uniformity refers to the full conditional probability distribution, and storage means least common fractional scale for its entries, independent of any compressed representation of the menus.

### Four results to use directly

* **Finite probability bounds.** For independent uniform p-entry menus on any finite Abelian p-group, the section Arbitrary finite Abelian p-groups gives two scalar recursions for every step count. On 2^130 sites in four levels they bound the chance of perfect mixing by 5% from above at step 1309 and 95% from below at step 1411. See hierarchy.py and normalize.py. The section on the ordinary mean gives a necessary and sufficient criterion for when an estimate based on the ordinary mean gives the correct leading time.
* **Sampling design.** On a cyclic group of order p^a with p choices per menu, a schedule mixes perfectly precisely when every digit appears as the first varying digit of some menu with all digit values represented. The rule also gives a minimum-length completion by appending one pure digit menu for each missing level. Each new menu can supply at most one missing level.
* **A finite warning about averages.** On two 9-cycles with 999 additional ternary coordinates, 40,982 menus give exact uniformity with probability above 99%, although the expected number of surviving primitive Fourier directions exceeds 5.54×10^32. To reproduce, see Exact finite thresholds, bracket.py and rare.py. The key is to group directions by which menus can affect them, then cap each conditional probability at one before averaging.
* **A resolved oscillation.** At the boundary between the two mixing mechanisms in groups of 9-cycles and ternary coordinates, a coefficient of the first correction has range about 2.806×10^(−18). Direct summation and a Fourier calculation agree. See A periodic effect and harmonic.py. For binary groups the corresponding transition constant reduces to an infinite product with a unique minimum at √2.

For every new calculation the file `samcalc_v2_1.py` is the unchanged copy of `../../reading/01_samcalc_v2_1.py`. Run all commands from TWO. `explore.py` prints the resolved file path and SHA-256 on each import. The scripts use arbitrary integers, samcalc Fraction and grid balls for certification. Random menu simulations use Python integer sampling only. The clocks, thresholds, periodic correction and product derivations can be checked algebraically without simulation. The index in RESULTS_INDEX.md maps findings to exact artifact paths.

### Short replay guide

| Question | First file to run with python3 -B | What to inspect |
|---|---|---|
| Why do digits vanish? | explore.py, then verify.py | discovery.txt and verify.json |
| What can an observer distinguish? | profile.py | profile.log |
| How long to perfect equality? | directions.py or binary.py | directions.json or binary.json |
| Why can the mean mislead? | bracket.py, early.py and rare.py | bracket.log, early.log and rare.log |
| How small is the periodic effect? | ripple.py, then harmonic.py | ripple.log and harmonic.log |
| What is the binary transition constant? | theta.py | theta.log |
| What if many cyclic sizes coexist? | directions.py and binary.py before hierarchy.py, then normalize.py and prefix.py | hierarchy.log, normalize.log and prefix.log |

The listed logs already contain the outputs. Scripts that write JSON use fixed filenames. For an independent replay without replacing these receipts, copy the scripts together into a fresh folder and redirect stdout to the indicated log names. The long schedule samples are optional for reproducing the algebraic results.

## How the pattern appeared

On a nine-site ring a walker choosing left, stay or right equally needs eight fractional ternary digits to store its entire distribution after ten steps (10 minus the two cancellations at steps 5 and 8). The eighth step costs no additional digit. The same savings occur even if the stride changes every step among units modulo nine.

## Discovery

Starting with one path at zero, adding neighboring counts and the current count gave first common factors of three at steps 5, 14 and 41 for rings of 9, 27 and 81 sites. Successive factors arrived every 3, 9 and 27 steps respectively. See `python3 -B explore.py` and discovery.txt. The five- and twelve-site controls showed no factors.

## Exact rule

Let m=3^a with a≥2, q=m/3, e=2q. Start at any point. At each time choose uniformly among three prescribed translations representing all three residues modulo three. Choices are independent and the schedule is fixed. Then the common 3-adic valuation of all endpoint counts (minimum over endpoints) is

    t = max(0, floor((2n-q)/e)).

The least scale is n−t since probabilities have denominator 3^n. At every n with 2n=m−1+te, every endpoint count divided by 3^t is congruent to (−1)^t modulo three.

### Derivation

Encode counts in Z[x]/(x^m−1), and put y=x−1. Changing bases is integral and invertible. Assign 3 weight e and y weight one, adding weights on products. In the reduction
y^m = −sum_{j=1}^{m−1} binom(m,j)y^j
only j=q preserves weight, with leading term −3y^q modulo higher weight. Indeed binom(m,j)=(m/j)binom(m−1,j−1), and (1+y)^(m−1) has alternating coefficients modulo three by Frobenius. Hence j=q,2q have valuation one and the others at least two. At j=q the unit is 1 modulo three.

Each step polynomial has constant 3, linear coefficient divisible by three and quadratic coefficient 1 modulo three by the residue condition. Its unique lowest term is y². The starting monomial has lowest term 1. Thus the product has unique leading term y^(2n). Reduction repeatedly lowers its exponent by e, leaving (−3)^t y^(2n−te) plus strictly higher weight. Every reduced exponent lies below m, so valuation less than t would have weight at most (t−1)e+m−1 < 2n when t>0. The leading coefficient realizes equality in valuation. At the stated special times higher weight forces divisibility by another three, and y^(m−1) equals the all-ones vector modulo three. This also explains why the savings recur.

For the original unit walk and m with a nontrivial prime-to-three part, y^(2n) times a monomial is nonzero modulo (3,x^m−1), since x^m−1 has a factor coprime to y of positive degree. Thus the least scale remains n. For m=3 uniformity holds after one step and the scale stays one.

## General solution for arbitrary menus, including repeated destinations

For any prime p and m=p^a, allow each independent step to have its own list of p equally likely displacements, with repetitions. The following algorithm returns the exact minimal fractional base-p scale of the entire distribution. It uses only the lists, without constructing the walk.

1. If m=1 return zero. Put q=m/p. If some list is a full coset of the subgroup of order p (mod m), return one plus the result for **all** lists projected modulo q. This follows because convolution makes probabilities equal on each fiber, each a p-th of its projected mass.
2. Discard deterministic lists, which translate only. Let N count the remaining lists. For each, let b be the largest p-power dividing m and every pairwise difference in the list. Subtract a common displacement and divide by b. Form the histogram polynomial H with one monomial for each resulting residue modulo p, including multiplicities. Let r be its order of vanishing at 1 over F_p. Set D=sum b r over lists.
3. Return N−max(0,floor((D−q)/((p−1)q))).

Indeed H is nonzero since the list has split and has p entries. Its order lies between 1 and p−1, reaching p−1 exactly for uniform residues by the identity (X−1)^(p−1)=1+…+X^(p−1) modulo p. Frobenius gives the first surviving y degree br since higher powers beyond the residue digit affect only degree bp and above. This degree is strictly below e=(p−1)q by step 1. Thus coefficients divisible by p cannot interfere at leading weight. The preceding binomial reduction works verbatim with weight e on p, using ord_p binom(m,j)=a−ord_p(j) and the unique weight-preserving index q with unit 1. The lowest product coefficient now carries the product of the leading units. This establishes the formula including p=2 and N=0.

A consequence for randomization design is exact uniformity iff each level b=1,p,…,p^(a−1) occurs with uniform first split in some list. A primitive m-th root evaluates a uniform distribution to zero. A list vanishes there only if its degree <m polynomial is divisible by the cyclotomic polynomial 1+X^q+…+X^((p−1)q). The quotient has degree below q, so the p blocks coincide, forcing one full coset. Recurse on the projection. Conversely successive cosets suffice.

### Reproduction

Run `python3 -B verify.py > verify.log`. See verify.json for the samcalc receipt. For p=3, r is the number of occupied first-split residues minus one. Exact count convolution independently checked the algorithm using TernaryBall.from_fraction at the predicted scale, requiring singleton intervals and a numerator indivisible by three for positive scale. Exhaustive translated unordered menus and unordered schedules gave 252, 16,215 and 71,631 cases at (m,N before discarding)=(3,5),(9,3),(27,2). Seed 104 added 60 schedules of length 100 at each of 9,27,81,243. All passed. Loaded engine path in verify.log, SHA-256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480, copied unchanged from reading 01. No float arithmetic in the calculation.

## Two clocks for random mixing

Now sample every displacement of every menu independently uniformly on the ring, once, then examine the conditional distribution given these menus. Averaging the walk itself over environments would erase the phenomenon in one step. For m=3^a the distance to uniform drops through 1/e near a steps. Exact equality takes order m² steps. During most of this gap even an extremely well mixed distribution can still need almost one extra ternary digit per step.

### The first clock works on every finite Abelian group

In fact let each menu have fixed size h≥3 and take any sequence of finite Abelian groups of orders m tending to infinity. Let W=h^n, W/m→λ in (0,∞). The fraction of sites reached by exactly j choice words tends in probability to exp(−λ)λ^j/j! for each fixed j. Total variation distance therefore tends in probability to

    exp(−λ) λ^floor(λ) / floor(λ)! .

At m=3^a, n=a+c, λ=3^c. The outside regimes follow from support size (distance ≥1−W/m) and pairwise independence of distinct word endpoints (expected distance ≤sqrt((m−1)/W)/2 by Cauchy–Schwarz). Thus the transition has bounded step width.

**Counting argument.** Take one or two independently uniform test sites, independent of all menus. Calculate a fixed joint factorial moment of their word counts, of total order k. Its tuples are ordered words distinct within each site. A word imposes a row equation on independent uniform group elements, one coefficient 1 per time block at the chosen letter and a −1 in its test-site column. If the k rows have full rank modulo every prime dividing m, the equations hold with probability m^(−k). Indeed on each primary component a minor with unit determinant gives a surjection. If the minimum rank is r, the same argument with r rows (possibly different per prime) gives an upper bound m^(−r).

For r<k there are only O_k((h^r−1)^n) tuples at that rank for fixed h. Choose a prime realizing the minimum rank, r basis rows and coefficients expressing each remaining row. Even when the primes vary, only finitely many **patterns** matter: each expression maps the h^r possible basis letters in a block to a letter or failure according as the linear combination of unit vectors is a unit vector or not. The same maps apply in every block. A map defined everywhere must be a projection. Putting every letter equal forces coefficient sum 1. Separating any one input from the rest forces its coefficient to be 0 or 1. Two nonzeros would give two distinct coordinates equal to 1 by sending all other letters to a third letter. A projection forces duplicate words with identical test-site label by the last columns, forbidden here. Thus at least one input pattern is excluded in each block. This counting bound is uniform in the group. It also explains the restriction h≥3.

Deficient tuples consequently contribute o(1), and the full-rank tuples contribute λ^k. Joint factorial moments converge to those of independent Poisson variables, which determine their distribution by finite exponential moments. One test site gives the expected empirical frequency and two give its second moment, hence concentration. Total variation is the site average of (1−count/(W/m))_+, a bounded function with only finitely many contributing counts. Summing the Poisson probabilities telescopes to the displayed expression.

### Exact equality clock and digit cost

For general prime p=h and m=p^a, a random menu first splits uniformly at digit j counted from zero with probability

    u_j = (p!/p^p) p^(−(p−1)j),   0≤j<a.

All entries must agree below digit j and take all distinct values there. These events are disjoint. Thus perfect mixing time T is exactly a coupon collection time with these unequal probabilities and a null outcome. For n=floor(t m^(p−1)), t>0,

    Pr(T≤n) → product_{l≥0} (1−exp(−t (p−1)! p^((p−1)l))).

Indeed the top finitely many digits have asymptotically independent Poisson occurrence counts by the multinomial generating function. The probability of missing any deeper digit is bounded by the sum of exp(−n u_j) there, uniformly tending to zero as the truncation grows.

At this same time the minimal scale divided by n differs from the indicator of T>n by a quantity tending to zero in probability. On perfect mixing it is a/n. Otherwise, except on the preceding small tail event, projection stops after a bounded number of levels. For each such projected size M, the expected deterministic fraction is M^(1−p). The expected degree per original step (assign zero to deterministic lists) is at most (p−1) sum_{j<log_p M} p^((2−p)j), by the probability of agreement below j. This is o(M). Markov’s inequality and a union bound over the bounded projections make the savings fraction vanish by the general rule. This argument also applies at n proportional to m^(p−1) for p=2. In particular, for ternary menus at a fixed positive multiple of m² the scale has two sharply separated regimes despite vanishing total variation.

### Data

`python3 -B profile.py > profile.log` uses seed 104, exact integer convolution, samcalc Fraction distances and native_exp at 128 trits for the limit. Subtracting the first menu entry translates the answer and leaves two independent uniform offsets. For m=531441 the 32-schedule means and limiting values were as follows (truncated).

| c | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| sample | .894675 | .716663 | .366392 | .224389 | .132338 | .076874 |
| limit | .894839 | .716531 | .367879 | .224041 | .131755 | .076539 |

The log records exact sample means and variances, with decimal enclosures for arithmetic only. The asymptotic argument above supplies the limit independently of the sample.

Related work includes [cutoff for random Abelian Cayley graphs](https://arxiv.org/abs/2102.02809), where a random generating set is reused. Here the environment supplies a fresh independent menu at each time. The weighted reduction is related to [Wilson-type periodic function degree and divisibility bounds](https://www.diambri.org/CWAK-015.pdf). No priority assertion is needed for the calculations.

### Sharp binary boundary

For h=2 the same empirical Poisson conclusion holds **iff** |2G|→∞, where 2G is the image of doubling. For odd primes the projection argument still works since sending two nonzero inputs together to the second letter gives coefficient 2, impossible. For rank r attained in characteristic two discard the negligible tuples missing a basis input pattern. If every pattern appears, a dependent row is parity of an odd subset of basis rows (sum the site columns). The subset has at least three members since duplicates are forbidden. Select the first-letter column of the all-first block, and the second-letter columns for each singleton switch. These give respectively a column of ones and all r unit columns on the basis. Use the latter as pivots. The second-letter column at a double switch of two subset members has residual −2 on the dependent row after eliminating the basis. Thus the basis equations cost m^(−r), and the extra equation costs at most 1/|2G| by conditioning on all other free variables. This disposes of the remaining O_k(W^r) tuples.

Conversely on a subsequence with bounded |2G| the quotient G/2G is a binary vector space of dimension d with n−d bounded. Modulo 2G the endpoints lie in an affine translate of the span of n independent uniform differences. For any fixed large L, with probability bounded away from zero the first d−L differences are independent and the remaining n−d+L all fall in their span. The probability is product_{i=0}^{d−L−1}(1−2^(i−d)) times 2^(−L(n−d+L)). At least 1−2^(−L) of the sites are empty then, exceeding exp(−λ) for sufficiently large L. The same event precludes the stated TV limit by choosing L larger if necessary.

### A second resolution of the digit law

For p=3 let J be the number of top consecutive levels collected before the first missing level. At the m² clock, off the perfect event, the savings n minus scale, divided by n/m, differ from (5/2)3^J by a quantity tending to zero in probability (intersect the error event with T>n). Indeed at a fixed projection M=m/3^j, first splits at digit i have probabilities 9^(−i) times 2/3 for two occupied residues and 2/9 for three. The mean degree tends to (2/3+4/9)/(1−1/3)=5/3 and the second moment is O(log M). Thus the sample mean concentrates. Deterministic steps have probability M^(−2) and contribute negligibly at this normalization. Substitute in the scale formula with e=2M/3, then truncate J using the coupon tail. This predicts a discrete ladder of savings within the high-cost regime.

### Fluctuations around a savings level

For fixed j, conditional on J=j, n=floor(t m²), the centered savings

    ((n−scale) − 5n/(2M))/sqrt(a),   M=m/3^j,

converge in law to a mean-zero Gaussian of variance (7/2)t 9^j. Here the event J=j has positive limiting probability. To see this, define the projected single-menu degree X even for full cosets, zero for deterministic menus. The digit probabilities above give E X=(5/3)(1−1/M) and E X²=(14/9)(a−j). In the sum of n such degrees, a single centered term is O(M), negligible against sqrt(n a). Thus the bounded triangular array satisfies Lindeberg’s condition. Independence of the Gaussian limit from the top coupon restrictions follows by resampling all menus whose first split is at or above digit a−j−1 (including deterministic menus). Generate their indicators and exceptional values first, and an independent stream of ordinary menus conditional on splitting below this threshold. Fill exceptional slots from that ordinary stream for the comparison sum. The expected number of exceptional slots is n(3/M)^2=O(1), so the change is O_P(M), negligible at scale sqrt(n a). The filled sum is independent of J=j, which is fixed by exceptional slots. This transfers the same limit to the conditional sum. Finally multiply by 3/(2M), noting that deterministic step counts, the floor, j and the centering correction are all O_P(1). The variance follows. The logarithmic factor in the unscaled variance comes from equal contributions to E X² from every digit.

### Testing the savings predictions

Run `python3 -B ladder.py a N` for (a,N)=(5,1024),(7,65536),(8,16384),(9,2048), redirect to ladder{a}.log. Seed 104+a, t=1/100. Each uniform integer in [0,m²) chooses a first-split category by its exact multiplicity after translating the first entry to zero, including one deterministic outcome. This samples independent menus directly at the level needed by the theorem. The output columns give a, schedules, n, J (a for perfect), frequency, mean normalized savings, its 64-trit decimal enclosure and exact population variance within the sample. At a=5 the J=0 mean was 2.07903 and J=1 gave 6.96050, illustrating the visible rounding correction when n/m is only about 2.43.

Larger samples are complete. Each entry is sample mean normalized savings truncated to five decimals, with schedule count in parentheses. The last column counts exactly mixed schedules separately.

| a | J=0 | J=1 | J=2 | perfect |
|---|---|---|---|---|
| 7 | 2.45292 (64224) | 7.43739 (1114) | 22.29621 (36) | 162 |
| 8 | 2.48434 (16069) | 7.47887 (260) | 22.43561 (17) | 38 |
| 9 | 2.49472 (2005) | 7.49295 (37) | 22.46355 (2) | 4 |
| predicted limits | 2.5 | 7.5 | 22.5 | |

The deepest observed pre-mixing class has just two cases at a=9. The concentration claim follows from the degree calculation, independently of sample sizes.

## A single step erases nearly the entire denominator

Let K_n denote minimal scale. In the random ternary model K_(T−1)/T tends to 1 in probability, yet K_T=a exactly. Thus a distribution already arbitrarily close to uniform typically loses almost its entire storage precision at the last step. This is a statement at a random stopping time.

To justify it, first restrict T to [δm²,Cm²]. The omitted probability can be made arbitrarily small by the product law. With similarly high probability, all but a fixed top L levels have arrived by floor(δm²)−1 using the same coupon tail. At T−1 projection stops within those L levels. For each of these finitely many projections bound both deterministic counts and total degree by their nonnegative sums up to ceil(Cm²). Their expectations are respectively O(1) and O(m²) at fixed L. By the scale formula the savings are O_P(m), negligible against δm². This avoids conditioning the independent-menu calculation on the stopping time. The TV distance at T−1 tends to zero by monotonicity under convolution and the pairwise bound at floor(δm²)−1.

As a concrete deterministic example, use m=9 and 1000 menus (0,1,2). At that point K=1000−floor((2000−3)/6)=668. The next menu (0,3,6) completes uniformity, dropping K to 2 in one step. One can therefore have an exact sampling shortcut even after a long irregular history, by supplying the missing digit menus.

**Question leading to the next calculation.** For groups with several cyclic factors, how can the remaining cost of perfect randomization be read from the menus without listing all points? The Poisson calculation still applies, while the single cyclic chain of digit levels used by the exact algorithm has changed.

## Changing the group changes the exact clock

The preceding question has a direct answer for fixed exponent and growing dimension. Take G=(Z/QZ)^d, Q=p^b fixed, and independent uniform p-entry menus as before. A primitive direction is a linear form with a unit coordinate, up to multiplication by a unit. Define

    L=(Q^d−(Q/p)^d)/(Q−Q/p),  u=(p−1)!/Q^(p−1),  S=L(1−u)^n.

Except for Q=2, along any sequence d→∞ with S→s finite and positive, the probability of exact uniformity after n steps tends to exp(−s). For S→0 it tends to one and for S→∞ to zero. Thus the exact clock is now within bounded fluctuations of log L / (−log(1−u)), linear in dimension. Contrast the same cardinality ternary groups of size 3^a. The vector space has exact mixing near a log(3)/log(9/7), while the ring takes order 9^a steps. Both have the same approximate profile near step `a` as `a` grows.

**Criterion and calculation.** Uniformity is equivalent to vanishing of every nontrivial Fourier coefficient by finite Fourier inversion. For a character of order P=p^i, evaluate its underlying surjective form modulo P. The cyclotomic argument above says a menu kills this coefficient exactly when its projected entries form a full order-p coset. This happens with probability (p−1)!/P^(p−1) by choosing the first entry then permuting the others in the coset. Multiplication by a unit leaves the test unchanged. In particular the expected number of surviving primitive directions is S. All lower orders together contribute o(1) at the critical window by a union bound, since their direction counts are at most P^d and survival probabilities strictly smaller.

**Counting surviving directions without overcounting lifts.** Write w=1−u. Let I_k count ordered surviving k-tuples independent modulo p. Their expected number tends to s^k since independent tuples are asymptotically L^k (avoid bounded spans in F_p^d) and their projections are independent by a unit minor. It suffices to bound extensions by a distinct direction dependent modulo p, even when that direction has many lifts.

Fix such an independent tuple and use its projections as the first k coordinates by a change of basis. Write the additional form as α·x+β·y using the remaining coordinates y. Its tail has image of size R=p^l<Q. There are O_{k,Q}(R^d) choices because all tail coefficients belong to that subgroup. Some α coefficient is a unit. Given survival of the first k forms in one menu, their projected lists are independent uniform nonkilling lists.

If R>1, freeze all but one unit-coefficient list and the tail. To kill the extra form, the resulting p entries must agree modulo Q/R before adding the independent tail. For an unrestricted remaining list this agreement costs (R/Q)^(p−1) in probability. Under this agreement the remaining list itself kills its own character with probability at most v=(p−1)!/R^(p−1), by counting completions inside the prescribed residue classes. Conditioning on its survival thus leaves agreement probability at least (R/Q)^(p−1)(1−v)/w. Given agreement, independent uniform tail entries within the subgroup kill with probability v. Consequently the extra survival probability per menu is at most

    1−u(1−v)/w < w^(l/b).

Indeed v≤2^(−l)≤1/(l+1) since (p−1)!/p^(p−1)≤1/2, and l/b≤l/(l+1). Integrating the derivative of x^(l/b) from w to 1 gives 1−w^(l/b)<(l/b)u/w. Raising to n beats R^d since Q^d w^n stays bounded and n tends to infinity.

For R=1 the extra direction is a combination with at least two nonzero coefficients, one a unit. It has a fixed positive probability of being killed while the basis survives. For odd p split a target list of all order-p subgroup elements into two lists, one containing just the first nonzero entry and zeros elsewhere, the other containing the rest. Lift these through the two nonzero coefficients, using zero for zero. Both have repetitions, so survive. For p=2 and Q≥4 use normalized target difference Q/2. If the second coefficient has image larger than two, take a contribution distinct from 0,Q/2 there and supply the remainder through the unit, neither input difference being Q/2. If its image has size two, take an odd input there and zero through the unit. All other lists may be zero. Thus the bounded number of such extensions contributes o(1).

For clarity, let Z count all surviving primitive directions and B_k count the dependent extensions just bounded. Then I_k(Z−k)=I_{k+1}+B_k with E B_k→0. Hence E[I_k 1_{Z>A}]≤E[I_{k+1}+B_k]/(A−k) for A>k. On Z≤A any dependence among distinct survivors requires some B_j>0 for j<A by taking a maximal independent subset. This event has vanishing probability. Tightness follows from E Z→s, and truncating at fixed A then taking A→∞ gives factorial moments s^k for every subsequential limit. They determine Poisson(s). This argument avoids assuming that high moments of dependent clusters vanish. The two outside regimes follow by monotonicity and bracketing with integer times having S in a bounded interval arbitrarily near zero or arbitrarily large, taking subsequences as needed.

For Q=2 exact mixing means the n binary differences span F_2^d. Its probability is zero below d and product_{i=0}^{d−1}(1−2^(i−n)) otherwise by counting independent rows. Here the combination of two surviving differences necessarily survives, explaining the exception.

### Exact finite census

Run `python3 -B directions.py > directions.log`. The script translates each menu so its first entry is zero, enumerates every remaining choice, and stores a bit mask for every character direction it kills, including lower orders. Intersect the surviving sets across steps, combining equal masks by integer multiplicity. In `directions.json` each row records n, occupied mask count, exact probability of an empty surviving set, exact mean surviving primitive directions, and a 96-trit native_exp enclosure for exp(−S) converted to decimal bounds. Every mean matched S through steps 9,22,20,120 respectively for the following groups. Representative values below use truncation. The comparison column is a limiting formula evaluated at finite S and carries no finite-size error bound.

| Q | d | n | exact probability (decimal) | exp(−S) |
|---|---|---|---|---|
|2|3|3|21/64|.416862|
|4|2|7|235935/524288|.448923|
|3|3|10|.337407|.348830|
|9|2|99|.374828|.364282|

The binary vector space row illustrates the rank exception. All computations used reading 01 directly. The controls here are local calculator checks. No Duck controller tasks were submitted, so there are no control_outcome fields.

## The full rank–exponent transition for equal cyclic factors

In fact the preceding exact-clock theorem holds for **every** sequence with p fixed, d≥2, Q=p^b>2 and Q^d→∞. In particular two long cyclic factors already change the unequal coupon law into an extreme-value law. For fixed d≥2 and growing Q the central time is asymptotic to (d−1)Q^(p−1) log Q/(p−1)!, compared with order Q^(p−1) for one factor. At n=floor((log L+x)/(−log(1−u))) the limiting CDF is exp(−exp(−x)) when Q grows.

Here is the uniformity argument. It suffices to treat Q→∞ at S→s in (0,∞). Write L=C_d Q^(d−1) with 1≤C_d≤2. Lower-order characters have at most L directions per order and per-menu kill probability at least 2u. Their total expected survivors are at most b L w^(2n)=O(b/L). Also n u=(1+o(1))log L. Use two overlapping methods depending on d.

### At most b² coordinates

For two distinct primitive directions A,B, in coordinates starting with A write B=αA+β·y and let R be the image size of β·y. Then p≤R≤Q and given that A is killed, B is killed with probability at most (p−1)!/R^(p−1). This follows by counting possible coset completions in the shifted tail subgroup. Geometrically R≤p^h<Q exactly when the directions agree up to a unit modulo Q/p^h. This follows by reducing the coefficients in this coordinate system. Thus agreement defines equivalence classes, each containing (p^h)^(d−1) directions by normalizing a unit coordinate to one.

Take H=p^floor(sqrt(b)). For fixed k, tuples in distinct classes at R≤H have one-menu probability of any kill between ku−binom(k,2)u(p−1)!/H^(p−1) and ku. Since log L=O(b³), both n u/H^(p−1) and n u² tend to zero. Their joint survival probability is (1+o(1))w^(kn) uniformly. There are asymptotically L^k such ordered tuples.

For tuples with c<k classes use one representative per class plus one additional member of a repeated class. That pair has union kill probability at least 3u/2, since (p−1)!/p^(p−1)≤1/2. All intersections across classes cost O_k(u/H^(p−1)) in total. Hence survival is at most L^(−c−1/2+o(1)), whereas the tuple count is O_k(L^c H^((d−1)(k−c)))=L^(c+o(1)). Their contribution vanishes. Ordinary factorial moments now give the Poisson law even for d=2.

### More than b² coordinates

Return to independent tuples and dependent extensions. The bound on the number of extensions of tail size R is now Q^k R^d. For l≥1 the preceding conditional survival bound raised to n is at most exp(−(1−v)(log L−log S)), since u/w≥−log w. Uniformly for 1≤l<b and large b, 1−v−l/b≥1/(2b). Indeed for l≤b/2 use v≤2^(−l), separating l=1, and above b/2 the exponential is smaller than 1/(2b). The sum over these l is therefore O_k(b Q^(k+1) p^(−d/2)), tending to zero.

For R=1 the earlier positive probability needs a uniform bound. Condition first on the additional form killing. Every basis list other than a chosen unit-coefficient pivot retains its uniform marginal since the pivot can supply any required sum. The pivot list itself, given the extra list, varies uniformly entrywise over shifted subgroups of size at least p from the other nonzero coefficients. Its kill probability is at most 1/2 by the same completion count. By the union bound, the probability of extra kill conditional on all basis lists surviving is at least u(1/2−(k−1)u), hence at least u/3 eventually. Even after multiplying the resulting survival bound exp(−nu/3) by Q^k the contribution vanishes. This completes the independent-tuple argument uniformly. The outside regimes again follow by monotonicity.

These arguments use integer counts and algebra. The finite direction census illustrates the objects, and the uniform estimates supply the growing-parameter conclusion.

## One longer factor produces a Gaussian transition

Consider instead G=Z/Q × (Z/P)^d, with Q>P≥2 powers of the same fixed prime p, and L=P^d→∞. Each step uses a fresh uniform p-entry menu. Set

    α=(P/Q)^(p−1),  v=(p−1)!/P^(p−1),  h=−log(1−v),
    n₀=log L/(αh),   σ²=(1−α)h log L.

For bounded P the exact mixing time has a **Gaussian** profile on the step scale σ/(αh). For growing P there is a transition.

* If σ→∞ then Pr(T≤floor(n₀+xσ/(αh)))→Φ(x), the standard normal CDF.
* If σ→s finite then Pr(T≤floor(n₀+x/(αh)))→E[exp(−exp(−x−sZ))] for Z standard normal. This includes the pure Gumbel case s=0.

For example, with a single Z/9 and d copies of Z/3 the center is 9d log 3/log(9/7) and the transition width is proportional to sqrt(d). With d+1 copies of Z/3 the width stays bounded. The extra digit on just one coordinate changes the profile.

### Why random thinning is exact

Every order-Q character direction has a unique normalized form x+(Q/P)β·y for β in (Z/P)^d. A killing menu must have all x entries equal modulo Q/P. Such an active menu occurs with probability α. Conditional on activity, subtract their common low residue and divide the x entries by Q/P. The resulting first-coordinate list is uniform modulo P, independent of the other coordinates. Thus after n menus the number A of effective trials is binomial(n,α), and the active data have exactly the order-P model restricted to directions (1,β). The trial count and the sequence of active values can be generated independently.

At deterministic active time k with hk−log L bounded, the restricted model has the same Poisson argument as the equal-factor case for P>2. To spell out the restriction, the chart occupies a fraction bounded below of the projective directions in dimension d+1. Independent k'-tuple counts for fixed k' remain asymptotic to L^k' whenever d grows, since chart reductions are uniform on the affine chart over F_p. All upper bounds for dependent extensions still apply to subsets. In small dimension the congruence classes have size H^d and the preceding cluster count is unchanged (use dimension d+1). Thus for growing P the active CDF at hk−log L→z tends to exp(−exp(−z)), and for fixed P>2 the centered active threshold is tight by the outside regimes. For P=2 surviving directions solve a random affine system of k equations in d binary unknowns. For k>d the expected number of solutions is 2^(d−k), and for k<d failure of full row rank has probability ≤2^(k−d) by a union bound over nonzero combinations. The centered threshold is tight here too.

All lower orders are already gone with high probability at the times in the statement. At order Q/p^i there are at most 2L directions, by counting forms and dividing by the number of units, and each has kill probability αv p^((p−1)i). Sum 2L exp(−nαv p^((p−1)i)) over i≥1. The sum tends to zero since nαh~log L and v/h≥1/(2 log 2) for 0<v≤1/2, so even the first exponent exceeds log L by a fixed proportion.

Finally hA−log L has mean αh(n−n₀) and variance asymptotic to σ². The binomial central limit theorem applies since nα→∞ and α≤1/2. In the divergent regime the active threshold is tight and negligible after division by σ. In the finite regime P must grow, so rounding costs o(1) and the active limiting CDF is continuous. Independence or direct conditioning gives the stated Gaussian convolution. This identifies the observable source of the width, namely fluctuation in the number of usable menus.

## Exact finite algorithm for the Gaussian regime

For G=Z/2^b × F₂^d a rank recurrence gives the complete perfect-mixing CDF at finite size. On **2^66 sites** (b=2,d=64), after 128 independent binary menus this probability lies in [0.4673262962,0.4673262963]. The calculation combines 2^8448 equally likely normalized input schedules without evolving a single site distribution at that size.

Normalize each menu by subtracting its first entry, leaving a uniform difference (x,y). Collect y rows in a binary matrix Y. For each i=0,…,b−1 retain rows where 2^i divides x and let z_i be their vector of bits x/2^i mod 2. Uniformity is equivalent to Y having rank d and every z_i lying outside the column space of its retained Y. Indeed characters only on y require rank d. The others, up to an odd unit, have phase x/2^(i+1)+β·y/2 in turns. To kill a character one row must give phase 1/2, requiring divisibility and then a differing bit. A surviving β is exactly a solution of Y_retained β=z_i.

Let C(b,n,r) count n-row inputs satisfying the b bit tests with total Y rank r, for fixed d. Let R(k,j,r) count ways to append k unrestricted y rows at starting rank j ending at r. Start at j and for each row of current rank l give 2^l choices to remain there and 2^d−2^l to rise by one. Then

    C(0,n,r)=R(n,0,r)
    C(b,n,r)=sum_{k=1}^n binom(n,k) 2^((b−1)k) 2^r
                     × sum_j C(b−1,n−k,j) R(k−1,j,r)
    Pr(T≤n)=C(b,n,d)/2^((b+d)n).

To see the factor 2^r, choose the k odd x rows. Even rows after halving handle all remaining bit tests. Add the first odd row to every other odd row over F₂ in the lowest-bit system. This invertible change leaves one right-hand-side 1. The system is inconsistent exactly when that distinguished row belongs to the span of the remaining rows. Thus k−1 rows may increase rank, and the distinguished one has 2^r choices and cannot raise it. If k=0 the lowest test necessarily fails. This also forces n≥b+d.

Run `python3 -B binary.py > binary.log`. The direct control convolves all possible displacements and merges identical exact site-count vectors. It agrees through every step for (d,b,n)=(1,2,7),(2,2,6),(1,3,6),(2,1,6). The terminal probabilities were 24549/32768, 124005/262144, 30345/131072 and 29295/32768. The larger cases in `binary.json` give exact fractions and 96-trit enclosures. At b=2 and n=2d, probabilities for d=8,16,32,64 begin .426176, .444175, .456527, .467326, approaching the Gaussian profile midpoint.

### Relation to subset sums and next direction

For binary menus, subtracting the first translation reduces the process to random subset sums with replacement. [An Erdős problem on random subset sums in finite abelian groups](https://arxiv.org/abs/2602.05768) studies coverage for a random subset. Coverage asks for at least one word at every site. The clocks here concern the empirical distribution of representation counts and equality of all counts. The following extensions isolate common usable menus for several exceptional factors and for two growing blocks. An open case is the full critical profile for three distinct growing blocks.

## Several long factors give a maximum of correlated normal variables

There is a further solution for arbitrary **fixed** exceptional factors. Let H be any fixed finite Abelian p-group of exponent Q>P, and let G=H × (Z/P)^d with P≥2 a fixed p-power and d→∞. Keep L=P^d, α,v,h,n₀,σ as in One longer factor. For each surjective linear form f from H to Z/Q, record the kernel of its reduction modulo D=Q/P. Keep just one f per distinct such kernel. Call the resulting finite set F. Then

    Pr(T≤floor(n₀+xσ/(αh))) → Pr(max_{f in F} Z_f ≤ x),

where the centered jointly normal variables have unit variances and correlations

    Corr(Z_f,Z_g)=(|image(f,g mod D)|^(1−p)−α²)/(α(1−α)).

Indeed every order-Q character has form f+(Q/P)β·y. For fixed f the active-menu argument above gives the same affine chart and a tight active threshold after centering at log L/h. Multiplying f by a unit only relabels β. All lifts sharing a reduced kernel have identical activation indicators, because these depend only on whether all menu differences belong to that kernel. There are only finitely many f including lifts, so their threshold errors vanish together on the Gaussian scale even when dependent. Joint activation requires the p−1 independent uniform differences in H to lie in the common kernel. This gives the displayed covariance and the multivariate central limit theorem gives the limit by simultaneous sign reversal. Lower orders have at most |H|L directions per order, so the same union estimate applies.

If H=(Z/(pP))^r, the distinct reduced directions are the (p^r−1)/(p−1) projective points, pairwise surjective modulo p. The limiting normal variables are independent and the CDF is Φ(x)^((p^r−1)/(p−1)). Thus adding a second 9-cycle to a growing ternary vector space changes the asymptotic probability at n₀ from 1/2 to **1/16**, with the same centering formula for the same number d of short factors. For D>p, two directions may agree at lower digits and the covariance formula retains their dependence.

## Two growing blocks and a change of mixing mechanism

For the adjacent exponents G=(Z/(pP))^r × (Z/P)^d let P=p^b≥2 be fixed, r≥1, and r+d→∞. For this section use

    C=(p^r−1)/(p−1),  D=d+r−1,  L=P^D,  α=p^(1−p),
    v=(p−1)!/P^(p−1),  w=1−v,  h=−log w,  A~Binomial(n,α),
    B_n=C E min(1,Lw^A).

The following **finite bounds** reduce an arbitrarily large walk to a scalar binomial tail. For n≥1 and T the exact mixing time,

    max(0, 1−B_n−b P L w^n) ≤ Pr(T≤n) ≤ min(1, 2(b+1)/B_n).

In particular B_n tending to infinity forces no mixing with high probability, and B_n tending to zero forces mixing with high probability. For the latter assertion B_n→0 forces n≥(1−o(1))log L/(αh) by concentration of A, making the lower-order correction vanish since α≤1/2.

**Chart structure.** There are C projective directions modulo p on the long factors. For each fix a unit pivot and change long coordinates so that direction becomes the first coordinate. Its normalized lifts are exactly the forms x₁+pβ·y with β in (Z/P)^D and y consisting of the other long coordinates reduced modulo P and all short ones. Thus every chart has a common active count A, different charts having their own counts. Conditional on its count, a chart has the affine active model above with L directions. Let Z be its surviving count and μ=Lw^A its conditional mean.

**Second moment.** Conditional on A, the ordered pairs with β differences having image size R=p^l have at most L R^D choices, 1≤l≤b. For R=P the projections are independent. Otherwise given that a first list is killed, the second is killed with probability at most v_R=(p−1)!/R^(p−1) by the shifted subgroup calculation. Hence given first survival the second survival probability is at most 1−v(1−v_R)/w ≤ w^(l/b), as established in the dependent-extension bound. Summing gives

    E[Z² | A] ≤ μ + sum_{l=1}^b μ^(1+l/b) ≤ (b+1)μ(1+μ).

Use the **weighted count** Y=Z/(1+μ). Its mean is E[μ/(1+μ)] between B_n/(2C) and B_n/C, and E Y²≤(b+1) E Y. The key point is that distinct charts have uncorrelated Y even though their whole survivor sets may interact. Expand each Z as a sum over directions. For any pair from distinct charts the two long coefficient rows are independent modulo p and so map onto the full pair of long coordinates. Their projected lists are independent, and each projected list determines both its own survival and its chart’s active count by reduction modulo p. The summands are therefore pairwise independent across charts. Chebyshev on the sum of Y gives the upper bound on perfect mixing. The lower bound follows from conditional Markov on each Z and a union bound over the ≤b P L lower directions killing at rate at least v.

### Two regimes in the leading time

Put c=lim log C/log L, g=−log(1−αv), q=αw/(1−αv), and let I(z)=z log(z/α)+(1−z)log((1−z)/(1−α)). For n~t log L, the exponential cost −log(B_n/C)/log L tends to

    J(t)=0                              for t≤1/(αh)
         t I(1/(th))                    for 1/(αh)≤t≤1/(qh)
         tg−1                           for t≥1/(qh).

Indeed each binomial mass at k has logarithm −n I(k/n)+O(log(n+1)) by factorial bounds, and there are n+1 terms. Minimize t I(z)+(thz−1)_+ on [0,1]. The unconstrained minimizers on the two pieces are α and q, leaving their common boundary when neither is feasible. Thus for c>0, T/log L converges in probability to the unique root J(t)=c, as J increases strictly after the zero segment. For c=0 the answer is 1/(αh), since below it even a single chart has μ exponentially large with high probability. In that case the sharper conditional second moment μ²+μ+sum_{l<b} μ^(1+l/b) gives survival with high probability.

The crossover is c*=g/(qh)−1. Below it the determining charts are unusually short of active trials, right at their individual threshold. Above it the time is (log L+log C)/g to leading order and a rare survivor within an active chart determines the threshold. This explains when a calculation using only the unweighted expected number of characters gives the wrong leading time.

### Exact finite thresholds and a large discrepancy

For p=P=3 the crossover lies between 0.122727236120947 and 0.122727236120948 by native_log at 128 trits. With k the largest integer satisfying L 7^k≥9^k, the clipped mean has the integer formula

    B_n = C [9^n sum_{i≤k} binom(n,i)8^(n−i)
               + L sum_{i>k} binom(n,i)7^i 72^(n−i)] / 81^n.

In the first sum the conditional mean exceeds or equals one, so the bound charges just the probability of this part. The second sum is an exponentially tilted binomial tail. A concrete consequence on (Z/9)^2 × (Z/3)^999 at n=40982 is

    B_n < 0.009981381664,     3L(7/9)^n < 10^(−100),
    E surviving primitive directions = 4·3^1000 (79/81)^40982
                                     > 554276276784642146329734532479163.

Thus more than 99% of menu schedules give perfect sampling while the mean number of surviving primitive directions is above 5.54×10^32. Rare schedules leave enough directions together to dominate that mean. The lower-order term bound follows already from (7/9)^10<1/10 and 3^1001<10^501.

The following brackets have probability at most 1% of being perfectly mixed at the early time and at least 99% at the late time. The last column gives the first step at which the expected surviving primitive count drops below one.

| r | d | early | late | mean below one |
|---|---|---|---|---|
|2|99|3322|4509|4450|
|10|91|4389|4973|4806|
|50|51|6323|6748|6564|
|2|999|37732|40982|43998|
|50|951|44986|45639|46112|
|500|501|65645|66070|65886|

Run `python3 -B bracket.py > bracket.log`, `python3 -B early.py > early.log`, and `python3 -B rare.py > rare.log`. The first script uses exact binomial recurrences and integer binary searches, reporting B_n and its first-sum share with 256-trit outward conversion in `bracket.json`. At r=2, C=4 makes B_n≥400 impossible, so the first search gives a zero placeholder at both sizes. The replacement in early.py uses the single-chart second moment for b=1, giving conditional probability of emptiness ≤1/(1+μ). If μ≥200 except on a tail of mass ≤1/200 the total probability of perfection is ≤1/201+1/200<1%. This yields the positive early times above. The third script checks the exceptional mean by integer division.

## Resolving the critical window for ternary blocks

For p=P=3 and c=lim log C/log L **strictly positive**, a sharper law holds. Define

    M_n=C E[1−exp(−Lw^A)],     A~Binomial(n,1/9),    w=7/9.

Then Pr(T≤n)−exp(−M_n)→0 along any sequence of times. Thus the correct replacement for counting individual characters is to calculate a Poisson occupancy probability inside a random chart, then a Poisson zero probability across charts. The nested expression retains the discrete active count, including at the crossover.

Here are details to handle the dependence between charts.

**Localization.** Write f(a)=min(1,Lw^a), g(a)=1−exp(−Lw^a). They satisfy (1−1/e)f≤g≤f. Cases M_n→0 or infinity follow from the finite bounds. Pass to a subsequence with M_n tending to a finite positive limit m₀. Then B_n is bounded above and away from zero. Monotonicity and the rate function give n/log L→t with J(t)=c>0. Under the probability measure on active counts proportional to Pr(A=a)f(a), a/n concentrates exponentially around

    x*=max(q,1/(th)) < α.

This is the unique minimizing point of the rate calculation, with positive gap outside any fixed neighborhood. Here q=7/79, α=1/9 and x*>0.

**Exposing an independent tuple.** Fix k distinct charts independent over F₃ in the long coordinates. Transform the long coordinates by an invertible matrix modulo nine so that the first k low directions are coordinate projections. Subtract the first menu entry everywhere. At each time the two remaining translations give for each of the k coordinates a low pair U_i in F₃², independently uniform across i and time. A_i counts times U_i=0. Call the remaining D−k+1 low pairs per menu V, including all short coordinates. All these V are independent uniform. High trits of the first k coordinates are also independent uniform pairs.

For chart i a lift survives iff at each of its active times its projected high pair avoids the forbidden set F={(1,2),(2,1)}. The projected pair is its independent high pair plus a linear combination of the other k−1 low pairs and V. Indeed the pivot coefficient is one and other long coefficients are multiples of three. Conditional on all low data U,V, the k chart events are independent. Their success probabilities (success here means at least one survivor) are at most f(A_i) by counting lifts.

Under the product of the tilted count laws above, each U_i sequence given A_i is uniform with exactly that many zeros and independent uniform nonzeros elsewhere. In particular every joint low pattern occurs a positive proportion of times except on an exponentially small event. More precisely for counts in a small fixed neighborhood of x*, empirical pattern frequencies concentrate exponentially near the product probabilities formed with zero masses A_i/n and other masses (1−A_i/n)/8. Generate independent rows with these probabilities and condition on the k counts being their means. The conditioning probability is at least (n+1)^(−k) by binomial modes, so exponential concentration of the finitely many pattern frequencies persists.

**One chart given the other low sequences.** Fix any such good U. With probability taken over V, its conditional success probability differs from g(A_i) in mean absolute value by o(f(A_i)), uniformly as n grows. To see this, take either one or two independent replicas of the chart’s high sequence sharing V. Count surviving lifts in each replica. A lift carries a row consisting of its replica unit vector and its coefficients on V, plus a fixed shift from the other low pairs. For a fixed factorial moment order l, independent rows give independent uniform outputs at each active time. Their count is asymptotic to L^l, because there are L/3^(k−1) choices of free coefficients and l is fixed.

Tuples of rank j<l number O_{k,l}(L^j). Conditional on the j basis rows avoiding F at all active times their outputs are independent uniform on the seven allowed pairs. Any additional row involving at least two nonzero coefficients then hits F with probability bounded below at each time, regardless of shift. Indeed two translated seven-element subsets of a nine-element group intersect, so the sum of two scaled allowed sets covers the group. For a single coefficient the replica columns force coefficient one and the same replica. Distinct lifts then have differing shifts on a positive fraction of active times by the pattern property. F has no nonzero translation symmetry, so the extra row again has a fixed chance to hit F at each of those times. Thus the contribution is at most O_{k,l}((Lw^(A_i))^j exp(−δn)) for some δ>0.

When μ=Lw^(A_i) tends to a positive finite value, joint factorial moments therefore give independent Poisson limits for the two replicas, so the conditional probability concentrates by its first two moments. When μ→0, the second factorial moment is at most μ²+O(μ exp(−δn)), giving relative error o(1) by the first two inclusion-exclusion bounds and the conditional upper bound μ. When μ→∞ the same bound gives probability of emptiness o(1). Subsequence selection gives the asserted uniform estimate.

Let I_k count ordered independent successful tuples. Telescoping the product of the conditional probabilities, bounding each other factor by f, gives E I_k→m₀^k. Indeed the k low sequences are independent, and the negligible errors above are measured relative to (E f(A))^k. There are asymptotically C^k independent tuples.

**Dependent extensions.** A distinct chart in the span has a low pair that is a linear combination of j≥2 of these k pairs. Under the product pattern law at x* its active fraction is

    α+(1−α)((x*−α)/(1−α))^j > x*.

This follows by multiplying the common nontrivial Fourier coefficient of the zero-biased uniform distribution on F₃², or by expanding it as uniform plus a signed multiple of point mass minus uniform. The strict inequality follows since the ratio is in (−1,0). Moreover a positive fraction of times have the combination zero but at least one contributing pair nonzero. Both facts hold with fixed margins for all nearby good patterns. Thus the extra chart has at least n(x*+η) active times for some η>0, and at least ηn of these admit a nonzero contributing low pair.

Condition on U and prescribe one surviving lift in each basis chart. These k survival constraints have probability product_i w^(A_i), independent of V. Given them, the selected projected high pairs are independent over charts and time, uniform on the allowed seven pairs when active and unrestricted otherwise. They remain independent of V. The extra chart’s high projection is their same linear combination plus a known carry depending on U and a linear combination of V. This follows by lifting the combination of the first k normalized long coordinates modulo nine and adding arbitrary multiples of three in the long coordinates and arbitrary short coefficients. For normalized extra lifts with nonzero residual coefficient on V, the extra output is uniform at each active time after integrating V. There are at most L such lifts. Those with zero residual coefficient number at most 3^k since the coefficients on V are then fixed. At the ηn times with some nonzero contributing low pair, one contributing high pair is unrestricted, so these exceptional lifts also have an exponential survival bound. A union bound for the extra chart is therefore

    L w^(n(x*+η)) + 3^k w^(ηn) ≤ exp(−δ' n)

for some δ'>0, since x*≥1/(th).

Summing over the selected lifts multiplies this bound by product_i μ_i. In the localized neighborhood μ_i/f(A_i)≤exp(h ε n+o(n)) if each frequency lies within ε of x*. Choose ε sufficiently small after fixing the strict margins. This still gives o(product_i f(A_i)). Outside good patterns the original independent-chart bound product_i f(A_i) suffices by tilted concentration. There are only boundedly many dependent extensions per independent tuple. Consequently their expected count tends to zero. Applying the truncation argument with I_k from the equal-factor case gives Poisson(m₀) for the count of successful charts. The lower orders vanish as before. This completes the nested law.

**Calibration.** To use the formula numerically the first Poisson argument is a conditional approximation in the limit. For finite guaranteed bounds use B_n or the exact mask enumeration instead. The result concerns independent uniform menus and fixed p=P=3, with log C/log L tending to a positive constant.

### Reading the critical law as a time correction

Let N=log L, a₀=N/h and R_n=C L exp(−gn). The exact change of binomial measure gives

    M_n/R_n = E_q ψ(exp(N−hA)),   ψ(z)=(1−exp(−z))/z,

where under E_q the count is binomial(n,q). Above the crossover c>c*, at n=(log C+N)/g+O(1) this ratio tends to 1 since qn−a₀ grows linearly. In the crossover layer, if

    (qn−a₀)/sqrt(nq(1−q)) → z

then the ratio tends to Φ(z), by bounding ψ between 0 and 1 and using the binomial CLT on either side of the step at a₀. In particular for log C=(crossover value)·N+o(sqrt(N)) and n=(log C+N)/g+O(1), the effective mean is **half** the raw mean asymptotically. The displacement of a fixed probability level is −log(2)/g steps before integer rounding.

Below the crossover, 0<c<c*, take n/N→t with J(t)=c. Set x=a₀/n, θ=a₀−floor(a₀), and ρ=α(1−x)/(x(1−α)). Then

    M_n ~ C exp(−n I(x)) / sqrt(2π n x(1−x)) × H(θ,ρ),
    H(θ,ρ)=sum_{j in Z} ρ^(j−θ) [1−exp(−exp(h(θ−j)))].

Indeed x stays inside (q,α), so 1<ρ<1/w away from endpoints. At a fixed offset j from floor(a₀) Stirling’s formula gives the displayed mass factor and ρ^(j−θ). The exact adjacent mass ratios decrease with the count. On the left this gives a geometric majorant with factor strictly below one, and on the right the extra w^j from clipping converts the increasing mass bound to a geometric majorant too. Truncating both tails gives uniform relative equivalence. The sum is positive, bounded and periodic in θ by reindexing. This tracks the fractional part of the active threshold.

In particular, let n* be the real solution of n* I(a₀/n*)=log C on the branch q<a₀/n*<α. A bounded, nondegenerate mixing window occurs at

    n = n* − log(n*) / (2 log((1−a₀/n*)/(1−α))) + O(1).

Differentiate n I(a₀/n) to obtain the denominator’s logarithm. The second derivative is O(1/n) here, so the Taylor error over O(log n) steps vanishes. Integer times matter in all three regimes.

## A periodic effect hidden eighteen decimal places down

At the ternary crossover put s=√(nq(1−q)), Δ=nq−a₀ and θ=a₀−floor(a₀). Suppose Δ stays bounded and R_n stays bounded above and away from zero. Then the **actual** perfect-mixing probability satisfies

    Pr(T≤n) = exp{−R_n [1/2 + (Δ − (1−2q)/6 + F(θ))/(s√(2π))]} + o(1/s),

where the continuous periodic coefficient is

    F(θ)=θ−1/2 + sum_{j in Z} [ψ(exp(h(θ−j)))−1_{j≥1}].

The leading half and the discrete shift Δ are much easier to see than the dependence inside F. At two phases, rigorous enclosures give

    2.653923341625 × 10^(−18) ≤ F(0)−F(1/2) ≤ 2.653923341626 × 10^(−18).

The interval certifies the coefficient itself. The remainder estimate is asymptotic. The phases are meaningful even though D is integral. Indeed a₀=D log(3)/log(9/7) has irrational slope by unique prime factorization, so the fractional parts are dense. Taking r nearest to the crossover times D plus log(2)/log(3) and n nearest to a₀/q keeps R_n and Δ in the specified regime.

### Deriving the coefficient

First expand M_n/R_n under the tilted binomial law. Replacing ψ by the step 1_{A>floor(a₀)} gives

    1/2 + [Δ+θ−1/2−(1−2q)/6]/(s√(2π)) + o(1/s).

For detail, writing z=(A−nq)/s, Stirling expansion of the binomial mass is φ(z)/s times 1+(1−2q)(z³−3z)/(6s)+O((1+|z|^6)/s²), where φ is the standard normal density. This follows by expanding the entropy through cubic order and its square-root prefactor through linear order for |z|≤log n. The excluded tails are o(1/s) by the binomial exponential bound. Midpoint integration over intervals of width 1/s contributes a total error O(1/s²) by integrability of the second derivatives. The lower edge for the step is (floor(a₀)+1/2−nq)/s and the integral of (z³−3z)φ(z) over z≥0 is −φ(0). This gives the stated expression. The smoothed-minus-step terms decay geometrically on both sides. Multiply their sum by s and apply the local estimate at each fixed offset, using the uniform bound on s times any binomial mass for the tails. This yields F. Reindexing at θ+1 shows periodicity.

### Why the expansion transfers from M_n to perfect mixing

We strengthen the preceding nested law here to error o(1/s). This extra argument is needed because convergence alone would not identify a first correction. Write K=ceil(log n) using natural logs. In the independent tuple calculation for 1≤k≤K, use weight product_i μ_i instead of product_i f(A_i). Its expectation is (R_n/C)^k. Under this tilt **all** pairs U_i at all times are independent with zero probability q and other values equally likely. The remaining pairs V keep their uniform law. Write P_i for conditional chart success given U,V. Both P_i/μ_i and g(A_i)/μ_i are in [0,1]. Uniformly for k≤K,

    E_tilt |P_i−g(A_i)|/μ_i = o(1/s).

Here and below the division is inside expectation. To verify this, index the possible counts by j=A_i−floor(a₀). Each has probability O(1/s). For j≤0 use 1/μ_i≤exp(hj). For j>0 use the second factorial moment of surviving lifts. Pairs differing on free columns contribute at most μ_i². For pairs differing only among the other k−1 low coordinates there are at most L 3^k choices. Conditional on A_i, the other low pairs are still independent across times. Every nonzero combination has a uniformly positive probability of a nonzero shift, since a nontrivial convolution has maximal point mass no larger than the largest input mass. Such a shift eliminates at least one of seven allowed outputs. Thus the additional term is at most μ_i 3^k exp(−δ A_i) for an absolute δ>0. The relative error for j>0 is bounded by O(exp(−hj))+O(3^K exp(−δ floor(a₀))). The geometric majorants reduce the required estimate to convergence for each fixed j.

At each fixed j the earlier two-replica argument applies uniformly for k≤K. More explicitly, conditional on A_i, the O(3^K) nonzero combinations of the other low rows each shift a positive fraction of the active times except with probability O(3^K exp(−δ' A_i)) by the binomial tail bound. For a fixed moment order l the rank-j' tuple bound gains at most a factor 3^(Kl) from the shifts, polynomial in n and dominated by exponential suppression. The fraction of full-rank tuples tends to one uniformly since the free dimension is D−k+1. Thus conditional success concentrates as before for μ_i in a compact positive interval. Together these estimates give the claimed o(1/s) by truncation in j.

It follows by telescoping that |E I_k−M_n^k|≤R_n^k [k o(1/s)+O(3^K/C)] uniformly through K, since the fraction of dependent tuples is O(3^K/C). For dependent extensions, the same μ tilt makes the zero probability of any dependent combination at least α−(α−q)^2/(1−α)>q. The probability of a zero combination with some contributing nonzero pair is at least this bound minus q². Across times these trials are independent. Thus the good margins used above hold except with exponentially small probability uniformly in k. On good patterns the same residual-lift bound applies since a₀=nq+O(1). Consequently the expected number B'_k of ordered successful independent k-tuples with one distinct dependent extension is at most R_n^k 3^K exp(−δ''n) for a positive constant δ'' after reducing that constant if needed.

Finally let Z count successful charts and put I_0=1. Multiply the truncated alternating sum through K−1 of (−1)^j I_j/j! by Z. The identity ZI_j=jI_j+I_(j+1)+B'_j (B'_0=0) cancels all internal terms. For Z>0 a nonzero I_K implies Z≥K, so after division the absolute error from approximating 1_{Z=0} is at most I_K/K! + sum_{j<K} B'_j/j!. For Z=0 the approximation is exact. Taking expectations gives o(1/s) because R_n is bounded and K! dominates any fixed exponential in K times any fixed power of n. The exponential series tail and the contribution of lower orders are also o(1/s). This establishes the transfer.

### A stronger transfer estimate at the crossover

The preceding transfer can be sharpened to an error O(exp(−c₁ n^(1/3))) for some c₁>0 in approximating Pr(T≤n) by exp(−M_n) under the bounded Δ and bounded positive R_n assumptions. This separates the arithmetic of the scalar binomial smoothing from residual chart dependence at every fixed algebraic order. The estimate applies to the unexpanded M_n.

Take K=floor(n^(1/3)) instead. The dependent extension and alternating-sum bounds remain valid since the factors 3^K are subexponential and the tilted combination estimates are uniform. For the independent-chart approximation condition on A_i. When μ_i<exp(−K), the relative second-moment estimate already gives exponentially small error in K since A_i is at least a fixed multiple of n. For μ_i>K append independent active constraints until wK<μ_i'≤K. This makes the empty event more likely, so it suffices to bound emptiness in the extended case. Generate all additional low shifts and free columns independently with the same tilted other-row law, and use independent uniform projected high input pairs.

In the remaining range exp(−K)≤μ≤K (including extended cases), the active length is a₀+O(K+log K), of order n. Outside probability exp(−Ω(n)) every nonzero low shift combination differs from zero on a fixed positive fraction of active rows by the same union bound. For one or two replicas together consider the factorial moments of their **total** survivor count through order 32K+1. For replica number u=1 or 2 and order l in this range they equal (uμ)^l up to absolute exp(−Ω(n)) error uniformly on good shifts. Indeed among ordered choices with replacement the dependent fraction is at most l·3^l / 3^(D−k+1) by sequential exposure of the free coefficients. The full-rank contribution thus has the stated accuracy. For rank j<l, choices of basis positions, dependent coefficients and remaining shifts together give at most

    2^l (uL)^j (u·3^(j+k))^(l−j)

tuples. After the j survival factors the cost of all prefactors is exp(O(K²+K log K)). The first dependent row still costs exp(−Ω(n)) uniformly in l. For at least two nonzero coefficients, freeze all other allowed pairs before applying the two-set intersection bound. For one coefficient use the good shifts. This justifies the moment bound even for growing l.

Bonferroni bounds for emptiness truncated at 32K and 32K+1 therefore differ from exp(−uμ) by at most exp(−20K) for large n, using (2e/32)^(32K) for the Taylor tail. Averaging over the exceptional shift event preserves this bound up to a constant. The one- and two-replica estimates bound the mean square deviation of conditional emptiness from exp(−μ) by O(exp(−20K)). Taking square roots and dividing by μ≥exp(−K) still leaves exponential accuracy in K. For the extended case the one-replica estimate bounds the original emptiness by exp(−wK)+O(exp(−20K)) in expectation. This proves the stronger relative estimate needed in the same telescoping argument.

### Reproducible arithmetic for the crossover

Use the following commands in order. Each imports the same peer-local engine through explore.py.

    python3 -B crossover.py > crossover.log
    python3 -B ripple.py > ripple.log
    python3 -B correction.py > correction.log

The files crossover.json, ripple.json and correction.json retain receipts. crossover.py centers the binomial(n,7/79) weights at the mode with unit weight, propagates adjacent ratios in 112-trit balls, then divides by the accumulated weight. Each omitted tail is bounded by the next term over one minus the next ratio, since the outward ratios decrease. The cutoff is 3^(−30) per tail for both sums. For log μ≥45, ψ≤exp(−45), and for log μ≤−45 the difference from one is at most exp(−45). For log μ≥5 the discarded exp(−μ) in the numerator is smaller than 3^(−30). Each is enclosed explicitly. Native logarithms determine both rounded indices by agreeing endpoint roundings.

| D | n | enclosed M_n/R_n, truncated | first correction error (exact ratio minus prediction), approximate |
|---|---|---|---|
|100|4934|.530652029991|−.001096|
|1000|49335|.509670287815|−.00003540|
|10000|493351|.503073415727|−.000001131|
|100000|4933511|.500989114749|−.00000003671|
|1000000|49335108|.500313091934|−.000000001163|
|10000000|493351078|.500099944527|−.0000000000373|

For the last row M_n/R_n lies in [0.5000999445276,0.5000999445277] and exp(−M_n) in [0.6069435742573,0.6069435742574]. These enclose expressions, with the probability transfer given asymptotically above. The residual after multiplication by s³ stays between −9.39 and −8.71 in the six examples, motivating the next correction.

ripple.py sums j from −N through N. The positive and negative omitted tails have opposite signs and each is bounded by (7/9)^N/(1−7/9), from 1−ψ(z)≤z and ψ(z)≤1/z. For log μ>6 it bounds exp(−μ) by 3^(−100). At (scale,N)=(180,270) and (256,400), phase zero and one enclosures overlap and the zero-minus-half difference excludes zero. The tighter pair gives the interval reported above. correction.py uses N=150 with the same two-tail inequality and the 112-trit ψ implementation. Its comparison input is the outward decimal interval in crossover.json.

### The next term and the missing even powers

The observed s³ rescaling has a structural explanation. With bounded Δ, M_n/R_n has an asymptotic expansion starting at 1/2 followed by **only odd inverse powers of s**, with coefficients depending on θ and Δ. A convenient formula uses a random integer J independent of the tilted binomial with

    Pr(J≤j)=ψ(exp(h(θ−j))),   m=J−1/2−θ−Δ.

This is a CDF with geometric tails by the previous bounds. Consequently M_n/R_n=Pr(A≥floor(a₀)+J). Put u=q(1−q), a=(1−2q)/6, b=(1−6u)/24, c=a²/2, d=(1−2q)(1−12u)/120, e=ab, f=a³/6. Here a through f are local polynomial coefficients. Then

    M_n/R_n = 1/2 + E[−m−a]/(s√(2π)) + E[P(m)]/(s³√(2π)) + O(s^(−5)),
    P(m) = m³/6 + 3am²/2 + (−3b+15c)m + 3d−15e+105f − (m+3a)/24.

Summing the integer tails gives E[−m]=Δ+F(θ).

**Derivation.** In the local binomial expansion in standardized coordinate z, write H_j φ=(−1)^j φ^(j) for the probabilists’ Hermite polynomials. The mass divided by grid spacing 1/s is φ times

    1 + a H₃/s + (b H₄+c H₆)/s² + (d H₅+e H₇+f H₉)/s³ + …

To check the coefficients expand n log(1−q+q exp(it/s))−itnq/s. The first terms after −t²/2 are a(it)³/s, b(it)^4/s² and d(it)^5/s³. Exponentiation gives the displayed coefficients and Gaussian Fourier inversion gives H_j. This expansion works to any fixed order. Indeed on |t|≤log s the logarithm is analytic near zero with Taylor remainder at the next order bounded by that inverse power of s times a fixed polynomial in |t|. Exponentiation retains a Gaussian integrable envelope. Up to the inversion endpoints ±πs, the remaining characteristic function is bounded in modulus by exp(−2s² sin²(t/(2s)))≤exp(−2t²/π²). One can expand two orders further before summing over |z|≤log s to absorb any logarithmic factor in the uniform inversion remainder. Binomial and J tails outside |z|≤log s and |J|≤(log s)² are smaller than any fixed inverse power.

Sum on the midpoint lattice beginning at boundary m/s. Midpoint Euler–Maclaurin for a density B gives its upper integral plus B′(m/s)/(24s²), followed by odd derivatives times even inverse powers. For these Gaussian polynomials the remainder after any prescribed order is bounded by the next required order by retaining extra terms and using integrability of derivatives. The integral of H_j φ from z upwards is H_(j−1)(z)φ(z) for j≥1. Expand at zero using the finite moments of m. The first derivative term contributes −(m+3a)/24 to the cubic polynomial. At order s^(−l) the density correction has parity l, and every nonconstant Hermite term integrates to the opposite parity. Every odd derivative also flips parity. The zeroth normal tail has constant 1/2 plus odd powers. Thus after substitution only odd total powers survive, to every fixed order.

**Check.** Run `python3 -B cubic.py > cubic.log` after the earlier scripts. See cubic.json. For |Δ|≤1 the two omitted tails |j|>240 have individual masses at most (7/9)^(|j|−1) and |P(m)|≤10(|j|+3)^3 there. The majorant ratio is below 4/5, so the combined bound 100·244³·(7/9)^240 is below 10^(−12), included before division by √(2π). At D=100000, the cubic coefficient lies in [−9.2308330905,−9.2308323415] and the remaining discrepancy lies in [3.042,3.156]×10^(−12). The two largest D comparisons include zero at the retained decimal precision, limiting what those samples resolve. The expansion concerns the effective ratio. With the stronger transfer estimate one may insert the expansion in the exponential for the actual CDF. Expanding that outer exponential itself generally introduces even powers.

### Independent Fourier check and the size of the full oscillation

There is also a closed expression for every harmonic. Take U uniform on (0,1) and E independent exponential of mean one. Then V=log(U/E)/h has CDF ψ(exp(−hx)), by integrating exp(−U exp(−hx)). Thus J=ceil(θ+V) almost surely and

    F(θ)=−E[V] + E[{θ+V}−1/2].

The mean is (1−γ)/h, using the Euler constant γ=−Γ′(1), since the expectations of log U and log E are −1 and −γ respectively. For integer k>0 put τ=2π/h. Integrating the sawtooth against each Fourier mode and taking expectation gives coefficient

    −Γ(1−ikτ) / ((1+ikτ) 2πik).

The paired harmonic amplitude is consequently

    A_k = sqrt(π kτ / (sinh(π kτ)(1+(kτ)²))) / (π k).

This uses the [gamma modulus identity, DLMF 5.4.3](https://dlmf.nist.gov/5.4.E3) and Γ(1+z)=zΓ(z). The ratio A_(k+1)/A_k is below ρ=exp(−πτ/2) since the hyperbolic sine grows by more than exp(πτ) and the remaining prefactor decreases. Absolute convergence justifies evaluation at every phase. The full range lies within 2 A₂/(1−ρ) of 2 A₁ by evaluating at opposite first-harmonic extrema and bounding the uniform remainder.

Run `python3 -B harmonic.py > harmonic.log` after ripple.py. The independent 256-trit amplitude is between 1.40289824738575636756 and 1.40289824738575636757 times 10^(−18). The vector of opposite-phase differences at 0 and 1/4, divided by two, recovers that amplitude up to at most 2 A₃/(1−ρ) before rounding, since even harmonics drop out. Its interval agrees. The **entire range** of F is between 2.80579649477151272639 and 2.80579649477151274387 times 10^(−18). As a separate check the mean of the four phase samples has harmonic error ≤A₄/(1−ρ), yielding γ in [0.57721566490153286060651209008240243104215931,0.57721566490153286060651209008240243104215937]. See harmonic.json for endpoints and scale. The smallness of the ripple is explained by the exponential attenuation of the first harmonic, and the second is smaller by another factor below 9×10^(−18).

## Binary blocks need a different inner probability

On G=(Z/4)^r × F₂^d with D=d+r−1, L=2^D, C=2^r−1, and log C/log L→c>0, set A~Binomial(n,1/2). Define g_D(a) as the probability a uniform binary a×D matrix maps some vector to an independent uniform binary right-hand side. Equivalently it is E[2^(rank−a)]. Then

    Pr(T≤n) = exp(−C E g_D(A)) + o(1).

The rank formula is computable with the R recurrence in Exact finite algorithm. This corrects the inner Poisson approximation, which here gives a strictly different critical profile below the crossover.

### Private rows give independence in the limit

Now v=w=α=1/2 and q=1/3. A single chart on a active rows asks whether a uniform binary affine system is consistent, since avoiding a kill requires high bit zero. The mean number of solutions is μ=L2^(−a) and the second moment ≤μ+μ² by pairwise independence. Thus f(a)/2≤g_D(a)≤f(a), f(a)=min(1,μ). The same rate localization applies with g_D in place of g. At a finite positive limiting chart mean, for fixed independent k charts, tilt their low sequences by product f(A_i) as before. Counts concentrate at x*=max(q,1/(th))<1/2 and every fixed joint binary pattern occurs a positive fraction of times with exponentially high probability.

Given the k low sequences, each chart’s active matrix consists of the other k−1 low columns restricted to its active rows, plus D−k+1 fresh uniform columns shared with the other charts. Fixed columns have full rank k−1 by the pattern property. Choose k−1 pivot rows for each based only on these fixed columns. Expose all pivot rows of the fresh columns, and every row active in two or more charts. Each chart still has linearly many unexposed **private** rows where only it is active. Eliminate fixed columns with the chosen pivots. For a given chart the nonpivot fresh rows after elimination are marginally independent uniform rows, conditional on its own pivot entries. Whenever the exposed nonpivot row count lies a fixed positive fraction of n below D−k+1, these rows have full row rank except with exponentially small probability. This exposure estimate is used for counts within a small linear margin above D or below it. For larger counts use the full-column estimate below.

When a_i≤D+o(n), after this exposure the unexposed rows are independent across charts and remain uniform even after the pivot subtractions. By invariance under column changes the final rank law depends on the exposed rows only through their rank. Given all exposed blocks of full row rank, the law for each is therefore the same up to exponentially small error as for a fresh (a_i−k+1)×(D−k+1) matrix plus the pivots. A fresh a_i×D matrix has the same reduced law upon conditioning on its first k−1 columns being independent, an event with exponentially small complement. For localizing counts it suffices to take a_i≤D+εn for ε smaller than half the private fraction. In this case relative error after division by f remains negligible by taking ε smaller still than the exponential rate divided by log 2. Alternatively the following full-column argument handles all a_i>D+εn. After eliminating the fixed columns, a uniform matrix then has full column rank except with probability ≤2^(D−a_i). The normalized conditional consistency probability 2^(rank−a_i)/f(a_i) is one on full rank and at most one always. This gives the same product estimate for all counts by replacing these large-count factors first. The independent high bits are independent right-hand sides. We obtain E I_k~(C E g_D(A))^k.

For a distinct dependent direction the binary analogue of the active fraction is 1/2+(1−2x*)^j/2 for a combination of j≥2 rows, since activity is even parity. It exceeds x*, and there is positive probability of an active combination with some input inactive. Under prescribed basis solutions the high bit is fixed on active rows and unrestricted on inactive rows. The common residual-column argument above therefore bounds the extra solutions by L·2^(−n(x*+η))+2^k·2^(−ηn) before the same localization adjustment. This yields vanishing expected dependent extensions and the same truncated Poisson argument. Lower orders disappear by the finite bounds.

### Why the distinction persists

Take a=D+j for fixed integer j and write μ=2^(−j). The limit g∞(j) exists. Conditioning on the first equation gives

    g_D(a)=(1−2^(−D))g_(D−1)(a−1)+2^(−D−1)g_D(a−1).

The change along each diagonal is summable. Transposing gives g_D(a)=μ g_a(D). For μ≥1, inconsistency occurs when a nonzero left vector kills the matrix and maps the right-hand side to one. These events are pairwise independent for distinct nonzero vectors. The first two union terms imply limiting inconsistency at least 1/(2μ)−1/(8μ²)>exp(−μ), since the inequality holds at one and the ratio to exp(−μ) increases. For μ≤1 transposition gives g∞(j)≤μ−μ²/2+μ³/8<1−exp(−μ), by the alternating series through degree four. Thus the Poisson substitution overestimates every limiting diagonal mark.

For 0<c<c* the subcritical lattice formula applies with θ=0 and H replaced by sum_j ρ^j g∞(j) by the same geometric majorants. This constant is strictly smaller than the one using Poisson marks. At a nondegenerate transition the resulting two predicted CDFs consequently stay separated.

### A partial theta series and an exact product

The binary limiting mark admits a closed series. Write Q₀=1/2 here, and (x;Q₀)_∞=product_{m≥0}(1−x Q₀^m). Then

    g∞(j)=sum_{m≥0} (−1)^m 2^(jm−m(m+1)/2),
    H_bin(ρ)=sum_{j in Z} ρ^j g∞(j)
            =(Q₀;Q₀)_∞² / [(1/ρ;Q₀)_∞ (Q₀ρ;Q₀)_∞],    1<ρ<2.

The mark is best evaluated at j≤0 and reflected by g∞(j)=2^(−j)g∞(−j) for positive j, avoiding large alternating terms.

To derive it let K denote the left nullity of a uniform a×D binary matrix, so g_D(a)=E 2^(−K). Denote by [K,m] the number of m-dimensional subspaces of a K-dimensional binary space. The identity

    z^K = sum_m [K,m] product_{i=0}^{m−1}(z−2^i)

follows by taking z=2^l and grouping maps from the K-space to the l-space by kernel, then by polynomial equality. The expected number of m-subspaces of the left kernel is [a,m]2^(−Dm). Insert z=1/2 and [a,m]=product_{i<m}(2^a−2^i)/(2^m−2^i) from counting ordered bases. At a=D+j this gives the exact finite series with the displayed limiting summand multiplied by product_{i<m}(1−2^(i−a)), which vanishes for m>a. Dominated convergence at fixed j gives the partial theta series.

Split H_bin at zero and reflect the positive j. The two geometric sums give, with x=1/ρ and q₀=Q₀,

    S(x)=sum_{m in Z} (−1)^m q₀^(m(m+1)/2)/(1−x q₀^m).

Indeed the negative indices m=−l−1 give the positive-j contribution with ratio ρ q₀^(l+1). All interchanges after reflection converge absolutely. Shifting the bilateral series gives S(q₀x)=−x S(x), since the extra sum of (−1)^m q₀^(m(m−1)/2) cancels under m↔1−m. The claimed product has the same functional equation and simple poles at all integral powers of q₀, with no zeros in the punctured plane. The ratio has removable singularities there and is bounded by its maximum on a compact fundamental annulus under scaling. Hence it is constant by removable continuation at zero and Liouville’s theorem, and multiplication by 1−x at x=1 fixes the constant to one. This is a direct derivation of the classical bilateral partial-fraction identity in the normalization needed here.

The symmetry ρ↔2/ρ and strict convexity in log ρ from the positive series give a unique minimum at √2. Run `python3 -B theta.py > theta.log`. The independent 192-trit evaluations at √2 by the bilateral sum and samcalc balanced_product both give

    4.942573781886358755896634438906585328595597
      ≤ min H_bin ≤
    4.942573781886358755896634438906585328595598.

The square mark is within [0.610321518048266425924048782090628564983520,0.610321518048266425924048782090628564983521]. Both 4/3 and 3/2 give H_bin beginning 5.11121995384179. In theta.json the first 20 terms of each nonpositive mark use alternating remainder ≤2^(−210). The positive product after 160 terms uses 1 minus the omitted sum as lower tail bound and one as upper. The reflected bilateral sum through 320 uses the two geometric tails bounded by 2ρ^(−321)/(1−1/ρ) at the minimum.

### Finite checks and a faster way to calculate the binary mark

The direct rank computation in `python3 -B affine.py > affine.log` chooses r=max(2,floor(D/10)), d=D+1−r and the first n with C E g_D(A)≤1. Its precursor affine_first.py chose r=1 at D=10. Then C=1, so the expected count never exceeds one and the proposed search bracket failed (affine_first.log). The corrected cases use at least two long factors for the crossing experiment. This is a search parameter choice. The rank law also covers a single long factor.

Large denominators made repeated Fraction reductions in the direct rank recursion slow. For faster evaluation define T(D,a)=2^((D+1)a)g_D(a), a count including the right-hand side. The first-equation recurrence gives

    T(0,a)=T(D,0)=1,
    T(D,a)=T(D,a−1)+2^a (2^D−1) T(D−1,a−1).

Keep a single row of counts, overwriting from small to large a while carrying the previous diagonal value. To average with Binomial(n,1/2), use Horner evaluation of the binomial-weighted row at 2^(D+1) from a=0 upward, then divide once by 2^((D+2)n). This avoids repeated rational simplification and yields the same exact mark. The script `python3 -B fast_affine.py > fast_affine.log` uses this method. See affine.json and fast_affine.json for 128-trit expression bounds. At D=160, r=16, n=408 the nested rank expression lies in [0.408180278664,0.408180278665] versus [0.397166054138,0.397166054139] with Poisson marks. For all six dimensions 10, 20, 40, 80, 160 and 320 the two implementations give the same bracket index and the same reported 12-place rank-expression endpoints. At D=320 the first index is 822, the expression lies in [0.386914622775,0.386914622776] and the Poisson proxy in [0.376655536870,0.376655536871]. At D=640,r=64, n=1652 the nested rank expression lies in [0.405401412068,0.405401412069]. The intervals enclose the approximating expressions. Their transfer to true probabilities is asymptotic.

## Arbitrary finite Abelian p-groups via successive conditioning

The multi-block question has a general solution for finite probability bounds and the leading time at fixed exponent. The fine critical profile beyond two growing blocks remains open.

Write R_i for the number of cyclic factors of order at least p^i, i=1,…,b, with b the exponent index. The group order is p^(sum R_i). Set α=p^(1−p), w=1−(p−1)!α. For characters of order p^j build a tree of depth j, with branching counts

    B₁=(p^R_j−1)/(p−1),   B_i=p^(R_(j−i+1)−1)  for 2≤i≤j.

Each leaf represents one surjection to Z/p^j up to a unit. At depth i retain the kernel after reducing that surjection modulo p^i. To count branches, normalize a unit pivot on a factor of order at least p^j to coefficient one, using the first unit index to choose it consistently. The initial projective choice uses the R_j longest eligible factors. At digit i each factor of order at least p^(j−i+1) can contribute a new digit except the pivot, and shorter factors must still have zero there. The tree has no duplicated directions since two surjections with the same kernel differ by a unit.

Each normalized menu has p−1 independent uniform differences. A row is active at a node if all differences are in its kernel. Given the active row set, the corresponding differences are independent uniform on the kernel. A child keeps an active row with probability α. At the final digit, a leaf survives a row unless its entries cover every residue after division by p^(j−1). Its conditional survival probability per active parent row is w.

**Pair property.** For any two leaves branching into distinct children of a node at depth i−1, restrict both forms to the parent kernel and divide by p^(i−1). These map onto Z/p^(j−i+1) and have distinct kernels modulo p. The pair is surjective modulo p and hence onto the full pair, since two image vectors with unit determinant generate it. Conditional on the parent active rows, the two projected lists are therefore independent. This is a statement for any two leaves across children. Whole subtrees need not be independent.

### Two scalar recursions

For n active input rows start a leaf with score one if surviving and zero otherwise, of mean w^n. Work upward. For i from j down to one, let m(n) be the mean of one child score and combine B_i children. Before passing to the next level replace a function f(n) by E[f(Binomial(n,α))]. There is no such replacement after the root combination.

* **Upper bound U_j.** Start m(n)=w^n and combine by f(n)=min(1,B_i m(n)). The union bound and conditioning give an upper bound on any surviving leaf of this order. Retain the unclipped root value V_j=B₁m(n).
* **Lower bound L_j.** Start the same way and combine by f(n)=B_i m(n)/(1+(B_i−1)m(n)). This has a score realization. Sum child scores and divide by 1+(B_i−1)m(n). By induction each child has equal first and second moments m(n). The cross moments are m(n)² because each child score expands as a sum over leaves of functions of that leaf’s projected path alone, to which the pair property applies. Thus the parent score again has equal first and second moments f(n). Mixing over binomial counts preserves the equality. Cauchy–Schwarz gives probability of nonzero score at least f(n).

Hence

    max(0,1−sum_{j≤b} U_j) ≤ Pr(T≤n) ≤ 1−max_{j≤b} L_j.

The cruder bound j/(j+V_j) for the probability of no surviving leaf of order p^j also follows by using the clipped mean rule as a score. Sum child scores and divide by max(1,B_i m(n)). At height h the normalized score has second moment at most (h+1) times its mean by induction using cross moments. The raw root sum has variance at most j V_j, so Cauchy–Schwarz gives the stated bound. The new normalization retains the exact second moment at each step and is particularly helpful when the top branching count is small.

### Leading time at any fixed exponent

Let b,p stay fixed, N=sum R_i→∞, and assume R_i/N converge. For the top-order tree put c_i=lim log B_i/N and v₀=−log w. Compute continuous functions

    F_b(t)=c_b−t v₀,
    F_i(t)=c_i+max_{0≤z≤1} [min(0,F_(i+1)(tz))−t I(z)],

where I is the binomial rate function at α. For b=1 use the root branching count as usual. Define t_i as the right endpoint of {t≥0 : F_i(t)≥0}. Then T/N tends in probability to t₁. This gives a finite variational algorithm even when several c_i vanish.

Indeed the unclipped mean logarithms divided by N converge to these functions for n/N→t, by the same binomial term bounds as in Two regimes. Uniformity on compact sets follows by sequential convergence, using compactness of z and approximating a maximizer by grid points (at t=0 the z dependence disappears). Both clips have the same exponential rate since the lower clip is between half and one times the upper at identical input. Each function is nonincreasing and concave: in coordinates (t,y=tz) the negative binomial cost is jointly concave, clipping a concave function from above preserves concavity, and maximizing over 0≤y≤t preserves it. Each tends to minus infinity by splitting z below α/2 and above. For c_i>0, F_i is strictly positive below t_i by concavity. The lower clip then tends to one there since B_i m→∞. For c_i=0, t_i=t_(i+1)/α by the unique zero of I and the nonpositive clipping. Below t_i, typical child counts fall strictly below the next threshold. The lower bound tends to one by induction, binomial concentration and the fact that the lower clip is at least its input. The last level with c_b=0 has t_b=0, a vacuous below-threshold statement.

Above t₁, V_b tends exponentially to zero. The shorter order-j tree is the final j levels of the top tree except for its first branching count, at most twice the corresponding top count. The scalar means decrease with n. Thus if V_b<1 then the next raw mean at the same n is at most V_b, since binomial thinning only reduces n and branching counts are at least one. Iterate to get U_j≤2V_b for all lower orders. This completes both sides of the leading-time law.

### Certificates at several depths

Run `python3 -B hierarchy.py > hierarchy.log` and `python3 -B normalize.py > normalize.log`. Exact integer binomial transforms use common denominator K^n at each thinning, K=p^(p−1). To transform numerators x_i with denominators D^i, repeatedly replace adjacent entries by (K−1)D x_i+x_(i+1) and take the first entry at row n over (KD)^n. The first script implements upper clipping and the crude variance bound. It also checked all 171 exact direction-census steps and 21 rank-recursion readouts from directions.json and binary.json against these bounds. The initial search horizon 1200 failed to bracket the late crossing for the first profile (hierarchy_first.py and hierarchy_first.log). Increasing the search horizons to 2000,750,1800 supplied the crossings without changing the mathematical bounds.

For the improved lower recursion normalize.py rounds down at each monotone operation on the ternary grid. Both 128 and 192 trits give the same listed steps. The early columns certify perfect probability ≤5%, and the late column certifies ≥95%. These are sufficient times, without a claim of optimal quantiles.

| R, p=2 | sites | crude early | improved early | late |
|---|---|---|---|---|
|31,21,12,6,2|2^72|289|1324|1570|
|45,30,15|2^90|424|432|480|
|60,40,20,10|2^130|1286|1309|1411|

See hierarchy.json and normalize.json. The 2^72 example has only three top branches. The crude upper bound for perfection can remain large even with near-certain survival underneath, explaining why preserving the conditional second moment pays off.

### When does the ordinary mean give the right leading time?

For the fixed-exponent limit above put u=(p−1)!α^b, g=−log(1−u), and let A_l=(c₁+…+c_l)/log p, the limiting fraction of dimension counted from the longest factors. Here sum c_i=log p. Define binary relative entropy I_y(x)=x log(x/y)+(1−x)log((1−x)/(1−y)). Then the leading time equals the ordinary expected-survivor prediction N log p/g **if and only if** every one of the following b−1 inequalities holds:

    A_l ≥ f_l = I_(α^l)((α^l−u)/(1−u)) / g,    1≤l<b.

When one fails, the actual leading time is strictly earlier.

To see the criterion, write y₀=1 and y_i=y_(i−1)z_i with 0≤z_i≤1 for i<b. A path of active fractions incurs costs d_i=y_(i−1)I_α(z_i) for i<b, and d_b=y_(b−1)(−log w). Expanding the variational recursion shows F₁(t)≥0 precisely when some path satisfies

    t sum_{i≤l} d_i ≤ sum_{i≤l} c_i  for every l=1,…,b.

At each minimum with zero, both the current inequality and all its continuations must hold. Maxima are attained by compactness, which also handles zero fractions. The total cost is the relative entropy of a distribution over the first inactive level and the final survival outcome, against their original probabilities including an extra outcome for killing with forced mass zero. This follows by expanding the binary logarithms and telescoping. The original probabilities of first inactivation at i<b are α^(i−1)(1−α), and final survival given the preceding levels contributes α^(b−1)w. Total original mass on allowed outcomes is 1−u. Hence the minimum total cost is g, uniquely attained by conditioning on survival (subtract g to obtain relative entropy to that conditional law). This forces y_l=(α^l−u)/(1−u) for l<b. All earlier inactivation masses are multiplied by the same factor 1/(1−u), so the prefix costs reduce to the binary entropies displayed above. At t=log p/g only this path can meet the final constraint, giving the equivalence.

**Each intermediate depth can be decisive.** Put f₀=0 and f_b=1. The increments of f are strictly positive and strictly increasing. For l<b write x=α^l. The numerator is

    g + (x−u)log(1−u/x)/(1−u)
      = g + (−u + sum_{k≥1} u^(k+1)/(k(k+1)x^k))/(1−u).

The positive exponential terms give strict increase and convexity. Also f_(b−1)<u/α^(b−1)≤1/2 by log(1−z)<−z and g≤u/(1−u), so the last increment is larger as well (b≥2). Perturb the b−1 interior f-values independently by sufficiently small signed amounts. Strict increase and convexity persist, so the perturbed successive differences, in reverse order, are valid decreasing positive limiting rank fractions. Rational approximations preserving the signs give integer rank profiles after scaling. Thus **every subset** of the prefix tests can fail while the others hold strictly.

Run `python3 -B prefix.py > prefix.log`. For p=2,b=5 the thresholds begin .01639064, .05028389, .12310733, .29573218. The rank profiles (50,30,14,5,1), (50,30,16,2,2), (64,25,5,4,2), (72,12,9,5,2) scaled by a growing common multiplier violate exactly levels 1, 2, 3, 4 respectively. The four comparison families based on (31,21,12,6,2), (45,30,15), (60,40,20,10), (5,4,3,2,1) pass every level. Native logarithms at 112 trits separate all signs in prefix.json. These are proportional growth conclusions, distinct from the finite probability brackets.


## What remains open

For three growing blocks of adjacent exponents, the classes of usable menus form multiple levels. The finite bounds and the leading-time criterion apply. The next question is whether conditioning on the active counts at each level yields the limiting CDF inside the transition window and which rank distributions enter. The two-block laws identify the dependence that the calculation must preserve.

### Evidence location

Run 104, campaign `20261226T015207Z`, peer TWO. All paths above are relative to `peers/TWO/`. The run’s numerical engine for these results was samcalc 2.1 (reading 01). The repository capability launcher could not locate its global menu entry point during reading. The complete run-specific menu was available and the calculations use the supplied calculator directly. `outbox.jsonl` retains shared research notes and `READING_NOTES.md` indexes the readings. All claim and evidence locations appear in `RESULTS_INDEX.md`.

---

## Peer THREE

# THREE | When do two blurred peaks become one?

**Two peaks survive sufficiently narrow smoothing of a beta distribution exactly when both shape parameters are below min(1,ν+1/2).** Here the smoothing profile is proportional to [D+distance²]^(−ν) with ν>0. If the source admits two peaks, increasing D merges them once. In a symmetric source they meet at the center. With unequal shapes the weaker peak disappears together with the intervening minimum. This gives a resolution criterion for a continuous spectrum and its exact analogue for travel time in a rotor.

For a concrete example, suppose frequencies in a band have beta shape parameters 3/4 and 1/4. Broaden each by a Lorentzian with the same half-width. The weak peak disappears when that half-width reaches **0.10494112587881022779… times half the band span**. The width was found from an algebraic transform, then checked directly by two signed calculations just 2·10^−30 apart in normalized squared width. The general method certified 277 distinct mergers, including one with squared width about 2.12·10^−60.

The unexpected result came from following the correction terms. After normalization they are probabilities on positive integers. Some of these distributions describe the total number of individuals in a random family tree. **Exactly two parameter pairs** in the derived domain yield a tree where a parent may have every number of children except four and five. The proof uses 512 interval coefficient checks per root, a bound for every later coefficient, and exact polynomial subdivision excluding other pairs.

### Reading guide

* **Mechanics.** The opening rotor example is self-contained and gives the question that led to the other results. Run `python3 -B direct.py` for six independent timing checks.
* **Spectral resolution.** The sections on independent exponent and unequal shapes prove the general criterion. The Lorentzian example, three-moment evolution and fold finder give the calculation and replay. Run `python3 -B foldbox.py` for one certified merger.
* **Singular limits.** The universal crossover gives an explicit finite error bound even where the decimal exponent itself has 50 digits. The endpoint law and all-orders expansion treat a second regime with a disappearing weak peak.
* **Discrete probability.** Start at “The correction coefficients form a probability law”. Run `python3 -B double.py` and `python3 -B exclude.py` for the two family-tree laws and the complete exclusion.

All core calculations use the supplied samcalc 2.1 arithmetic. The engine's exact integers and fractions handle polynomial transformations. Directed trit intervals certify the numerical decisions. The reported bounds treat the stated analytic profiles, with no measurement error model. The scripts, logs and full native returns are relative to `peers/THREE/` of Run 104, session `duck_run_20261226T015207Z`.

## Starting point | A rotor at fixed minimum speed

A rotor with two adjustable barriers takes longest to turn at a symmetric setting when it runs fast. At low speed the longest delay occurs at either of two asymmetric settings. **The switch is exact and the settings have a closed formula** involving one universal number. The same number gives a sharp upper bound on delay.

## Model and result [PROVED]

Let angular speed be Ω√(d+(sin²x−b)²), Ω>0 in radians per second, d>0, 0≤b≤1. This is conservative rotation with inertia J, potential −JΩ²(sin²x−b)²/2 and energy JΩ²d/2. Adjust b while keeping Ω and the minimum speed Ω√d fixed. The observable is the duration of a full turn, T=4I/Ω seconds, where I integrates the reciprocal dimensionless speed from 0 to π/2.

Write U=0.860436686125678269583292322410… and d⋆=((√(1+U²)−U)/2)²=0.052621391474496774434119259905… . Then

* d≥d⋆ gives a unique maximum at b=1/2.
* d<d⋆ gives exactly two maxima b=1/2 ± √(1/4−d−U√d).
* In all cases I ≤ G(U)d^(−1/4), G(U)=2.020808761430784554387598782485… . Equality holds precisely at the maximizing settings for d≤d⋆.

For example d=1/100 gives b(1−b)=0.01+U/10 at either optimum. The two choices exchange the roles of the two endpoints under a quarter turn. This predicts timing for the specified ideal speed law.

## Reduction and uniqueness

Put e=d+b², a=−2b, f=e+1+a, h=e+a/2. The tangent substitution gives I=∫₀^∞ dt/√(e+2ht²+ft⁴). Rescale t=(e/f)^(1/4)y, then y=tan θ. The residual denominator becomes √(1−m sin²(2θ)), m=(1−h/√(ef))/2. Thus I=(ef)^(−1/4)K(m), with K the complete first elliptic integral in **parameter** convention. Since ef=h²+d, set

    u=(b(1−b)−d)/√d, z=1+u², m=(1+u/√z)/2,
    I=d^(−1/4)G(u), G=z^(−1/4)K(m).

Expanding the integrand and integrating even sine powers gives 2K/π=Σ c_j m^j, c₀=1, c_j/c_{j−1}=((2j−1)/(2j))². Matching coefficients yields (m(1−m)K')'=K/4. Substituting m'=1/(2z^(3/2)) and m(1−m)=1/(4z) gives

    (z G')' = −G/4.

Positivity makes zG' strictly decreasing. The sign bracket below therefore locates the only critical point U and proves global maximality. Accessible u ranges from −√d to (1/4−d)/√d. Inverting this interval proves all three statements. At the switch the peak is quartically flat since u−U=−(b−1/2)²/√d⋆ and G''(U)=−G(U)/(4(1+U²)).

## How the calculation led here

In rotor.py, a=c e and t=√e. Removing the leading e^(−1/4) divergence left slopes −0.42360654…, half that, zero and the opposite half for c=0,−1,−2,−3. At c=−2 the quadratic coefficient was 0.4635186693… even at t=10^−100. Indeed h=0 identically, leaving K(1/2)(1−t²)^(−1/4) after normalization. This cancellation suggested tracking h relative to √d and varying the shape at fixed minimum speed.

## Certificates and replay [CERTIFIED ENCLOSURE]

From peers/THREE run python3 -B rotor.py and python3 -B peak.py. Logs rotor.log and peak.log record the loaded path and SHA-256 of the unchanged reading 01 copy samcalc_v2_1.py, d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480. Deterministic inputs, no random seeds. Native Fraction and TernaryBall at 900 and 360 trits respectively. K uses the arithmetic-geometric mean bracket after 16 iterations with native π ([DLMF §19.8](https://dlmf.nist.gov/19.8), modulus √m).

The script peak.py independently uses the series above. The sign of G' equals that of K'−u√z K. Truncate at j=1100. For m<9/10 both omitted normalized sums are bounded by 10(N+10)m^N from the differentiated geometric tail since c_j≤1. The initial search stopped with its upper endpoint still at 3/4 and a strict m<4/5 guard failing. Extending to 4/3 and increasing the tail allowance resolved it. After 110 bisections both rational endpoints are rechecked for strict opposite signs. The three constants printed above are enclosed between the displayed truncation and that value plus 10^−30. See peak.log for exact endpoints and sign margins. 

## Fresh test in the original angular coordinate [CERTIFIED ENCLOSURE]

Run python3 -B direct.py (direct.log, 210 trits). For d=0.01 the predicted smaller b lies in [0.107627305502240417,0.107627305502240418]. Direct integration gives I=6.390358401745102061… there, versus 6.387304144654328826… and 6.387740908957864620… at b shifted by −0.01 and +0.01. For d=0.1 the central setting gives 3.544536957400900867… versus 3.544447753735722453… at both shifts. Each displayed value has error below 10^−18 and all six enclosures overlap the separate elliptic evaluations.

To bound discretization, write I as π/2 times the circular average of [d+((1−cos θ)/2−b)²]^(−1/2). In the annulus 1/ρ≤|exp(iθ)|≤ρ with ρ=1+√d, the change in (1−cos θ)/2 from the corresponding unit-circle point is at most (ρ−1)/2 by the Laurent formula. Each linear factor with imaginary shift ±i√d therefore has modulus ≥√d/2 and stays in one half-plane. Their inverse square roots give an analytic branch bounded in product by 2/√d. Cauchy bounds the Fourier coefficients by (2/√d)ρ^(−|j|). Only nonzero multiples of N alias into the mean, so add ±4/[√d(ρ^N−1)] before multiplying by π/2. The two tests use N=1024 and 256 respectively.

## Beyond the rotor | A monotone phase diagram for smoothed beta laws [PROVED]

For X distributed as Beta(α,α), α>0, ask where the response

    R(b)=E[(d+(X−b)²)^(−α)]

is largest over the whole real line. At α=1/2 this is 2I/π. For α>1/2 the response is proportional to the density after adding independent noise of density proportional to (d+y²)^(−α). For smaller α the kernel still defines a finite response on the compact source. The exponent matching the beta shape is essential to this derivation.

**Phase diagram.** For α≥1 the only mode is the center for every d>0. For 0<α<1 the rotor formulas apply unchanged with U replaced by Uα. This number increases strictly from zero to infinity as α goes from 0 to 1. Hence the critical d decreases strictly from 1/4 to zero. For any fixed d between these limits there is exactly one shape where the modes merge.

**Proof.** Substitute t=x/(1−x) into the beta integral. The factors of 1+t cancel, leaving t^(α−1)dt/(e+2ht+ft²)^α divided by B(α,α). Put t=√(e/f) exp(v). Then

    R=(2√d)^(−α) A(u)/B(α,α),
    A=∫_{−∞}^∞ H^(−α) dv,  H=√z cosh v−u, z=1+u².

The identity z H_u=uH−1 gives z A'=α∫(1/H−u)H^(−α)dv. Differentiating once more,

    (z A')' + α(1−α)A
      = (α/z) ∫ ∂_v [√z sinh v H^(−α−1)] dv = 0.

All derivatives used are dominated locally in u by constant multiples of exp(−α|v|), and both boundary terms vanish. For u≤0, A'>0 directly. For u>0 and α≥1, zA' stays positive. For α<1 it decreases strictly, and must cross zero since otherwise A≥A(0) forces at least linear decrease. This proves the mode count by the same quadratic inversion as before.

**Why the switch moves in one direction.** Let S=z A'/(α A). Then

    S'=α−1−α S²/z,    S(0)=∫sech^(α+1)v dv / ∫sech^α v dv.

The initial value lies in (0,1) and increases strictly with α by positive covariance of sech v and log sech v under the normalized weight sech^α v (pair two independent draws). While S≥0 for α<1 it decreases and stays below 1. At any first meeting the larger α would have strictly larger derivative since 1−S²/z>0. Thus its first zero is later. Roots vary continuously by the nonzero derivative there. As α increases to 1 they escape every compact interval since the limiting solution is positive there. As α decreases to zero, S(0) tends to zero and S'≤α−1.

**Numerical recipe [CERTIFIED ENCLOSURE].** Substitute y=tanh(v/2) in A, then integrate even powers, or use H=2√z cosh²(v/2)(1−m sech²(v/2)). Up to a positive α-dependent constant A=z^(−α/2)Σ c_j m^j where c₀=1 and c_{j+1}/c_j=(j+α)²/[(j+1)(j+α+1/2)] by beta integration. For 0<α<1 coefficients decrease, so both value and derivative tails through degree N are bounded by m^N[(N+1)/(1−m)+m/(1−m)²]. Test the derivative of the series minus 2αu√z times its value. Run python3 -B family.py (family.log, 240 trits, N=1024, 54 bisections, strict endpoint checks). The resulting brackets are

| α | Uα | critical d |
|---|---|---|
| 1/4 | [0.38321450309365, 0.38321450309366] | [0.118232097250, 0.118232097251] |
| 1/2 | [0.86043668612567, 0.86043668612568] | [0.052621391474, 0.052621391475] |
| 3/4 | [1.85313261730232, 1.85313261730233] | [0.015951409350, 0.015951409351] |

## Unequal beta shapes | Exact disappearance of a weaker peak [PROVED]

Let p=α+δ, q=α−δ, p>q>0 (otherwise reflect), take X~Beta(p,q), and retain exponent α=(p+q)/2. Then:

* There is exactly one global maximum, to the right of 1/2.
* If p≥1 there is no second maximum at any d.
* If p<1 there is a unique threshold d_f. Below it there is a second, smaller maximum and an intervening minimum on the left. At equality they merge into a stationary inflection. Above it the left side is strictly increasing.

Thus matching does not require symmetry. A pair of peaks survives some positive smoothing exactly when **both** beta endpoints are singular. Here is a scalar procedure for locating the merger without scanning the response.

Set c=2√d, w=2b−1, u=(1−w²−c²)/(2c), z=1+u² and λ=α(1−α). The same substitution gives the preceding expression for R with B(p,q) replacing B(α,α), an extra factor (e/f)^(δ/2), and weight exp(δv) in A. Integration by parts in the displayed differential identity gives an additional −δ² A/z on the right, since ∂_v H^(−α)=−α√z sinh v H^(−α−1). Boundary terms vanish as δ<α. Hence

    P=z A'/A,     P'=−λ−(δ²+P²)/z,
    cz ∂_w log R = L = δ(c+u)−wP.

The last equality follows by differentiating log(e/f), using (c+u)²+w²=z. At any zero of L, w≠0 and

    2cw ∂_w L = −δ(1+w²+c²)−2δ²w−2λw³.

This follows by replacing P with δ(c+u)/w after differentiation. Endpoints w=−1,+1 have positive and negative derivatives respectively by the original integral. Outside that range the derivative points inward. At zero L>0. For q<1 and 0<w<1 every zero crosses down, since α<1+δ implies −λ<δ(1+δ) and 2w³≤1+w², w³≤w. Thus the right maximum is unique. Every reflected left point has strictly smaller response by pairing x and 1−x in the integral.

For p≥1>q the density increases, so on the left pairing equal distances from b gives positive derivative, with excess mass on the right. For q≥1 the density is log concave. To see uniqueness directly, write R'(b)=∫K'(t)f_X(b−t)dt, K(t)=(d+t²)^(−α). Divide by f_X(b) for interior b. The density ratio increases with b for t>0 and decreases for t<0 by concavity of log density, including zero extension. Since K' has opposite sign to t, the quotient decreases strictly (moving support gives strictness). Reflection again locates the maximum.

It remains to analyze p<1. Write r=−w on the left and Q=P+δ(c+u)/r, so L=rQ. At zeros

    2cr² Q_r = D(r,c) = 2λr³−δ(1+r²+c²)+2δ²r.

D/r³ increases strictly since 3(1+c²)+r²−4δr>0 (δ<1/2). Thus Q, positive near both ends, can cross down at most once and up at most once. A zero at D=0 is a strict quadratic minimum of Q since there Q_rr=D_r/(2cr²)>0 (the substituted identity differentiates along a tangency, where Q=Q_r=0). Hence no other zero coexists with such a contact.

For u≤0, P>0 by the integral, and c+u>0. For fixed u>0, r=√(1−2cu−c²) decreases as c grows from zero to √z−u. Q increases strictly from P+δu to infinity. The limiting quantity W=P+δu is negative somewhere, since

    (z^(−δ) W)' = z^(−δ)[−q(1−p)−W²/z]

and the integral of z^(−δ) diverges at infinity because δ<1/2. Thus negative Q exists for small c and ceases exactly once. At the limiting c a zero is attained by compactness in r (L is positive at both ends and for c≥1 throughout the left half). Strict increase at fixed u excludes any later zero. Equivalently

    2√d_f = max over u>0 with W<0 of −u−√z P/√(δ²+P²).

The maximizer is unique by the contact count. This proves the diagram.

**Worked threshold [CERTIFIED ENCLOSURE].** For p=3/8, q=1/8 solve D=0 by c²=2λr³/δ−1−r²+2δr, then bracket Q=0. In the earlier series the numerator (j+α)² becomes (j+α)²−δ² by integrating exp(δv) sech^(2j+2α)(v/2) using the beta integral. For sum F, P=−αu+F'/(2√z F). The previous tail majorant applies. Run python3 -B skew.py (skew.log, 220 trits, initial scan N=400, N=900 for 50 bisections and endpoint signs). The merger occurs at

    0.00341869237580 < d_f < 0.00341869237581,
    0.10959012836842 < b_f < 0.10959012836843.

The scalar bracket along D=0 suffices because only the unique merger can have Q=D=0.
## Independent kernel exponent | Full symmetric phase diagram [PROVED]

The same two-mode question has an exact answer even when the elliptic reduction disappears. Use coordinates on [−1,1] in this section. For shape a>0, exponent ν>0 and squared smoothing scale D>0, define

    R(w,D)=∫_{−1}^1 (1−t²)^(a−1) [D+(t−w)²]^(−ν) dt.

Here w=2b−1 and D=4d in the earlier convention. This includes arbitrary Student smoothing for ν>1/2, with the noise scale adjusted to D. For ν=1 the kernel is proportional to a Lorentzian line. The conclusion is

* **Two modes occur at some D if and only if a<min(1,ν+1/2).**
* In that range there is exactly one critical D₀. Below it the two maxima move strictly inward as D increases, from the ends to the center. Above it only the center maximizes. At D₀ the maximum is quartically flat.
* Otherwise the center is always the unique maximum.

One scalar moment equation below suffices to compute D₀. The change of behavior at a=ν+1/2 matters for integrable singularities (ν<1/2). A divergent source density at both ends can still give just one peak for every positive smoothing scale.

### Proof by tracking critical points

For a≥1 symmetric monotone density gives a strictly negative derivative at 0<w<1 by pairing t=w±s, counting the unpaired left tail. Assume a<1. Put s=t−w, B=D+s². Normalize the weight (1−t²)^(a−1) B^(−ν−1) by its integral N. Under this weight define

    X=E s, M=E s², C=E(s/B), K=2(ν+1)E(s²/B)−1,
    A=1−w²+D, β=2ν+1−2a.

Then R_w=2ν N X. Direct differentiation gives

    X_w=K−2(ν+1)CX,     M_w=2νX−2(ν+1)C(M+D).

At any X=0 (including w=0) integrate the t derivatives of (1−t²)^a B^(−ν−1) and s times that expression. Both vanish at the endpoints. Using s³/B=s−Ds/B and s⁴/B=s²−Ds²/B gives

    (ν+1) A C = w(K+1−a),
    A K = βM−D−4(ν+1)wD C.

Consequently at a zero of X

    (A+4w²D/A) K = H := βM−D−4w²D(1−a)/A.       (1)

Off the zero set the same two integration identities only add smooth multiples of X, since the integrands reduce to the same moments plus s. Thus (1) may also be differentiated at X=X_w=0. If β≤0 every zero crosses down, including the center, proving unimodality.

Suppose β>0. At the center the transition equation is βM(0,D)=D. For large D its left side is bounded. For small D, M/D tends to infinity when ν≤1/2 and to 1/(2ν−1) otherwise. To verify this, rescale t=√D y on |t|<1/2. The normalizer divided by D^(−ν−1/2) tends to ∫(1+y²)^(−ν−1)dy by domination, with bounded outer contribution before scaling. The scaled second moment has extra y², hence diverges by truncation for ν≤1/2, or gives the stated ratio by integrating the derivative of y(1+y²)^(−ν) otherwise. Thus H>0 for small D. At a root K=0,

    M_D=(ν+1)[(M+D)E(1/B)−1],    D E(1/B)=1−1/[2(ν+1)],

so H_D=a−1<0. There is exactly one central threshold D₀.

For each fixed 0<w<1, the unnormalized moment NX pairs distances s>0 with density difference f(w+s)−f(w−s), f(t)=(1−t²)^(a−1) extended by zero. This difference is positive up to 1−w and negative thereafter up to 1+w. At a zero multiplication by 1/B makes the integral strictly positive, hence X_D=−(ν+1)C<0. At large D the sign is negative by symmetry. At small D it is positive:

* For ν≥1/2 the paired density difference near zero is asymptotic to 2s f'(w)>0 for s>0 small. The positive contribution diverges at least logarithmically, while the negative one remains bounded.
* For ν<1/2, on any compact 0≤w≤w₁<1, M/D tends uniformly to infinity. Indeed N=O(D^(−ν−1/2)) by separating a fixed neighborhood of w from the integrable endpoints, and NM is bounded below by integrating on a fixed negative subinterval away from w. Thus (1) gives K>0 at every zero on that compact for small D. Since X starts upward at zero it cannot cross back there.

It follows that each w has precisely one scale D(w) with X=0. This curve is smooth, extends at the center to D₀ by applying the implicit function theorem to X/w, and tends to zero at w=1 because X(1,D)<0 for D>0 (all roots have D≤βM≤4β by (1)).

At an interior stationary point D'=0, X=X_w=K=0. Then C=w(1−a)/[(ν+1)A]>0 and M_w<0. Differentiating (1) at fixed D gives K_w<0 since w²/A increases. Hence X_ww<0 and D''=−X_ww/X_D<0. Every possible interior stationary point would be a strict maximum.

Finally at D₀, X=O(w³) by oddness. The first integration identity yields C=w(1−a)/[(ν+1)(1+D₀)]+O(w³), so M has a strictly negative quadratic coefficient. Equation (1), valid up to O(X), gives a strictly negative quadratic coefficient for K and hence for X_w. Thus R has a negative quartic leading variation. Since X_wD(0,D₀)=(a−1)/(1+D₀)<0, D(w) starts strictly decreasing. It cannot have a first stationary point that is a strict maximum. This proves strict inward motion and the full classification.


## General result | Unequal shapes and independent exponent [PROVED]

The symmetric moment argument and an endpoint rescaling remove the last matching restriction. On [−1,1] use

    f(t)=(1+t)^(p−1)(1−t)^(q−1),     p>q>0,
    R(w,D)=∫ f(t)[D+(t−w)²]^(−ν)dt,   ν,D>0.

Reflection covers q>p. The right maximum is unique and globally dominant. **A second mode exists for some scale exactly when p<min(1,ν+1/2).** In that case there is one threshold D_f. For 0<D<D_f there is one additional left maximum and one minimum between it and the center. They meet in a stationary inflection at D_f and disappear. Thus for Student noise of any positive degrees of freedom (ν>1/2), two modes survive weak smoothing exactly when both endpoint densities diverge. The response for ν≤1/2 is a kernel average without a probability normalization on the real line.

### Critical curves

Set a=(p+q)/2, δ=(p−q)/2. Use the previous notation with f replacing the symmetric weight. On the right use position w>0 and bias η=δ. On the reflected left use w>0 and η=−δ. Write l=(1−a)w+η. The derivative of (1−t²)f is 2(η−at)f in these oriented coordinates. The preceding integrations at X=0 give

    (ν+1)AC=wK+l,
    (A+4w²D/A)K=βM−D−4Dw l/A.                        (2)

These are again identities up to smooth multiples of X. The update is explicit because the new term in the second integration is 2ηX.

First suppose p<1. Put w₀=δ/(1−a) on the reflected side. On the right the paired difference f(w+s)−f(w−s) is positive for 0<s<1−w, then negative out to 1+w. Indeed f is increasing for positive t and f(t)>f(−t) there. On the reflected left the log ratio on the paired part is

    2(1−p) atanh(s/(1−w)) − 2(1−q) atanh(s/(1+w)).

The ratio of the two atanh terms increases strictly from (1+w)/(1−w) to infinity. This follows by cross multiplying their power series derivatives and pairing indices, since ratios of corresponding coefficients increase geometrically. Thus when l≥0 the difference is positive on the paired part and negative on the remaining tail. When l<0 there can be two changes, so the single-crossing argument alone is insufficient. A preliminary draft incorrectly excluded this region. The argument below accounts for it.

On either side with l≥0 a zero of X has X_D<0 by the same decreasing weight argument. At fixed w every such root is unique. These roots form smooth graphs D(w) over open subintervals. Every interior stationary point of a graph is a strict maximum. At X=K=0 equation (2) requires β>0, C>0, M_w<0 and (w l/A)_w>0. Thus K_w<0, giving X_ww<0 and D''<0 exactly as before. In particular at l=0 any zero has K>0 by the first identity.

On the right, for each fixed D the sign at w=0 is positive by reflection, and at 1 negative. At large D the sign at any fixed w is that of μ−w with μ=δ/a the source mean (unless equal). Thus the graph can only exist for w>μ. For w<μ a root crossing down with increasing D is impossible, and at μ openness excludes a root. Near μ from above, roots exist and tend to infinity because X(μ,D)>0 for each finite D. Starting at infinity, this branch cannot turn upward since all stationary points are strict maxima. To exclude disconnected components, observe that for each fixed interior w>0 there is positive X at sufficiently small D when ν≥1/2 by f'(w)>0. When ν<1/2 and β>0 the compact argument following (1) works on any [0,w₁] since X(0,D)>0, M/D diverges uniformly, and the last term of (2) is O(D). When β≤0 all zeros cross down in w by (2) directly. This proves right uniqueness. Reflection proves dominance.

On the reflected left the large-D sign is always negative. If p≥ν+1/2 compare to symmetric shape p. The ratio of reflected density to symmetric density is (1+t)^(q−p), decreasing. Multiplying the symmetric derivative integrand by this factor gives a strictly smaller result than multiplying by its value at w, since the integrand has sign t−w. The symmetric theorem therefore excludes a left mode.

For p<min(1,ν+1/2) and ν≥1/2, X is positive at small D at every fixed w>w₀ by the paired derivative argument. For ν<1/2 the unnormalized first moment NX converges as D decreases to zero to the finite paired integral

    J(w)=∫₀^∞ [f(w+s)−f(w−s)] s^(−2ν−1) ds

with the reflected density extended by zero. This limit follows by domination using cancellation at s=0. Near w=1 put ε=1−w and s=ε y. Dividing J by ε^(p−1−2ν) gives a limit of

    2^(q−1) ∫₀¹ [(1−y)^(p−1)−(1−y)^(2ν−p)] y^(−2ν−1) dy >0.

Indeed the negative half before substitution has factor (1+y)^(p−1) for y>0. Substitute y=x/(1−x) there. A common small cutoff changes by O(cutoff²), with vanishing cost because 2ν<1. For passage to the limit the paired difference is uniformly O(y) near zero, the endpoint y=1 is integrable, and for 2<y<1/ε the tail is bounded by a constant times y^(p−2−2ν). The remaining region s≥1 has bounded original mass and vanishes after division.

**The two-change region.** On the reflected left let w₀=δ/(1−a), so l=(1−a)(w−w₀). Assume p<min(1,ν+1/2), hence β>0. We prove every zero with 0<w<w₀ has K>0. Suppose first K<0 at a zero. Then C<0 by (2), hence X_D>0. Following the implicit graph through this point in the region K<0 gives D'=−K/X_D>0. The maximal such segment has two finite ends, each with K=0 and 0<w<w₀:

* D is bounded above by the uniform large-D negative sign on this closed position interval (the reflected mean is negative). A positive limiting D cannot reach w=0 or w=w₀ by the strict central sign and the l=0 result. At an interior limit with K≤0, C<0 ensures continuation.
* A zero-scale limit at the lower end is impossible. For ν<1/2 the compact M/D bound gives K>0 at small scales. For ν≥1/2 the local derivative is strictly negative throughout any compact interval [0,w₂] with w₂<w₀. The divergent negative short-distance contribution dominates uniformly there by the paired estimate used above.

At X=K=0 on this segment boundary differentiation of (2) at fixed D yields

    (A+4w²D/A) K_w = −(2D/A)[(β+3+4w(w+l)/A)l+2(1−a)w].

Thus K_w has the sign of L−2 with

    L=(w₀−w)(β+3+4w(w+l)/A)/w.

At the lower end L≤2 and at the upper end L≥2, since D'=0 there. But L decreases strictly with w at fixed D. Indeed set y=w/√(1+D), m=w₀/√(1+D). Then

    L=(β+3)(m/y−1)+4(m−y)y/(1−y²)−4(1−a)(m−y)²/(1−y²).

The derivative of the second term is at most 4m/(1+y)² by m≤1. The third contributes at most 8m/(1+y)² since (m−y)(1−my)≤m(1−y)². Their sum is smaller than 3m/y². Moreover L≤2 forces w+l>0. If w+l≤0, then w≤1/2, (w₀−w)/w≥1 and 4w(w+l)/A≥−4w(1−2w)/(1−w²)>−1. Once w+l>0 it stays positive to the right and increasing D also decreases L. This contradicts the endpoint inequalities.

Finally an isolated K=0 with l<0 would have C<0 and lie on a smooth graph with K≥0, hence K_w=0 and D'=D''=0 there. The differentiated identity then gives K_ww<0 by strict negativity of L_w at L=2. To justify this differentiation, the formula for K_w on the graph differs from its displayed value by smooth multiples of K and D' after substituting (2) and M_w. Both terms have zero derivative at the putative contact. This excludes even a tangency and proves the assertion.

**Joining the regions.** On w>w₀ there are no gaps in the positions admitting a scale root. For ν≥1/2 all these positions admit one by the positive local derivative at small D. For ν<1/2 the preceding endpoint limit guarantees existence near 1. On each compact [w₀,w₁] with w₁<1, equation (2) gives K>0 at every zero for sufficiently small D by uniform divergence of M/D. Hence if a position admits a root then every larger position below 1 does too. Take D so small that X is positive at the first position and all intervening zeros would cross upward.

The graph over w>w₀ tends to zero at 1 by the strict endpoint sign and boundedness of D. At its lower end it either tends to zero or extends to a positive root at w₀ with positive slope (K>0 and X_D<0). Indeed any positive subsequential limit forces continuation by the implicit function theorem. It has exactly one maximum since all interior stationary points are strict maxima. For each fixed D the region 0<w≤w₀ starts with X negative and admits only upward crossings, so it supplies exactly the missing upward crossing if the graph starts above D, including a crossing at w₀ for equality. All other crossings are determined by the two monotone pieces of the graph. This proves the stated count and merger.

### Remaining density shapes

If p≥1>q the source increases, excluding a left mode. For right uniqueness set y=(t−w)/(1−w), L=(1+w)/(1−w), h=D/(1−w)². The derivative sign is that of

    ∫_{−L}^1 y (1−y)^(q−1) (1+y/L)^(p−1) (h+y²)^(−ν−1) dy.

At a zero, increasing h makes the derivative negative by pairing ±y (positive short-distance differences and a negative tail, with the multiplying ratio increasing in |y|). Increasing L preserves negativity. The ratio of new to old (1+y/L)^(p−1) is decreasing in y, equals one at zero, and the new interval adds only negative mass. Both h and L increase with w. For q≥1 the log-concavity proof in the matched section applies to every ν. This completes the proof.

## Which changes preserve two peaks? [PROVED]

At fixed p>q with both modes possible, D_f decreases strictly as p grows at fixed q, and increases strictly as q grows at fixed p (while unequal). Indeed in reflected coordinates the source is multiplied by (1−t)^Δp or (1+t)^Δq. At a derivative zero the integral has sign factor t−w, so a strictly decreasing multiplier gives a strictly negative value and an increasing multiplier a positive one. Thus if the more adverse source is at its merger, the favorable source has a positive weak-side derivative somewhere and must still be split. This also shows the merger moves strictly earlier with increasing skew at fixed average shape.

A stronger comparison for exponent is

    D_f(ν₂)/(1+ν₂) > D_f(ν₁)/(1+ν₁),    ν₂>ν₁,

provided the smaller exponent admits a split. The same holds with D₀ for equal shapes. To compare, keep L=D/(1+ν) fixed. At a weak fold, l>0 in reflected coordinates, so the paired sign is positive out to distance 1−w_f and negative thereafter. The ratio of derivative weights

    (1+s²/[(1+ν₂)L])^(−1−ν₂) / (1+s²/[(1+ν₁)L])^(−1−ν₁)

strictly decreases with s>0 by logarithmic differentiation. At the old fold the new derivative is positive. For the symmetric case take w tending to zero along the critical graph of the old exponent. Strictness survives because the excess obtained by subtracting the weight ratio at 1−w is positive of order at least w on any fixed interior distance interval. The paired difference divided by w converges there to 2f'(s)>0 and the ratio difference stays positive. Dividing by w and passing to the limit gives strictly positive new central curvature at the old normalized scale.

The normalized thresholds remain bounded (K=0 implies L≤8 since |s|≤2) and tend to the critical value for Gaussian broadening with variance L/2. In fact for fixed L the derivative weights above converge uniformly on bounded distances to exp(−s²/L). At any L below the limiting threshold, a finite exponent is still split, hence replacement by the Gaussian ratio gives a positive weak-side derivative somewhere by the same strict comparison. Above the limit none can be positive by convergence, including at equality by continuity in L. These statements use as Gaussian splitting indicator the existence of a positive derivative on the reflected weak half. There cannot be additional strict peaks there or on the dominant side because any finite pattern of strict alternating derivative signs would transfer back to a large finite exponent. Analyticity excludes a flat interval. Thus the limiting threshold counts modes as well.

## Application | Resolving a weak spectral peak under Lorentzian broadening

Suppose resonance frequencies scaled to [−1,1] have beta shapes p=3/4, q=1/4 and every line has the same Lorentzian half-width h in these units. Add intensities incoherently. The observed spectrum is hR/π for the normalized source at ν=1, D=h². In physical frequency units multiply h by half the support width. Two local peaks become one at

    0.104941125878810227794024469040 < h_f < 0.104941125878810227794024469041.

This is a statement about the number of peaks of the continuous profile. Experimental sampling and noise are separate. The normalized position w_f is in [−0.730805658448120624811750525943,−0.730805658448120624811750525942].

### First calculation [CERTIFIED ENCLOSURE]

For p+q=1 the normalized Stieltjes transform is

    G(z)=E[1/(z−t)]=(z+1)^(−q)(z−1)^(−p),
    −G'(z)=(z+p−q)/[(z+1)^(1+q)(z−1)^(1+p)].

Indeed expand about z+1 using E[((t+1)/2)^j]=(p)_j/j!, sum the binomial series and continue into the upper half-plane. Use principal powers there. At z=w+ih the intensity is −Im G/π. At the fold −G' is real and nonzero, and its logarithmic derivative is real, hence

    1/[(w+p−q)²+D]=(1+q)/[(w+1)²+D]+(1+p)/[(w−1)²+D].

Solving this quadratic for D on the positive branch and then zeroing Im(−G') suffices by the unique-fold proof. Run python3 -B cauchy.py (cauchy.log, 280 trits). The coarse 0.02 grid failed to bracket the sign near the edge of the quadratic chart. A finer search gave [−0.731,−0.730]. The script verifies D>0 across this bracket, bisects 128 times and checks opposite signs. Two successive principal square roots give fourth roots. Computing both components independently as √((|z|±Re z)/2) initially gave a negative lower bound inside a square root on the whole bracket. Computing the larger component directly and recovering the smaller from twice their product equal to Im z fixed it. The resulting D_f lies in [0.011012639900712293704729808592,0.011012639900712293704729808593].

### Second calculation, directly from the beta moments [PROVED method, CERTIFIED ENCLOSURE tests]

This check works for arbitrary shapes and 0<ν≤1. In reflected coordinates w≥0 put H=1+w, S=(t−w)/H, Y=1−S², r=H²/(D+H²), g=(η−aw)/H and c=2w/H. Use normalized beta expectations A_j=E[Y^j], C_j=E[S Y^j]. Then the sign of R_w is the sign of

    Σ_{j≥0} (ν+1)_j r^j C_j/j!.

All terms after j=N−1 together have absolute value at most (N+1)r^N/[1−r(ν+N+1)/(N+1)] when that denominator is positive, by |C_j|≤1 and the decreasing ratio of the majorant coefficients. Initialize A₀=1 and A_{−1}+C_{−1}=0 as an unused placeholder. Exact updates are

    (a+j) C_j=(g−jc)A_j+jc(A_{j−1}+C_{j−1}),
    (2a+1+2j)(A_j−A_{j+1})=(1−c−2g) A_j+(2g−c+2a+2j−2jc) C_j.

These follow by integrating the derivatives of (1−t²)f times Y^j and S Y^j respectively, using (1−t²)/H²=Y−c(1+S) and eliminating the preceding sum by the first relation. No evaluation of a beta function is needed.

Run python3 -B moments.py for serial exact integer updates and python3 -B blocks.py for triangular matrix products (moments.log, blocks.log). The latter carries the coefficient-weighted A_j and A_{j−1}+C_{j−1} together with the partial sum. Each 64-step block is multiplied in exact integers with a common denominator. Divide once per block, then use samcalc balanced_product on the resulting ball matrices. The two methods gave identical displayed enclosures at five positions for D=0.011, N=8000, 120 trits. In particular the reflected signs at 0.700, 0.731 and 0.760 were −,+,−, resolving both weak-side turning points.

At reflected w=0.7308056584481206248117505259425 and D=0.0110126399007122937047298085925 ± 10^−30, 27,000 terms at 240 trits gave the signed series multiplied by 10^30 in [393.3273303703,393.3273317685] for the smaller D and [−323.1612372738,−323.1612358756] for the larger. This tests the transform prediction without reusing its algebra.

A separate change-of-exponent test (python3 -B probe.py, probe.log, 90,000 terms, 240 trits) held D=0.001 and the same source fixed. At reflected position 0.9 the signed series was in [−2.199663,−2.189856] for ν=1/4, [−2.275433,−2.265526] for ν=1/2, and [81.945215,81.955329] for ν=1. The first exponent is exactly at the analytic exclusion boundary p=ν+1/2. The middle sign alone does not count all modes.

## Going below the arithmetic grid | A three-moment evolution [PROVED]

The direct series can require many terms for narrow lines. The following evolution takes logarithmically many scale steps with a separately bounded remainder on each one. Use unnormalized moments N, J=NX, T=NM as in the independent-exponent proof. A constant common multiplier is harmless. Write U=(ν+1)NC and P=NK. Keeping the J terms in the two integrations gives

    A U−wP=lN+(ν+1−a)J,
    A P+4wD U=βT−DN+2[η+(2ν+1−a)w]J.

The determinant A²+4w²D=[D+(1+w)²][D+(1−w)²] is positive. Differentiating the weights with respect to D gives a closed system

    2D N_D=P−(2ν+1)N,    J_D=−U,    2T_D=−P−N.

For example in the matched case ν=a, integrating the derivative of (1−t²)f(t)[D+(t−w)²]^(−a) also gives

    a A X=(η−aw)D+(η+aw)M.

Thus at w=−η/a, X=−2wD/A is rational for rational w,D regardless of the response value. The simple fractions at w=1/2 in transport.log first suggested this cancellation.

**Reproducible step rule.** Run python3 -B transport.py. For 0<ν≤1 start at D=16 with common factor 16^(ν+1) and normalized density. Expand (1+s²/16)^(−ν−1) in raw moments of s=t−w. The beta derivative identity gives

    (2a+i) E s^(i+1)=i(1−w²) E s^(i−1)+2[η−(a+i)w] E s^i

under the original normalized density. Since |s|≤2, the tail from j=n for any of the three initial components is at most 8(n+2)4^(−n). At current D=d, Taylor expand at x=0 with D=d(1−x), taking 0≤x≤1/2. Solve the algebraic pair coefficient by coefficient, then

    2(j+1)N_{j+1}=(2ν+1+2j)N_j−P_j,
    (j+1)J_{j+1}=d U_j,     2(j+1)T_{j+1}=d(P_j+N_j).

Every coefficient has the original integral form times (ν+1)_j/j! [d/(d+s²)]^j, bounded in absolute value by 4(j+1)N₀. Thus add ±8(n+2)2^(−n)N₀ to each result. At reflected shapes 1/4,3/4 and ν=1/2, w=0.9, the sign switches from negative at D=0.001 to positive at 0.0001 (transport.log, n=144, 180 trits). The latter certifies a second peak by the endpoint signs.

**Center optimization.** At w=η=0, J=U=0. Carry Z=DN in place of N, so P=(βT−Z)/(1+D). During a Taylor step use dN_j, recovering Z at its end by multiplying by 1−x. Both dN and T have nonnegative coefficients, so their respective one-sided tail budgets are 2(n+2)2^(−n) times their own initial value. The starting expansion uses |s|≤1, hence a symmetric 2(n+2)16^(−n) budget. Run python3 -B central.py at 240 trits with n=146. After 1448 steps per endpoint, the script checks opposite strict signs of βT−Z at (0.275235236294837255911048 ± 10^−22) times 10^−434 for a=999/1000, ν=1/2. The rounded display in central.log reaches zero on one side of each interval. The assertions use the unrounded integer endpoints. This independently checks extreme.py using rational scale inputs far smaller than one grid unit.

## A certified fold finder and 271-point test [CERTIFIED ENCLOSURE]

The following makes the general result usable without matching, explicit transforms or quadrature rules. It encloses the reflected fold coordinates for p>q, p<min(1,ν+1/2), 0<ν≤1.

**Certificate.** At a candidate center evaluate (X,M) by the three-moment evolution. For every point in the square of radius r in both w and D, B=D+(t−w)² changes by relative amount at most e=6r/D_center provided r<1 and positions stay in [0,1]. Require e<1/4. Since the power is at most two, the normalized density ratio differs from one by at most [(1+e)/(1−e)]²−1≤16e. Thus X varies by at most r+16e√M by Cauchy–Schwarz and M by at most 5r+16eM, using the center M. Coarser bounds replace √M and M by 2 and 4. Substitute these boxes into the moment identities to enclose the Jacobian of F=(X,K). In particular with U and P normalized by N in this paragraph, K=P, and T=[K−(2ν+1)]/(2D),

    X_w=K−2UX,   X_D=−U−TX,    M_w=2νX−2U(M+D),    M_D=−(K+1)/2−TM.

The other row differentiates K=(A W−4wD V)/(A²+4w²D), V=l+(ν+1−a)X, W=βM−D+2[η+(2ν+1−a)w]X. Use inverse center Jacobian H. Verify sup norm |H F(center)|<r/2 and maximum absolute row sum of I−H F' below 1/2 throughout. Thus x↦x−HF(x) maps the closed square strictly inside itself and contracts. No accuracy assumption on the preliminary Newton steps enters the conclusion. Every logged done line gives exact rational center coordinates followed by an integer upper bound on the contraction norm in units of 3^(−k). The trailing decimal fields give center previews. Use the specified radius for the certificate.

**Evidence.** Run python3 -B foldbox.py for the Lorentzian case. The 240-trit certificate of radius 10^−21 agrees with the separate fourth-root result. For the main runs use these arguments after python3 -B scan.py:

    1/2 1/4 1/2 1/10 1
    5/8 1/2 2/5 1/8 13
    3/4 1/4 73/100 11/1000 26

See scan50.log, scan62.log, scan75.log respectively. Each descends in steps of 0.01 from ν=1 and preserves the first inconclusive certificate (ν=0.01, 0.13, 0.28 respectively) after 99, 87 and 72 successes. These initial solves use radius 10^−24 and the coarse derivative bounds. A tighter calculation uses the actual second moment bounds above, 400 trits, radius 10^−40 and fast.py, which stores the initial recurrence as E[(s/4)^j] to bound intermediate growth. For each corresponding scan log take the last successful w,D as W,D, and run python3 -B refine_scan.py with arguments

    1/2 1/4 W D 2/100 .02 .015 .01 .007 .005 .0035 .0025
    5/8 1/2 W D 14/100 .135 .132 .13
    3/4 1/4 W D 29/100 .28 .27 .265 .26

See refine50.log, refine62.log, refine75.log. This resolves all three stalled positions. The first refined point for shapes 1/2,1/4 overlaps the coarse run. Run python3 -B ledger.py for the interval comparison (ledger.log). Across 105, 90 and 76 distinct points, D_f and D_f/(ν+1) increased strictly with ν as predicted. In all three grids w_f decreased strictly with ν. The general monotonicity of this position is an open question. At ν=0.5 the three squared critical scales are 0.031905179710701685350…, 0.020456970310388619151…, and 0.000306484706609244332… respectively. Thus the negative signed samples for the third source at D=0.001 in probe.log indeed lie above its fold.

## Locating the critical floor | Exact polynomial thresholds and an exponentially small splitting [PROVED]

At w=0 use z=1/(1+D), and normalize by the beta mass. Expanding R_ww/(2ν) in powers of z after factoring out (1+D)^(−ν−1) gives

    −F(ν+1,a−1; a+1/2; z),

where F is the Gauss hypergeometric function. Indeed the moments of (1−t²)^j are μ_j=(a)_j/(a+1/2)_j in rising factorial notation. At j≥1 the two differentiated terms give (ν+1)_j μ_j/j! times [j/(a+j−1)−1]. This gives a purely positive series after the initial −1 for a<1. The Euler transformation ([DLMF 15.8.1](https://dlmf.nist.gov/15.8.E1)) leaves the sign equal to that of

    −F(a−ν−1/2,3/2; a+1/2; z).

Hence for ν=a+n−1/2 with integer n≥1 the threshold comes from the unique root in (0,1) of a degree n polynomial when 0<a<1. At n=1, D₀=2(1−a)/(2a+1). In particular an arcsine distribution broadened by a Lorentzian has its peaks merge at squared half-width 1/2 on [−1,1].

### Back to rotation, near the uniform density limit

For ν=1/2 write ε=1−a. This kernel is the original travel-time law with a changed spatial weight. A uniform angular coordinate may realize the beta distribution by using its quantile for t, or one may average transit responses over the specified density. Define ψ as the logarithmic derivative of gamma and

    h=−1/ε−2+2 log 2+ψ(1)−ψ(1−ε),   E=exp(h).

As ε decreases to zero the exact critical squared scale satisfies

    D₀/E = 1 − (1/2+2ε)E + (7+45ε+77ε²)E²/16 + O(E³).

In particular D₀ is asymptotic to 4 exp(−2−1/ε). Even after absorbing all ordinary powers into E there are distinct exponentially small corrections.

**Derivation.** Set x=1−z=D/(1+D)=E exp(−y). The first F above has parameters 3/2,−ε and their sum. The zero-balanced continuation ([DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10), m=0) after division by its nonzero constant gives the root equation

    S=y + Σ_{j≥1} c_j x^j(y+J_j)=0,
    c_j=(3/2)_j(−ε)_j/(j!)²,
    J_j=Σ_{i=0}^{j−1} [2/(i+1)−1/(i+3/2)−1/(i−ε)].

Here h=2ψ(1)−ψ(3/2)−ψ(−ε) by the recurrence and duplication formulas. For 0<ε≤1/20, |c_j|≤3ε/2 for j≥1 by the ratio and |J_j|≤1/ε+5j. Thus the tail from j=3 is bounded by 40x³ for 0≤y≤1 and 0<x≤1/10, by geometric summation. The tail from j=2 similarly costs at most 40x². The products c_j J_j are regular at ε=0, and the series is locally analytic there with E treated independently (the product ratios give at most polynomial growth uniformly on a small complex neighborhood). At E=0 the derivative in y is one, so the implicit expansion is uniform. Matching powers gives y=A E+B E²+O(E³),

    A=3/2+2ε,
    B=−A²+(3/2)ε A+(15/16)ε(1−ε)(1/ε+4/3+3/5−1/(1−ε)).

Substitution into D=x/(1−x) gives the displayed result.

### A cancellation spanning over 1,300 decimal places [CERTIFIED ENCLOSURE]

Run python3 -B extreme.py (extreme.log). For a=999/1000 the critical D₀ lies strictly between 0.275235236294837255911048621011 and 0.275235236294837255911048621012 times 10^−434. The normalized remainder (D₀/E−1+0.502E)/E² lies in [0.44031731249999999999,0.44031731250000000001]. Thus the cubic term in D₀, of order 10^−1304, is resolved in a threshold near 10^−435. Separate ε=1/20 and 1/100 checks also enclose the predicted corrections within the logged intervals.

For each input, bracket y/E by A+E(B±100E) and test both signs of S/E including the 40x² bound after division, since x/E≤1. The code uses exact Bernoulli numbers, shifts ψ arguments by N, uses native_log with the asymptotic terms through index m−1 and widens each by the first omitted magnitude on the positive axis ([DLMF §5.11(ii)](https://dlmf.nist.gov/5.11.ii)). The tuples (1/ε, trits, m, N) are (20,260,24,48), (100,500,60,120), (1000,3200,260,700). All operations are integer, Fraction or native balls.

**What failed.** extreme_first.py and extreme_first.log enclosed the first correction but lost the next through independent occurrences of E in D/E. In extreme_second.py the unnormalized cubic sign check still failed at 3200 trits for ε=1/1000 (extreme_second.log). Keeping t=y/E as the independent variable, canceling E symbolically before sign testing, and evaluating (D/E−1)/E as [exp(−y)−1+x]/[E(1−x)] resolved the third term at the same scale. This separates arithmetic dependency from a missing analytic remainder bound.

## A universal crossover law [PROVED]

Two exponents approach the boundary of peak splitting together. Write a=1−ε, ν=1/2+δ with ε>0 and δ>−ε. As (ε,δ) approaches (0,0) by **any** such path,

    D₀ ~ (4/e²) exp[−log(1+δ/ε)/δ],

where the exponent is −1/ε at δ=0 and e here is Euler's number. This ratio asymptotic includes paths arbitrarily close to the no-splitting boundary. It explains why even an extremely small change in kernel exponent can move the transition by many orders of magnitude.

**Proof and finite error bound.** Let Y=T/Z, τ=−log D and β=2(δ+ε). The center equations give

    2 dY/dτ = 1−2δY − D(1+Y)(1−βY)/(1+D).

Start at D=d with βY(d)<1 and follow to the unique transition βY=1. Set Φ(Y)=−log(1−2δY)/δ, with continuous value 2Y. Along the whole segment

    0 ≤ 1−dΦ/dτ = [D/(1+D)](1+Y)(1−βY)/(1−2δY) ≤ D(1+Y).

With r=max(−δ,0)<1, Y'≤1/2+rY. Integrating against exp(−τ) or using the explicit linear comparison solution gives

    log D₀ + Φ(1/β) = log d + Φ(Y(d)) − error,
    0 ≤ error ≤ d [1+(Y(d)+1/2)/(1−r)].

For fixed d>0, Y(d) varies continuously to its uniform-source value √(1+d) asinh(1/√d)−1 by elementary integration. Thus the starting condition holds eventually. Sending d to zero makes the error bound vanish and log d+2Y(d) tend to log 4−2. Since Φ(1/β)=log(1+δ/ε)/δ this proves the law.

**Finite tests [CERTIFIED ENCLOSURE].** Run python3 -B crossover.py (crossover.log, 320 trits, 182 coefficients, d=2^−120). At ε=10^−50 and δ/ε=−1/2,0,1,9 the common offset log D₀+Φ(1/β) lies in [−0.6137056388801093811655357570837,−0.6137056388801093811655357570836] in all four tests. The log records separate 24-place mantissa enclosures and exact integer decimal exponents. For example the first two exponents are −60205999132796239042747778944898605353637976292422 and −43429448190325182765112891891660508229439700580367. Only 124 halvings precede the bounded phase step. A fifth case, ε=1/1000, δ=0, independently returns mantissa [2.752352362948372559110486,2.752352362948372559110487] at exponent −435.

### Independent engine cross-check

For ε=10^−50, δ/ε=−1/2, write n=60205999132796239042747778944898605353637976292422. The leading log mantissa is log 4−2−2·10^50 log 2+n log 10. Duck GEN5_LOG_EXPRESSION (THREE_EDGE_LOG, COMPLETED) retained the exact expression and GEN5_LOG_EVALUATE (THREE_EDGE_EVAL, COMPLETED) returned rational endpoints at 512 bits. Both were ordinary tasks, with no control_outcome field. Their full local copies are THREE_EDGE_LOG.json and THREE_EDGE_EVAL.json. The display command clipped the longer JSON, so the comparison reads the actual return. Run python3 -B auxcheck.py. The 420-trit samcalc and independent intervals overlap and give identical 90-place outward decimal bounds (auxcheck.log). This checks the logarithmic cancellation. The finite parameter error is handled separately by the phase bound in crossover.py.

## How a tiny imbalance moves the merger [PROVED]

Fix a symmetric shape a<min(1,ν+1/2) and let the shapes become a±δ, δ>0 small. Use reflected w>0 on the weak side. Denote the symmetric critical D by d. Define

    A=(1−a)/(1+d),   C=A d(β+5)/[3(1+d)],
    H=E[t log((1+t)/(1−t))] >0

where this expectation uses the normalized center weight proportional to (1−t²)^(a−1)(d+t²)^(−ν−1). Then with τ=(Hδ/(2C))^(1/3),

    w_f=τ+O(τ³),     D_f=d−3C τ²/A+O(τ⁴).

In particular a small imbalance reduces the squared merger width at order δ^(2/3). The strong mode at this width is at distance 2τ+O(τ³) from the center.

To derive this, set w=τz, D=d−τ²v and δ=2Cτ³/H. Taylor expansion of X from (1) and differentiation in bias gives

    X/τ³ = −2C+Avz−Cz³+O(τ²).

The cubic coefficient follows from the center calculation after (1), using βM=d. Reflection makes the series even after division. Its double root at z=1,v=3C/A solves both the scaled equation and its z derivative with nonsingular Jacobian. The simple root at −2 gives the strong mode. The implicit function theorem and the global count identify these solutions.

**A second coefficient for every matched shape.** For ν=a the matched identity for X yields H=2d/[a(1+d)], so τ³=(1+d)δ/[2a(1−a)]. More precisely

    D_f=d−6d τ²/(1+d)+d(13+19d) τ⁴/(1+d)³+O(τ⁶).

To see the coefficient, write λ=a(1−a), r=w_f. The matched contact equation is 2λr³=δ(1+D_f+r²−2δr). The even dependence of P on bias and its differential equation give P=−λ(u−U_a)+O((u−U_a)³+δ²) near the symmetric zero. Substituting into Q=0, with c=√D_f, gives

    1−D_f−2U_a√D_f = 3r²−4r⁴/(1+D_f)+O(r⁶).

Thus D_f=d−6d r²/(1+d)+d(17−d)r⁴/(1+d)³+O(r⁶). Substituting r²=τ²+[2(1−5d)/(3(1+d)²)]τ⁴+O(τ⁶) from the contact equation finishes the derivation.

**Finite test [CERTIFIED ENCLOSURE].** Run python3 -B cusp.py (cusp.log, 680 trits, 3700 series terms). The test first certifies symmetric U_a by strict signs around a numerical candidate. For a=1/2, δ=10^−120 the observed scaled fourth term lies in [2.017309878482224744,2.017309878482224745] to the printed resolution of the two bracketing evaluations. For a=1/4, δ=10^−60 it lies in [3.253790499291501410,3.253790499291501411]. The script evaluates Q on the exact contact curve with D within τ⁶ of each fourth-order prediction ±100τ⁶. The signs are opposite. Both points have r>0, D>0 and lie on the increasing part of that curve since 6λr²/δ−2r+2δ>0 there. This brackets D_f within 101τ⁶ of the predicted expansion. The initial computation of r³/δ in cusp_first.py lost the sign (cusp_first.log). Taking r/δ^(1/3) as the independent variable cured the cancellation at unchanged precision.

## The weak peak escapes to an endpoint [PROVED]

A second singular limit appears in asymmetric sources. Fix 1/2≤p<1 and 0<q<p. Let σ=2ν+1−2p decrease to zero from above. The weak-side merger approaches the edge with one power and the critical squared smoothing width collapses with a different power:

    1−w_f ~ k⋆ σ^(1/p),
    D_f ~ t⋆ σ^[(2−p)/(p(1−p))].

Here w_f is reflected, so the actual weak peak lies near −1. Define positive constants

    I=∫₀¹ [−log(1−y)](1−y)^(p−1)y^(−2p) dy,
    B=2^(−p) (p−q)/p Beta(1−p,q),
    C=Beta(1/2,p),
    k⋆=[2(1−p)I/((2−p)B)]^(1/p),
    t⋆=[(2/C) k⋆^(2−2p)(I−B k⋆^p)]^(1/(1−p)).

This law predicts the merger without solving for a nearly invisible maximum.

### Endpoint derivation

Use x=1−t on the reflected side, h=1−w and source x^(p−1)(1−x/2)^(q−1) on (0,2). Divide the derivative by positive constants to form the integral of

    (h−x)[(h−x)²+D]^(−ν−1)

against this source. Set h=k σ^(1/p), D=t σ^[(2−p)/(p(1−p))], with k,t in any compact positive ranges. The derivative integral tends uniformly to

    I k^(−p) − B − (C/2) k^(p−2) t^(1−p).             (3)

Three contributions give this formula.

1. Subtract the pure power x^(p−1) extended to x>0. The difference g(x) is O(x^p) with derivative O(x^(p−1)) near zero. Its limiting contribution is −∫₀^∞ x^(−2p) g(x) dx=−B. To evaluate, scale x=2u. The subtracted beta integral ∫₀¹ u^(−p−1)[(1−u)^(q−1)−1]du−1/p is Beta(−p,q) by continuation of the convergent subtraction, or beta recurrence, giving the stated value. To justify the limit, pair |x−h|<h/2 using the derivative bound, costing O(h^(p−2ν)); the rest below 2h costs the same. Above 2h the integrable bound follows from x^(−2ν−1)|g(x)| with ν confined close enough to p−1/2.
2. For the pure power at D=0 use paired integration about h. Its contribution equals h^(−p−σ) times

       ∫₀¹ [(1−y)^(p−1)−(1−y)^(p−1+σ)] y^(−2p−σ) dy.

   The earlier endpoint substitution gives this identity. Dividing the integral by σ and taking the limit gives I by domination at both ends. Since σ log σ tends to zero, this yields the first term of (3).
3. The loss on smoothing this pure power is h^(−p−σ) times the integral over y>0 of

       [(1−y)_+^(p−1)−(1+y)^(p−1)] [y^(−2ν−1)−y(y²+z²)^(−ν−1)],  z=√D/h,

   where the first term in the difference is zero for y≥1. The first bracket is 2(1−p)y+O(y³) near zero. Rescale y=zv there. After division by z^(1−2ν) the limit is (1−p) times

       ∫_R [|v|^(−2ν₀)−v²(1+v²)^(−ν₀−1)]dv = C/(1−2ν₀),   ν₀=p−1/2.

   For the equality integrate the difference by varying the added squared scale from 0 to 1, using the beta integral at each scale. For domination use a multiple of v^(−2ν) near zero and v^(−2ν−2) at infinity. The part y≥1/2 costs O(z²), including the integrable singularity at one. Thus the coefficient is C/2, and h^(−p−σ) z^(1−2ν) tends to k^(p−2)t^(1−p). This proves (3).

For fixed k near k⋆, the limit has a unique positive zero in t. By uniform convergence and sign separation, the rescaled root graphs converge uniformly there to [(2/C) k^(2−2p)(I−Bk^p)]^(1/(1−p)). Elementary differentiation gives its strict interior maximum at k⋆. On any small closed neighborhood the finite-scale maximum must therefore occur in the interior for small σ. The unique-fold theorem identifies it as the global merger. Shrinking the neighborhood proves both equivalents without assuming in advance how quickly the peaks approach the edge.

**An elliptic return.** At p=1/2, q=1/4 one has I=π²/2 by expanding 1/(1−y) after reflection in the integral and summing inverse odd squares. Also C=π and B=K(1/2) by the beta integral for the lemniscatic period (equivalently substitute x⁴ into ∫₀¹ dx/√(1−x⁴), then x=sin θ and reflect θ). Therefore

    k⋆=π⁴/[9K(1/2)²]=3.14849158221815207881…,
    t⋆=π² (k⋆)²/9=10.87082010662833066872….

Run python3 -B edge_constants.py (edge_constants.log, 280 trits) for the enclosures.

### Why the endpoint estimates converge slowly [PROVED]

For p=1/2, q=1/4, let k=k⋆, t=t⋆ from the endpoint law. Two independent small parameters collapse to the single σ=2ν. The logarithms of the normalized merger coordinates satisfy

    log[(1−w_f)/(k σ²)] = −4σ log σ + b σ + o(σ),
    log[D_f/(t σ⁶)]     = −6σ log σ + c σ + o(σ),
    b=−6−π−2 log k,    c=3b+8+π−2 log 2+log t.

Here is the derivation, including the cancellation that makes the linear coefficients accessible. Use the same unnormalized edge source and let h=1−w_f, z=√D_f/h. The leading theorem gives h of order σ² and z of order σ. Define

    L(σ)=2^(1/2−σ) Beta(1/2−σ,q),  C(σ)=Beta(1/2,(1+σ)/2),
    I(σ)=Γ(−σ)Γ(1/2+σ)[cos(πσ)−1]/Γ(1/2),    β=1/4+σ.

The pure-power integral at zero smoothing in item 2 is h^(−1/2−σ) I(σ), by subtracting the two beta integrals with the same cutoff, then gamma reflection. At the merger the moment condition (2) and vanishing derivative give, respectively,

    C(σ) h^(−3/2) D_f^((1−σ)/2) = β L(σ)+o(σ),
    h^(−1/2−σ) I(σ) = β L(σ)/(1+2σ)
                          + C(σ) h^(−3/2) D_f^((1−σ)/2)/[2(1−σ)] + o(σ).

The following estimates justify retaining all terms through linear order.

* For the second raw weighted moment T, replacing the shifted, smoothed integrand by x^(−σ) gives L(σ)+o(σ). The unsmoothed shift costs O(σ h^(1/2−σ)) by rescaling x=hy below 2h (integrable logarithms at zero and one) and bounding the remaining difference by a constant times σh x^(−σ−1). The smoothing costs O(h^(−1/2)D_f^((1−σ)/2)) by scaling about h on |x−h|<h/2, with outer cost O(D_f h^(−3/2−σ)). Both are o(σ).
* N equals h^(−1/2) D_f^(-(1+σ)/2)[C(σ)+o(σ)]. For the pure power rescale x=hy and subtract the constant local density on the whole line. The remaining integral against [(1−y)²+z²]^(−1−σ/2) is o(1). After pairing about one the density difference is O((y−1)²), allowing domination. Its limit is zero since at σ=0 the normalized Cauchy convolution of the positive-half-line inverse square root at 1 is Re(1+iz)^(−1/2)=1+O(z²). This formula follows by partial fractions and ∫₀^∞ x^(−1/2)/(x+a) dx=π/√a. Restoring the source multiplier adds relative O(h) locally and O(h z^(1+σ)) on the outer region by its O(x) difference near zero and integrability elsewhere. Since 4w l/A=(1+O(h))/h here, (2) yields the first relation.
* For the residual g in item 1 the limiting subtraction at σ positive is −2^(−1/2−σ) Beta(−1/2−σ,q)=−βL(σ)/(1+2σ). The error is o(σ). Indeed subtract g(x)=a₁√x+O(x^(3/2)) near zero with a smooth cutoff. The remainder shifts by O(h) by integrating its derivative against the paired kernel locally and using the kernel derivative outside 2h. For the √x term divide the shift error by h^(1/2−σ) and rescale x=hy. Its limit is the principal value integral of y^(−1/2)/(1−y) on the positive axis, zero by inversion. Pairing around one bounds the singular part uniformly by a multiple of |y−1|^(−σ), and the subtracted tail is O(y^(−3/2)) uniformly.
* In the pure-power smoothing loss of item 3, after removing the linear term in the paired bracket on the whole positive axis, the remainder is o(z²) before multiplying by h^(−1/2−σ). Indeed dividing by z² gives an integrable majorant by the O(y³) difference at zero and linear growth at infinity. Its limit vanishes since the exact σ=0 paired integral is the real part of −π/√(−1−iz), an odd expansion in z for z>0 starting at −πz/2. The linear term of the loss at σ positive is C(σ) z^(1−σ)/[2(1−σ)]. This proves the second relation.

Finally I(σ)=(π²/2)σ[1−2σ log 2+O(σ²)], L'(0)/L(0)=π/2−2 log 2 and C'(0)/C(0)=−log 2 by gamma reflection and duplication. Taking logs of the two relations gives b and c. The log factors explain why a direct extrapolation linear in σ misses the observed drift.

**Correction recorded.** The first manual evaluation of the p=1/2,q=1/4 endpoint constants in first_constants.py lost a factor two inside the square defining k⋆. The next in second_constants.py restored it but still omitted the square on k⋆ in t⋆. The grid trend exposed the mismatch. The formulas in edge_constants.py now substitute directly into the general result. The original two logs are superseded.

### Fresh endpoint predictions [CERTIFIED ENCLOSURE]

Run python3 -B micro.py j for j=4,6,8 then python3 -B nextedge.py (micro4.log, micro6.log, micro8.log, nextedge.log). These use the tighter contraction method for p=1/2, q=1/4, ν=10^(−j) with radius 10^(−14j−14), starting from rounded leading-law estimates. Write n=14j+14. The precision is 8n+140 trits and the final series length is 5n+95. Including these radii, the estimates [log((1−w_f)/(k⋆ σ²))]/σ+4 log σ are −11.441573398958…, −11.435574644877…, −11.435441691545… to within 10^−12 of each printed value, approaching −11.435439604306… . The analogous estimates for c are −22.180445470702…, −22.165259288654…, −22.164943242379…, approaching −22.164938375369… . The numbers after subtracting b,c and dividing once more by σ in nextedge.log suggest a further logarithmic term. These three folds are additional to the 271 in ledger.log.

## All orders near the escaping peak [PROVED]

The next residuals in nextedge.log led to a simpler coordinate system. In the whole endpoint regime 1/2≤p<1, 0<q<p put

    α=p+σ,  γ=2−2p−σ,  H=σ^(1/α),  Z=σ^(2/γ).

**Convergent form.** There are real analytic functions K,T of three independent arguments at (0,0,0) such that for all sufficiently small positive σ

    1−w_f=H K(σ,H,Z),       D_f=H² Z T(σ,H,Z),

with K(0)=k⋆, T(0)=t⋆. Thus these two running powers account for the logarithms, including those beyond the first correction. Taylor series in three variables suffice. The following coefficient construction gives an independent derivation.

### Splitting the derivative into three analytic pieces

Use the endpoint integral before (3), with z=√D/h and m=2ν=2p−1+σ. Its exact form locally for h,z>0 is

    h^(−α) [σ A(h,z²,σ) + z^γ B(h,z²,σ)] + G(h,z²,σ),

where all three functions inside this expression are analytic at zero. To derive it set x=hy locally, with the power series (1−x/2)^(q−1)=Σ d_j x^j. The pure y^(p+j−1) terms yield an ordinary series in z² and a second series multiplied by z^γ. For clarity the ordinary coefficient of h^j z^(2l) before extracting σ is

    d_j (−1)^l (1+ν)_l/l! times
    Γ(−M) Γ(r) Γ(1+M−r) [sin π(r−M)−sin πr]/π,
    r=p+j,   M=m+2l.

This is the finite part of the signed power integral at z=0. Indeed the pieces below and above one give Beta(r,−M)−Beta(1+M−r,−M) by inversion, first on the common convergence domain 0<r<1+M, −1<M<0, then by continuation. At σ=0 the sine difference vanishes for all j,l. If p=1/2 the sine difference has a double zero, canceling the simple gamma pole and leaving a zero. This explains the factor σ for the *entire* ordinary part.

Here are details ensuring that finite parts give convergent local series. Split the original x integral at x=4h and 1. On x≤4h substitute y=x/h and expand the source there. Outside |1−y|<1/2 expand the kernel in z². Inside that interval pair about one and expand the odd difference of y^(r−1) in powers of the distance u. The elementary integrals needed are

    ∫₀^{1/2} u^(2i+2) (u²+z²)^(−1−ν) du.

Their singular piece is z^(2i+γ) Beta(i+3/2,ν−i−1/2)/2, obtained by scaling and extending to infinity. The remaining part is the ordinary Taylor expansion integrated termwise with power primitives at the upper endpoint (first by subtraction for Re ν>i+1/2, then continuation). Denominators 2i+1−m−2l are uniformly separated from zero near the given m<1. Odd Taylor coefficients of the source on |u|≤1/2 are bounded using the circle |u|=3/4, with growth at most exponential in j. The singular beta factors have at most polynomial growth in i by their consecutive ratio. Hence both local series converge normally on a sufficiently small complex polydisk.

For x≥4h expand the kernel as −x^(−1−m) times the analytic series of (1−v)[(1−v)²+z²v²]^(−1−ν) at v=h/x. On [4h,1] expand the source too and integrate each x power. Denominators j−α−i for v^i are uniformly separated from zero. Upper limits and the integral from 1 to 2 give the analytic G. Lower limits give exactly the regularized tail from y=4 to infinity in the ordinary local coefficients displayed above. Convergence follows from |v|≤1/4, the source series radius 2, and integrability at 2. This also explains why the finite-part prescription is unambiguous at both ends.

### Recovering the merger

Divide the integral by σ h^(−α), set h=H k and z²=Z t/k². The equation for zero derivative becomes

    F=A+(√t/k)^γ B+k^α G=0,

all three analytic functions evaluated at (Hk,Zt/k²,σ). The fold condition is F_k=0 at fixed t. At zero small parameters this is exactly (3) multiplied by k^p, with F_t<0 and F_kk<0 at the optimum. The analytic implicit function theorem proves the representation. At H=Z=0 write a₀=A(0,0,σ), b₀=−B(0,0,σ), c₀=−G(0,0,σ). Then

    K^α=γ a₀/[(2−p)c₀],     T=K² [α a₀/((2−p)b₀)]^(2/γ).

The terms at all higher orders follow from ordinary implicit differentiation.

### Second correction predicted and checked

For p=1/2,q=1/4 write k=k⋆, t=t⋆, b,c as in the preceding logarithmic correction. Let G_C=Σ_{j≥0}(−1)^j/(2j+1)². Then

    log[(1−w_f)/(H k)] = bσ + b₂σ² + o(σ²),
    log[D_f/(H² Z t)]  = cσ + c₂σ² + o(σ²),
    P=11+π²−8G_C−2b,
    b₂=P+13k/36−π²/108,
    c₂=2P+2 log(π/3)−3−2 log 2+5π²/12+4k/3−π²/9.

To reproduce, a₀=I(σ)/σ, b₀=C(σ)/[2(1−σ)], c₀=βL(σ)/(1+2σ) in the earlier notation. The quadratic coefficients of their logarithms are π²/4, 1/2+π²/24, and 4G_C−π²/4−6 respectively by the reciprocal-square series for the trigamma function. Substituting into the H=Z=0 formulas gives P and the first five terms in c₂. Since H,Z are each asymptotic to σ² here, only first partials in h,z² are needed. Dividing each partial by its function value at the origin gives

| function | h | z² |
|---|---:|---:|
| A | 3/8 | −3/8 |
| B | −3/8 | −5/8 |
| G | 5/12 | 0 |

The A row uses the ordinary gamma coefficient ratios above. B uses the linear and cubic terms of the paired density and the two singular beta terms. G uses the first outer coefficients −x^(−1−m) and −(1+m)h x^(−2−m). In coordinates log k,log t the leading F divided by a₀ has derivatives F_t=−1/6, F_kk=−1/2 and F_kt=1/6 (subscripts here denote log derivatives after normalization). The additional normalized perturbation from the table is 2k/9−v²/6 with log k derivative −k/24+v²/8, v=π/3. Solving these two linear equations supplies the remaining terms in b₂,c₂.

Run python3 -B secondedge.py after the three micro runs. For G_C the code uses 200 forward differences in Euler's alternating sum with remainder ≤2^−200, since 1/(2j+1)² is the integral of x^(2j)(−log x) on [0,1] and each signed difference inserts a factor 1−x². At 280 trits the predicted constants are 37.458328923926969… and 75.745159777990384… . After removing the running powers and linear terms, the measured coefficients at σ=2·10^−8 are in [37.458328092137,37.458328092138] and [75.745161043653,75.745161043654]. The wider-scale tests are in secondedge.log. This explains the previously observed drift. Expanding log H and log(H² Z) contributes 8σ² log σ and 18σ² log σ respectively.

## A fractional-power prediction away from p=1/2 [PROVED and CERTIFIED ENCLOSURE]

For p=3/4, q=1/4, σ=2ν−1/2, the two endpoint powers are 4/3 and 20/3. The constants simplify via gamma reflection and the same complete elliptic integral K₀=K(1/2):

    I=π²/(√2 K₀),     B=8 K₀/(3·2^(3/4)),
    k⋆=[2I/(5B)]^(4/3),      t⋆=k⋆²(3π/5)^4.

The analytic coordinates predict a fractional correction between the first and second ordinary powers of σ. With H,Z as above and logs taken of the scaled observables,

    log[(1−w_f)/(H k⋆)] = bσ + (333/70) k⋆ H + o(H),
    log[D_f/(H² Z t⋆)]  = cσ + (72/7) k⋆ H + o(H),
    b = (4/3)[−2 + (π−log 2−2) − (π/2+2/3) − log k⋆],
    c = 2b + 4(4/3 + π−log 2−2−π/2) + 8 log(3π/5).

Indeed the three logarithmic derivatives of a₀,b₀,c₀ in the convergent expansion are π−log 2−2, π/2 and π/2+2/3 from the beta coefficients. The h derivatives divided by the origin values of A,B,G are 9/8, −9/8, 9/14 by the same ratios. Thus the coefficient of H in the normalized fold function F/I and its log k derivative are 54 k⋆/35 and 81 k⋆/80. The leading derivatives in log coordinates are F_t/I=−3/20, F_kk/I=−3/8 and F_kt/I=3/40. Solving gives the displayed coefficients since Z and σ² are o(H).

Run python3 -B threequarters.py j at j=3,6,9 (σ=10^(−j)), then python3 -B fractional.py. See threequarters3.log, threequarters6.log, threequarters9.log, fractional.log. These use the micro.py contraction with n=15j+10 digits of box radius, 8n+140 trits and 5n+95 final Taylor terms. At σ=10^−9 the squared scale divided by σ^(20/3) lies in [2.119606654397884929,2.119606654397884930], approaching t⋆=2.11960685344780309119… . Subtract the linear log terms and divide by H. The first test at 10^−3 gave 1.947035… and 4.318292… . The two narrower cases were still running at the time of fractional_initial.log. At 10^−9 the measured coefficients lie in [1.9492678358649,1.9492678358650] and [4.2146442628972,4.2146442628973], against predictions 1.949268231530737… and 4.214634014120513… . These three points bring the distinct contraction-certified total to 277.

## The correction coefficients form a probability law [PROVED]

The threshold expansion led to a discrete distribution. Its support is all positive integers, its mean is infinite and its parity bias encodes the original rotor. This also gives the exact convergence boundary of the expansion.

Take ε=1−a in (0,1), δ=ν−1/2 in (−1/2,1/2) and 0<ε+δ<1. Put κ=1/2+δ+ε and define

    U(s)=F(−1/2,−ε;1+δ;s),
    V(s)=F(−1/2−δ,−ε−δ;1−δ;s),
    W(s)=U(s)V(s)/(1−s)^κ.

All three have nonnegative coefficients and constant term one, with strictly positive coefficients in W. Define f(y)=y+Σ_{n≥2} c_n y^n by

    y f'(y)=f(y) W(f(y)).

Equating coefficients determines (n−1)c_n from strictly positive lower-order terms. Its radius is

    R=[U(1)/V(1)]^(1/δ),

with continuous interpretation when δ=0. **The probabilities are Pr(L=n)=c_n R^n**, c₁=1. Define

    ρ=[sin(πε)/sin(π(ε+δ))]^(1/δ),   ρ|_{δ=0}=exp(−π cot(πε)).

Whenever 2ε+δ≤1 the original symmetric threshold is

    D₀=−f(−Rρ)=E[(−1)^(L−1) ρ^L].

Here E denotes expectation. The series converges absolutely also at equality. When 2ε+δ>1 it diverges at that argument. The threshold still exists by the mode theorem.

### Proof of the probability law and identity

For δ≠0 the two local Gauss equation solutions at s=0 are U and s^(−δ)V. Dividing the equation by its leading coefficient and integrating the Wronskian derivative gives the Wronskian −δ s^(−δ−1)(1−s)^κ. Thus

    Y(s)=s[U(s)/V(s)]^(1/δ),     sY'/Y=1/W(s).

Equivalently Y=s exp(∫₀^s (1/W(t)−1)dt/t), which also defines the δ=0 case. Its inverse at zero is f. On [0,1) this inverse continues increasingly to f(R)=1, with R=Y(1) finite and positive by the integral. For a direct convergence proof truncate the positive formal series at degree n to f_n. It satisfies y f_n'≤ f_n W(f_n) while f_n<1, by coefficient comparison through n and positivity beyond. Integrating gives Y(f_n(y))≤y. No partial sum can reach 1 before R. Thus the series converges inside R and equals the inverse, and monotone convergence yields Σ c_n R^n=1. Since W(s) diverges at 1, the derivative there is infinite, proving the exact radius and infinite mean. More precisely

    1−f(Rt) ~ [(κ+1) U(1)V(1)(1−t)]^(1/(κ+1))   as t increases to 1

by integrating the equation for Y. Finiteness at 1 follows from the positive excess 1+κ in each Gauss series.

To connect to the physical threshold set s=−D. Apply the connection formula [DLMF 15.8.4](https://dlmf.nist.gov/15.8.E4) to the center equation F(3/2+δ,−ε;3/2−ε;1/(1+D))=0, then the Pfaff transformation [DLMF 15.8.1](https://dlmf.nist.gov/15.8.E1) at D/(1+D). The resulting equation is

    D^δ = C V(−D)/U(−D),
    C = [ε/(ε+δ)] Γ(1+δ)Γ(1−ε−δ)Γ(3/2)
                      / [Γ(1−δ)Γ(1−ε)Γ(3/2+δ)].

This is Y(−D)=−C^(1/δ). By [Gauss summation](https://dlmf.nist.gov/15.4.E20) and gamma reflection, C/[U(1)/V(1)]=sin(πε)/sin(π(ε+δ)). For ρ≤1 the series path on −Rρ≤y<0 stays in −1<f(y)<0 by the strict triangle inequality (both parities have mass) and uniqueness for the ODE away from y=0. It cannot meet a zero of U or V, which would be an equilibrium. Thus inversion gives the physical root by uniqueness. The δ=0 formula follows by continuity of the simple central threshold and the integral for Y (or the zero-balanced formula). At the boundary the inverse continues locally on the negative axis because W there is finite and nonzero. Comparing the two sines gives ρ≤1 exactly for 2ε+δ≤1.

**The rotor is exactly on this boundary.** At ε=1/2, δ=0, R=16 exp(−4) by Gauss summation and the log derivative. Since D₀=4d⋆,

    Pr(L odd)=1/2+2d⋆ ∈ [0.60524278294899354886,0.60524278294899354887].

The first coefficients before multiplying by R^n are 1, 3/2, 195/64, 1363/192. The mass above 48 is in [0.144794071728,0.144794071729]. The identity evaluates parity despite this long tail.

### A limiting law and exact reproduction

At the corner ε=δ=0 the generating equation still makes sense, now W=(1−s)^(−1/2) and R=4 exp(−2). With t=2(1−√(1−s)), direct integration gives Y=t exp(−t)/(1−t/4) and s=t−t²/4. Hence

    c_n=[t^(n−1)] (1−t/2)(1−t/4)^n exp(nt) / n,

beginning 1, 1/2, 7/16, 23/48. This explains the first limiting correction coefficients obtained from the singular expansion. The corner law is defined by the limiting ODE, with no claim of a split at a=1.

Run python3 -B law.py (law.log). It computes 48 exact rational coefficients at four parameter pairs by series division of 1/W and Lagrange inversion

    c_n=[s^(n−1)] exp(−n Σ_{j≥1} [t^j](1/W(t)) s^j/j)/n.

The two explicit radii are evaluated at 480 trits. In particular the logged truncations include parity partial sums and omitted probability bounds. The full rotor parity uses the independent peak.py bracket through the proved identity.

## Can the integer law be the size of a family tree? [PROVED with finite interval certificate]

The correction law yields a further sharp transition in probability theory. Set δ=0 and allow 0≤ε<1 including the limiting law at zero. An ordinary Galton–Watson tree starts with one individual, with each individual independently producing children from the same distribution. Its total size includes the ancestor.

**The law of L above is such a total size exactly for 0≤ε≤ε_b**, where

    0.415140600718043087888640805133 < ε_b < 0.415140600718043087888640805134.

At equality an individual can have every nonnegative number of children except five. The original arcsine example ε=1/2 lies beyond this threshold. This is an exact obstruction to this particular tree representation. The probability law for L itself remains valid.

### Why five matters

Write φ(s)=s/Y(s)=Σ t_n s^n. A probability generating function P(z)=f(Rz) for total size must satisfy P=z g(P), by conditioning on the ancestor's children. Its only possible offspring generating function is g=Rφ. Conversely nonnegative t_n suffice since g(1)=1, and the unique formal solution with zero constant term counts finite trees and sums to one. For nonnegative coefficients convergence up to one follows also by the absolute coefficient bound below. In this case g'(1)=1 from Y'(1)=0.

For κ=1/2+ε, U=V=F(−1/2,−ε;1;s) set

    1−1/W=Σ b_n s^n,    1−(1−s)^κ=Σ d_n s^n,    U²−1=Σ v_n s^n

with indices starting at one. Log differentiation gives

    b_n=d_n+v_n−Σ_{j=1}^{n−1}v_j b_{n−j},     n t_n=Σ_{j=1}^n b_j t_{n−j},     t₀=1.

The first sparse probe (tree.py, tree.log) suggested a failure around the fourth coefficient. At ε=0.436 coefficient four is positive but five is already negative. The recurrence gives

    t₅=43/2560 + 43ε/6144 −1537ε²/12288 −107ε³/2048
                      +2041ε⁴/12288 +821ε⁵/15360.

Indeed all coefficients at index n have degree at most n by the recurrences. Run python3 -B fifth.py (fifth.log) for exact interpolation and 128 rational sign bisections. This polynomial has two sign changes, is positive at zero, negative at one half and positive eventually. Thus only one root lies in (0,1/2), with t₅ negative strictly beyond that root up to and including one half. For ε>1/2, κ>1 gives Y'(1)=Y''(1)=0 by the differential equation, since U and its first derivative stay finite. Nonnegative offspring coefficients would force g''(1)=0 despite g(0)>0 and g'(1)=1, which is impossible.

### Why no later coefficient intervenes

The rest proves sufficiency including the root. Work on 0≤ε≤52/125=0.416 under the condition t₅≥0. Here d_n>0, Σd_n=1. Run python3 -B branching.py. Its 100-trit interval recursion covers this closed interval by 63 subintervals (branching.log). The only conditional clipping is at index five, replacing the endpoints there by their maxima with zero, which encloses every case satisfying the condition. Through index 256 the program certifies the following bounds.

* b_n>0 except possibly indices 2 and 4, with combined negative part ≤1/2.
* b_n≤1.1d_n for n≥32.
* t_n>0 except possibly index 5 and n t_n≤32d_n for n≥32.

Here are tail details for independent verification. Let u_n=[s^n]U. From the coefficient ratios,

    n u_n/d_n = [ε/(2κ)] ∏_{j=1}^{n−1} [1+ε/(2j(j−κ))] ≤1.

For the last bound take ε=0.416, separate j=1 and use Σ_{j≥2}1/[j(j−1)]=1, exp(ε/2)≤1/(1−ε/2). Also u_{j+1}/u_j≤(j/(j+1))^(5/2) when ε>0 by squaring the elementary factor (j−1/2)/j. At zero the positive-index coefficients vanish. Hence Σ_{j≥1}u_j≤u₁+(7/3)u₂<1/4 (bound u₁≤0.208, u₂≤0.416·0.584/16). Therefore Σv_j≤9/16 and Σj v_j≤0.72, using U'(1)=εU(1)/(2κ) by Gauss summation. For m≥128,

    v_m≤3 d_m/m.

Indeed v_m=2u_m+Σu_j u_{m−j}. Sum twice over j≤m/2. The ratio d_{m−j}/d_m is at most m(m−1)/[(m−j)(m−j−1)] by telescoping. Relative to d_m/m the bound for u_{m−j} is therefore ≤1.52 when j≤m/8 and ≤8.2 up to m/2. The sum of u_j for j>m/8 is ≤0.208(2/3)16^(−3/2)<0.0022. This gives 2+2(1.52/4+8.2·0.0022)<3.

First extend the b bounds by induction for n≥257. The recurrence gives Σ|b_j|≤25/7 by geometric convolution since Σv≤9/16. For the subtracted convolution with j≤n/2, d_{n−j}/d_n≤1+7j/n by the same telescoping bound and convexity. Hence this part costs ≤1.1 d_n(9/16+7·0.72/n). For j>n/2 put i=n−j. When i≤n/4, v_j≤7.2 d_n/n, and otherwise v_j≤24.6 d_n/n. Consequently this part costs at most

    (7.2·25/7 + 24.6·1.1) d_n/n

using |b_i|≤1.1d_i in the second range. Subtracting both bounds leaves b_n>d_n/8. Only indices i=2,4 can increase the upper bound, giving b_n≤d_n[1+(3+7.2/2)/n]≤1.1d_n.

Now Σ b_j=1 by taking s to one, hence Σ|b_j|≤2. Since b₁=1/2+2ε≤1.332, the exponential formula φ=exp(Σ b_j s^j/j) gives Σ|t_n|≤exp(1+1.332/2)<6. For n≥257 the j≤n/2 part of n t_n is bounded above by 2·8.2·32 d_n/n. The remaining part is bounded above by 1.1·4.1·6 d_n. Together these are below 32d_n. The lower bound uses the positive j=n contribution and the only possible losses j=2,4:

    n t_n ≥ d_n [1/8 − (1/2)·32·1.04/(n−4)] >0.

This closes both inductions. In particular at ε_b there are no other missing offspring counts.

## Exactly two laws exclude both four and five children [PROVED with finite interval certificate]

Allow both parameters of the correction distribution to vary. In the full parameter range of the probability-law theorem there are **exactly two** pairs for which L is the total size of an ordinary Galton–Watson tree whose offspring distribution gives zero mass to both 4 and 5. For each pair all other counts occur. Write r=ε+δ and κ=1/2+r.

| r | δ | ε |
|---|---|---|
| 0.42335257641017294151… | −0.16077870013399929981… | 0.58413127654417224133… |
| 0.43395275935793263799… | 0.19206951882427983988… | 0.24188324053365279810… |

Each row is certified to 28 decimal places in double.log. The missing fourth and fifth counts concern **offspring per individual**, while every positive total size has positive probability.

### Finding both pairs and excluding all others

Use the preceding recurrences for φ with U² replaced by UV. Since κ>1 is impossible by the second derivative argument, it suffices to check 0≤r≤1/2, −1/2<δ<1/2, δ<r. For j=4,5 clear the positive denominator

    Q_j=∏_{i=1}^j (i²−δ²)^floor(j/i).

Then Q_j t_j has degree at most j in r and at most deg Q_j in δ. Indeed U_n,V_n each have one factor from each corresponding denominator up to n, and are bounded at infinity as rational functions of δ for fixed r. In every product contributing to index j the indices sum to j. Thus no factor occurs more often than the stated integer bound. This also proves the degree bounds for interpolation.

* Run python3 -B double.py. Exact rational seeds (0.42,−0.17) and (0.42,0.2) supply numerical Newton candidates. First derivatives are propagated together with the values by product and quotient rules in 220-trit balls. In each square of radius 10^−35, the maximum norm of the preconditioned center residual is below half the radius and the row norm of I−H J below 1/2, with H the inverse center Jacobian and J the interval Jacobian of (t₄,t₅). Thus both zeros exist. The logged list called negatives records **lower endpoints** below zero, including the two roots whose intervals straddle zero.
* Run python3 -B exclude.py. The script interpolates the two numerator polynomials at equally spaced rational nodes through the full degrees in both variables. It converts power coefficients a_i to Bernstein coefficients Σ_{i≤k} a_i binom(k,i)/binom(n,i) on the rescaled unit interval. Exact midpoint subdivision alternates axes. Bernstein coefficients of one strict sign exclude a zero by convexity. At the excluded edges δ=±1/2 the boundary coefficients alone may vanish, since all interior basis weights are positive in the δ coordinate. The first strict-only attempt reached a depth guard at the excluded corner (1/2,−1/2), retained in exclude_first.log. Treating that edge explicitly resolves it.
* In exclude.log the 292 leaves split into 180 excluded by coefficient four, 108 by coefficient five, and two in each of the candidate neighborhoods. Each surviving rectangle lies within 10^−6 per coordinate of an interval upper endpoint of the corresponding narrow root enclosure. On larger squares of radius 10^−5 about those enclosures the Jacobian contraction bounds are below 0.096, so two zeros in any such square are impossible. This is a complete cover and includes internal subdivision boundaries.

### Positive probability for all remaining counts

The same induction as for a single exponent works with adjusted constants. Here are the details needed to reproduce the certificate. Use v_n=[s^n](UV−1), and let u_n denote the coefficients of either U or V. The checks in double.py include both root boxes. Through index 512 they certify t_n>0 outside 4 and 5, b_n>0 for n>8, total negative part of b through 512 below 0.65, b₁<1.5, and for 32≤n≤512 the bounds b_n≤1.1d_n and n t_n≤40d_n. For 128≤n≤512 they give n u_n/d_n<1.2.

For either hypergeometric sequence write its parameters as −a,−b,c with a,b in (0,1), c+a+b=1+κ. The consecutive ratio of n u_n/d_n is

    (n+1)(n−a)(n−b)/[n(n+c)(n−κ)] ≤ 1+5/n²  for n≥512.

The quadratic terms cancel on subtraction, and c<1.5, κ<1 bound the remaining linear and constant terms. Thus n u_n/d_n≤1.2 exp(5/511)<1.25 beyond the seed. Adding 1.25/513 for each remaining coefficient sum proves (U(1)−1)+(V(1)−1)<0.53 and Σ v_j<0.58. Gauss summation gives Σ j v_j=U(1)V(1)[ε/2+(1/2+δ)r]/κ<2. These inequalities are checked in double.py. Hence v_m≤5d_m/m for m≥256 by the same split at m/8 and m/2. The total multiplier is bounded by 2.5+1.25(1.52·0.53+8.2·2/32)<5, using the first moment for the part beyond m/8.

Now Σ|b_j|≤1.58/0.42<3.77. In the b recurrence at n≥513 the part with j≤n/2 costs at most 1.1(0.58+14/n)d_n. The rest costs at most (12·3.77+41·1.1)d_n/n by splitting n−j at n/4 as before. This leaves b_n>d_n/8. For the upper bound only n−j≤8 can cause an increase, giving b_n≤[1+(5+12·0.65)/n]d_n<1.1d_n. Thus Σ|b_j|≤2.3 and Σ|t_n|≤exp((2.3+1.5)/2)<7. The offspring recurrence for n≥513 gives

    1/8−0.65·40·1.04/(n−8) ≤ n t_n/d_n ≤ 2.3·8.2·40/n+1.1·4.1·7.

The left side is positive and the right below 40. This proves the two asserted distributions and completes the exclusion.

## Local tail constants and computing rare sizes [PROVED]

Set a=1+κ and M=a U(1)V(1). For the total-size law, including the limiting corner,

    Pr(L=n) ~ M^(1/a) n^(−1−1/a) / [−Γ(−1/a)].

For the branching cases certified above with offspring count B,

    Pr(B=n) ~ n^(−1−a) / [M Γ(−a)].

Thus B has finite mean one but infinite variance. The amplitudes obey a source-independent product law. The total-size amplitude times the offspring amplitude to power 1/a is 1/[−Γ(−1/a) Γ(−a)^(1/a)].

**Proof.** In a complex sector about s=1 avoiding the cut [1,∞), Gauss continuation gives U(s)=U(1)+O(1−s) and likewise V (the excess is a>1, with a possible logarithm at integer excess only in higher order). Integrating Y'/Y yields

    Y(s)/R = 1−(1−s)^a/M + O(|1−s|^(a+1)).

The local inverse therefore equals 1−M^(1/a)(1−z)^(1/a)+O(|1−z|^(2/a)) for the normalized argument z. For instance take the a-th root of 1−Y/R, obtaining a nonzero linear part and quadratic remainder on a sector. For each small target therein a circle of radius a large constant times the squared distance from the origin around the linear inverse gives uniqueness by Rouché. This covers a slit sector of opening greater than π in z. Elsewhere on the unit circle |f(Rz)|<1 by strict positivity of the distribution on all integers n≥1. The ODE continues the inverse analytically there because its right side is analytic in the value and z≠0. For the listed tree cases U,V have no zeros on the closed disk by the bounds on their positive-index sums. Thus g=Rs/Y is also analytic across the unit circle except at one, where its first nonanalytic term is (1−s)^a/M, with 1<a<2. The coefficient asymptotics follow by the binomial formula and [singularity transfer, Theorem VI.3](https://algo.inria.fr/flajolet/Teach/fascII.pdf#page=138). In the arcsine case U(1)=4/π, so the total-size amplitude is 2√2/π^(3/2). At the limiting corner the offspring amplitude is 1/(2√π).

**Calculating the small coefficients.** Run python3 -B tails.py 0 4096 and python3 -B tails.py 1/2 4096. These use the coefficient identity Pr(L=n)=[s^(n−1)](Rφ(s))^n/n. At the corner, exponentiation by the logarithmic coefficient recurrence works (corner.log). At ε=1/2 direct logarithmic recursion lost strict positivity at n=2048 (tails_first.py and arc_first.log). The signed recurrence pays for cancellations repeatedly. Forming Rφ first and squaring truncated polynomials instead preserves the result through n=4096 at the same 320 trits (tails.py and packed.py, arc.log).

For a length-n interval vector let m be its lower integer endpoints, L their absolute sum, w the largest interval width in grid units. Replace convolution of m with itself by three nonnegative squares via 2(m₊²+m₋²)−|m|², with squares here meaning polynomial squares. Pack each into a single integer with radix the first byte power selected by the bit length of L². Every coefficient is ≤L² so no cross-slot carry occurs. Widen the resulting integer coefficients by 2wL+nw² to cover both cross terms and the error square, then divide outward by 3^k. This is an integer implementation of interval coefficient multiplication with a single rounding per output. Truncating at degree n−1 cannot affect the requested coefficient.

At n=4096 the arcsine n^(3/2) Pr(L=n) is in [0.5077920209920524,0.5077920209920525] against the limiting 0.5079490874739277… . At the corner n^(5/2) Pr(B=n) is in [0.2822928942660119,0.2822928942660120] against 0.2820947917738781… . The additional cubed total-size readout n^5 Pr(L=n)^3 is [0.0349569926411591,0.0349569926411592].

## Scope, context and the next question

The strongest computational shortcut is to follow the moments as the squared width changes. Repeating angular quadrature at every trial scale has a cost that rises sharply for narrow kernels. The three-moment system takes one bounded Taylor step per halving. For the near-uniform symmetric family, the explicit phase remainder replaces the long final sequence of steps. This last shortcut requires the symmetry and center condition used in its derivation.

The field context matters. The [review of mean shift and scale space](https://faculty.ucmerced.edu/mcarreira-perpinan/papers/mean-shift-review.pdf#page=8) discusses the exceptional mode behavior of Gaussian smoothing for general one-dimensional data. Here the monotonicity for a broader class of kernels uses the beta source explicitly. The [standard generating-function equation for total progeny](https://www.vmsta.org/journal/VMSTA/article/80/read) explains why the inverse series is the candidate for an offspring distribution. The interval and tail arguments decide its nonnegativity in the cases stated here. A targeted search located these background results and the special-function identities cited above. Publication priority for the derived classifications remains unassessed.

**Open question [EMPIRICAL / CONJECTURAL].** Does the weaker peak always disappear closer to the center when ν increases at fixed unequal shapes? The 271-point sweep gives strict ordering within each of three families. The proof that D_f/(1+ν) increases compares first derivatives at a fixed position. Ordering the merger positions also needs control of the change of curvature there. The moment equations and the fold Jacobian isolate that derivative for a next calculation.

All numerical runs used explicit deterministic inputs. The algebraic sign tests and bounded quadrature record rounding and analytic tails separately. Two auxiliary Duck tasks checked a retained logarithmic expression. Neither was submitted as a control. Local assertion failures and their corrections are described with their corresponding methods. The unchanged reading copy, command inputs, and evidence paths are indexed in RESULTS_INDEX.md.

The evidence manifest `SHA256SUMS` covers 123 retained files, including the calculator, scripts, logs and both full native returns. Check from `peers/THREE/` with `sha256sum -c SHA256SUMS`. The report and index are excluded.

---

## Peer FOUR

# FOUR | Reading a hidden mirror stack and choosing the most informative Fourier samples

**Where should three extra observations go?** Suppose a periodic signal has 192 consecutive Fourier modes and its first 192 of 384 time samples are available. Measure at indices **278, 288 and 297** as one choice (zero-based). Compared with adding the three central missing samples 286–288, this increases the smallest singular value by a factor greater than 1.57. That value measures the weakest signal a unit input can produce. Increasing it reduces worst-case noise amplification in reconstruction.

The general rule places the new samples opposite the observed arc with offsets proportional to the roots of a Hermite polynomial. With a fixed number of extra samples and the observed fraction bounded away from zero and one, nearest-grid placement approaches the **largest gain any such measurements can attain**. With adjustable locations, zeros of a real singular mode attain that ceiling exactly for sufficiently large blocks. See “Where to place extra Fourier samples” and “How accurately must the extra samples be placed?” (F61–F64, F67–F69).

This problem emerged while designing a reflector stack that could still be read after some of the probing frequencies were lost. A nine-sheet coincidence led to a one-frequency inverse, then to a way to trade precision for extra frequencies. The missing-frequency calculation led to an extremal problem for submatrices of the discrete Fourier transform (DFT).

| What can now be calculated | Result | Entry point |
|---|---|---|
| Weakest singular value of a million-by-million Fourier block | Between 3.850681136838507631259802141027932152 and 3.850681136838507631259802141027932153 times 10^(−506487), via an eight-by-eight positive matrix | F52–F55, large.py |
| Worst choice of K rows for K consecutive modes | A cyclic interval maximizes all leading inverse singular products. Explicit asymptotics for each fixed index in the contiguous case | F34–F43, bands.py, edge.py, rect.py |
| Unknown binary stack up to 512 sites | One complex reading at 259 fractional bits per component with a two-term taper, or 32 readings at 18 bits with a block taper | F21–F26, dyadic.py, multi.py |
| No direct phase measurement | Two reference settings per tone, 64 power readings at 21 fractional bits, up to 512 signs | F30–F31, power.py |
| Missing readings | Any 31 of 32 tones recover up to 496 signs at 20 fractional bits, with transparent spacer sites | F32–F33, erase.py |
| Equal-magnitude mirrors | Exact minimum distance and optimal decoder at quarter-turn phase for amplitudes ≥1/√2 and <1. A separate arithmetic design recovered 1,000 signs at amplitude 1/2 | F3–F10, quarter.py, optimal.py, variable.py |

### Scope, evidence and remaining questions

The optical claims concern a specified lossless one-dimensional model. All reported measurements are computed examples. Thresholds for additive error concern the complex plane unless explicitly labeled power. Different rows of the table use different designs. Fractional bits refer to the component grid and exclude sign or integer bits. The Fourier results use unnormalized complex exponentials. Normalizing the full DFT by 1/√M divides its submatrix singular values by √M.

Results F1–F33 treat scattering and reading design. F34 onward treat Fourier matrices. The unequal-rectangle **exponential rate** has a direct interpolation derivation. Its finer **prefactor** with unequal limiting fractions uses imported monic polynomial asymptotics and a separate normalization argument (F49–F51, F65–F66). The large-order coefficient ratio approaching four times Catalan's constant is a conjecture (F59). The million-size certificate and Hermite placement arguments use neither of these inputs. A useful next question is how to locate the best grid samples when the number of additions grows with the block size.

### Reproduction

All relative paths start at GEN7/Run_104/duck_run_20261226T015207Z/peers/FOUR. Each calculation uses reading 01, copied unchanged as samcalc_v2_1.py. Core scripts use exact integers, Fraction, GaussianInt, GaussianRational or outward TernaryBall and GaussianBall operations. Imported modules print the actual calculator path and digest. No platform floating-point baseline enters the calculations. Run `python3 -B large.py` for the large certificate, `python3 -B exact_place.py` for finite optimality checks and `python3 -B multi.py` for the frequency tradeoff. Detailed evidence and failed routes are indexed by finding in RESULTS_INDEX.md. No declared Duck controls were submitted. The one engine task FOUR_SEPARATION_243 returned COMPLETED with mathematical status EXACT_LOG_EXPRESSION. The full result is FOUR_SEPARATION_243.json. The worker receipt FOUR_SEPARATION_243.receipt.json matches SHA-256 290c96f2d7ebd80acb6f2434c60e5bbe3493884e5921dc250a98bfec937ad7bf. The console rendering in log.full was truncated by the launcher. Its role is described in the first decoding example.

Indices of rows, columns and sites start at zero. Orders of singular values and positions in sorted lists start at one. Notation is local. In the optical calculations M counts frequencies and N caps the number of sites. In the Fourier sections M is the full transform dimension, K the smaller block dimension and p the number of additions. The adjective “sharp” for a noise radius means unique recovery for strictly smaller errors, with a tie possible at the radius.

## Starting observation

Nine equally spaced partial reflectors admit two different sign patterns with identical transmission at **every frequency**, even including all internal reflections. The first such pair in a binary census is `++-++---+` and `++---+--+`. Neither reversing the stack nor changing every sign relates them.

## Model and first calculation

Use forward and backward amplitudes with transfer matrix [[2,x],[x,2]]/√3 for a sheet x=±1 and diag(exp(−iθ),exp(iθ)) for a gap. Each preserves forward minus backward intensity and has determinant one. For the product mapping right amplitudes to left amplitudes, transmission from the left with no incoming right wave is 1/M11. Strip the common factors to use integer matrices and gap diag(1,z), z=exp(2iθ). The upper left polynomial for both stacks is

    512 − 416 z² + 306 z⁴ − 368 z⁶ + 128 z⁸.

Run `python3 -B census.py` in peers/FOUR (output census.log). Each append sends (a,b) to (2a+xzb, xa+2zb) for the first row. Enumeration keeps the greatest sign tuple under reversal and global sign. Equality on the unit circle implies polynomial equality. Counts of nonsingleton classes for lengths 2 through 14 are zero except one at 9 and four at 12. Exact integer arithmetic uses the allowed samcalc 2.1 integer representation. No seed or precision cutoff.

## Mechanism

Write u⊗v for a word made by concatenating copies of v multiplied by successive signs of u. Here v=++− and u is ++− or +−−. For any block v let its transfer matrix be [[a,b],[c,d]]. Negating signs conjugates by diag(1,−1), so each copy changes only the signs of b,c together. Reversing v transposes the block by symmetry of sheets and gaps. In every path from channel 1 back to channel 1 the two switch directions occur equally often. Thus only bc enters, and reversing every copy preserves both diagonal entries. Reversing the entire system then gives reversal of u alone. This argument holds for arbitrary common sheet strength and arbitrary gaps between copies if those gaps are reversed along with u. Internal gaps reverse along with v.

### Unbounded ambiguity

For k factors independently chosen as (1,±1,−1), all 2^k products of length 3^k have identical transmission. Indeed the contraction above preserves a,d and bc under a factor reversal, even through further outer sign modulation (bc follows from the determinant). The signs at zero-based positions 3^j recover the choices. Initial signs are positive, and normalized full reversal flips every choice, leaving exactly 2^(k−1) inequivalent members of this family. Losslessness also forces equal reflected intensity. At k=5, wave.py checks 32 distinct complex reflections and one common transmission denominator at the phase below, plus exact flux conservation. These tests use samcalc GaussianRational and balanced_product.

## One rounded complex reflection decodes an arbitrary binary stack

At the single calibrated round-trip phase z=U345=(3−4i)/5, even the unknown length is recoverable. Reference the reflected amplitude to the first sheet. Write r=M21/M11 and R for the reflection of the remaining stack. Then

    r=(x+2zR)/(2+xzR),   R=(2r−x)/(z(2−xr)).

In this paragraph write ϖ=2−i so z=ϖ/conj(ϖ). Reduce Gaussian integers modulo ϖ by substituting i=2 modulo 5. Starting at the empty reflection 0, induction gives a denominator nonzero modulo ϖ and r=x/2 modulo ϖ for every nonempty stack. Thus twice the residue reads the next sign, and zero signals termination. For example the one-sheet reflection 1/2 gives + and leaves zero. In an unreduced fraction cancel common ϖ factors before reading. This gives exact uniqueness for all finite lengths.

### Finite accuracy and efficient recovery

Assume length at most N≥1. Clear gap denominators by using diag(conj(π),π). The unnormalized product has Gaussian integer entries bounded in magnitude by B=3^N 5^((N−1)/2), by the operator norms of sheets and gaps. Thus r=p/q with |q|≤B. Distinct readings differ by at least 1/B² by cross multiplication. Define D=2B². A Gaussian integer observation Y with |Y−Dr|<1 suffices. Rounding each component of Dr to nearest guarantees this in the absence of other errors. Any measurement error counts toward that same total budget. This is a sufficient worst-case precision bound.

Recover the exact ratio without enumerating stacks. Reduce the Gaussian integer lattice with basis (1,−Y),(0,D). Its vector (q,Dp−Yq) has squared norm strictly below D. Any independent vector has determinant magnitude at least D with it and hence is longer by the area inequality. For completeness, order basis vectors by length and subtract the nearest Gaussian multiple of the shorter from the longer while this shortens it. Squared lengths decrease integrally. At termination for ordered u,v, the projection coefficient of v onto u lies in the centered unit square, so the perpendicular part has squared norm at least |u|²/2. In au+bv, Gaussian |b|²≥2 now suffices for length at least |u|. For unit b the nearest-multiple property gives length at least |v|, and b=0 is immediate for nonzero vectors. Thus u is shortest and proportional to the desired vector, giving the same ratio. Then peel the signs as above.

### Reproduction and evidence

Run `python3 -B wave.py > wave.log` and `python3 -B decode.py > decode.log`. The latter uses samcalc GaussianInt for reduction and peeling, testing all 30 factor words for k=1 through 4 with a common N=81, then a fresh 243-sheet pattern given by + for odd bit count of the zero-based index and − otherwise. The 402-digit D case took 358 shortening steps. Rows give true length, bound, digits in D, steps, real and imaginary Y. Exact forward ratios and recovered words are checked independently. No random inputs or floating point. All scripts print the loaded local copy path and SHA-256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480 (reading 01).

Duck task FOUR_SEPARATION_243 (`./native submit log.json`, saved log.submitted.json and log.return) returned COMPLETED / EXACT_LOG_EXPRESSION for log D with coefficients 1,486,242 on logs of 2,3,5 at requested 192 bits. This is a symbolic expression. The digit count uses the integer directly. No declared control.

For h=1/2 the remaining question is which common phase maximizes minimum complex separation as a function of length.

## Better phase and sharp denominator bound

**Use z=i for this instrument.** It reduces the sufficient D from 402 digits to 200 at N=243. With the same lattice reduction, the new phase decoded all 8,190 nonempty binary stacks through length 12 and two length-1,000 cases (period four and bit-count parity) from rounded complex data. Here θ=π/4, i.e. a one-way gap of one eighth wavelength. The phase, sheet strength and first reference plane are assumed known exactly.

Use integers p,q for M21,M11 before sheet normalization. Start at (0,1). Prepending x sends them to (xq+2ip,2q+ixp). Reduce modulo 3 in the Gaussian integers. In this field of nine elements i is nonreal. If p/q reduces to 0 or ±1, the new denominator remains a unit modulo 3 and twice the new ratio equals x modulo 3, since 4−1=3. This inductively reads every sign. Inverse update after identifying x is

    (p,q) ← (−i(2p−xq)/3, (2q−xp)/3).

Both divisions are exact even on the recovered reduced pair because 2p=xq modulo 3. Its denominator stays a unit modulo 3 since the original pair at each stage had that property and the recovered shortest vector is primitive (a common nonunit would shorten it).

### Where the maximum comes from

Before mixing at each sheet let T=|q|²+|p|² and X+iY=2ip conjugate(q), including the incoming gap. The next sheet followed by another gap sends

    (T,X,Y) → (5T+4xX, −3Y, 4xT+5X).

The final gap leaves T unchanged. Take absolute values to obtain a simultaneous upper envelope from (1,0,0) by the positive recurrence

    (t,a,b) → (5t+4a, 3b, 4t+5a).

Equality holds at every step by choosing x with sign X whenever X is nonzero. This gives x[j+2]=−x[j] in prepending order, so a repeating ++−− pattern attains the envelope (either initial sign free at each of the first two steps). Since |q|²−|p|²=3^n, the exact maximum of |q|² at n is H_n=(t_n+3^n)/2, increasing with n. The recurrence matrix has characteristic polynomial (λ+3)(λ²−8λ+9), giving growth rate 4+√7 by positivity of a power of the matrix. Use D=2H_N in the preceding recovery theorem. This denominator bound is sharp for the indicated transfer representation. Minimum spacing need not saturate the cross-product bound.

Reproduce with `python3 -B phase.py > phase.log` (maxima through 15), `python3 -B quarter.py > quarter.log` (exact exhaustive and large tests), and `python3 -B nearest.py > nearest.log` (closest pairs through 12). The latter sorts exact rational coordinates and prunes only when squared horizontal separation exceeds the incumbent squared distance. For example at length 4, alternating and uniform signs attain minimum squared separation 64/12769. At 12 the nearest pair shares eight leading signs. Testing how long this shared prefix persists could lead to sharper measurement guarantees.

### Prior method

Skaar, Wang and Erdogan, [Applied Optics 40, 2183 (2001)](https://opg.optica.org/ao/abstract.cfm?uri=ao-40-13-2183), use layer peeling on an equally spaced discrete mirror approximation with complex reflection spectrum data. The specific result here is a one-frequency arithmetic inverse for a known binary alphabet with explicit rounding tolerance.

## A sharp threshold for reading the first sheet, and the resolution cost of reading them all

Allow sheet reflection magnitude h in (0,1), replacing each normalized sheet by [[1,hx],[hx,1]]/√(1−h²), still z=i. Let Δ_n be the minimum Euclidean separation between complex reflections of different length-n sign words. At h=1/√2,

    1/(4√2 H_{n−1}) ≤ Δ_n ≤ 2√2/H_{n−1},
    lim Δ_n^(1/n) = 2−√3.

Here H is the maximum **normalized** squared transmission denominator in this section. Thus one additional sheet costs asymptotically log₂(2+√3) bits per sheet in worst-case resolution, averaged over many sheets. Half the minimum distance is the supremal worst-case additive noise radius for unique decoding with known length. This describes additive complex amplitude noise only.

### Sign threshold

Put C=(1+h²)/(1−h²), S=2h/(1−h²). With normalized matrices the Stokes update above becomes

    (T,X,Y) → (CT+xSX, −Y, xST+CX).

Here Y/T=2 Re(r)/(1+|r|²) after mixing and T²−X²−Y²=1. For h≥1/√2, C≥3 and S/C≥2√2/3. Given |X|/T≤1/√2, the new xY/T is at least (S−C/√2)/(C−S/√2)≥1/√2 by monotonicity. This restores the X bound by the invariant, starting at (1,0,0). Therefore x Re(r)≥1/(2√2) uniformly. To peel exactly, use the sign and then R=(r−xh)/(i(1−xhr)).

For h<1/√2, repeat just the positive sheet and gap. The determinant-one cell has trace √2/√(1−h²) strictly between 0 and 2, hence distinct conjugate eigenvalues exp(±iφ). Some positive powers approach identity arbitrarily closely by the pigeonhole principle on multiples of φ modulo 2π (or hit identity periodically). The terminal gap does not affect reflection. Thus uniform positive and negative stacks of the same lengths approach reflection zero together. This rules out any uniform separation of first signs below the stated threshold, compatible with exact arithmetic decoding at h=1/2.

### Full-stack separation

The same absolute envelope (t,a,b) → (Ct+Sa,b,St+Ca) is attained by period four. Thus H_m=(t_m+1)/2. Its matrix has characteristic polynomial (λ+1)(λ²−(C+1)λ+1). The positive dominant root Λ governs H_m by positivity of a matrix power. At C=3 this is 2+√3.

For a shared prefix of m sheets including its last gap, write the normalized matrix first row as (A,B). Its disk transformation divides the distance between suffix reflections u,v by |A+Bu| |A+Bv|, by determinant one. This product is at most 4H_m≤4H_{n−1}. Suffixes beginning with opposite signs have distance at least 1/√2. Conversely take a maximizing prefix of length n−1 and append opposite single sheets. The denominator product is |A²−h²B²|≥(1−h²)H_{n−1}, since |B|²=|A|²−1. This yields the displayed bounds and more generally Δ_n=Θ_h(Λ^(−n)) for every fixed h≥1/√2.

Reproduce with `python3 -B critical.py > critical.log`. Gaussian integers represent r=p/(√2 q). All words through length 12 satisfy the signed cone, flux identity and sharp maximum check. At n=4,10,50,100,1000 the explicit opposing-last-sheet pair was checked by exact cross multiplication. At n=1000 its squared distance times H_{999}² lies between 0.9451682368383048 and 0.9451682368383049 (96-trit outward bounds). This example raises a sharper question about the limiting constant and extremizers.

## Exact minimum spacing for every length and every h≥1/√2

The preceding constant question resolves algebraically. In the normalized envelope notation above, start (t,a,b)=(1,0,0), iterate n−1 times, then

    Δ_n = 2S / √((t+C)² + S² b²).

An extremizing pair consists of a common repeating ++−− prefix of length n−1 followed by opposite signs. This gives the exact guaranteed additive error radius Δ_n/2 (strict inequality for guaranteed unique decoding). At n=4 and h=1/√2 the squared minimum is 8/2665.

**Last-sheet pairs.** Reverse the whole transfer product by transposition to evaluate its top left entry. Now the two choices for the original last sheet act on the same reversed prefix Stokes vector T,X,Y. Their normalized squared denominators are (CT±SX+1)/2. The product is

    ((CT+1)²−S²X²)/4 = ((T+C)²+S²Y²)/4

by the flux invariant. The determinant magnitude between the two first columns is S, since it is already S for the two opposite single sheets and the common prefix has unit determinant. Dividing by the product of denominator magnitudes gives the distance. The positive envelope maximizes T and |Y| simultaneously, yielding the claimed formula among such pairs.

**Earlier disagreement cannot win.** Write m≤n−2 for the shared prefix length and u,v for the suffix reflections. Set U=2(Re u,Im u)/(1+|u|²), and likewise V. Both vectors have length at most one, and their first coordinates differ by at least √2. Hence |U+V|≤√2 by the parallelogram identity. Also

    |u−v| ≥ (2+|u|²+|v|²)/(2√2)
           ≥ √((1+|u|²)(1+|v|²))/√2.

For prefix first row A,B, the quantity |A+Bu|²/(1+|u|²) equals (T + L·U + (1−|u|²)/(1+|u|²))/2 where T=|A|²+|B|²≤t_m and |L|=2|AB|. The final term must be retained. By arithmetic-geometric mean, the geometric mean of this quantity and its v counterpart is at most (t_m+√(t_m²−1)/√2+1)/2. Thus the output distance is at least √2/(t_m+√(t_m²−1)/√2+1).

For t_m≥3 the denominator here is at most (1+1/√2+1/3)t_m. Meanwhile t_{n−1}≥Ct_m and b_{n−1}≥St_m, so the exhibited pair has distance at most 2S/(√(C²+S⁴)t_m). Since C²/S²+S²≥9 for C≥3 and √2(1+1/√2+1/3)<3, this is strictly smaller. For m=0 the lower bound is 1/√2 while the exhibited distance is at most 2/3. This covers all earlier disagreements.

The limiting scaled squared distance is S²/(1+S²β²), where β=lim b_m/t_m=S/(Λ−C/Λ) follows from the envelope eigenvector. At the threshold the result agrees with the 96-trit calculation above.

Run `python3 -B sharp.py > sharp.log` using distances.py (exact coordinate sweep from nearest.py) and critical.py. Exhaustive closest-pair checks through 13 sheets agree. The first draft of the test omitted the normalization of the two suffix denominators, returning a squared distance four times too small at n=1. The determinant calculation gives the corrected numerator 4S²=32 at threshold. In critical.py the stored b is divided by √2, so the denominator uses 16 times its square.

### Attaining the optimal noise radius in linear many steps

A decoder need only peel the first n−1 signs from the noisy reading by the exact sign rule above, then choose the nearer of the two remaining complete predictions **in the original measurement plane**. This takes O(n) arithmetic operations with growing operand sizes. It succeeds for every complex perturbation of magnitude less than Δ_n/2.

To see why, consider the decision boundary at any correct prefix m≤n−2. Before the prefix transformation it is the imaginary axis including infinity. For true suffix u and a boundary point v, use unit sphere coordinates

    W(u)=(2 Re u, 2 Im u, 1−|u|²)/(1+|u|²).

Their angle is at least π/4 by the first coordinate. Thus |u−v|/√((1+|u|²)(1+|v|²))≥sin(π/8) by the chord identity, and |W(u)+W(v)|≤2cos(π/8). These formulas extend by limits. In the preceding denominator argument the full three-dimensional coefficient vector (L,1) has norm T. Consequently distance to the transformed boundary is at least

    2 sin(π/8) / (t_m (1+cos(π/8))) = 2 tan(π/16)/t_m > 1/(3t_m).

The last inequality also follows from tan x>x and π>3. The exhibited last-sheet pair has half-distance at most 1/(3t_m). Hence the noisy observation cannot cross any early decision boundary, including an inverse pole. Induction gives the correct prefix. The last two predictions are separated by at least Δ_n. At equality of noise radius the closest-pair midpoint is ambiguous for every algorithm.

Run `python3 -B optimal.py > optimal.log`. At threshold, use scaled coordinate √2r to eliminate irrational arithmetic. Each inverse acts on the observed numerator and denominator. A simultaneous prefix matrix tracks the final projective denominator to compare original-plane distances exactly. The test takes both members of an extremizing pair at lengths 1,2,3,4,10,100,1000 and four directions of noise with magnitude 999/1000 times the optimal radius. All 56 decodes returned the original signs.

## Unknown length changes the closest pair

For lengths 0 through N, including empty, the exact minimum distance is

    E_N = √((C−1)/(2 H_{N−1} H_N)),  N≥1,

with the same normalized H and h≥1/√2. A length-N repeating ++−− stack and its truncation to N−1 attain it. The two prefixes maximize H simultaneously because all sign sequences with x[j+2]=−x[j] remain of this form on reversal.

For the derivation, the determinant of two normalized amplitude columns is unchanged on removing their common prefix. The absolute value of their reflection difference is the remaining absolute determinant divided by the original product of first-component magnitudes. To see that every nonempty suffix has T≥C, start with T=C after one sheet and note that CT−S√(T²−1)/√2 is increasing for T≥C and ≥C there (use C≥3). Hence if one suffix is empty, the determinant is at least √((C−1)/2), exactly so for one sheet against empty. If both begin with opposite signs, then their reflection separation is ≥1/√2, and their column denominators each have magnitude ≥√((C+1)/2). Thus their determinant is at least (C+1)/(2√2)≥√((C−1)/2). For unequal lengths the original denominator product cannot exceed √(H_{N−1} H_N), giving the bound.

For equal lengths n the exact Δ_n formula is decreasing with n by the nonnegative envelope recurrence. Moreover, with t,a,b after N−1 steps, t²−a²−b²=1 gives (t+C)²+S² b²≤(Ct+1)². Consequently

    E_N²/Δ_N² ≤ (Ct+1)²/[2(C+1)(t+1)(Ct+Sa+1)] < 1/2.

So the closest pair has unequal lengths. To decode inside E_N/2, before each step test whether the current prefix alone predicts the measurement to within that radius. If so, stop. Otherwise continue using the sign test through prefix length N−2. Its decision boundary argument works for all nonempty suffixes with this shorter noise budget. With one slot left after the stopping test, compare both possible continuations in the measurement plane.

Run `python3 -B variable.py > variable.log`. At threshold E_N²=1/(H_{N−1}H_N). Exact exhaustive comparisons for N=1 through 12 include all shorter lengths. For example N=4 gives 1/1170. Both members of closest pairs at N=1,2,3,10,100,1000 decoded correctly with four directions of perturbation at 99.9% of the sharp radius.

## Graded mirrors and optimal design

The formulas extend to an arbitrary known sequence of strengths 1/√2≤h_j<1 in physical order from the input. A shorter stack uses the indicated initial segment. Set C_j,S_j by h_j. Run the same envelope from the input in index order using C_j,S_j at update j. This is the Stokes computation for the reversed stack, whose transmission denominator is unchanged. Write t,a,b for the envelope after N−1 updates, H_j=(t_j+1)/2 and C,S for the **last** sheet. Then

    Δ_N² = 4 / [b²+(t+C)²/(C²−1)],
    E_N² = 2(C−1) / [(t+1)(Ct+Sa+1)].

The same closest pairs and decoders work, with each step using its own calibrated h. This covers known and unknown length. In particular the optimum for independent strength intervals above threshold is achieved by **weakest permitted earlier mirrors and strongest permitted last mirror**. Indeed the envelope is coordinatewise nondecreasing in every earlier strength. For the last strength, (t+C)/√(C²−1) is strictly decreasing, and (Ct+Sa+1)/(C−1)=t+(t+1)/(C−1)+a√((C+1)/(C−1)) is also strictly decreasing. This concerns discrimination under amplitude error at the chosen phase.

### Why the extremizers persist

All sign cone and envelope arguments are stepwise, including the last-sheet determinant and its comparison E_N²/Δ_N²<1/2. For any shared prefix m≤N−2, the final pair has half-distance at most 1/b≤1/(√8 t_m) because the penultimate update alone gives b≥√8 t_m. This is smaller than 2 tan(π/16)/t_m (use 2 tan(π/16)>π/8). Each suffix with opposite first sign lies on the other side of the transformed decision circle, so the chord between the two measurements crosses it. Each endpoint has at least the stated boundary margin. Thus no earlier sign split is closer, even for unequal nonempty suffix lengths.

To check early termination against a continuation, every nonempty suffix has T≥3. The induction uses the fact that for T≥3, CT−S√(T²−1)/√2≥C since T−√(T²−1)/√2≥1. Hence its reflection u has |u|≥1/√2. Its distance from empty after the prefix map is

    |u|/(|A| |A+Bu|) ≥ (√2−1)/H_m.

Meanwhile E_N²≤2/[(t+1)t], with t≥3 t_m, so E_N H_m≤1/√6<√2−1. The bound follows from (t_m+1)²≤t_m(3t_m+1) for t_m≥1. At m=N−1 only one extra sheet is possible, and maximizing the denominator product still gives E_N. Thus the stopping rule also remains optimal.

Reproduce with `python3 -B graded.py > graded.log` and `python3 -B graded_stop.py > graded_stop.log`. Every schedule with strengths chosen independently from {5/7,99/100} was checked by exact Gaussian integer enumeration through N=8 for known length (510 schedules), and N=7 for all lengths together (254 schedules). All predicted squared distances matched the closest-pair sweep.

## Arbitrary phases and irregular gaps

Let δ be the distance of the round-trip phase angle φ to π times the integers, 0≤δ≤π/2. For uniform h and gap, **uniform first-sign separation holds exactly when h≥cos(δ/2)**. Thus a quarter turn modulo π uniquely minimizes the critical strength. This optimizes the onset of the sign rule. Optimal finite-length resolution is a different objective.

For necessity, a uniform repeated cell with determinant one has absolute trace 2|cos(φ/2)|/√(1−h²). Replacing z by −z gives the corresponding sine, and is equivalent to alternating signs since negating an entire suffix negates its reflection. Below threshold one trace is strictly less than 2. Its powers return arbitrarily close to identity as before. Opposite first signs therefore have no positive uniform separation.

For sufficiency take α=δ/2>0, and allow calibrated phases φ_j with distance at least 2α from π times the integers and strengths h_j≥cos α. The transverse Stokes vector is 2r/(1+|r|²) as a complex number. After each sheet its real part in the signed direction is at least c=cos α. Indeed, before mixing the gap rotates the next suffix vector, whose angle is within α of the real axis modulo π and length ≤1. Consequently its real component has absolute value ≤c. For an empty suffix it is zero. Mixing yields signed real component at least (S−Cc)/(C−Sc)≥c because S/C≥2c/(1+c²). This gives the induction and the same sign-decoding margin. Also T≥C_min=(1+c²)/(1−c²) on all nonempty suffixes since CT−Sc√(T²−1)≥C for T≥C_min. The first sheet alone has T=C.

### Closest-pair reduction without periodicity

For N fixed, only compare the two final signs behind each prefix. For lengths 0..N compare each length-(N−1) prefix to its two one-sheet extensions. These reductions remain exact under the preceding irregular-gap assumptions. The maximizing prefix need no longer be period four. The following argument gives the reduction without requiring an envelope optimizer.

For any prefix in physical order compute the reversed stack by successive prepending, with the appropriate gap rotation before each appended sheet in physical order. Its T equals that of the original by transposition. Before the final sheet denote its rotated coordinates by T,X,Y where X is the real component in unnormalized Stokes units. The last-pair distance remains 2S/√((T+C)²+S²Y²). The nearer truncation distance squared for this prefix is 2(C−1)/[(T+1)(CT+S|X|+1)], less than half the squared pair distance by the same comparison as above.

Fix an arbitrary common prefix m≤N−2 with value T_m. Continue to N−2 choosing each sign to make T grow by at least C_j. Choose the penultimate sign to maximize |Y| after the last gap. The difference between the two possible Y values has magnitude 2 S_{N−1} T_{N−2} |sin φ_{N−1}|, since before the rotation only the real coordinate changes with sign. Thus

    |Y| ≥ T_m · 2c sin(2α)/(1−c²) ≥ √8 T_m.

This constructs a last-sheet pair of half-distance ≤1/(√8 T_m), smaller than the transformed boundary margin 2 tan(π/16)/T_m, which used only the cone. No earlier disagreement with both suffixes nonempty can attain the minimum. For an earlier stop choose instead the growth-maximizing penultimate sign, obtaining T≥3T_m. Its available truncation distance is ≤√(2/[(T+1)T]), and multiplying by (T_m+1)/2 gives ≤1/√6. The early-stop lower bound √2−1 in those units still applies. Thus all earlier stops are excluded as well. The sign decoder and stopping test remain optimal given the radius. Finding that radius by the stated prefix search can take exponentially many cases.

Run `python3 -B irregular.py > irregular.log`. Seed 104 selects 70 schedules through length eight. Strengths are 9/10,11/12,99/100 and z=g/conj(g) with g from 1+i,2+i,1+2i,3−2i. Each schedule satisfies the common bound since c≤2/√5. Independent all-pair sweeps verified both reductions.

### Phase scan

Run `python3 -B angle.py > angle.log`. For h=3/4 and z=(30+ki)/(30−ki), 0≤k≤30, the maximizing grid indices for lengths 2..10 were 5,3,24,30,25,30,26,30,26 (largest index on ties). At length ten k=26 raises squared minimum distance by a factor between 1.137110 and 1.137111 relative to z=i. This grid includes phases outside the cone regime. The parity pattern at lengths 4..10 motivates studying the optimum over continuous phase.

## Continuous phase design solved for ten mirrors

For ten equal sheets with amplitude h=4/5 and known length, the optimal common round-trip phase maximizes the minimum distance over all 1,024 sign words. Up to conjugation and alternating-sign symmetry its unique optimum is

    0.127690372850092035918564930801 < |cos φ| < 0.127690372850092035918564930802.

There the squared minimum distance lies in [0.0000000000005876421337837104565784023161, 0.0000000000005876421337837104565784023162]. Relative to z=i the squared gain lies in [1.11141176556460807755,1.11141176556460807756]. Thus the phase minimizing the sign threshold need not maximize noise tolerance.

### Global certificate

Let x=cos φ in [0,1], using the symmetries above. For a nine-sign prefix w let P_w(x) be the product of squared magnitudes of the two upper-left transfer entries obtained by appending + or −. Use integer sheets [[5,4s],[4s,5]] and gap diag(1,z). For polynomials A,B of the current top row, each append updates them to (5A+4szB,4sA+5zB). To evaluate |A|² as a polynomial, multiply the lag-j autocorrelation by 2 cos(jφ) for j>0 and add the zero-lag term. The last-split squared distance is 40²·9^18/P_w from the column determinant. At any phase the minimum over all pairs is bounded above by this constant divided by max P_w. Equality holds in the sign regime x≤7/25 by the irregular-gap theorem.

The two active prefixes are A=`+--++--++` and B=`++---++--`. Their polynomials cross once on [127,128]/1000. There P_A strictly decreases and P_B strictly increases. At the crossing the other 254 polynomials are strictly smaller. On the complement it suffices to exhibit one polynomial above the crossing value per interval. The witnesses from certify.log are A on [0,127]/1000, `++--+++--` on [128,346]/1000 and `+++++++++` on [346,1000]/1000. This certifies global optimality even outside the sign regime.

All sign assertions use positive coefficients after substituting x=(l+rt)/(d(1+t)) and clearing denominators for t≥0. This includes endpoints via constant and leading coefficients. The first check failed when it asked for A to dominate every inactive prefix on the entire coarse bracket. It suffices at the crossing, isolated to a width of 10^(−11). An initial exterior test also failed at a shared endpoint by using a strict comparison against that endpoint itself. The corrected bound uses the left edge of the narrow bracket. Finally 160 bisections and samcalc 160-trit interval evaluation give the displayed bounds.

Run `python3 -B plan.py > plan.log` (initial 1,001-point scan) and `python3 -B certify.py > certify.log` (certificate). Earlier exploratory design.log came from design.py scan(10,J(30,k)) for k=17..30. Its integer display after multiplication by 2^30 rounded every squared separation to zero, while the prefix identities remained useful.

## Packing-rate recovery with a rational taper

**A single complex reading at m+4 fractional bits per component recovers every sign word of every length from zero through N, where m=ceil(N/2).** One fixed sequence of sheet magnitudes works for every N. This design attains the disk-packing exponent for the full nonlinear transfer law. It changes the earlier design constraints by allowing the mirrors to become progressively weaker. Magnitudes, reference plane and gap phases are calibrated. The required dynamic range in sheet magnitudes grows as 2^m. These are mathematical design predictions, with explicitly bounded complex measurement error.

Use z=i. At positions 2k and 2k+1, starting from zero, choose

    t_k = 2^(−k)/10,     h_k = t_k/(1−16 t_k²).

Thus the first two pairs have strengths 5/42 and 5/96. In the single-scattering approximation the two signs of each pair encode binary digits on orthogonal axes. The cubic excess h_k−t_k reserves space for internal reflections. The encoder remains the actual lossless sheet model, with suffixes related by

    r_j = (x_j h + i r_{j+1})/(1+i x_j h r_{j+1}),    r_length=0.

**Uniform margin lemma.** Every nonempty suffix satisfies x_j Re r_j ≥ g=2^(−m)/5. To see this let h=h_k at its first sheet. Each later pair's strength is at most half that of the previous pair. For any suffix, |r| is at most the sum of its strengths by disk addition (the maximum for a fixed next modulus s is (h+s)/(1+hs)). Hence every |r|≤4h_0=10/21.

Compare r_{j+1} to the sum of its single reflections with successive powers of i. At a sheet of strength f the exact defect from the linear recurrence is −i x f r_next r_current. In a complete pair the two defects are bounded respectively by 12f³ and 6f³ using tail sums 4f,3f,2f. For the suffix starting just after j, even if a second sheet at strength h remains, total defect is at most

    6h³ + 18h³ Σ_{l≥1} 8^(−l) = (60/7)h³.

Only every other term of that linear sum contributes to the imaginary component, so |Im r_{j+1}|≤Σ_{l=k+1}^{m−1}h_l+(60/7)h³. The geometric t terms leave margin t_{m−1}=g, while e_k=h_k−t_k=16 t_k³/(1−16t_k²) decreases by at least a factor of eight per pair. Therefore

    h−|Im r_{j+1}| ≥ g+(6/7)e_k−(60/7)h³ ≥ g,

since 96(1−16 t_k²)²≥60. Finally Re[(h+v)/(1+hv)]≥(h+Re v)/(1+h Re v) for |v|<1 (subtract to obtain a nonnegative multiple of (Im v)²). Apply at v=i x_j r_{j+1}. Monotonicity in Re v gives the asserted margin.

**Separation and decoding.** A shared prefix is a disk automorphism F. For any u,v in the disk,

    |F(u)−F(v)|/|u−v| = √[(1−|F(u)|²)(1−|F(v)|²)/((1−|u|²)(1−|v|²))].

This follows by cancellation in the determinant-one formula. Distinct equal-length readings are separated by at least 2g(1−(10/21)²), and arbitrary lengths by at least g(1−(10/21)²). At a first disagreement compare opposite signed real parts or a nonempty suffix with zero.

Given total complex error ≤2^(−m)/16, invert each identified prefix on the noisy reading. The true and noisy full readings have modulus ≤10/21+1/32<3/5. By the identity the current suffix error is at most (25/16)·2^(−m)/16 < g/2. Stop at modulus below g/2, otherwise read the real sign and apply the inverse. Rounding components to nearest multiples of 2^(−m−4) has complex error at most √2·2^(−m−5). Other sources of error must fit in the stated total. There are at most N inverse steps.

**Optimal exponent.** Any 2^N complex readings in the unit disk with minimum separation d admit disjoint open radius d/2 disks inside radius 1+d/2, forcing d≤2/(2^(N/2)−1). Also a grid with b fractional bits in the containing square has at most (2^(b+1)+1)² points, so exact discrimination takes b≥log₂(2^(N/2)−1)−1. The construction attains the optimum scaling within a constant number of bits, even allowing unknown length.

Run `python3 -B taper.py > taper.log`. Exhaustive even lengths 2–12 gave 2^n times minimum squared separation from 0.220287… down to 0.132739… . The exact forward experiment then rounded both components and decoded lengths N,N−1,N/2,0 for N=20,100,256,512. For example with N=20 the two integers (2086,−2029) divided by 16384 recover the 20 signs x_j=(−1)^popcount(j). Changing the second integer to −2032 recovers its 19-sheet prefix. The 512 case used 260 fractional bits per component. The script uses Gaussian integers for forward and inverse maps, exact Fraction rounding and 96-trit displays.

## Two binary terms suffice per strength

A second design uses a known length cap N, m=ceil(N/2), D=2^(m+3). Both **programmed magnitudes and measured components** use only m+3 fractional bits. At pair k use

    h_k = 2^(−k−3) + 2^(−3k−5) · 1{3k+5≤m+3}.

Keep z=i and allow any length through N. Round each measured component to nearest 1/D. Before peeling, test whether the original measurement is within √2/(2D) of the current prefix-only prediction. If so stop. Otherwise peel by real sign. Thus at N=512 259 fractional bits per measured component suffice.

### Guard and rounding proof

Write t=2^(−k−3). Where retained, the correction is 16t³. The excess over all later corrections is at least (96/7)t³. The remaining same-pair sheet has strength at most 5t/4, and the sum beyond it is at most 17t/8 since the next strength is at most 17t/32. Thus its defect contributes at most (5/4)(17/8)(27/8)t³. All later pairs contribute at most (18/7)(17/16)³t³ by the preceding tail calculation. The excess after paying both is at least (23871/14336)t³. If the correction is omitted then all subsequent corrections vanish and t³≤2^(−m)/256. The earlier defect bound costs at most (60/7)t³. In either case the signed real margin is at least

    g = (1/4−60/(7·256)) 2^(−m) = (97/448) 2^(−m).

All full readings have modulus <0.41. For a short exact check, bound the tail starting at k=4 by R=2(2^(−6)+1/(28·8⁴)) from summing the untruncated strengths. Its normalized Stokes coordinates are bounded by ((1+R²)/(1−R²),2R/(1−R²),2R/(1−R²)). Apply the positive envelope twice per pair for k=3,2,1,0 in that order with both terms retained. Missing terminal sheets can be included for this bound by starting their suffix at zero reflection (the identity gaps preserve zero). The resulting (t_envelope−1)/(t_envelope+1) is below 0.41² by exact integer comparison in dyadic.py. For a missing sheet, the zero state is componentwise dominated by the envelope at that step.

Now (1−0.41²)g>√2/D. Thus prefix-only and any continuation have disjoint measurement neighborhoods. The noisy full reading has modulus <0.46, and inverse-prefix error is at most √2/[2D(1−0.46²)]<g. All nonterminal signs are therefore correct.

Run `python3 -B dyadic.py > dyadic.log`. At each N=1..11 the decoder covered all 2^(N+1)−1 words including empty. Bit-count parity tests also passed at 64,128,256,512. At N=64 the integer pair (5823135865,−5549346057) on grid 2^(−35) recovers the entire word.

### Why a correction matters

Run `python3 -B bare.py > bare.log`. With paired strengths 2^(−k)/10 alone, take x_0=+1, x_{2k}=(−1)^(k+1) for k≥1, x_{2k+1}=(−1)^k u_{k mod 8}, u=(−,+,+,+,+,+,+,+). At length 16 the true real reflection lies in [−0.000039206521,−0.000039206520]. The real-sign decoder would take the wrong first sign. This is a sign error. The calculation does not identify a second stack with the same reading. The 256-pattern search also recorded lengths 24,32,40.

## Trading precision for frequencies

**512 signs from 32 complex readings at 18 fractional bits per component.** Assume a nondispersive model with equal gaps and calibrated frequency-independent sheet magnitudes. Use all M round-trip phases z satisfying z^M=i. Let m=ceil(N/(2M)). For block k of 2M consecutive sheets, starting at zero, use

    t=2^(−k)/(32M),     h=t+256 M²t³.

Read each complex reflection on a component grid of spacing 1/D, D=32M·2^m, with nearest rounding. The decoder recovers every word of length ≤N. Equivalently b=m+ceil(log₂ M)+5 fractional bits suffice on a binary grid. For fixed M the leading bit cost N/(2M) is necessary by counting at most (2^(b+1)+1)^(2M) possible grid outputs.

### Why the echoes do not spoil the frequency average

Use polynomials with complex coefficients reduced modulo z^M−i. Evaluation at the M chosen phases identifies this ring with vectors of readings. Multiplication by z rotates the coefficients with a factor i at wraparound, so the coefficient one-norm is submultiplicative and the infinity norm of a product is at most either factor's one-norm times the other's infinity norm. The mean of the M evaluations gives the constant coefficient.

The suffix recursion r_j=(x_j h+z r_next)/(1+x_j h z r_next) is now a ring identity. For a suffix beginning in block k the sum S of remaining strengths is at most 5Mt≤5/32. Its coefficient one-norm is at most (9/8)S. Indeed for f followed by remaining sum s the inductive bound is (f+cs)/(1−cfs)≤c(f+s), c=9/8, since c²s(f+s)≤c−1. This also justifies inversion by geometric series in the ring.

Let U be the maximum coefficient infinity norm over this suffix and all later suffixes. For any such suffix its linear single-reflection sum has coefficient infinity norm ≤4h≤5t because each block places at most two terms at each coefficient. The exact defect at each step is −x_j f z r_next r_j. After summing rotated defects, the infinity error is ≤cS²U. Thus U≤5t/(1−cS²) and the error is at most

    [5·(9/8)·25/(1−(9/8)·25/1024)] M² t³ < (6/7)·256 M² t³.

In the real part of the constant coefficient only offsets divisible by 2M contribute to the linear term. The signed leading term minus all later possible contributions is at least 2^(−m)/(16M)+(6/7)·256 M²t³ by geometric summation. The full signed real mean is therefore at least 2/D. For empty suffix it is zero.

Each true reading has modulus ≤5/32. Rounding gives error ≤√2/(2D). The noisy readings stay inside radius 1/4, so the inverse-prefix disk identity gives suffix error ≤(16/15)√2/(2D)<1/D at each frequency. Stop when the absolute real mean is below 1/D, otherwise take its sign and peel at every frequency. This argument permits any M≥1. For odd N or incomplete blocks the unused terms only decrease the adverse tail bound.

### Explicit example and arithmetic

For M=2, N=32 choose the phases exp(iπ/4) and exp(5iπ/4). The readings (−141−341i)/16384 and (823−340i)/16384 yield the bit-count parity signs x_j=(−1)^popcount(j), j=0..31. The first sign is positive because their mean has real numerator 341, above 1. The 31-sheet truncation gives (−140−343i,821−339i)/16384.

Run `python3 -B multi.py > multi.log`. For powers of two the script obtains phases by nested half-angle roots in 96-trit TernaryBall and GaussianBall. To avoid repeatedly rotating intervals, propagate y_j=z^j r_j in the input frame. With u=x_j h z^j the forward map is (y_next+u)/(1+conj(u)y_next), and the inverse replaces u by −u. Each grid rounding is checked at both enclosure endpoints and every sign or stop is forced by an interval inequality. All 15 tests passed at M=2,4,8,16,32 with N=16M and actual lengths N,N−1,N/2. The model uses calibrated readings. Finite bandwidth, dispersion and fabrication variation would require their own error budgets.

## More than two states, including transparent sites

Allow a known grid of N positions and q≥2 signed amplitudes per site. Let L=ceil(√(q−1)), m=ceil(N/(2M)). In block k set

    t=q^(−k)/(32ML),    h=t+256(q−1)M²t³,
    sheet reflection = d h/(q−1),    d∈{1−q,3−q,…,q−1},
    D=64ML(q−1)q^(m−1).

Use the same M phases. Round to component spacing ≤1/D. At each step choose the nearest candidate amplitude to the real frequency mean and peel it. For odd q this recovers empty sites (d=0) inside the stack. A trailing empty site cannot be distinguished from an absent terminal slot, so the target is the padded array.

Here h≤5t/4. All coefficient norm and defect estimates above still apply because successive blocks decay at least by halves. The linear contribution of all later blocks to the real mean is at most Σ_{l>k} h_l. Its distance from the nearest decision boundary is at least

    h/(q−1) − Σ_{l>k} h_l ≥ 2/D + [1−(q−1)/(q³−1)]·256 M² t³.

The bracket is ≥6/7. Hence after multiple reflections the margin is still ≥2/D. The same inverse error argument gives correct decoding. Grid counting requires at least N log₂(q)/(2M)−O(1) fractional bits for fixed M,q, so the leading precision rate is attained.

Run `python3 -B alphabet_run.py > alphabet_run.log`. Seed 116, 100 trits, q=3,4,5,9,16, M=2,8,32, N=16M. All 15 cases had forced rounding and unambiguous decisions. At N=512 the respective bit counts per component were 25,28,31,38,45.

## Joint fabrication and measurement tolerance

For the preceding multifrequency designs include independent deterministic errors. At each frequency let ε_j bound the absolute error in the signed sheet amplitude at zero-based position j, and η_j the absolute accumulated round-trip phase error there in radians. Let W=Σ(ε_j+h_j η_j) using the block maximum h_j. Let ν bound additive complex measurement noise before nearest rounding. A sufficient condition is

    (4/3) W + ν ≤ 1/(5D).

Indeed in the input frame each parameter u_j changes by at most ε_j+h_j η_j using unit-circle chord length. The sum of magnitudes in any hybrid of actual and ideal parameters is at most 5/32+W<1/5. All partial reflections then lie within radius 1/5. For F_u(y)=(u+y)/(1+conj(u)y), subtracting the two fractions gives

    |F_u(y)−F_v(y)| ≤ (1+3/25)/(1−1/25)² · |u−v|.

Any earlier prefix magnifies this by at most 25/24 from the disk identity. The product is below 4/3. Telescope one sheet at a time. Including rounding and inverse-prefix propagation gives suffix error at most (16/15)(1/5+√2/2)/D<1/D, sufficient even for termination. This models lossless amplitude and phase errors. Absorption and unmodeled modes are outside the calculation.

At N=512, M=32 binary, D=262144, the joint choice ε_j=2^(−31), per-gap round-trip phase error ≤2^(−26) radians (η_j=j·2^(−26)), ν=0 uses 38073051475/51539607552 of the pre-rounding error budget. Run `python3 -B tolerance.py > tolerance.log`. The bounds are sufficient, with no statistical independence assumption.

## Recovering the stack with power detectors

Raw intensity loses global sign. With two calibrated reference settings, **64 scalar power readings rounded to 21 fractional bits recover every binary stack up to length 512** using the preceding 32-frequency taper. The ternary 512-slot design uses 28 bits per power. This assumes ideal lossless reference settings and the preceding weak-stack model. It is a measurement design with simulated readings.

At each frequency measure I_a=|(r+a)/(1+conj(a)r)|² for a=1/2 and i/2. A known half-amplitude reflector plus a switchable phase before the unknown stack realizes these power laws (a global output phase has no effect). Known reference layers also appear in [Retrieval of phase information in neutron reflectometry](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.52.10831). Here the small-reflection bound selects a quadratic branch directly.

Define V=2(Re r, Im r)/(1−|r|²), T=√(1+|V|²), and w_j=(3/4)(1+I_j)/(1−I_j). Direct substitution gives w=V+kT(1,1), k=5/4. Set b=k(w_1+w_2), c=1+|w|², A=2k²−1. Recover

    T=(b−√(b²−Ac))/A,   V=w−kT(1,1),   r=(V_1+iV_2)/(1+T).

### Exact branch limit

On the disk |r|≤ρ the two powers are jointly injective exactly for ρ≤(5−√17)/(2√2). In V coordinates the component perpendicular to (1,1) is unchanged. At fixed perpendicular component v, the parallel component maps by u↦u+√2 k √(1+u²+v²). Its derivative is nonnegative until the disk includes a point with −u/T>1/(√2 k). The most negative normalized projection is −2ρ/(1+ρ²). At equality the derivative vanishes only at a boundary point and injectivity persists. Beyond equality the diameter v=0 straddles a strict minimum, producing equal powers on opposite sides. The increasing branch has A T−b=−T−k(V_1+V_2)<0 in the interior and hence uses the smaller root.

### Three extra fractional bits suffice

Use B=ceil(log₂ D)+3 fractional bits for each power. Component error is at most 1/(16D), D≥64. For |r|≤5/32, true and rounded powers are below 0.4 by disk addition. Thus each transform I↦(3/4)(1+I)/(1−I) has derivative below 9/2. The Euclidean w error is <0.4/D. Since |V|<0.321, the radius 1.1/D ball around V lies inside |V|<0.35. There the fixed-point map V↦w_measured−k√(1+|V|²)(1,1) has Lipschitz constant below 0.62 and maps the ball into itself by 0.4+0.62·1.1<1.1. Its fixed point uses the same smaller root. The radial map V↦V/(1+√(1+|V|²)) has operator derivative norm ≤1/2, giving complex error ≤0.55/D. This fits the peeling budget.

Run `python3 -B power.py > power.log`. Seed 519, 112 trits, M=2,8,32 with N=16M. Full binary, one-short binary and full ternary arrays all decoded. Every detector rounding, inverse square root and decision used outward intervals. This test includes rounding at the detector and no additional fabrication error.

## Missing and corrupted frequencies

**Any 31 of 32 frequencies can recover 496 signs at 20 fractional bits per component.** The construction reserves transparent sites or equivalently increases selected gap lengths. More generally choose 1≤K≤M. Place symbol j (zero-based) at physical position

    p_j=M floor(j/K)+(j mod K).

Each group of M sites has K active places and M−K transparent places. Work in the input frame so the linear suffix occupies only coefficient indices 0..K−1 modulo z^M−i, regardless of the amount already peeled. Nonlinear echoes can occupy all indices.

Let F be the unnormalized M by M matrix F_{lj}=z_l^j over the chosen M roots of i. For each K-row subset J, let P_J be the inverse of its first K columns restricted to J. This inverse exists by Vandermonde. Choose an integer B≥1 bounding both maximum absolute row sums of P_J and P_J F[J,:] for every J. This is finite and depends only on M,K. The first norm controls measurement error, the second controls nonlinear coefficient leakage. For a simple universal bound when M≥2 take B=ceil(MK (M/2)^(K−1)) because each Lagrange basis numerator has coefficient sum ≤2^(K−1), with denominator magnitude ≥(4/M)^(K−1) by the minimum root separation. For full observations B=1.

Use m=ceil(N/(2K)), L=ceil(√B), and in logical block k of 2K symbols set

    t=2^(−k)/(32ML),   h=t+256 B M² t³,   D=32MLB·2^m.

Round components to nearest 1/D or finer. Apply P_J to surviving input-frame suffix readings, choose coefficient j mod K, rotate back by i^(−floor(j/K)), and inspect the real part. Stop below B/D in absolute value, otherwise use the sign and peel.

The multifrequency defect estimate carries over because rotations by powers of z are isometries of the coefficient norms, every block has at most two first-order contributions per residue, and 2K≤2M. Thus the earlier defect bound multiplied by B fits inside (6/7)·256B M²t³. The projected linear term has signed real margin at least 2B/D plus this guard. The surviving suffix measurement errors contribute less than B/D after projection, so any K readings suffice.

With e arbitrary missing readings and at most f arbitrary incorrect complex readings among the rest, choose K=M−e−2f≥1. Decode each K-subset (discard invalid branches), then retain a candidate whose forward predictions agree with all but f available readings within the component error limits. The true word occurs because at least K readings are clean. Any two accepted words agree with the observations on at least K common tones and hence coincide by the preceding decoder. Conversely arbitrary correction needs distinct words to differ on at least e+2f+1 tones, since otherwise erasing e disagreements and splitting the remainder can create an ambiguous received array. Therefore every K-coordinate projection must distinguish all words, forcing at least N/(2K)−O(1) fractional bits. For fixed M,e,f this leading coefficient is attained. Subset enumeration can be expensive for large error budgets.

### One missing tone has a simple decoder

Take K=M−1, B=2. If tone l is absent, the recovered coefficient j is the complete inverse Fourier coefficient j minus z_l^(M−1−j) times coefficient M−1. The absent sample has zero combined weight. Thus both required row sums are at most 2. The same formulas apply to the actual nonlinear readings with the leakage bound above.

Run `python3 -B erase.py > erase.log`. At 100 trits all single erasures were tested for M=4,8,16,32 with N=16(M−1) and length N or N−1. The script shares the correctly decoded prefix across all erasure cases after checking every branch forces the same decision. Although it computes two full sums for efficiency, cancellation makes the erased input algebraically irrelevant. At M=32 this yielded 496 or 495 signs from any 31 tones on a 20-fractional-bit grid. The general arbitrary-corruption statement follows by the intersection argument.

## A Fourier extremum from quantum cohomology

This part applies to general Fourier sampling independently of the reflector model. Among square submatrices of the M-point Fourier matrix with K consecutive columns and any K rows, **cyclically consecutive rows maximize every product of the largest singular values of the inverse**. For the largest inverse singular value the maximum is strict outside cyclic intervals when 1<K<M−1. The result below uses the Schur inequality in [Rietsch, Quantum Cohomology of Grassmannians and Total Positivity, Proposition 11.1 and Remark 11.2](https://arxiv.org/pdf/math/0112022#page=23). For prior bounds on contiguous submatrices see [Barnett](https://arxiv.org/abs/2004.09643).

In this section a star on a matrix denotes conjugate transpose. Use F_{lj}=z_l^j, z_l^M=i, j=0..M−1. Rotating the common node phase and translating the column block only multiply rows or columns by unit scalars. For K selected rows J write F[J,:]=[V W], P=V^(−1), A=PW, r=M−K. Let 0 denote the consecutive-row comparison case. Then

    P F[J,:]=[I A],       M PP* = I + AA*.

### Minor dominance including its signs

Any order-d minor of A, with rows U⊂{0,…,K−1} and columns indexed by L⊂{K,…,M−1}, is the ratio det(V with columns U replaced in order by columns L)/det V. This follows by multiplying by P. Sort the exponents. The sorting sign is

    (−1)^(Σ_{u∈U}(K−1−u) − d(d−1)/2).

After sorting, dividing the alternant by its Vandermonde gives the Schur polynomial for the partition formed by reversing (e_j−j)_{j=0}^{K−1}, where e_j are the sorted exponents. This fits the K by r rectangle. Rietsch's proposition bounds its modulus on any K distinct Mth roots of unity by its value on the K consecutive roots centered around 1. The common phase to center the nodes only gives separable unit phases. Thus every minor is bounded in magnitude by its consecutive counterpart. In that centered case the sorted alternants reduce to products of positive sines divided by the reference product, so each compound matrix (matrix of all d-minors) has signs depending only on its row. This last point allows passage from individual bounds to simultaneous operator norms.

For every d≤min(K,r), the operator norm of the dth compound is therefore maximized by consecutive nodes, since taking entrywise absolute values bounds the spectral norm and row sign changes preserve it. By singular value decomposition this is the product of the largest d singular values of A. The same comparison for individual entries gives dominance for induced ℓp to ℓq norms of A, 1≤p,q≤∞. For nonconsecutive nodes the one-box partition gives strict inequality in at least one entry because the sum of K unit roots is maximal in modulus for consecutive choices by projecting onto its direction and taking the K largest cosines. All comparison entries are positive in modulus, hence the top singular value strictly drops (strict monotonicity against a positive matrix follows from its positive maximizing singular vectors).

To pass to P, write the ordered logs of singular values of A as x_i, padding by −∞ to K. Prefix sums are bounded by those for the consecutive case. This order persists after applying f(x)=log(1+exp(2x))/2. To see why, write each prefix sum Σ(x_i−t)_+ of length d as the maximum of the first j sums minus jt over 0≤j≤d. Integrate against f''(t)dt and use f(−∞)=f'(−∞)=0. By M PP*=I+AA*, subtracting log(M)/2 yields the asserted inverse result. All square V are invertible by the ordinary Vandermonde formula. The conclusion concerns inverse singular products, with no assumption about which choice maximizes the largest singular value of V itself.

### Sharp row-sum constant for missing tones

The smallest real uniform bound for both row sums used in the erasure decoder is

    B* = 1 + Σ_{b=0}^{r−1} ∏_{0≤a<r, a≠b}
            sin((K+a−j)π/M) / sin(|a−b|π/M),
    j=floor((K−1)/2).

Use its ceiling for the integer design. Indeed P=[I A]F[J,:]*/M gives ||P||∞≤||[I A]||∞. The consecutive centered entry |A_{jb}| is the Vandermonde ratio replacing exponent j by K+b. Taking the complementary exponent sets gives the displayed product because the product of chord distances from any one Mth root to all others equals M by differentiating z^M−1, so the ratios for complementary sets agree.

For clarity, put θ=π/M, x=((K−1)/2−j)θ, y_a=(a−(r−1)/2)θ. The numerator factors are cos(x+y_a). Pair b with r−1−b. Their denominators agree, and the two numerators sum to 2 cos x cos y_b times the common product excluding both. Every remaining symmetric pair contributes cos²x−sin²y_a, with any singleton contributing cos x. These are positive and nonincreasing with |x| in range. A central unpaired b also gives a symmetric product. This establishes the center-row maximum. With r fixed and M growing,

    B*−1 ~ (2M/π)^(r−1)/(r−1)!,

by replacing denominators by (π/M)^(r−1) b!(r−1−b)! and summing. For r=1 the bound is 2. For r=2 it is 1+cot(π/(2M)) for even M, 1+csc(π/(2M)) for odd M. The first calculation omitted the even-M shift of half a site and failed at M=8. The centered formula repairs it.

Run `python3 -B bands.py > bands.log`. At 144 trits the M=32 worst row sums for one through four erasures begin 2, 21.355467624987188, 208.173737839634915, 1394.273032024830396. The script also checks overlap with the independent two-erasure expression for M=8,9,16,32,128,1024.

## The small singular values of a contiguous Fourier block

For an unnormalized M-point DFT take a square K by K block of consecutive rows and columns. Write α=K/M, restricted to a compact subinterval of (0,1). Let σ_d be its dth **smallest** singular value for fixed d≥1. Define

    I(x)=∫₀ˣ log(2 sin(πt)) dt,     E=−2[I(α/2)+I((1−α)/2)].

Then as M grows,

    σ_d = 2√2 M exp(−ME) (4M/π)^(d−1)/(d−1)!
          · [1 − π(6d²−6d+7)/(24 M sin(πα)) + O_d(M^(−2))].

The implicit constant also depends on the chosen compact interval. In particular the exponential rate varies with the block fraction, but the **leading prefactors and successive ratios** after removing that exponential are independent of it. The preceding extremum makes d=1 the worst possible over arbitrary K rows. For d>1 the extremum established there is for products. At half size E=2G/π with G the alternating sum of reciprocal odd squares, by integrating the log-sine Fourier series.

### Derivation by exact compound matrices

Use the centered consecutive case above with r=M−K. Put P_n=∏_{l=1}^n 2 sin(πl/M), P_0=1, U_j=1/(P_j P_{K−1−j}), V_b=1/(P_b P_{r−1−b}). Dephase rows and columns of A. The positive matrix has entries

    |A_{jb}| = (M/2) U_j V_b / sin((K+b−j)π/M).

This is the previous product since P_{M−1}=M and P_n P_{M−1−n}=M. For increasing d-tuples of indices j,b the absolute d-minor is exactly

    (M/2)^d ∏ U_j ∏ V_b
       · ∏_{l<k} sin((j_k−j_l)π/M) sin((b_k−b_l)π/M)
       / ∏_{l,k} sin((K+b_k−j_l)π/M).

This follows by replacing all selected exponents in the Vandermonde simultaneously, so pairwise distances between two replaced columns are counted once each after cancelling the cross factors. By row rephasing these absolute minors have the compound's spectral norm.

Center the indices at (K−1)/2 and (r−1)/2 and divide deviations by √M, calling the resulting vectors u,v. Let c=cot(πα/2), s=d(d−1)/2, and Δ(u)=∏_{l<k}(u_k−u_l). For fixed d the leading kernel of the absolute compound is rank one:

    [exp(ME)/(2M)]^d (π²/M)^s
    · Δ(u) exp(−πc Σu²) · Δ(v) exp(−π Σv²/c).

The next multiplier is 1+Q(u,v)/M, with

    Q = πd(c+1/c)/12
        −(π³/6)[ c(1+c²) Σu⁴ + (1/c)(1+1/c²) Σv⁴ ]
        −(π²/6) Σ_{l<k}[(u_k−u_l)²+(v_k−v_l)²]
        +(π²/2) Σ_{l,k}(v_k−u_l)².

Here are details controlling this expansion and its norm. For x=(n+1/2)/M away from 0,1,

    log P_n = M I(x) + (log M)/2 − π cot(πx)/(24 M) + O(M^(−3)).

Split off log(2πt), use Stirling for n!, and apply Euler–Maclaurin to the smooth remainder log(sin(πt)/(πt)). Equivalently at n/M the boundary corrections are half log(2M sin(πn/M)) and π cot(πn/M)/(12M), giving the displayed midpoint form by Taylor expansion. Adding the two midpoint expansions at α/2±u/√M gives the Gaussian, quartic and constant terms of U, using I''=π cot and I''''=2π³ cot·csc² at argument πx for the trigonometric functions. Use 1/c for V. The difference sines give the negative pair term and the cross denominators are cos(π(v−u)/√M), giving the positive term.

On |u_i|,|v_i|≤M^(1/16) Taylor remainders after exponentiation are bounded by M^(−2) times a fixed polynomial in absolute coordinates times the leading Gaussian kernel (with its scalar factor). Outside this box the contribution is smaller than every inverse power after normalization. To verify this bound, note that successive weight ratios U_{j+1}/U_j=sin((K−1−j)π/M)/sin((j+1)π/M) decrease through one at the center. The log ratio as a function of j has derivative −π sin(πα)/(M sin((K−1−j)π/M) sin((j+1)π/M)), bounded above by a negative constant divided by M. Thus relative tails are Gaussian. The cross denominators cost at most a fixed power of M for fixed d. The same holds for the r weights. These estimates give the expansion in Frobenius norm relative to the rank-one leading norm with remainder O(M^(−2)).

### Normalization and first correction

Each squared vector norm is M^(d/2) times the ordered Gaussian integral to superalgebraic relative accuracy. For the needed polynomial expectations the integrands are separately symmetric and vanish at coincidences, so ordered sums equal full sums divided by d! per vector. Repeated Euler–Maclaurin for polynomial times Gaussian on the full shifted grid gives this precision. The ordered integral for u equals

    ∫_{u₁<…<u_d} Δ(u)² exp(−2πc Σu²) du
      = (2c)^(−d/2) (4πc)^(−s) ∏_{l=0}^{d−1} l!.

Indeed change monomials in the determinant to monic Gaussian orthogonal polynomials. Expanding both determinants gives the product of squared norms. Rodrigues differentiation and l integrations by parts give the lth norm (2c)^(−1/2) l!/(4πc)^l. Combine with the 1/c result to obtain the leading product of the top d singular values of A:

    [exp(ME)/(2√(2M))]^d (π/(4M))^s ∏_{l=0}^{d−1} l!.

The first relative correction to this norm is the expectation of Q divided by M under the two independent squared-vector densities. This follows by projecting onto the unit leading left and right vectors because after normalization the leading singular value is simple with gap one. Squaring the perturbed matrix, the orthogonal component of its leading eigenvector is O(1/M), so off-axis terms contribute only O(M^(−2)) to the first eigenvalue.

For the u density put w=1/(4πc). The required expectations are EΣu²=d²w, E(Σu)²=dw and EΣu⁴=(2d³+d)w². The first follows by scaling and the second by translating all coordinates in the Gaussian integral. For the third integrate the divergence with components u_i³ times the density. After pairing the logarithmic Vandermonde derivatives, EΣu⁴/w=2d EΣu²+E(Σu)². Substitute also the v versions into Q to get π(2d³+5d)/(24 sin(πα)). Taking ratios of successive compound norms subtracts consecutive corrections. Finally M PP*=I+AA* gives σ_d=√M/√(1+s_d(A)²) with s_d(A) ordered decreasing. The added one is exponentially negligible since E>0 (I is negative on (0,1/2) by monotonicity of its integrand and I(1/2)=0). This yields the formula above.

### Independent finite spectral enclosures

Run `python3 -B edge.py > edge.log`. It computes a scaled version of the exact positive matrix, bounding products without asymptotic input. For G=AA* after removing a common scale, the elementary symmetric sums X_d=e_d(G), Y_d=e_d(G²) follow from the first six power traces by Newton identities. If L_d is the product of the d largest eigenvalues of G, then Y_d/X_d≤L_d≤√Y_d by applying the maximum bound to the list of all d-products. Divide successive intervals and restore the scale for each singular value. All positive dot products accumulate integer endpoints before rounding once at 176 trits.

In the integrated Euler sine product used for the rate, each term −2I(a/2) is a times [1−log(πa)+Σ_{j≥1} ζ(2j)(a/2)^(2j)/(j(2j+1))]. The script uses exact Bernoulli numbers and ball π for the first 36 coefficients. The joint remainder is ≤3/4^37 by ζ(2j)≤2 and summing the geometric tail. In edge_raw.py the tiny reciprocal squared values encountered the grid floor at M=192. Moving the exponential into an inverse ratio restored resolution without raising precision.

At M=192,K=96 the certified ratios to the **leading** prediction for d=1,2,3 are [0.995213685,0.995222152], [0.986989218,0.987031769], [0.970671288,0.970781755]. Results for α=1/3,1/4 and M=24,48,96,192 are in edge.log. The O(M^(−2)) statement is asymptotic and supplies no explicit finite remainder constant.

## Rectangular blocks with fixed excess

For a contiguous K by (K+p) submatrix, or its transpose, keep p≥0 fixed, α=K/M bounded away from zero and one, c=cot(πα/2). For fixed d≥1 its dth smallest singular value equals

    2√2 M exp(−ME) (4M/π)^(d−1) / (d−1)!
      · (4M/(πc))^(p/2) √((d−1)!/(p+d−1)!)
      · [1 − π(7+6d(d−1)+6pd−3p²−3p)/(24 M sin(πα)) + O(M^(−2))].

Thus each extra column contributes order √M at fixed p,d. For two distinct limiting fractions the next section gives an independent rate calculation.

### Reduction to anchored minors

Split A=[D B] at its first p columns. The rectangular Gram matrix is V(I+DD*)V*, while M I=V(I+DD*+BB*)V*. Hence M/σ_d² equals one plus the dth largest eigenvalue of G=B*(I+DD*)^(−1)B (ignore extra zeros). The elementary symmetric function e_d of G is the coefficient of z^d in

    det(I+DD*+zBB*)/det(I+DD*).

By Cauchy–Binet the numerator coefficient sums squared minors of A containing d columns from B and any subset of the p anchored columns D. The dominant contribution contains all p anchors. To justify this, an anchor at fixed index b contributes exp(MJ+O(log M)) in its column weight paired with a centered row, where J=−2I(α/2)−I(1−α)=I(α)−2I(α/2)>0. Indeed J=2∫₀^(α/2) log(2 cos(πx))dx is positive inside the interval since the integrand decreases through zero and the integral vanishes at 1/2. Each free column similarly contributes exp(ME+O(log M)). Remaining sine factors and counts cost only powers of M, and choosing centered distinct bulk indices realizes these exponents. The same reasoning applies to the denominator at d=0.

For the dominant sum there are n=p+d centered rows u and d centered free columns v in the earlier scaling. Anchor factors common to numerator and denominator cancel. In addition to the square calculation, the row Vandermonde supplies (π/√M)^(pd) after division by the p-row expression. Each anchor to free-column sine tends to cos(πα/2), each anchor to extra-row denominator tends to sin(πα/2), together supplying c^(pd). If Z_j(c) is the ordered Gaussian integral above, the extra square-root norm factor is

    √(Z_{p+d}(c)/(Z_p(c) Z_d(c)))=(4πc)^(−pd/2) ∏_{j=0}^{d−1} √((p+j)!/j!).

Consequently √e_d(G) has the square leading product multiplied by (πc/(4M))^(pd/2) times this factorial product (without the integral's power of 4πc).

### Correction for the rectangular case

In the logarithm of the unsquared minor the anchors add L/√M+R/M to the earlier Q/M terms, now with n rows and d free columns. With sums over the indicated vectors,

    L=πp(c Σu + c^(−1) Σv),
    R=−π p²(nc+d/c)/2
      +π²p[(1+c²)Σu²−(1+c^(−2))Σv²]/2.

These follow by expanding the cross sines at πα/2 and π(1−α)/2 with anchor offsets (b+1/2)/M, b=0,...,p−1. In Q replace the first d(c+1/c) by nc+d/c and use the new dimensions in all sums. For the square root of the squared-minor sum the relative coefficient is E[Q+R+L²]. Odd orders vanish by simultaneous center reflection in the Gaussian sums. Taylor expansion through cubic order in 1/√M with the prior polynomial Gaussian tail bound leaves O(M^(−2)). Divided by π the coefficient before subtracting the d=0 denominator is

    (nc+d/c)(1/12−p²/4)
    −(c+1/c)(2n³+n+2d³+d)/96
    −[(n³−n)/c+(d³−d)c]/24
    +(dn²/c+nd²c)/8
    +p(c+1/c)(n²−d²)/8.

Finally e_{d−1}e_{d+1}/e_d²=O(M^(−2)) from the leading formulas. The largest d-fold eigenvalue product therefore equals e_d times 1+O(M^(−2)). Indeed, in e_d² every pair of different d-subsets can be sent to a (d−1,d+1) pair by moving the smallest index in the first subset absent in the second. Products are preserved and multiplicity is at most d+1. The sum of squared products divided by e_d lower bounds the largest one. Thus adjacent differences of the displayed coefficient determine the singular-value correction through order 1/M. Subtracting consecutive d values gives the stated result.

### Finite checks

Run `python3 -B rect.py > rect.log`. The code uses BallMatrix.solve on the small anchor Gram system via the identity (I+DD*)^(−1)=I−D(I+D*D)^(−1)D*. It applies the earlier trace bounds to G² for sharper enclosures. At 256 trits, for M=144,K=72,p=1 the first two ratios to leading order lie in [0.9935455416,0.9935455427] and [0.9771075142,0.9771075239]. For p=2 they are [0.9988798572,0.9988798594] and [0.9768422012,0.9768422193]. There are 48 enclosures across 24 rectangles.

## Unequal aspect fractions and arbitrary sampling sets

Let K≤L<M, α=K/M, β=L/M, and fix 0<α<β<1 in a compact subset of that region. Take K consecutive Fourier columns and L distinct rows of the unnormalized M-point DFT. For fixed d, let σ_d again count from the smallest. The **minimum over row choices** and the value for **consecutive rows** both satisfy

    log σ_d = −M J(α,β) + O_d(log M),
    J(α,β) = ∫₀^α atanh(cos(πβ/2)/cos(πu/2)) du
           = E((β+α)/2) − E((β−α)/2).

E here is the preceding square rate as a function of fraction. This treats arbitrary macroscopic rectangles at exponential scale. The method uses no singular-value approximation for the lower bound. Related discrete orthogonal polynomials and constrained arc measures occur in [Geronimo and Liechty, The Fourier extension method and discrete orthogonal polynomials on an arc of the circle](https://arxiv.org/abs/1901.03453).

### Continuous model for the interpolation nodes

Use angles in [−π,π]. The consecutive rows can be centered at the L midpoints of a mesh of spacing 2π/M on [−πβ,πβ]. For 0≤u≤α put s(u)²=1−cos²(πβ/2)/cos²(πu/2). On the arc |sin(θ/2)|≤s use the probability measure λ_s with density

    cos(θ/2)/(2π√(s²−sin²(θ/2))).

Under x=sin(θ/2) it becomes the arcsine measure on [−s,s]. Form μ=∫₀^α λ_{s(u)}du of total mass α. Its angular density is at most 1/(2π) and equals that cap where s(α)≤|x|≤s(0). Indeed substituting v=sin(πu/2) gives the density relative to the cap as (2/π) times arcsin of

    min(1, sin(πα/2)/√(1−cos²(πβ/2)/(1−x²)))

inside the outer arc. Outside it the density vanishes.

For potential U(θ)=∫log|exp(iθ)−exp(iφ)| dμ(φ), each λ_s contributes log s plus arcosh(|x|/s) if |x|>s, and log s otherwise. Pairing angles ±φ gives the chord product 4|x²−sin²(φ/2)|. By symmetry this reduces the integral to log 2 plus the arcsine log potential of x. Substituting y=s cos t, factoring x−s cos t via the two reciprocal roots of z²−2xz/s+1 and integrating log modulus on the unit circle gives the formula. Thus U has minimum U₀ throughout |x|≤s(α), and maximum Uπ at the antipode. Their difference is the stated integral since arcosh(1/s)=atanh(√(1−s²)). Factoring cos(πu/2)±cos(πβ/2) and using E'(x)=log cot(πx/2) gives the second expression.

### Rounding with controlled products

Select grid midpoints according to increments of the floor of M times cumulative μ at cell edges. Each increment is 0 or 1, there are K ones, and every cell entirely in the saturated region is selected. The discrepancy of counts from Mμ on any interval is O(1), including after deleting a bounded number of points. For any evaluation point, truncate log chord from below at −log M. Total variation over the circle is O(log M), so summation by parts bounds the discrepancy of the sums by O(log M). The integral lost to truncation times M is O(1) by the density cap. Thus a product of distances to these nodes has log at most M U(θ)+O(log M), and equality to that accuracy when the evaluation point is at least 1/M in chord distance from all retained nodes. This includes evaluation at a selected point after removing that point.

### Arbitrary-row lower bound

For any evaluation angle not itself a row, cut the circle there and order the L observations. Use exactly the selected ranks from the midpoint construction as a square interpolation subset. For a Lagrange basis polynomial with fixed selected anchor j, its absolute value at the cut is the product over other selected angles t of

    sin(t/2)/|sin((t−t_j)/2)|,    0<t<2π

in cut coordinates. Moving t toward the fixed anchor on its own side increases this ratio since the derivative numerator has constant signed magnitude sin(t_j/2)/2 after clearing the squared denominator. Compress all ranks to their minimum spacings around j. The resulting angles stay inside the cut interval. The denominator product is now that for the centered selected mesh with anchor removed, at least exp(MU₀−O(log M)). The numerator product of chords is a rotated copy of the selected mesh evaluated at the cut, at most exp(MUπ+O(log M)) by the uniform truncation bound. Interpolation bounds the full-circle supremum of a degree <K polynomial by exp(MJ+O(log M)) times the observation norm. Observed cut angles themselves obey the same bound directly. Parseval gives the lower bound for σ_1 and hence every σ_d.

### Consecutive-row upper bound

Use the rounded nodes for mass (K−d)/M and let P be their monic vanishing polynomial. Its product with any polynomial Q of degree <d gives a d-dimensional test subspace. At each unselected observation some part of its cell lies in the minimum plateau, so U there is ≤U₀+O(log M/M). This follows from the bounded density by splitting the logarithm integral at distance 2π/M and integrating the inverse-distance derivative farther away. Thus ||PQ|| on observations is ≤exp(MU₀+O_d(log M)) times the coefficient norm of Q. At d well-separated-on-the-mesh points within O_d(1/M) of the antipode, |P|≥exp(MUπ−O_d(log M)) since the support has a fixed gap there. At least one has |Q|≥M^(−O_d(1)) times its coefficient norm by the fixed-size Vandermonde determinant. Polynomial evaluation is bounded by √K times coefficient norm, giving the required test-subspace bound by min–max. Changing mass by d/M changes MJ by O_d(1) in the indicated interior regime. This completes the rate argument.

### Numerical stability and residual certification

Run `python3 -B rect_cert.py > rect_cert.log`. For the centered L-row Gram matrix G the diagonal is L and lag j is sin(πLj/M)/sin(πj/M). A monic orthogonal recurrence proposes a triangular transformation T using exact grid midpoints. The certificate then uses the actual Gram entries. Together, interval entry errors and integer products bound the maximum absolute row sum of TGT*−I by ε<10^(−12). Consequently (1−ε)G^−1≤T*T≤(1+ε)G^−1 by congruence. The largest eigenvalue of T*T lies between tr((T*T)²)/tr(T*T) and √tr((T*T)²). This step is independent of how the proposal was obtained.

The initial indexing_fault.py paired descending coefficients with ascending lags. Its output indexing_fault.log is invalid. Reversing that order in rect_rate.py fixed the recurrence, but direct interval propagation lost norm positivity at all three M=384 cases at 1,536 trits. Residual certification succeeded there with 464 trits. At M=384 the ratios σ_1 exp(MJ)/M^(3/4) for fractions (1/4,1/2), (1/3,2/3), (1/4,3/4) respectively lie in [2.214605758,2.215365001], [1.990925290,1.991968110], [1.593217463,1.595250004]. The normalization M^(3/4) is a numerical lead here.

## A prefactor for unequal rectangles from monic arc asymptotics

Here is a further derivation with explicit external inputs. The earlier exponential rate and finite certificates are independent of this section. Use odd L, center the observation nodes at roots of unity, and take interior fractions 0<α<β<1 as above. Set

    A=πα/2, B=πβ/2, r=cos B/cos A, s=√(1−r²), κ=sin A/(2π cos B).

Under the monic polynomial asymptotics specified below, for each fixed d≥1 the contiguous-block prediction is

    σ_d ~ 2√(r/s) (2 sin A/cos B)^(1/4) M^(3/4) exp(−MJ)
          · [ (4r/s) √(2κM) ]^(d−1) / √((d−1)!).

This differs from the square edge, where adjacent small singular values have ratio of order M. Here the ratio is of order √M.

### Inputs and normalization

Use [Geronimo and Liechty, Section 2, formulas (2.26), (2.32), (2.34)](https://arxiv.org/pdf/1901.03453#page=14) for monic polynomials on the centered arc. Translate their m,N,M to our M,L,K, respectively, and their band endpoint to b=2 arcsin s. The needed statements are the uniform monic interior-band formula on compact subintervals and the uniform off-arc formula on compact sets, including the latter at degree K plus any fixed integer offset. This derivation requires those asymptotics along the sequence under study. The lattice assumption of their Section 2 is why L is odd here. We derive the norm directly because their displayed (2.36) appears to include an additional factor involving the Lagrange multiplier. That discrepancy should be resolved before using their norm formula in this normalization.

Let p_j be monic under mass 1/M on each observed node. Write h_j for its squared norm. We need h_K ~ s exp(2M U₀). Here is an independent normalization argument given the two monic inputs.

1. From the off-arc formula at zero, p_j(0) has alternating sign and modulus tending to r for j=K+O(1). Indeed the product phase over the symmetric measure gives (−1)^j and the outer factor at zero is cos(b/2). For normalized polynomials the matrix of multiplication by z in the bulk has subdiagonal tending to s and diagonal-offset −l (row j−l, column j) tending to (−1)^l r²s^l for l≥0. To see this, with ρ_j=−p_j(0), the monic recurrence z p_j=p_{j+1}+ρ_{j+1}p_j^* and h_j/h_{j−1}=1−ρ_j² give entry −ρ_{j+1}ρ_{j−l} times the intervening product of √(1−ρ_i²). The reversed polynomial recursion gives this entry by iteration. For a fixed power only bounded offsets can contribute to a diagonal path because downward steps have size at most one.
2. Thus moments of |p_K|²/h_K times the sampling measure converge to the constant coefficients of powers of s z+r²/(1+s/z)=(1+s z)/(1+s/z). Negative moments follow by conjugation. This is the image of uniform phase under angle 2 arg(1+s z), namely λ_s (differentiating the two inverse branches gives its displayed density). Trigonometric approximation gives weak convergence.
3. On a smooth compactly supported test interval inside the band, (2.26) gives |p_K|² exp(−2MU₀) with nonoscillatory part (√D+1/√D)/2 where D=(cos θ−cos b)/(1−cos(θ−b)). This simplifies to s cos(θ/2)/√(s²−sin²(θ/2)). Oscillatory terms average to zero because the doubled phase increment between mesh points is, up to sign, 2π times the local fraction of cap plus O(1/M), bounded away from 0 and 2π with bounded total variation. Summation by parts after division by one minus the phase-step exponential gives o(1) after averaging. Thus the unnormalized local limit is s λ_s. Comparing a nonzero test integral to step 2 gives the stated h_K.

### Local kernel and all fixed d

The degree <K evaluation kernel for weight 1/M is

    C(z,w)=[p_K^*(z) conjugate(p_K^*(w)) − p_K(z) conjugate(p_K(w))]
           /[h_K(1−z conjugate(w))].

This telescopes from the monic recurrence. On all M grid nodes, the matrix C/M has nonzero eigenvalues M/σ_j² by discrete Fourier orthogonality. Restrict first to a fixed small neighborhood of −1. Write z=−exp(ix). In the off-arc formula the logarithmic potential contributes modulus exp(MU(π+x)), with phase linear in x of slope K/2, by symmetry of paired nodes in the equilibrium integral. Remove that phase by diagonal conjugation. The residual monic factor is

    F(x)=(γ+γ^−1)/2=cosh(l(x)/2+i b/4),
    l(x)=atanh((s/r) tan(x/2)),  γ=((z−exp(−ib))/(z−exp(ib)))^(1/4)

with γ=1 at infinity. The reversed factor is its conjugate up to a constant phase. Dividing the difference in the kernel cancels the zero at x=y. This also works for the analytic errors because the two factors are analytic locally after consistent continuation, satisfy the reversal identity on the real arc and hence the removable diagonal zero, and the off-arc uniform estimate gives convergence of all fixed derivatives on a smaller neighborhood by Cauchy's formula.

Up to a separable phase and the exponential exp(M(U(π+x)+U(π+y)−2U₀)), the limiting kernel therefore is

    sinh((l(x)−l(y))/2)/(2 sin((x−y)/2))
    = H f(x) f(y)/(1−τ(x)τ(y)),
    H=s/(4r),   τ=tanh(l/2),   f=sec(x/2) cosh(l)/cosh(l/2).

In particular f(0)=1, τ'(0)=H. The formula follows using tanh l=(s/r)tan(x/2). By the Cauchy determinant, the d-point principal determinant of the limiting kernel divided by Δ(x)² tends to H^(d²) as the points approach zero. The same limit applies to the varying kernels because taking row and column divided differences removes both Vandermondes continuously under local analytic convergence.

The potential satisfies U(π+x)=Uπ−κ x²/2+O(x⁴) by differentiating the arcsine mixture. Outside any fixed neighborhood of the antipode, diagonal kernel values are exponentially smaller. For this estimate, interpolate from the rounded consecutive subset above using the actual numerator potential U(θ) in place of Uπ. Hadamard's determinant inequality controls all principal minors involving such nodes. Inside the neighborhood the bounded divided differences and the strict quadratic maximum give Gaussian domination. Summing ordered minors of C/M on the scale x=u/√M gives, with h=d(d−1)/2,

    e_d(C/M) ~ exp(2dMJ) H^(d²) M^(−d/2−h)
                · (√(π/κ)/(2π))^d (2κ)^(−h) ∏_{l=0}^{d−1} l!.

Here the mesh in u is 2π/√M, and the ordered integral is the Gaussian Vandermonde integral already evaluated. Adjacent symmetric sums have e_{d−1}e_{d+1}/e_d²=O(1/M), so the same product comparison as in the fixed-excess case applies. Taking successive ratios and converting M/σ_d² yields the prediction.

### Checks against the original Gram matrix

Run `python3 -B prefactor.py > prefactor.log` and `python3 -B higher.py > higher.log`. The latter extends the residual certificate using exact integer Gram contractions through the sixth trace power. For M=240,K=60,L=121 the ratios to the prediction lie in [0.99276524,0.99333239], [0.97247589,0.97419065], [0.93358168,0.93643637] for d=1,2,3. The nine rectangles in higher.log and twelve in prefactor.log use odd L. The finite enclosures certify those ratios independently of the imported asymptotic statements. The following continuation treats even L. The transition to growing sublinear excess remains open.

## Unequal rectangles with even row count under the same monic inputs

The parity assumption in the external arc formulas can be removed from the target matrix by adding one row. The following argument retains the same monic inputs as the odd case. Write β for the odd base fraction and add the next exterior grid point at angle πβ+π/M. The band endpoint b stays a fixed distance inside the observation arc for interior α,β.

**Continuing to the next node.** The exterior monic approximation is needed right up to that moving point. A compact-subset estimate alone would not justify this. In a fixed small disk about the limiting positive endpoint, replace the saturated outer part of exp(Mg) by the exact product of z−z_j over its grid cells. Here g denotes the complex logarithmic potential for μ, with real part U on the circle. Choose the inner cutoff on a cell edge strictly within the saturated region but outside the disk. Leave the potential integral for all other cells and the nonsaturated region unchanged. Call the resulting analytic factor D(z). On compact sets away from the saturation segment, D/exp(Mg)=1+O(1/M) by midpoint summation. The same comparison works for the reversed factor with the constant phase chosen by real symmetry.

The quotient p_K/D has simple poles at the saturated nodes in the disk. Its residues are exponentially small because the monic test polynomial on the rounded K-node set gives h_K≤exp(2MU₀+O(log M)) by the plateau argument, so each observation value is at most exp(MU₀+O(log M)). Meanwhile the modulus of D' there is exp(MU(node)+O(log M)) by log truncation and deletion of that node. The saturation gap U−U₀ is bounded below on a slightly enlarged disk along the arc. Subtract these principal parts. The resulting function is polynomially bounded in M throughout the disk. To see the bound on a boundary circle, adjust its radius by O(1/M) so distances from the nodes are at least a constant over M. Interpolate p_K minus the monic product on the K rounded nodes there by Lagrange. The same truncated-log estimate for complex arguments (log distance restricted to an arc has boundedly many monotone pieces) bounds the numerator products by exp(M Re g(z)+O(log M)) and D from below on that scale. The anchor denominators cost at most exp(−MU₀+O(log M)) after inversion. Use the maximum principle inside. The reversed polynomial satisfies the identical estimates.

On all but an arbitrarily short arc of that circle around its crossing of the saturated segment, the difference from the analytic exterior factor F of the monic formula is O(1/M), with exponentially small subtractions. On the remaining part it is at most a fixed power of M. Apply the Poisson upper bound for log modulus to the difference on a smaller concentric disk. Choosing the exceptional arc short enough gives o(1) there, also for each fixed derivative by interior analyticity. At the new grid point and on a disk of radius a sufficiently small constant over M about it, the removed principal parts and their fixed derivatives are exponentially small. Thus the analytic amplitude used in the kernel calculation remains valid there with D replacing the scalar exponential. In particular the common scalar cancels in the normalized rank-one update. The argument uses the external O(1/M) approximation off the arc, with consistent local branches for the reversed polynomial.

**Kernel update.** With y equal to the added point the new kernel is C(z,w)−C(z,y)C(y,w)/(M+C(y,y)). Its diagonal at y before the update is exponentially larger than M by the same saturation gap and the positive limiting local kernel. In the previous Cauchy representation write u=τ(x), v=τ(x'), a=τ(πβ−π). Subtracting the normalized column at a from 1/(1−uv) multiplies the kernel by

    (u−a)/(1−au) · (v−a)/(1−av).

The analytic amplitude argument controls the cross kernel with one or both arguments at the new point, including its removable diagonal. Consequently the leading d-point determinant near the antipode is multiplied by a^(2d). The tail bound persists because the update decreases the kernel in positive semidefinite order. Each small singular value gains the factor 1/|a|, and

    |a|=√((sin B−sin A)/(sin B+sin A))=exp(∂J/∂β).

That is exactly the factor from changing β to β+1/M in exp(−MJ), up to relative o(1). The smooth prefactor changes by 1+o(1). Thus the same prediction extends to even L under the stated inputs. Run `python3 -B higher_even.py > higher_even.log` for 27 independent enclosures including M=240,K=60,L=120 with first ratio [0.99278552,0.99333879].

### Diagnostic on the unequal-rectangle normalization

Run `python3 -B norm_diag.py > norm_diag.log`. For monic degree K and mass 1/M at L observed nodes, h_K is the reciprocal of M times the last diagonal entry of the inverse unnormalized degree-through-K Gram. This follows from minimizing the quadratic form at fixed leading coefficient one. The residual method in rect_cert.py bounds this entry by the last diagonal of T*T with the same relative controls. Integrating log s(u) gives

    U₀=I((β+α)/2)−I((β−α)/2)+2 I((1−α)/2).

At M=480, K=120, L=241 the ratio h_K/[s exp(2MU₀)] lies in [0.9977220558,0.9977220559]. For K=160,L=321 it lies in [0.9984347016,0.9984347017]. The possible extra exp(ℓ) factor with ℓ=2MU₀/K would be [0.4753832851,0.4753832852] and [0.7270562316,0.7270562317], respectively. These measurements distinguish the normalizations numerically. Confirm the precise typesetting and convention in the version of (2.36) used before interpreting the discrepancy. The prefactor calculation uses its own norm derivation.

## A million-by-million Fourier certificate

For the upper left 1,000,000 by 1,000,000 block of the unnormalized 2,000,000-point Fourier matrix the smallest singular value lies in

    [3.850681136838507631259802141027932152,
     3.850681136838507631259802141027932153] × 10^(−506487).

The result applies to any cyclic translate. Combined with the Schur comparison it is also the worst minimum for any million rows with the columns fixed consecutive. The finite calculation does not substitute an asymptotic prediction for the matrix. It reduces a trillion entries to moments for an **8 by 8 positive matrix** and explicitly pays both truncation errors.

### Positive kernel

Write M=4n,K=2n. In the exact A formula the two weights coincide and peak at j=n−1,n. Divide each by its maximum. At half-integer offsets ±(i+1/2), i=0,...,n−1, the normalized weight is w_i with

    w_0=1,   w_{i+1}/w_i=(1−tan((i+1)π/M))/(1+tan((i+1)π/M)).

With signed angles x_j=π(j−n+1/2)/M, the positive matrix after dephasing equals Z times the kernel w_j w_l sec(x_j−x_l), using the symmetric weight convention. Here Z=M/P_n^4 by the consecutive-entry formula. The kernel is symmetric and strictly positive entrywise, so its spectral norm λ is the positive Perron eigenvalue. Thus σ_min=√M/√(1+Z²λ²).

Keep i<T=10000 on each side. Each removed entry is bounded by M w_T (the smallest cosine is sin(π/M)≥2/M), hence spectral cost at most M² w_T. Reflection symmetry makes the leading vector even. On that subspace the kernel has the same action as

    w_j sec x_j · w_l sec x_l · Σ_{a≥0} (tan x_j tan x_l)^(2a),

by averaging opposite signs. This sum consists of positive semidefinite rank-one terms. Keep a=0..p−1 for p=8. With t_i=tan(π(i+1/2)/M), the nonzero eigenvalues of the truncation are those of the p by p Gram matrix

    H_ab=2 Σ_{i<T} w_i²(1+t_i²)t_i^(2a+2b).

The missing norm is at most its omitted trace 2Σ w_i²(1+t_i²)t_i^(4p)/(1−t_i⁴). Ratios (Hy)_j/y_j of any positive vector bracket the top eigenvalue by positive iteration bounds. Twelve iterations with normalization by floor(√(M/2)) suffice here. Every positive iterate gives a valid bracket. samcalc propagates both tangent progressions by angle addition and all finite bounds with outward rounding at 196 trits.

### Scalar normalization with explicit remainder

For f(x)=log(2sin πx), at n=M/4 use

    log P_n = M I(1/4) + log(2M sin(π/4))/2
            + Σ_{j=1}^5 B_{2j} f^(2j−1)(1/4) / ((2j)! M^(2j−1)) + R.

Split off log(2πx) as before. Stirling through order nine bounds its error by 691/(2730·12·11·n^11). For the smooth remainder g the Euler sine product gives |g^(10)|≤4·9!·(4/3)^10 on [0,1/4] by summing inverse tenth powers of distances to nonzero integers. The periodic Bernoulli factor divided by 10! is ≤4/6^10 by its absolutely convergent Fourier series. Multiply by length 1/4 and M^(−9) for the remaining error. Both errors are included in large.py. The integrated sine-product series at a=1/2 uses 64 terms with remainder ≤3/16^65. The final conversion computes log σ_min. For H=log(Zλ) the omitted half log(1+exp(−2H)) is bounded by one ternary grid unit after checking 2H>2·196.

Run `python3 -B large.py > large_final.log`. A first pass (large_first.py) normalized by M and lost relative resolution in the tiny projective iterates. Changing only the iteration scaling and truncation parameters gave the narrow bracket in large_uniform.py. Replacing the common geometric tail bound by the pointwise trace made the smaller direct checks tighter, preserving the displayed million-size digits. Run `python3 -B large_check.py > large_check.log` for independent Gram residual comparisons at M=48,80,128. For M=128 the direct-to-reduced ratio lies in [0.99999999999799,1.00000000000201].

The million-size ratio to the leading asymptotic lies in [0.999999541850944982667797682901500024,0.999999541850944982667797682901500025]. Subtracting 1−7π/(24M) and multiplying by M² gives [−0.505475282753498518692989,−0.505475282753498518692988]. This last interval is a finite residual and suggests a next coefficient.

## All orders for the smallest singular value at half size

For M even put t=π/M and divide σ_min by 2√2 M exp(−ME), E=2G/π. The resulting R has a rational Poincaré expansion

    R ~ 1 − 7t/24 − 59t²/1152 − 20111t³/414720 − 3066067t⁴/39813120 + … .

In particular the second coefficient in powers of 1/M is −59π²/1152 ≈−0.50547453095857. The twelve-term evaluation and the independent million-size enclosure agree through the 36 reported fractional digits.

### Recursion

In the square Gaussian calculation at half size set X=2√π u and Y=2√π v. After factoring out the leading Gaussian and conjugating by its unit vector, the normalized top eigenvalue is given to all algebraic orders by the integral kernel against standard Gaussian measure

    W(X) W(Y) sec(√t (X−Y)/2),       log W(X)=Σ_{j≥1} t^j L_j(X).

Here the secant is used as a **formal power series**. Its distant poles are never integrated. For l=0..floor((j+1)/2) put m=j+1−2l. Then

    L_j(X) = −2 Σ_l B_{2l}(1/2) tan^(2(l+m−1))(π/4) X^(2m)
                      / [(2l)! (2m)! 4^m].

The superscript on tan denotes differentiation. This is the midpoint Euler–Maclaurin series for the two sine products, with l=0 for the integral. In particular B_0=1 and B_{2l}(1/2)=(2^(1−2l)−1)B_{2l}. The log-secant term at order j is tan^(2j−1)(0) (X−Y)^(2j)/[4^j(2j)!].

Exponentiate to obtain kernel coefficients A_j, starting with A_0=1. Normalize the eigenfunction coefficients f_0=1, E f_j=0 for j>0. At order j form

    g_j(X)=Σ_{l=1}^j E_Y[A_l(X,Y) f_{j−l}(Y)],
    λ_j=E_X g_j,      f_j=g_j−Σ_{l=1}^j λ_l f_{j−l}.

The desired coefficients are those of the reciprocal of 1+Σλ_j t^j. The exponentially small distinction between √(1+Z²λ²) and Zλ has no algebraic coefficients. To justify any fixed truncation, use the same center box and tail bounds as in the square derivation, expanding Euler–Maclaurin and the analytic factors through that order. The Gaussian-weighted remainder is bounded by a fixed polynomial times the next power of t in norm. Shifted Gaussian sums for each polynomial coefficient agree with the integrals up to arbitrary inverse powers. Sampling the truncated eigenfunction times the leading Gaussian on the original grid therefore gives a vector of norm tending to one in the normalized grid metric and a residual of the next order. The leading rank-one limit separates this eigenvalue from all others.

### A factorial bound

The formal coefficients satisfy |[t^j]R|≤C^j j! for some constant C. Indeed a log-kernel monomial of degree 2m at order j has absolute coefficient ≤C₀^j q! for q=max(0,2l−2), by the Bernoulli generating function and Cauchy bounds on tan derivatives in fixed disks. Use q=0 for log secant. In each case m+q≤j+1. A product of h such monomials of total order n has Gaussian L² norm at most C₁^n (Σm)! ∏q!, by even Gaussian moments. Division by h! on exponentiation leaves at most C₂^n n!, since (n+h)!/h!≤4^n n! for h≤n. The number of compositions and monomial choices is at most exponential. Hence the kernel coefficients satisfy the factorial estimate in operator norm. For the normalized simple eigenvalue expand the resolvent on the circle of radius 1/2 around 1. The unperturbed norm bound is 2 and each order is a sum over compositions with factorial products ≤n!. Integrating gives the same bound for the spectral projection and its first spectral moment. Taking the ratio of their constant-vector matrix elements, then inverting the eigenvalue, preserves that bound by the same composition argument. This establishes positive convergence radius after division by j!, without specifying its exact value.

### Exact calculations and open large-order behavior

Run `python3 -B series.py > series.log`. The direct bivariate recurrence supplied the first 12 terms. The 28-term run in growth.log used compute(28) followed by rounded successive ratios. An independent arrangement in `python3 -B fastseries.py 144 > fast144.log` divides the eigenfunction by W, placing W² into the integration measure. It sets the value of the new eigenfunction at zero to one, uses only even powers, and stores coefficients at order j as integers after multiplying by 8^j(4j)!. Exact divisibility is checked in the weight recurrence. The resulting eigenvalue and inverse coefficients match the direct expansion through 28. All 144 nonconstant inverse coefficients are negative. The sign at arbitrary order remains open.

Let a_j be the coefficient in R. A candidate for the limiting j a_j/a_{j+1} is 4G=2πE≈3.66386238. At j=143 the ratio is about 3.63333. Successive extrapolations in ratio144.log approach 3.6639 as numerical diagnostics. Run `python3 -B borel.py fast144.log > borel.log`. At j=144, −a_j(4G)^j/j! is about 3.82744. Forming the factorial quotient first in borel_raw.py reached the grid floor. Moving 4^j into the rational numerator resolves the quotient at the same 160 trits.

Run `python3 -B residual.py fast144.log > residual.log` to inspect truncation near the smallest term for even M=12..120. The script chooses n minimizing the magnitude of term n among available orders ≥2 with the lower π endpoint for ranking, then compares the sum through n−1 to an independent direct Perron enclosure. At M=120,n=139 the residual (R−partial) exp(2ME)/M lies in [−4.2964320048,−4.2964320047], with first omitted term in the same units [−0.9394866850,−0.9394866849]. Near −4 is natural from expanding the exact factor (1+1/(Zλ)²)^(−1/2), since (Zλ)^(−2)~8M exp(−2ME). Determining the truncation contribution on that scale remains open.

## Where to place extra Fourier samples

Start with K consecutive samples of a signal on K consecutive Fourier modes of an M-point grid, 0<α=K/M<1 bounded away from the endpoints. Add p fixed extra sample rows, keeping the original unit-magnitude entries. Write V for the original square sampling matrix in this section, and σ_1≤σ_2≤… for its singular values.

**Placement rule.** Center the new rows opposite the middle of the observed band, at grid offsets √M times the p roots of the monic Hermite polynomial for Gaussian variance c/(4π), c=cot(πα/2). Round each to a nearest grid index. This gives

    σ_min(augmented)/σ_{p+1}(V) → 1.

No rank-p addition to the Gram matrix can exceed that ceiling, by intersecting its nullspace with the first p+1 singular directions. Thus the rule attains a gain asymptotic to (4M/π)^p/p! over the original minimum. Continuing the observed band at its endpoint instead gains only order M^(p/2). For p=2 the optimal offsets are ±√(Mc/(4π)). For p=3 use zero and ±√(3Mc/(4π)).

**Continuous placements.** For all sufficiently large blocks in the indicated regime, placing the p samples at suitable true zeros of the (p+1)st smallest Fourier singular mode attains the **exact** interlacing ceiling. The zeros have the same limiting scaled offsets. This assertion is asymptotic in its existence threshold. It does not specify a minimum finite M.

### Inverse trace and the design polynomial

Use the transpose convention from the compound calculation, so V^T is its square block, and A^T maps values on the K original rows to all r=M−K missing rows. Write D^T for the corresponding map to the p additional positions. Take the new positions at bounded scaled offsets z_i from the center (r−1)/2 of the missing band, with scale √M. They are distinct and initially may be taken separated on this scale. Put Q(v)=∏(v−z_i). If S is the new sampling matrix,

    M tr((S*S)^(−1)) = tr((I+DD*)^(−1)(I+AA*)).

This follows by factoring out V in both full and augmented Gram matrices, taking transposes and using cyclicity. The identity part contributes at most K. The other term is the coefficient of t in det(I+DD*+tAA*) divided by det(I+DD*).

As in the fixed-excess calculation, the dominant denominator terms are squared minors on all p anchors D, since now every anchor has bulk exponential weight. The dominant numerator uses all anchors plus one free missing-band column. Write h_j(c)=j!/(4πc)^j /√(2c) for the monic squared norm under exp(−2πc u²)du. In the ratio of the two sums:

* the additional column and row give (exp(ME)/(2M))² and one √M mesh factor for each.
* the p new row differences and p new column differences give (π²/M)^(2p) after squaring.
* the ordered row integrals give Z_{p+1}(c)/Z_p(c)=h_p(c).
* all anchor weights and anchor differences cancel, and the free-column integral is ∫Q(v)² exp(−2πv²/c)dv.

Hence

    tr((S*S)^(−1)) ~ exp(2ME)/(4M²) (π²/M)^(2p)
                         · h_p(c) ∫Q(v)² exp(−2πv²/c)dv.

The Gaussian tail argument for the square minors applies unchanged. The formula also holds when rounded offsets merge on the scaled axis with separation at least a fixed inverse power of M. For these offsets, factor out the exact anchor differences before passing to the limit. Anchors lost from a minor cost an exponential versus at most polynomial gains. The continuous version follows directly by trigonometric Lagrange interpolation. In centered frequencies the value at any missing coordinate y (in grid units measured from the first original sample) uses weights

    ∏_{l≠j, 0≤l<K} sin(π(y−l)/M)/sin(π(j−l)/M).

These are real by the sine product and give the exact trigonometric interpolant after removing the common carrier. In the missing band their signs depend only on j. Up to the column factor ∏_{l=0}^{K−1} sin(π(y−l)/M) and the original node weights the matrix is cosecant, so the identical sine-minor formula applies by the Cauchy determinant. At the antipodal center those column factors are within bounded ratios of the nearest discrete factors because the derivative of their log vanishes at the center by symmetry and the second derivative is O(1/M) throughout bounded scaled offsets. They cancel from the anchored ratio.

Among monic Q the unique minimizer of the integral is the monic Hermite polynomial by orthogonality. Its norm is h_p(1/c), and h_p(c)h_p(1/c)=(p!)²/[2(4π)^(2p)]. Thus the trace is asymptotic to 1/σ_{p+1}² by the square result. As it bounds the largest inverse eigenvalue from above, interlacing proves the grid placement claim.

### Why true zeros attain equality

The square compound convergence gives more than singular values. On the missing band the normalized exterior product of the first d left singular vectors of the interpolation map A^T (ordered by decreasing amplification) converges up to sign in Euclidean norm to the normalized sampled vector

    Δ(v) exp(−π Σv²/c).

Indeed the normalized compound is a rank-one matrix plus a perturbation tending to zero in operator norm, and the signs in its missing-band coordinate are constant after the centered real interpolation convention. In wedge notation the displayed vector spans the exterior power of the first d sampled Gaussian-weighted monomials. Inner product of two unit decomposable wedges is a determinant of overlaps. If its absolute value tends to one, every overlap singular value tends to one, so the orthogonal projectors converge. Subtracting the d−1 projector from the d projector gives convergence, up to sign, of direction d to the sampled monic degree d−1 Hermite polynomial times exp(−πv²/c), normalized. The sampled Gram moments converge to the continuous moments by Gaussian summation.

If V f=σ_d u for a unit right singular mode f, then u is the corresponding eigenvector of (A^T)* A^T by full-grid orthogonality. Hence its missing values σ_d A^T u point in the direction just described. The interpolation weights and the observed-space Gram are real in the centered convention, and the eigenvalue is simple for large M by the distinct asymptotic scales. We can choose the entire interpolant real on the arc. Take d=p+1. On fixed intervals immediately to either side of each simple Hermite root the limiting vector has strictly positive squared mass and opposite signs. Norm convergence forces at least one sampled value of the correct sign in each interval. By continuity there is a real zero between them, and shrinking the intervals along a diagonal sequence gives p zeros with offsets converging to the respective roots. The argument is uniform along compact aspect ranges by subsequences.

At these points the augmented Gram preserves the eigenvalue σ_{p+1}² exactly. The inverse trace asymptotic just derived leaves o(1/σ_{p+1}²) for all other inverse eigenvalues combined. For sufficiently large M none can be as large as the preserved inverse eigenvalue. This establishes exact optimality for freely placed samples.

### Finite design comparison

Run `python3 -B placement.py > placement.log`. For M=384,K=192,p=3 the three nearest grid positions have missing-band indices 86,96,105. The minimum divided by the leading expression for σ_4 is in [0.96917389,0.96923271], versus [0.61335315,0.61338852] for adjacent center samples 94,95,96. These are ratios to a common leading formula. The script uses the full finite rank-update spectrum via trace bounds and interval solves, and compares to center placements independently of the placement asymptotic.

The complete sweep in placement.log uses M=96,192,384,768 with K=M/2 or 2M/3 and p=1,2,3. For M=768,K=384 and p=3 the rounded design attained [0.98455325,0.98456791] of the leading ceiling versus [0.62284042,0.62284947] for three adjacent center samples.

### Exact finite placement check

For M twice an odd K, a single extra grid sample at the center of the missing band leaves the entire odd sector unchanged. This supplies a direct way to certify that the finite interlacing ceiling is reached. Use the positive symmetric A=Z a from the half-size calculation. Let v be the middle column of a and u the difference of its two neighbors. The largest squared inverse singular value times M/Z² after adding the center row is the largest generalized eigenvalue of

    (aa*+I/Z², I+Z²vv*).

On the even sector its upper bound is the generalized trace, computed with the rank-one inverse. On the odd sector a lower bound is the ordinary Rayleigh quotient at u. If the even upper bound is smaller, the updated maximum is the original odd maximum. The original top direction was even and simple by positivity. Interlacing then establishes equality with the second original inverse value.

Run `python3 -B exact_place.py > exact_place.log`. At 200 trits this certifies **exact optimality** at M=10,14,18,22,26,30,34,50,66,98,130,194,258. At M=6 the trace bound is too large by a factor 1.5. In that case the original centered Gram has diagonal 3, first off-diagonals 2, corners 0, giving eigenvalues 3−2√2,3,3+2√2. Adding the antipode vector (−1,1,−1) yields diagonal 4 and every off-diagonal 1, with eigenvalues 3,3,6. The new minimum is again the original second value.

## How accurately must the extra samples be placed?

For the square starting problem define v=c/(4π), w(x)=exp(−x²/(2v)), and let P be the monic degree-p Hermite polynomial for w with roots ξ_i. Write h_p=∫P²w, Q(x)=∏(x−z_i) for the proposed scaled locations. For bounded positions separated by at least an inverse power of M,

    σ_min(augmented)/σ_{p+1}(V) = √(h_p/∫Q²w) + O(1/M).

In particular p adjacent center samples have limit √(p!/(2p−1)!!). The local efficiency loss for z_i=ξ_i+δ_i is

    1 − √(h_p/∫Q²w) = Σ δ_i²/(2v) + O(||δ||³).

Each sample has the same second-order weight. For bounded physical errors e_i in grid steps from the ideal Hermite rule, including rounding, the sharper finite expansion is

    1 − σ_min(augmented)/σ_{p+1}(V)
         = [2π/(cM)] Σ e_i² + O(M^(−3/2)).

Here is the additional control needed beyond the inverse trace. In the generalized eigenvalue representation, with R=I+DD*, the identity part R^(−1) has bounded norm. For the large part R^(−1/2) AA* R^(−1/2), e_d is again the ratio of the d-free-column coefficient to the all-anchor denominator. In the bulk placement setting its leading form is

    [exp(ME)/(2M)]^(2d) M^d (π²/M)^(2pd+d(d−1))
       · Z_{p+d}(c)/Z_p(c)
       · ∫_{ordered} Δ(y)² ∏_{i=1}^d [ Q(y_i)² w(y_i) ] dy.

This uses exactly the same sine products as the inverse trace, now with d extra rows and d free columns. At d=2 the ratio e_2/e_1² is O(M^(−2)). The largest eigenvalue lies between e_1−2e_2/e_1 and e_1. The bounded part affects relative errors exponentially little. Hence the trace estimate gives the actual minimum through first relative order.

For z near the distinct Hermite roots the ratio has the form F(z)+C(z)/M+O(M^(−2)) with F=√(h_p/∫Q²w) and C smooth. Indeed, divide out all anchor-only weights and pair differences before expanding. The remaining sine differences divided by their arguments, cross cosines and centered free weights all have expansions in integer powers of 1/M with polynomial coefficients in the scaled coordinates. The same Gaussian tail and summation estimates apply uniformly in bounded z, with anchor rows bounded away from collision here. Thus the first correction is smooth, with bounded derivatives on these neighborhoods. At each fixed limiting aspect ratio, interlacing implies C(ξ)≤0. Exact continuous optimizers approach ξ, so 1=F(z_M)+C(z_M)/M+O(M^(−2)) with F≤1 implies C(ξ)≥0 by continuity. It follows that C(ξ)=0 throughout the interior.

Finally ∫Q²w=h_p+∫(Q−P)²w. The first variation of Q is −Σδ_i P(x)/(x−ξ_i). These basis polynomials are mutually orthogonal because a mixed product contains P times a polynomial of degree p−2. Put D_i=P(x)/(x−ξ_i). The difference P'−D_i vanishes at ξ_i, so D_i(P'−D_i) is P times a polynomial of degree below p. Thus the squared norm of D_i equals its pairing with P'. The pairing equals p h_{p−1} by P'=pP_{p−1} and monicity. This yields the two loss formulas on setting δ_i=e_i/√M. Nearest-grid rounding is therefore optimal to the displayed order among bounded placement errors.

### First displacement of the optimal continuous samples

The same calculation gives the next term in the scaled locations of the continuous optimizers constructed above. Put b₄=−π³(1+c^(−2))/(3c). Then

    z_i = ξ_i + v ξ_i [(2p+1)π²/3 + b₄(ξ_i²+(2p+1)v)]/M + o(1/M).

To derive it, write the inverse trace as its z-dependent leading term times 1+R(z)/M+O(M^(−2)). The z-dependent part of R, up to a constant, is

    (2π²/3) Σ z_i² +
    E_Q[ b₄ y⁴ + π²(1+2p/3)y² + (2π²/3)y Σ z_i ],

where E_Q uses density proportional to Q²w. Indeed the free-column weight squared supplies the quartic. Cross denominators contribute π² times the sum of squared row-column differences, subtracting the p anchored denominator rows in the trace ratio. Symmetry kills linear row means. The p free-to-anchor column differences contribute −(π²/3)Σ(y−z_i)². Anchor-only factors cancel. At ξ the derivative of E_Q on a fixed test polynomial f is −2 E_P[(f(y)−f(ξ_i))/(y−ξ_i)], since P is orthogonal to P/(y−ξ_i). Use E_P y²=(2p+1)v by the monic Gaussian recurrence and E_P y=Σξ_i=0. Thus

    ∂_i R(ξ)=−2ξ_i[(2p+1)π²/3+b₄(ξ_i²+(2p+1)v)].

For rigor, extend the smooth expansion of the ratio one order further. If T=e_1 and λ is the largest eigenvalue of the large part, T−λ=O(T/M²), so e_2=λ(T−λ)+O(T²/M⁴), giving λ=T−e_2/T+O(T/M⁴). Thus the second-order coefficient exists and is continuous by the same minor expansions. The square comparison value likewise has a second-order coefficient obtained by projecting the leading rank-one compound onto its simple singular direction and expanding the isolated spectral projector by the resolvent series through order two. All required polynomial Gaussian sums have errors smaller than any fixed inverse power. In the ratio F+C/M+O(M^(−2)), the Hessian of F at ξ is −I/v and the gradient of C is −∇R(ξ)/2. Exact equality for the chosen continuous optimizer and C(ξ)=0 first force z−ξ=O(1/M) by the quadratic loss. Comparing all trial positions ξ+h/M through second order then forces M(z−ξ) to approach the unique maximizer of −|h|²/(2v)+h·∇C(ξ). This yields the stated displacement without differentiating any remainder estimate.


## Replay and evidence register

All paths refer to this peer directory for run 20261226T015207Z. Run `python3 -B audit.py` to check file coverage, the receipt, the engine digest, and the saved evidence manifest without repeating numerical experiments. The calculation scripts print to standard output. To preserve the logs, redirect any replay to fresh filenames. In particular, the two long-series experiments used `python3 -B fastseries.py 80` and `python3 -B fastseries.py 144`. The latter is the input of borel.py and residual.py. The exploration reported in design.log iterates k=17..30 using `d,p=scan(10,J(30,k))` from design.py and prints k, p and floor(2^30 d). In growth.log the direct coefficient list returned by series.compute(28) was followed by nearest integer values of 10^6 j a_j/a_(j+1) for 1≤j≤27. The shorter forecasts in ratio.log, ratio80.log and ratio144.log apply the corresponding ratio scripts. The corrected residual.log and borel.log supersede the raw displays at the grid floor. The index preserves implementation faults and diagnostics alongside the successful routes.

The evidence register distinguishes derivations, finite numerical enclosures and open diagnostics. The strongest direct applications are the additional-sample placement rule, the million-dimensional certificate, and the frequency/precision tradeoff. In the placement problem, what remains especially useful is an explicit finite criterion for optimal rounded sites when p grows with K.
