# Allocating precision across a positive trace

Sean Brady

26 December 2026

## Abstract

For a positive mixture observed at consecutive times, the distance to a smaller mixture is a corner contact of a Hankel matrix. We use this contact to choose which readings to protect against error. Positive log-concave budgets give contiguous optimal blocks. For positive quadrature nodes the next budget leaves at most six candidate starts, and sufficiently narrow factor bands force nesting. Relative widths can instead favor alternating readings. For a geometric family we compare whole-reading and divisible designs by a discrete Gaussian limit and identify the protection densities at which they agree.

## Measurement model

All examples are synthetic. Time is in sampling units. Each factor x in [0,1] is the retained intensity fraction per step, and each nonnegative amplitude is the intensity at time zero. Repeated factors are combined. A protected reading has zero allowed width. The objective is to increase the error multiplier required before a mixture with fewer sources can explain the trace.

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

## Instrument design — which readings deserve precision?

The 12-source calculation led to a surprise. Holding the first reading exact barely affects the threshold. Giving a limited budget of absolute-error reduction to a **contiguous block** is always optimal for the consecutive-time problem if precision can be divided continuously. A second calculation below shows how to locate the block.

### Weighted law, including exact readings

For the broader interval-matrix setting see [Rohn, Checking Properties of Interval Matrices](https://www.cs.cas.cz/~rohn/publist/92.pdf). The question here also requires the singular perturbation to use one consistent value per anti-diagonal and to represent a positive mixture on the allowed factor interval.

Here n=k+1 is the size of H, regardless of the actual support size ≥n. Use the consecutive moments m₀ through m_{2k} and errors |Δm_j|≤R w_j with w≥0 nonzero. Put J=diag((−1)^i), W_ij=w_{i+j}, C=JHJ. The first possible fit with at most k sources occurs at

    1/R* = λ = max_{q≠0} (qᵀWq)/(qᵀCq) = ρ(C⁻¹W).

Here W need not be positive semidefinite. First suppose all widths are positive and the factors lie in [a,1] with a>0. Follow the corner m_j−R(−1)^j w_j to its last contact with the cone of positive traces on that interval. The cone is closed by the mass coordinate. The contact is finite by that same coordinate. A supporting polynomial there is nonnegative on [a,1] with degree at most 2k, so each interior support point costs two roots. A support with fewer than k interior points can be covered by a polynomial

    (z−a)(1−z) ∏_{i=1}^{k−1}(z−u_i)²

using extra distinct interior nodes if necessary. Its alternating coefficient signs start negative, so its integral strictly increases along the corner motion. It cannot vanish at positive contact. If the initial full-rank trace lies on the boundary it must have both endpoints and k−1 interior points. Its only supporting ray is then the displayed polynomial, and the motion enters the interior by compactness of unit dual vectors. Thus the last contact has positive R and exactly k distinct interior nodes. This specializes the interval argument of the companion study on decay witnesses.

At contact the corner trace has moments m_j−R(−1)^j w_j. Its signed Hankel form C−RW is positive semidefinite with rank k. The largest generalized eigenvalue of W against C is therefore 1/R. To include arbitrary zeros and a=0, approximate by positive weights and shift factors into [η,1]. The variational value varies continuously because C stays positive definite, and is strictly positive by testing a positive vector. Take limits of the k-atom witnesses, bounded in mass. Their endpoint form is C−W/λ. It is positive semidefinite and singular. Any competitor with k factors must annihilate the square of a polynomial with those roots. Its alternating coefficients give q≥0 after the J transformation and possible global sign. Thus qᵀCq ≤ R qᵀWq, giving sharpness also in the limit.

For clarity, C⁻¹ is entrywise strictly positive. Cofactors of H after removing the checkerboard signs are positive by expanding each minor as the integral of products of two ordered generalized Vandermonde determinants (expand both determinants and permute the k integration variables, then divide by k!). At least k distinct positive support points are available. Thus C⁻¹W has strictly positive columns wherever W has nonzero columns. The corresponding principal block is positive, all other columns zero. Perron–Frobenius gives a simple leading eigenvalue with strictly positive right vector q, which is the Rayleigh maximum by symmetric similarity. Alternatively simplicity follows by subtracting a maximal multiple of one positive eigenvector from another and using positivity on that block. It follows that C−W/λ has rank exactly k. Therefore the limiting witness has exactly k distinct factors, all positive because q has positive constant term. Its annihilator gives

    Q(z) = Σ q_i z^i ∝ ∏(z+u_i),

where u_i are the witness factors. In particular Q² has strictly log-concave positive coefficients by Newton inequalities.

A practical check for an arbitrary box of 2k+1 consecutive samples **known to contain some positive trace** now needs just one positive-definiteness test. Form the Hankel matrix from lower endpoints at even indices and upper endpoints at odd indices. A k-fit exists iff that matrix fails to be positive definite. Indeed choose a feasible central trace and the directed slacks to these endpoints as w. For full rank the weighted motion reaches its k-fit by R=1 iff the corner has lost definiteness (the null direction at first loss stays nonpositive). If the central trace already has ≤k atoms, test its annihilator directly. Zero directed slack everywhere is immediate. A failed interval pivot alone does not decide nonpositivity.

### Continuous precision allocation

Take initial widths one, and allow reductions b_j in [0,1], Σb_j=B<2k+1. Maximize R* by minimizing λ(1−b). This is convex as a supremum of affine functions. The maximum is simple, so differentiating the normalized eigenproblem gives

    ∂λ/∂w_j = [z^j]Q(z)² / (qᵀCq).

At the optimum moving any available protection from a smaller marginal to a larger one would improve the objective. Conversely this ordering suffices by the supporting affine function from that same q. Strict log-concavity forces a contiguous protected block, with complete protection above a cutoff and at most two partly protected readings tied at its edges. Different optima would share a maximizing q at their midpoint by equality in convexity. Their difference would transfer protection between two tied positions, and the difference of the two anti-diagonal basis matrices would have to kill q. Their nonzero row sets differ, making this impossible. Thus the allocation is unique.

A split can really be necessary. For unit sources at 1/8 and 3/4 and B=1, leave widths (1,7/26,19/26). At R=13/80 the alternating corner is (147/80,147/160,147/320), a single decay with factor 1/2. Q(z)=z+1/2 gives squared coefficients (1/4,1,1), certifying optimality. For comparison, protecting just one whole reading permits three choices. The observed triple before perturbation is (2,7/8,37/64). Set the two-by-two corner determinant to zero and multiply by 64. The three equations, in order of the index protected, are

    25−240R−64R²=0,    25−165R+64R²=0,    25−149R−64R²=0.

The largest first positive root comes from protecting the middle reading. It equals (165−√20825)/128, about 0.161650805. Splitting the same budget raises this to 0.1625.

### Calculation and independent engine check

Run `python3 -B perron.py > perron.log`. BallMatrix solves build interval C⁻¹. For any point vector u>0, the ratios u_i/(C⁻¹Wu)_i bracket R* by comparison with a nonnegative left eigenvector. Point rounding during power iteration therefore costs no validity. For the same twelve factors, equal absolute widths give 5.163601677779921409×10⁻¹¹¹⁸, exact mass and other widths one give 5.163602052501541858×10⁻¹¹¹⁸, and relative widths w=m give 2.174914753164832918×10⁻¹¹¹⁹ (dimensionless). Only w_11=1 with all other readings exact gives 3.165258575002644499×10⁻¹¹¹⁷. The log includes smaller clusters with spacing multiplier 10⁻⁵² and explicit scale settings in code.

For factors 1/4,1/2,3/4 of amplitude 256 each and widths (1,2,5,1,3), the exact pencil polynomial det(H−R JWJ) is 16384−322240R−6206R²+103R³. The first root is near 0.0507944437371745988792467. The script checks opposite polynomial signs at the certified endpoints. Independent Duck 2.3.5/core 0.11.3 GEN3_EXACT_PENCIL_SPECTRUM return ONE_HETERO_2 in pencil2.return gives the reciprocal monic polynomial with determinant prefactor 16384. The initial ONE_HETERO_1 was REFUSED with “Supply exactly the declared mathematical fields” (pencil.return). Replacing precision_bits by name in the payload matched mathematical.py L498. Both were ordinary submissions without declared controls. Inputs are `pencil.json`, `pencil2.json`, `pencil.submitted.json` and `pencil2.submitted.json`.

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

## Moving from one protection budget to the next

The preceding numerical search concerns the location of a minimizing block as h grows. The cross identity compares two width patterns even when their budgets differ. This gives a uniform limit on the possible motion of the block and a sufficient condition for nesting.

### M27. A six-start restriction for successive integer budgets
Let N=2k and g_i>0 be log-concave. Under the whole-reading hypotheses above with quadrature nodes 0<a=x₀<⋯<x_k=b, write j for any optimal start at h and j′ for any at h+1, 1≤h<N. Then

    j−3 ≤ j′ ≤ j+2.

Thus at most six starts survive, clipped to the permitted range. This holds without amplitude restrictions. For the right inequality assume j′≥j+3. By unimodality of the block loss the loss at budget h+1 cannot increase from j+2 to j+3. Its cross product coefficients c′ therefore satisfy g_(j+h+3)c′_(j+h+3)≥g_(j+2)c′_(j+2). At h optimality against the next start gives g_(j+h)c_(j+h)≤g_j c_j for another product. Put d=[coefficients of ∏_{i=1}^{k−1}(z+x_i)²]. By interlacing and the ratio monotonicity above, later/earlier ratios for either product lie between those of d and of d shifted right two places. This follows by replacing the smallest root parameter of each witness by zero and the others by interior lower endpoints for the upper ratio, or sending the largest to infinity and using interior upper endpoints for the lower ratio. Thus

    c′_(j+h+3)/c′_(j+2) ≤ d_(j+h+1)/d_j ≤ c_(j+h+1)/c_j.

The indices exist since j+h+3≤N. Strict log concavity of g_i c_i implies g_(j+h+1)c_(j+h+1)<g_j c_j. Log concavity of g bounds the shifted width ratio by the unshifted one, a contradiction. Reverse all coefficient lists and widths for the other side. The reversed products interlace at the reversed reciprocal nodes, and the reflected starts are N+1−h−j and N−h−j′. The comparison uses no admissibility of the reciprocal nodes as decay factors.

### M28. Nesting for a band of positive factors
For each feasible comparison index 0≤i≤N−h−1 define

    r_i=(N−i)/(i+1),   Q_i=∏_{v=i}^{i+h−1} (r_(i+h)/r_v)^(1/h).

If (b/a)² max_i Q_i < 1 then every optimum at h+1 contains every optimum at h. In particular the simpler sufficient condition b/a < (1+2/N)^((h+1)/2) applies since r_(v+1)/r_v≤(N/(N+2))² by maximizing (N−v−1)(v+1). This condition uses the support and budget alone. It allows an amplitude-independent nested chain even when coefficient bounds do not sort the entire calibration schedule.

To verify, suppose j′≥j+1. Apply the cross identity at the same start j for both lengths. Writing u_i=g_i c_i for the h comparison gives u_(j+h)≤u_j. Newton inequalities and log concavity of g imply that (u_(v+1)/u_v)/r_v is nonincreasing. Hence u_(j+h+1)/u_(j+h)≤Q_j by comparison with the geometric mean of the preceding h ratios. For any two products the ratio c′_t/c′_j is at most (b/a)² times c_t/c_j for t>j. Indeed each factor list lies between the interior list augmented by a and by b. Changing those two extra parameters from a to b multiplies each coefficient by a number between 1 and (b/a)². Therefore g_(j+h+1)c′_(j+h+1)<g_j c′_j, contradicting a nonincreasing loss from j to j+1 at h+1. Reflect as in M27 to exclude j′≤j−2. The general broad-support question remains open.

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

## Interpretation of the numerical checks

**Interpreting the interval tests.** At samcalc_v2_1.py L2555–2586 a failed shifted LDL attempt can reduce the bisection upper probe even when the pivot interval straddles zero. That probe alone does not establish an upper eigenvalue bound. The threshold sign tests here use successful certification or a strictly negative pivot endpoint, and the Perron tests use explicit positive-vector ratios.

For positive quadrature nodes at most six candidate starts are needed once an optimum at the preceding budget is known. The narrow-band condition in M28 gives nesting. Whether optima can always be chosen nested for broader supports remains open.

## Sources and reproducibility

This draft adapts Run 104, `../../../../Run_104/duck_run_20261226T015207Z/peers/ONE/REPORT.md`, lines 29–48, 105–274 and 562. The successive-budget results M27 and M28 are derived in Run 109 and recorded in `core.md`. The Run 104 evidence register is `../../../../Run_104/duck_run_20261226T015207Z/peers/ONE/RESULTS_INDEX.md`, ONE-01–02, 06–19 and 49. Resolve script names, logs, input files and returns against that directory. The complete inventory appears under R104 in the accompanying manuscript index. The data are synthetic. Preserve the original records and use a separate working copy for generator scripts. The source manifest is `ARTIFACTS.sha256`.
