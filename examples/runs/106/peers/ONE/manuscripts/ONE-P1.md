# Small certificates for positive decay measurements

Sean Brady  
26 December 2026

## Abstract

A detector sees the sum of four fading signals. How much measurement error would let three signals explain the same data? In a synthetic experiment with missing times and unequal, asymmetric error bars, the readings at **0, 1, 3, 10, 18, 45 and 120** preserve the entire 108-reading threshold to within 10⁻⁷⁹. The smallest error multiplier that allows three signals is between 0.01217720180604463437193062678797 and 0.01217720180604463437193062678798 in intensity units. No grid of possible decay rates was supplied.

The general finding is a sharp **2k+1 reading rule**. On a compact positive factor interval with arbitrary distinct sample times, if no positive mixture of at most k decays can fit, some 2k+1 or fewer readings already exclude every such mixture. This even handles mutually inconsistent readings. For a physically consistent central trace, an improving exchange finds the most informative readings. The first clue came from consecutive readings. The nearest fit missed them alternately above and below, a pattern that can certify a result independently of how the fit was found.

## Model

A positive decay record has m(t)=Σ_i a_i x_i^t with a_i>0 and distinct retained intensity factors 0<x_i≤1. Missing sources have zero weight and repeated factors combine. At integer times write m_j=m(j) and H=(m_(i+j)) for the Hankel matrix indexed from zero. The k-source threshold is the least multiplier of the specified reading errors permitting a fit by at most k atoms. All numerical examples use synthetic data.

## Worked measurement and independently checkable certificate

At integer times t=0,…,150 excluding residues 2 and 5 modulo 7, take

    m(t) = 2(1/3)^t + 3(3/5)^t + 5(9/10)^t + 7(49/50)^t.

The admissible interval is [m(t)−R(1+t mod 3), m(t)+R(1+t mod 5)], where the remainder is taken before adding one. Factors range over [0,1]. The initial seven times 0,1,4,10,25,60,150 certified a lower bound near 0.005897. Four exchanges more than doubled it. A model with three positive amplitudes and three factors, recorded as integers divided by 3¹⁸⁰, gives an upper bound on all 108 readings. Its signed residuals m−fit on the seven selected times alternate +−+−+−+. Divide positive residuals by the downward budgets and negative magnitudes by the upward budgets. The smallest of those seven ratios is a lower bound. Any strictly better model must differ from this model with six sign changes, impossible for a sum of at most six powers by the cofactor argument below. A factor at zero follows by continuity since the changes would be strict.

### Reproducing the seven-point certificate

Each row gives the numerator of an amplitude followed by the numerator of its factor, both over 3¹⁸⁰. The three rows specify one feasible comparison model exactly.

    341143972822783057918956489230503450812070025219641067571474184999438631866465054350052
    35370837922459775926407500478641513935419416256420487788742951880573361540411908274981

    404203846375466456059050311368922223484879965373768152024247578251507938770561227834387
    67693128093709683697882182508797428076533639212977997616358230888000651357301020047219

    548739470641275340858204499207581717713761506251056072472840892008328448545689905257615
    74623651570753081673579543854594700455419442520074356230284575480491435395972130692017

Evaluate the three-term sum with integer powers, subtract it from the four-term record, and apply the directional normalization above. Rounding the seven-point lower and full-record upper bounds outward after multiplication by 10⁷⁹ gives

    121772018060446343719306267879743169264555603646730958177603956634581148775754
    121772018060446343719306267879743169264555603646730958177603956634581148775755

These adjacent integers bound both optima. The search used rounded Newton iterations. Rechecking the rational witness requires no nonlinear solve.

| Exchange | Active reading indices, starting at zero | Approximate lower bound | Approximate upper bound |
|---|---|---|---|
| 0 | 0, 1, 3, 7, 18, 43, 107 | 5.8972127509e-03 | 2.6139381737e-02 |
| 1 | 0, 1, 2, 7, 18, 43, 107 | 7.0716306851e-03 | 2.5658605852e-02 |
| 2 | 0, 1, 2, 7, 13, 43, 107 | 1.0587980685e-02 | 2.0186709267e-02 |
| 3 | 0, 1, 2, 7, 13, 32, 107 | 1.1942452439e-02 | 1.3902882293e-02 |
| 4 | 0, 1, 2, 7, 13, 32, 86 | 1.2177201806e-02 | 1.2177201806e-02 |

## The opening calculation — exactly when a source disappears into measurement error

Twelve positive decays with irregular separations down to 3×10⁻⁵² can be distinguished from **every** eleven-source fit using 23 consecutive readings with sufficiently small absolute errors. The distance to the nearest eleven-source trace rounds to 5.163601677779921 × 10⁻¹¹¹⁸. A single linear solve measures this threshold without a candidate grid. At the threshold a physical positive fit exists.

For the clustered example take x_j=9/10−j²/(100·10^50), amplitude j for j=1,…,12. The resulting small scales reflect spectral proximity. Interpolation on the original nodes gives the independent identity 1/r=Σ ℓ_j(−1)²/a_j for equal widths.

### Measurement law

Let m_j = ∫x^j dμ on [0,1], j=0,…,2n−2, with finite positive μ of support size at least n≥2. Amplitudes are free, including total intensity. Put H_ij=m_{i+j} for 0≤i,j<n and v_i=(−1)^i. Then the smallest maximum absolute change to the readings that allows at most n−1 sources is

    r = 1/(vᵀH⁻¹v).

For a proposed fit use a monic polynomial p of degree n−1 vanishing at its factors, padding roots in [0,1] if needed. The fit integrates p² to zero. The absolute coefficient sum of p² is p(−1)² by alternating signs. Thus error ≥ ∫p² dμ / p(−1)² ≥ r by Cauchy–Schwarz in H. Equality forces coefficients proportional to H⁻¹v.

Normalize that minimizing polynomial q by q(−1)=1. Then ∫q f dμ = r f(−1) for every polynomial of degree ≤n−1. Consequently q is orthogonal through degree n−2 for (1+x)dμ. It has n−1 simple interior roots, since otherwise multiplying by its interior sign-change factors would give a nonzero one-signed integral against that measure. Define L(f)=∫f dμ−r f(−1). It annihilates q times every polynomial of degree ≤n−1. Divide any f of degree ≤2n−2 by q and interpolate the remainder at its roots. This represents L by weights L(ℓ_i) at these roots for the cardinal polynomials ℓ_i. Each weight equals L(ℓ_i²)>0 by strict Cauchy–Schwarz since ℓ_i is lower degree than q. This constructs the unique closest trace m_j−r(−1)^j (all coefficients of q² are nonzero). If both competing traces may move by ε around a common observation, their boxes first meet at ε=r/2.

Example with unit amplitudes at 1/4 and 3/4 gives (2,1,5/8), r=2/37. The closest single decay has amplitude 72/37 and factor 13/24.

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

## Missing data — a sharp worst-erasure theorem

The 108-reading example raised a practical question. If q readings are lost, which loss most weakens the search for a fourth source? A calculation with alternating runs gave a repeated answer that leads to a general theorem.

### The experiment with unequal budgets

For the exact asymmetric data at the opening experiment, for **each q from 1 to 12 the unique worst loss is the earliest q sampled times**. Here worst means the smallest remaining three-source fit radius. With one loss the radius is about 0.003158163988647, with four 0.00002971994263923, with eight 8.286279862095×10⁻⁸ and with twelve 1.672168658713×10⁻¹⁰. Twelve losses have 2,788,629,694,000,605 possible patterns. A certificate with 584 visited cases covers them all.

For a proposed threshold and a trial three-source fit, keep the readings whose signed errors exceed the threshold times their respective budgets. Group them into consecutive same-sign runs after dropping the other readings. If seven alternating runs survive, any fit meeting the threshold must differ from the trial fit with at least six sign changes, impossible. Therefore a successful deletion must remove **every member of at least one run**. Branch on those seven options, discard branches over budget, and merge repeated deletion sets. Each partial deletion may use a different trial model. Thus a short sign certificate can handle vast numbers of correlated deletion patterns.

A first solve left the physical domain after four deletions. Moving the seed times with the surviving start and using the three slower factors corrected it. The certificate uses 114-trit rational witnesses. Exact integer powers verify the feasible upper bound and alternating lower bound on each prefix. Every other branch has seven sign runs strictly beyond that upper bound or exceeds the deletion budget. The graph has 591 distinct trial records shared across thirteen budgets.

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
