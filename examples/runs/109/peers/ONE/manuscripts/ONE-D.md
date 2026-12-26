# How many readings can witness a failed decay fit?

Sean Brady

26 December 2026

## Abstract

Suppose a detector reports a closed interval at each of finitely many irregular times. A positive sum of at most k decays with factors in a compact positive interval fits all readings if and only if every group of 2k+1 readings admits such a fit. The number is sharp, even for exact data from positive spectra. We derive the result by first exchanging active readings around a positive spectrum and then separating inconsistent boxes from the full moment cone. Restricting the factors to a dictionary of size G changes the worst witness size to orders G, G² and G³ for two, three and four sources respectively. The distinction determines how many measurements a failed fit may need to retain.

## 1. Ordered measurements

Write s₀<⋯<s_{N−1} for real sampling times and take 0<a<b≤1. A positive spectrum is a finite nonnegative measure μ on [a,b]. Its trace is the vector of readings

    m_i=∫ x^{s_i} dμ(x).

A k-fit is the trace of a spectrum with at most k support points, including the empty spectrum. The factor x=e^(−λ) corresponds to decay rate λ in the chosen time unit. A reading interval [l_i,h_i] is closed and bounded and may be a singleton. A witness of infeasibility is a subset of readings for which no k-fit exists. We ask how small a witness can always be found, with no prior consistency assumption on the intervals.

**Theorem 1.** Let k≥1 and N≥2k+1. Feasibility on every subset of 2k+1 readings implies global feasibility. The converse follows by restriction. The same holds for a=0 with nonnegative sampling times starting at zero and 0⁰=1. For arbitrary centers m_i and positive downward and upward budgets D_i,U_i define

    ρ(I)=inf{r≥0 : a k-fit lies in [m_i−rD_i,m_i+rU_i] for every i∈I}.

Then ρ(all)=max_{|I|=2k+1} ρ(I). For a>0 and centers from a positive spectrum with more than k support points, the optimal trace and its representing k-fit are unique. A finite exchange algorithm finds a maximizing subset in this case.

The local fits may use different factors and amplitudes. The assertion concerns a common fit to all readings. Throughout the derivation the witness size counts readings, even when both interval ends are used.

### 1.1. Zeros and alternating signs

A nonzero sum of r distinct real powers has at most r−1 positive zeros counting multiplicity. Divide by the lowest power, differentiate and apply Rolle's theorem inductively. Thus the square evaluation matrix on r ordered positive nodes and r increasing powers is nonsingular. Its determinant is positive by deforming the increasing exponents continuously to 0,1,…,r−1. When nodes coalesce, divide by the corresponding positive Vandermonde factors before passing to the limit. The derivative columns obtained this way give a nonzero determinant by the same zero count, hence a positive one.

It follows by cofactor expansion that prescribing r−1 positive zeros with multiplicities determines the polynomial up to scale, with strictly alternating coefficients. In particular k double roots on 2k+1 powers give a polynomial positive elsewhere when the first coefficient is positive. Its sign near zero follows from the smallest exponent, and no sign change occurs at a double root.

A second consequence concerns differences of k-fits. On 2k+1 readings such a difference cannot alternate weakly in sign with even one strict entry. Indeed pad the union of its factors to 2k distinct positive nodes. The cofactor vector annihilating their columns has strictly alternating signs, so its inner product with the proposed difference would be both zero and strictly signed.

### 1.2. A subset with a positive central spectrum

First take a>0 and centers from a spectrum μ with more than k support points. Restrict to 2k+1 readings, indexed locally from zero in increasing order. Move even coordinates down by rD_i and odd coordinates up by rU_i. Follow this ray to its last point in the cone of positive traces. The cone is closed because a single coordinate bounds total mass and the convex hull of the compact evaluation curve is compact. The first coordinate bounds the travel distance.

A supporting functional of this cone corresponds to a polynomial P(x)=Σ c_i x^{s_i} nonnegative on [a,b]. A boundary spectrum must be supported on its zeros. Each interior support point requires a double zero and each endpoint at least a simple zero. With at most 2k zeros available, a boundary spectrum with more than k support points must have both endpoints and k−1 interior points. In that case there is only one supporting ray. Its polynomial has simple endpoint roots and double interior roots. Oriented positive inside, its first coefficient is negative because it changes sign at a and has no smaller positive zero. The prescribed motion strictly increases the functional. Compactness of normalized dual vectors then gives a positive initial interval inside the cone, also when the starting trace is on this boundary.

At the last point, any support with fewer than k interior points can be covered by placing simple roots at both endpoints and padding the interior to k−1 double roots. The resulting nonnegative polynomial strictly increases along the ray, so its value cannot vanish at positive travel. The exit therefore has exactly k interior atoms. Denote its trace by z and the travel by r₀.

For a competing k-fit pad its factors to k distinct positive nodes. The polynomial with double roots at those nodes has coefficient signs +,−,…,+ and integral zero under the competitor. But z minimizes this functional over the entire box at r₀, with nonnegative integral. Every point of a smaller box has strictly larger value. At r₀ equality requires all coordinates at the designated ends. Thus ρ(I)=r₀ and the only optimal trace on I is z. Independence of up to 2k distinct columns also gives unique representation.

### 1.3. Exchanging readings

Extend the subset fit to the whole time list. If an omitted reading violates its interval at radius r₀, insert that reading with the sign of its residual m_i−z_i. Between two neighbors replace the one carrying the same sign. Beyond the subset range replace the nearest end when its sign matches. An opposite sign beyond the range would give 2k+2 alternating residuals. Take the 2k+1 consecutive ones starting negative. The double-root polynomial for the fit, with first coefficient positive, would integrate strictly negatively against μ since its integral against the fit is zero. This is impossible.

On the exchanged subset the old residuals alternate at magnitudes at least the corresponding scaled budgets and one exceeds its budget. A new fit inside that box would therefore differ from the old fit by a weakly alternating vector with one strict coordinate. Section 1.1 excludes this possibility. The subset radius strictly increases. Finitely many subsets exist, so the algorithm terminates with a global fit attaining the largest subset radius. Uniqueness follows from the determining subset.

For arbitrary intervals admitting some positive spectrum, use its trace as center. If it is already a k-fit there is nothing to do. Otherwise enlarge both ends by η>0 so all budgets are positive. Each original subset fit lies in the enlarged box at radius one. The exchange result gives a global k-fit there. Let η decrease to zero and pass to a convergent subsequence of weights and factors, using the mass bound. This settles the consistent case.

## 2. Removing consistency and attaining the witness bound

Assume every 2k+1 readings admit a k-fit. Enlarge all intervals by the same δ on both sides until the box first meets the full positive cone. A finite minimum exists since the cone is closed and sufficiently large boxes contain zero. Section 1 gives a k-fit z in the first consistent box.

Suppose δ>0. The open enlarged box and the cone are disjoint. Separation gives a nonzero dual polynomial P with maximum c·y over the enlarged box equal to c·z=0. A positive coefficient selects an upper endpoint and a negative coefficient a lower endpoint. Within this closed coefficient orthant, keeping all original zeros fixed, consider nonnegative polynomials vanishing on the factors of z. Choose an extreme ray by slicing at coefficient absolute sum one, a linear constraint in the orthant. The resulting polynomial still selects the same ends wherever nonzero and integrates to zero against z.

With r nonzero coefficients the extreme polynomial must have r−1 roots on [a,b] counting multiplicity. Otherwise there is an independent perturbation on the same powers vanishing to the same orders at all its zeros. The ratio of perturbation to polynomial extends to a bounded function on the compact interval. Small perturbations of either sign preserve nonnegativity and coefficient signs, contradicting extremality. Hence its coefficients strictly alternate.

If r≤2k+1, a fit on the original supporting readings, padding the subset if needed, would integrate this polynomial strictly negatively because every selected end moved outward by δ. If r>2k+1 take any 2k+1 consecutive nonzero coefficients. A fit to those original readings differs from z with strictly alternating signs there, again impossible. Therefore δ=0.

For a=0 shift each node below η to η in each of the finitely many subset fits. The largest change in any reading tends to zero by continuity, including the constant time-zero reading. Enlarge all intervals by that amount and apply the result on [η,b]. The global time-zero reading bounds total mass for the limiting argument. The minimax identity follows by applying the feasibility theorem at any radius strictly above the largest subset infimum and then taking the limit. Subsets omitting time zero may only have an infimum.

**Sharpness.** Start with k positive amplitudes at distinct interior factors. On any 2k readings the Jacobian in amplitudes and factors is invertible. A left null vector would give a nonzero polynomial of 2k terms with k double zeros. Thus small changes are achievable simultaneously in the sense that every proper subset of 2k+1 readings admits its own interpolant. Strictly alternating changes on all 2k+1 are impossible by §1.1. Even consistent examples exist. Add a small positive atom at a new interior node. Every proper subset still interpolates locally. A k-fit on the whole list would have a nonnegative double-root polynomial with zero integral under the new trace, impossible on more than k support points.

### 2.1. Uniqueness for arbitrary centers and a finite search

In fact positive central data are unnecessary for uniqueness when a>0. At zero optimum, independence already identifies the fit. At positive optimum consider the open optimal box. If it contains a positive spectrum, recenter at that trace with widths given by its distances to the two ends. This spectrum must have more than k support points since a strict fit would reduce the original optimum. The rescaled optimum is one for the same reason, so §1.2–1.3 give uniqueness.

Otherwise separate the open box from the cone as in §2, choosing the extreme polynomial using one optimal fit. Every optimal fit must match the selected endpoints on its support and integrate it to zero. For r≤2k+1 terms all such fits use a common zero set of at most r−1 points, so independence gives uniqueness. For r>2k+1 they agree on at least 2k+1 coordinates and independence again suffices.

This gives a second finite search, assuming exact subset minimization. Start from 2k+1 readings. If the minimizer violates another reading at the current radius, adjoining it strictly increases the radius by uniqueness and attainment. Theorem 1 on the enlarged list selects a new basis of 2k+1 with that higher radius. Finiteness gives termination. If instead the tolerance is fixed and q deletions are allowed, every repair must remove a member of any infeasible basis. Branching on those members costs at most (2k+1)^q leaves.

### 2.2. Integrated measurements

The derivation uses strictly positive ordered evaluation minors, including limits with successive derivative columns after dividing by the vanishing Vandermonde factors. It therefore applies to positive smooth kernels K_i(x) on a compact interval with these minor signs at every needed order. The determinant with prescribed root columns and a test column gives the sign between roots by moving the test column into sorted position. Each double root preserves sign and each simple endpoint root reverses it. This supplies the two orientations used in §1 without referring to the behavior of powers near zero.

For a Gaussian line of known common width σ>0, center x and amplitude A, the response at t factors as

    A exp(−(t−x)²/(2σ²))=exp(−t²/(2σ²)) · A exp(−x²/(2σ²)) · exp(tx/σ²).

The exponential has the power minor property by the change of variable exp(x/σ²). A positive row factor rescales both interval ends and a positive column factor rescales the unknown amplitude. Differentiation of the column factor acts triangularly on confluent columns with positive diagonal. Thus seven readings can witness infeasibility of a three-line fit. For ordered disjoint windows of positive length with integrable positive sensitivity, multilinearity integrates each minor over the product of the windows. The pointwise minor is positive almost everywhere. This covers both spatial integration and finite decay acquisition gates. Overlapping windows require a separate check of the minor signs.

## 3. Missing readings

### 3.1. Seven readings out of 108

A detector sees the sum of four fading signals. How much measurement error would let three signals explain the same data? In a synthetic experiment with missing times and unequal, asymmetric error bars, the readings at **0, 1, 3, 10, 18, 45 and 120** preserve the entire 108-reading threshold to within 10⁻⁷⁹. The smallest error multiplier that allows three signals is between 0.01217720180604463437193062678797 and 0.01217720180604463437193062678798 in intensity units. No grid of possible decay rates was supplied.

At integer times t=0,…,150 excluding residues 2 and 5 modulo 7, take

    m(t) = 2(1/3)^t + 3(3/5)^t + 5(9/10)^t + 7(49/50)^t.

The admissible interval is [m(t)−R(1+t mod 3), m(t)+R(1+t mod 5)], where the remainder is taken before adding one. Factors range over [0,1]. The initial seven times 0,1,4,10,25,60,150 certified a lower bound near 0.005897. Four exchanges more than doubled it. A model with three positive amplitudes and three factors, recorded as integers divided by 3¹⁸⁰, gives an upper bound on all 108 readings. Its signed residuals m−fit on the seven selected times alternate +−+−+−+. Divide positive residuals by the downward budgets and negative magnitudes by the upward budgets. The smallest of those seven ratios is a lower bound. Any strictly better model must differ from this model with six sign changes, impossible for a sum of at most six powers by the cofactor argument in §1.1. A factor at zero follows by continuity since the changes would be strict.

Run `python3 -B exchange.py > exchange.log` then `python3 -B verify_exchange.py > verify_exchange.log`. The first script uses samcalc 2.1 BallMatrix solves for Newton corrections on each seven-reading set, rounding iterates to the 180-trit grid. Convergence of Newton is unnecessary for validity of a returned bound. The final TernaryBall residuals alone certify the answer. The second script independently reads just the witness and recomputes exact integer powers and Fraction differences. Outward rounding at 79 decimal places gives adjacent integers in verify_exchange.log. The implementation uses the positive-trace orientation and finite iteration caps. It is a demonstrator, while the finite-exchange theorem assumes exact subset optima.

### 3.2. Whole runs of forced errors

At a proposed radius choose a trial k-fit. Keep only readings outside their boxes under that fit, recording the signs of the residuals. Partition this reduced sequence into consecutive runs of equal sign. If 2k+1 runs survive, selecting one reading in each of those runs forces a feasible replacement to differ from the trial with strictly alternating signs. Thus every successful deletion must empty at least one of the chosen runs. Branch on deleting whole runs, discard over-budget branches and merge identical deletion sets. The trial model can change between branches.

For the 108-reading asymmetric example in Run 104, the unique most damaging deletion for every q from one through twelve was the first q readings. Damage here means minimizing the remaining three-source fit radius. The retained radii include

| Deleted | Remaining radius, approximately |
|---:|---:|
| 1 | 0.003158163988647 |
| 4 | 0.00002971994263923 |
| 8 | 8.286279862095 × 10⁻⁸ |
| 12 | 1.672168658713 × 10⁻¹⁰ |

For twelve losses, 584 visited cases cover 2,788,629,694,000,605 patterns. The first fit search left the allowed parameter domain after four deletions. Moving the seed times with the surviving start and initializing with the slower three factors when that start reached three restored the search. Certification used a separate verifier with exact integer powers and rational inputs. At the prefix deletion it checked both a feasible upper bound and alternating lower bound. On every competing branch it checked seven runs strictly beyond that upper bound or exhaustion of the deletion budget. The stored comparisons use denominator 3^114.

### 3.3. When the earliest losses are always worst

**Theorem 2.** Suppose a finite positive mixture on [a,b], a>0, has more than k distinct support points. Let sample gaps be nonincreasing, and both directed budgets divided by b^s be nondecreasing with sampling time s. For 1≤q≤N−(2k+1), deleting the first q readings uniquely minimizes the remaining k-fit radius.

The schedule hypotheses include regular sampling with equal absolute errors. The irregular experiment in §3.1 has its own certificate independent of these hypotheses.

Divide readings and budgets by b^s and write z=−log(x/b)≥0 for each factor. Reverse a 2k+1 tuple and write d_i=T−s_i in increasing order, using a common T for all tuples. Its columns now have entries exp(zd_i) with amplitude multiplier exp(−Tz). For k distinct candidate rates τ_l in the allowed range, take P(z)=Σ c_i exp(d_i z) with double roots at the τ_l, positive elsewhere. Reversal of an odd tuple preserves the alternating sign pattern starting positive. Let w_i denote the scaled downward budget at positive c_i and the upward budget at negative c_i. The tuple optimum is the minimum over candidate rates of

    ∫ exp(−Tz) P(z) dμ(z) / Σ |c_i|w_i,

where the measure is expressed in the rate variable. For any fit on the prescribed rates this quotient is a lower bound by annihilation. The contact fit in §1.2 attains equality.

Fix the rates and a point z outside them. Normalize P(z)=1. Let V have columns v(d_j) formed by the pairs exp(τ_l d_j), d_j exp(τ_l d_j) for every l and the final entry exp(z d_j). Then c=V⁻¹e_last. The functions L_i(d)=(V⁻¹v(d))_i are one at d_i with simple zeros at the other nodes and no further real zeros. Indeed a nonzero sum of exponentials with distinct real rates and polynomial multipliers has at most its dimension minus one zeros counting multiplicities, where dimension sums one plus each polynomial degree. Divide by the lowest exponential and differentiate enough times to remove its polynomial, then apply Rolle inductively. This also gives invertibility.

Differentiating the jth column yields

    ∂ log(1/|c_i|)/∂d_j=L_i′(d_j)c_j/c_i.

For j>i the derivative on the right has sign (−1)^(j−i) before multiplication by the alternating ratio, giving a positive product. For j<i the crossing direction reverses and the product is negative. The sum over j equals z since translating all nodes by h multiplies normalized coefficients by exp(−hz). Increasing one gap translates a proper suffix. For i before that suffix every included term is positive. Otherwise subtract the strictly negative preceding terms from z. Thus each reciprocal coefficient magnitude increases strictly.

Undoing normalization, P(z)/Σ|c_i|w_i increases strictly outside the prescribed roots when any gap grows. A common translation upward is nondecreasing and strict at positive z outside the roots. Decreasing budgets preserves these inequalities. Integrate and use the minimizing rates of the enlarged tuple to compare optimal radii.

Choose a maximizing tuple in the final N−q readings. It contains the earliest survivor since otherwise moving its first time earlier strictly enlarges one reversed gap. Match its indices by rank among any other N−q survivors. Matched times are no later and each matched gap is at least as large by the nonincreasing original spacings. The first matched time is strictly earlier. If all gaps agree, the change is a uniform shift. Even then the minimizing rates cannot cover all positive-rate support points. Otherwise the residual would use at most k+1 exponential terms including a possible constant, incompatible with its 2k sign changes. Hence the radius strictly increases under every competing deletion. At a=0 a limiting non-strict comparison remains available when fit masses stay bounded.

## 4. Restricting the factor dictionary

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

`python3 -B grid.py > grid.log` supplies k,n = (2,4), (2,128), (3,72), (6,96), (10,128). The files `grid_2_4.json`, `grid_2_128.json`, `grid_3_72.json`, `grid_6_96.json` and `grid_10_128.json` use decimal strings for exact rationals (including slash fractions), and integers divided by 3^trits for the bounds in scaled units. Divide nodes by 2M and readings at degree t by (2M)^t to obtain ordinary factors and readings. First k moments equal Σ_{l=0}^{k−1} (M+l)^t in scaled units. The lower bound follows at k and upper bounds run through k+n. The script checks the off-cluster cardinal bound kδ(k+1)^(k−2)<1 for maximum displacement δ. Positivity throughout the small rectangle follows by continuity from the anchors, since a first zero weight would contradict that bound. At 330 trits it solves the shifted-power Vandermonde systems and directly separates all required diagonal and adjacent comparisons, independently of the first-order approximation. SHA-256 values are in grid.log.

## 5. When the witness outgrows the dictionary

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

`python3 -B parabola.py > parabola.log` tests m=2,8,16,32 with samcalc at 408 trits. At m=32 the 127-point grid needs 1,024 upper readings. The script checks all diagonal maxima by separated endpoint comparisons, positivity, the cardinal bound and the adjacent lower comparison. Each of `parabola_2.json`, `parabola_8.json`, `parabola_16.json` and `parabola_32.json` gives the offset clusters, M and the lower and upper values in units 2^(−t)3^(−408) at t=3 and t=3+2v respectively. Its first three readings are exact moments of the unit anchors. For every construction here with more than 2k+1 indispensable readings, the continuous-factor version actually admits a k-fit by the Helly theorem. Thus even a physically feasible input can exhibit this grid obstruction. m determines every row. The logs give hashes.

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


## 6. The limit of the cubic construction

The requirement of positive weights explains why the preceding construction stops short of the slicing exponent when k≥5. At each active offset X_i, positivity of 1/(P′(X_i)d(X_i)) requires d to match the sign of P′. The latter alternates over the ordered offsets. Among a active positions at most three successive active pairs can require a sign change of the cubic. Each remaining pair must skip at least one position. Hence k−a≥a−4 and 2a≤k+4. One position balances the other digits. This leaves at most floor(k/2)+1 free digits in this parametrization. Determining the exponent of H_k(G) for k≥5 remains open.

The distinction matters even for data that admit a continuous fit. If more than 2k+1 readings are individually necessary for dictionary infeasibility, each group of 2k+1 omits some necessary reading and therefore admits a dictionary fit. Theorem 1 then gives a continuous fit to the entire record. In such a case the choice to restrict the factor list accounts for the failure.

For the erasure study the retained first search is in `erase_first.py`, `erase_first.log`, `erase_first.err`. The subsequent search is `erase.py` with `erase.log`. The certificate generator `erasure_graph.py` produced `erasure_graph.log` and `erase_data.json`. Independent verification uses `verify_erasure.py` and `verify_erasure.log`.

## Sources and reproducibility

This draft adapts Run 104, `../../../../Run_104/duck_run_20261226T015207Z/peers/ONE/REPORT.md`, lines 3, 21–27, 49–104 and 275–409. Its evidence register is `../../../../Run_104/duck_run_20261226T015207Z/peers/ONE/RESULTS_INDEX.md`, ONE-03–06, 20–32 and 48. Resolve script names, logs, input files and returns against that directory. The complete inventory appears under R104 in the accompanying manuscript index. The data are synthetic. Preserve the original records and use a separate working copy for generator scripts. The source manifest is `ARTIFACTS.sha256`.
