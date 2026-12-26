# Sparse positive spectra on finite and separated grids

Sean Brady  
26 December 2026

## Abstract

Discretizing the possible factors changes how many measurements can be necessary to exclude a sparse fit. We give sharp growth orders through four sources. For pairs of sparse spectra we derive the worst amplitude ambiguity via alternating extremizers. Under separation, unequal error allowances can make three sites harder to distinguish than four, and the construction persists at every sparsity of at least two.

## Model

A positive decay record has m(t)=Σ_i a_i x_i^t with a_i>0 and distinct retained intensity factors 0<x_i≤1. Missing sources have zero weight and repeated factors combine. At integer times write m_j=m(j) and H=(m_(i+j)) for the Hankel matrix indexed from zero. The k-source threshold is the least multiplier of the specified reading errors permitting a fit by at most k atoms. All numerical examples use synthetic data.

## The continuous benchmark

On a compact positive interval of allowed factors, whenever every 2k+1 measurement boxes can each be fit jointly by at most k sources, the entire list admits such a fit. The argument below establishes the comparison used in our discrete constructions.

## Sharp Helly theorem for irregular, noisy or inconsistent measurements

**For arbitrary closed bounded measurement intervals, a single positive mixture of at most k decays fits all the readings iff each group of 2k+1 readings admits such a fit.** Here positive mixtures include zero, factors lie in a common compact interval [a,b], 0<a<b≤1, and times are arbitrary distinct real numbers. Assume N≥2k+1. No physical consistency assumption is needed. For [0,b] use nonnegative times including zero, with 0⁰=1. The number 2k+1 is sharp. The same equivalence gives the exact global minimax error as the maximum subset error, for arbitrary data and positive unequal two-sided budgets.

A box can miss the whole positive moment cone, or it can meet the cone but miss every k-atom representation. Both cases have short certificates. The consistency removal uses the positive-trace exchange lemma in the next section. In the zero-endpoint version distances on subsets omitting time zero are understood as infima. Enlarging the boxes by an arbitrarily small amount and passing to the global limit handles such subsets.

### Removing consistency

Suppose every 2k+1 subset admits a k-fit. Inflate all intervals equally by δ≥0 on both sides to the first δ admitting any positive spectrum. This minimum exists by closedness of the full moment cone. The consistent case below supplies a global k-fit z in those enlarged boxes. Assume δ>0. Separate the open enlarged box from the cone, obtaining nonzero coefficients c with P(x)=Σ c_i x^s_i ≥0 on [a,b] and max c·y over the enlarged box equal to c·z=0. Thus every nonzero c_i selects the upper end for positive sign or the lower for negative sign.

Choose an extreme ray of nonnegative polynomials with coefficients in this same closed orthant (original zeros fixed) and vanishing on the factors of z. Such a ray exists by slicing with coefficient ℓ¹ norm one. This new polynomial still has zero integral under z and selects the same ends wherever nonzero. If it has r terms it has exactly r−1 roots counting multiplicity on [a,b]. Otherwise one can perturb in both directions within its support by an independent polynomial vanishing to at least the same orders at all its roots. The perturbation divided by the extreme polynomial extends to a bounded function on the compact interval, and small perturbations preserve every strict coefficient sign. This contradicts extremality. Hence coefficients strictly alternate on the support by the zero-count lemma below.

If r≤2k+1, any original fit on those readings integrates the polynomial strictly negatively, impossible. Otherwise select 2k+1 consecutive nonzero terms. An original subset fit differs from z with strictly alternating signs there because the uninflated boxes lie strictly inside. A difference of two k-fits cannot have this many alternations, by the cofactor argument below. This contradiction gives δ=0. For a=0, first shift nodes below η to η in each of the finitely many subset fits, enlarging all boxes by the maximum change, which tends to zero. Apply the positive-endpoint result and pass to a convergent subsequence of global k-fits using the time-zero mass bound.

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

The numerical check supplies k,n = (2,4), (2,128), (3,72), (6,96), (10,128). We use decimal strings for exact rationals (including slash fractions), and integers divided by 3^trits for the bounds in scaled units. Divide nodes by 2M and readings at degree t by (2M)^t to obtain ordinary factors and readings. First k moments equal Σ_{l=0}^{k−1} (M+l)^t in scaled units. The lower bound follows at k and upper bounds run through k+n. The calculation checks the off-cluster cardinal bound kδ(k+1)^(k−2)<1 for maximum displacement δ. Positivity throughout the small rectangle follows by continuity from the anchors, since a first zero weight would contradict that bound. At 330 trits it solves the shifted-power Vandermonde systems and directly separates all required diagonal and adjacent comparisons, independently of the first-order approximation. 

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

The numerical check tests m=2,8,16,32 with interval arithmetic at 408 trits. At m=32 the 127-point grid needs 1,024 upper readings. The calculation checks all diagonal maxima by separated endpoint comparisons, positivity, the cardinal bound and the adjacent lower comparison. Each example gives the offset clusters, M and the lower and upper values in units 2^(−t)3^(−408) at t=3 and t=3+2v respectively. Its first three readings are exact moments of the unit anchors. For every construction here with more than 2k+1 indispensable readings, the continuous-factor version actually admits a k-fit by the Helly theorem. Thus even a physically feasible input can exhibit this grid obstruction. m determines every row. 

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

The numerical check constructs the rational bounds for (k,m)=(4,4),(6,3),(7,3),(8,10),(12,100),(24,1000). It directly solves and compares every balanced candidate against every lower bound for the first three, with respectively 4,096, 6,561 and 6,561 interval comparisons. For the last three the uniform inequalities cover n=10⁵,10¹⁴,10³⁹. The last M has 5,273 decimal digits. The initial precision was insufficient for the M^(−k−2) differences at k=6. Scaling the precision with k resolved this issue. The 5,273-digit value required a longer decimal output format. 

## From feasibility to amplitude resolution

We now compare two admissible spectra on their combined support. A difference of measurements must lie in the error box. We ask how large its signed mass vector can be.

## R. Only sliding windows are needed for positive spectral dictionaries

Let A be a real strictly totally positive d by N matrix (every increasing square minor positive), d=2k≤N. Let two nonnegative k-sparse amplitude vectors differ by x and suppose |Ax|≤t componentwise, t≥0. For any convex loss F on nonnegative coordinates that is nondecreasing in every coordinate, the exact worst F(|x|) equals
max_{J contiguous, |J|=d} F(embed_J(|A_J⁻¹| t)).
Here the intervals are linear, leaving just N−2k+1 evaluations. There is no bound on total amplitude. The assertion holds for finite continuous F, including weighted ℓ¹, maximum and Euclidean losses. This is a sharp deterministic ambiguity law for fixed candidate grids. For two spectra consistent with the same componentwise error ε use t=2ε, attainable by their midpoint observation.

Indeed take all t_i>0 first. Every d-support inverse has checkerboard signs by cofactors. The same alternating data y_i=(−1)^i t_i reach every absolute bound simultaneously. Each solution has alternating nonzero signs and hence splits into two feasible nonnegative k-sparse spectra. Choose a maximizing support for F(|x|)+δ‖x‖₂² at this fixed y with δ>0. If a node is missing inside the support, insert it with coefficient zero. The unique dependence on the enlarged support alternates by cofactor signs. The two neighbors of the inserted node therefore have the same dependence sign but opposite solution signs. Moving in either direction along the dependence up to the first vanishing old coefficient gives two distinct solutions supported on d sites, with the original point strictly between them. Strict convexity forbids this. Send δ to zero and extend by continuity in t. Padding handles smaller supports. If F is convex and monotone but discontinuous at the boundary, the finite formula still follows directly for nonzero t since all solutions remain strictly alternating whenever any t_i>0. At t=0 only zero is feasible.

The theorem applies both to the decay readings A_ij=q_j^s_i (strictly increasing positive factors, increasing real times) and to the finite-grid positive pole readout A_ij=1/(s_i+λ_j) with increasing positive loads and increasing nonnegative poles and known background. In the former case any square determinant is nonvanishing by repeated Rolle differentiation of exponential sums after dividing out the lowest exponential. Its sign is positive by continuity from ordinary integer exponents. In the latter case use the Cauchy determinant, two positive Vandermonde factors over the product of sums. This connects the measurement papers to a common worst-case algorithm. The grid assumption matters because arbitrarily close continuum nodes permit unbounded mass cancellation.

## S. The worst separated continuum grid

In R use the first d moments (times 0,…,d−1) or d distinct positive Cauchy loads. Let the candidate nodes range over [a,b], 0<a<b, with spacing at least Δ>0 across the union of both supports and b−a≥2(d−1)Δ. For the unweighted ℓ¹ loss, or any permutation-invariant coordinatewise nondecreasing loss unchanged by zero padding, the sharp worst case is the packed grid z_j=b−(d−j)Δ. On this grid take alternating data as in R. The spacing assumption is on the union. Constraints internal to each individual source would still permit two nodes of opposite signs to collide.

Pad any smaller support with zero entries until it has size d. At fewer than d sites, open Δ-neighborhoods cannot cover the entire closed interval, since their total length is at most b−a. The same theorem holds with only b−a≥(d−1)Δ when the support already has size d or admits such padding. The inverse moment row j has coefficient magnitudes given by the coefficients of ∏_{h≠j}(X+z_h) divided by ∏_{h≠j}|z_h−z_j|. Replacing the nodes by the top d packed nodes increases the numerator coefficientwise and decreases the denominator. For the Cauchy inverse the (j,i) magnitude is
∏_h(s_i+z_h) ∏_{q≠i}(s_q+z_j) / [∏_{h≠j}|z_h−z_j| ∏_{q≠i}|s_q−s_i|],
with the same ordering. The checkerboard signs realize simultaneous equality for all component bounds on the packed grid, exactly as in R. The unused extra space is only a sufficient padding condition.

## T. Removing the padding assumption by optimal row selection

For the Cauchy model and ℓ¹ loss in S the sharp conclusion holds already for b−a≥(d−1)Δ, including nonextendible supports of fewer than d sites. Allow p≥d distinct increasing positive loads. For a fixed m≤d and the top m packed nodes let A be their p by m Cauchy matrix. For ℓ¹ loss, the sharp value is exactly min_I 1ᵀ|A_I⁻¹|t_I over m-row choices I. Maximizing over m is unnecessary since the top m are nested in the top d. The d-node packed choice therefore attains the full bound.

Indeed the linear objective with alternating coefficients σ_j=(−1)^j over |Ax|≤t has dual min Σ_i t_i|w_i| subject to Aᵀw=σ. Splitting w into positive and negative parts gives an optimal basic solution using at most m rows, padded to m. By strict total positivity w_I=A_I^−ᵀσ has strictly alternating signs and all entries nonzero. Hence complementary slackness gives A_I x=t_I sign(w_I) and x has the desired alternating signs (or is zero). The absolute inverse upper bound on this same subset holds for every other sign pattern, establishing the formula. Moving any m separated nodes to the top packed m weakly increases each of these bounds by the Cauchy formula in S. The optimizing signed solution is feasible for two nonnegative sources of size ≤k. Padding the packed solution by zero on the remaining bottom nodes leaves every measured value unchanged. This gives the sharp result independently of how much unused space the original nodes have.

## U. Moment grids with uniform tolerances

For moments 0 through d−1 with b≤1 and nondecreasing tolerances, S also holds for b−a≥(d−1)Δ alone. For m actual distinct nodes, use the first m readings and S's coefficient comparison to dominate the absolute masses by those from the alternating first m data on the top m packed nodes. Add one lower packed node at a time. The absolute inverse row polynomial for an existing site z_j gets multiplied by (X+z_new)/(z_j−z_new). Its coefficient pairing with the tolerance vector cannot decrease since t_{i+1}≥t_i and z_j−z_new≤1. The added component is nonnegative. Continuing to d gives the sharp bound, saturated by alternating all d errors. This includes common absolute measurement tolerance on a separated decay spectrum.

## V. Limits of the row comparison

For arbitrary tolerances the one-row time-one inverse 1/z decreases as a node moves upward. Adding a node can also decrease an old constant coefficient since the multiplier at zero is z_new/(z_j−z_new). The following construction shows how this affects the optimum.

## Three separated sites beat the upper packed four

Consider two nonnegative spectra of at most two atoms each with union spacing ≥Δ=1/4, allowed interval [εΔ,(3+ε)Δ], ε=1/100. Use moment rows 0 through 3 with componentwise difference allowances t_j=Δ^j(1,1/1000,1/1000,45/64)_j. At sites Δ(1/4,5/4,9/4) take signed masses (45/32,−9/16,5/32). The positive and negative parts meet the two-atom limit. These are interpolation weights at zero, so the moments divided by Δ^j are (1,0,0,45/64). Their total absolute mass is 17/8. Neither end gap allows an extra Δ-separated site.

In units of Δ the only four-site grid is ε+(0,1,2,3). The alternating interpolant there is T(x−ε) with T(x)=1−20x/3+6x²−4x³/3. By the checkerboard inverse (or signs of the four Lagrange polynomials) the absolute column sums of the inverse Vandermonde are exactly the absolute coefficients of this interpolant. Hence every signed difference on that grid has total absolute mass at most

    T(−ε) + (20/3+12ε+4ε²+6+4ε)/1000 + (4/3)(45/64) < 2.02 < 17/8.

The width condition b−a≥3Δ alone therefore fails for general positive tolerances. 

## Y. The missing moment and its sharp offset threshold

Put m=d−1 odd ≥3, with spacing units Δ, interval [ε,m+ε] in those units and m sites t+j, 0≤j<m, ε<t<1. Signed interpolation weights at 0 are x_j=(−1)^j P(t)/[(t+j)j!(m−1−j)!], P(t)=∏_{j=0}^{m−1}(t+j). Their positive and negative parts have sizes k and k−1. Moments 0 through m are (1,0,…,0,P(t)), the last by the interpolation remainder at 0. Multiply moment l by Δ^l to restore any physical scale. The proposed d-node packed grid with tolerances given by these absolute moments has envelope H(ε)+2^m P(t)/m!, where H(ε)=Σ_j ∏_{i≠j}(ε+i)/[j!(m−j)!] on indices 0 through m, H(0)=1. This follows by summing absolute constant and leading Lagrange coefficients. Its actual supremum cannot exceed that envelope.

At ε=0 the m-site advantage over the envelope divided by 2P(t)/(m−1)! is exactly
D(t)=Σ_{j odd} binom(m−1,j)/(t+j) − 2^(m−1)/m.
Indeed total variation equals one plus twice the negative mass. D decreases strictly. At t=1/2 Jensen's inequality on the odd binomial distribution gives D≥0, strictly for m>3. Its mean is (m−1)/2 by symmetry. At t=1 the binomial sum is (2^(m−1)−1)/m. Thus a unique threshold t* lies in [1/2,1), with equality at the left only for d=4. Every fixed 0<t<t* retains a strict gain for small positive ε and small positive perturbations of the zero tolerances. The scale can put the entire example in (0,1]. This contrasts with uniform tolerance U. For m=3 the choice t=1/4 yields 17/8 against 31/16 at ε=0.

Moreover 1−t* ∼ m/2^m. By the mean value theorem the gap is 1/(m |D′(ξ)|) with ξ between t* and 1. Under the odd binomial distribution J, E[(ξ+J)^−2]∼4/m² uniformly in this interval. Indeed outside a fixed relative neighborhood of m/2 the binomial tail is exponentially small by the exponential moment bound (conditioning costs a factor two), while the integrand is bounded and the relative neighborhood can shrink after the limit. Hence |D′(ξ)|∼2^m/m². The threshold concerns this explicit witness family.

## Z. Exact finite comparison across moment sign regions

An independent integer enumeration for d=4,6,8,10 compared the d-node packed ℓ¹ bound against signed atomic data on integer sites at separation at least 2. Endpoints were [a,a+2(d−1)], a=0 or 1. Candidate sites were strictly positive, including when the reference grid started at zero. For every support of size m, annihilate each choice of m−1 distinct moment rows among 0,…,d−1 by fraction-free elimination. Every such null vector has alternating signs by positivity of generalized Vandermonde minors, hence permits the required split. The ratio tested is the packed absolute inverse bound using the observed absolute moments as tolerances divided by total variation. For a fixed support this tests the minimum: partition its vector space by the signs of all moments. Each cone is pointed by full rank. On the cone the numerator is linear and the denominator subadditive, so a minimum is attained on a ray. Active moment constraints there have rank m−1. The calculation counts opposite rays once.

Across 20,719 supports and 3,424,732 support and row choices the minimum ratios for a=0 in ascending d were 1, 71/83, 445/523, 12283/14051. Each minimum occurs on the odd sites 1 through 2d−3 with moments 1 through d−2 zero. These are precisely the half-step cases. At a=1 all four minima were 1. Rescaling all sites into [0,1] scales matching moment rows on both sides and preserves each ratio.
