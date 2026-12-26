## M4.76 · Two rational reference settings survive invisible modes
Status: Unconditional  
Priority: highest

Outside SAM, inverse problems. In ONE M49–51’s positive symmetric tree model hold the reference r fixed and vary all other path loads on each of the 2(L+1) rays with positive slopes. With J junctions as an upper bound, **4(L+1)(2J−1)+1** exact scalar observations suffice. Use rational extras 0 and 1 at r at every one of the 2J−1 safe points per ray and extra 2 at just one of those settings. Write G for the untagged inverse, v for the unknown sensor and R_u for its diagonal after tag u. Recover R₀ and R₁ on each ray by degree ≤J−1 rational interpolation. Then R₀−R₁=G_vr²/(1+G_rr) is nonzero by positivity. The odd-order zeros and poles of this measured difference together give precisely the zeros and poles of 1+G_rr, including a pole turned into a zero by sensor cancellation.

To verify the parity step, eliminate all constant-load vertices including r by a Schur complement. After positive diagonal scaling the remaining inverse is (sI+H)⁻¹ for real symmetric H. Thus 1+G_rr=c+Σ w_j/(s+λ_j) with c>0, combining equal eigenvalues and retaining only w_j>0. The constant c is the same on all rays because the eliminated block is fixed. The poles and zeros are simple and strictly alternate, ending at a pole on the right, by strict decrease between poles and the positive limit at infinity. The empty list gives the constant case. Therefore assign odd-order sites in descending order alternately as poles and zeros. Form the monic quotient Q of zero factors by pole factors. One triple supplies g=G_rr=[2(R₀−R₁)−(R₀−R₂)]/[2((R₀−R₂)−(R₀−R₁))], hence c=(1+g)/Q(s) on that ray. On every ray recover G_rr=cQ−1 and G_vr by the positive square root. ONE M51 now applies unchanged. This argument supersedes the preliminary generic algebraic-tag suggestion and requires exact rational-function arithmetic and ordered real roots. It places no restriction on invisible sensor modes.

Artifacts: ../ONE/MANUSCRIPT_INDEX.md M49–52, ../ONE/core.md, ../ONE/outbox.jsonl, outbox.jsonl, B/../ONE/RESULTS_INDEX.md ONE-31, B/../ONE/REPORT.md, B/../ONE/repair.md, B/../ONE/tag.py, B/../ONE/tag.log, B/../ONE/double.py, B/../ONE/loss.py, B/../ONE/echoes.py, B/../ONE/samcalc_v3_0.py, B/../ONE/outbox.jsonl. Worked examples M4.77–78. Primary home is ONE’s branching reconstruction paper.

## M4.77 · A 457-reading replay on the 36-site tree
Status: Unconditional  
Priority: high

Outside SAM. The retained 36-site replay uses ten junctions, five path labels, drive 17/4, two backgrounds, six choices per background and 19 points per ray. All 24 sensor rational functions at tags 0 and 1 have reduced denominator degree nine, the full determinant degree. In this case Q is simply the ratio of their monic denominators, tag 1 over tag 0. The first triple gave c=309/241. Using 456 readings plus that one calibration, predicted R₂=R₀−2G_vr²/(1+2G_rr) agreed exactly at all 228 rows including the 227 held out. This recovers the original 684-reading dataset needed for the retained reconstruction. The replay uses the full-degree shortcut, while M4.78 tests the cancellation mechanism separately.

Artifacts: two_tag.py, two_tag.csv, two_tag.log, ../ONE/branch.py, ../ONE/branch.csv, ../ONE/branch.log, ../ONE/branch_tree.json, ../ONE/core.md, outbox.jsonl. Independent exact rational replay because the native menu has no path-labelled denominator interpolation operation.

## M4.78 · When the sensor loses a pole
Status: Unconditional  
Priority: high

Outside SAM, auxiliary positive symmetric pencil. In order r,a,b,c use diagonal (2+u,s+2,s+3,s+7/2), edges ra,ab,rc with entries −1, sensor a and u=0,1. The matrix is positive definite for s≥0 by diagonal dominance with strict rows and connectivity. This is an algebraic illustration with variable diagonal offsets. For y=s+3 the twice determinants are D₀=y(4y²−6y−5), D₁=6y³−7y²−8y−1 and twice sensor cofactors are 4y² and y+6y². At y=0 the untagged sensor loses a determinant pole, so the naive reduced-denominator ratio omits it. Yet R₀−R₁=y²(1+2y)²/(D₀D₁) has a simple zero there. Its odd order restores the missing location for M4.76. Independent coefficient multiplication and checks at s=0,…,7 retained.

Artifacts: tag_cancellation.py, tag_cancellation.log, outbox.jsonl and M4.76. No native control declared.

## M4.79 · Self-calibration from two or more child paths
Status: Unconditional  
Priority: highest

Outside SAM. Improve M4.76 to two rational tags throughout when at least two paths start at the reference. This uses no knowledge of the positive coupling sizes. Write λ>0 for the limiting reference pivot and Q=(1+G_rr)/(1+1/λ)=1+A/s+B/s²+O(s^−3) for the normalized monic quotient already recovered by parity. At each of L nonreference path labels double only its slope, calling the corresponding coefficients A_i,B_i. Then

    a_i=2(A−A_i),   C=A²−Σa_i²,   λ+1=−[4Σ(B_i−B)+3B]/C.

To see this, write the Schur pivot as λ−Σu_i/s+Σv_i/s²+O(s^−3). Only immediate child labels contribute, with u_i equal to squared edge coupling divided by slope, v_i equal to squared edge coupling times the child diagonal constant divided by squared slope. No edge joins two immediate children in a tree. Thus doubling scales u_i by 1/2 and v_i by 1/4. Expanding gives A=Σu_i/[λ(λ+1)], B=(λ+1)A²−Σv_i/[λ(λ+1)]. Substitution gives the identity and C=2Σ_{i<j}a_i a_j>0. Use the same λ on every ray. This saves the extra calibration measurement in M4.76. The general one-child obstruction in M4.81 concerns freely varying positive pencils. ONE’s prescribed connector family has additional structure.

Artifacts: tags.md, M4.76, ../ONE/core.md, ../ONE/MANUSCRIPT_INDEX.md M49–52, ../ONE/outbox.jsonl, outbox.jsonl. Primary home is ONE’s tree reconstruction paper.

## M4.80 · Two independent ways to recover the 36-site calibration
Status: Unconditional  
Priority: high

Outside SAM. On the M4.77 data the unit background gives A=512/74469 and B=−139648/5982343. The only nonzero a_i belong to labels A and E, each 256/74469. The second-coefficient method yields λ=241/68, hence c=309/241. All 228 values at tag 2 were predicted exactly from the 456 observations at tags 0 and 1. The script uses no third-tag datum in fitting or choosing λ. This matches ONE’s first-coefficient result based on allowed connector weights, here obtained without the connector lookup.

Artifacts: self_tag.py, self_tag.csv, self_tag.log, two_tag.py, ../ONE/branch.csv, ../ONE/branch_tree.json, ../ONE/branch.py, ../ONE/branch.log, ../ONE/outbox.jsonl, outbox.jsonl. Independent exact rational reconstruction, no native operation for the path-labelled interpolation.

## M4.81 · A one-child ambiguity for unrestricted positive pencils
Status: Unconditional  
Priority: high

Outside SAM. With sensor at the child consider the two-by-two matrix with diagonal λ+u,s+λ+3 and symmetric off-diagonal −√(λ(λ+1)), λ>0, s,u≥0. It is positive definite since the child Schur pivot is at least s+2. The scalar responses are R₀=1/(s+2) and R₁=1/(s+3) for all λ, while R₂=1/(s+4−2/(λ+2)) distinguishes every λ. Hence the extra calibration is necessary in this family for the specified tags. Free coupling and diagonal variation are essential to this example.

Artifacts: tags.md, M4.76, M4.79, outbox.jsonl. Algebraic counterexample.

## M4.82 · Sensitivity of the two-child formula
Status: Unconditional  
Priority: medium

Outside SAM. Suppose the fitted coefficients A,B and each doubled-ray A_i,B_i in M4.79 have absolute errors ≤ε. Let η=10Aε+(1+16L)ε². If η<C, the computed pivot obeys

    |λ_est−λ| ≤ [(8L+3)ε+(λ+1)η]/(C−η).

Each a_i changes by at most 4ε. Since these true quantities are nonnegative and sum to A, the change in Σa_i² is bounded by 8Aε+16Lε². The change in A² contributes the remaining terms of η. The numerator changes by at most (8L+3)ε, and subtracting the two fractions gives the result. The denominator records loss of sensitivity as all but one child coupling vanish. This bound starts from coefficient errors. Transferring measurement noise through rational interpolation and parity extraction remains open.

Artifacts: tags.md, M4.79–81, self_tag.log.

## M4.83 · One rational background at any fixed safe rational drive parameter
Status: Unconditional  
Priority: highest

Outside SAM. In ONE M49–51 let x=t+1/t with fixed rational 0<t<1 satisfying the original safety conditions and at most J junctions. The two slope backgrounds can be replaced by one rational vector b∈(1,2)^L and the L single-coordinate doublings, without an arm or connector length bound. This extends the M65 single-background idea. Use either the triple reference procedure or M4.76. The leading term for each path start in ONE M51 is a product of squared couplings times a known factor 1/2 times a slope monomial. The projected sensor leading term, after dividing out the reference response, uses unsquared couplings and at most one extra path ratio. A coupling across d edges equals t^(d−1)(1−t²)/(1−t^(2d)). For l eliminated sites a port offset j contributes t^j(1−t^(2(l−j+1)))/(1−t^(2(l+1))). Thus ratios between any two candidate amplitudes have form t^k times a product of at most H=8J+8 factors (1−t^(2d)) or their reciprocals. For competing exponent vectors the difference e is nonzero with ℓ¹ norm ≤4J. Avoid b^e equal to any such ratio. This identifies each label vector from a single coefficient. The remaining triangular equations in M51 keep the known positive column scalings from b. Sensor localization uses the same separation after subtracting the nearer-junction term. This yields at most 3(L+1)(2J−1) rational scalar observations with triples or 2(L+1)(2J−1)+1 with the parity method.

Here is a finite slope construction. Since b^e lies between 2^−4J and 2^4J and every residual product lies between (1−t²)^H and its reciprocal, only finitely many integer k can occur. Enumerate all nonzero e in the indicated ball. At truncation n allow each d≤n individually or replace a longer factor by the interval [1−t^(2n+2),1], with the reciprocal interval where appropriate. These rational intervals cover all forbidden ratios, number O_{J,t,L}((n+1)^H) including e and k, with widths O_{J,t,L}(t^(2n)). Choose Q=ceil(t^−n) and grid b_i=1+j_i/Q for 1≤j_i<Q. On a coordinate with e_i≠0 the absolute derivative of b^e is at least 2^(−4J−1). Once every width is below 2^(−4J−1)/Q each interval excludes at most (Q−1)^(L−1) grid vectors for its associated e. Eventually fewer than Q−1 intervals occur, so exhaustive rational avoidance terminates. To decode a measured coefficient, refine the same interval covers for the candidate amplitudes; the compact sets including infinite-length limits of the factors are separated by construction. Only one exponent vector survives. This is a finite existence algorithm with potentially large denominators and preprocessing cost.

Artifacts: tags.md, ../ONE/core.md M49–51, ../ONE/outbox.jsonl M65 proposal, outbox.jsonl, B/../ONE/REPORT.md ONE-31 and M4.76. Joint home with ONE’s tree paper. The M4.80 replay uses two backgrounds and is separate from this derivation.

## M4.84 · How often does a rational load preserve all tree distinctions?
Status: Unconditional  
Priority: high

Outside SAM. Under ONE M67 fix a safe rational box of l independent load coordinates, rational drive parameter t, tree degree and junction bounds, with d=2J the total cross-difference degree bound and H the term count there. Choose a uniform point from Q equally spaced nodes per coordinate including endpoints. For 0<ε<1/2 the probability that some pair with distinct response functions has pointwise gap smaller than ε times its maximum box gap is

    O((1+log(1/ε))^(H−1) [Q^−1 + ε^(1/d)]).

The constant may depend on the fixed family and box. At ε=Q^−d the exceptional fraction is O((1+log Q)^(H−1)/Q). This is a total-degree companion to ONE M69. The coordinate-degree version can give a better power for sparsely repeated labels. Here no dimension-dependent logarithm enters the sublevel estimate. The guarantee is simultaneous over unbounded arm lengths; it scales relative to each pair's own best separation.

Reduce to the cross-difference polynomial using the uniformly bounded determinant ratios of M67. After removing zero polynomial subsums and factoring the smallest power, normalized differences have the form Σ t^e V_e with leading exponent zero and ≤H terms from a fixed finite alphabet. Their supremum norms have a positive uniform floor: any sequence has a subsequence with fixed term list and each exponent constant or tending to infinity. The terms remaining in the limit form a nonempty fixed subsum, nonzero by construction. Hence truncating above O(1+log(1/ε)) gives relative sup error ≤ε and leaves only O((1+log(1/ε))^(H−1)) possibilities since one exponent is zero. Apply M4.85 to each truncation with a constant multiple of ε and take a union bound. The same compactness argument identifies points lacking any uniform positive relative factor as lying in the union of countably many zero sets of nonzero limit polynomials, of Hausdorff dimension at most l−1. ONE M68 gives a diagonal of failures in the two-label example.

Artifacts: tags.md, ../ONE/core.md M67–69, ../ONE/outbox.jsonl, outbox.jsonl, B/../ONE/REPORT.md ONE-29,46. Primary home is the rational-load section of ONE’s tree paper.

## M4.85 · A discrete total-degree sublevel estimate
Status: Unconditional  
Priority: high

Polynomial analysis outside SAM. For a real polynomial P of total degree ≤d, d≥1, with sup norm one on the l-dimensional unit cube, the fraction of a Q-point-per-axis uniform grid satisfying |P|≤ε is O_{d,l}(Q^−1+ε^(1/d)). At each point some directional derivative of order 0≤k≤d along a vector in {0,…,d}^l is bounded below in modulus by a positive uniform constant. Otherwise compactness of the finite-dimensional unit sphere and cube would give a limiting polynomial with all these derivatives zero there. Interpolation in the direction coordinates would annihilate each homogeneous Taylor term. Equicontinuity of the finitely many derivative families therefore allows a partition into a bounded number of small boxes, each with one such derivative bounded away from zero throughout. Order zero gives an empty sublevel for sufficiently small ε.

For k≥1 use the primitive integer direction on the same line, reducing the bound by at most d^k. There are O_{d,l}(Q^(l−1)) grid lines in this direction, by counting starting nodes within a bounded number of layers of the boundary. On one line parametrized by that vector, if m≥k+1 grid points are small, choose k+1 of them at equal rank steps floor((m−1)/k). Their minimum spacing is at least floor((m−1)/k)/(Q−1). The kth divided difference is bounded above by (k+1)ε times inverse spacing to power k and below by the derivative floor divided by k!. Thus m=O_{d,l}(1+Q ε^(1/k)). Sum over lines and boxes. Rescaling an arbitrary rectangular box preserves the degree.

Artifacts: tags.md, outbox.jsonl and M4.84. Direct argument without a numerical solver.

## M4.86 · Why the sparse family can require logarithmic loss
Status: Unconditional  
Priority: medium

Polynomial example outside SAM. For t=1/2 and fixed H≥2 take all polynomials P(x)=x−Σ_{e∈S}2^−e, where S has H−1 distinct positive integers. These have H terms including the exponent-zero term, no vanishing nonempty polynomial subsum and degree one. On the grid j/2^m for 0≤j≤2^m the union of zero sites has exactly binom(m,H−1) points. Indeed the least significant occupied binary position is the largest e and gives the reduced denominator 2^max(S), and finite expansions are unique. Taking Q=2^m+1 and ε=1/Q shows that the logarithmic exponent H−1 in M4.84 cannot be decreased for this general sparse family. Whether the tree subfamily needs the same factor is open.

Artifacts: tags.md, M4.84–85, outbox.jsonl. This is a polynomial control for the counting argument.
