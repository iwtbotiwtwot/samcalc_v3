# The cost of processing a paired arithmetic history

Sean Brady

26 December 2026

## Abstract

The terminal coefficients of a paired prime product are independent of insertion order. The intermediate energies and relative costs depend strongly on the order. We study the maximum augmented energy B and the accumulated relative squared jump Q. Their product bounds the squared size of each individual insertion. We obtain a lower bound for the logarithmic growth exponent of BQ in terms of the rightmost zero edge of the Riemann zeta function. For a prefix supported on two clusters of primes, the limiting optimization over partners and orders reduces to a scalar integral. As the number of pairs divided by the square root of the band scale crosses approximately 2.848161785, the optimal fraction of pairs within a cluster jumps from zero to about 44.25%.

## 1. One endpoint, several paths

At cutoff 4,194,304, four orders of the same paired history give the same reported terminal energy, 17.5322087. The product of peak energy and accumulated cost varies by a factor of about 25. The following values use the recorded seven-place peak and cost measurements [R108 O52, M79].

|Fraction of reserved pairs placed first|Peak times cost|
|---|---:|
|Ascending order without reservation|14,559.465|
|One quarter|2,324.602|
|One half|987.254|
|Three quarters|581.887|

We ask when savings of this kind change the growth exponent and how large an intermediate energy is required to obtain them.

### 1.1. Prime pairs and dilations

Pair the primes at least five, allowing a new matching at each real cutoff X. In a complete history insert each pair whose smaller member is at most X. We also study prefixes, explicitly identifying where a statement concerns only the processed pairs. Extend functions by zero below one. Write

    D_p V(x) = V(x/p),       ‖V‖² = ∫[1,X] |V(t)|² dt/t²,

where the upper endpoint of the norm integral is the fixed cutoff X. Starting with V₀ equal to one on [1,X], the next pair (p,q), p<q, acts by

    W_j = D_p V_j + D_q V_j,       V_{j+1} = V_j − W_j.

The commuting dilations give a simple description of V_j(x). Sum over products at most x formed by taking at most one prime per processed pair. A product of d primes contributes (−1)^d, and the empty product contributes one. Commutativity fixes the endpoint for a given collection of pairs. The preceding history in W_j depends on the order.

### 1.2. The energy account

Put E_j=1+‖V_j‖², a_j=⟨V_j,W_j⟩/E_j and b_j=‖W_j‖²/E_j. For a path of m insertions define B=max_{0≤j≤m} E_j and Q=Σ_{j<m} b_j. Expansion of a square gives

    E_{j+1}/E_j = 1−2a_j+b_j,        Σ_{j<m} ‖W_j‖² ≤ BQ.

There is a useful simplification when Q tends to zero. Cauchy–Schwarz gives |a_j|≤√b_j, so every energy ratio approaches one uniformly and the sum of the squared changes of ratio is O(Q). Taylor expansion of the logarithm then yields

    log E_m = log(2−1/X) − 2Σ_{j<m} a_j + O(Q).

Thus a small Q controls the error in tracking signed overlap through the path. A large peak can make Q small by increasing the denominators. Keeping B visible measures that effect.

## 2. Reserving a terminal interval

### 2.1. A uniform split construction

Write L=log X and U=√(L log L). For every matching there is an order with

    Q ≤ exp(−U+o(U)).

Here and below a uniform estimate permits the matching to change with X. The construction [R108 O47] reserves the pairs with at least one member in (X/2,3X/4] and both above X/5. Their number R is comparable to X/L. Indeed, at most π(X/5) candidates can have a smaller partner at most X/5, each remaining pair accounts for at most two candidates, and the prime number theorem gives a positive difference since 1/4>1/5.

Each reserved pair contributes the same jump w=1_{x≥p}+1_{x≥q} wherever it is inserted. Any product with another eligible prime exceeds X. Fix a list of these pairs and let T_k sum its first k jumps. Choose K uniformly from 0 through R. Process the first K reserved pairs, then the other pairs in order of increasing smaller member, then finish the list. During the middle portion the history is V−T_K, where V omits all reserved pairs. The jump itself is independent of K since the dilations only read through X/5.

The interval [3X/4,X] has measure 1/(3X) in dx/x². On it the successive means of T_k are separated by at least one. Projection onto constants gives, for any fixed V and D≥1,

    E(V−T_k) ≥ 1+(mean V−mean T_k)²/(3X),
    Σ_{k=0}^R min(1,D/E(V−T_k)) ≪ √(XD).

For the second line, count the means within √(3XD) of the target and sum an inverse-square tail beyond that distance. Each reserved jump has squared norm at most 20/X. The two reserved portions cost O(X^(−1/2)) together by applying the second line with D=1 separately to the initial and final base histories.

For a middle pair p<q set D_p^*=1+∫[1,X/p] V² dx/x². Changing variables in both dilations and using D_p^*≤E(V−T_K) gives

    b_j ≤ (4/p) min(1,D_p^*/E(V−T_K)),
    expectation of b_j ≪ (L/p) √(D_p^*/X).

To bound the sum, put y=log p. There are at most 2π(p) previously active prime endpoints. Replacing them in an absolute product by the smallest primes, for 0<a≤1/4 we obtain

    |V(x)| ≤ x^(1−a) ∏_{r prime ≤ Cp}(1+r^(a−1)).

The log product is O(exp(ay)+log(2+y)) by partial summation, splitting the integral of exp(au)/u at 1/a. For y≤U/2 take a=log L/U. The log product is o(U), and integration gives D_p^*≪exp(o(U))(X/p)^(1−2a). Summing p^(−3/2+a) costs a bounded factor, so this range costs at most exp(−U+o(U)). For U/2≤y≤2U take a=log L/(2y). The same product bound applies. In each unit interval of y the expected contribution is at most

    exp(−y/2−L log L/(2y)+o(U)) ≤ exp(−U+o(U)).

There are only O(U) intervals. For y>2U the counting bound |V(x)|≤x gives D_p^*≤X/p, so the remaining cost is O(L exp(−U)). This establishes the expectation bound and hence the existence of a split with the asserted cost.

### 2.2. Why the peak persists

We use the active coefficient theorem of the companion study on weighted prime histories [P11, M2.108–110]. For any prefix with X^o(1) endpoints let S denote its active primes. Put s=0 if Σ_{p∈S} log p≤L, and otherwise choose the positive root

    Σ_{p∈S} p^(−s) log p = L.

Then log E/log X=max(0,2s−1)+o(1). This is the unit-weight, active half of that theorem. No condition on the largest partner is needed.

**Dense coverage bound.** Suppose a prefix of X^o(1) pairs contains at least Y^(1−ε+o(1)) distinct endpoints through Y=L^A, with A>2 and 0≤ε<1/2−1/A fixed. Then

    BQ ≥ X^(1−2/A−2ε−o(1)).

Indeed, at σ=1−1/A−ε−δ for any sufficiently small fixed δ>0 the sum defining the root is at least (log 5)Y^(1−ε−σ+o(1)), exceeding L. Let δ decrease to zero. The active theorem gives the desired exponent for the prefix energy. If m is its length, telescoping gives

    ‖1−V_m‖² ≤ m Σ_{j<m} ‖W_j‖² ≤ m BQ.

The prefix energy grows as a positive power, so subtracting the initial function and removing the augmentation leave its exponent unchanged. This yields the estimate. It recovers the dense coverage case of [M2.102] and strengthens the earlier quantitative allowance [M2.104] by using the active theorem in place of a phase concentration estimate.

The same reasoning applies after deleting all steps with both endpoints above X^η for fixed 0<η≤1, working at cutoff X^η with Y=(log X^η)^A. Such steps vanish on the restricted interval. The squared norms there are bounded by their full counterparts, so the resulting lower exponent is multiplied by η. Only the number of retained steps up to the chosen prefix must be subpower.

Take the split order of §2.1. For any fixed η<1 the reserved steps disappear at the restricted cutoff for large X. The ascending middle up through smaller member Y uses at most π(Y) steps and covers every eligible prime through Y. Let A increase without bound and η increase to one. The lower exponent for BQ is at least one. Conversely |V_j(x)|≤x gives B≤X, and b_j≤4/p gives Q≪log log X by the reciprocal prime sum. Consequently

    BQ=X^(1+o(1)),        B=X^(1+o(1)).

Both conclusions hold for arbitrary placement of the reserved steps with the remaining order fixed. The finite reduction in §1 and the vanishing cost of §2.1 are consistent with a peak of nearly linear size.

### 2.3. Reproducing the finite comparison

The calculation [R108 O52] pairs consecutive primes from five onward. It puts the floor of the stated fraction of R first. The four values of Q at X=4,194,304 were 1.3650548, 0.2428889, 0.1122695 and 0.0704346. For the final order the initial, middle and final sums of signed overlaps were −2.6661956, 1.0661966 and 0.5332189. The residual log(E_m/E₀)+2Σa_j dropped from 0.7856188 in ascending order to 0.0373325. At X=4096 all three terminal sums were negative. The positive sign at the larger cutoff is a finite observation.

A jump at n is a multiple of 1_{x≥n}. Its inner product with the step at r is 1/max(n,r)−1/X. Store the current coefficients and their products with 1/r−1/X in two prefix-sum trees. A query at n reads the coefficient sum through n times 1/n−1/X plus the weighted tail above n. Evaluate every cross term before inserting the new coefficients. R108 uses a common grid of spacing 3^(−64) for reciprocal endpoints. The four terminal integers agree at each of the four cutoffs 4096, 65536, 1048576 and 4194304. The ordering of the measured products in §1 persists at all four cutoffs under a one-unit variation in the last displayed place of each factor.

## 3. Processing a band of primes

We now start from the empty history and measure a prefix consisting solely of pairs in a prescribed band. The remainder of a complete matching can be chosen afterwards. The distinction matters because a single later insertion can change the exponent of the product BQ.

### 3.1. A change of scale at the square root

Fix H>1, let P=X^a for 0<a<1 with 1/a nonintegral, and put k=⌊1/a⌋. Process M disjoint pairs from [P,HP] in any order. Constants in this subsection may depend on H and a. Uniformly in m and in the inventory,

    E_m ≍ Σ_{d=0}^k (m²/P)^d,       b_m ≍ 1/(P+m²),
    Q_M ≍ min(M/P,1/√P),            B_M ≍ 1+(M²/P)^k.           (3.1)

The bound on b_m applies before each of the M insertions. To derive these estimates, call the part of the coefficient sum selecting d blocks its degree d term. There are N_d=2^d binom(m,d) products in that term. Their signs agree and their sizes lie between P^d and (HP)^d. Thus the degree contributes at most N_d²/P^d to its own squared norm. Cauchy across k+1 degrees gives the full upper bound. In W_m the corresponding count at degree d+1 is 2N_d for d<k. This gives

    ‖W_m‖² ≪ P^(−1) Σ_{d=0}^{k−1} (m²/P)^d.

For m≥√P all products of top degree have appeared by (HP)^k, and on [(HP)^k,2(HP)^k] their counts dominate the lower degrees in each history and jump. The interval fits below X for sufficiently large P. It gives matching lower bounds. For m<√P the augmentation gives the energy lower bound and the first degree of the jump gives the other lower bound on [HP,2HP]. Divide the two geometric sums and sum over m to obtain (3.1) [J1, 65].

For instance, take a=2/5 and M=P^(1+o(1)). The product B_M Q_M has exponent 3/5 relative to X. Next insert (5,7). The identity

    ‖D_p V‖_X = p^(−1/2) ‖V‖_{X/p}

and the reverse triangle inequality give

    (1−√(p/q)) ‖V‖_{X/p} ≤ √p ‖D_p V+D_q V‖_X ≤ 2 ‖V‖_{X/p}.   (3.2)

Here a subscript on a norm specifies the upper cutoff. The top-degree lower bound still holds through X/5. Thus the new jump has squared norm comparable to the previous energy. The augmented peak grows by at most a constant factor while Q increases by order one. The new product has exponent 4/5. Both statements describe incomplete paths.

### 3.2. What happens when a product no longer fits?

Keep a=2/5 and the preceding full-size band, now with H=2. Insert a fresh pair p<q with p=X^(c+o(1)), 0≤c<1. The exponent of its relative cost, meaning the limit of log b_M/log X, is

|Range|Exponent|
|---|---:|
|0≤c<1/5|−c|
|1/5<c<3/5|−c−2/5|
|3/5<c<1|−c−4/5|

Indeed the largest integer d with da<1−c determines the last surviving degree. Through X/p its squared norm has exponent da. The upper bound follows by dilation. For the lower bound use a fixed-factor interval just above p(2P)^d. All degree d products for p have appeared and the q terms of that degree have the same sign. No higher degree appears there. This also covers arbitrarily close p and q, for which (3.2) alone can lose a power. Subtract c for dilation and 2a for the preceding energy [J1, 64].

At equality c=1−da the attainable exponent limits form a closed interval:

    [a(d−1)−c−2a, ad−c−2a].
    
For d=2 it is [−3/5,−1/5], and for d=1 it is [−7/5,−1]. The upper bound follows as before. The lower bound follows on [5pP^(d−1),6pP^(d−1)] where the preceding degree has fully appeared for p. To see why intermediate values occur, take X^(r+o(1)) primes in [P,1.05P] and X^(a+o(1)) in [1.9P,2P], pairing internally with even counts. The prime number theorem supplies these populations for a−a/(2d)≤r≤a. Choose p with X/p between 1.45P^d and 1.55P^d and take q>2p outside the prefix.

Only degree d products using the first population alone can fit. Their count X^(dr+o(1)) dominates all lower degrees on [1.2P^d,1.4P^d]. Integrating this interval and the earlier degree separately gives exponent max{(d−1)a,2dr−da} for the squared norm through X/p. Equation (3.2) now preserves that exponent up to the dilation factor. Varying r gives the entire interval [M81]. Thus even the full prime count and the scaling exponent of the next pair leave a continuum of costs at a boundary.

### 3.3. A limiting integral for a fixed relative width

Allow a general P tending to infinity, a fixed k≥1, and

    X/P^k → Λ in (0,∞],    X/P^(k+1) → 0,    M/√P → T in (0,∞).

This includes a cutoff passing through the highest degree. For this comparison a pair entirely above X may be retained as a zero step. Omitting it leaves B and Q unchanged. Represent each pair by u=p/P and v=q/P. Give its two orientations equal shares of a mass 1/√P at time m/√P, starting at m=0. Suppose the empirical measures converge weakly to dt π_t(du,dv) on [0,T]×[1,H]². Their time marginal tends to Lebesgue measure, so each π_t is a probability coupling with common marginal ν_t for almost every t.

Let μ_t=2∫₀ᵗν_s ds. Write R_d(t) for the d-fold multiplicative convolution of μ_t divided by d!, and R₀=δ₁. Multiplicative convolution pushes a product measure forward under multiplication. For a measure F define

    K_d(F)=∬ (1/max(x,y)−ℓ_d)₊ dF(x)dF(y),
    ℓ_d=0 for d<k,      ℓ_k=1/Λ.

With 1/∞=0, the limiting energy and jump functions are

    E(t)=2+Σ_{d=1}^k K_d(R_d(t)),
    J(t,u,v)=Σ_{d=1}^k K_d((δ_u+δ_v) ∗ R_{d−1}(t)).

**Band limit.** The two observables converge as follows [M82]:

    B_M → max_{0≤t≤T} E(t),
    √P Q_M → ∫₀ᵀ [∫ J(t,u,v) dπ_t(u,v)] / E(t) dt.          (3.3)

To verify this, the cumulative prime measures divided by √P converge weakly, uniformly over prefix times. For each continuous test function first check a finite time mesh and then bound the added mass between adjacent mesh points. Form products of d prime coordinates and divide by d!. Selections repeating any block contribute O(P^(−1/2)) after normalization by P^(d/2), since one index is constrained. The normalized unsigned degree d measure therefore tends to R_d(t). For the jump one block is prescribed, giving the divisor P^((d−1)/2) and the additional factor δ_u+δ_v.

Integrating two step indicators of rescaled products x,y from the same degree gives P^(−d)(1/max(x,y)−P^d/X)₊. Distinct degrees d<r contribute O(P^((d−r)/2)) to the energy and to P times the squared jump. The empty product and augmentation together tend to two. All kernels in the remaining terms are continuous on compact product ranges. Consequently the errors tend uniformly to zero, including in the coordinates of the next pair. Taking the maximum and integrating the continuous normalized jump against the empirical measure gives (3.3).

If all primes are P(1+o(1)) uniformly and Λ=∞, let H_j(t)=Σ_{d=0}^j(2t)^(2d)/(d!)². Substitution of ν_t=δ₁ reduces (3.3) to

    √P Q_M → ∫₀ᵀ 4H_{k−1}(t)/(1+H_k(t)) dt.

For the nonintegral regime of §3.1 this also holds at T=∞. After m≥C√P the scaled tail is O(1/C) by (3.1).

### 3.4. Optimal partners at a fixed flow of primes

Fix ν_t at almost every time. The energy path is fixed by (3.3). Pairing opposite quantiles minimizes the limiting cost, and pairing like quantiles maximizes it. To see this, expand one jump kernel. The two diagonal terms depend only on ν_t. For the cross term at fixed products x,y integrate

    1{ux≤1/z} 1{vy≤1/z}

in z from ℓ_d to infinity. If the marginal event probabilities are A and B, their joint probability lies between max(0,A+B−1) and min(A,B). The quantile function evaluated at U and 1−U for uniform U attains every lower bound simultaneously. Using U twice attains every upper bound.

The like-quantile prescription is realizable with distinct primes. Divide time into intervals and sort all prime endpoints within each. Pair adjacent endpoints for the maximum or the two extremes successively for the minimum. For fixed intervals the empirical quantiles converge almost everywhere to the corresponding interval quantiles. Refine the partition dyadically. Differentiation of the integrals of a countable dense set of continuous test functions gives convergence of the averaged marginals to ν_t almost everywhere. Bounded convergence and a diagonal choice of partition as P increases give the stated couplings. The displacement of any time coordinate is bounded by the interval length.

**Sharp comparison [J1, 67].** For Λ=∞ the maximum is at most 2(H+1)/(H+3) times the minimum. For finite Λ a factor two always suffices. Indeed let f_u(z)=R_{d−1}(t)((0,1/(uz)]) on z≥ℓ_d. For u≤v we have f_u≥f_v≥0. Put U=‖f_u‖² and V=‖f_v‖² in dz. The pair contributes at least U+3V, while the like coupling contributes 2(U+V) averaged over the original pairs. Without clipping, a change of variable gives U=(v/u)V≤HV. Summing and integrating yields both bounds.

At k=1 the functions are nested indicators, so the lower bound is exact. For Λ>1 let A=1−1/Λ and B=(1/H−1/Λ)₊. Then the sharp factor is 2(A+B)/(A+3B), attained by equal populations tending to the two endpoints. At Λ≤1 all limiting costs for k=1 vanish. For any fixed higher k without clipping the first-degree factor is still sharp as a supremum over T. Taking T down to zero leaves order T in degree one and O(T³) in the higher degrees. These comparisons also hold for peak times cost because the energy path is common.

## 4. A discontinuous change in the best pairing

### 4.1. Equal inventories at two scales

Take M primes near P and M near 2P, with relative widths tending to zero inside [P,2P]. Let M/√P→T>0, X/P→∞ and X/P²→0. These populations exist by taking fixed relative windows, applying the prime number theorem and shrinking the windows diagonally. Call a pair **like** if both endpoints come from the same cluster and **mixed** otherwise. Any choice of partners has exactly the same terminal function once P²>X. All products using two blocks then lie beyond the cutoff.

For a first comparison take M even. Alternate low-low and high-high pairs in one order, and use only mixed pairs in the other. Both yield μ_t=t(δ₁+δ₂) in §3.3 and hence E(t)=2+5t²/2. The average jump numerator in (3.3) is (4+2)/2=3 in the first order and 1+3/2=5/2 in the second. Thus the limiting scaled costs are 3I and 5I/2, respectively, where

    I = arctan(√5 T/2)/√5.

The ratio 6/5 attains the sharp comparison in §3.4. We now allow the marginal distribution of the endpoints being processed to change with time.

**Transition theorem [M84–90].** Among all pairings and orders of this inventory, an optimal limiting schedule has three consecutive blocks, allowing empty blocks. First process high-high pairs, then mixed pairs, then low-low pairs. Let x be the fraction of like pairs. The block fractions are x/2, 1−x, x/2. There is a critical length T_c with

    2.848161785 < T_c < 2.848161786.

Below it the only optimal fraction is zero. At T_c exactly two fractions are optimal, zero and a value between 0.442502983721 and 0.442502984020. Above it the optimal fraction is unique, increases with T and tends to 0.6994730608297… . These are optima for the limiting prefix cost. They also minimize the limiting scaled product with the peak because in (3.3) energy increases to the same terminal value.

### 4.2. Changing the time coordinate

It helps to use cumulative unnormalized squared jump as the independent variable. For k=1 and an unclipped band, a like pair of scaled primes at u contributes 4w to J, where w=1/u. For the moment restrict the choice to like pairs and allow an arbitrary limiting inventory. Give a mass dr=4w dt ν_t(du) to this pair type. Let ρ_r be the accumulated measure on w after total mass r. The terminal measure ρ is fixed by the inventory. The energy and limiting scaled cost become

    E_r=2+¼∬ 1/max(w,w′) dρ_r(w)dρ_r(w′),
    lim √P Q_M=∫₀^{ρ(total)} dr/E_r.

At each r the smallest and largest r units of ρ in w, splitting any atom at the boundary, bound every prefix in stochastic order. The kernel decreases in each argument. Consequently high primes first maximize E_r and minimize cost among like pairs. The reverse order maximizes the cost even if arbitrary pairings are admitted, since like pairing increases cost at fixed marginal flow by §3.4.

In the two-cluster problem the high-first like schedule has scaled cost tending to π/2 as T grows. Its first block costs ∫₀^{T/2}2/(2+2t²) dt, and the remaining block costs O(1/T) by monotonicity of energy. The all-mixed limit is √5π/4, strictly larger. Thus for long prefixes all-mixed loses to an order that changes the marginal flow.

### 4.3. Reduction to three blocks

Label the high-high, mixed and low-low types H, D and A. The sums of their indicators on the two halves of the kernel integration interval [0,1] have values (2,0), (2,1) and (2,2). Their squared norms with equal half weights are 2, 5/2 and 4. Divide each vector by its squared norm to obtain its contribution per unit of cumulative numerator. The Gram matrix of these normalized vectors is

    K = [ 1/2   2/5   1/4 ]
        [ 2/5   2/5   3/10]
        [ 1/4   3/10  1/4 ].

If v records the three amounts processed in this coordinate, the energy is 2+vᵀKv. At fixed total processed mass, move any A mass to available H or D mass. The corresponding rows of K dominate the A row componentwise, so energy cannot fall. While A is absent, H dominates D on the first two columns. Thus for every fixed mix the order H,D,A maximizes energy at all positions simultaneously. The argument applies to arbitrarily interleaved schedules.

For any prescribed x one can round the number of mixed pairs to the required parity and realize these blocks. Conversely the time and prime coordinates lie in a compact region and the measures have bounded mass. Every sequence of candidate optima has a weakly convergent subsequence to which (3.3) applies. These two facts identify the limiting minimum over finite schedules with the minimum of the integral below.

Rescale the cumulative numerator by T and denote the result by r. Write z=2/T², R=(5−3x)/2 and Z=(5+x)/2. The scaled cost of the three blocks is F_z(x)/T with

    F_z(x)=∫₀^Z dr/(z+g_x(r)),
    g_x(r)=r²/2                         for 0≤r≤x,
           2r²/5+x²/10                 for x≤r≤R,
           1/4+(r+1/2−x/2)²/4          for R≤r≤Z.               (4.1)

### 4.4. Why the optimum jumps

Let l_x(y) be the length of the part of [0,Z] where g_x≤y. Each curve ends at 5/2. For b>a, the difference l_b−l_a is initially zero, then negative, then positive. Indeed g_b≥g_a on the first two pieces up to R(b), with strict inequality after r=a. Between R(b) and R(a) the difference g_b−g_a is strictly concave, starts positive and ends negative. On the common last pieces it remains negative. Taking inverse lengths gives the asserted sign pattern, including the constant positive difference above 5/2.

Integration in layers gives

    F_z(x) = ∫₀^∞ l_x(y)/(z+y)² dy.

When z decreases the ratio of the new weight to the old one decreases strictly in y. The negative part of l_b−l_a therefore gains relative weight. Once b ties or improves on a it strictly improves on a for every larger T. In particular the optimal fractions are ordered across distinct T.

Set D(r)=z+2r²/5+x²/10. Translating the last integration variable by −x/2 fixes its upper endpoint. Differentiating at the joins yields

    F′_z(x)=1/(2D(R))−(x/5)∫_x^R dr/D(r)².                      (4.2)

This is positive at both endpoints. For z≥2 it is positive throughout since (2/5)x(R−x)(z+13/5)/z²<1. The strict inequality persists near T=1. Section 4.2 supplies a strictly better competitor than x=0 at large T. Continuity and the single sign change imply that the lengths where zero minimizes form an initial interval closed at its finite right endpoint T_c. The derivative is uniformly positive near x=0 on compact intervals of positive T. An accumulation point of minimizers approaching T_c from above is therefore positive, and continuity makes it optimal at T_c.

### 4.5. Uniqueness of the positive optimum

Put u=10z, A=u+x², B=A+4R² and C=A+4x² within this calculation. Let

    h=4xB∫_x^R (A+4r²)^(−2) dr,       L=1/x+B′/B−3x/A.

Equation (4.2) has the sign of 1−h. Differentiating r/(A+4r²)² gives −3/(A+4r²)²+4A/(A+4r²)³. Use this to eliminate the cubic denominator when differentiating h. The result is

    (h−1)′−L(h−1)=N/(xABC²),
    N=[(u−2x²)B−4x²A−12xRA−4x³R]C²−4x²B²u.

Substitute x=1/(1+2v), y=R/x=1+5v, t=u(1+2v)² and b=t+1+4y². The polynomial N/x⁸ becomes

    [(t−2)b−4(t+1)−(12t+16)y](t+5)²−4tb².

Here are its coefficients in ascending powers of u for each power of v. The final column brackets the positive root of each row polynomial between (j−1)/10 and j/10 by substitution.

|Power of v|1|u|u²|u³|u⁴|j|
|---:|---:|---:|---:|---:|---:|---:|
|0|−750|−725|−175|−7|1|187|
|1|−4000|−6600|−2080|−104|16|162|
|2|−5000|−27600|−9640|−560|112|131|
|3|0|−86400|−21920|−1120|448|97|
|4|0|−207600|−24560|1120|1120|66|
|5|0|−288000|−10880|9856|1792|44|
|6|0|−160000|0|19712|1792|26|
|7|0|0|0|17920|1024|—|
|8|0|0|0|6400|256|—|

The first seven rows each have one coefficient sign change, and their positive roots are strictly ordered. The last two rows are positive at positive u. Hence for fixed u>0 the coefficients in v have at most one sign change. Descartes' rule shows that as x increases from zero the right side of the differential equation starts positive and can switch only once, to negative. Multiplication of h−1 by the positive integrating factor makes it increasing and then possibly decreasing. Since h vanishes at both endpoints, the negative set of F′ is at most one interval. A tangency produces no interior minimum. Thus the positive minimum when present is unique and simple.

For fixed interior x, the integrand B/(A+4r²)² in h decreases strictly with u since A+4r²≤B. The negative interval of F′ expands as T increases. Its right endpoint is the positive minimum. In the limit T→∞ this point stays away from zero by the jump just established. Substitute r=xv in (4.2) at stationarity and let z decrease to zero. The limiting fraction is 5/(2w+3), where

    (2/5)(2w²/5+1/10) ∫₁^w dv/(2v²/5+1/10)² = 1.

The left side increases strictly from zero to infinity for w≥1. This identifies every subsequential limit and completes the qualitative part of the transition theorem.

### 4.6. Enclosing the transition

To certify the threshold, compare F_z at the positive minimum with F_z(0). The two tests below bracket the minimum by opposite derivative signs at the displayed center plus and minus 10⁻¹⁴. The last column gives the difference from F_z(0) at the left endpoint, rounded for display.

|T|Center|Difference|
|---:|---:|---:|
|2.848161785|0.442502983721922|+1.39850 × 10⁻¹¹|
|2.848161786|0.442502984018795|−6.69311 × 10⁻¹¹|

For z>1/5, (4.2) gives |F′|<16. Even allowing 16 times the full bracket width and 10⁻¹⁶ for integration, the two signs persist. The first attempt used a radius of 10⁻¹², too large for this comparison. Uniqueness from §4.5 and monotonicity of the positive minimum locate both T_c and the positive fraction at the tie. At z=0 the same derivative test around 0.699473060829714 with radius 10⁻¹⁴ locates the limiting fraction. Only the middle integral in (4.2) is needed there.

For reproducibility, reduce the squared denominator by

    ∫ dr/(a+br²)² = [r/(a+br²)+∫ dr/(a+br²)]/(2a).

For each remaining integral divide the range into pieces of length at most 1/4. Put D=a+br² and take m midway between the endpoint denominators. On every piece the rational check verifies D>1/10 and |1−D/m|≤1/2. Integrating the geometric expansion of 1/D through degree 72 costs at most 10·2⁻⁷³ per unit length in remainder. With J_j the integral of (m−D)^j over one piece, integration by parts gives

    (2j+1)J_j=[r(m−D)^j] at the endpoints + 2j(m−a)J_{j−1}.

The combined integration errors in the test differences and derivatives are below 10⁻¹⁶. The coefficient table and rational comparisons are reproduced in stationary.py and transition_check.py. The pilot and first wider enclosure are retained in transition.py and transition_initial.py [M88–90].

### 4.7. Finite inventories below the limiting transition

For P=10⁶, 10⁸ and 10¹⁰ take X=P^(3/2), the first M=T√P primes at or above P and the last M below 2P. Consume each list in increasing order. At T=2.9, 3 and 5 the three-block schedule obtained by rounding the limiting optimum beats the other four tested schedules at each P. At T=2 and 2.8 that prescription duplicates the all-mixed schedule. At P=10¹⁰ and T=5 the scaled costs are as follows.

|Schedule|√P Q_M|
|---|---:|
|All mixed|1.558451078|
|Alternating low-low and high-high|1.869789780|
|High-high then low-low|1.530795578|
|Low-low then high-high|1.953372789|
|Three blocks at the predicted mix|1.501275561|

A separate comparison uses a fixed rival, with twice the nearest integer to 177M/800 like pairs, rounding half up. The following entries are its scaled cost minus the all-mixed scaled cost.

|P|T=2.800|2.840|2.848|2.850|2.900|
|---:|---:|---:|---:|---:|---:|
|10⁶|−0.00129247|−0.00243175|−0.00265911|−0.00271715|−0.00412719|
|10⁸|+0.00101623|−0.00012548|−0.00035282|−0.00040962|−0.00182228|
|10¹⁰|+0.00132964|+0.00018752|−0.00003991|−0.00009672|−0.00151016|

At the largest P the fixed rival already wins at 2.848, below the limiting threshold. These finite comparisons concern the listed schedules. The optimization over every pairing and order applies to the limiting model.

To check the computation, put z_p=1/p−1/X. For a set S of processed primes the energy equals

    2−1/X−2Σ_{p∈S}z_p + Σ_{p,q∈S}min(z_p,z_q).

The jump at p<q has squared norm z_p+3z_q. Each reciprocal is rounded down on a grid of spacing 10⁻³². A difference of two such reciprocals has error at most one unit. Thus the energy radius is at most (2M+1)² units and the jump radius four. Divide outward by the preceding energy and sum. Direct rational integration at X=1000 for all 141 balanced words of length six on twelve specified primes agrees with these intervals. The three replay scripts band_replay.py, band_control.py and band_verify.py and their numerical outputs are indexed in M91–93.

## 5. Two bands that cancel at completion

In the preceding example all paths had the same limiting peak. Here the order controls both the peak and the relative cost. Products of two low primes contribute positively where single upper primes contribute negatively. Matching their counts cancels the leading staircase after the last upper prime. By keeping a controlled excess of upper primes during processing, one can also choose the height of the intermediate energy.

### 5.1. Counts and energy estimates

Take X=P^(5/2), fix a sufficiently small δ>0 with δ<1/3, and let 0≤η≤δ. Use M primes in the low band and C primes in the upper band, with

    low      [P, P+P^(1−δ)],                    M=2⌊P^(1−δ)/(4 log P)⌋,
    upper    [P²+4P^(2−η), P²+5P^(2−η)],        C=M(M−2)/2.

The short-interval estimate in the weighted prime companion [P11, M2.123] gives at least (1/2+o(1))h/log x primes in [x,x+h] for x^(1−δ)≪h≤x and sufficiently small δ. For the low band, if only this asymptotic lower bound is used, use the triangular weights of M2.123 on overlapping subintervals. Here is the detail ensuring the required count. Divide the band into four equal cells. Center a triangle of base two cells at each of the three internal division points. Their sum normalized to height one is at most one everywhere. The triangular estimate used in that result gives weighted prime count (1+o(1)) times one cell length divided by log P for each triangle. Together they give (3/4+o(1))P^(1−δ)/log P. The upper band has more than enough primes by the original bound. Both M and C are even.

Pair only within each band. Write m for the number of low pairs and n for the number of upper primes processed. There are

    D_m = 4 binom(m,2) = 2m(m−1)

permitted low products, since the two primes of a single pair cannot both be chosen. Thus D_{M/2}=C. Neither mixed products nor triples occur below X. All low products finish by P²+3P^(2−δ), before the upper band. Between those events lies an interval of length at least P^(2−η). After the upper band the terminal value at this stage is 1−2m+D_m−n.

Break the energy integral at the low primes, the low products and the upper primes. The region around P² has length at most 5P^(2−η), and the final plateau begins by 6P². This gives

    E(m,n) ≪ 1+m²/P + [(D_m−n)²+(D_m+n)²P^(−η)]/P².          (5.1)

For large m the gap between products and upper primes contributes at least a constant times D_m²/P^(2+η). The interval [7P²,8P²] contributes at least a constant times (1−2m+D_m−n)²/P². Write W=M²P^(−η/2). Since M²/P^(1+η) tends to infinity, the completed band energy is comparable to W²/P².

A low insertion has squared jump comparable to 1/P+m²/P², and an upper insertion has squared jump comparable to 1/P². Indeed the low jump has two first-degree terms and 4m terms of the opposite sign on the product scale. Its norm is independent of n. Upper jumps have only their two first-degree terms. For later use, summing the squared low jumps gives

    S = (2/3+o(1)) M³/P².                                     (5.2)

To see the constant, every product lies at P²(1+o(1)). Integration after the last product yields (4m−2)²(1+o(1))/P². The product window costs O((m+1)²P^(−2−δ)), and earlier terms cost O(1/P) per insertion. Summing the main squares over 0≤m<M/2 gives (5.2), as M²/P tends to infinity.

### 5.2. A crossing that every order must encounter

Every interleaving incurs

    Q ≫ M/W.                                                    (5.3)

The following counting argument [J1, 66] is useful because the initial excess of upper primes may vary freely. Take the first low insertion reaching a count m≥⌈√P⌉ at which D_m≥n immediately afterwards. Such an insertion exists by the last low pair. Put

    r=⌊min(m/2, max(√P,mP^(−η/2)))⌋.

Look at the r low insertions ending there. At pre-step low count i between m−r and m−1 the upper count n_i is at most D_m by monotonicity. If i≥⌈√P⌉, minimality of m implies n_i>D_i. Hence |D_i−n_i|≪mr. If i is smaller, then m=O(√P) and r is comparable to m, giving the same bound.

Equation (5.1) now bounds each preceding energy by O(m²r²/P²). Each of the r low jumps has squared norm at least a constant times m²/P². Their total relative cost is therefore bounded below by a constant times 1/r. Since √P≪MP^(−η/2), this yields (5.3). Independently, §1.2 and (5.2) give BQ≥S.

### 5.3. Matching both lower bounds

Choose any even R with W/10≤R≤C. Begin with R upper primes. After each low insertion add upper pairs until their total prime count reaches

    n_m = min(C,D_m+R).

This target is even and nondecreasing. For any internal matching and either within-band order, the resulting scales are

    B ≍ R²/P²,               Q ≍ M³/R² + M/W.                 (5.4)

For the peak, the first R upper primes alone give the lower bound on the final plateau. The discrepancy |D_m−n| never exceeds R+O(M), because the increase of D_m at one insertion is at most 2M. Equation (5.1) gives the matching upper bound using W≤10R. While the target is below C, the discrepancy at each restored state is R. Immediately after a low insertion it is still R−O(M) in magnitude, and M=o(R). During the restoration the plateau thus keeps energy bounded below by a constant times R²/P². The low costs before saturation sum to O(M³/R²) by (5.2). Restoring the upper count costs O(C/R²), and the initial preload costs O(1/P) by (3.1) at the scale P².

Once n=C, low insertions with m≤M/4 see a deficit of order C, so their total cost is O(1/M). For m≥M/4 put s=M/2−m. The gap plateau and the final plateau together give

    E(m,C) ≫ (W²+M²s²)/P².

Indeed C−D_m is comparable to Ms for s≥1. The remaining low cost is bounded by a constant times Σ_{s≥1}1/((W/M)²+s²), which is O(M/W). This gives the upper estimate in (5.4). The lower estimates follow from (5.2) and (5.3).

Taking R=C gives the upper-first order with cost comparable to M/W. In contrast, processing the low band first costs order 1/√P by (3.1). During the subsequent upper phase the gap alone bounds the additional cost by O(C/W²), negligible compared with 1/√P. Both simple orders have peak comparable to C²/P². Their prefix costs differ by a factor of order M/P^((1+η)/2).

The reserve construction separates three objectives [M95].

* The minimum peak has order W²/P², forced by the terminal energy. Taking R comparable to W attains this scale and also the minimum order M³/P² of BQ.
* The least peak consistent with Q of order M/W is of order M²W/P². The lower bound follows from BQ≥S and the upper bound by taking R² comparable to M²W.
* When η>0 the second peak is smaller than the upper-first peak by a factor of order P^(η/2). An order can attain the optimal cost scale with substantially less peak energy.

### 5.4. The leading constant for the product

For η>0 choose even R such that W=o(R) and R²=o(M²W). The interval is nonempty since W/M² tends to zero. Then

    min BQ = (2/3+o(1)) M³/P²,                                 (5.5)

where the minimum ranges over the allowed internal matchings and all interleavings of this prefix [M96].

For the upper bound, the final plateau begins at P²(1+o(1)) and has measure (1+o(1))/P². Its height has magnitude at most R+O(M) throughout. The remaining contributions are O(1+M²/P+W²/P²)=o(R²/P²). Hence B=(1+o(1))R²/P², and each restored state before saturation has energy asymptotic to B uniformly. The corresponding low insertions contribute at most (1+o(1))S to BQ. Upper restorations contribute O(C/P²), and the preload costs O(R²/P³)=o(S) since R≤C and M=o(P). The capped part contributes O(R²M/(P²W))=o(S) by the choice of R. This matches (5.2). Completing the prime history outside these bands is a separate scheduling problem.

### 5.5. Sharp cost at a prescribed peak, including equal window exponents

The cost in (5.4) contains a term from a short part of the path. We can evaluate it using the actual prime inventory. The calculation below includes the case η=δ, where the low products have a visible distribution within the window [J1, 73–74 for η<δ, M97–98 for equality].

Fix 0<η≤δ and put w=P^(−η/2). Use the coordinate x defined by the site P²(1+w²x). Let A(x) be the fraction of the C permitted low products at or below that site and F(x) the fraction of the C upper primes above it. Define

    G=∫₀⁵ (A(x)+F(x)−1)² dx.

The supports of the two sets of jumps are separated. Thus 2−o(1)≤G≤5. For η<δ the low products occupy a window of length o(1) in x and one can replace G by ∫₀⁵ F² up to o(1). No limiting distribution of the inventory is required.

**Peak constraint.** For each fixed internal matching and Cw√G≤R≤C, every order with B≤(1+o(1))R²/P² satisfies

    Q ≥ (1−o(1)) [ (2/3)M³/R² + 2π/(Mw√G) ].                 (5.6)

There are orders attaining equality asymptotically with B∼R²/P². In particular the unrestricted minimum Q is asymptotic to 2π/(Mw√G), attained by processing the upper band first. The terminal energy is asymptotic to C²w²G/P².

**The terminal calculation.** When all C upper primes have entered, let s=M/2−m. Uniformly for zero through K Mw remaining low pairs with K fixed,

    P² E(m,C)=4M²s²+C²w²G+o_K(M⁴w²).

Below P² the scaled contribution is O(P²+M²P)=o(M⁴w²). In the window the signed staircase differs from C(A+F−1) by at most O_K(M²w+M), since at most that many products are missing. The measure multiplied by P² is w²(1+o(1)) dx. Above the window use C−D_m=2Ms+O(s²+s). This gives the expansion, including the terminal claim. Each remaining low jump has squared norm (4+o(1))M²/P². The sum of relative costs over 1≤s≤K Mw is therefore asymptotic to

    Σ_{1≤s≤K Mw} 1/(s²+M²w²G/16).

The rest costs O(1/(K Mw)+1/M+1/P) by §5.3. Integration on the half-line as K increases gives the stated constant.

**Locating the compulsory expense.** Use the first crossing m of §5.2. If m=o(M), the lower bound there is larger than 1/(Mw) by a diverging factor, already on o(M) steps. Otherwise pass to a subsequence with m/M bounded below. Write n_i for the number of upper primes immediately before low insertion i+1. For 1≤s≤K Mw and i=m−s we have

    0<n_i−D_i≤D_m−D_i≤4ms.

If m/M→1/2, only o(C) upper primes and low products are absent. The same window calculation gives a scaled energy upper bound (4ms)²+C²w²G+o_K(M⁴w²). The jump squared times P² is (16+o(1))m². The half-line sum again gives at least the required leading cost.

Suppose instead that m/M stays away from 1/2. On the same steps the absolute signed count in the window is at most D_m+O(M), so the window term is at most 5D_m²w²+o(M⁴w²). Dividing by 16m² gives at most 5M²w²/16 to leading order. We have therefore obtained one half-line sum with 5 replacing G. A second such sum is available after the crossing, even if the order immediately inserts many upper primes.

To see this, partition indices i=m,…,M/2−1 into runs of positive and nonpositive deficit n_i−D_i. For a nonpositive run count distances s=1,2,… from its start. Its first deficit is at least −4i at index i, by the preceding positive deficit or by the crossing step. Since n_i never decreases, the magnitude at distance s is at most 4is. For a positive run count s=1,2,… backwards from its end. The next nonpositive deficit or the terminal count C gives magnitude at most D_{i+s}−D_i≤4(i+s)s. The smallest ⌊K Mw⌋ assigned distances in the union are bounded term by term by 1,…,⌊K Mw⌋ because every run supplies an initial segment. There are enough indices as m/M stays away from 1/2.

On those indices i is of order M and s=o(M). The window staircase has absolute size at most D_i+O_K(M²w+M). The contribution beyond the window is bounded by the squared deficit up to o_K(M⁴w²). Division by the scaled squared jump (16+o(1))i² bounds the reciprocal relative cost by

    s² + 5M²w²/16 + o_K(M²w²).

The resulting second sum is disjoint from the first. Together they give at least (4π/√5−o(1))/(Mw), which exceeds 2π/(Mw√G) since G≥2−o(1). This argument uses the length of the gap between the bands and permits the full low window at η=δ.

Take K to infinity sufficiently slowly. The compulsory contribution in every case is localized on o(M) low insertions. Removing them changes (5.2) by o(M³/P²). Divide the remaining squared jumps by the allowed peak and add back the compulsory cost. This establishes (5.6) without counting the same increments twice.

### 5.6. A schedule attaining the constraint

Choose the order within each band so that, uniformly over prefixes and window thresholds, the upper tail count differs from nF(x) by o(C), and the low product count differs from D_m A(x) by o(C). Such orders exist for any fixed internal pairing. For a random permutation of upper pairs the expectation is exact and the variance at each grid point is O(C) by sampling without replacement. For a random order of low pairs each product uses two distinct pairs and has inclusion probability D_m/C. A transposition changes at most O(M) products. Revealing the permutation successively, couple two choices of the next pair by a transposition in the unrevealed part. The conditional expectation increments are O(M), so the variance is O(M³)=o(C²). Chebyshev on a fixed grid of prefix counts and sorted event ranks gives simultaneous approximation. Monotonicity between grid points and a slowly refining grid give the uniform errors. This also explains why randomizing the low order is useful at η=δ.

Let R′=(1+w)R. Preload the target at m=0 and after each low insertion restore the even upper count obtained by rounding down

    min(C, D_m + √(R′²−D_m²w²G)).

The derivative of the unclipped target in D_m lies between 1−O(√w) and 1. Indeed the smallest possible radicand is at least ((1+w)²−1)C²w²G. The target never decreases and each update adds O(M)=o(R) primes.

Before clipping, after preload, the uniform count estimates give

    P² E(m,n) = (n−D_m)² + D_m²w²G + o(R²) = (1+o(1))R².

In the window replace the actual staircase by D_m(A+F−1). The count error is O(R)+o(C), costing O(w²(CR+R²))+o(C²w²)=o(R²). The region below the window costs o(C²w²) after scaling. The updates change the main expression by O(MR+M²). During preload the upper-only peak is at most (1+o(1))R²/P², and at its end that scale is attained, including if clipping occurs immediately. Once clipped, C−D_m is at most the square root in the target, giving the same peak upper bound.

The initial cost is O(1/P), and later upper insertions cost O(C/R²). Low insertions before clipping cost at most (2/3+o(1))M³/R². Those after clipping form a suffix of the upper-first schedule and so cost at most (2π+o(1))/(Mw√G). These bounds match (5.6). In particular at the smallest peak, R=Cw√G, the first term dominates and the sharp product (5.5) is attained there as well.

### 5.7. A worked example with equally spaced ranks

For 0<η≤δ the two limits in (5.6) can be evaluated using prime quantiles [J1, 73 and P11, M2.140]. The triangular comparison of §5.1 extends to K equal cells. The K−1 interior triangular translates give a lower integral fraction 1−1/K. Adding the two endpoint translates gives an upper fraction 1+1/K. Let P grow first, then K. This gives the full asymptotic count h/log x on the required short intervals, also for any fixed positive fraction of either normalized window.

The two lists thus contain asymptotically P^(1−δ)/log P and P^(2−η)/(2 log P) primes. In each sorted list of size N select ranks ⌈jN/m⌉, 1≤j≤m, with m=M or C. These are distinct and give uniform limiting inventories. Thus F tends to one up to 4 and to 5−x on [4,5]. If η<δ, G tends to 4+1/3=13/3.

When η=δ, multiplying low primes with normalized coordinates u and v gives product coordinate u+v+P^(−δ)uv. Removing the diagonal and the forbidden partner of each prime discards only O(1/M) of the ordered pairs, uniformly over internal pairings. Thus the limiting product coordinate is the sum of two independent uniforms. Its distribution function is x²/2 on [0,1] and 1−(2−x)²/2 on [1,2]. The two contributions to the integral of A² are 1/20 and 1−1/3+1/20. Consequently

    G → 23/30 + 2 + 1/3 = 31/10.

By (5.6), Mw times the unrestricted minimum Q tends to 2π√(3/13) for fixed η<δ and to 2π√(10/31) for η=δ. The low-product distribution changes the terminal contribution even though the number of products is unchanged.

## 6. Minimum cost for a complete history

We return to a full matching of the primes from five onward. Write Θ for the supremum of the real parts of the nontrivial zeros of ζ, and put

    L=log X,    H=X^(2/3)L^(2/3),    N=H/(2L),
    C₀=6^(2/3)π/(3√3).

**Complete cost theorem [R108 O55–61].** Uniformly in the matching and the order, Q≫1/N. Under Θ<2/3 the minimum over orders for consecutive prime pairs is asymptotic to C₀/N. Allowing arbitrary partners gives C₀/(2N), achievable with one fixed matching and orders adapted to X. These minima allow the peak to vary freely.

### 6.1. A lower bound from the first steps

An interval of length H near X contains O(H/L) primes. One elementary upper sieve suffices. Put z=H^(1/8), G=Σ_{r≤z} μ²(r)/φ(r) and define coefficients by

    Σ_{d≤z, r|d} λ_d/d = μ(r)/(φ(r)G).

Here μ is the Möbius function and φ is Euler's totient. The positive density of squarefree integers gives G≫log z. Inversion gives λ₁=1 and |λ_d|≤d. Sum (Σ_{d|n,d≤z} λ_d)² over the interval. Every prime there contributes one. Expanding gcd(d,e) as the sum of φ over common divisors gives main term H/G, and rounding costs O(z⁴).

Consider the first m=⌈cH/L⌉ insertions with c sufficiently large. At least m/2 smaller endpoints p satisfy p≤X−H. On [p,min(2p,X)] the jump is at least one, since its first dilation reads the initial constant and its second reads either zero or one. Thus each such squared jump is ≫H/X². If the preceding energies stay below four this gives Q≫mH/X². Otherwise stop when the energy first exceeds four. The augmented vector (1,V) has moved by at least 2−√2 in norm. Triangle and Cauchy applied to its increments before and including that crossing give Q≫1/m. Both alternatives give the claimed order.

### 6.2. A clock order with controlled energy

The upper construction uses a random order to control the middle of the path. For each pair p<q independently assign an exponential time of rate log p. Insert in decreasing time, so at parameter a≥0 the inclusion probability is p^(−a). This defines consistent orders at all finite cutoffs.

For σ>Θ work in the Hilbert space with measure dx/x^(1+2σ) on [1,X]. Assume

    Σ_{pairs} q^(−σ) log(q/p) < ∞.                             (6.1)

Consecutive pairs satisfy (6.1) by comparison with the integral of t^(−1−σ) over disjoint partner gaps. We claim that the expected squared supremum of the path norm and the expected sum of squared jumps in this space are bounded independently of X.

For pair i put A_i=D_p+D_q, λ_i=log p, u_i=exp(−aλ_i) and r_i=p^(−σ)+q^(−σ). The dilation norms give ‖A_i‖≤r_i≤5^(−σ)+7^(−σ)<1 and Σλ_i²r_i²<∞. The mean path G_a=∏(I−u_i A_i)1 has bounded norm and total variation uniformly in X. To see this start with Σ_{n≤x} μ(n)n^(−a). Partial summation from the classical Möbius estimate O(x^σ′), Θ<σ′<σ, bounds its norm. The derivative on bounded a intervals costs at most O((1+log x)x^σ′), and for a≥3 summing (log n)n^(−a) gives exponential decay. Divide out the factors at 2 and 3 by geometric inverses. The correction for each remaining pair is

    I − [(p^(−a)−q^(−a))D_q + (pq)^(−a)D_{pq}]
          (I−p^(−a)D_p)^(−1)(I−q^(−a)D_q)^(−1).

The two inverse factors have bounded norms and variations by geometric summation. The scalar difference is unimodal with variation at most 2 log(q/p)/log p. Condition (6.1) and summability of (pq)^(−σ) bound the product and its variation. All products of operators need only include primes affecting the cutoff.

For the maximal estimate read time a in increasing order. Put Z_i=1_{τ_i>a}−u_i and J_i=A_i(I−u_i A_i)^(−1). Then

    V(a)=∏(I−Z_i J_i) G_a,        dZ_i=−λ_i Z_i da+dN_i,

where the compensated death martingales N_i are orthogonal and have expected quadratic variation λ_i u_i da. In dV the coefficient of dN_i is the product with the ith factor replaced by −J_i, using left limits. Expand in subsets of the remaining centered independent indicators. Distinct subsets are orthogonal in expectation. The expected squared norm of this coefficient is O(r_i²) since ∏(1+C r_j²) is bounded. Integration gives O(Σr_i²) for the expected sum of squared jumps. The Hilbert-space martingale maximal inequality bounds the martingale's expected squared supremum by four times that quantity.

For the drift use ‖J_i′‖≤Cλ_i r_i. The same subset expansion bounds its root mean square by

    C‖G_a′‖ + C‖G_a‖ [Σ_{S nonempty} (Σ_{i∈S}λ_i)² ∏_{i∈S}(C r_i² u_i)]^(1/2).

Expanding the square and using the summable second moments gives a bracket of order O(exp(−a log(5)/2)). Minkowski's inequality and the variation bound on G_a complete the claim.

The clock histories restrict consistently. By monotone convergence their weighted squared supremum on the full half-line is almost surely finite. Returning to dx/x² multiplies the squared bound by at most X^(2σ−1). Taking a sequence σ decreasing to Θ gives an almost sure peak upper exponent 2Θ−1 for consecutive pairs. The completed energy has the same exponent by the active and complementary exponent theorem [P11, M2.108, empty active set]. This order attains the terminal exponent along the whole path.

### 6.3. Sorting distances for a sharp lower bound

Assume Θ<2/3 through the remainder of §6. We use two inputs. First, the count of primes in any interval in [X/2,X] is its logarithmic integral plus O(X^Θ L²)=o(N). This follows by unit differences of the integrated explicit formula [R108 O14, O57]. Up to height X use the derivative bound and zero counting. The absolute tail of the original integrated terms above X costs O(X^Θ L). Monotonicity, removal of prime powers and partial summation give the count. Second, the completed energy through X/2 is ≫L^0.9 for every pairing [R108 O38]. The second input is used only for attainment.

Take consecutive pairs and an order with NQ bounded. Otherwise a lower bound along a sequence with NQ tending to infinity is automatic. For fixed T retain the first ⌊TN⌋ insertions. Since each augmented norm grows by a factor at most 1+√b_j and Σ√b_j≤√(TNQ), all these energies are O_T(1). The squared jumps sum to O_T(1/N).

Discard steps with p≤X/2. Each has squared norm ≫1/X by §6.1, so there are O_T(X/N)=o(N) of them. Their summed norms are O_T(√X/N)=o(1). Removing their vectors changes every retained denominator by o_T(1). Each remaining step is a fixed pair of indicators. Put z_i=4(1/p_i−1/X). Replacing each pair by twice its first indicator increases all mutual inner products to min(z_i,z_j). The total diagonal error is at most 3/X by disjointness of the consecutive partner gaps. Dropping the negative cross terms with the initial constant gives

    NQ ≥ N Σ_i z_i /(2+Σ_{r,s<i}min(z_r,z_s)) − o_T(1).         (6.2)

Sort z in increasing order. For adjacent x≤y let E be the preceding denominator and g(v)=v+2Σ_prior min(z_r,v). The cost of order (x,y) minus order (y,x), before multiplying by N, is

    [x g(y)/(E+g(y)) − y g(x)/(E+g(x))]/E ≤ 0.

Indeed g increases and g(v)/v decreases. All later denominators agree, so sorting gives a lower bound.

On successive intervals of length 1/N set u(t)=N²z_i in sorted order. The resulting interval ends at T′=T+o(1). The continuous energy

    E(t)=2+2∫₀ᵗ(t−s)u(s) ds

equals the discrete denominator at each left endpoint, by the triangular multiplicities of the minima. Since E increases, (6.2) bounds NQ from below by ∫₀^{T′}u/E up to o_T(1). Prime spacing in aggregate implies u(t)−t is nondecreasing up to a uniform o_T(1). Indeed for j<i,

    i−j ≤ (p_j−p_i)/(2 log(X/2)) + o(N),
    N²(z_i−z_j) ≥ (p_j−p_i)/H.

The same inequalities from X handle the origin. Thus replace u by t+g(t), where g is the running supremum of the positive part of u(s)−s. The uniform change is o_T(1) and the integral changes by o_T(1) since ∫u=O_T(1) and E≥2.

### 6.4. The continuum minimum

Put E₀=2+t³/3, A=E₀′/E₀ and Z=log(E/E₀). Since E″=2u and E′(0)=0,

    ∫₀^{T′}u/E = ½(log E)′(T′) + ½∫₀^{T′}(A+Z′)² ≥ ½∫₀^{T′}A².

For the inequality write Z=log(1+A w), where w(t)=2∫₀¹(1−v)g(tv)dv is nondecreasing. Freeze w at its value at the maximum of A on the interval, at min(T′,12^(1/3)), to form Z₀. Then A′(Z−Z₀)≤0 on both sides and Z(T′)≥Z₀(T′). Integration by parts gives ∫A Z′≥∫A Z₀′≥0, the last integral being the integral of a w_frozen/(1+a w_frozen) from zero to A(T′). Let X tend to infinity and then T to infinity. Since A vanishes at infinity, the lower constant is

    ½∫₀^∞ A² dt = ∫₀^∞ t/(2+t³/3) dt = C₀.

For arbitrary matching repeat with 2N in place of N. Split retained pairs into their individual indicators, dropping q>X. The pair numerator dominates the two single squared norms. Using the ideal denominator after any preceding singles can only increase the available denominator up to the discarded o_T(1) error, since the indicator cross terms are positive. Stop after ⌊2NT⌋ singles or exhaustion. There are at least 2NT−o_T(N) available. The same sorting argument now uses z_i=1/p_i−1/X and the density of all primes. The identity (2N)²/X²=1/H gives the same continuum problem. This yields Q≥(C₀−o(1))/(2N).

### 6.5. Attaining the two constants

Continue to assume Θ<2/3. Fix Θ<σ<2/3. Reserve pairs according to the smaller prime p in the dyadic distance bands

    h ≤ X−p < 2h,       h=2^j H,    j≥0,    h≤X/8.

Include the strip of smaller distances in the first band. Choose a dyadic D between L^(1/10) and 2L^(1/10). Mark bands below DH early, then alternate late and early starting late at DH. Insert early pairs in increasing distance, process all unreserved pairs by the clocks of §6.2, then insert late pairs in decreasing distance. Reserved steps are fixed indicators because their endpoints exceed X/2. A distance band has order h/L pairs, each with squared jump O(h/X²).

**The middle.** Compare to the full clock path at parameter a. Choose clocks for which the weighted supremum bound of §6.2 holds with a fixed constant. Also require at least a quarter of the pairs active and at least a quarter inactive in the central half of each of the two largest bands at a₀=log 2/L. This joint choice exists by the expectation estimate, independence and inclusion probabilities 1/2+o(1) near X at a₀.

The difference from the full clock path subtracts missing early steps and restores active late steps. For a≥a₀ the largest early band supplies ≫X/L missing steps. For a≤a₀ the largest late band supplies ≫X/L active steps. Within the relevant band all these changes have the same sign, with at most one partner crossing each boundary for consecutive pairs. The difference between values on its outer quarters is ≫X/L. Hence the norm of the difference is ≫√X/L. The full clock norm O(X^(σ−1/2)) is negligible. Each unreserved jump reads through X/5 only and agrees with the full clock jump. Dilation therefore bounds the summed squared jumps by O(X^(2σ−1) Σ_{p≤X}1/p). Dividing by the energy lower bound gives o(1/N).

**The ends.** At an early band of scale h a smaller early band at h/2 or h/4, when available, has already been inserted. For a late band the corresponding smaller late band is still missing. On X−x between h/16 and h/8 this supplies ≫h/L indicators of the same sign. The background is one for the early phase and the completed history for the late phase. The latter is O(X^σ) by the absolutely convergent correction in §6.2 applied to the ordinary Möbius bound. Both backgrounds are o(h/L). Consequently E≫h³/(X²L²) and the band costs O(L/h).

At the smallest late band all denominators dominate the completed energy through X/2, because the missing steps vanish there. Its cost is O(D²/(NL^0.9)) by the second input in §6.3. Larger late bands cost O(1/(DN)) in total. For fixed dyadic T≥4 the early bands beyond TH cost O(1/(TN)).

**The initial segment.** Below distance TH there are TN+o_T(N) consecutive pairs. Prime counting gives N²z_i=i/N+o_T(1) in their chosen order. Replacing their jumps by doubled indicators changes the summed vector by squared norm at most 1/X because the gaps are disjoint. The constant cross term costs O_T(NH/X²), and the summed numerator error is O(1/X). The triangular sum in §6.3 gives preceding energies 2+(i/N)³/3+o_T(1) uniformly. Hence N times the cost of this segment tends to ∫₀ᵀ t/(2+t³/3)dt. Sending T to infinity gives the first constant.

To attain the second constant with one fixed matching, at stage k pair the least unused eligible prime p with an unused prime q>max(p,exp(exp k)). The least-unused rule eventually includes every prime. Only O(log log X) larger members occur through X. Condition (6.1) holds for every σ>0 by the growth of q. For all sufficiently large X every reserved p has q>X, since at stage k the smaller member has rank at most 2k. In the middle comparison, the exceptional larger members through X can change a contrast by at most O(log log X). Thus the same estimates hold, with single indicators at density 2N per scaled distance instead of doubled indicators at density N. The initial integral is unchanged after rescaling by 2N. This gives C₀/(2N) and finishes the complete cost theorem.

## 7. What the product of peak and cost sees about zeros

The active-prime argument of §2.2 uses an early concentration of small primes. We now remove all restrictions on the order. The matching may change at each cutoff. Write L=log X, N=log L and P=BQ within this section.

**Uniform zero bound.** For sufficiently large X and every nontrivial zero ρ=β+iγ of ζ with β≥1/2,

    P ≫ L^(2β−1) / [ N² log N (2+|γ|)³ ].                      (7.1)

In particular

    liminf log(BQ)/log log X ≥ 2Θ−1.

The implied constant in (7.1) is independent of the order, pairing and zero. It has not been calibrated for exclusion of zeros at a numerical cutoff. The result runs from a zero to a cost requirement. Constructing an unbounded sequence with BQ=(log X)^o(1) would imply the Riemann hypothesis. We have no independent construction with that bound.

### 7.1. A relatively inexpensive step late in reciprocal mass

The pair containing 5 alone gives P≫1 by §6.1. We may assume P≤L since otherwise (7.1) holds directly. Put Y=exp(L/N). Assign to the step p<q the weight

    1_{p≤Y}/p + 1_{q≤Y}/q.

This counts every eligible prime through Y once. The total mass is N−log N+O(1) by the prime harmonic estimate. Discard a prefix until the remaining mass first drops below two. It still exceeds one, because the weight of one pair is at most 1/5+1/7. Since Σ‖W_j‖²≤P and each weight is at most 2/p, there is a remaining step with p≤Y and p‖W_j‖²≤2P.

Let V be the preceding history, a=p/q and U=X/p. Define F(v)=(V(v)+V(av))/2 for 1≤v≤U, and zero above U. By dilation 4‖F‖²=p‖W_j‖². Use the analytic function

    T(s)=2s ∫₁^∞ F(v)v^(−s−1)dv / (1+a^s).

With the upper limit restored to infinity in the untruncated history, the transform for Re s>1 is precisely the finite product over the previously inserted pairs of 1−p′^(−s)−q′^(−s). This follows by integrating each coefficient step, including the dilation by a.

Set δ=5N/L. At both 1+δ and 1+2δ the reciprocal mass of preceding primes through Y decreases by O(1) upon tilting. Indeed the loss is at most 2δ Σ_{r prime ≤Y}(log r)/r=O(δ log Y)=O(1). The full product at these points is positive and at most O(N/L). The omitted tail costs O(U^(−δ)/δ) since |V(v)|≤v. On a fixed disk about one of radius less than 1/2, Cauchy–Schwarz gives T=O(√P) uniformly, and on a smaller disk the same holds for its second derivative. Linear extrapolation therefore gives

    T(1)=2T(1+δ)−T(1+2δ)+O(δ²√P)=O(N/L).                    (7.2)

Counting both endpoints is essential here. Counting only smaller members would guarantee only half the available reciprocal mass.

### 7.2. The missing product and the pole at one

For the chosen complete pairing put

    C(s) = (1−2^(−s))^(−1)(1−3^(−s))^(−1)
           ∏_{p<q paired} [1−1/((p^s−1)(q^s−1))].

The complete pair product equals C(s)/ζ(s) on Re s>1. The correction and its reciprocal are holomorphic on Re s>1/2. The local gap follows from 1/√5+1/√7<1. For σ₁=1/2+1/N, uniformly on Re s≥σ₁,

    |C| + |1/C| ≪ √N.

Indeed the absolute deviations of the paired factors from one sum to at most Σ(pq)^(−σ₁)+O(1). Expanding the two local denominators costs a uniformly convergent sum bounded by a constant times Σ p^(−3/2). The remaining sum is bounded by ½Σ_p p^(−1−2/N)≤½ log ζ(1+2/N). The quadratic errors in the logarithms are summable. The same estimates give absolute constant bounds in a fixed neighborhood of one.

Write H=Tζ/C. On the far right this approximates

    G(s)=∏_{pairs not yet processed}(1−p′^(−s)−q′^(−s))^(−1)
        =Σ g_n n^(−s),      g_n≥0.

The difference arises only from truncating the integral for T. On the unit disk about N the error is at most exp(−cL) for an absolute c>0 by the omitted integral bound. By (7.2) the residue of H at one is O(N/L). We keep this pole in the coefficient estimate.

For Re s≥σ₁ we have |1+a^s|⁻¹≪1+|s|. If |log a|≤1/(1+|s|), the phase is small. Otherwise use 1−a^(Re s). Cauchy–Schwarz now gives |T(s)|≪√(PN)(1+|s|)². Integrating the bounded fractional-part remainder in the sum-integral formula for ζ gives |(s−1)ζ(s)|≪(1+|s|)² in the same region. Consequently the regular part of

    H(s)/(s+2)^4

after subtraction of its pole h/(s−1) is O(√P N) there, where |h|≪N/L. Away from a fixed disk about one this follows by multiplication. Inside that disk it follows by the maximum principle.

### 7.3. A normalized Taylor estimate

Set σ₀=1/2+2/N, d=N−σ₀, Z=L² and K=⌊d(2N+20)⌋. We claim that

    Σ_{n≤Z} g_n n^(−σ₀) ≪ √P N log N.                         (7.3)

Expand G(N−v)/(N+2−v)^4 at v=0. All coefficients are nonnegative. The degree K partial sum at v=d differs negligibly from the corresponding sum for H: the unit-disk error exp(−cL) is multiplied by at most exp(O(N² log N)).

For the regular part use Cauchy's formula on the circle of radius N−σ₁. The partial sum kernel is Σ_{j=0}^K r^j exp(−ijθ), r=d/(N−σ₁)<1. Its absolute integral is O(log(K+2)), by the bounds K+1 and O(1/|θ|) on −π≤θ≤π. This gives O(√P N log N). The pole contributes at most

    |h|/(N−1) Σ_{j=0}^K (d/(N−1))^j ≪ (N/L) exp(N+O(1)) ≪ N.

For each n≤Z the fraction of its value retained by the partial sum is the probability that a sum of independent variables is at most K. The exponential factor exp(v log n) gives a Poisson variable of mean d log n≤2Nd. The four geometric factors from the denominator give four independent variables on the nonnegative integers with successive probability ratio d/(N+2). Together these four have mean 4d/(2+σ₀) and variance 4d(N+2)/(2+σ₀)². The total variance is at most 4N² for large N, and K exceeds the total mean by at least 15N. Chebyshev retains more than half the mass. The untruncated value of each term at d is g_n n^(−σ₀)/(2+σ₀)^4. This establishes (7.3).

### 7.4. Propagation to the zero

Let D(s) be the Dirichlet polynomial through Z of the reciprocal 1/G. Each coefficient has absolute value at most g_n by comparison of the local factor with its geometric inverse. Thus |D|≪√P N log N for Re s≥σ₀. Consider

    J(s)=(s−1)(H(s)D(s)−1)/(s+2)^4.

It is holomorphic in the strip σ₀≤Re s≤N. The estimates in §§7.2–7.3 bound J uniformly by O(P N² log N). On the right boundary the absolute tail of 1/G is O(Z^(2−N)), by comparison with ∏_{p≥5}(1+p^(−2)) at 2. The omitted transform tail after normalization is smaller, uniformly in the imaginary part. Thus J is O(Z^(2−N)) there.

For β>σ₀, the three-lines inequality and H(ρ)=0 give

    (2+|γ|)^(−3) ≪ |J(ρ)| ≪ P N² log N · Z^(−(N−2)(β−σ₀)/(N−σ₀)).

The lower bound uses |1−ρ|≫1+|γ|, since the pole at one has a fixed neighborhood free of zeros. The exponent multiplying log Z differs from β−1/2 by O(1/N). This gives (7.1) since log Z=2N. If β≤σ₀ then L^(2β−1)≤exp(4), covered by P≫1. Taking fixed zeros arbitrarily close to the supremum yields the liminf assertion without an attainment assumption.

## 8. A logarithmic floor for every matching

The bound in §7 is sensitive to the locations of zeros. There is also a universal lower bound which remains informative when Θ=1/2. We obtain

    BQ ≥ (11.76608382765−o(1)) log log X                        (8.1)

for arbitrary complete pairings, even when chosen anew at each X. For consecutive pairs we have

    BQ ≥ (23.77672691516−o(1)) log log X.                       (8.2)

The constants come from a finite signed staircase. They are lower bounds, with no optimality claim.

### 8.1. A small signed mean for almost all reciprocal mass

Put L=log X, N=log L, δ=5N/L and Y=exp(L/N²). Use the two-endpoint weights of §7.1, whose sum is N−2 log N+O(1). Discard an initial portion of the order with mass √N up to one step of overshoot. At every subsequent positive-weight step p<q, put a=p/q, and let

    U(v)=V(v)+V(av) for 1≤v≤X/p,     U(v)=0 for v>X/p,

where V is the preceding history. Then p‖W_j‖²=‖U‖² in measure dv/v². Uniformly over the remaining steps,

    ∫₁^∞ U(v)v^(−δ) dv/v² = o(1).                               (8.3)

Indeed the full integral before truncation is the preceding pair product at 1+δ times (1+a^(1+δ))/(1+δ). Every counted preceding prime r has r^(−δ)≥exp(−5/N), so the product is at most exp(−(1−o(1))√N). The discarded integral beyond X/p is at most 2(X/p)^(−δ)/δ. Both bounds tend to zero.

### 8.2. A test for both endpoints

Let S be the 26 primes from 5 through 107 and let r_j denote them in increasing order starting with j=0. On [1,107] set

    Y₀(v)=1−Σ_{r∈S}1_{v≥r},       f(v)=Y₀(v)+25=Σ_{r∈S}1_{1≤v<r}.

Extend both functions by zero below one and f by zero above 107. On the test interval V≥Y₀, since a negative summand other than a single prime needs at least three distinct eligible primes, whose product exceeds 107. The same comparison holds at av. In particular it remains valid if the larger partner exceeds the cutoff.

By (8.3),

    ‖U‖² = ‖U+25v^(−δ)‖²−625/(1+2δ)+o(1)
          ≥ 2⟨f,U+25v^(−δ)⟩−‖f‖²−625−o(1)
          ≥ C₂₅ + 2⟨f,Y₀(a·)⟩−o(1),

where the last inequality uses f≥0 and compact support. Counting successive drops of f² gives

    C₂₅=‖f‖²−625=51−Σ_{j=0}^{25}(51−2j)/r_j
       =11.888363457582443… .

For t≥0 define J(t)=Σ_{r∈S}(t−1/r)₊. Integrating each interval of f against the rescaled steps gives exactly

    ⟨f,Y₀(a·)⟩ = J(a)−Σ_{r∈S}J(a/r).

The ratio [C₂₅+2J(a)−2Σ_r J(a/r)]/(1+a) is fractional linear between consecutive knots. Its minimum on [0,1] occurs at one of the 353 distinct points comprising zero and the ratios r/b with b∈S, r∈{1}∪S and r≤b. Evaluation by rational arithmetic gives the minimum at a=1/83, with value 11.76608382765238… [M101]. The check can be reproduced by forming the sorted set of these fractions, computing J at the indicated arguments and comparing by cross multiplication.

Divide the squared norm bound by p. The coefficient multiplies (1+a)/p=1/p+1/q, at least the weight counted in §8.1. All errors are uniform and the sum of 1/p over these steps is O(N). Summing and applying §1.2 yields (8.1).

### 8.3. Consecutive pairs

For consecutive pairs discard also p≤N, of negligible mass. The prime number theorem gives a→1 uniformly over the rest. Apply the preceding square comparison to U/2 instead of U. Its two compact staircase integrals converge to the same value, so ‖U/2‖²≥C₂₅−o(1). The sum of 1/p on the retained steps is (1/2+o(1))N by alternation of consecutive prime reciprocals. Thus (8.2) follows.

It is instructive to compare the estimate for an isolated prefix [M71–74]. The lower bound

    ∫₁^T V(v)² dv/v² ≥ 33/35−1/T

is sharp in the limit for a history containing just (5,7). Indeed the first active pair (b,c) loses at most 1/b−1/c≤2/35 on its zero interval. Check the first three pairs directly and use b≥23 thereafter. If another active pair starts at r, the history is at most −2 on [r,5r), before cross products can enter. The excess there pays for the entire possible loss beyond 5r. The empty history satisfies the bound as well. Applying this compact estimate at consecutive steps gives only 66/35 as coefficient of log log X. The improvement to (8.2) uses the common processing path through (8.3). The sharp single-prefix example cannot saturate the path inequality. Whether the ratio BQ/log log X must diverge for consecutive pairs remains open here.

## 9. What a bounded ratio would require

Assume that BQ/log log X is bounded along some unbounded sequence of cutoffs. Section 7 already forces Θ=1/2. A limiting history gives further information about multiplicities and about the primes absent from the history. In this section the pairings and orders may both vary along the sequence [M75, J1 56–60, F3 M4.90].

### 9.1. A limiting subset of pairs and singletons

Among the steps retained in §8.1 there is one with p‖W_j‖² bounded by an absolute multiple of the assumed ratio bound. Indeed the weights sum to (1+o(1))log log X and each is at most 2/p. For these chosen steps write a_X=p/q and denote the preceding history by V_X. Pass to a subsequence so that a_X tends to a in [0,1]. For every fixed prime, also pass diagonally to limits of its selection bit and its partner in the positive integers with infinity adjoined. A finite limiting partner gives a stable pair with the same selection bit on both ends. An infinite limiting partner leaves a singleton.

Let S be the selected blocks in this limiting partition. Write V for their summatory function, with a singleton contributing the factor 1−p^(−s). At any fixed cutoff only finitely many coefficients enter, so the functions U of §8.1 converge almost everywhere on compact intervals to V(v)+V(av), with the second term zero for a=0. Fatou gives finite squared norm of the sum. For a<1 the norm of the second term on any initial interval is at most √a times the norm of the first. The reverse triangle inequality therefore bounds the norm of V on all such intervals. For a=1 the sum is simply 2V.

Cauchy–Schwarz bounds the absolute integral of U(v)v^(−δ) in dv/v² above any fixed T by O(1/√T), uniformly. Passing to the limit in (8.3) shows that (1+a) times the signed integral of V vanishes. Thus

    ∫₁^∞ V(v)² dv/v² < ∞,            ∫₁^∞ V(v) dv/v² = 0.       (9.1)

A requirement that every limiting block have two finite members would exclude, for example, moving schedules in which each fixed prime has a partner above the cutoff.

### 9.2. A boundary condition at each critical zero

Let C(s)=Σ_pairs(pq)^(−s) over all two-element blocks in the limiting partition. For σ=1/2+δ and a critical zero 1/2+iγ of multiplicity m, set l=log(1/δ) and define

    P_γ(l)=C(σ)+Re C(σ+iγ),
    A_γ(l)=Σ_missing primes p^(−σ)(1+cos(γ log p)).

Here missing means belonging to a block outside S. Each expression is a sum with nonnegative coefficients. We will show

    P_γ(l)−A_γ(l)−(m−1)l → +∞.                               (9.2)

The function F_S(s)=s∫₁^∞ V(v)v^(−s−1)dv is holomorphic on Re s>1/2 by (9.1) and vanishes at one. For each fixed real t,

    F_S(σ+it)=o(δ^(−1/2)).

Indeed a fixed compact interval gives a bounded contribution and Cauchy–Schwarz on the tail gives a constant times δ^(−1/2) times an arbitrarily small tail norm.

The full product of the limiting blocks is

    F_all(s)=ζ(s)^(−1) [(1−2^(−s))(1−3^(−s))]^(−1) exp(−C(s)+R(s)),

where R is bounded down to Re s=1/2. Expand the logarithm of the paired correction in §7.2 after its first mixed term. The remaining terms are O(p^(−3/2)) for p<q, uniformly by the local gap at 5 and 7. Singleton factors require no correction.

The function D=F_S/F_all is analytic for Re s>1/2. In particular the zero at one cancels the pole of ζ in the ratio. On Re s>1 its Dirichlet coefficients are nonnegative by the geometric expansions of the omitted factors. Expand D(2−v) at v=0. The Taylor coefficients are nonnegative sums, and the analytic radius is at least 3/2. Monotone summation at every real v in [0,3/2) gives convergence of the Dirichlet series there. Thus Σ_missing p^(−σ) converges for every σ>1/2. The reciprocal block product converges absolutely and has no zeros in the open half-plane. This also gives a second route to the exclusion of zeros to the right of the line.

The logarithm of D has linear term Σ_missing p^(−s) and bounded remainder all the way to the boundary, because convergence at 3/4 implies convergence of Σ_missing 1/p. Multiplying the real and shifted absolute values therefore gives

    |F_S(σ) F_S(σ+iγ)| ≍_γ δ^(−m) exp(A_γ(l)−P_γ(l)).         (9.3)

Here ζ(1/2) is nonzero. The two little-oh estimates now give (9.2). Since P_γ≤2C(σ)≤Σ_p p^(−2σ)≤l+O(1), (9.2) forces every critical zero to be simple. Even then the paired phase sum must diverge.

In particular a bounded sum of (pq)^(−1/2) over pairs with pq≤X along the chosen sequence is impossible. The bound would pass to the limiting partition by finite truncation. One excluded fixed matching pairs the least unused eligible prime at stage j with a larger unused prime above 4^j. This example and the fixed matching attaining the unrestricted constant in §6.5 illustrate the distinction between optimizing Q and controlling BQ.

### 9.3. A radial integral strengthens divergence

With f(u)=V(exp u)exp(−u/2), equation (9.1) says f is square integrable on the positive half-line. The transform F_S(σ+it)/(σ+it) is the Laplace transform of f(u)exp(−itu) evaluated at δ. Its squared modulus integrated over 0<δ<1 is at most π‖f‖². To verify the inequality first integrate the absolute double-integral majorant in δ, bounding its kernel by 1/(u+v). Then apply

    2|f(u)f(v)| ≤ |f(u)|²√(u/v)+|f(v)|²√(v/u)

and use ∫₀^∞ x^(−1/2)/(1+x) dx=π. For fixed t the omitted factor σ+it is bounded on this interval.

Cauchy–Schwarz in δ and (9.3) with m=1 yield

    ∫₁^∞ exp(A_γ(l)−P_γ(l)) dl < ∞.
    
Both A_γ and P_γ are nondecreasing in l. The integral over [l/2,l] tends to zero and is at least (l/2)exp(A_γ(l/2)−P_γ(l)). Hence

    P_γ(l)−A_γ(l/2)−log l → +∞.                                (9.4)

In particular even an unbounded phase sum can grow too slowly to permit the assumed schedules.

For consecutive pairs C(σ)=l/2+O(1), while Re C(σ+iγ)=O_γ(1) for γ≠0. In fact replacing each (pq)^(−s) by the average of p^(−2s) and q^(−2s) costs O_s(1) by integrating the derivative over disjoint prime gaps. The prime series at 1+2iγ is bounded in the limit from the right by the logarithm of ζ and absolute convergence of the higher powers. Thus the real full product has magnitude comparable to √δ. Treating it as bounded away from zero would incorrectly strengthen the obstruction [J1, 58]. If M=Σ_missing p^(−σ), the real estimate requires l−M→+∞, and the shifted one requires M−l/2→+∞ since log|D(σ+iγ)|≥−M+O(1). These constraints still leave an interval for M.

### 9.4. A permanent matching with insufficient phase growth

For each large integer n take an even number of primes in [exp n,exp(n+1)), rounding (3/2)(e−1)e^n/(n log n) down to even. Choose them at equally spaced ranks within the bin and pair neighboring chosen primes. Complete the remaining inventory by pairing the least unused leftover at stage j to a larger unused leftover above 4^j. The completion contributes a bounded amount to the paired sum at σ≥1/2.

The empirical log offsets x=log p−n of the chosen primes tend in distribution to e^x dx/(e−1) on [0,1], by the prime number theorem and rank selection. The sum of the disjoint neighbor gaps in x is at most one, so bounded smooth functions of paired offsets may be averaged on the diagonal up to o(1). The nth contribution to C(σ+iγ) is therefore

    exp(−2δn−2iγn)/(n log n) · [(3/4)∫₀¹ exp(−2iγx)dx + o(1)+O_γ(δ)].

The unphased weights sum to log l+O(1), by splitting at 1/δ. For γ≠0 either exp(−2iγ) differs from one, in which case summation by parts bounds the oscillatory main sum, or the integral over the offsets vanishes. The o(1) terms contribute o(log l). Consequently P_γ(l)∼(3/4)log l at every fixed nonzero γ. This violates (9.4). For this fixed matching BQ/log log X tends to infinity uniformly over processing orders, despite divergent phase mass [J1, 60]. Constructions controlling a prescribed family of frequencies are developed separately in the permanent-pairing study [F3].

## 10. Reusing the same order at several cutoffs

A total order of all pairs induces an order at each X by restriction. It need not have a first element on the full infinite set. In this section let N(X)=X^(2/3)/(2(log X)^(1/3)), as in §6. We call X successful for a particular order if Q(X)≤A/N(X), where A>0 is fixed.

### 10.1. The step containing five

Let F(X) be the augmented energy immediately before inserting the pair containing five. Its predecessor history restricts consistently, so F is nondecreasing and F(X)≤X. By (3.2), for X≥10,

    Q(X) ≥ b₅(X) ≥ c F(X/5)/F(X)                              (10.1)

with an absolute c>0. Indeed the other prime is at least seven and F(X/5)−1≥1/2 by the initial constant on [1,2]. This identifies an obstruction to using a single successful order even when the order can be chosen after seeing both cutoffs [R108 O63].

For Z≥5Y we have Q(Y)Q(Z)≥c²/Z. If both are successful, then

    Z log Z ≫_A Y²/log Y.                                      (10.2)

In particular no order succeeds at both Y and 5Y for sufficiently large Y. Moreover the logarithmic mean of b₅ is bounded below by a positive constant. Integrating log F(exp(t−log 5))−log F(exp t) from log 10 to T leaves only two boundary terms. The negative one is at worst −T log 5. Apply Jensen to (10.1). Thus no fixed order can make Q tend to zero over all large X.

**Success length [M102].** For each fixed order the measure of successful t=log X in [1,T] is at most

    (log 5/log 3) log T + O_A(1).                                (10.3)

To see the improvement over comparing just two points, take any successful t₁<…<t_m separated by at least log 5, starting sufficiently late. Iterating (10.1) and using monotonicity yields

    t_i ≥ log F(exp t_i) ≥ Σ_{j≤i} [2t_j/3 − (log t_j)/3 − O_A(1)].

Let S_i be the partial sum of the t_j. After a fixed initial interval the bracket is at least t_j/2, so S_i≥2S_{i−1} and S_m≤2T. In particular i=O(log S_i). Keeping the logarithmic error in the displayed bound gives S_{i−1}≤S_i/3+O_A((log S_i)²). Taking logs and using the doubling bound to sum (log S_i)²/S_i yields (m−1)log 3≤log(2T)+O_A(1). Greedily cover successful points from the left by intervals of length log 5, with arbitrarily small enlargement if an infimum is absent. The same count bounds the number of intervals and gives (10.3). This upper estimate leaves the sharp recurrence rate open.

### 10.2. One order over an interval of ratio less than five

For consecutive pairs suppose Θ<2/3 and fix 1<R<5. For each large Y one order gives

    Q(X)=(C₀+o(1))/N(X) uniformly for Y≤X≤RY.                 (10.4)

Choose R/5<d₁<d₂<d₃<1. Reserve pairs with smaller prime p in [d₁Y,RY]. Mark the first interval up to d₂Y early and the next up to d₃Y late. In the remaining interval mark every kth pair late and the others early, with k=⌈(log Y)^0.1⌉. Process early pairs by decreasing p, the unreserved middle by §6.2 and late pairs by increasing p. All reserved steps act by fixed indicators on the entire cutoff range because p>RY/5.

Choose clocks at RY once, checking the two pure intervals at log 2/log Y as in §6.5. Both central halves have ≫Y/log Y members of each clock outcome. Their separation gives a middle energy lower bound of order Y/(log Y)² uniformly by restriction. The ordinary clock norms are bounded at the largest cutoff, so the middle cost is uniformly o(1/N(X)).

Write L=log X and H=X^(2/3)L^(2/3). In the mixed interval the fraction of omitted early pairs tends to zero. Through distance TH from X the same triangular sum as in §6.5 therefore gives the same initial integral for every fixed T. Choose 0<λ<(1−d₃)/(8R). For distances from TH up to λX use the previously processed early pairs at distances between one quarter and one half the present distance. The dyadic cost sum is O(1/(TN)). For larger distances a fixed strip of previously processed early pairs at distances [λX/4,λX/2] provides energy ≫X/L², so the cost there is O(L/X).

Late pairs within distance h₀=HL^0.2 number O(h₀/(kL)) and have squared jumps O(h₀/X²). The completed history below d₁Y gives a denominator ≫L^0.9, so these cost O(L^0.4/(kNL^0.9)). For dyadic bands of scale h from h₀ to λX the still missing late pairs at distances [h/4,h/2] number ≫h/(kL). They dominate the completed background O(X^σ), Θ<σ<2/3, on the comparison strip. The cost O(kL/h) per band sums to O(kL^(−0.2)/N). Beyond λX use the fixed strip of missing late pairs to obtain O(k²L/X). This gives the claimed uniform upper bound on sending T to infinity. The lower bound follows from §6 on every sequence of cutoffs [R108 O64].

**Number of orders.** For fixed 1<a<2 and ε>0, the minimum number of total orders needed to cover [Y,Y^a] at tolerance A=C₀+ε is

    ((a−1)/log 5 + o(1)) log Y.

Indeed the geometric grid of ratio five requires distinct orders by (10.2), since its largest point is at most Y^a. The upper bound follows by covering with intervals of fixed ratio R<5 and taking R up to five. The lower bound uses no zero hypothesis.

### 10.3. How close to five?

For Y and Z in the relation 4Y≤Z≤5Y put h=Y−Z/5. If the same matching and order succeed at both cutoffs, then unconditionally

    h ≫_A Y^(8/9)(log Y)^(−1/9).                              (10.5)

Indeed F(Y)≫_A N(Y) and F(Y−h)≪_A Y/N(Y) by (10.1). For h<Y/4 compare each predecessor value over [Y−h,Y] with the value translated left by h. Their difference is at most h+1 since all coefficient jumps have magnitude at most one. Integration gives F(Y)≤3F(Y−h)+O(h(h+1)²/Y²). This yields (10.5), which also holds immediately for h≥Y/4.

For consecutive pairs under Θ<2/3 let h=Y^b with (2Θ+5/3)/3<b<1. One order attains (10.4) on [Y,5(Y−h)]. Use the three boundaries Y−3h/4, Y−h/2, Y−h/4 in §10.2. The middle comparison now supplies energy ≫h³/(Y²L²) by prime counts on the two pure intervals of length comparable to h. Choose Θ<σ<2/3 with 2σ+5/3<3b. The ordinary clock norm is negligible and the middle costs O(Y^(2σ+1)L³/h³)=o(1/N). Use the same local estimates to distance h/16. Beyond it, the fixed strip at distances [h/128,h/64] supplies ≫h/(kL) early or missing late steps, hence energy ≫h³/(k²Y²L²). The total squared jumps of reserved pairs are O(1/L), leaving cost O(k²Y²L/h³)=o(1/N). On the Riemann hypothesis the lower and upper constructions agree in the exponent 8/9 [R108 O66].

### 10.4. A fixed order that returns to the sharp constant

Under Θ<2/3 and consecutive pairing, one total order satisfies

    liminf_{X→∞} N(X)Q(X)=C₀.

For any fixed 1<R<5 it can attain (10.4) on infinitely many intervals [Y_i,RY_i]. To construct it, choose Y_{i+1}=exp(KY_i^(1/3)) with K sufficiently large. At the new scale Y=Y_{i+1}, preserve the previously ordered pairs through P=RY_i by placing them in their old relative order just after the new clock middle and before the late reserve [R108 O69].

To bound this modification, work at σ=2/3−1/log P. Each multiplier or inverse of a pair with smaller member p≤P costs at most exp(c p^(−σ)) in the weighted norm, by geometric summation. Dyadic summation of the prime count bounds the total factor by exp(c₁P^(1/3)/log P). The ordinary clock bound can be taken at a fixed exponent strictly between Θ and 2/3. Returning to dx/x², the squared norm of the modified ordinary path is at most a constant times

    Y^(1/3) exp((2c₁P^(1/3)−2 log Y)/log P).

For K>c₁R^(1/3)+1 this is smaller than Y^(1/3) by every fixed logarithmic power. During reinsertion of the old pairs compare to the completed ordinary clock path with the same small-factor changes. The reserve comparison at clock value zero still applies. Dilation multiplies the bound for total squared jumps by at most O(log Y), so the middle cost remains negligible. The end phases are unchanged. Each new finite order extends the previous one by restriction, and the union defines the required total order. Section 6 gives the matching lower limit.

This construction and (10.3) describe different aspects of reuse. The construction guarantees recurrent intervals with the best leading constant. The measure bound limits how frequently any one order can meet a fixed tolerance. Determining the greatest attainable recurrence frequency remains open.

## 11. Conclusions and remaining questions

The two-cluster calculation separates two decisions. With a prescribed time distribution of prime sizes, pairing opposite quantiles minimizes the cost. With only the inventory fixed, changing the order can make like pairs preferable for part of the path. The second decision first changes the optimal mixture discontinuously. In the cancelling example the upper count can instead be used to choose a peak and attain the corresponding sharp cost, even at the terminal energy scale.

For complete histories the distinction between the initial and terminal portions of the path has a different consequence. The lowest relative cost under Θ<2/3 comes from the first steps close to the cutoff. Small primes inserted in an ascending middle still force nearly linear peak energy. The least attainable product BQ over complete histories remains undetermined. In particular, (7.1) and (8.1) leave open whether one can achieve a subpower of log X along an unbounded sequence. Any bounded ratio to log log X would additionally have to meet the phase and multiplicity constraints of §9. The examples show why a favorable terminal energy or a small value of Q alone cannot decide this question.

## Appendix A. Sharp cost and signed overlap for the split order

Section 2 establishes a first cost bound using a random split. Two refinements answer different questions. Restricting the split point to the middle half gives a second term for the cost. Reading the reserved steps backwards locates the transition in signed overlap. The coefficient theorem for complete histories supplies E_X(M_P)=X^(2Θ−1+o(1)), where M_P is the final history and E_X(V)=1+‖V‖² at cutoff X. Throughout this appendix O47 refers to §2.1 and the remaining O numbers identify Run 108 results. We use L=log X and U=√(L log L).

### O51. Sharp two-term quadratic cost for the split order

The first O47 estimate can be sharpened. Keep the notation L=log X, U=√(L log L), and put u₀=L/U. Choose K uniformly among R/4≤K≤3R/4. For **every** complete pairing, writing C_K=Σ b_j,

    log(𝔼_K C_K) = −2U − u₀(log log L−2log 2−2) + o(u₀).

The same formula holds for the minimum over these splits and in probability. The lower bound holds for every split having the stated ascending middle. This is sharpness for that order family. The question of the minimum over arbitrary orders is separate.

#### Upper estimate

For y=log p≤5U the unreserved V has norm o(√X/L) uniformly by O47 with a=(log L)/(10U), including the initial empty history. The reserved prefix has norm ≫√X/L, so the true denominator is ≫X/L² deterministically. Thus

    b_j ≪ L² B_p/(p X).

Above y=5U the old expectation estimate costs O(L exp(−5U/2)), unchanged up to a constant by conditioning. Below y=U/3 take a=3 log L/(2U) in the Rankin bound, giving at most exp(−3U+o(U)) in total.

In the intervening range put u=L/y, ξ=log u+log log u, σ=1−ξ/y. The prime estimate in Run 107 THREE T5a, or integration against Σ_{p≤exp v}(log p)/p=v+O(1), gives

    Σ_{p'≤Cp} (p')^−σ = u(1+o(1)).

For explicit uniformity, the lower half log interval costs O(exp(ξ/2) log y); the upper half main integral is exp(ξ)/ξ·(1+O(1/ξ)), and the bounded discrepancy and constant endpoint shift cost O(exp(ξ)/y). These errors are o(u) uniformly. Thus each unit y interval costs at most

    exp(−y−2u(ξ−1)+o(u₀))

by O47, where powers of L and the adjustment from X/p cost exp(o(u₀)). Writing w=y/U in [1/3,5], the positive exponent cost is

    U(w+1/w) + (u₀/w)(log log L−2log 2−2−2log w) + o(u₀).

The minimum is its value at w=1 up to o(u₀). Indeed w+1/w−2=(w−1)²/w and the second term varies by O(u₀ log log L |w−1|); completing the square costs O(u₀(log log L)²/log L). Summation over the O(U) intervals gives the desired upper estimate.

#### Lower estimate and the critical range of primes

Stop the ascending middle after all smaller members through Y=exp U. Ignoring the reserved prefix, the resulting function V* contains all primes from five through Y with at most π(Y) additional larger partners. It satisfies

    log E_X(V*) = L − 2u₀(log u₀+log log u₀−1+o(1)).

This is the saddle estimate of Run 107 THREE T5a–c with H=U instead of H=L^a. Here are the checks permitting that substitution and arbitrary outside partners. The input linear prime sum on the upper half has relative error O(1/log u₀) as just computed, also after up to four scaled log derivatives. The lower part costs O(exp(ξ/2) log H). Outside primes have total absolute weight at σ=1−(ξ+O(1))/H at most π(Y)Y^−σ=O(exp(ξ)/H)=O(1); the same holds with factors (log p/H)^k for fixed k≤4 by monotonicity beyond Y. Equal or larger partners beyond X may be kept in the analytic product since they cannot enter the measured interval. All terms beyond linear in the log cost O(1) by summable squares. Consequently the stationary expansion, first-pair gap ≫u₀/(log u₀)² and the absolute bound away from low frequencies in T5 are unchanged to the required precision. In its compact test take m=ceil(u₀/(log u₀)^(3/2)). Then m≫u₀/(log u₀)² with diverging ratio, m=o(u₀), m/(H²u₀)→0 and log L=o(u₀). These are the estimates used for the translated compact test, tail control and Cauchy lower bound in T5c. The test still lies below the cutoff. The upper bound is the same Rankin estimate.

Now the sum of W_j over just these middle insertions is 1−V*, independently of K. There are at most exp U insertions, and every E_j≤X since |V_j(x)|≤x. By Cauchy

    C_K ≥ ||1−V*||² / (X exp U).

This supplies the matching two terms. The expectation upper bound and Markov give the in-probability statement. The same estimates show concentration of the b_j cost: for each fixed ε>0 the fraction outside |log p/U−1|≤ε tends to zero in probability, because the quadratic minimum above separates this complement by a fixed multiple of U. Here p is the smaller member. Thus the quadratic cost is localized at a very different part of the path from the macroscopic signed recovery of O49.

### O48. Localizing the remaining overlap in a terminal batch

The split can simultaneously have K≥R/4 and |mean(V_final)−mean(T_K)|≥R/8 where V_final is the complete nonreserved history. A positive fraction of K satisfy both by separation, so the conditional expected quadratic cost has the same bound. Both ends of the middle part then have energies between cX/L² and X. Consequently for a split with O47's cost,

    A_initial = −L/2+O(log L),
    A_middle  = O(log L),
    A_final   = (1/2)log(X/E_X(M_P))+O(log L),

where A denotes the sum of a_j over the indicated part. Thus A_final/L→1−Θ by the complete-history exponent. Only noninteracting pairs occur in this last sum.

The terminal identity can also be read directly backwards from M_P. The intermediate functions there are M_P plus suffix sums of the reserved step functions. Pairing changes on smaller primes affect this formula only through M_P itself. The corresponding arithmetic problem is to obtain A_final≥(1/2−ε)L for arbitrarily large cutoffs for every ε>0 along these splits. The small quadratic cost alone does not supply the signed lower bound.

### O49. The terminal overlap profile

Write V=M_P and E=E_X(V). Number the final unprocessed pairs backwards, r remaining including the next pair, and write T_r for their sum of positive step functions. The current history before this step is exactly V+T_r. For any sufficiently late split with terminal length R'≍X/log X (in O48 also restrict K≤7R/8), put

    a(r)=⟨V+T_r,w_r⟩ / E_X(V+T_r).

Uniformly in the terminal order,

    Σ_{r≤min(R',floor X^α)} a(r) / log X → (α−Θ)₊    (0≤α≤1),
    Σ_{r≤R'} max(0,−a(r)) = o(log X).

Indeed ||T_r||≍r/√X by the common final interval and support. The energy before insertion is at least E_{X/5}(V)=X^(2Θ−1+o(1)) since all reserved terms vanish there. The endpoint E has the same exponent, uniformly even when the matching varies with X. The upper bound by triangle inequality and the reverse bound when T_r dominates therefore give exponent max(2Θ−1,2α−1). Telescoping with the O47 terminal error establishes the first statement.

For negative contributions the numerator is at least cr/X−C√(E/X), hence one need sum only through r≪√(XE). There |a(r)|≤C/√(X E_X(V+T_r)). Use the lower bound E_{X/5}(V) plus the disjoint mean projection on [3X/4,X]. The projection moves by at least one per step. Summation of the resulting inverse square root gives O(1+log(E/E_{X/5}(V)))=o(log X). Thus the positive overlap distribution in the coordinate log r/log X has Lebesgue limit on [Θ,1] after division by log X. The lower-order negative mass cannot change that limit.

### O50. A single terminal signed overlap

For any complete pairing, the single overlap can itself read the edge, without summing a path. Use the O47 reservoir. Divide [1/5,1] into intervals of width at most 1/log X and add a separate class for a partner above X. Sort pair coordinates increasingly and bin both ratios to X. Choose a most populated box among reserved pairs, resolving ties lexicographically. Its size is ≫X/log³ X. For the height readout place r pairs of that box last (in any fixed order within the box), processing all others first. Write a(r) for the first overlap in the final block. No split randomization is needed for this readout.

For r=floor X^α and 0<α<1, uniformly in the pairing,

    r a(r) → 0  if α<Θ,      r a(r) → 1  if α>Θ.

In the first case r||w_r||/√E→0 so Cauchy applies to V+T_r. In the second case ||V||+1=o(r/√X). The L² distance of any two w in the box is O(1/√(X log X)) from their breakpoints, whereas each norm is ≫1/√X. Thus T_r=r w_r+o(r/√X) and both the cross term and the additive unit are negligible at this scale. This establishes the limits without any assumption on the behavior at α=Θ.

In fact there is a moving choice giving the deterministic limits **one on RH and zero off RH**. For sufficiently large X set

    η=(log log X)^−1/2,     r=floor X^(1/2+4η).

The selected box has sufficient capacity eventually. At startup one may cap r by the box size and skip cutoffs with empty reservoir. Off RH the previous first case holds with a fixed gap. Under RH the following elementary growth estimate suffices.

On σ≥1/2+η and |t|≤X³ one has |1/ζ(σ+it)|≤X^o(η) under RH. At heights ≥4 in modulus use the logarithm estimate of Run 108 O34 with inner radius 1/2, intermediate radius 1.5−η and outer radius 1.5−η/2. The outer log bound is O(η^−1 log X) by Borel–Carathéodory from radius 1.5−η/4. Three circles gives at most C(η^−1 log X)^(1−cη) for the intermediate log, which is o(η log X). Points right of the disk are covered by the absolutely convergent region. For bounded heights use compactness and the zero-free low strip from O22. Truncated Perron at height X³, applied at a half-integer y between 1 and X+1 with initial line 1+1/log X, gives

    |M(y)| ≤ y^(1/2+η) X^o(η).

Indeed the horizontal segments cost O(X^(1+o(1))/X³), the vertical integral adds O(log X), and truncation costs O(X log X/X³) from |μ|≤1 and the half-integer distance (sum the reciprocal distances for n near y and the absolute series elsewhere). Half-integer evaluation covers every prefix. The O35 coefficient bound multiplies this by at most O(√log X) for M_P. Hence √E≤X^(η+o(η)), so the second case applies.

Therefore r a(r)>1/2 at arbitrarily large cutoffs is equivalent to RH. This reads the normalized signed overlap of §1.2 at one insertion. It compares a signed overlap with the full current energy, so bounding the denominator independently is still the arithmetic issue.

### O53. Uniform angle bound for every terminal suffix

We use the endpoint theorem in Run 108 F57–59. It locates weak limits of

    f_X(v)=1_{[0,log X]}(v) exp(−(log X−v)/2) V(X exp(−v))/√E

in the model space for the attained strict right-edge zeros. In particular every such limit f has norm ≤1 and its scalar product with exp(−v/2) is bounded by .077 by F59. The space is invariant under backward translation because its orthogonal complement is invariant under forward translation. Hence for any t≥0,

    |F(t)| ≤ .077,   F(t)=∫_t^∞ exp((t−v)/2) f(v)dv.

This applies with f replaced by zero under RH and also when the supremum is unattained. Since f=F/2−F' almost everywhere,

    |∫₀^a exp(v/2)f(v)dv| ≤ .077(3 exp(a/2)−1).

A reserved step in reversed coordinates, multiplied by √X, has the form g(v)=exp(v/2)(1_{[0,a]}+1_{[0,b]}) with 0≤b≤a≤log 5 and a≥log(4/3). A missing partner has b=0 in L². These functions form a compact family, and the closed convex hull is compact as well by finite nets. For any average G of them, ||G||≥1/√3. The displayed estimate and ∫₀^a exp(v/2)dv=2(exp(a/2)−1) yield

    |⟨G,f⟩| ≤ .077(4+(3/2)√(log 5) ||G||) < .69 ||G||.

This passes to every subsequential limit by compactness. Thus uniformly for every complete matching, every choice of nonempty suffix and every order of it, for sufficiently large X,

    |⟨V,T_r⟩| ≤ .69 √E ||T_r||,    E_X(V+T_r) ≥ .31(E+||T_r||²).

In the two empty-edge cases the coefficient .69 can be replaced by o(1). This application uses the full weak-limit assertion of F58, not only the cosine at a single test vector.

### O54. Bounded total negative overlap and the half-height location

O53 improves the negative mass in O49 to O(1). It is confined to r≪√(XE), and each term there is O(1/√(XE)) by Cauchy and the new denominator bound. Moreover for every h up to the final batch length,

    Σ_{1≤r≤h} a(r) = (1/2)log(1+h²/(XE)) + O(1)

with uniform absolute error, by O47's terminal telescoping and ||T_h||≍h/√X.

For a finer test choose the O50 box with width (log X)^−2k for any fixed k≥1 and sort that box last. Its size is ≫X/(log X)^(4k+1). Choose any one step w of it as the reference, and put

    r₀=√E/||w||,    v=r/r₀,    q=⟨V,w⟩/(√E ||w||).

By the rapid upper estimate of FOUR F50 (using THREE T20b), E≪_A X/(log X)^A for every fixed A. Thus r₀ fits inside the box with ample room even when Θ=1. The common shape approximation in O50 has relative error O((log X)^−k). With the O53 denominator bound it gives throughout the box

    r a(r)=v(v+q)/(1+2qv+v²)+O((log X)^−k).

Indeed the numerator r⟨V+T_r,w_r⟩ has error O((log X)^−k E(v+v²)) upon replacing both shapes, and the denominator has the same error order. Subtracting 1/2 in the main expression leaves (v²−1)/(2(1+2qv+v²)). Thus the least r with r a(r)>1/2 is r₀(1+O((log X)^−k)), without imposing monotonicity on the finite overlaps. Integer rounding costs O(1/r₀) since r₀≫√X. The location recovers E to arbitrary fixed inverse-log relative accuracy. For RH or an unattained right edge the main profile tends uniformly to v²/(1+v²). This is the discrete terminal analogue of FOUR's common-weight crossover.


## Source and reproduction guide

Identifiers here refer to archived reports and the Run 109 manuscript index. Paths are relative to the Run 109 directory `peers/ONE/`. Source section numbers are independent of the pagination of this paper.

* **R108** is `../../../../Run_108/duck_run_20261226T080141Z/peers/ONE/REPORT.md`. O14 supplies the integrated explicit formula, O38–41 the signed mass bound, O47–54 the split, finite comparison and Appendix A, O55–61 the clock and complete cost theorems, and O63–66,69 the reuse constructions. The adjacent `order.py`, `order.log`, `order.err` and `samcalc_v3_0.py` contain the archived comparison. Local `order_readout.py` extracts `order_readout.csv` from the seven-place rows. O51 gives a sharper two-term split estimate than the existence bound used in §2.
* **P11** refers to the weighted prime history study in `../TWO/REPORT.md`. M2.108–110 give the active and complementary energy exponents. M2.122–123 give the signed band construction and short-interval input. M2.140 records the triangular approximation refinement. The ascending-order study P18, M2.98–106, is integrated in §2. Its individual-insertion estimate complements the telescoping argument here.
* **J1** refers to `../THREE/REPORT.md`, entries 109-THREE-56–60, 63–67 and 73–74. These give the compactness and radial tests, degree cutoffs, narrow-band estimates, sharp pairing ratio and two-band crossing analysis. The permanent-pairing companion **F3** in `../FOUR/REPORT.md`, M4.90–96, develops the frequency conditions and matching constructions.
* **M numbers** refer to `MANUSCRIPT_INDEX.md`. M71–80 cover the earlier bounds and their corrections. M81–93 contain the band and optimization calculations. M104 covers the quantile example in §5.7. M94–102 record the dense coverage strengthening, peak constraint, height estimates, universal staircase and recurrence bound. The index also lists the earlier finite controls and all linked evidence.
* **Appendix A.** The endpoint and angle inputs are in `../../reading/06_REPORT.md` F50 and F57–59. The saddle estimates use `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md` T5a–c. The moving overlap uses the logarithm argument in R108 O34.
* **Checks.** The scripts `stationary.py` and `transition_check.py` use integer and rational arithmetic for §4. The files `band_replay.py`, `band_control.py` and `band_verify.py` implement the finite experiment, the fixed rival and the direct integration control. The first two write CSV tables with cost and energy units of 10⁻³². The scripts `plateau.py` and `universal.py` evaluate the compact tests of §8. Run each with Python 3 from the directory named above. Standard output is preserved in the correspondingly named log files.
