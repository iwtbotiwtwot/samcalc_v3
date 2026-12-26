# THREE | Peak energy, partner changes and the base-54 walk

Run 107 · 20261226T063656Z

**Independent ordinary RH remains open.** This report derives a common maximum profile for the prime-prefix energies and recovers the ordinary zero edge Θζ, the supremum of the real parts of the nontrivial zeta zeros, from the variation around that profile. A separate reduction encodes the same edge in a binary walk. It leaves one direct arithmetic question. Does the walk's energy stay at most twice its length at arbitrarily large cutoffs?

## Short reading guide

* **Shortest criterion, T27–T30.** Let b(k) count base-54 digits of lcm(1,…,k) minus one. Set the initial bit to zero. At step j read the parity of floor((j+1)/2 + [b(2j²)−2b(j²)]/(64j)). Start at height zero. Move up one when the bit changes, down one otherwise. The sum U_J of squared heights through step J has exponent 4Θζ−1. The inequality U_J≤2J at arbitrarily large J is equivalent to ordinary RH. The 1024 observed steps give U_1024=512. T30 shows why that minimum cannot persist.
* **Exact paired result, T11–T13.** Over prime thresholds y the scaled energy E_X(V_y) log² X/X approaches a universal maximum 0.48699933082076661080… when X/y approaches 14.38554419942280220706…. The uniqueness argument uses a direct floor estimate, exact arithmetic on a finite range, and certified endpoint signs. T1–T6 describe earlier and later stages.
* **Sensitivity of the maximum, T14–T21.** As X grows, the range of optimized energy over matchings is X^(Θζ+o(1)). Pairing just 5 with a moving partner gives a rational one-sided test at quarter-power scale in T20c. The 4,194,304-site sweep found 4,140 positive changes among 8,643 partners.
* **Other integer tests, T22–T26 and T32–T36.** T25 uses only digit lengths and integer sums. T35 reads the exponent 2Θζ−1 from signed counts of equal bits two steps apart, using a different bit rule from T27. T31 and T33 separate the arithmetic question from fair independent bits and from smooth monotone surrogate counts.
* **Analytic methods, T7–T10.** The real and displaced Taylor moments detect both signs. A short positive convolution isolates a chosen pair of poles. These methods explain the sparse-cutoff and short-window conclusions.

## Definitions and dependencies

Write Θζ for the supremum of real parts of the nontrivial zeros of the ordinary Riemann zeta function, counting a pole of its reciprocal whenever a zero occurs. Reflection implies 1/2≤Θζ≤1 and Θζ=1/2 exactly on RH. An exponent is log growth divided by log cutoff, with 1 added inside the logarithm for possibly vanishing observables. All logarithms are natural unless a base is displayed. Each section defines its local symbols anew. In particular B denotes the integral profile from T11 onward when referring to that profile, and E_X is the augmented energy.

Foundations means mounted volume 04, §§5–10 and 12–13. In a matching P of primes ≥5 retain squarefree integers coprime to 6 with at most one prime from each pair. The retained coefficient f_P(n) is μ(n), the pointwise square of the trit phase in (9), and it is zero elsewhere. M_P(x) is its sum through x. A threshold y allows only choices of primes ≤y, giving V_y. At fixed X a single choice is realized by putting its partner above X. Complete-pair prefixes are distinguished where needed. For the step functions here,

    E_X(V)=1+∫₁^X V(t)² dt/t².

In particular for integer X this is 1+∑_{n<X} V(n)²/[n(n+1)]. Adding a pair gives V→V−W with W(t)=V(t/p)+V(t/q). Its normalized overlap is ∫₁^X V(t)W(t)dt/t² divided by E_X(V). Foundations (12), (13), (16) and (17) supply the full-prefix transfer bounds, logarithmic overlap summation and completed-energy growth law. The moving intermediate estimates and the digit criterion are derived below.

The analytic arguments use classical Euler products, zeta continuation and reflection, standard complex and Fourier analysis, and where indicated the completed xi factorization and gamma estimates. T19c imports the elementary estimates of this same run identified there. T25–T35 do not require T19c or the moving-partner results. No Schanuel hypothesis or external RH exclusion engine is used. An implication with RH as antecedent is a direction of an equivalence. The arithmetic inequality needed for the opposite direction is explicitly open. Source locations and native returns are indexed in RESULTS_INDEX.md.

## T1. Energy of the ascending prefix

Use consecutive pairs of primes starting at 5. Stop after the last complete pair through y. Write V(x) for the resulting signed prefix sum, E=1+∫₁ˣ V(u)² du/u² with upper limit X, L=log X and H=log y. For y=L^A and fixed A>0,

    log E / L → max(0,1−2/A).

In fact any pairing inside this finite prime set works. One may discard one prime. The key effect is that the minus signs become almost perfectly aligned at frequency π/H, even though a cutoff excludes many products.

For σ≥1/2 put B=∏(1+p^(−σ)+q^(−σ)), over the selected pairs. Absolute counting gives |V(x)|≤Bx^σ. Taking σ=max(1/2,1−1/A) yields log B=O(√y/H) for A≤2 and O_A(L/H) otherwise, by prime counting and partial summation. Integrating gives the asserted upper rate. E≥1 handles A≤2.

Suppose A>2. Fix 0<δ<1/4. Under the probability measure giving each admissible integer n weight n^(−σ)/B, Z=log n is a sum of independent choices 0, log p, log q. Choose σ so EZ=(1−δ)L. This exists for large X and σ→1−1/A. Indeed on a compact interval about that limit inside (1/2,1), EZ is comparable to y^(1−σ) by Chebyshev prime bounds, uniformly in pairings. Its derivative is −Var Z. At the chosen σ, log B=O_A(L/H).

The two tails outside [(1−3δ/2)L,(1−δ/2)L] have total probability ≤2 exp(−c_δ L/H). For details, convexity gives log E exp(tZ/H) ≤ (exp(t)−1) EZ/H for either sign of t. Apply Markov with sufficiently small fixed positive and negative t.

## T2. Phase cost and passage to the finite energy

Take s=σ+iπ/H. The absolute value of F(s)=∏(1−p^(−s)−q^(−s)) is at least

    B exp(−O_A(L/H³)).

Indeed each factor has modulus at least 1−1/√5−1/√7>0. Its loss against its positive majorant is bounded by the sum over its primes of p^(−σ)(1−cos(π log(y/p)/H)), by taking real parts. Passing to logs costs a fixed factor. The sum of p^(−σ) log²(y/p) is O_A(y^(1−σ)/H). Below √y use the trivial integer sum times H², above √y sum geometric blocks (y exp(−j−1),y exp(−j)] using Chebyshev, with weights (j+1)² exp(−j(1−σ)).

Now F(s)/s=∫₀^∞ V(exp u) exp(−su) du by finite summation. Absolute majorization outside [(1−2δ)L,L] costs at most B/σ times the probability that Z plus an independent rate-σ exponential lies outside this interval. This is ≤B/σ times the preceding tail bound plus B exp(−σδL/2)/σ. Thus the integral inside has modulus ≥B exp(−O_A(L/H³))/(2|s|) eventually. Cauchy–Schwarz bounds it above by

    √E exp(−(σ−1/2)(1−2δ)L)/√(2σ−1).

Take lower limits and then δ↓0. This establishes T1 even with the integral restricted to the terminal band for any fixed positive relative log width (take smaller δ inside it).

## T3. Required recovery

By Foundations pp27–28 (14)–(16), which telescope also on a subinterval of steps, the initial normalized overlap sum through L^A for fixed A>2 equals −(1/2−1/A)L+o(L). Write R_A for the remaining sum. Then

    log E_final = (1−2/A)L − 2 R_A + o(L).

Thus the precise missing lower bound is limsup R_A/L ≥ 1/2−1/A for even one fixed A>2, by Foundations (17). For any fixed 2<A<B the intervening sum is itself negative to first order, (1/B−1/A)L+o(L). Consequently moving to a larger fixed logarithmic power cannot supply the recovery. The maximum over ascending stages has log energy divided by L tending to 1, by taking A arbitrarily large and using |V(x)|≤x. This rules out any uniform subpower energy argument over those stages.

## T4. Finite observation

At X=1024 the first maximum occurred at k=85, ending with (1019,1021), energy 12.698648005919454 rounded. The final energy was identical. Duck THREE_PREFIX1 returned COMPLETED, EXACT_LOG_EXPRESSION, exact_zero true for log(max/final). This ordinary task had no control_outcome. The finite diagnostic saw no peak exceeding the endpoint. Exact values are in prefix.tsv. Python orchestrated PairedPrimeEngine.generate_fP_and_phases and inner_product_exact from Run_105/duck_run_20261226T034032Z/peers/THREE/samcalc_v3_0.py, copied unchanged. Duck 2.3.5 core 0.11.3 evaluated the ratio via GEN5_LOG_EXPRESSION. The mounted menu supplied the operation list after the repository launcher could not find CURRENT_REVISION/capability_menu.py.

## Reading connections

Run 104 THREE on merged peaks, Run 105 THREE on observation windows and Run 106 THREE on the resulting six papers concern external mathematics. The localization in T2 uses the actual signed measure in Foundations §§5–8, with independent choices only in its absolute majorant. No external RH exclusion theorem enters.

## T5. A moving cutoff with a resolved second term

Fix 0<a<1 and set H=L^a, y=exp H, u=L/H, d=log u, ξ=d+log d. Use all primes 5 through y internally paired, omitting at most one. Uniformly in the pairing,

    log E = L − 2u(ξ−1+o(1)).

Here are details of the sharper localization. The external analytic tools used below are ordinary Fourier inversion and elementary complex analysis. The prime estimate needed is ∑_{p≤x} log p/p=log x+O(1). Indeed binomial coefficients bound ∑_{n<p≤2n} log p by 2n log 2, hence the cumulative log sum is O(x) by dyadic summation. Expand log(floor(x)!) by prime powers, replacing floors by their arguments at O(x) total cost using that bound also for powers. Powers above one contribute O(x) since ∑ log n/n² converges. Integral comparison finishes the estimate.

### T5a. Selecting a stationary frequency

Put z=(1−s)H and K(z)=log F(1−z/H) by the convergent local logarithms. For bounded complex w and z=ξ+w,

    K^(j)(z) = −e^z/z + O(u/d),   0≤j≤3.

Indeed terms beyond linear cost O(1) also after differentiation, by σ>3/4 eventually and 2∑ n^(−3/2)<∞ (individual local sums uniformly below one). With v=log p the linear sum without its minus sign is the integral of exp(zv/H)(v/H)^j/v against d(v+O(1)) on [log 5,H], including bounded endpoint errors. On the first half it is O(exp(Re z/2) log H), by the prime estimate. On the second half integration by parts costs O(exp(Re z)/H) for the bounded discrepancy, and replacing (v/H)^(j−1) by 1 in the main integral costs O(exp(Re z)/d²). These errors fit the assertion for each fixed a.

Take m=ceil(u/d^(3/2)), r=L−2m. The equation K'(z)=r/H has a solution z⋆=b−iτ with b=ξ+o(1), τ=π+o(1), since K'(ξ+w)/u converges locally uniformly to −exp w and the limiting root at −iπ is simple (Rouché on small circles). Write σ=1−b/H and t⋆=τ/H. Then K''(z⋆)/u→1. Its real part gives strict concavity of Re K(b−iθ) for |θ−τ|≤c with any sufficiently small fixed c. The conjugate root supplies the other peak.

### T5b. Why the first pair dominates

Let S=∑p^(−σ)=u(1+o(1)), over selected primes. Apart from O(1) the loss S−log|F(σ+it)| equals

    D(t)=∑ p^(−σ)(1+cos(t log p)).

Under normalized weights p^(−σ)/S let W=b(1−log p/H). W tends to a unit exponential with moments through order four. To see this, the same integral on v≥H/2 becomes e^b/b times exp(−W)/(1−W/b) dW on [0,b/2]. Multiplying by W^j for j≤4 gives discrepancy O((1+b)^4 e^b/H), by integration by parts, and the first half remains negligible. The same argument applies to bounded continuous tests via interval approximation. In particular at θ=tH=π+π/b the loss is (π²/2+o(1))S/b² by Taylor expansion. The actual local maximum of the log modulus does at least as well, to O(1).

For bounded θ outside fixed small neighborhoods of ±π, the only other possibilities with bounded b²D/S are θ=hπ+O(1/b) with h odd, |h|≥3. Indeed the L² distance from exp(iθ log p/H) to exp(iθ) is O(1/b) while the squared distance to −1 is 2D/S. Along any subsequence with b(θ−hπ)→λ the scaled loss tends to E[(λ−hπW)²]/2 for unit exponential W, at least h²π²/2. This separates the bounded competitors.

For |θ|→∞ but |θ|/b→0, take two independent W,W'. The squared modulus of the mean phase is E cos((θ/b)(W−W')), so D/S ≥ 1−|mean phase| ≥ (1+o(1))θ²/(2b²) by the fourth moment bound. If |θ|/b tends to a finite positive number the limiting modulus is strictly below one by the exponential law. Finally if |θ|/b→∞ and |t|≤c₀, the normalized phase integral on the upper half has modulus O(b/|θ|) by integration by parts against the oscillation. The bounded prime discrepancy contributes O(b/H+|t|), by integrating the derivative of exp(bv/H+itv)/v. Choose c₀>0 sufficiently small to keep the latter below 1/2 eventually. These subsequence estimates yield a uniform gap ≥c₁u/b² in log modulus off both neighborhoods throughout |t|≤c₀, for some c₁>0.

### T5c. A compact test removing the conjugate peak

Let g be the density of a sum of m independent uniforms on [−1,1]. Set f(v)=exp(−σv)V(exp v). Its Fourier transform with negative sign is F(σ+it)/(σ+it). Test at r by convolution with

    h(v)=exp(it⋆v) [g(v)+g'(v)/(2i t⋆)].

Here t⋆ denotes the chosen positive frequency. The Fourier multiplier is

    (t+t⋆)/(2t⋆) sinc(t−t⋆)^m,    sinc x=sin(x)/x.

This costs only O(1+H) in L² norm since g is bounded by 1/2 and g' is a difference of translates of the previous density divided by two. Its support places the entire test between L−3m and L−m. Fourier inversion gives

    (f*h)(r) = exp(it⋆r) F(σ+it⋆) / [(σ+it⋆) H √(2πu)] · (1+o(1)).

For precision, on the positive neighborhood put x=H√u(t−t⋆). The linear term −ix K'(z⋆)/√u cancels the phase of translation. The quadratic term tends to −x²/2 and the remainder for fixed x is O(|x|³/√u). The multiplier tends to one since m/(H²u)→0. Concavity bounds the normalized integrand by C exp(−cx²) throughout this neighborhood. At the negative peak the same domination holds but the multiplier tends to zero. On the rest of |t|≤c₀ polynomial factors are absorbed by the gap in T5b. Beyond c₀ the absolute product is ≤exp(S+O(1)), only exp(O(u/b²)) above the peak, whereas |sinc(t−t⋆)|≤ρ<1 uniformly there for large X. Retaining two sinc factors for integration leaves ρ^(m−2), sufficient since m≫u/b² with ratio tending to infinity. The rational prefactor including 1/(σ+it) is O(H).

Cauchy–Schwarz now bounds |(f*h)(r)| above by O(1+H)√E exp(−(σ−1/2)(L−3m)). Taking logs, m=o(u), log L=o(u), and log|F(σ+it⋆)|=u+o(u), giving the lower estimate. The upper estimate follows from |V(x)|≤x^σ exp(S) as in T1. This also localizes the lower estimate to a terminal band of log length 3m. In particular at this moving cutoff the remaining overlap must recover L/2−u(ξ−1+o(1)) up to an allowed o(L) error along some sequence. Determining the signed contribution beyond the cutoff is still open.

## T6. The tail of the actual ascending process

Set B(X)=E_X(M_P), the completed paired energy, and γ=2Θζ−1. The input log B/log X→γ is Foundations (12),(17) and §§9–10. Allow single primes at the current boundary by completing the pair with its next prime but ignoring that next choice until it enters. With consecutive pairs, this is the ordinary process at even counts. For X/2≤y<X define Q_X(y)=E_X(V_y). Then

    Q_X(y) = X^o(1) (B(X) + C_X(y)),   C_X(y)=∫_y^X (π(x)−π(y))² dx/x²

at exponent precision as specified below. Indeed, for large X, V_y(x)−M_P(x)=(π(x)−π(y))₊ exactly throughout the prefix, since no excluded prime can occur in any other selected product. In the augmented Hilbert space (constant coordinate 1 plus the summatory function), the triangle inequality gives

    Q ≤ 2B+2C,   Q ≥ B(X/2),   √Q ≥ √C−√B.

Consequently Q≥C/4 if C≥4B and otherwise B+C≤5B. Thus the precise interpretation of the comparison is

    (B+C) min(1/5,B(X/2)/(5B(X))) ≤ Q ≤ 2(B+C).

In particular the logarithms differ by o(log X) uniformly, even if y depends on the arithmetic. At C/B→∞ one has Q/C→1, and at C/B→0 one has Q/B→1. No estimate of cancellation between the two summands is required.

### T6a. Unconditional envelope on logarithmic shells

For fixed 0<a<1 take y=X−X^a. Then

    limsup log Q_X(y)/log X = max(γ,3a−2).

The upper bound uses C≤4(X^a+1)²X^a/X². For the matching lower bound take large N, and a fixed K such that [N,KN] contains ≫N/log N primes (Chebyshev). Divide into intervals of length at most N^a/4 using O_K(N^(1−a)) equal pieces. One contains ≫N^a/log N primes. Take X equal to its right endpoint plus N^a/4. All these primes lie above y and contribute together on the last N^a/4 of the integral, giving C≫N^(3a−2)/log² N. Rounding the prefix down to an even prime count changes the difference by at most one on the affected range, negligible in this lower estimate. To avoid any prime gap issue for this rounding, the last unmatched retained prime contributes a single step of squared norm at most 1, as it is above X/5 for large X by Bertrand's postulate. Alternatively the at-most-one changed choice has dilation norm O(1) for primes ≫X by Chebyshev bounds and |V(x)|≤x.

A self-contained lower Chebyshev bound here follows from 4^n/(2n+1)≤binom(2n,n)≤(2n)^π(2n), since the valuation at each prime is at most the number of its powers through 2n. This together with T5's upper bound suffices. No short-interval prime theorem is used.

### T6b. Recovery measured in the final overlap alone

For whole pairs put S_X(a) equal to the normalized overlap sum in (16) over the steps after the even cutoff just described. Then

    limsup S_X(a)/log X = (3a−2−γ)₊/2.

In particular the onset a⋆=(2+γ)/3=(1+2Θζ)/3 is read from the first positive envelope, with the convention 1 if none occurs. Ordinary RH is equivalent to a⋆=2/3. It suffices to find any positive normalized limsup at each of a sequence a↓2/3 from above. The endpoint window need not exhibit the full predicted magnitude in such a demonstration. The use of limsup allows the prime-rich intervals to depend on a.

## T7. A one-sided criterion from one deleted pair

Fix consecutive pairing throughout, M=M_P in this section. For each large x choose one complete pair p,q in (x/2,x] (see T7c). Let U be the summatory function after that pair is deleted. On [x,2x] one has U=M+2 exactly, since 5p,5q>2x. Define

    J(x)= x/4 ∫_x^{2x} (U(v)²−M(v)²) dv/v² − 1/2
        = ∫_1^2 M(xw) dw/w².

The lower-order term subtracts the cost of two unit steps. The value is independent of the eligible pair. For small x define J by the second formula. It has |J(x)|≤x log 2. Fix any δ in (0,1). If Θζ>1/2 then for either sign

    lim_{X→∞} sup_{X^(1−δ)≤x≤X^(1+δ)} log(1+(±J(x))₊)/log x = Θζ.

Thus for either chosen sign, an upper exponent ≤1/2 along even an arbitrarily sparse sequence of these shells suffices for RH. Conversely RH gives the bound by Foundations (13) and the ordinary summatory estimate in §10. This test uses just one signed inequality, without control on the other sign.

### T7a. Mellin transform and nonvanishing

For Re s>1 write P(s)=∏(1−p^(−s)−q^(−s)), over all pairs. Then

    G(s)=∫₁^∞ J(x)x^(−s−1) dx
        = P(s)/s · ∫₁² w^(s−2) dw − entire correction.

The correction is the integral over x in [1/2,1]. The window multiplier (2^(s−1)−1)/(s−1) cannot vanish for Re s<1. In Re s>1/2 one has P(s)=H(s)/ζ(s) with H analytic and nonzero. Indeed the two missing primes give reciprocal Euler factors and each other quotient differs from one by −(pq)^(−s)/((1−p^(−s))(1−q^(−s))). These differences are locally absolutely summable by comparing to sums of p^(−2 Re s). Each numerator is nonzero by 1/√5+1/√7<1. Hence any off-line zero to the right gives a pole, and there are no real poles there (alternating eta series on the real interval (0,1), and the zeta pole gives a reciprocal zero). We use the classical zero-free line at 1, or directly the Euler-product inequality |ζ(σ)|³ |ζ(σ+it)|⁴ |ζ(σ+2it)|≥1 for σ>1 from 3+4 cos v+cos 2v≥0. A zero at 1+it, t≠0, contradicts this as σ↓1.

### T7b. Real and displaced moments

This strengthens the nearest-pole method communicated by ONE (notes at 26, 43 and 121 seconds). Let 1/2<β₀<Θζ. Take a real center A sufficiently large, fixed as X grows. One pole with real part above β₀ ensures that the distance D from A to the nearest pole is strictly below A−β₀, by squaring distances. A nearest pole exists by compactness inside the half-plane. It is nonreal. Moving the center to A+i times its imaginary part strictly decreases that distance. A small perturbation of this height gives a center A+it with unique nearest pole at distance R<D. Only finitely many poles can compete locally, and pairs have isolated ties on the vertical line since all poles lie to its left.

For k=floor((A−β₀)log X), the normalized moments

    I(t)=∫₁^∞ J(x)x^(−A−it−1) (log x)^k dx/k!

are Taylor coefficients of G(A+it−z). The principal part of the nearest pole gives |I(t)| asymptotic to a positive constant times k^(m−1)R^(−k) for order m. Subtract that principal part and use Cauchy's bound on a slightly larger circle. Meanwhile I(0)=O(D₁^(−k)) for R<D₁<D. The triangle inequality gives for each sign the integral with (±J)₊ replacing J at height zero at least (|I(t)|−|I(0)|)/2.

Outside the shell the integral of the absolute majorant is at most log 2 times (A−1)^(−k−1) times the outside probability for a gamma variable of shape k+1 and rate A−1 in log x. Its mean divided by log X tends to (A−β₀)/(A−1). For A large this probability is ≤2 exp(−c_δ k), by exponential Markov (relative tail exponents h−1−log h for factors h on either side of 1). Taking A large initially makes this o((A−β₀)^(−k)) because log((A−β₀)/(A−1))→0. Inside, a bound (±J(x))₊≤x^β₀ would give at most (A−β₀)^(−k−1), a contradiction. Let β₀ increase to Θζ. The matching upper bound follows from |J(x)|≤sup_{v≤2x}|M(v)| and Foundations (13), §10, or the trivial estimate when Θζ=1.

### T7c. Removing the prime-distribution input from pair selection

For clarity the interval (x/2,x] above already contains many primes by an elementary binomial estimate. Put θ(t)=∑_{p≤t}log p. The dyadic argument of T5 with integer rounding gives θ(t)≤(2 log 2)t+O(log² t) by iterating θ(t)−θ(t/2)≤t log 2+O(log t). In binom(2n,n) primes in (2n/3,n] contribute zero for n large, and all prime powers beyond first powers contribute O(√n log² n) to its logarithm. Hence θ(2n)−θ(n)≥2n log 2−θ(2n/3)−o(n)≫n. Take n=floor(x/2). Consecutive pairing then ensures a whole pair. This argument keeps the original annulus and measurement interval.

## T8. Compact positive isolation of an off-line pair

The preceding shell can be replaced by a fixed multiplicative interval. This also gives a distinction between a rightmost zero and an unattained supremum. Write j(v)=J(exp v) for v≥0, zero otherwise. For 1/2<β₀<Θζ there are constants W,c>0 such that for all sufficiently large X and each sign,

    max_{X≤x≤exp(W)X} (±J(x)) ≥ c X^β₀.

If Θζ is attained to the right of 1/2, one can take β₀=Θζ here with W fixed. If Θζ is not attained and exceeds 1/2, **every** W>0 works for each β₀<Θζ. Thus a one-sided square-root upper bound on arbitrarily sparse multiplicative intervals with widths tending to infinity suffices. For the absolute value every W>0 works even when the edge is attained. Below we give the needed density and analytic estimates, so no zero-density theorem is required as an input.

### T8a. Why the cancelling shifts have summable lengths

For fixed b>1/2 there is κ>0 with the number of zeros β≥b, T≤|γ|≤2T counted with multiplicity O_b(T^(1−κ)). Here are details for b<1. Fix 1/2<c<b. On c≤σ≤2, T/2≤t≤3T take N=floor(T^(1+η)), Y=floor(T^η) with η small and positive. Then

    ζ(s)=∑_{n≤N} n^(−s) + O(T^(−c/2)).

Indeed Euler summation gives the integral N^(1−s)/(s−1), of size O(T^(−c+η(1−c))), and endpoint terms O_j(N^(−c)(T/N)^j) starting at j=0. After k integrations the bounded periodic Bernoulli remainder is O_k(T^k N^(1−c−k)). Take k large after η. These estimates follow by integrating the fractional-part remainder against its successive bounded periodic primitives, subtracting each primitive's mean at each step.

Multiply by ∑_{d≤Y} μ(d)d^(−s) and subtract 1. The error is O(Y T^(−c/2)), and the polynomial has coefficients zero through Y by divisor inversion and bounded by τ(n)≪_ε n^ε afterwards through NY (bound k+1 by p^(kε) for sufficiently large p, absorbing finite small prime constants). Hence uniformly in σ the integral of the squared modulus over those t is bounded by a constant times

    T Y² T^(−c) + T Y^(1−2c+2ε) + (NY)^(2−2c+2ε) log(2NY).

For the last term use 1/log(n/m)≤n/(n−m) for m<n and split at m=n/2, summing the near harmonic series and bounding the far part by a power sum. Choose η,ε small enough to save a fixed power of T in every term.

Each zero in the target box gives value −1 of this mollified difference and hence a fixed positive integral over its disk of small fixed radius by the analytic mean-value inequality. Overlap is O(log T). Indeed on disks about 2+it of radius 1.98 the function ζ is polynomially bounded by the fractional-part formula and bounded below at the center by 1/ζ(2) using the reciprocal series. Jensen bounds the count within radius 1.9 by O(log T). Small disks about zeros with β≥b meeting one point are covered by such a disk with center at the height of that point. Integrating in σ and absorbing log T yields the claimed κ, including multiplicities. In particular

    ∑_{β≥b, |γ|>T} 1/|γ| ≪_b T^(−κ).

### T8b. A vertical line and an integrable contour

Choose a<b with a>1/2 and b<β₀ (for the attained endpoint take b<Θζ). There is a line σ₀ in (a,b) on which 1/ζ is bounded by exp(O(log²(2+|t|))). The same bound holds on a sequence of horizontal segments from σ₀ to 2 at heights tending to ±∞. To justify it, avoid intervals of radius (2+|γ|)^(−3) around real parts of all sufficiently high zeros with β≥(a+1/2)/2. The total length is arbitrarily small by the local count above. Avoid the finitely many lower real parts too. For horizontal segments choose heights in [n,n+1] at distance ≥n^(−3) from nearby zero ordinates, again by the count.

Here is the local minimum estimate. On the disk about 2+it choose radius between 1.75 and 1.85 avoiding boundary zeros. Divide ζ by the disk Blaschke factors of its interior zeros. The quotient is zero-free, bounded above by T^C by the boundary bound, and bounded below at the center by 1/ζ(2), with T=2+|t| large. Harnack applied to C log T minus the log modulus bounds the reciprocal quotient by T^C' on radius 1.55. Each removed factor there is at least a constant times the distance to its zero. With O(log T) factors and polynomial avoidance this gives the displayed estimate. H(s) from T7a is bounded on σ≥σ₀, and the entire correction in G is bounded throughout the strip, so G satisfies the same estimate.

Smooth with the probability law of a sum of independent uniforms on [0,h/n²] for n≥1, where h>0 can be arbitrarily small. Its transform L_h(s)=E exp(sV) decays as O_h(exp(−c_h√|t|)) throughout the strip. Each factor costs at most exp(2h/n²) times min(1,2n²/(h|t|)), and ≫√(h|t|) initial factors give geometric decay. No factor vanishes at positive real part and the product converges there to a nonzero value at each fixed point, by summability of the lengths.

### T8c. Positive annihilators

For a zero λ=β+iγ with β>σ₀, γ>0, let l=π/γ. The probability law with masses proportional to 1 and exp(−βl) at 0 and l has transform

    (1+exp((s−β)l))/(1+exp(−βl)).

It cancels both λ and its conjugate. Use one copy per multiplicity for every unwanted pair in this half-strip. By T8a (applied at σ₀) lengths are summable. The transform of their independent sum times L_h, denoted K, is entire, bounded on the strip, and retains the stated decay. At a retained pole the product is nonzero if no individual factor vanishes, since deviations from one are summable there. To isolate a given real part β choose its **lowest** positive ordinate. Higher ordinates on that real part cannot kill it and other real parts cannot kill it either.

For the resulting positive law ν supported on [0,D], Fourier inversion followed by a shift from 2 to σ₀ gives

    ∫ j(v+w) dν(w) =
      ∑ retained Res [G(s)K(s) exp(sv)] + O(exp(σ₀v)).

The transform sign follows from translating j forward. Initial inversion is legitimate since the smoothed weighted function is continuous and integrable with integrable transform. T8b removes the horizontal sides and bounds the shifted integral. Only finitely many poles are retained in each application.

Retain just the lowest conjugate pair on a real part β>β₀, or β=Θζ when attained. The leading term is exp(βv)v^(m−1) times a nonzero real sinusoid of frequency γ for pole order m, with lower polynomial orders negligible. Vary v over one full period starting at log X. Both signs occur at the asserted scale, and positivity transfers each to a point of the original interval with W=D+2π/γ.

When the edge is unattained, choose a high cutoff T so the total shift length above T is below W/3, 2π/T<W/3, and choose h with smoothing support below W/3. Leave all low pairs untouched. Select β>β₀ above every low real part and keep its lowest pair, cancelling all other high pairs. The finite low terms have smaller exponent and cannot affect the conclusion. This establishes the arbitrary-width statement in that case.

### T8d. Absolute oscillation on shrinking intervals

There is also a quantitative two-sided version. For 1/2<β₀<Θζ, choose σ₀<β₀ as above and let κ∈(0,1) be any T8a saving for σ₀. For every 0<α<κ/(1−κ), all large X satisfy

    max_{X≤x≤X exp((log X)^(−α))} |J(x)| ≥ X^β₀.

This is an absolute-value conclusion because the low-frequency filter now has complex coefficients. Put L=log X, w=L^(−α), T=Cw^(−1/κ) with C sufficiently large. Select a fixed pole ρ of real part β>β₀. Keep the positive high-frequency shifts for ordinates >T, having support ≤w/3. Take h=w/10 in the uniform smoothing. For each individual unwanted pole λ with |Im λ|≤T, including the conjugate of ρ and counting multiplicities, use the signed complex transform

    (exp(ls)−exp(lλ))/3,    l=w/(10T).

The corresponding measure has variation ≤1 eventually. There are n=O(T^(1−κ)) such factors, so total support is ≤w. At ρ each factor has modulus ≥c_ρ l, since l|λ−ρ|=O(w), and the fixed pole is isolated. The positive tail and smoothing have values tending to one at ρ. Thus |K(ρ)|≥exp(−O(n log L))=exp(−o(L)). For each fixed j≥1, K^(j)(ρ)/K(ρ)=O_j((1+n)^j)=o(L^j) by product differentiation, since each individual relative derivative is bounded uniformly.

In T8c the integral on σ₀ now costs at most exp(σ₀L+O(log² L)). Indeed the strip bound integrates exp(C log²(2+|t|)−c√(w|t|)), by substituting w|t| and separating the logarithms. The single residue at ρ has modulus asymptotic to a positive constant times exp(βL)L^(m−1)|K(ρ)| because of the relative derivative bounds. This forces the asserted maximum by variation ≤1, including in the attained-edge case for every β₀ strictly below it.

### T8e. An explicit admissible width

For a density threshold b in (1/2,1), T8a in fact allows any κ<(2b−1)². Use N=T^(1+δ) rounded down with δ arbitrarily small, and Y=T^(2c−1) rounded down. The Euler approximation error before multiplying is O(T^(−c+δ(1−c))) with k chosen sufficiently large, and the multiplier costs O_c(Y^(1−c)). The resulting pointwise saving in the difference is c−(2c−1)(1−c)−δ(1−c). Twice this exceeds (2c−1)² for small δ. In the polynomial mean-square bound the diagonal saving approaches (2c−1)², and the off-diagonal saving approaches 1−2c(2−2c)=(2c−1)². Take ε,δ sufficiently small and c sufficiently near b. This elementary exponent is used only for the stated width, with no optimality claim.

In particular if Θζ=1 then any fixed inverse power of log X is admissible for the absolute test by first increasing the target β₀ towards 1. For general Θζ>1/2, the log-width exponent can be any α with α/(1+α)<(2Θζ−1)², again increasing the intermediate target as needed.

## T9. Uniformity and size of the exceptional set

The compact filter gives mass, as well as a maximum. Fix Θζ>1/2 and 1/2<β₀<Θζ. There exists a **single** W such that for all pairings P (even chosen afresh for each X), either sign separately occupies measure X^(1−o(1)) in

    {x∈[X,exp(W)X] : ±J_P(x)≥x^β₀}.

The same holds for M_P in place of J_P. For arbitrary pairing define J_P by its integral formula. If a whole pair is unavailable in the annulus, deleting just one prime choice p in (x/2,x] while retaining its partner changes M_P to M_P+1 on [x,2x]. The analogous energy readout is x/2 times the difference minus 1/4. For M_P directly the transform just omits the window multiplier and correction of T7a.

Indeed on each fixed closed strip to the right of 1/2, H and its reciprocal are uniformly bounded in P by T7a's absolutely convergent comparison and the uniform local gap. All fixed derivatives are uniformly bounded on interior compact sets. Thus the leading residue in T8c is bounded away from zero in modulus and all subordinate constants can be uniform. For the attained edge keep its lowest pair. In the unattained case fix W>0, separate the finite low set as in T8c and take a real part β arbitrarily near Θζ, above that set. In either case the smoothed positive test for each sign reaches ≫_β X^β, with constants allowed to depend on the chosen pole. Its law has density ≤1/h from just the first uniform. It follows by changing variables that the integral of the positive part of the chosen sign over the entire interval is ≫_β X^(1+β). Removing values ≤x^β₀ costs O(X^(1+β₀)). The supremum is ≤X^(Θζ+o(1)) uniformly by Foundations (13) and §10. Let β tend to Θζ after taking logarithmic lower limits. The same estimate counts integer sites for M_P, constant on each unit interval (use a slightly higher intermediate threshold to absorb rounding).

Consequently one can allow up to X^(1−ε) exceptional sites for any fixed ε>0 in a one-sided square-root estimate for M_P on arbitrarily sparse expanding log intervals. The pairing must be common within each tested interval. A measured exponent for one side strictly below Θζ also contradicts this conclusion whenever Θζ>1/2. The unresolved step is still such an arithmetic upper estimate.

## T10. Varying the pairing within each interval

The common pairing condition in T9 can be relaxed. Let X be the shell base. The list of paired products pq≤X^δ is fixed within a shell for a fixed δ>0. The other partners can be freely reassigned at each site, and either side can leave individual primes unpaired (a single choice factor 1−p^(−s)). Require that no extra small product is created. Then T9 still holds with these sitewise choices. In particular the common small list may be empty.

To see this, cancel the common pair factors and use as reference the remaining primes taken singly. The quotient factor when p,q are paired is

    1−(pq)^(−s)/((1−p^(−s))(1−q^(−s))).

For each adaptive choice the difference from the reference has Dirichlet coefficients supported on d>X^δ. Their absolute half-weight sum through 2 exp(W)X is at most a fixed power of log X. Indeed only primes through that cutoff can contribute and the product bound follows from 1/√(pq)≤(1/p+1/q)/2, uniformly bounded reciprocal denominators, and the elementary reciprocal prime sum. The reference summatory function obeys the same uniform upper exponent as T9, since unpaired factors simply omit corresponding correction factors of H. For Θζ>1/2 the difference through that cutoff is therefore

    ≪ X^(Θζ−δ(Θζ−1/2)+o(1))

for δ≤1 (larger δ makes no difference eventually). This applies to J too by integration, even if the partner decisions change at every integration site. T9 applies to the reference directly by the same nonvanishing Euler factors. Take its exceedance exponent sufficiently near Θζ to absorb the difference.

### T10a. A slowly increasing exclusion threshold with all sites tested

Let B(x)→∞ arbitrarily slowly. Ordinary RH is equivalent to the following absolute estimate. For every sufficiently large integer x, there exists a pairing P_x with every product pq>B(x), such that |M_{P_x}(x)|≤x^(1/2+o(1)). Complete pairings satisfying the exclusion exist by repeatedly matching the least unused prime to a sufficiently large unused one. Conversely if RH holds every choice satisfies the estimate by (13).

For the hard implication fix σ>1/2 and let U be the summatory function on single choices for primes ≥5. In the preceding quotient the absolute σ-weight of all nonconstant terms is bounded by

    exp(C_σ ∑_{pq>B(x)} (pq)^(−σ))−1 = o(1),

where the sum is over selected pairs. Indeed for 1/2<τ<σ, it is ≤B(x)^(τ−σ) ∑_{p≥5}p^(−2τ)/2 before multiplication by C_σ. Thus for large x,

    |U(x)|/x^σ ≤ 1 + (1/2) max_{n<x}|U(n)|/n^σ,

by convolution and the integer cutoff. Induction bounds U(x) by O_σ(x^σ). Multiplication by the two missing Euler factors gives the ordinary Mertens estimate for each σ. Partial summation continues 1/ζ to Re s>1/2 and reflection gives RH. The same argument works with two independently selected pairings at each integer, one giving the upper bound and another giving the lower bound. There is no requirement that a single choice meet both bounds.

## T11. The largest ascending prefix has an explicit limiting profile

Write M=M_P for the completed consecutive pairing from 5. Define

    B(t)=∫₁^t M(v) dv/v²  for t≥1,   B(t)=0 below 1,
    C(T)=T^(−1) ∫₁^T B(t)² dt,   T≥1.

The full ascending maximum has a finite positive leading constant:

    max_y E_X(V_y) ∼ (X/log² X) max_{T≥1} C(T).

Here a single remaining prime at the boundary may be included or omitted. In fact uniformly for 1≤y≤X, including the single choice through y,

    (log² X/X) E_X(V_y) = C(X/y)+o(1).

Thus every maximizing stage lies at y comparable with X and its ratio X/y approaches the compact set of maximizing T. This identifies a much larger intermediate scale than any of the moving prefixes in T5. It also gives an unconditional profile for the first-order cancellation to be recovered after a peak.

### T11a. Analytic estimates used in the renewal calculation

For every fixed D>0 we use M(x)=O_D(x/log^D x) and π(x)=∫₂^x dt/log t + O_D(x/log^D x). Here is a derivation to specify the dependencies. In |σ−1|≤1/log t for large t, Euler summation through t² gives ζ=O(log t), ζ'=O(log² t) by absolute summation and differentiating the fractional-part remainder. The integral tail term N^(1−s)/(s−1) and its derivative are O(log t/t). At 1+d+it, d=log^(−12)t, T7a's Euler inequality gives |ζ|≫d^(3/4) log^(−1/4)t. On the horizontal interval from 1−d to 1+d the variation is O(d log² t), smaller than that lower bound. Further right absolute inversion costs at most O(1/d). Thus on a strip σ≥1−c/log^12(3+|t|), through σ=2, the reciprocal and logarithmic derivative have polylogarithmic bounds except for the simple pole of −ζ'/ζ at 1. Compact heights use T7a's zero-free line and isolation. For the logarithmic derivative one may also use absolute convergence to the right of 1+d, bounding ∑ log n/n^(1+d) by O(d^(−2)). Choose the strip inside σ>3/4, so the paired H factor stays bounded.

For completeness use Perron inversion on Re s=1+1/log x at a half-integer x with height Z=exp((log x)^(1/14)), integrating either P(s) or −ζ'/ζ against x^s/s. The truncation error is O(x log² x/Z) for coefficients bounded by log(2n), by the kernel error O((x/n)^σ min(1,1/(Z|log(x/n)|))) from integration by parts on the vertical tails and the bounded sine integral near zero. Split at x/2,2x and sum 1/|n−x| in the middle. Shifting to 1−c/log^12(3+Z) costs O(x polylog(Z)/Z) on horizontal sides and O(x exp(−c log x/log^12(3+Z)) polylog(Z)) on the left. The only residue is x for the logarithmic derivative. Prime powers beyond primes cost O(√x log² x). Partial summation and rounding finish both estimates. In particular B(∞)=P(1)=0 by dominated convergence, and B(t) decays faster than any fixed inverse log power.

### T11b. Positive renewal and the boundary term

Set H=log y, L=log x for this subsection and assume L^(3/4)≤H≤L. First take y at a completed pair boundary. Inverting all remaining pair factors converts M back to V_y. In log coordinates use the positive discrete measure μ=∑_{p>y} p^(−1) δ_{log p}. For a measure ν write exp_*ν=∑_{k≥0} ν^{*k}/k!, including the unit atom. Normalizing coefficients by their integer argument, the inverse tail product through log x equals exp_*(μ+R) where R is the sum of local log terms of degrees ≥2. It has mass O(1/y) by summing O((1/p+1/q)²) for the remaining pairs. All measures can be restricted to log arguments ≤L when evaluating at L since supports are nonnegative. The norm of exp_*μ is O(L/H) by T11a and partial summation. Thus removing R in the convolution with g(v)=exp(−v)M(exp v) for v≥0 and zero below costs O(L/(Hy)) since |g|≤1.

Replace μ on [0,L] by ν(du)=1_{H<u≤L} du/u. The cumulative discrepancy is O_D(H^(−D)) for every D by partial summation of T11a. The exact difference of convolution exponentials is

    exp_*μ−exp_*ν = (μ−ν)*∫₀¹ exp_*(tμ+(1−t)ν) dt.

The averaged measure has mass O(L/H). Translates of g on this range have variation O(1+L) from the jumps ≤1/n and the derivative between jumps. Integration by parts therefore bounds the replacement error by O_D((L/H)(1+L)H^(−D)). This is O(H^(−2)) with ample room.

Below L the continuous exponential is a unit atom plus a density a on u>H. Multiplying by u and distributing u over the convolution arguments yields

    u a(u)=1+∫_H^{u−H} a(v) dv,

where an empty interval contributes zero. Thus a(H+)=1/H, 0≤a≤1/H by induction on successive H intervals, and |a'|≤2/H² almost everywhere above H by differentiation, with continuity there. Consequently

    V_y(x)/x = g(L)+∫₀^{L−H} a(L−v)g(v) dv + O(H^(−2))
             = B(x/y)/H + O(H^(−2)).

Indeed replacing a(L−v) by a(L) costs ≤2∫v|g(v)|dv/H², finite by T11a. Replacing a(L) by 1/H then costs ≤2(L−H)|B(x/y)|/H², again bounded as asserted. The boundary case H=L uses B(1)=0. For arbitrary y the only straddling pair (p,q) contributes an inverse correction (1−p^(−s))/(1−p^(−s)−q^(−s)) to remove q alone. Its normalized positive log is q^(−1) at log q plus higher terms of total mass O(1/(pq)+1/q²)=O(1/y), since p≥5 and q>y. Hence the same estimate holds.

### T11c. Uniformity at the two ends

If H<L^(3/4), absolute counting at σ=1−1/max(2,H) gives |V_y(x)|/x≪(2+H)^C exp(−L/max(2,H)) by ∑_{p≤y}1/p=O(log(2+H)). This and T11a for y>x cover both ends. In the middle changing 1/H to 1/L contributes O(1/(HL)) since (L−H)|B(x/y)| is bounded. Thus uniformly in y,

    V_y(x) = (x/log x)(B(x/y)+o(1)).

For x≤√X use |V_y(x)|≤x. For √X<x≤X scale x=Xv. The factor (log X/log x)² is bounded by four and tends to one for fixed v>0, giving the claimed uniform energy limit by boundedness of B. The integral of B(Xv/y)² over 0<v<1 is exactly C(X/y). Since B is continuous, tends to zero, and equals 1−1/t on [1,5], C has a positive maximum away from 1 and infinity. For whole-pair stages use the same smooth limit, since omitting one straddling prime choice changes the normalized summatory function by at most 1/p and p≫y for large y by T7c. In the small-y regime the absolute bound already covers either choice.

## T12. Unique maximum and certified constant

The profile maximum is unique. In outward decimal brackets,

    14.38554419942280220706 < T⋆ < 14.38554419942280220707,
    0.48699933082076661080 < C(T⋆) < 0.48699933082076661081.

Accordingly every maximizing stage has y/X→1/T⋆. No zeta zero data enter this constant. Only the first four selected primes enter the local formula at the maximum.

### T12a. A direct floor bound for the entire infinite tail

Putting f=f_P, h=f*1 (Dirichlet convolution with the all-ones function),

    B(t)=t^(−1) ∑_{n≤t} h(n) − t^(−1) ∑_{n≤t} f(n)(1−{t/n}).

The second term in modulus is at most 1/3+2/t since allowed n are coprime to six. The series for h is the 2,3-smooth indicator convolved with the paired quotient H excluding the two small factors. At weight one the absolute mass of the nonconstant terms of this latter quotient is at most

    exp(∑ 1/((p−1)(q−1)))−1 ≤ exp(3/32)−1 < 1/10.

Indeed use half the sum of reciprocal squares over even integers ≥4 and integral comparison. The 2,3-smooth count is at most (1+log₂ t)², or trivially t for its convolution against the nonconstant terms. Consequently |B(t)|≤1/3+2/t+1/10+(1+log₂ t)²/t<0.56 for t≥1024, by monotonicity there.

### T12b. Finite and native verification

On [n,n+1], B(t)=a−m/t with m=M(n), a=B(n)+m/n. The 100-trit samcalc calculation profile.py uses exact rational endpoint recurrence B(n+1)=B(n)+m/(n(n+1)). For every integer 15 through 1024 it found |B(n)|<0.69. Monotonicity between consecutive integers extends this to the continuum through 1024. The file C.tsv lists n, M(n), B(n) and lower and upper integer bounds for 10^20 C(n).

The derivative of C has the sign of D(T)=T B(T)²−∫₁^T B². This D is increasing up to 5, constant through 7 and strictly decreasing through 15 since B stays positive and M is negative after 7. For an interval [l,r] of constant m the integral equals

    (r−l)a² + m²(1/l−1/r) − 2am log(r/l).

With breakpoints 1,5,7,11,13,T near T⋆ the five m values are 1,0,−1,−2,−3. Duck THREE_ROOT0 and THREE_ROOT1 each returned COMPLETED, EXACT_LOG_EXPRESSION, exact_zero false. This representation alone did not specify the signs. THREE_SIGN0 and THREE_SIGN1 then returned COMPLETED, CERTIFIED_LOG_EVALUATION at 256 bits, strictly positive at the displayed lower endpoint and strictly negative at the upper. All four were ordinary tasks, without control_outcome. Thus D has a unique interior root through 15, giving the maximum there. At that root C=B². Independent 80-step ternary-ball guided bisection on [14,15] gives the reported C bracket via the rational B formula (profile.log). The integer scan detected one positive-to-negative endpoint sign transition through the tested intervals. Beyond 15 every new value of B² is below 0.69², strictly less than C(T⋆), by the finite and infinite estimates. Averaging cannot attain the same maximum again.

## T13. The same peak for every matching

The constant and limiting location in T12 hold uniformly over all pairings, including a fresh matching for each cutoff. Here a prefix means restricting the available choices to primes through y, with a pair crossing y restricted to its lower prime. The result also permits unpaired primes.

In T11a the bounds on H from T7a are uniform. In T11b all straddling pairs together contribute higher terms bounded by a constant times ∑_{p≤y<q}1/(pq)≪(1+log y)/y, still negligible. The missing primes paired together have total higher mass O(1/y) as before. Thus the profile comparison is uniform, with B and C computed for any completion of the prefix. T12a is already uniform. For t≥128 improve its smooth count by writing z=log₂ t and using log₂3>3/2. Summation over powers of two gives at most 1+5z/3+z²/3 smooth terms by bounding the sum of z−j for 0≤j≤z by z+z²/2. At z=7,

    1/3+2/t+1/10+(1+5z/3+z²/3)/t < 0.69,

and the bound decreases subsequently. On [15,128] a lower envelope for B is w(1,t)−∑w(p,t), w(n,t)=(1/n−1/t)₊, p≥5. The upper envelope adds every w(pq,t) with p<q. No triple is possible there. Both are monotone on each unit interval separately. The exact rational scan universal.py finds minimum lower envelope positive at 128 and maximum upper envelope 690/1001 at 15. Below 15 the profile is identical for all pairings since 5·7=35. Consequently beyond 15 even the squared envelope is strictly below the peak, with a uniform gap in C by averaging from 15. This proves uniform convergence of maximizing ratios to T⋆.

## T14. An exact mixed energy contrast at the universal peak

Take y=X/T⋆ or any y with 2X/35<y<X/2, y≥13. Use two paired histories A and B differing only by the change (5,7),(11,13) to (5,11),(7,13), with the rest paired identically. Truncate both to y. Let U_A,U_B be the prefix sums and M_A,M_B their completed versions. Then

    U_A(v)−U_B(v)=M_A(v)−M_B(v)  (v≤2X).

Indeed the difference has mixed dilation factors (D₅−D₁₃)(D₁₁−D₇) by Foundations (22). Each reads the unchanged history only through 2X/35<y. No large-prime remainder appears.

Take a fresh pair of primes p,q in (X/2,X], available by T7c, and adjoin it to each truncated history. These are unused primes, so the new pair may be chosen freely. On the entire band [X,2X] the resulting U_A⁺,U_B⁺ equal U_A−2,U_B−2, since the next possible cofactor is 5. For band energy N(U)=∫_X^{2X} U(v)² dv/v² define

    R(X)=−X/4 [N(U_A⁺)−N(U_A)−N(U_B⁺)+N(U_B)].
    R(X)=∫₁² (M_A(Xw)−M_B(Xw)) dw/w².

The one-prime version uses −X/2 and gives the identical R. Only four real quadratic readouts are required for either version. Each of these four band energies at y=X/T⋆ has the same leading term X/log² X times ∫₁² B(T⋆·w)² dw, using T11c and 2T⋆<35. The constant is positive by continuity at T⋆. Thus the contrast removes a common term of order X/log² X exactly at the level of the arithmetic, without fitting a profile.

### T14a. No lost off-line poles

For a fixed common tail the transform in T7a for R has P replaced by

    (5^(−s)−13^(−s))(11^(−s)−7^(−s)) P_tail(s).

P_tail uses all primes from 17 onward with the tail matching. Neither difference vanishes in Re s>0. The quotient P_tail ζ is analytic and nonzero in Re s>1/2 by the previous comparison with finitely many more missing prime factors. At any fixed pole the added factors are uniformly bounded away from zero over matchings. Thus T8 and T9 apply to R with exactly the same exponents, signs and interval conclusions, including uniformity within a shell under a common completion. The mixed energy difference before multiplication by −X/4 must therefore have both signs of size at least X^(β₀−1) up to constants on appropriate intervals whenever 1/2<β₀<Θζ.

Equivalently RH holds iff this raw contrast is at most X^(−1/2+o(1)) in absolute value for all sufficiently large X. One chosen sign bound suffices even on arbitrarily sparse intervals with increasing multiplicative width. For the forward estimate use (13) on each completed function. The construction needs no zero data. Taking y=X/14 gives the exact same contrast as the unknown optimal finite stage whenever the latter satisfies the displayed range. The outstanding arithmetic task is to control this mixed contrast directly.

## T15. One signed response at the peak

This route uses a single history rather than a partner comparison. Let T=T⋆, m(t)=M_P(t) for 1≤t≤T, independent of the matching. For y≥20 define

    A(y) = ∫₁^T m(t)V_y(yt) dt/t²,
    A₀(y)= ∫₁^T m(t) ∫_y^{yt} m(yt/r) dr/log r dt/t²,
    Z(y) = A(y)−A₀(y).

Use the consecutive matching for the prime prefix, ignoring any upper partner beyond y. The dilation readout A(y)/y is precisely ⟨V_y,D_y V_y⟩ through Ty. Thus it is measurable by the energy formula (15) with a single translated copy. For composite y this is a test of the dilation operator, without treating the composite as a new prime. If desired the translate can be evaluated directly by the integral. The continuous subtraction uses only the five known plateaus of m.

The signal A₀ is O(y/log² y), because its coefficient of y/log y is ∫₁^T m(t)B(t) dt/t = D(T)/2=0. Here D is T12b's derivative numerator. This cancellation is specific to the maximizing ratio. The claim is that for any 0<δ<1, if Θζ>1/2, then each sign satisfies

    lim_{X→∞} sup_{X^(1−δ)≤y≤X^(1+δ)} log(1+(±Z(y))₊)/log y = Θζ.

Under RH both signs are O_ε(y^(1/2+ε)). These statements also hold on integer y. In particular one side on arbitrarily sparse relative log shells suffices for RH.

### T15a. Exact tail and analytic continuation

Uniformly for 1≤t≤T,

    V_y(yt)=M_P(yt)+∑_{y<p≤yt} m(yt/p).

Only one prime above y can enter a term, and its possible cofactors are ≤T. Consecutive pairing ensures such primes have no partners ≤13. For a general matching at most four exceptions contribute O(1), which may be treated separately in the transform. Write dE(r)=dπ(r)−1_{r≥2}dr/log r. The Mellin transform of Z over y≥20, initially Re s>1, is

    W(s) P(s)/s + K(s) [log ζ(s)+log(s−1)+H₀(s)] + H₁(s),
    W(s)=∫₁^T m(t)t^(s−2)dt,
    K(s)=∫₁^T m(t)∫₁^t m(t/v)v^(s−1)dv dt/t².

Here H₀ is holomorphic in Re s>1/2 and H₁ entire for consecutive pairing. Indeed change r=yv in the Mellin pairing with dE (equivalently, at fixed r change y=r/v). Extending the lower cutoff in y only produces compactly supported corrections. Prime powers of order ≥2 contribute an absolutely convergent sum on this half-plane. The derivative of ∫₂^∞ r^(−s) dr/log r is −2^(1−s)/(s−1), so subtracting the integral adds log(s−1) up to an entire function. The logarithms are taken together as the continuation of log((s−1)ζ(s)) from real s>1. K(1)=0 but K is not identically zero. Its Mellin density at v=1 equals ∫₁^T m² dt/t²>0 and is continuous there by dominated convergence. Uniqueness follows for example by polynomial approximation on [1,T].

### T15b. A zero of a multiplier cannot erase this test

At each off-line zero ρ in Re s>1/2 the first term has at worst a pole. The second has a logarithmic branch of the form m_ρ K(s) log(s−ρ) plus analytic terms, where m_ρ is the multiplicity. Even a zero of K at ρ merely multiplies the logarithm by a finite-order vanishing factor. No meromorphic term can cancel the resulting nonzero monodromy. Thus all such zeros are detectable without a nonvanishing assertion about W.

For the large-center argument of T7b use the nearest singularity distance in place of pole distance. After displacement the unique nearest singularity at z₀ in Taylor coordinates has radius R=|z₀|. Subtract its principal part and retain the analytic coefficient times log(1−z/z₀). The remaining analytic term extends past that circle by factoring the one zero out of (s−1)ζ(s) in a slightly larger disk. If the principal part is nonempty it dominates. Otherwise the order h of the coefficient zero gives Taylor coefficient modulus asymptotic to c R^(−k) k^(−h−1), c>0. Indeed for k>h the coefficient of (1−z)^h log(1−z) is (−1)^(h+1)h!/[k(k−1)⋯(k−h)]. Factoring out (1−z/z₀)^h leaves an analytic nonvanishing multiplier, whose exponentially decaying rescaled coefficients give this asymptotic by convolution. Consequently the same comparison with the real center and the same gamma tails force both signs. A change in y of at most one changes Z by O(1). The summatory arguments move by bounded amounts, only boundedly many prime choices change at the boundary, each with bounded cofactor count, and the continuous integral has the same bound by its five plateaus.

For the upper estimate the M term uses Foundations (13), §10. The prime error is O_ε(y^(Θζ+ε)) since only a fixed number of intervals enter. To see this when Θζ<1, use the disk factorization of T8b on σ≥Θζ+ε/2 at high t. The zero-free quotient logarithm has derivative O(log t) on the inner disk by the positive harmonic bound there and the analytic derivative estimate on a slightly larger inner disk. Each removed Blaschke factor has logarithmic derivative O_ε(1) away from zeros by the horizontal gap. Thus −ζ'/ζ is O_ε(log t). Shift the Perron integral of T11a to that line at height x², retaining the residue x. Removing powers and partial summation give the asserted bound. At Θζ=1 use the trivial bound. Hence the precise outstanding arithmetic inequality is a one-sided bound on this centered response. The transform calculation establishes detection, without assuming the sought inequality.

## T16. Two peak energies suffice by a contracting delay equation

Use A,B from T14 with consecutive common tail. In this section write D=M_A−M_B and b=B(T⋆) for the T11 integral at its maximizing ratio. Put T=T⋆, abbreviate the two prefixes at y=X/T by U_{A,y},U_{B,y}, and form the raw difference

    G(X)= E_X(U_{A,X/T})−E_X(U_{B,X/T}).

No continuous prime model, additional pulse or derivative is needed for this observable. For any fixed 0<λ<1,

    lim_{X→∞} max_{X^λ≤v≤X} log(1+|G(v)|)/log v = Θζ.

The inputs from classical zeta theory for the equality case at 1/2 are identified below. In particular a critical upper bound for this one raw difference on any unbounded sequence of such shells implies RH. Both energies have the common leading coefficient T12. The result resolves how much of their difference can be lost by averaging, even if Θζ=1.

### T16a. Exact delay

Put F(x)=∫₁^x D(v)dv/v². Through X the prefix difference equals D exactly by T14. Define h(x)=U_{A,x/T}(x)+U_{B,x/T}(x). For all sufficiently large x the Stieltjes measure identity is

    dG(x)=h(x)dF(x)−2∑_p δ_{Tp}(dx) ∫_p^{Tp} m(v/p)dF(v),

where m is T15's five-plateau function. Between boundary primes only the upper limit moves, giving the continuous term. When x crosses Tp each prefix acquires the same subtraction m(v/p) through Tp. All possible cofactors are ≤T and independent of pairing there. Expanding the squares cancels the quadratic cost exactly. By T11c, h(x)∼2bx/log x>0. Its variation on [r,2r] is O(r). Each completed sum has bounded jumps at integers, and its missing-prime sum at x is a fixed combination of the counting functions π(x/n) and π(x/T) by T15a. Thus 1/h has variation O(log² r/r). All Stieltjes integrals use right-continuous values at atoms, and dividing the identity by h uses the same version on both terms.

### T16b. A norm in which the delay contracts

For 0≤α≤1/2 and a fixed small η>0, measure the size of F on an interval by taking the supremum over subintervals (r,s] with s/r≤T of

    |F(s)−F(r)| / Wα(r,s),   Wα(r,s)=∫_r^s v^(−α)dv/v + η r^(−α).

Classify each subinterval by its **right endpoint** s. Suppose the earlier norm for right endpoints from r/T through s is bounded by N. Then at Tp in (r,s] the delayed integral is at most

    N (Tp)^(−α) [Iα+η Jα],
    Iα=∫₁^T |m(t)|(T/t)^α dt/t,
    Jα=∑ |m_i|(T/t_i)^α,

where t_i are the left endpoints 1,5,7,11,13 and m_i their constant values. This follows by splitting at the five intervals, whose right endpoints all lie in [r/T,s]. The prime sum of 2(Tp)^(−α)/h(Tp) over this range is

    (1/(Tb))∫_r^s v^(−α)dv/v + o(r^(−α))

uniformly for s/r≤T, by partial summation of T11a, including very short intervals by an additive error. Therefore the normalized delay costs at most qN with some q<1 for all large r. Indeed

    Iα/(Tb) ≤ I_{1/2}/(Tb)
      = 2 [1−1/√5+1/√7−1/√11+2(1/√11−1/√13)
           +3(1/√13−1/√T)] /(√T b) < 0.6

by T12. Choose η sufficiently small first and then r large, so for instance q=0.8 works uniformly. The term η handles the prime atoms without a pointwise short-interval prime estimate.

If |G(v)|≤v^d throughout (and at the left endpoint of) the measurement interval, integrating dG/h over (r,s] costs O_T(r^(d−1)log² r), by integration by parts and the variation bound. This estimate also follows from summation by parts with the right-end convention and left limits of G. After division by Wα this is O_η(1) whenever α<1−d.

### T16c. Forgetting the left boundary on sparse shells

The upper exponent is immediate from the exact difference D, |U|≤x, and the completed-sum bound of T9. Suppose along an unbounded sequence G obeys the preceding upper bound on [X^λ,X] with d<Θζ. Initially take Θζ>1/2. Set α=1−Θζ+ε<min(1/2,1−d), ε>0 small. Divide the shell into blocks of ratio T. Let N_j be the norm for right endpoints in block j, whose left endpoints in the supremum may extend one block back. Apart from the first two blocks, T16b gives

    N_j ≤ C + q max(N_j,N_{j−1},N_{j−2}).

Indeed r≥s/T and every delayed endpoint is ≥r/T. Thus N_j≤C/(1−q)+q max(N_{j−1},N_{j−2}). Throughout the initial blocks the bound |D(x)|≪_ε x^(Θζ+ε) gives N_j≪X^(2ε). After at least (1−λ)log X/(2 log T) blocks the initial contribution is at most O(X^(2ε) q^((1−λ)log X/(4 log T)−2)), bounded by choosing ε small. The final partial block obeys the same estimate. On a fixed interior relative log shell in this latter region,

    |R(x)|=x |F(2x)−F(x)| ≪ x^(1−α)=x^(Θζ−ε).

This contradicts T14a for any threshold between max(1/2,Θζ−ε) and Θζ. This argument includes Θζ=1. The implication from a sparse upper bound to RH is complete.

### T16d. The boundary case for the exact exponent

When Θζ=1/2 the same argument takes α=1/2 and d<1/2. The preceding bounded forcing estimate has a sharper form. On the measurement shell the normalized forcing is O(X^(−λ(1/2−d)/2)), a power saving. With the initial O(X^(2ε)) bound the same recursion therefore produces a power saving for N_j in the latter region. It suffices to find |R|≥x^(1/2−o(1)) somewhere on every fixed relative log shell.

For this last assertion use existence of at least one nontrivial zeta zero (classical, or from the nonconstant even completed xi function of order one by Hadamard factorization about 1/2, since a zero-free even entire function of order at most one must be constant, contrary to real-axis Stirling growth). Under Θζ=1/2 every such zero ρ is critical. The tail quotient from T14a is ζ(2s)^(−1/2) times a nonvanishing holomorphic factor locally about ρ. To check this, its logarithm apart from finitely many analytic factors equals −∑(pq)^(−s) plus locally absolutely convergent terms for Re s>1/3 near ρ. Replacing each (pq)^(−s) by (p^(−2s)+q^(−2s))/2 costs a locally convergent series. On consecutive pairs the difference is bounded by a constant on compact sets times ∫_p^q t^(−2σ−1)dt by integrating the derivative, and the intervals are disjoint. Higher powers in log ζ(2s) converge too. T7a gives ζ(2ρ) finite and nonzero. Hence the transform of R has a genuine pole at ρ. For any large fixed A, Taylor expansion about A+i Im ρ has this unique nearest singularity at distance A−1/2, since all other points on the circle lie strictly in the regular half-plane. The one-center modulus argument of T7b, with k=floor((A−1/2)log X), gives the required absolute lower bound. No real-center comparison is needed. This establishes the stated equality also at the boundary.

### T16e. Sampling

Both raw energies in G change by O(1) over an interval of X-length one. Indeed their continuous derivatives have modulus ≤1 and only boundedly many new primes arrive there, each with at most a bounded pulse and each acting on a fixed-ratio band. This gives the same equality for integer X. The proof also works for any fixed T sufficiently near T⋆ (in particular 14, using b=B(14) in the contraction formula). Thus the test can use rational energy values alone.

## T17. Comparing the two actual maxima

The deterministic cutoff can be eliminated entirely. Let

    P_i(X)=max_y E_X(U_{i,y}),    i=A,B,
    G_max(X)=P_A(X)−P_B(X),

over all ascending prime prefixes with singles allowed at the boundary. Then for 0<λ<1,

    lim_{X→∞} max_{X^λ≤v≤X} log(1+|G_max(v)|)/log v = Θζ.

The same result holds if only whole consecutive pairs are included in the ascending common tail. Both maxima have the identical leading constant T12. This is a statement about the difference of the independently optimized values.

### T17a. A common smooth center to every logarithmic order

Use a small fixed neighborhood of T=T⋆ inside (14,15), with variable ratio S=X/y. For z=1/log X define

    C_z(S) = (1/S) ∫₁^S [∫₁^t m(t/v)/(1+z log(v/S)) dv]² dt/t².

When z=0 the inner integral is t B(t), so this is C(S). In the fixed neighborhood C_z is real analytic jointly near (0,T), by splitting at the fixed plateaus and integrating analytic functions over intervals with analytic endpoints. At T the second derivative of C is D'(T)/T²<0 with D from T12b. The implicit function theorem yields a stationary ratio S(z)=T+O(z), with strictly negative second derivative of C_z throughout a sufficiently small neighborhood.

For both histories, uniformly in this neighborhood,

    (log² X/X) E_X(U_{i,X/S}) = C_z(S)+O_K(log^(−K) X)  for every K.

Indeed the band v<y contributes completed energy O_K(X/log^K X) by T11a, splitting at √X. Above y apply the exact missing-prime identity T15a and replace the prime counts on the finitely many plateau intervals by logarithmic integrals with the same arbitrary log saving. Scaling v=yt gives precisely C_z. The completed contribution at each v has the same saving by T11a. The earlier global localization confines both maximizing ratios to the neighborhood. Comparing with the available cutoff Y(X)=X/S(1/log X) and using strict curvature shows that every maximizing y_i satisfies

    |y_i−Y(X)| ≪_K X/log^K X   for every K.

For whole-pair stages take the nearest lower complete pair to Y. T11a supplies many primes in any such interval with fixed K, so the comparison remains valid after increasing K first. The common center is eventually increasing with Y'(X)→1/T.

### T17b. Passing through the maximum without a power-saving prime theorem

Write G(x;y) for the difference at a common cutoff and G₀(x)=G(x;Y(x)). The order of maxima gives

    G(x;y_B) ≤ G_max(x) ≤ G(x;y_A).

These cross-tests are admissible for both histories since their prime sets agree at large stages. For primes crossed from Y(x) to either optimizer the difference changes by exactly

    −2 ∫_p^x m(v/p)dF(v)

per upward step, by T16a. The common difference of prefixes remains D(v) because all those cutoffs exceed x/35. Fix R₀=16 and use the norm of T16b with maximum interval ratio R₀. If the norm for right endpoints in [x/R₀,x] is N, each such integral costs O(N x^(−α)). Hence

    |G₀(x)−G_max(x)| ≪_K N x^(1−α)/log^K x.

Only integer counting was used here after localization. This relative error is essential. An absolute error X/log^K X alone would leave the exponent unresolved.

The delay identity for G₀ now uses atoms at x_p=Y^(−1)(p), with upper integral endpoint x_p. The denominator h is evaluated with Y(x) and has the same asymptotic and variation as before, by monotonicity of Y and T11c. The atom estimate of T16b still holds because x_p/p→T and the counting function of these atoms is π(Y(x))∼x/(T log x), enough by partial summation for the uniform additive error on bounded-ratio intervals. The delayed costs Iα,Jα vary continuously with upper ratio near T. Thus the same strict contraction holds with a margin.

In bounding ∫dG₀/h by parts, use the bound on G_max plus the displayed error throughout [r,s]. Since all the required earlier endpoints lie in [s/R₀²,s], the normalized extra cost is O_η(N log^(2−K) r), absorbed by increasing q slightly while keeping it below one. The recursion and its initial bound in T16c–d now apply with ratio R₀. For the upper estimate use the sandwich and the completed D bound at the two nearby choices. This proves T17 for real X. Each optimized energy is nondecreasing and 1-Lipschitz in X because every fixed-cutoff energy has these properties, so integer sampling gives the same exponent.

## T18. A nonnegative arithmetic observable

Let P_P(X) be the maximum over all prime thresholds for a fixed complete matching P, restricting a straddling pair to one choice. Define

    W(X)=max_P P_P(X) − min_P P_P(X).

Only matchings restricted through X matter, and any finite partial matching with singles extends by pairing the singles beyond X. Thus W(n) is determined by finite rational sums and maxima for integer n. Its relative-log-shell exponent in T17 is exactly Θζ. The lower bound follows from A and B. For the upper bound the maximizing ratios lie uniformly near T by T13. At a common near-optimal threshold and v≤X each prefix is its completed M_P plus the same missing-prime sum up to O(1), as at most four primes can have a partner among 5,7,11,13. Pairwise differences are O_ε(v^(Θζ+ε)) uniformly by Foundations (13) and §10. Integrate the difference of squares using |U|≤v, then compare the two maxima at each other's optimizing cutoffs.

Consequently it suffices to derive W(n)≤n^(1/2+o(1)) on an unbounded sequence of relative log shells. Even just the two fixed histories in T17 suffice. For either observable, testing on a mesh of maximum gap X_local^(1/2+o(1)) at each local scale is enough by Lipschitz continuity. Thus optimizing the intermediate energy erases the leading dependence on the pairing while retaining the ordinary zero-edge exponent in its spread.

## T19. Pointwise spread, with no shell maximum

The strongest conclusion for W in T18 is

    lim_{X→∞} log W(X)/log X = Θζ.

Thus a subpower tolerance above square-root size on **any unbounded sequence of individual cutoffs** suffices for RH. The proof below uses the elementary strip and density estimates from this run's TWO T21 and FOUR F22. Their exact roles are set out in T19c. Only matching changes on the actual arithmetic source are made.

### T19a. Unconditional floor by unit steps

Choose disjoint pairs using primes in [0.8√X,0.9√X], leaving all others through X single. There are ≫√X/log X pairs by T11a. This finite prescription extends to a complete matching. Compare with the entirely single reference on primes through X. At the maximizing threshold of the modified matching, y∼X/T⋆, all those primes are present. Through X each new pair deletes exactly one positive term at pq. Indeed pq≥0.64X and no further permitted cofactor fits. The modified sum is therefore the reference minus a count J(v) of these steps. On [0.64X,X] the reference is ≫X/log X by T11c and positivity of B on the corresponding compact subinterval of (1,15). Since J=O(√X), the difference of squares is nonnegative there and ≫J X/log X. All steps contribute by 0.81X. Integrating and then maximizing the reference yields

    W(X) ≫ √X/log² X.

This alone gives the sharp lower exponent at Θζ=1/2.

### T19b. One movable partner above the boundary

Suppose Θζ>1/2. Fix 0<δ<1 and consider the entirely single reference through X, with maximizing threshold y. Write U for that prefix and define

    A_X(u)=log X · U(Xu)/(Xu),    0<u≤1,
    I_X(Z)=∫₀¹ A_X(u) M₀(Zu) du/u,

where M₀ is ordinary Möbius summation excluding 2,3,5. Pair only 5 with a prime q comparable to X^δ. At the same threshold the change of U(v) is exactly −M_{0,q}(v/(5q)), excluding q as well. The only removed terms contain both 5 and q. The change in energy is at least

    −2 I_X(X/(5q))/log X + O_ε((X/(5q²))^(Θζ+ε) + 1).

Here the O term denotes a possible loss bounded in absolute value. Indeed M_{0,q}(t)=∑_{j≥0}M₀(t/q^j) by Euler inversion. The correction follows by the uniform bound |M₀(t)|≪_ε t^(Θζ+ε) and |A_X|≤log X. The omitted squared term is nonnegative. We seek a large **negative** I_X.

Its Mellin transform in Z is

    K_X(s) ∏_{p=2,3,5}(1−p^(−s))^(−1)/(s ζ(s)),
    K_X(s)=∫₀¹ A_X(u)u^(s−1)du.

Uniformly on compacta of Re s>0, including derivatives, K_X tends to ∫₀¹ B(T⋆·u) u^(s−1)du with the T12 maximizing ratio T⋆. Indeed below X^(−1/2) use |A_X|≤log X. Above it T11c gives a constant bound and the limiting profile. This also bounds K_X throughout any fixed vertical strip inside Re s>0. The limiting multiplier never vanishes on Re s≥1/2. For σ≥1/2 the function t^σ B(t) increases strictly on [1,T⋆]. Differentiate and use σB(t)+m(t)/t>0 inside the plateaus (on [7,11], [11,13], [13,T⋆] use B≥0.69 and the respective bounds 1/7,2/11,3/13). For nonzero imaginary frequency integrate by parts in log t. The upper endpoint mass strictly exceeds the modulus of the transform of the positive derivative measure, since that measure has interval support and total mass equal to the endpoint. At zero frequency use positivity directly.

The T8c contour argument therefore applies uniformly to I_X as a function of Z. Its retained leading coefficient is bounded away from zero, all subordinate coefficients are bounded, and the contour constants are uniform. Given any 1/2<β₀<Θζ it supplies some Z in [X^(1−δ),C X^(1−δ)] with

    I_X(Z) ≤ −c Z^β₀

for fixed C,c>0, all large X. The width may depend on β₀. To replace Z by X/(5q), the function A_X on log coordinates extended by zero has variation O(log² X), since each jump is bounded by log X/n and the continuous variation is bounded by the same order. Translation in L¹ therefore gives

    |I_X(Z exp h)−I_X(Z)| ≪_ε |h| log² X · Z^(Θζ+ε),   |h|≤1.

T19c supplies a prime with |log(X/(5qZ))|≪X^(−δκ) for some absolute κ>0. Choose β₀ sufficiently near Θζ and ε sufficiently small that (1−δ)(Θζ+ε−β₀)<δκ and (1−2δ)(Θζ+ε)<(1−δ)β₀. The two errors are then negligible. The modified matching maximizes at least as high as its value at this reference cutoff, so W(X)≫X^((1−δ)β₀)/log X. Let β₀ rise to Θζ and δ decrease to zero. T18 gives the upper bound, establishing T19.

### T19c. A fixed power mesh of primes

The needed statement is only that [R,R+R^(1−κ)] contains a prime for all sufficiently large R and some κ>0. We spell out the deduction from the two same-run estimates. TWO T21 gives 1−β≥c log log |γ|/log |γ| at large height, using iterated differencing on dyadic sums and the real-part Euler inequality. FOUR F22 gives N(1−d,H)≪H^(6d)log^C H for 0≤d≤1/16 via the T8a mollifier method uniform in d. The proofs are in ../TWO/REPORT.md §T21 and ../FOUR/REPORT.md §F22.

Take H≈R^τ for a sufficiently small fixed τ>0. Choose the height in [R^τ,R^τ+1] avoiding ordinates by ≫1/log H using the local Jensen bound. On the horizontal segments through 1+1/log R down to σ∈[0.8,0.85], the logarithmic derivative is O(log² H) by the disk factorization of T8b. Choose the vertical line in that range at distance ≫1/(H log H) from all real parts of zeros through H+2 by the same count. There the logarithmic derivative is O(H log² H), with compact heights handled by subtracting the finitely many pole terms. Shifting truncated Perron at half-integers x near R for −ζ'/ζ gives

    ψ(x)=x−∑_{β>σ, |γ|<H} x^ρ/ρ + O((R/H+R^0.85 H) log^4 R).

Use the same contour at both ends. Relative to the interval length, the contribution of each zero is O(R^(β−1)) by differentiation. Those left of 15/16 contribute O(H log H R^(−1/16)). For the others, with d₀=c' log log H/log H, partial summation of F22 gives an upper bound

    O(log^C H · log R · ∫_{d₀}^{1/16} exp(−d(log R−6 log H)) dd + H log H R^(−1/16)).

This tends to zero for τ small enough by T21 and the zero-free line at bounded heights. Taking κ=τ/2, the Perron errors are smaller than the length. Prime powers of degree ≥2 cost O(√R log² R), so the interval has primes. Half-integer rounding can be done inward with bounded loss. These are the only short-interval estimates used by T19.

## T20. Only one partner need move, including at the critical edge

Fix 0<d<e<1. Keep all primes through X single in a reference history. Let P₀(X) be its maximum and P_q(X) the maximum after pairing only 5 with q. In both cases use prime prefixes, restricting to one choice when only the smaller prime is available. The following is a pointwise limit:

    max_{X^d≤q≤X^e prime} (P_q(X)−P₀(X))₊ = X^((1−d)Θζ+o(1)).

At a maximizing threshold of the reference, both signs of the **unoptimized** energy change separately obey this same law. The latter statement holds also at the prescribed threshold y=X/14. In particular taking d=1/2 and e=3/4 gives a one-sided quarter-power criterion at individual integer cutoffs with no asymptotic peak constant in its definition.

### T20a. Upper envelope and error budget

Write Z=X/(5q). At any common cutoff including 5 and q the two prefixes differ by −M_{0,q}(v/(5q)) if all relevant cofactors are included. This holds for all optimizing cutoffs by T13 since Z=o(X). At those cutoffs and at X/14 the absolute energy difference is

    O_ε(Z^(Θζ+ε) + q^(−1) Z^(2Θζ−1+2ε)),

by integrating the cross term using |U(v)|≤v and the squared term by change of variable. This bounds both optimized directions by comparison at their respective optimizing cutoffs. More precisely at the reference optimizer or X/14 the signed difference equals

    −2 I_X(Z)/log X + O_ε(1+(Z/q)^(Θζ+ε)+q^(−1) Z^(2Θζ−1+2ε)).

The cutoff X/14 replaces T⋆ by 14 in the multiplier argument of T19b, retaining strict monotonicity. Both errors involving q save a fixed power relative to Z^Θζ for fixed d,e and small ε.

### T20b. Uniform moment forcing at both signs

Use any β₀ just below Θζ, allowing β₀<1/2 when Θζ=1/2. The transform of I_X in T19b extends in Re s>0 as the product of K_X and a fixed meromorphic function. At a fixed pole ρ of the latter with Re ρ≥1/2 the leading coefficient is bounded away from zero uniformly in large X by T19b. When Θζ=1/2 the multiplier K_X still converges uniformly near such poles and has no limiting zero there. The reference has no paired factors in M₀, so there is no square-root branch at real s=1/2. With real A large the closest distance to a nontrivial zero is <A−β₀, and a displaced unique nearest pole has strictly smaller distance as in T7b. When Θζ=1/2 take the displaced height equal to the ordinate of a critical zero, as in T16d. Circles in this argument may be kept entirely inside Re s>0. For Θζ>1/2 choose β₀>1/2, so only right-side poles can compete. The Cauchy and principal-part estimates are uniform because K_X and its derivatives are locally uniformly bounded. Gamma tails are uniform by |I_X(Z)|≪Z from ∫₀¹ |A_X(u)|du≪1.

Thus on any fixed interior relative log interval of Z within the specified q range each sign of I_X reaches at least Z^β₀. Choose these intervals arbitrarily close on the log scale to Z=X^(1−d)/5 but a fixed relative log distance inside, before taking X large. Applying T19c and the variation estimate of T19b loses at most O_ε(X^(−dκ) log² X Z^(Θζ+ε)). Take β₀ sufficiently near Θζ and ε small so this and the T20a errors are negligible. Then move the fixed interior intervals towards the endpoint and let β₀ increase to Θζ. This gives the matching lower exponent for either sign at the common cutoff. A positive gain there is inherited by the modified optimum. No comparison between the locations of the two finite maximizers is needed.

### T20c. Many eligible partners and a rational version

For every fixed small ε>0, the preceding lower argument actually supplies at least X^(d−ε) primes in the given range for each unoptimized sign with absolute change ≥X^((1−d)Θζ−ε), for sufficiently large X. Indeed choose 0<r<min(ε/2,dκ/2). Make Θζ−β₀ and the auxiliary upper-bound exponent small compared with r. Then the same successful point retains its sign and half its magnitude throughout a log interval of radius X^(−r) by the translation estimate. T19c gives ≫q X^(−r)/log q primes there by its prime-power argument (or by subdividing into the guaranteed prime intervals and using their full prime asymptotic). This yields the stated count with the interior interval near enough to the endpoint. It also gives the corresponding count for positive optimized gains.

For X=n integer and y=n/14 put u_k=∑_{j≤k} μ(j) restricted to integers with every prime in [5,y]. Let w_{k,q}=M_{0,q}(floor(k/(5q))). For sufficiently large n the exact raw gain is the rational number

    L_q(n)=∑_{k=1}^{n−1} (w_{k,q}²−2u_k w_{k,q})/[k(k+1)].

In the range √n≤q≤n^(3/4), q never divides the cofactor, so w_{k,q}=M₀(floor(k/(5q))). For either prescribed sign,

    RH  ⇔  max_{√n≤q≤n^(3/4), q prime} (±L_q(n))₊ ≤ n^(1/4+o(1))
           along some unbounded sequence of integers n.

The lower argument permits discarding up to n^(1/2−ε) arbitrary q for a fixed ε>0. A positive result here would close the independent route. The remaining estimate concerns only the signed bilinear term, since the quadratic contribution alone is bounded by O(1) in this range even with |M₀(t)|≤t.

## T21. Finite partner sweep

The raw gain in T20c was evaluated for every prime in the indicated range at four cutoffs. Rounded values appear below. The integer interval endpoints are retained in gains.tsv.

| n | partners | positive | negative | minimum (q) | maximum (q) |
|---:|---:|---:|---:|---:|---:|
|65,536|510|70|440|−0.27272704 (1871)|1.14761480 (257)|
|262,144|1296|294|1002|−0.24929028 (7489)|2.38521739 (521)|
|1,048,576|3340|1129|2211|−0.22519782 (29959)|4.10940516 (1031)|
|4,194,304|8643|4140|4503|−0.19535659 (92681)|6.22935034 (2053)|

All four maxima occur at the smallest eligible prime. The negative extreme decreases in magnitude over the four cutoffs. There were no sign-indeterminate intervals. The finite asymmetry is relevant when selecting which side to investigate. T20b concerns the asymptotic exponent of each side.

In gains.py samcalc_v3_0 supplies the Möbius and prime sieves and trit scale S=3^80. The mounted Duck menu has no batch operation for this partner sweep. Python assembles the step intervals, accumulating floor(−2 S u_k/(k(k+1))) in a prefix array. Over [l,r) the lost numerator is between 0 and r−l before multiplication by the signed constant w. Add the quadratic term by telescoping w²(1/l−1/r) with one unit of outward allowance. The TSV columns are n,q,lower,upper with both endpoints divided by S. At n=65,536 for both extremizing q, an independent direct construction in PairedPrimeEngine paired unused primes to distinct partners beyond n. Every summatory entry equaled the predicted difference, and the independently enclosed energy changes using inner_product_ball intersected the sweep intervals. The direct returns are in gains.log.

## T22. An integer inequality from the peak profile

Here is a test with a fixed threshold and no asymptotic tolerances in its statement. The sole profile input is the short prefix through 14, so all matching choices give the same weights. Write L(0)=1 and L(k)=lcm(1,…,k). Put

    w(u)=u B(14u) on [0,1],    D_n=2·5005·(14n)²,
    d_{k,n}=D_n ∫_{k/n}^{(k+1)/n} w(u) du  (0≤k<n),
    P_n=∏_{k=0}^{n−1} L(k)^d_{k,n},   Q_n=∏_{k=0}^{n−1} L(floor(k/2))^(2d_{k,n}),
    H_n=2^(D_n floor(√n)).

The inequalities are

    P_n < H_n Q_n    and    Q_n < H_n P_n.                         (★)

For positive integer n all exponents are nonnegative integers. On a plateau l≤14u≤r, w(u)=a u−m/14, with m as in T12b and a=1−∑_{p=5,7,11,13 and p≤l}1/p. The denominator of a divides 5005. With j=14nu the endpoints of each clipped piece are integers. Its contribution to d is 5005a(j₂²−j₁²)−2·5005nm(j₂−j₁). Below 14u=1 the weight is zero.

The following three statements are equivalent.

1. Ordinary RH.
2. Both inequalities (★) hold for every n≥1.
3. There exist arbitrarily large N for which (★) holds throughout [N,N+N/log log N] at the integers.

More precisely, if Θζ>1/2, every sufficiently large such interval contains a consecutive run of at least N^(1−ε) failures for each fixed ε>0. The failing side may depend on the interval. This is a SAM profile test of the dyadic prime-power discrepancy. Its equivalence does not supply the remaining arithmetic inequality.

### T22a. Forward bound with an explicit margin

Let ψ(x)=log L(floor x) for x≥0. This is the sum of log p over all prime powers p^j≤x, counting each power. Define

    H(x)=∫₀¹ w(u)[ψ(xu)−2ψ(xu/2)] du,     K(s)=∫₀¹ w(u)u^s du.

Then H(n)=log(P_n/Q_n)/D_n exactly. This measures the dyadic difference of the prime logarithmic derivative against the paired arithmetic profile. For σ≥1/2, integration by parts in log u gives

    0<|K(s)|≤2 B(14)/|s+2|.

For nonvanishing use the strict phase inequality of T19b, since u^(σ+2)B(14u) increases strictly above 1/14. For the upper bound, integration by parts against the primitive u^(s+2)/(s+2) gives

    |K(s)| ≤ [B(14)+∫_{1/14}^1 u^(σ+2)|dB(14u)|]/|s+2|.

The increasing segment contributes ≤0.8·(5/14)^(5/2) to the variation integral. The decreasing segment contributes at most 0.8−B(14). Their sum is less than B(14).

Use the classical completed zeta functional equation, its order-one Hadamard factorization and Stirling bounds. These are the standard analytic inputs to the following explicit formula, independent of any line assertion. For x≥56 the smoothed prime formula gives

    H(x)=−∑_ρ (1−2^(1−ρ)) K(ρ) x^ρ/ρ + E(x),    |E(x)|<1.

For details integrate −ζ'/ζ(s) times (1−2^(1−s))K(s)x^s/s on a line right of 1 by Perron inversion. The two denominators give absolute convergence. The discontinuity values have measure zero. Shift past the poles. The pole at 1 cancels. At zero the constant term is log(2π)∫w, from ζ'/ζ(0)=log(2π) by the functional equation. The trivial zeros contribute the weighted dyadic difference of −(1/2)log(1−t^(−2)) at t=xu,xu/2, both ≥2. Thus |E|≤(log(2π)+(3/2)log(4/3))·0.4<1 using ∫w≤0.4. For the contour justification one can first shift to each fixed negative odd integer. Horizontals avoiding zero ordinates by ≫1/log height have logarithmic derivative O(log² height) by the T19c disk estimate to the right of 1/2 and the functional equation on its left. Integrating B by parts bounds K(s) on each such strip by O_strip(1/|s|) at height. On the negative odd line −m the bound is O(14^m/|s+2|), and the logarithmic derivative is O(log(2+|s|)) by reflection. The remaining vertical integral tends to zero as m→∞ because 28/x≤1/2. Absolute convergence of the zero sum follows from the local count and the kernel bound for σ≥1/2 (the same O(1/|s|) bound on the remaining strip).

On RH,

    ∑_ρ 1/|ρ|² = 2 ξ'/ξ(1) = 2+γ_E−log(4π) < 0.1.

Indeed subtract logarithmic derivatives of the Hadamard product at 1 and 0, use reflection and evaluate at 1 using the Laurent constant γ_E. The coarse bounds γ_E<0.6 and log(4π)>2.5 suffice (for instance γ_E≤∑_{k≤32}1/k−log 32). Since B(14)=7043/10010<0.71, |1−2^(1−ρ)|≤1+√2 and |ρ+2|≥|ρ|, we get

    |H(x)|≤0.35√x+1 < floor(√x) log 2    for x≥56.

The smaller cases are settled by T23 below.

### T22b. Reverse implication and clusters of failures

The Mellin transform over x≥1 of H is exactly

    −(ζ'/ζ)(s) (1−2^(1−s)) K(s)/s.

Every right-side nontrivial zero produces a simple pole. There is no cancellation by the dyadic factor because Re ρ<1, or by K because of strict monotonicity in T22a. There is no other singularity on Re s>1/2. Use T8d with this transform. The same vertical bounds hold for the logarithmic derivative by T8b's disk argument and polynomial avoidance. For 1/2<β₀<Θζ this gives |H(x)|≥N^β₀ somewhere in any fixed interior portion of [N,N+N/log log N] for all large N, since a fixed negative power of log N is smaller than 1/log log N. The construction is applied starting at the left endpoint of that portion.

The identity H(x)=∫ w(u)(Eψ(xu)−2Eψ(xu/2))du with Eψ(t)=ψ(t)−t shows that

    |H(x exp h)−H(x)| ≪_ε |h| x^(Θζ+ε)    (|h|≤1),

by the bounded variation of u w(u) in log coordinates and the upper estimate for Eψ from T15b. Given 0<ε₀<1 choose β₀ within ε₀/4 of Θζ and ε<ε₀/4. The lower bound persists at half its size for |h|≤N^(−3ε₀/4) for all large N, leaving more than N^(1−ε₀) consecutive violating integers. This yields statement 3 ⇒ 1. No rate-dependent target is needed in (★).

## T23. Exact small-input coverage for (★)

lcmtest.py computes the integer d directly and uses 100-trit native_log enclosures of rational lcm ratios and log 2. All 56 positive integers through 56 passed both strict inequalities. The largest absolute ratio |H(n)|/(floor(√n) log 2) occurs uniquely at n=8 by interval comparison. lcmtest.log records n,D_n,floor(√n), lower and upper numerators of H(n)/log 2 at scale 3^100, and all d. At n=8 the closer inequality was independently checked by Duck THREE_LCMMARGIN, COMPLETED with CERTIFIED_LOG_EVALUATION and strictly negative upper bound for H(8)−2 log 2. This ordinary task has no control_outcome.

## T24. One integer comparison per cutoff

The shrinking-window condition can be compressed. For n≥56 use P_n,Q_n,H_n of T22. Then

    ∏_{n=N}^{2N}(P_n²+Q_n²) < ∏_{n=N}^{2N} H_n P_n Q_n            (N≥56)

for all such N on RH, and eventually the inequality reverses strictly if Θζ>1/2. On RH the log of each left factor divided by P_n Q_n is at most log 2+D_n(0.35√n+1), less than log H_n. Off RH the T22b cluster inside [N,2N] supplies at least N^(1−ε) terms each contributing ≫N^(2+β₀) for β₀>1/2, while all other contributions are nonnegative. Take ε<β₀−1/2. The right after division costs O(N^(7/2)) in logs.

A smaller alternative uses integer digit counts b_k=floor(log₂ L(k)) and C_n=∑_{k<n}d_{k,n}(b_k−2b_{floor(k/2)}). The rounding error in C_n/D_n against H(n)/log 2 has modulus ≤0.8 by ∫w≤0.4. Hence ∑_{n=56}^N C_n²<∑_{n=56}^N n D_n² on RH by T22a. Off RH the same cluster in [N/2,N] forces eventual failure. In fact the left exponent is 5+2Θζ. The upper bound follows from T15b, the lower from T22b with β₀ arbitrarily close to Θζ, and the critical case by the almost-periodicity argument in T25c below with multiplier K of T22a.

## T25. A base-54 inequality without profile coefficients

The digit method admits a simpler arithmetic form. Use a flat integration weight in the dyadic logarithmic readout. Here the base is the SAM base 54 of Foundations §3. The mathematical role of the base is explicit rounding, and the following uses no independence assumption on digits.

Let b₀=0, and for k≥1 let b_k be the number of base-54 digits of lcm(1,…,k) minus one. Define integers

    S_n = ∑_{0≤k<n} (b_k−2 b_{floor(k/2)}),       A_N = ∑_{n=1}^N S_n².

Then

    lim log A_N/log N = 3+2Θζ.

In particular the following are equivalent:

* Ordinary RH.
* S_n²<n³ for every positive integer n.
* A_N < (N(N+1)/2)² for every positive integer N.
* A_N < (N(N+1)/2)² for arbitrarily large integers N.

This formulation uses only integer arithmetic and the same comparison at every cutoff. Its remaining open step is to obtain the last inequality arithmetically. The reduction and the finite check do not supply that step.

### T25a. Exact rounding and the critical upper allowance

Set

    J(x)=∫₀^x [ψ(t)−2ψ(t/2)]dt,      C(x)=∫₀^x ψ(t)dt.

Then J(x)=C(x)−4C(x/2) and |S_n−J(n)/log 54|≤2n exactly by the unit-cell integrals. For x≥1,

    C(x)=(x²−1)/2 − ∑_ρ (x^(ρ+1)−1)/(ρ(ρ+1))
         −(x−1)log(2π) − (1/2)∫₁^x log(1−t^(−2))dt.

One derivation is the contour shift of T22a applied to the kernel (x^(s+1)−1)/(s(s+1)) against −ζ'/ζ, integrating the summatory function from 1 to x. The apparent singularity at −1 is removable. The left edge has integral O(log m/m) at −m since the numerator is bounded there. The trivial-zero series integrates absolutely, with total bound ∑_{j≥1}1/(2j(2j−1))=log 2. These facts also justify the lower endpoint 1.

Under RH the zero sum in absolute value is at most 0.1(x^(3/2)+1) by T22a. For n≥2 it follows that

    |J(n)| ≤ 0.25 n^(3/2)+2n+12.

Indeed the quadratic terms leave 3/2, the log constant contributes (n−3)log(2π) in signed form, the two zero sums cost at most 0.1((1+√2)n^(3/2)+5), and the last two integrals at most 5 log 2. Thus |S_n|≤2n+(0.25 n^(3/2)+2n+12)/log 54<n^(3/2) for n≥16 by division by n^(3/2). T26 supplies the small cases. Summation uses ∑_{n≤N}n³=(N(N+1)/2)².

### T25b. If a zero lies to the right

For j(x)=J(x)/x the Mellin kernel is simply 1/(s+1) in place of K(s) in T22b, still nonzero. The same shrinking-interval argument gives at least N^(1−ε) consecutive n in [N/2,N] with |j(n)|≫N^β₀ for every fixed 1/2<β₀<Θζ and ε>0. Rounding costs O(1) on this scale after division by n. Consequently A_N≫N^(3+2β₀−ε), while T15b yields A_N≪_ε N^(3+2Θζ+ε). This establishes the exponent and eventual strict violation of the triangular-number bound.

### T25c. Matching lower exponent on the line

Under RH, C's formula gives

    J(x)/x^(3/2) = ∑_ρ c_ρ exp(i Im ρ log x) + O(x^(−1/2)),
    c_ρ=−(1−2^(1−ρ))/(ρ(ρ+1)).

The sum converges absolutely, and one frequency has nonzero coefficient by existence of a nontrivial zero and nonvanishing of the numerator. Repeated zeros add with the same sign at that frequency. In fact one needs only the following uniform averaging fact. Multiply the series by the conjugate phase of one selected frequency and integrate over any interval of length R, dividing by R. The selected coefficient survives and all other frequencies vanish uniformly in the starting point as R→∞ by finite truncation and absolute convergence. Fix R large enough that every interval sees a modulus at least half the selected coefficient somewhere. Uniform continuity (uniform convergence of trigonometric polynomials) extends this to a fixed positive length at a slightly lower threshold. Taking the log interval ending one unit before log N gives ≫N integers comparable with N on which |J(n)|≫N^(3/2). Rounding then gives A_N≫N⁴. The same argument for T24 uses the series in T22a divided by √x with nonvanishing coefficient −(1−2^(1−ρ))K(ρ)/ρ.

## T26. Integer run through 100,000

digits.py updates L(k) by multiplying by p exactly at a prime power k=p^a from samcalc_v3_0.sieve_primes. The digit counter advances by comparison against successive integer powers of 54. No real logarithm or floating-point comparison enters the test. Both strict inequalities of T25 held at all 100,000 positive cutoffs. The TSV stores n,b_{n−1},S_n,A_n,(n(n+1)/2)².

| n | b_{n−1} | S_n | A_n | triangular square |
|---:|---:|---:|---:|---:|
|16|3|7|213|18496|
|56|13|50|43611|2547216|
|100|23|74|203128|25502500|
|1000|249|724|272924399|250500250000|
|10000|2510|10247|270774305769|2500500025000000|
|100000|25081|228298|550976641928320|25000500002500000000|

## T27. One bit per square-indexed sample

Keep T25's integer b. At j≥1 read the bit

    e_j = floor((j+1)/2 + (b_{2j²}−2b_{j²})/(64j)) mod 2,   e₀=0.

Decode a_j by counting changes of bit value from e₀ through e_j. Define

    Z_J=∑_{j=1}^J j²(2a_j−j),      V_J=∑_{j=1}^J Z_j².

Then ordinary RH is equivalent to

    V_J ≤ ∑_{j=1}^J j⁶                                           (†)

for all J, or just at arbitrarily large J. Thus one new bit determined by two integer digit lengths at each step suffices. This is an input compression of T25. A comparison of the cost of computing the digits must still account for the underlying lcm arithmetic.

### T27a. Decoding has no aliasing

Let D_j=b_{2j²}−2b_{j²}. First b_n≤n since ψ(n)≤3n. Indeed the prime powers in (ceil(n/2),n] contribute at least their logarithmic increments to log binom(n,floor(n/2)), by the factorial valuation formula. Induct with ψ(n)≤ψ(ceil(n/2))+n log 2. Hence |D_j|≤2j². We establish

    |D_j−D_{j−1}|≤26j    (j≥2).

For m=1,2 consider ((j−1)²m,j²m], of length h≤2mj. There is no need to add the two unsigned digit increments since their difference is bounded by their maximum after weighting. For j≤exp(11) use h log(2j²)/log 54+1 as an upper bound for each increment. Multiplying by 2/m gives ≤26j.

Here is the elementary sieve used at larger j. In an interval of h integers the number of primes exceeding z=j^(1/3) is at most

    h/G + 9z²,     G=∑_{r≤z} μ²(r)/φ(r) ≥ (log z)/2.

For the lower bound, decompose each integer into a square times a squarefree integer, and use ∑1/n²<2 against the harmonic sum through z. For the upper bound choose real weights λ_d on squarefree d≤z by ∑_{d:r|d} λ_d/d=μ(r)/(G φ(r)) for squarefree r≤z. Finite inversion gives λ₁=1 and |λ_d|≤d/φ(d) by extracting φ(d) from coprime multiples. Thus ∑|λ_d|≤z∏_p(1+1/(p(p−1)))<3z. Summing (∑_{d|n}λ_d)² over the interval majorizes the prime count above z. The main coefficient ∑λ_d λ_e/lcm(d,e)=1/G follows by expanding gcd(d,e)=∑_{r|d,e}φ(r); the interval remainder is ≤9z².

All primes in the two intervals exceed z. Each power exponent k≥2 contributes at most two possible bases, since the inverse-power interval length is at most √m. There are at most log(2j²)/log 2 such exponents. Writing t=log j>11, the total logarithmic increment multiplied by 2/m is bounded by

    (24j/t+18j^(2/3)+4·2.1t/log 2)·2.1t.

After division by log 54 and adding two for rounding this is <26j, since t exp(−t/3) and t² exp(−t) decrease there. This establishes the claim.

Consequently |D_j/j−D_{j−1}/(j−1)|≤28 for j≥2. The argument of the floor increases by strictly between zero and one. At j=1 the floor equals 1. Thus its increments from zero are all 0 or 1, and each is exactly the bit-change indicator. In particular

    |D_j−32j(2a_j−j)|≤32j.

### T27b. Square sampling preserves the critical scale

For n_J=2J(J+1), use the cells 2j(j−1)≤k<2j(j+1), centered at 2j². At the center the summand of S is D_j. For each nondecreasing row b_k or 2b_{floor(k/2)}, the absolute error in the cell sum versus 4j times the center is at most 2j times the row's total increase over the cell including the next endpoint. Summing gives

    |S_{n_J}−4∑_{j≤J}j D_j| ≤2J(b_{n_J}+2b_{n_J/2})≤16J³,
    |S_{n_J}−128 Z_J| ≤16J³ + 128∑_{j≤J}j².

On RH T25 gives |S_{n_J}|≤8J³, so |Z_J|≤(3/16)J³+∑j²≤J³ for J≥2. At J=1 equality holds. This yields (†).

If Θζ>1/2 apply T25b with N=n_J. In a run of at least N^(1−ε) consecutive n near N with |S_n|≫N^(1+β₀) there are ≫J^(1−2ε) sampled n_j because adjacent indices differ by O(J). For each such sample |Z_j|≫J^(2+2β₀), as β₀>1/2. Hence V_J≫J^(5+4β₀−2ε), exceeding ∑j⁶ eventually for ε small. The same estimates give the exact exponent 5+4Θζ off the line by the upper bound in T25b. This argument requires no random model for the retained bits.

## T28. Linear energy of a binary walk

The same bit admits a particularly short condition. Starting at s₀=0, step up one if the bit e_j has changed, and down one otherwise. Put

    U_J = ∑_{j=1}^J s_j².

Then

    lim log U_J/log J = 4Θζ−1,
    RH ⇔ U_J ≤ 2J for all J ⇔ U_J ≤ 2J for arbitrarily large J.

In particular a linear upper bound with any absolute constant at an unbounded sequence of cutoffs suffices. This replaces the paired energy growing like X/log² X by an ordinary integer walk and a fixed linear allowance.

### T28a. Growth exponents away from the line

The decoding gives s_j=2a_j−j. By Cauchy–Schwarz V_J≤J⁶ U_J, so T27b supplies the lower exponent 4Θζ−1 when Θζ>1/2. For the upper bound write E(x)=ψ(x)−x. Then

    |D_j|≤2+(|E(2j²)|+2|E(j²)|)/log 54,
    |s_j|≤1+|D_j|/(32j).

The T15b estimate gives the matching upper exponent. Also U_J≥ceil(J/2) by parity under any hypothesis. It remains to exhibit the linear allowance on the line.

### T28b. An explicit mean-square constant on RH

We record details to keep the numerical allowance independent of zero tables. On RH write ρ=1/2+iγ with repetitions, let g(v)=exp(−v/2) E(exp v), and let ξ denote the completed entire xi function. We use

    ∫_{log 2}^{log X} exp((v−log X)/2) |g(v)|² dv ≤50     (X≥2).

To establish this, first bound the Poisson sum

    P(t)=∑_γ 1/(1+(t−γ)²) = Re ξ'/ξ(3/2+it) ≤12+log(2+|t|).

The equality follows by taking real parts in the Hadamard expansion on RH. The constant cancels by reflection, or by pairing opposite ordinates about 1/2. For the inequality, the elementary rational terms 1/s+1/(s−1) cost <3, and the Euler logarithmic derivative is bounded by ∑_{n≥2} log n/n^(3/2)<5 by integral comparison. For the gamma derivative at z=3/4+it/2 use

    Γ'/Γ(z)=−γ_E+∑_{k≥0}(1/(k+1)−1/(k+z)).

Through k≤2+|t| drop the subtracted positive real parts. Beyond that point the real summands are ≤(t/2)²/(k+3/4)³ by subtracting and adding 1/(k+3/4). This gives the asserted bound, including the factor 1/2 on the gamma derivative. Similarly for real r≥2,

    ∑_γ r/(r²+γ²)=ξ'/ξ(1/2+r)≤2+log(2+r),

since ζ'/ζ is negative there and Γ'/Γ(x)≤log x for x>0 by log convexity and Γ(x+1)=xΓ(x). Thus

    ∑ log(2+|γ|)/|ρ|²
      ≤ 0.1 log 4 + ∫₂^∞ 2(2+log(2+r))/(r(2+r)) dr <4.6.

Indeed ∑_{|γ|≥r}1/|ρ|²≤2∑1/(r²+γ²), and replacing 2+r by r in the denominator and by 2r in the log gives the stated constant.

For any finite partial sum of ∑ exp(iγv)/ρ, integrate its squared modulus against exp(−|v−log X|/2) on the real line. The Fourier kernel in absolute value is 1/(1/4+(γ−γ')²)≤4/(1+(γ−γ')²). Using twice-product ≤ sum of squares, the integral is ≤4∑ P(γ)/|ρ|²<4(1.2+4.6)=23.2, by T22a. This also gives convergence in this weighted L² by the same bound on tails. Differentiating T25a's integrated formula in distributions on x>1 identifies the limit with −g(v) up to the scaled constant and trivial-zero terms. For v≥log 2 their combined modulus is <3 exp(−v/2), with squared integral ≤4.5. Minkowski gives (√23.2+√4.5)²<50.

### T28c. Transferring the bound to square sites

For m=1,2 and j≥2 put x=mj². If E(x)≥0 take [x,x+j], otherwise [x−j,x]. Monotonicity of ψ gives |E(x)|≤|E(v)|+j throughout the chosen interval. These intervals are disjoint up to endpoints for fixed m, since consecutive centers differ by m(2j+1). Thus

    ∑_{j≤J} |E(mj²)/j|² ≤ [100(m+1/2)²+6] J.

Indeed the cost per j≥2 is ≤2+2j^(−3)∫ E(v)²dv on its interval. Use v≤(m+1/2)j² and T28b in the form ∫₂^X E(v)² v^(−3/2)dv ≤50√X at X=(m+1/2)J². The j=1 contribution is ≤4. Therefore the root mean square of D_j/(32j) through any J is at most

    1/16 + (√631 + 2√231)/(32 log 54) < 0.51.

The parity constraint improves rounding. For r=D_j/(32j) one has |s_j−r|≤1 and s_j≡j mod 2. When |s_j|≥2, |s_j|≤2|r|. Otherwise s_j²≤1_{j odd}. Hence for J≥2,

    U_J ≤ ceil(J/2) + 4(0.51)² J < 2J.

The first step has U₁=1. This completes the two implications and the exponent calculation.

## T29. Bit-stream check

onebit.py generated exact lcm powers through 2·1024² using prime-power jumps and integer comparisons with powers of 54. The retained onebit.tsv columns are j,b_{j²},b_{2j²},D_j,e_j,a_j,Z_j,V_j,∑_{i≤j}i⁶. All 1024 decoded values matched the full floors. The last row has b_{j²}=262831, b_{2j²}=525750, D_j=88, e_j=0, a_j=512 and Z_j=5998854. V_1024=20099204725697056 against 169232969518850931200. Every earlier comparison also held. Reading s_j=2a_j−j from the same rows gave U_1024=512, with no |s_j| above one and no violation of U_j≤2j. The first 1024 steps therefore attain the minimum possible energy for their parity. Whether the linear bound persists at arbitrarily large cutoffs is the open question.

## T30. The observed minimum must end

There is an unconditional distinction between the finite run and the asymptotic walk. For some c>0,

    U_J ≥ (1/2+c)J  for all sufficiently large J.

Both positive and negative excursions of s_j are unbounded. More precisely, if Θζ=1/2 then for each fixed A>0 each of the sets s_j>A and s_j<−A has positive lower natural density. The constants here are not effective estimates of the first departure from T29.

### T30a. Recurrent excursions at the critical edge

Assume RH. Let f(v)=−∑ exp(iγv)/ρ in local L² as in T28b. Its even sum f(v)+f(−v) is bounded by ∑1/|ρ|² because opposite ordinates combine to give those absolutely summable coefficients. On v>0 the exact derivative formula reads

    f(v)=g(v)+exp(−v/2)[log(2π)+(1/2)log(1−exp(−2v))].

For 0<v<log 2 we have ψ(exp v)=0, so f tends to minus infinity from the right, in the indicated representative, and by the even bound to plus infinity from the left. This uses the trivial-zero term at the lower boundary, without any assumption on independence of ordinates.

Consider convolution with a nonnegative smooth probability density supported on [−h,h]. For each h>0 the smoothed series converges absolutely by Fourier decay and the local count. Taking h small and evaluating at ±2h gives as large a magnitude as desired with either sign. Set l=log 2 and let q(v)=f(v)−√2 f(v−l). The corresponding smoothed functions satisfy

    f_h(v)=−∑_{k≥1} 2^(−k/2) q_h(v+kl),

by iteration since f_h is bounded. Therefore both signs of q_h also reach arbitrarily large prescribed levels for sufficiently small fixed h. Each such strict excursion recurs in every interval of a fixed sufficiently large length. Indeed a finite partial sum approximates q_h uniformly. The phase orbit for its finite frequencies has compact closure in a torus. Finitely many orbit points cover this closure by balls of any given radius. Subtracting their times from any time gives at least one approximate period within a bounded distance. This establishes the recurrence claim directly.

At large positive v the smoothed q differs by o(1) from smoothing

    R(v)=exp(−v/2)[ψ(exp v)−2ψ(exp v/2)].

Its L² mass on any bounded-length interval at large v is uniformly bounded by T28b, since R is the corresponding difference of g translates. A smoothed value above 2B implies positive measure bounded away from zero on which R>B, by Cauchy–Schwarz on the h-interval and the fixed bounded density. The same holds on the negative side. Thus every sufficiently long interval of log scale, of a fixed length depending on B, contains this much measure above and below the thresholds.

Map v into cells [log(2j²),log(2(j+1)²)). Variation of ψ(exp v) and of ψ(exp v/2) across the cell is O(j) by the same sieve estimate as T27a before digit rounding. Thus R(v) differs from (log 54)D_j/(√2 j) by O(1) uniformly. The denominator change also costs O(1) by ψ(x)≤3x. For any desired A choose B sufficiently large, using |s_j−D_j/(32j)|≤1. In the fixed log interval ending at log(2J²) we have j comparable to J and each cell length O(1/J). The measure lower bound gives ≫_A J indices of each sign beyond A. This establishes the stated density and a strict excess over the parity minimum.

### T30b. Above the critical edge

For Θζ>1/2 the linear excess follows already from T28. For both signs, apply T7b to J(x)/x of T25b. Its Mellin transform has the same off-line poles and is regular at 1. For either sign this gives arbitrarily large x with signed J(x)≥x^(1+β₀) in that sign, for any fixed 1/2<β₀<Θζ. Rounding x to the nearest n_j costs O(x^(3/2)) by ψ(t)≤3t and the O(√x) spacing. The digit rounding and T27b errors are of no larger order, so the same signed Z_j exceeds a constant times j^(2+2β₀) on a sequence. A bounded one-sided s_j would instead give O(j³) on that side. This finishes the unconditional assertion.

## T31. A fair-bit control and the cost of the two bounds

This is an external probability control on the readout map. The independent choices refer only to this control. The probability and schedule work in the mounted Run 104 TWO index and Run 106 TWO-P1 suggested separating endpoint precision from the cost of an entire history. Feed independent fair bits at e₁,…,e_J, with e₀=0. The changes are themselves fair independent bits by the triangular bijection. Thus s_j is a simple symmetric random walk. For this control

    Pr(U_J≤2J)=exp(−Θ(J)),
    Pr(V_J≤∑_{j≤J}j⁶)=exp(−Θ(J^(1/3))).

In these two formulas Θ denotes two-sided asymptotic order. The exponent for V is different even though the two criteria are equivalent on the arithmetic stream.

### Linear test

One prescribed walk alternating between zero and one has probability 2^(−J) and succeeds. For the converse, split into fixed blocks of length M. Given the entering height, the conditional expected number of visits to [−3,3] in a block is O(√M) by the largest binomial mass O(k^(−1/2)) at step k. Choose M so the probability of at least half the block being visits is below 1/16 by Markov. Success forces at most J/8 sites outside the interval and hence at least half the full blocks with at least half visits, for large J. For any specified set of blocks the joint probability of this many-visit event there is at most (1/16)^(number specified) by iteration. The union bound over subsets gives exponential decay.

### Integrated test, upper bound

Use blocks of length m=ceil(A J^(2/3)) in the last half, with A a large fixed constant. Given the entering state, the sum Y of the m successive Z values equals a constant plus a sum of independent signs with coefficients

    c_i=∑_{k=i}^m (m−k+1)(a+k)²,

where a is the starting time. Thus Var Y≥c J⁴ m⁵ for some absolute c from the first half of the coefficients. The fourth moment is ≤3 times the squared second moment, including the constant shift by expansion. By the second-moment inequality applied to Y² there is conditional probability ≥1/12 of Y²≥(Var Y)/2. Each such block contributes ≥c J⁴ m⁴/2 to V by Cauchy–Schwarz. If V≤J⁷ the fraction of such blocks is O(1/A³), less than 1/24 for A sufficiently large. Iterating conditional expectations of exp(−t times the success indicator) bounds the probability of such a deficit by exp(−c' J^(1/3)) for small fixed t>0.

### Integrated test, lower bound

Write B_k=∑_{i≤k}s_i. For m=floor(a J^(2/3)) with a small fixed positive constant, a block starting at |s|≤√m, |B|≤m^(3/2) has probability at least p>0, independent of m large, of returning to these bounds while |B|≤10m^(3/2) throughout. Here are details. In units √m,m^(3/2) denote the entering pair by (x,y). Track the desired scaled velocity

    v(t)=x(1−t)+6(−y−x/2)t(1−t),    0≤t≤1.

It starts at x, ends at zero, and integrates to −y. The family has uniformly bounded derivative and sup norm <4. A walk within 1/4 uniformly in scaled velocity returns as required by Riemann summation. To see a uniform positive probability, partition into K fixed equal time pieces up to integer rounding. Require each scaled increment to match the desired increment within 1/(20K), and all partial increments within each piece to have magnitude ≤1/10. For large fixed K the first event has probability ≫1/√K uniformly by Stirling's formula for the binomial probabilities near zero. Failure of the second costs O(1/K) by the walk maximal inequality. The intersection therefore has positive probability on each independent piece. Endpoint errors total ≤1/20 and the path variation of v within each piece is <1/20 for K large, proving the claim.

Iterate over ceil(J/m) blocks, allowing the last to extend beyond J. Partial summation now gives |Z_j|≤2j² max_{k≤j}|B_k|≤20j² m^(3/2). Consequently V_J≤400 J⁵m³≤∑j⁶ for sufficiently small a. The construction costs at most an exponential in J^(1/3) in inverse probability. This supplies both sides of the control.

## T32. A periodic word and a one-sided threshold

Two alternatives avoid cumulative decoding in the statement. Let ℓ(k) be the binary digit length of the positive integer k and set

    Q_j=64∑_{k=1}^j ℓ(k)³,
    d_j=floor(j/2+1/4 + D_j/Q_j),     f_j=d_j mod 2.

Here D_j=b_{2j²}−2b_{j²} as in T27. Ordinary RH is equivalent to eventual exact agreement of f₁,f₂,… with the repeating word **0110**, with indexing from one. Even exact agreement on [J^λ,J] for some fixed 0<λ<1 along arbitrarily large J suffices. A second equivalent condition is D_j≤Q_j eventually, with either chosen sign of D_j. For this second condition the permissible exceptional set in a tested shell can have size J^(1−ε) for any fixed ε>0.

### T32a. The upper implication

On RH one has ψ(x)−x=O(√x log² x). To see it directly, take difference quotients on [x−√x,x] and [x,x+√x] in T25a's formula for C and use monotonicity of ψ. The quadratic gives x+O(√x). For |γ|≤√x use differentiation of x^(ρ+1) to bound the sum by O(√x ∑1/|ρ|)=O(√x log² x) by the local zero count. For larger heights use both endpoint values and ∑_{|γ|>√x}1/|ρ|²≪log x/√x, costing O(√x log x) after division by the width. The remaining terms are bounded. Thus D_j=O(j log² j) and D_j/Q_j→0. The quarter shift keeps both parities away from a floor boundary, yielding d_j=floor(j/2) eventually.

### T32b. Both directed departures when a right-side zero exists

Suppose Θζ>1/2. For either sign and every ε>0 there are ≥J^(1−ε) indices in [J^λ,J] with that signed D_j greater than Q_j, for all sufficiently large J. Here is the quantitative argument. From T7b applied to T25b's j(x), choose x in [J^(2−δ),J²] where the chosen sign of the integrated discrepancy J(x) is ≥x^(1+β₀), with δ>0 arbitrarily small and 1/2<β₀<Θζ. In this paragraph J(x) denotes the function of T25 while J alone denotes the integer cutoff. Round to n_i=2i(i+1) with i≤J. The error O(x^(3/2)) and T27b's sampling error are negligible. Hence the chosen sign of ∑_{j≤i} jD_j exceeds c J^((2−δ)(1+β₀)). By the T28a bounds each summand is O_η(J^(1+2Θζ+η)), and the initial j≤J^λ cost O_η(J^(λ(2+2Θζ+η))). Terms on the chosen side at or below Q_j cost O(J³ log³ J). Choose β₀ near Θζ and δ,η small enough to dominate both costs and obtain the stated count by division. The same calculation with a higher threshold gives points of both signs of D_j/Q_j exceeding J^(2Θζ−1−ε) in magnitude, by bounding the cost of all subthreshold terms by O(J^(2+2Θζ−ε) log³ J).

By T27a and |D_j|≤2j², successive differences of D_j/Q_j are O(1/log³ j). Hence d_j−d_{j−1} is eventually 0 or 1. Agreement with the prescribed parity throughout a shell would make d_j−floor(j/2) constant there. The positive and negative excursions exclude this. In fact the correction visits every intervening integer, forcing ≥J^(2Θζ−1−ε) mismatching bits for all large J after slightly decreasing the auxiliary ε. The input ℓ(k) affects only the normalization. All comparisons defining the bits can be made with integers.

## T33. A monotone digit control

To locate the missing arithmetic input, consider a synthetic monotone row

    b'_k=floor(k/log 54 + c k^β),   b'₀=0,   1/2<β<1,   0<c<1/4.

Its jumps are 0 or 1 by concavity and it has the same limiting slope as the lcm digit row, even with smaller error than every k/log^A k eventually. Yet its square discrepancy equals c(2^β−2)j^(2β)+O(1). Its normalized walk in T27 therefore has energy exponent 4β−1 above the linear threshold. Indeed the consecutive discrepancy increments are O(j^(2β−1)+1), so decoding increments are eventually in {0,1} and any finite initial offset does not affect the exponent. The periodic comparison fails since the correction tends to minus infinity with small successive differences. Reversing the perturbation to −c k^β with c<1/log 54 preserves monotonicity and reverses the large excursions. This external control isolates why monotonicity, bounded jumps and even arbitrary inverse-log precision in the slope cannot settle the digit inequality. The open information is the cancellation among the actual prime-power jumps.

## T34. A shorter window, even with an unknown initial phase offset

If Θζ>1/2 then for every fixed small ε>0 and all large J the interval

    [J,J+J/log log J]

contains at least J^(2Θζ−1−ε) mismatches with 0110 and at least as many agreements. It also contains ≥J^(1−ε) sites with |D_j|>Q_j. Thus testing the exact period on even these sparse short windows suffices. The argument handles an unknown additive multiple in the decoded floor using two extra annihilating shifts.

Set R(x)=ψ(x)−2ψ(x/2). Its Mellin transform is −(ζ'/ζ)(s)(1−2^(1−s))/s in Re s>1 initially. Choose 1/2<β₀<Θζ as close to the edge as needed. Inside the window choose a subinterval of length at least J/(4 log log J) that lies strictly inside one dyadic block, so Q_j is affine in j there. In coordinates x=2j² this contains a log interval of length ≫1/log log J around log X with X comparable to J². Use T8d on R at a starting point interior to that interval, taking the support width w=(log X)^(−α) as there. The smoothed inversion remains valid for the step function R because Mellin inversion is applied after convolution with the continuous density of the repeated uniforms. The logarithmic derivative bounds hold by T22b.

Add two factors (exp(ls)−exp(lλ))/3 for λ=0,1/2 to the low factors in T8d with the same small l, reserving extra room in w if necessary. Their variation is ≤1 and each costs at most a polynomial in log X in inverse modulus at the retained pole. The pole is simple. Thus for any real A,B the resulting complex measure of variation ≤1 tests

    R(X exp v) − A − B√(X exp v)

to modulus ≥X^β₀ eventually, uniformly in A,B, by exact cancellation of the two added modes. Constants can be enlarged by first choosing an intermediate β nearer Θζ. In particular subtract C log(54) times the affine interpolation of Q at j=√(X exp v/2), for C the value of D_j/Q_j at the first integer of the selected subinterval. By T27a the continuous R differs from log(54)D_{floor(j)} by O(J). The extra interpolation error on replacing Q by its sampled value costs O(|C| log³ J)=O(J), since |D_j|≤2j². We conclude that D_j/Q_j varies by at least c J^(2β₀−1)/log³ J there. As the integer correction in T32b has steps of size at most one, both parities occur at least a constant times this many times. Taking β₀ close enough gives the mismatch and agreement assertion.

For the absolute threshold take A=B=0. The smoothing density is bounded by O(1/w), since convolution with all remaining factors costs at most their total variation one and the first uniform has length comparable with w. As |R(x)|≪_η X^(Θζ+η) here, the forced integral implies log measure ≫w X^(β₀−Θζ−η) with |R|≥X^β₀/2. Each square cell occupies O(1/J) in log measure. T27a again transfers these values with O(J) cost, giving the second assertion by choosing β₀,η appropriately.

## T35. Two-step rule with no phase reference

In the same window compare f_j with f_{j−2}, whenever both sites lie in the window. Call equality a defect. On RH there are eventually no defects. Above the critical edge the number of defects is at least J^(2Θζ−1−ε) for every small fixed ε and all sufficiently large J.

In fact assign each defect sign +1 if both adjacent transitions change bit, and −1 if neither does. Nondefects have signed value zero. On either parity sum the signed values over consecutive sites of that parity within the window. Define L_J as the maximum absolute sum over all such segments and both parities, including the empty segment. Then

    lim log(1+L_J)/log J = 2Θζ−1.

Indeed each signed value is d_j−d_{j−2}−1 for large j, so the sums telescope into differences of the correction d_j−floor(j/2). Its absolute value is O_η(1+J^(2Θζ−1+η)) by T15b. The T34 lower span persists on either parity to within two since adjacent corrections differ by at most one. This gives the exponent and the defect lower bound. In particular subpower many two-step defects along any unbounded sequence of these short windows suffice for RH. This uses only the bit comparisons, with no global starting value or phase.

### Open arithmetic step for the shortest test

From actual integer lcm growth, bound either the signed span L_J or the total number of two-step defects by J^o(1) on an unbounded sequence of windows. The present work establishes the exact consequences of such control. It leaves its derivation open.

## T36. Finite phase check and a large-index control

Using the retained digit rows from T29, phase.py formed the new f_j. All 1022 available two-step comparisons were complements. The first 16 bits were 0110011001100110. The first samples have little power to discriminate a large-index phenomenon because Q_j includes a log-cubed scale.

For an independent integer sensitivity control replace b_k by floor(k/4)+floor(k^(7/8)/8). This variant of T33 uses a different slope and can have two jumps at one site. Three nested integer square roots of k^7 give the numerator before division by 8. At even endpoints J=2^a and 17J/16 the change of correction d_j−floor(j/2) was

| a | change |
|---:|---:|
|40|0|
|80|−31664808|
|120|−10331536511892745|
|160|−4735944554542414238102569|

These are endpoint differences only. In the first row both corrections were −6, so zero difference there gives no count of intermediate events. The other rows illustrate the increasing resolution of the phase comparison for a known power perturbation. The control does not use the prime-power row.

## Conclusion and remaining arithmetic step

The paired energy and the digit walk give two ways to read the same exponent. The universal peak describes the largest intermediate energy. Its location and leading coefficient are already fixed by the arithmetic through 14. The smaller differences between histories retain information about the zeta zeros.

For the shortest route, T27 gives exact decoding, T28 gives the linear threshold, and T30 explains the limitation of using the observed minimum as a guide. The unresolved step is to derive

    ∑_{j=1}^J (2a_j−j)² ≤ 2J

for arbitrarily large J directly from the lcm digit row, where a_j counts changes of the T27 bit. The first 1024 steps give the parity minimum. T30 implies that the long-run energy must rise above that minimum. T33 shows why a bound on the slope of the digit count alone cannot close the argument.

## Evidence and reproduction

The run identifier is 20261226T063656Z. All paths below are relative to this peer directory. The copied calculator samcalc_v3_0.py is byte-identical by SHA-256 to ../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/samcalc_v3_0.py. Its digest is 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. The execution interfaces are documented in ../../reading/00a_NATIVE_ENGINE.md and ../../reading/00b_CAPABILITY_MENU.md. Mounted arithmetic text is ../../reading/text/04_SAM_Native_Arithmetic_Foundations_20261224_rev3.pdf.txt. READING_NOTES.md indexes the other mounted volumes.

| Section | Script | Retained outputs |
|---|---|---|
|T4|prefix.py|prefix.tsv, prefix.log, peak.json|
|T12|profile.py, endpoints.py, evaluate.py|C.tsv, profile.log, root0.json, root1.json, sign0.json, sign1.json|
|T13|universal.py|universal.log|
|T21|gains.py|gains.tsv, gains.log|
|T23|lcmtest.py|lcmtest.log, margin.json|
|T26|digits.py|digits.tsv, digits.err|
|T29|onebit.py|onebit.tsv, onebit.log|
|T36|phase.py|phase.log|

The scripts use Python 3 and the local calculator. Standard output supplies the named log except that digits.py writes the data to standard output, with stderr in digits.err. Evaluate the endpoint source before its evaluation wrapper. Phase analysis reads the existing onebit.tsv. The native menu has no bulk prime-mask, digital-prefix or weighted lcm sweep. These are assembled from the local exact calculator and integer operations, with Duck logarithmic evaluations retained separately.

The six submitted Duck 2.3.5 / core 0.11.3 tasks used controller G6_03. Every return has status COMPLETED. None was declared as a control, so there is no control_outcome field. T31, T33 and T36 describe mathematical controls. The text views from ./native show carry a bookkeeping footer after the JSON object. A whole-file JSON parse of that text encountered the footer. The records below use the full returned JSON files, copied unchanged from the run's native_returns directory.

| Submitted payload | Text view | Full native evidence | Receipt SHA-256 |
|---|---|---|---|
| margin.submitted.json | margin.return | native_evidence/THREE_LCMMARGIN.json | 6756592cdafa437f22f71bda45d0c6ffa12ada0d890e342f5cabd56172f248b6 |
| peak.submitted.json | peak.return | native_evidence/THREE_PREFIX1.json | 01ef3b52b704353d15c9d5f47d387de725b8993365d963d770366977ebc6e414 |
| root0.submitted.json | root0.return | native_evidence/THREE_ROOT0.json | 10a6ba613435511b3db75b4b45372614aa9002fb6985ef304b1d5a7fcd60d536 |
| root1.submitted.json | root1.return | native_evidence/THREE_ROOT1.json | 1998bc95d3874923a05d3d8391d3348f67e6f0bf425caa939049c73f6d8dd1fc |
| sign0.submitted.json | sign0.return | native_evidence/THREE_SIGN0.json | 14a46cdba0358387a171dda9dab12cc168fa0790399a321c42ccdfd12b644ebb |
| sign1.submitted.json | sign1.return | native_evidence/THREE_SIGN1.json | 132619512ba9f6a16a1dd35faefc84cda9f1a5fba6b3eb1efbcb6959ac7951bf |

The source binding uses campaign 20261226T063656Z and target digest 8135b656c3e5823fd176666bb30941dc28cb22d933888ca1794445d39968bdb7. Shared mathematical handoffs are in outbox.jsonl. The nearest-pole exchange is in ../ONE/outbox.jsonl, lines 1–3. T19c refers to ../TWO/REPORT.md §T21 and ../FOUR/REPORT.md §F22. The analytic references to the classical functional equation, Hadamard factorization and standard integral identities are theorem dependencies, without any assumption of an external RH result.

