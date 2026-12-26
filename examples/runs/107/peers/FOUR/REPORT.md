# FOUR | A simultaneous prime path and integer tests for signed recovery

**Run 107 · 20261226T063656Z. Independent arithmetic closure remains open.** The signed overlap has a sharp transition, and the transition can be read from a pair of roots of a finite polynomial. Two integer tests have fixed inequalities and sharp growth alternatives. F43 gives an exact algorithm for the larger grid. The missing step is an arithmetic bound on an unbounded family.

### Shortest route through this report

* **F47–48** give the shortest stand-alone reduction. For each fixed integer w≥2 let R grow, l=wR, X=2^(l+floor√R) and D=X⁴. At each n≤X let b be the largest integer with X b^R≤n D^R. Sum A=Σ μ(n)(D−b)^l and B=wΣ μ(n)b(D−b)^(l−1). Ordinary RH is equivalent to A²+B²<X D^(2l) for arbitrarily large w with arbitrarily large R at each such w. The second component distinguishes the phases when the first component cancels. F49 explains why small w alone can conceal the issue even without the signs.
* **F40–44** give a one-parameter alternative. At integer m≥2 use X=m^(m²), k=m³. Write Z=X^(2k+1) and A_j=Σ_{jn≤X} μ(n)m^ω(n)(X−jn)^k. The test is Z+Σ_{j=1}^X A_j² < 2^(m²)Z. An unbounded sequence of passes suffices. At the critical abscissa the log ratio to Z divided by m² tends to an explicit function of log X/(m² log m). Outside it this normalized log diverges. F43 evaluates the integer inequality by grouping floor quotients. The largest finite grid here had X=1,073,741,824 and 65,535 distinct quotients.
* **F1–7 and F10–11** concern exactly the path in reading 04 §13. If Θ is the supremum of the real parts of nontrivial zeta zeros, the transition in t=1−X^(−α) occurs at α=1−Θ. At every fixed intermediate weight the energy exponent is one. The endpoint recovery is essential. **F15–26** show that either sign of the real displacement of the terminal root pair has shell exponent Θ after multiplying by the cutoff. This holds even if the pairing changes between shells.
* **F27–39** separate integer and noninteger weights, prove a four-root signature of primes, and identify the effect of smoothing at growing integer weights. **F45–47** explain how to retain one sign at sparse sample sites. Numeric controls and their limitations appear in F8, F12–14, F42–44 and F49–50.

### Dependencies and conventions

Here ω(n) counts distinct prime factors, μ is the ordinary Möbius function, and L=log X unless another scale is specified. The squared norm ||V||²_X is ∫₁^X |V(x)|²dx/x². The nontrivial zeros have real parts symmetric about 1/2 by the zeta functional equation, so Θ=1/2 is equivalent to ordinary RH. The standard analytic tools used below include Euler products, Mellin and Fourier inversion, gamma identities, contour integration, Jensen, Harnack, Cauchy and elementary polynomial inequalities. The ordinary and paired endpoint energy growth law used in F3–7 is reading 04 §§9–10, including its uniform pairing comparison. F23–26, F36, F38–39 and F51 use the elementary strip argument in this run's TWO T21. F35 adapts TWO T25–26. F45 uses the summable-shift estimate of THREE T8a. F47–48 need none of those same-run results. The analytic basis immediately before F47 supplies the zeta facts used in that reduction. No completed tensor or theta-lift exclusion, Schanuel premise or assumption of simplicity is used. Where Θ=1/2 is analyzed, the complementary branch is kept separate.

Finite tests are in the peer directory alongside RESULTS_INDEX.md. The index status “Unconditional” for a dichotomy or equivalence applies to the full implication pair. It does not assert which alternative holds.

Run 107, 20261226T063656Z. Reading 04 (../../reading/text/04_SAM_Native_Arithmetic_Foundations_20261224_rev3.pdf.txt), §13 equation (23), varies a common weight t. For the ordinary version write V_t(x)=Σ_{n≤x} μ(n)t^{ω(n)}, E_X(t)=1+∫₁^X V_t(y)²dy/y². For the paired version use §5 support, deleting 2,3 and words containing both members of any pair. The question is how the overlap integral reaches the endpoint t=1.

## F1 | Interior obstruction

For each fixed 0<t<1 and either support, limsup log E_X(t)/log X=1. The upper bound follows from |V_t(x)|≤x. If the limsup were smaller then E_X(t)≪X^{1−δ} for some δ>0. Cauchy–Schwarz on each dyadic interval gives absolute locally uniform convergence of s∫₁^∞ V_t(x)x^(−s−1)dx for Re s>1−δ/2. Indeed the block at Y costs O_s(Y^(1−δ/2−Re s)). This continues the Dirichlet series through 1.

For real s>1 it equals ζ(s)^(−t) H_t(s). In the ordinary case H has factors (1−tp^(−s))/(1−p^(−s))^t. In the paired case combine denominators in pairs with numerator 1−t(p^(−s)+q^(−s)), and include inverse denominator factors at 2,3. All factors are positive near 1 on the real axis, and the paired log errors are O(p^(−2s)+q^(−2s)), summable uniformly there. Hence H_t(1)>0 and the series behaves as H_t(1)(s−1)^t. This contradicts analyticity. The argument uses a fixed pairing throughout.

Thus on a subsequence the integrated normalized overlap up to any fixed interior t costs −(1/2+o(1))log X by the derivative identity of §13. A successful estimate must retain recovery near the terminal weight.

## F2 | Gamma moments give full interior growth

Let L=log X. For a summatory function W put
A_k(W)=∫₁^∞ W(x)x^(−3)(log x)^k dx/k!.
This is the z^k coefficient of the Dirichlet series divided by s at s=2−z. For V_t the generating function is

    (1−z)^t B(t,z),   B=H_t(s) ((s−1)ζ(s))^(−t)/s.

B is holomorphic for |z|<1+η for some η>0 and t in a complex neighborhood of [0,1]. Indeed ζ(s)=s/(s−1)−s∫₁^∞ {x}x^(−s−1)dx gives continuation. The closed unit disk contains only points with Re s>1 apart from s=1, so the pole-removed factor is zero-free there by the absolutely convergent Euler product and residue one. Compactness enlarges this disk slightly. H converges normally by the quadratic estimate of F1, uniformly over pairings, with B(t,1) bounded above and below by positive constants for real t. Complex powers use logs real on the positive real axis.

Uniformly on a small complex disk around each fixed t in [0,1],

    A_k(V_t)=k^(−1−t) [B(t,1)/Γ(−t)+O(1/k)].

Indeed the binomial coefficient of (1−z)^t is Γ(k−t)/(Γ(k+1)Γ(−t)), continued at integer t. Stirling gives the indicated remainder. Convolve with exponentially decaying Taylor coefficients of B, using (1−j/k)^(−1−t)=1+O(j/k) for j≤k/2 and exponential decay beyond. The bracket error is holomorphic with each fixed derivative O(1/k) on smaller disks by Cauchy.

For W=V_t or any fixed derivative at real t=1, |W(x)|≤C x(1+log x)^m for derivative order m. In u=log x, the absolute moment is bounded by the expectation of C(1+u)^m under density e^(−u)u^k/k!. For k=floor(aL), 0<a<1, the portion outside [(a−h)L,(a+h)L], 0<h<min(a,1−a), is O(X^(−c)) for c>0. Apply exponential Markov bounds using (1−λ)^(−k−1) at both signs of small λ, absorbing polynomial factors by differentiation. Inside, Cauchy–Schwarz bounds the moment by X^(−(a−h)/2)||W||_X, since the density is at most one and integrates to one, and the squared norm integrates |W(e^u)|²e^(−u)du.

Consequently E_X(t)=X^(1+o(1)) for each fixed 0<t<1, uniformly even for pairing changes with X. Take a−h arbitrarily close to 1. The same exponent holds for each fixed positive derivative order j at 1 since

    k² A_k(∂^j V_1)=P_j(log k)+O((1+log k)^j/k),

where P_j has degree j−1 and leading coefficient j(−1)^(j−1)B(1,1), from the simple zero of 1/Γ(−t). Here ∂^j V_1 denotes differentiation before setting t=1. In contrast A_k(V_1)=O((1+η/2)^(−k)) by analyticity.

## F3 | Arbitrary subtraction of finitely many endpoint derivatives

For fixed m≥1 and any pairing or ordinary support define

    R_X=1+min_{c∈R^m} ||V_1−Σ_{j=1}^m c_j ∂^j V_1||²_X.

Then log R_X/log X → 2Θ_ζ−1 using the unprojected growth law in reading 04 §§9–10 (ordinary and paired). In particular the sparse subsequence criterion survives even unrestricted choices of c. No off-line exclusion theorem is used.

Proof. Choose distinct a_i in (3/4,7/8), h=1/16 and k_i=floor(a_i L). Multiply the m moment rows by k_i². The derivative matrix has determinant bounded away from zero: the polynomial matrix from F2 has Vandermonde determinant in log k_i times the leading coefficients, and the errors times any fixed power of log L tend to zero. Thus its inverse costs at most a fixed power of log L. Truncating the rows to the indicated bands changes entries by O(X^(−c)) after decreasing c. Apply those rows to the least squares residual. F2 yields, for some fixed b>0,

    |c| ≪ X^(−b) + X^(−1/3) √R_X.

Indeed (3/4−1/16)/2>1/3. A power saving in R_X thus implies one in c provided its exponent is below 2/3. More generally choose a_i close enough to 1 and h small enough to replace 1/3 by any β<1/2, with b depending on β.

Put d=2Θ_ζ−1. If R_X≤X^r on a subsequence with 0≤r<d, choose β>r/2. Then |c|≪X^(−b') for b'>0. For d=1 the triangle inequality immediately contradicts the unprojected exponent 1. For d<1 use the prefix Y=X^a, r/d<a<1. There ||V_1||_Y= X^(ad/2+o(1)), so by the triangle inequality and F2,

    |c| ≥ X^(−a(1−d)/2+o(1)).

On the full interval F2's derivative matrix with bands arbitrarily near 1 gives ||Σ c_j ∂^j V_1||_X ≥ |c| X^(1/2−o(1)) by taking each fixed β<1/2 and using the truncated rows alone. Thus |c|≤X^((d−1)/2+o(1)), contradicting the prefix lower bound. Upper bounds follow by c=0. For d=0 use R_X≥1.

## F4 | Moving weight phase diagram

Uniformly for t∈[1/2,1], allowing a fresh pairing at each X,

    E_X(t)=X^o(1) [X^d + X(1−t)²].

Here X^o(1) denotes two-sided subpower comparison. For t→1, write W=(V_t−V_1)/(t−1), using the derivative at equality. The bound |W(x)|≪x(1+log x) gives the upper estimate. In F2 the bracket vanishes at 1 up to exponentially small terms. More explicitly subtract A_k(V_1) inside the bracket by subtracting k^(1+t)A_k(V_1). The new error is exactly zero at 1 with derivative O(1/k), so

    A_k(W)=k^(−1−t) [B(t,1)/((t−1)Γ(−t))+O(1/k)].

Compactness gives a uniform positive lower bound on the main bracket for the entire half interval. Thus ||W||_X=X^(1/2+o(1)), and the one-column argument of F3 applies unchanged, including d=1. This gives the lower bound X^(d−o(1)). Also (1−t)||W||_X≤√E_X(t)+√E_X(1), giving the claimed second term using the first lower bound. In particular t=1−X^(−α), α>0, has limiting exponent max(d,1−2α). The crossover is α=1−Θ_ζ.

## F5 | Overlap budget by terminal width

Write I_X[u,v] for reading 04 (23) restricted to [u,v]. The inverse-operator error there is uniform on subintervals: each prime or pair L contributes ≤||L||²/(1−||L||), and the total is O(log log(3X)). Thus for α>0

    I_X[1−X^(−α),1]/log X → max(1−Θ_ζ−α,0).

This follows by taking half the difference of the two log energies. Also I_X[0,1/2]/log X→−1/2 since V_0=1. Consequently under RH the terminal recovery between widths X^(−α) and X^(−β), 0<α<β<1/2, is (β−α+o(1))log X. An independent derivation of this last law for all such intervals would suffice by F5. The missing lower bound is on signed recovery in those intervals.

## F6 | A pointwise step in the signed overlap

Let J_X(t) be the integrand in (23), δ=X^(−α), α>0, a*=1−Θ_ζ. Uniformly on compact α intervals away from a*,

    δ J_X(1−δ) → 1 for α<a*, and → 0 for α>a*.

In fact in the first case the error is O(X^(−min(α,a*−α)+o(1))) and in the second the value is O(X^(−(α−a*)+o(1))). To see this augment V_t by a constant coordinate 1, writing U(t), so E=||U||². Write D=U'(1). Then ||D||=X^(1/2+o(1)), and the second derivative bound by termwise summation is O(√X log²(2X)). Hence U(1−δ)=U(1)−δD+O(δ²√X log²(2X)), and U'(1−δ)=D+O(δ√X log²(2X)). The integrand equals −⟨U,U'⟩/E+O(log log(3X)). Below the transition ||U+δU'||/||U|| gives the claimed error after adding the inverse-operator error. Above it use δ||U'||/||U||. This replaces integration by one overlap evaluation per cutoff at each tested exponent. It suffices to find α increasing to 1/2 with limsup δJ_X(1−δ)>0 for each.

## F7 | A conjugate pair in a rational polynomial

For integer X continue E_X(t) as the polynomial of ordinary squares, without complex conjugation. Its coefficients are rational since the interval weights are 1/(n(n+1)). Let r_X denote the distance from 1 to its nearest complex root. Then

    r_X = X^(Θ_ζ−1+o(1)).

Indeed on any circle |z|=X^(−α) centered in the displacement z=t−1, α>a*, E_X(1+z) is uniformly E_X(1)(1+o(1)). For 0<α<a* it is uniformly z²||D||²(1+o(1)). Both follow by the Taylor argument of F6, valid for complex z since (1+|z|)^ω(n) is bounded on the stated disks. By Rouché the counts are respectively zero and two. For a*=0 the upper estimate follows from the degree N≤2 log₂X and E_X(0)≤2: if all roots lie farther than 2, then E_X(0)/E_X(1)≥(1−1/r_X)^N by factorization, forcing r_X=O(1) since E_X(1)=X^(1+o(1)). For large X this polynomial is nonconstant by the nonzero prime terms. Real roots are excluded by the added 1. Hence for a*>0 the two roots near 1 form a single simple conjugate pair, and every other root is outside every fixed power-shrinking disk eventually (for larger disks use any exponent smaller than a*). RH is equivalent to finding a root at distance ≤X^(−1/2+o(1)) on an unbounded sequence.

## F8 | Exact finite diagnostic and source trail

Run 104 (duck_run_20261226T015207Z) FOUR REPORT.md on Fourier conditioning, Run 105 (duck_run_20261226T034032Z) FOUR REPORT.md on sparse response, and Run 106 (duck_run_20261226T051356Z) FOUR REPORT.md manuscript index point to readings 21,23,24. The connection is measurement design and conditioning of the derivative columns. No inverse theorem is needed here. The arithmetic definitions come from reading 04 §§5–13. Reading 05 in this mount is the clock derivation. No Schanuel assumption enters.

The native menu has no direct prime weight derivative sweep. The retained calculator is ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/samcalc_v3_0.py copied verbatim, SHA-256 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. path_check.py uses the retained Run 105 peers/FOUR/samcalc_v3_0.py sieve and exact fractional accumulation. path.log gives n,t,V,V',ΣV²,ΣVV',ΣV'²,det for unweighted prefixes at 256,4096,65536,262144. This diagnostic uses counting measure. At 256 and t=1/2 the derivative is 15/4 as in §13. At t=1 the Gram determinant is 140407222. Duck 2.3.5 core 0.11.3 FOUR_GRAM256 returned COMPLETED with EXACT_LOG_EXPRESSION for log(140407222). The native task preserves the supplied determinant in symbolic form. The determinant computation is in the calculator script. No native controls submitted.

## F9 | Independent closure and the next arithmetic step

The exact gap can be stated in any one of three ways. It suffices to establish **one**.

1. In F6, for α increasing to 1/2 from below, show limsup X^(−α) J_X(1−X^(−α))>0 for each such α. The sign must survive normalization by the actual energy.
2. In F41, establish N<2^(m²)Z at X=m^(m²) for unbounded m. F43 changes this to a finite quotient recurrence, with a right side of the convolution supported on powerful integers.
3. In F48, establish the stated two-sum inequality with the nested unbounded quantifiers. The forward implication under Θ=1/2 cannot itself supply this arithmetic input.

The second formulation offers a concrete next arithmetic calculation. Its power-sum blocks retain exact integer signs, and only the powerful inputs and m inverse summations enter. The current shortcut reduces the cost of evaluating an instance. A bound uniform in m for those inverse steps is still needed. F42 and F49 show exactly where taking absolute coefficients or retaining only small parameters loses the distinction.

## F10 | Uniform expansion in a complex neighborhood of the path

Here are details for both supports, including pairings varying with X. They give finer scales at the two ends. Put B₀(t)=H_t(1)/Γ(−t). For t at distance at most 1/8 from [0,1], l=log x and large x,

    V_t(x) = x l^(−1−t) [B₀(t)+O(1/l)].

The bracket remainder is holomorphic in t. At t=1 we also have V_1(x)≪x exp(−c l^(1/11)). All constants are uniform in the pairing.

### Contour details

First record a narrow strip bound directly. For |v| large, h=log |v|, σ≥1−1/h, σ≤2, the sum through N=floor(|v|²), plus N^(1−s)/(s−1) and the integral −s∫_N^∞ {y} y^(−s−1)dy, gives ζ(s)=O(h), ζ'(s)=O(h²) at s=σ+iv by absolute bounds. The Euler log and 3+4cos u+cos(2u)≥0 give

    ζ(σ)^3 |ζ(σ+iv)|^4 |ζ(σ+2iv)| ≥ 1   (σ>1).

This excludes zeros on Re s=1 away from 1 by taking σ down to 1 at each fixed v≠0. At σ=1+h^(−10) it yields |ζ(σ+iv)|≫h^(−31/4). The variation over to 1−h^(−10) is O(h^(−8)), smaller. Thus in that range the horizontal log variation is O(h^(−1/4)) by integrating ζ'/ζ. At the right end |log ζ|≤log ζ(σ)=O(log h) by its Euler series, also valid farther right. Together with compactness at bounded heights, this gives a zero-free rectangle to the right of 1−b/(log T)^10 up to height T for some b>0, with ζ(s)^(−t) bounded by a fixed power of log T away from a fixed disk about 1. Take the branch from the right, slitting from 1 leftward. Near 1 use (s−1)^t B(t,2−s) for the series divided by s. The H factors are uniformly bounded on Re s≥3/4, by quadratic convergence (finitely many small factors require only upper bounds).

For half-integer x apply truncated Perron on Re s=1+1/l to T=exp(l^(1/11)). The coefficients have modulus ≤τ(n), the divisor count, since |t|≤2. The truncation error is O(x l²/T+√x): outside [x/2,2x] use ζ(1+1/l)², inside sum min(1,Cx/(T|x−n|)) over dyadic distances starting at x/T. An interval of length u inside this range has divisor sum O(u log x+√x) by counting divisors up to √(2x) and their partners. The Perron kernel estimate follows by integrating the infinite vertical kernel tail by parts when T|log(x/n)|≥1 and bounding the symmetric truncated integral directly otherwise.

Shift left to 1−b/(log T)^10. The horizontal segments cost O(x(log T)^C/T), the left edge O(x exp(−b l^(1/11))(log T)^C), including near the slit where |s−1|≥b/(log T)^10 on that edge. The small circle at 1 vanishes since Re t>−1. The two banks give

    −x sin(πt)/π ∫₀^{b/(log T)^10} e^(−lu) u^t B(t,1+u) du.

Replace B by B(t,1)+O(u) by uniform analyticity, extend the main integral to infinity and apply the gamma reflection identity. This gives the asserted expansion and the stronger integer estimate since the bank term vanishes exactly at t=1. Half-integer replacement preserves V and changes the displayed main term by O(1) for large x.

## F11 | All roots approaching the real unit interval

Use the bilinear polynomial extension of F7. F10 implies uniformly in the complex tube there

    L^(2+2t) E_X(t)/X = B₀(t)^2 + O(1/L).

Indeed x≤√X contributes negligibly by the divisor majorant, and above √X replace (L/log x)^(2+2t) by 1+O(log(X/x)/L) under dx/X. In this tube H_t(1) is bounded away from zero uniformly since |t|≤9/8 and the biggest single reciprocal is 1/2, the biggest allowed pair sum 1/5+1/7. Consequently exactly two roots approach 0 and exactly two approach 1, with no others in the tube eventually, by Rouché on fixed small circles and the lower bound elsewhere. This includes Θ_ζ=1. Each is simple since roots come in nonreal conjugate pairs.

For j=0,1 set A=U(j), D=U'(j), r=||A||/||D||, γ=⟨A,D⟩/(||A|| ||D||). Differentiating F10 by Cauchy's formula on fixed smaller disks in the bracket gives

    ||D|| ~ |B₀'(j)| √X/L^(1+j),    B₀'(0)=−1,   B₀'(1)=H_1(1).

Here the log log x from differentiating the prefactor costs O(log log x/log x) inside the bracket at a zero. The norm computation uses the same split as above. Both r vanish faster than any negative power of L by F10 and ||U(0)||²=2−1/X. For |w|≤2 Taylor's formula yields

    E_X(j+rw)/||A||²=1+2γw+w²+O(r L^C).

Indeed the second derivative of U in this tiny disk is O(√X L^C) by termwise bounds. The limiting quadratic roots have modulus 1 even if γ tends to ±1. On |w|=1±ε the modulus is at least ε². Hence both distances from j are r(1+o(1)), uniformly. At zero ⟨A,D⟩=O(L) since |V'_0(x)|≤x. Thus the roots near zero are

    t=±i (√2+o(1)) L/√X + o(L/√X),

while the pair near 1 has common radius

    r₁ ~ L² √E_X(1)/(H_1(1) √X).

The ratio of terminal to initial root distances is therefore asymptotic to L √E_X(1)/(√2 H_1(1)). An unbounded sequence of subpower ratios suffices for RH. This comparison uses only roots of finite positive-on-real rational polynomials. It also gives a finite-scale normalization for F6.

## F12–14 | Certified finite root distances

The menu and samcalc scalar root routine do not supply a disk count for uncertain real polynomial coefficients. disks.py and paired.py use the retained samcalc_v3_0.py sieves and an integer interval implementation. For each n<X store the unsigned counts by squarefree factor number after exclusions, convolve them with themselves, and add with interval weight [floor(S/(n(n+1))),floor(S/(n(n+1)))+1]/S, S=2^384. Apply alternating signs by total degree. Shift the polynomial to 0 or 1 and scale the variable by the trial radius. Counts use the following recursion.

For f of degree m with real coefficients a_i, take g=(a_m f−a_0 z^m f(1/z))/z. If |a_m|≠|a_0| then g has degree m−1. A unit-circle zero of f would persist in g. Induct from a nonzero constant, so all certified steps exclude boundary roots. On the circle f and its reversal have equal modulus. Rouché gives N(f)=1+N(g) when the leading coefficient dominates and N(f)=m−1−N(g) otherwise. The interval code rescales by positive powers of two with outward rounding, returning unresolved on a sign ambiguity. At both bracketing radii all counts resolved.

Each table entry k denotes distance strictly between k/10^10 and (k+1)/10^10. The counts at these radii are zero and two in every case.

|X|ordinary 0|ordinary 1|consecutive pairs 0|consecutive pairs 1|
|---:|---:|---:|---:|---:|
|256|3301972583|6310907865|3898502417|10356821934|
|4096|1324842658|3880052943|1379170255|5312245679|
|65536|483572334|2459616655|486889158|1974255518|
|262144|281088447|1900548914|281791302|1376294037|
|1048576|160178899|1422330694|160316908|998475136|

The initial radius-one bracket in disks.py failed at the first paired terminal disk. paired.py retained the initial counts and doubled the upper radius if empty. For the five paired rows the degree sequence is 4,6,8,8,10 and unit disk counts about (0,1) are (2,0),(2,2),(2,2),(4,2),(4,4). Thus the first failure is explained by a distance exceeding one. No native control was involved.

## F15 | Real stationary point and reversal of the derivative weighting

There is a unique stationary point b_X of E_X(t) in |t−1|≤L^(−10) for large X. It is a strict minimum. Set M=V_1 and D=V'_1 as functions of x, and

    F(X)=∫₁^X M(x) D(x) dx/x²,    G(X)=∫₁^X M(x) dx/x.

Then

    b_X−1 = −F(X) L⁴/(H_1(1)² X) (1+o(1)).

Indeed the derivative at 1 is 2F. By F10 the norm of M is O(√X exp(−c L^(1/11))) after decreasing c. F11 gives E''(1)~2 H_1(1)² X/L⁴ since the other term pairs M with V''_1. On the stated interval the third derivative is O(X L³) by the finite word bound. Thus the second derivative stays uniformly asymptotic and the first derivative changes sign. The mean value formula also covers F=0 exactly.

On any interval [Y,Z]⊂[Y,2Y] for sufficiently large Y the variation of x/D(x) is O(log⁵ Y). In fact D(x)~H_1(1)x/log²x by F10 and its jumps are bounded by log₂ x. Between jumps integrate 1/D and at jumps sum x|ΔD|/|D_+D_-|. The reciprocal weight D/x has variation O(log Y) by the same calculation. Consequently the oscillations of F and G (supremum minus infimum on the interval) bound one another within O(log⁵ Y), by Stieltjes integration by parts in dG=(x/D)dF and dF=(D/x)dG. The pairing is held fixed within each comparison. This inversion retains signs in the integrals but controls two-sided oscillation.

## F16 | Stationary displacement exponent on every logarithmic shell

For fixed 0<λ<1 on either support (a fresh pairing is allowed per shell),

    max_{X^λ≤n≤X, n integer} n |b_n−1| = X^(Θ_ζ+o(1)).

Upper bound by F15, Cauchy–Schwarz and the energy law. For the lower bound the following argument is included to make the pole dependence explicit. The Mellin transform of G is H_1(s)/(s² ζ(s)), initially for Re s>1, writing H_1(s) for H_t(s) at t=1. The factor H_1 is holomorphic and nonvanishing in Re s>1/2 by absolute quadratic convergence and 1/√5+1/√7<1. It and its reciprocal are uniformly bounded on compact subsets, including for varying pairings.

When Θ>1/2 choose any zero ρ of real part θ>1/2. Center at A+iv for a large fixed A, taking v close to Im ρ so the nearest pole inside radius A−1/2 is unique. Indeed only finitely many poles compete and their bisectors cut this vertical segment at finitely many points (take A>2). Put R=A−θ. The nearest distance r obeys r≤sqrt(R²+1). For k=floor(a R log X) with λ<a<1, the Taylor coefficient of the transform in the leftward variable has modulus ≫ r^(−k) by expanding the principal part, with leading power k^(m−1) for multiplicity m. The leading coefficient is bounded away from zero by the H bounds, and the remainder is uniformly exponentially smaller after subtraction on a slightly larger disk.

This coefficient equals ∫₀^∞ G(e^u)e^(−(A+iv)u)u^k du/k!. Since |G(e^u)|≤e^u, tails outside [λL,L] are bounded by (A−1)^(−k−1) times gamma tails of rate A−1. For large A the mean divided by L tends to a as A grows, so the relative tail is exp(−c k) with c>0 independent of large A by the exponential moment argument of F2. Since r/(A−1)→1 the tails are negligible. Inside the shell the bound is A^(−k−1) sup |G|. Thus sup |G|≫(A/r)^k. Letting A grow, the lower exponent approaches at least aθ. To apply this to oscillations subtract G(X^λ) on the shell, bounding that constant by X^(λΘ+o(1)) via Cauchy–Schwarz and the growth law. Take a and θ sufficiently close to 1 and Θ respectively to beat this. Sum the F15 comparison over O(L) dyadic pieces. Integer endpoints suffice since F is monotone between consecutive integers and end discrepancies are O(L). This gives the stated lower exponent for Θ>1/2.

### Boundary case and support distinction

For ordinary support at Θ=1/2 the same argument works around a critical-line zero, using an isolating disk extending into Re s>0, since H=1 there. For arbitrary pairings quadratic convergence alone does not continue H through that line. The pole calculation alone supplies the upper bound in the paired boundary case. F17–19 below supply the matching lower bound without continuing H across the line. For either support the bound X^(1/2+o(1)) along arbitrarily sparse shells suffices for RH. The stationary-point test requires only the one real derivative, with F15 providing the exact comparison. The gamma shell method connects to ONE's displaced Taylor observations and THREE's shell method (peer notes in this run).

## F17 | Critical-line scaling for arbitrary varying pairings

This resolves the boundary case left in F16. In this section take Θ=1/2 as the remaining case of the dichotomy, and fix a critical-line zero ρ of multiplicity m≥1. No simplicity assumption. Let L→∞, allow the pairing to vary with L. For z in the right half-plane write s=ρ+z/L. On a subsequence we have locally uniformly

    H_1(s)/H_1(ρ+1/L) → exp ∫₀^∞ k(u)(e^(−zu)−e^(−u)) du/u,   |k|≤1/2.

Indeed log H_1(s) is −Σ_pairs (pq)^(−s) plus a uniformly bounded remainder with bounded first derivative locally up to Re s=1/2. For this, expand each log numerator and subtract the two single-prime logs. Cubic and higher terms are summable with their log weights (use (a+b)^3≤4(a³+b³), absorbing logarithms on mixed terms by decreasing the real part slightly). The two omitted primes contribute smooth bounded terms. All logs use the convergent power series. In particular at Re s=1/2+1/L the modulus of H_1 and its reciprocal are O(√L), since Σ(pq)^(−σ)≤(1/2)Σ p^(−2σ) and log ζ(1+2/L)=log L+O(1).

Consider the complex measure putting −(pq)^(−ρ) at u=log(pq)/L. On compact subintervals of (0,∞) its limiting variation is dominated by du/(2u). For pairs with |log(p/q)|>√L the smaller prime pays O(e^(−√L/2)/min(p,q)), negligible in total on compacts. Otherwise u differs from both 2log p/L and 2log q/L by ≤1/√L and the weight is bounded by (1/p+1/q)/2. The measure placing 1/p at 2log p/L converges vaguely to du/u: multiply by e^(−u)−e^(−2u) and use moments in e^(−u) of orders j≥0. They converge to log((j+2)/(j+1)) by the Euler log at 1+2(j+1)/L and 1+2(j+2)/L, higher powers canceling by dominated convergence. These are the moments of the claimed weighted limit, and polynomials are dense on [0,1].

For uniform end control, the absolute pair measure has bounded mass on each dyadic u-interval [v,2v]. In detail put T=vL. Pairs with log ratio in absolute value >T/2 contribute O(e^(−T/4)(1+T)), and the rest have both prime logs between T/4 and 2T. Their reciprocal sum is bounded by the same Euler-log difference argument at scale T, or trivially for T bounded. Hence small u contributes O(v) on (0,v) to the exponent for z in compact sets, and large u has exponential tails. Vague subsequence extraction now gives the stated formula. Also on z=1+iw, |w|≤δL for fixed small δ, the normalized H ratio has at most polynomial growth in 1+|w| uniformly: sum min(2,|w|u)e^(−u) on dyadic intervals to get O(1+log(1+|w|)) in the log. These arguments include the ordinary case with k=0.

## F18 | Nonvanishing on intervals for a complex convolution equation

Let K(z) denote the limiting exponential in F17. The inverse Laplace distribution of z^(−m)K(z) on the positive axis cannot vanish throughout any open subinterval. Here is the argument, including the borderline constant 1/2.

First cut k to [ε,1/ε] with 0<ε<1 and denote the resulting exponential by K_ε. The inverse f_ε is the convolution of t^(m−1)/(m−1)! on t>0 with the convolution exponential Σν^{*j}/j!, ν(du)=k_ε(u)du/u, multiplied by exp(−∫e^(−u)dν). The zeroth term is the unit mass at zero. This is a locally integrable function, continuous on t>0, equal near zero to a nonzero constant times t^(m−1). Differentiation of its transform gives

    t f_ε(t) = m F(t) + ∫₀ᵗ k_ε(t−v) f_ε(v)dv,
    F(t)=∫₀ᵗ f_ε(v)dv,    Q(t)=∫₀ᵗ |f_ε(v)|dv.

Put r=|F|/Q. Initially r=1. Whenever r≥1/√2 the right hand side lies in the disk of radius Q/2 about mF. Thus the cosine of the angle between f_ε and F is at least sqrt(1−1/(4m²r²)). At r=1/√2 this is at least r. More precisely r'=(|f_ε|/Q)(cos angle−r), and the lower comparison function sqrt(1−1/(4m²r²))−r is Lipschitz near the boundary on both sides. Gronwall applied to the negative part of r−1/√2 prevents crossing even at tangency. Therefore

    (m−1/√2)|F| ≤ t d|F|/dt ≤ t |f_ε| ≤ (m+1/√2)|F|.

This gives uniform relative growth at all positive scales.

To pass to the limit, e^(−t) f_ε converges distributionally by Fourier inversion on Re z=1, since the dyadic polynomial bound in F17 applies uniformly and the transforms converge pointwise. For each fixed T>0 the values |F(T)| are bounded: choose a smooth function equal to 1 on [0,T] and decreasing to zero by (1+h)T, supported with a compact extension to the left. Its integral against f_ε differs from F(T) by at most ((1+h)^(m+1/√2)−1)|F(T)| by the upper derivative bound. Choose h small. Moreover |F(T)| is bounded away from zero as ε decreases, since along any subsequence tending to zero in that value, the growth bounds force Q(S)→0 at every fixed S>0. This would give the zero distribution, contrary to the nonzero limiting Fourier transform at w=0. On every compact positive interval the primitives are now equicontinuous. Extract a locally uniform limit. Its modulus grows at least by (t₂/t₁)^(m−1/√2) between any two positive times t₁<t₂. Its distributional derivative therefore cannot vanish on any interval, as asserted.

## F19 | Transfer to the actual shell

Normalize on t>0 the function

    W_L(t)= L^(1−m) G(e^(Lt)) e^(−ρLt)/H_1(ρ+1/L),

and set it to zero on negative t. Its Laplace transform at z=1+iw equals

    H_1(s)/(H_1(ρ+1/L) L^m s² ζ(s)),    s=ρ+z/L.

The integral converges by the growth upper bound in F16, using Θ=1/2 here. Along the chosen subsequence the transform tends to C z^(−m)K(z) with C nonzero by the local pole expansion. It is polynomially bounded in 1+|w| for |w|≤δL by that expansion and F17.

For completeness at greater heights, 1/|ζ(s)|≤exp(C log(2+|Im s|) log L) on this line for large L. To see this center a disk at 2+i Im s, apply Jensen to (s−1)ζ(s) at radius 1.95, and use the continuation integral of F2 for polynomial growth and the Euler lower bound at the center. There are O(log(2+|Im s|)) zeros within radius 1.85. Choose a radius between 1.75 and 1.85 avoiding boundary zeros, factor out the disk Blaschke products for interior zeros, and use Harnack on log of the upper bound minus log modulus of the zero-free quotient. On radius 1.55 the quotient is bounded below by a negative power of 2+|Im s|, using its center value. Each removed factor has modulus ≫1/L at the point in question since all zeros there have real part 1/2. This gives the estimate.

Take a smooth test φ compactly supported in (λ,1), mollified by a centered Gaussian of variance c/L. Pair with e^(−t)W_L(t). On the Fourier side the multiplier exp(−cw²/(2L)) makes |w|>δL negligible by the preceding bound and F17, and on the remaining range the rapid decay of the transform of φ gives convergence by domination. Thus the limit pairing is with the nonzero distribution of F18 multiplied by C e^(−t). On the physical side the leakage outside [λ,1] is exponentially small for c sufficiently small depending on the support: the bound |G(e^(Lt))|≤e^(Lt) costs exp(Lt/2) times polynomial factors after normalization, dominated by the Gaussian distance penalty. The same holds after subtracting a constant G(X^λ) inside the shell in the following sense. If the oscillation of G on [X^λ,X] is ≤X^(λ/2−η) for fixed η>0 then the shell pairing tends to zero, since G(X^λ)≤X^(λ/2+o(1)) and the support lies strictly inside. More strongly, if oscillation is ≤X^(1/2−η), choose φ supported in (max(λ,1−η),1) and apply the leakage argument with a slightly larger interior interval. This again gives zero, contradicting F18 for a suitable φ.

It follows that the oscillation is X^(1/2+o(1)) uniformly over pairings. Otherwise choose a violating sequence and apply the subsequence argument above. F15 transfers this to F16, completing the paired boundary case. Thus **F16 holds for all pairings and all Θ**, with the pairing fixed within the shell. This is a dichotomy argument and the resulting identity is unconditional.

## F20 | Both signs at the boundary, including the actual derivative

Continue with Θ=1/2. The F19 transfer works directly with smooth compact tests of Gevrey order two (derivatives bounded by C^(j+1)(j!)²), since repeated integration by parts with j proportional to √|w| gives Fourier decay exp(−c√|w|). This dominates the F19 vertical bound for |w|>δL as L grows. Such functions include nonnegative approximate identities by convolving the uniform probability densities on [−h/j²,h/j²], j≥1: on the Fourier side the first c√(h|w|) factors have modulus ≤1/2, giving the decay and hence derivative bounds by integration. Thus they detect any distribution nonzero in an open interval.

Use W_L of F19 with G replaced by M. Its limit on these tests is ρ times the F19 limit, since the transform loses one s in its denominator. Replacing ρ by the real carrier 1/2 in the exponential only, and dividing by |H_1(ρ+1/L)| instead, gives limit zero. Indeed ζ is nonzero at 1/2 (the continuation integral in F2 is negative there), and |H_1(1/2+(1+iw)/L)|≪(1+|w|)^C for |w|≤δL by F17 at the real center, where H_1(1/2+1/L) is bounded above by the negative pair log. The factor L^(−m)/|H_1(ρ+1/L)| is O(L^(−1/2)). The identical reasoning applies to G. For either observable test against a nonnegative function with nonzero complex limit. The absolute phased integral is bounded by the sum of the two normalized sign masses, while their difference tends to zero. Thus both signs occur at size X^(1/2−o(1)) in each logarithmic shell by taking test support near 1 and extracting subsequences.

For F itself the derivative weighting needs finer control. In a fixed strip σ≥1−b with b small, say b=1/16, use Θ=1/2. Slit the strip at [1−b,1]. Differentiating the Euler expression at t=1 gives a series divided by s with branch term

    (s−1) log(s−1) B(1,2−s)

and a holomorphic term. On this strip away from the slit both terms have at most polynomial growth in |Im s| uniformly: the disk argument of F19 now has fixed separation, and the holomorphic log of (s−1)ζ(s) has size O(log(2+|Im s|)) on σ∈[1−b,2] by Borel–Carathéodory on disks centered at 2+i Im s, with outer radius 1.4, inner radius 1.2, and the Euler log at center. In fact the reciprocal has subpower growth here by reading 04 §10 (19), the three-lines estimate in its derivation, which applies also on this fixed strip. Apply F10 Perron with T=x, using |μ(n)ω(n)|≤log₂ n for n≥2. The horizontal integrals are O(x^ε), and the left edge O(x^(1−b+ε)) by the subpower bound and log factors. The jump yields, for some c>0,

    D(x)/x = ∫₀ᵇ e^(−u log x) u B(1,1+u) du + O(x^(−c)).

Here B(1,1+u) is regular on this segment under the case assumption. Replacing half-integer arguments costs O((1+log x)/x) after normalization. Define q_L(t)=L² times the displayed integral at x=e^(Lt). On compact subintervals of t>0, q_L(t)/H_1(1)→1/t² with all derivatives, bounded by C^(j+1)j! by holomorphic convergence on a complex neighborhood.

Write Z_L for W_L with M instead of G and Y_L for W_L with L² F/H_1(1) instead of G. Their exact differential relation on compact positive intervals is

    (ρ+∂_t/L) Y_L = (q_L/H_1(1)) Z_L + exponentially small error,

by the growth bound on M. The real carrier version holds also. The right side converges in tests to t^(−2) times the corresponding Z limit, by uniform Gevrey bounds after multiplication. To justify division by ρ, test with ψ_L(t)=∫₀^∞ e^(−ρv)φ(t+v/L)dv, satisfying (ρ−∂_t/L)ψ_L=φ. Cut it off on a slightly larger compact positive interval with a Gevrey cutoff equal to one near the support of φ. The derivative of the cutoff meets only exponentially small tails, harmless against Y_L=exp(o(L)) in magnitude or smaller. The cut tests have uniform Gevrey constants and converge with all derivatives to φ/ρ. Consequently the complex limit of Y_L is nonzero on every interval, and the real limit is zero. The two-sign argument gives

    max_{X^λ≤n≤X} (±F(n))₊ = X^(1/2+o(1))

for each sign, with integer passage as in F16. F15 transfers this to both signs of n(b_n−1). This section concerns the critical boundary case, and makes no assumption on simplicity or separation of critical zeros beyond isolation of the one fixed zero.

## F21 | Stationary points on both sides when 1/2<Θ<1

For any fixed λ in (0,1), both signs of n(b_n−1) have shell maximum X^(Θ+o(1)) under this alternative. To see this choose 0<b<(1−Θ)/2. The same proof as F20, with the fixed strip adjusted and the three-lines argument of reading 04 §10, gives D(x)/x=∫₀ᵇ u B(1,1+u)x^(−u)du+O(x^(−c)) with c>0. No uniform estimate as Θ rises to 1 is required here. Hence the Mellin transform of F (kernel x^(−s−1)dx) is

    1/s ∫₀ᵇ u B(1,1+u) H_1(s+u)/((s+u)ζ(s+u)) du + R(s)

with R uniformly holomorphic on compact sets in Re s>max(1/2,Θ−c), by the pointwise growth law for M and absolute integration. The factors B along the segment are uniformly regular. Fix a small margin η>0 with Θ−η above that threshold. As in F16 center Taylor disks at large A+iv with nearest pole ρ at distance r<A−(Θ−η). Every translate ρ−u goes farther away for u>0. If the nearest pole is unique with multiplicity m, the modulus of the k-th leftward coefficient is comparable to k^(m−3)r^(−k) uniformly over pairings.

Here are details of the last assertion. On a slightly larger disk, for 0≤u≤u₀ small, subtract the principal part at s=ρ−u including the analytic prefactor 1/s. The remainder is uniformly bounded by separation and compactness. For u≥u₀ take a slightly smaller enlargement so that no pole remains. The leading coefficient of the principal part after removal of u is a smooth C(u) with |C(0)| bounded below. Writing p=A+iv−ρ, its Taylor contribution up to a constant sign is

    binom(k+m−1,m−1) p^(−k−m) ∫₀^{u₀} u C(u) (1+u/p)^(−k−m) du.

The integral is k^(−2)(C(0)p²+o(1)) by u=v'/k and domination by an exponentially decaying integrand since Re p>0. Lower orders lose at least one power of k. This argument avoids needing a meromorphic continuation across the slit.

To separate signs take θ₀<Θ−η and a zero of real part strictly greater than Θ−η. Take A arbitrarily large. At the real center the nearest singular distance truncated at A−(Θ−η) is d₀. If a pole gives that minimum, its real part beats Θ−η and its distance strictly exceeds its horizontal distance since ζ has no real zeros in (0,1). Moving vertically to its ordinate thus permits a unique nearest pole at distance r<d₀ after a small generic perturbation. If none gives that minimum use the selected zero instead. The real coefficients are O(d₁^(−k)) by Cauchy for any r<d₁<d₀. The complex coefficient therefore exceeds the absolute real one by an exponential factor. Since the latter is the signed real gamma moment and the former has an additional phase of modulus one, both signs have gamma mass ≫k^(m−3)r^(−k). The shell localization of F16 applies with k=floor(a(A−Θ)L), λ<a<1, because |F(x)|≪x log(2x) and the polynomial factor is harmless. Thus each sign has shell exponent at least a(A−Θ)log(A/r), approaching at least a(Θ−η) as A increases. Taking a→1 and η→0 gives the result.

### What happens at Θ=1

The absolute-value theorem F16 still applies. The smooth slit approximation with a fixed power saving used in F21 no longer follows by shifting through a fixed zero-free strip. F10 supplies only a subexponential saving in log x, insufficient here against a fixed lower exponent below 1. F15's variation bound on x/D transfers absolute oscillation, but its derivative need not have a fixed sign. This leaves the transfer to F22–24, which resolve it by a different contour.

## F22 | A density estimate for a contour near one

We need a version uniform in the width d. For T≥3 and 0≤d≤1/16,

    N(1−d,T) ≪ T^(6d) log^C(2T)

for an absolute C, counting zeta zeros of real part ≥1−d and height ≤T with multiplicity. Here are details complementing THREE's density method.

Work first on U≤|v|≤2U, U large. Multiply ζ(s) by Σ_{n≤U} μ(n)n^(−s) and subtract 1. For 1−d−1/log U≤σ≤1+1/log U truncate ζ at floor(U²) by the F10 formula. The error after multiplication is O(U^(3d−1)log U) since |v| is comparable with U (allow two units extra at either end). The product minus one is therefore a polynomial with terms U<n≤U³, coefficients bounded by τ(n), plus that error. For the mean square integral the diagonal costs O(U^(2d) log^C U) by Σ_{n≤Y}τ(n)²≪Y log³(2Y), immediate from τ²≤d₄ and the harmonic sum. For off-diagonal coefficients a_n including n^(−σ), pairs m≤n/2 cost O((Σ|a_n|)²); for n/2<m<n use 1/log(n/m)≤n/(n−m) and split products by twice-product ≤ sum of squares. This costs O(log U Σ n |a_n|²), hence O(U^(6d) log^C U). At any zero of ζ the original analytic difference is −1. The disk of radius 1/log U about it has squared area integral at least π/log² U by submean. Such disks overlap O(log U) times including multiplicities by the fixed disk Jensen estimate of F19. Integrate the mean square bound over σ and sum dyadic U to get F22.

## F23 | Short increments of the endpoint derivative

The only strengthened zero-free input used in this section is the elementary log-log strip developed by TWO in this run:

    1−β ≥ c₀ log log |γ| / log |γ|   (|γ| sufficiently large).

The proof below records exactly where it enters. For every fixed K≥4 there exists δ>0 such that for Y large and Y^(1−δ)≤h≤Y,

    D(Y+h)−D(Y) = ∫_Y^{Y+h} S'(v)dv + O_K(h/log^K Y),
    S(v)=v ∫₀^b u B(1,1+u) v^(−u) du

with b small and fixed. Consequently S'(v)=H_1(1)/log²v + O(1/log³v), uniformly in pairings.

### A zero-free contour with different widths at different heights

Use height T a power of two comparable with Y^τ for sufficiently small τ>0, and Perron line 1+1/log Y. For 1≤|Im s|≤T divide ordinates first into intervals of a fixed small dyadic length w₀≤1/512. Bisect an interval of length w and midpoint v unless the disk centered at 1+2w+iv of radius 8w is free of zeros of ζ. Every interval with w≤c₁ log log T/log T succeeds for small absolute c₁ by the strip and compactness (the line 1 is zero-free). Thus every retained w is at least c₂ log log T/log T, and is eventually larger than 1/log Y. At any scale w<w₀ each parent failed, so there are O(N(1−12w,T+1)) such intervals: each witnessing zero is within 16w vertically of the parent midpoint, affecting boundedly many intervals at this scale. At w₀ use O(T) intervals.

Use vertical line 1−w on each retained interval. Join consecutive pieces by horizontal segments at the common boundary. Allocate the connector to the larger interval. The strip from this contour to the right line is zero-free and all points on pieces and their allocated connectors are within 4w of the relevant center. The Euler log at the center is O(log(2/w)). Throughout the radius 8w disk, log |ζ|≤C(w log T+log log T) by truncation at T² in F10 (the disk stays away from the pole). Borel–Carathéodory bounds |log ζ| on radius 4w by the same expression after increasing C. This is the Euler branch since the disk meets Re s>1. Thus the series for D before division by s,

    (∂_t H_t|_{t=1} − H_1 log ζ)/ζ,

is bounded by T^(Cw) log^C T there. The H factors and their t-derivatives are bounded by normal convergence. For |Im s|≤1 take a fixed small shift to 1−b using compactness and the slit ending at 1, with bounded connectors to the other pieces (the adjacent terminal widths here are bounded below independently of T). The slit gives exactly S by the same jump as in F20.

### Summing the contour errors

Use the two Perron endpoints (half-integers at distance ≤1 if needed). The horizontal top and bottom edges, using Y^(σ−1)≤e and the disk estimate, cost O(Y log^C T/T^(1−Cw₀)); choose w₀ small enough that Cw₀<1/4. The truncation errors cost O(Y log²Y/T+log Y) by |μω|≤log₂ n. On the interior pieces use |((Y+h)^s−Y^s)/s|≤C h Y^(σ−1), not endpoint bounds separately. Each vertical piece costs O(h Y^(−w)T^(Cw) log^C T). Connectors can be as shallow as the smaller adjacent width. Adjacent terminal widths are comparable: if W is the larger, the neighboring parent of length 2w for w<W would have its entire test disk inside the larger successful disk when w<W/16 (center distance ≤2W+W/2+w, plus 16w). Thus connectors cost at most O(h Y^(−w/16)T^(Cw) log^C T) when charged to width w. The low compact part away from the slit contributes O(hY^(−c)).

By F22 and the separate w₀ count, all pieces at scale w cost at most

    C h log^C T exp(−w log Y/16 + C' w log T)

where C' may include 1/w₀. Choose τ so small that this is ≪h log^C T exp(−w log Y/32). Since w≥c₂ log log T/log T, decreasing τ again gives any desired log saving even after summing scales. Take δ=τ/2. The horizontal and truncation errors are then absorbed, as is rounding. This establishes F23 with the indicated strip input.

## F24 | Resolving the Θ=1 sign case

The strip input of F23 is proved in ../TWO/REPORT.md T21 (elementary differencing and local zero exclusion). This section completes the case left in F21.

Work in u=log x. Write f(u)=F(e^u). Its derivative almost everywhere is M(e^u)D(e^u)e^(−u). Interpolate D(e^u)e^(−u) linearly on a mesh u_{j+1}=u_j+2 exp(−δu_j) beginning at sufficiently large u, using F23 with K=5. Call this interpolant p. Then for some κ>0,

    p(u)~H_1(1)/u²,   p'(u)=O(u^(−3)) a.e.,
    |p(u)−D(e^u)e^(−u)| ≪ exp(−κu).

Indeed the main term after division by e^u is S(e^u)e^(−u), with derivative O(u^(−3)). In the quotient difference the initial discrepancy D−S is O(e^u/u⁵) by F10's contour with the bank integral extended to b (the added part is exponentially small in u^(1/11)). The increment error divided by mesh width is O(u^(−5)). Between nodes use the trivial jump bound log₂ n and the mesh size. Thus B_*(u)=1/p(u) is positive with B_*'/B_*=O(1/u), and

    M(e^u)= B_*(u) f'(u) + O(exp((1−κ')u))

for a fixed κ'>0. This approximation removes microscopic variation from the derivative weight.

Fix λ<a<1 and A>2. Choose h>0 with [a−h,a+h]⊂(λ,1) small enough that for k=floor(a(A−1)L), w(u)=e^(−Au) u^k/k!, the interval I=[(a−h)L,(a+h)L] satisfies 1/2<−w'/w<2. Outside I the absolute integral of w M(e^u) costs O((A−1)^(−k−1)e^(−cL)) by gamma tails as in F16. The same exponential saving holds at the endpoints for w B_* f, by |f|≪e^u(1+u) and the gamma density there (Stirling). The interpolation error integrated over I has this saving too, decreasing c if necessary. Thus for each fixed v

    ∫₀^∞ w M(e^u)e^(−ivu)du
      = ∫_I f(u) e^(−ivu) [−(w B_*)'(u)+iv w B_*(u)]du
        + O_v((A−1)^(−k−1)e^(−cL)).

The real bracket at v=0 is positive and comparable with w B_*. Every phased bracket is bounded in modulus by a constant depending on v times this real bracket.

When Θ=1 the transform H_1(s)/(sζ(s)) has real-center Taylor radius strictly larger than A−1, uniformly in pairings by compactness and nonvanishing at the line (the reciprocal has a zero at 1). Therefore the real left side is O((A−1)^(−k−1)e^(−c'L)). Choose a pole with real part arbitrarily near 1, and v near its ordinate so there is a unique nearest pole to A+iv at distance r arbitrarily near A−1. As in F16 the phased left side has magnitude ≫ r^(−k), uniform in pairings. Fix the pole close enough to beat both exponential errors. Though the constant depending on v may be large, v is fixed before X grows. Consequently both signs of f have integral against −(w B_*)' at least a positive constant times r^(−k). Indeed the absolute mass dominates the phased moment and the difference of the sign masses is exponentially smaller. The integral of the weight is O(L² A^(−k−1)). Hence the lower exponent for each sign is at least a(A−1)log(A/r), approaching 1 by first taking A large, a close to 1 and selecting the pole as above. Integer rounding costs O(L).

Combining F20, F21 and F24 gives the unconditional identity for either sign and any 0<λ<1,

    max_{X^λ≤n≤X} [± n(b_n−1)]₊ = X^(Θ_ζ+o(1)).

The argument permits different pairings for each shell, fixed within it. In particular a one-sided upper bound X^(1/2+o(1)) along any unbounded sequence suffices for RH.

## F25 | Energy controlled by the first derivative at coarse resolution

For any fixed K>0, with f(u)=F(e^u) as in F24, some c>0 and v₀ large,

    E_{e^u}(1) ≪ u^(−K)|f(u)| + ∫_{v₀}^u v^(−K)|f(v)|dv + exp((1−c)u).

Indeed F23 also applies to M, with no slit main term since the series is H_1/ζ. The same contour bound holds without the logarithmic multiplier and coefficients are bounded by 1. Thus the short increments cost h/log^(K+5)Y for a possibly smaller δ, and M(Y)/Y decays faster than all inverse log powers by F10. On the mesh of F24 interpolate e^(−v)M(e^v) linearly, calling the result m(v). Then m and its derivative are O(v^(−K−5)), and the pointwise error is O(e^(−κv)). Use the same mesh for p. By definition,

    E_{e^u}(1) = O(1) + ∫_{v₀}^u (m(v)/p(v)) f'(v)dv + O(exp((1−c)u)).

This follows by inserting f'=M D/e^v and bounding the coefficient errors against the trivial exponential bound. Now m/p and its derivative are O(v^(−K)), so integration by parts gives F25. The last error has a fixed power saving depending on K. This is useful at Θ=1, where the crude energy bound by itself has the same exponent as F.

## F26 | The actual conjugate midpoint tracks both signs

Write z_X for either terminal root of F11 and C_X=E_X''(1)/2. As X grows,

    −C_X Re(z_X−1) = F(X) + O(L^7 E_X(1)).

Indeed put z=z_X−1. In the imaginary part of the Taylor expansion divide by 2 Im z, nonzero by F11. The linear and quadratic terms give F+C_X Re z, and the remaining terms cost O(X L³ |z|²) by integrating the derivative of the real-coefficient Taylor remainder along the vertical segment from Re z to z. F11 turns this into the displayed error. If Θ<1 the error exponent 2Θ−1 is strictly below Θ, so the F24 conclusion holds also for this midpoint.

For Θ=1, take the shell I and weight g=−(wB_*)' in F24. On I, g is comparable with L² w, and w decreases at logarithmic rate at least 1/2. Therefore ∫_v^{sup I} g(u)du ≪ g(v) for v in I. Integrate F25 against g multiplying by u^7, with K=10. For the inner integral over v in I interchange integrals and apply the weight bound. For v below I use |f(v)|≪(1+v)e^v and the gamma endpoint saving. The exponential error costs an exponentially small fraction of (A−1)^(−k−1). Thus

    ∫_I g(u)u^7 E_{e^u}(1)du
      ≪ L^(−3)∫_I g(u)|f(u)|du + O((A−1)^(−k−1)exp(−c' L)).

Choose the pole in F24 sufficiently close to 1 in real part to beat this last error as well. The real moment comparison there shows each sign accounts for (1/2+o(1)) of the absolute weighted mass. Consequently the same two lower bounds survive the midpoint error. Integer passage can be made before integrating: replacing f(u) by F(floor(e^u)) costs O(L), and E at the rounded point only decreases. For real cutoffs the integral remains a finite polynomial with the final interval shortened, so the estimates apply throughout.

It follows unconditionally for every 0<λ<1 and either sign that

    max_{X^λ≤n≤X} [±n Re(z_n−1)]₊ = X^(Θ_ζ+o(1)).

At Θ=1 this requires comparison of the two observables in weighted mass. No lower bound on the angle of a root was assumed. For Θ<1 the same formula follows from the exponent gap above. The upper bounds use C_X~H_1(1)²X/L⁴. Thus just one direction of displacement of the pair is sufficient on arbitrarily sparse expanding shells.

## F27 | Counting roots away from the unit path

The same ordinary polynomial carries an arithmetic distinction at every fixed positive integer. In this extension t may exceed 1 and is a generating variable. For any compact t-region in Re t>−1 the bank calculation of F10 gives, locally uniformly,

    V_t(x) = x l^(−1−t) [B₀(t) + O(1/l)],    l=log x,
    L^(2+2t) E_X(t)/X = B₀(t)^2 + O(1/L).

For this extension take an integer d>max(2,sup|t|). Coefficients are bounded by the ordered d-fold divisor count. An interval of length h near x has divisor sum O_d(h log^(d−1)x + x^(1−1/d) log^d x): choose a largest factor, so the product of the remaining d−1 is O_d(x^(1−1/d)), and sum h/q+1 over their products q with multiplicities. This replaces the short interval bound of F10. The rest of that calculation uses only upper bounds for H and its derivatives, which follow on fixed compacts by separating finitely many small primes. In particular H may have zeros. For the finitely many initial n the normalized energy contribution vanishes uniformly.

For ordinary support, H_t(1) has simple zeros exactly at primes t=p, all other factors nonzero there. Thus any sufficiently small disk about a fixed nonnegative integer contains exactly **four roots at a prime and two at every other integer** for all sufficiently large X, counted with multiplicity. Compact sets in Re t>−1 avoiding these integers are eventually root-free. This follows from the simple zeros of 1/Γ(−t) and Rouché. For a fixed paired support, each pair (p,q) instead contributes one extra double root in the limiting normalized energy at

    r=pq/(p+q).

These numbers are nonintegral, distinct by unique factorization of the reduced numerator, and can accumulate at a finite prime only if infinitely many pairs use some bounded prime, impossible for a fixed pairing. Thus the paired counts are two per nonnegative integer and two per such r. This identifies the pair list from the limiting root locations.

## F28 | Satellite splitting and its imaginary separation

Treat an ordinary local factor with r=p, or a fixed paired local factor with r=pq/(p+q). Put P(s)=p^(−s) or p^(−s)+q^(−s) respectively and

    a = r(r+1) P'(1)/P(1) < 0.

There is a real constant b depending on the support such that a conjugate pair has positions

    t = r + a/L + (b+a ± i |a| + o(1))/L².

In particular the ordinary prime satellite has imaginary distance asymptotic to p(p+1)log p/L². The leading displacement and this imaginary scale are local. They do not require an RH assumption.

For the derivation retain the full bank integral of F10. Define

    C(t,h)=1/Γ(t+1) ∫₀^{u₀/h} e^(−v) v^t B(t,1+hv) dv

with u₀ fixed small and h positive. The scaled summatory function l^(1+t)V_t(x)/x equals C(t,1/l)/Γ(−t) up to an error smaller than any inverse log power, locally uniformly in t. Extending the bank from the contour length to u₀ costs an exponentially small tail in l^(1/11). Write C=C₀+h C₁+h² C₂+O(h³), where C_j=(t+1)…(t+j) ∂_z^j B(t,1)/j! by Taylor expansion under the integral. In particular C₀=H_t(1). The local factor is 1−tP(1−hv); at r its t derivative at h=0 is −P(1), and the h derivative is r v P'(1). All other factors there are nonzero. Thus −C₁(r)/C₀'(r)=a. Define

    b=−[C₂(r)+a C₁'(r)+a² C₀''(r)/2]/C₀'(r).

At t=r+a/L+(b+z)/L² and x=X exp(−v), bounded v≥0, subtraction of the two expansions gives

    C(t,1/log x)= C₀'(r)(z−a v+o(1))/L².

The reciprocal gamma contributes 1/Γ(−r) in the noninteger case, and contributes a(1/Γ(−t))'|_{t=r}/L at a prime, up to relative o(1). Consequently after multiplying E_X(t)/X by L^(2+2r+4+2e), where e=1 at a prime and 0 otherwise, the limit is a positive constant times

    ∫₀^∞ (z−a v)² e^(−v)dv = (z−a)²+a².

For domination on 0≤v≤L/2 the scaled C after multiplication by L² is O(1+v) by the same expansion and |1/(L−v)−1/L|≤2v/L². The gamma factor times L^e is bounded. The complementary x≤√X contributes negligibly by the divisor majorant. The limit is locally uniform in z, so Rouché gives both roots and simplicity. In particular the paired satellites and the ordinary extra pair have logarithmic separation rather than the terminal radius of F11.

## F29 | Every positive integer in the ordinary polynomial has a pair measuring Θ

For any fixed integer m≥1 put e=1 if m is prime and 0 otherwise. In the ordinary path,

    E_X(m)=X^(2Θ_ζ−1+o(1)),
    |z_X(m)−m| ~ L^(1+m+e) √E_X(m)/(c_m √X)

for either of two simple conjugate roots z_X(m) closer than any inverse power of L. Here c_m is the absolute derivative of 1/Γ(−t) at m times |C_e(m)| with C_e from F28. The constant is positive at a prime because C₁(m)=−aC₀'(m)≠0, and at other integers by C₀(m)≠0. Together with F28 this resolves every root counted in F27 for ordinary support.

Indeed the series is H_m(s)/ζ(s)^m. For Re s>1/2 any zero of H_m is simple: at a given s a vanishing factor requires q^(Re s)=m, determining at most one prime q, and its derivative is nonzero. Hence no zeta zero to the right of 1/2 loses its entire pole, even at coincident heights, since m≥2 whenever a local factor can vanish. This argument requires no arithmetic hypothesis on ordinates. An isolated-pole gamma lower bound as in F16 applies to V_m itself with trivial bound O_m(x log^m(2x)) and the Mellin transform divided by s. More explicitly Cauchy–Schwarz bounds the absolute integral against e^(−(A+iv)u)u^k/k! on [0,L] by √E_X(m) times the L² norm of e^(−(A−1/2)u)u^k/k!, which is ≤C_A(A−1/2)^(−k) by the central binomial bound. With the F16 k and r this gives lower exponent at least 2a(A−θ)log((A−1/2)/r), approaching 2θ−1. At Θ=1/2 use E≥1.

For the upper bound when Θ<1, on σ≥Θ+ε the fixed power of 1/ζ still has subpower growth by reading 04 §10, and H_m is bounded. A Perron shift as there gives V_m(x)≪x^(Θ+2ε) using T=x² and the elementary coefficient bound |μ(n)|m^ω(n)≪_{m,ε}n^ε (absorb the finitely many p<m^(1/ε) into the constant). This latter bound controls near-diagonal truncation by summing reciprocal distances at half-integers. Use vertical growth exponent smaller than ε/3. For Θ=1 use the divisor bound.

The bank formula gives V_m(x)≪_m x exp(−c l^(1/11)) and |∂_t V_t(x)|_{t=m}~c_m x/l^(1+m+e) by Cauchy differentiation. Thus F11's quadratic scaling applies at m too: on |t−m|≤1/4 the second derivative norm is O_m(√X L^C) by the divisor majorant and Cauchy, and the ratio of value norm to derivative norm is smaller than every inverse power of L. This yields the asserted two roots. At a prime the F28 pair lies farther away, at distance asymptotic to |a|/L.

For paired support the same local quadratic radius formula at integers holds with e=0 and the corresponding paired energy. We do not use a pole survival assertion at m>1 for arbitrary pairings.

## F30 | Moving the integer weight. Definitions and local Euler saddle

Take m an integer with log m/log L→a, 1/2<a<1. Here the support is ordinary. Write

    E_{X,β}(m)=1+∫₁^X |V_m(x)|² dx/x^(1+2β).

We show a lower exponent at least 2a−1 for the original β=1/2, independent of zero locations. More generally the lower exponent is at least 2(a−β) if 1/2≤β<a. This detects a second source of large energy as integer weights grow.

Write Y=m^(1/σ), R=log Y, with Y=cL for a fixed c>0 (this defines σ→a). Uniformly for w in compact subsets of the strip 0<Im w<2π,

    (R/Y) log H_m(σ+w/R) → J(w)
    J(w)=∫₀^∞ [log(1−e^(−w) v^(−a))+e^(−w)v^(−a)]dv.

The log branches are chosen locally: finite factors for primes near Y use the principal log, for smaller primes continue from there or use principal values where the argument permits. More explicitly for p≤Y/B with B large write log(1−m p^(−s))=log m−s log p+iπ+log(1−p^s/m); for p≥BY use the small argument series. In the middle log p/R tends uniformly to 1. On bounded w sets the choices agree at the interfaces for large X.

To justify the limit, on [Y/B,BY] use the prime number asymptotic from the zero-free contour of F10 applied to −ζ'/ζ (or the derivative at t=0 in F10, since V'_0=−π). The latter directly gives π(y)~y/log y. The denominator log contributes m p^(−s)+O(m p^(−2 Re s)), with summed remainder O(m)=o(Y/R). For p>BY bound the combined summand by O((p/Y)^(−2σ')) where σ'=Re s is bounded away from 1/2, by expanding the logs. For p<Y/B bound by O((p/Y)^(−σ')+1+log(Y/p)), with σ' bounded away from 1. Partial summation or dyadic prime counts give vanishing normalized tails as B→∞ (below √Y the bound is o(Y/R) even by integer summation). Thus convergence holds holomorphically on compacts with all derivatives.

For s=σ+it at arbitrary real height the same majorants give log|H_m|≤C Y/R. If tR→φ modulo 2π and t=o(1), the upper limit of (R/Y)log|H_m| is at most Re J(iφ), with endpoint values understood by continuity from inside. For the singular phase 0 use max(log|1−m p^(−s)|,−B') on the middle interval and then send B'→∞. The real logarithmic singularity at v=1 is integrable.

Set C_a=−∫₀^∞(log(1+v^(−a))−v^(−a))dv>0. By real rescaling on Im w=π and analytic continuation,

    J(w)=−C_a exp((iπ−w)/a).

Hence the maximum real part is C_a, reached at φ=π(1−a) and 2π−π(1−a). At the first phase J'=−C_a/a and J''=C_a/a². The negative second derivative in the vertical direction is what permits phase selection.

## F31 | Isolating one saddle by a finite-width test

Choose any q∈(0,1), take c=aq/C_a, and set Y=cL as above. We construct a linear measurement of V_m with log x near qL. Put φ₀=π(1−a). Choose a small constant η>0 with [q−4η,q+4η]⊂(0,1). Fix a small Gaussian variance parameter d>0, specified below, and then large fixed T. Take

    P(s)=∏_ρ(s−ρ)

over the finitely many zeta zeros with multiplicities in Re s≥(a+1/2)/2, |Im s|≤T+1 (choose the height avoiding boundary zeros). Set

    A(s)=H_m(s)(P(s)/ζ(s))^m /s.

This is holomorphic on the rectangle from σ to 2 up to height T, for large X. On this compact rectangle (P/ζ)^m costs exp(O_T(m)) above, and near s=a also below, since no real zero occurs there. On the whole rectangle log|H_m|≤O(Y/R) by the F30 majorants at σ, using absolute upper estimates for small primes. At height beyond T on Re s=2, |A(s)|≤exp(O_T(m log(2+|Im s|))) by the finite polynomial and Euler bounds.

Near φ₀ the scaled log of A has the same analytic limit as H_m. Choose t₀ R→φ₀ with Im (log A)'(σ+it₀)=0, possible by the sign change of Im J' and the nonvanishing second derivative. Write s₀=σ+it₀,

    U=−(log A)'(s₀)=qL+o(L),   N=floor(ηL/R),
    K(s)=exp(U(s−s₀)+dL(s−s₀)²/2) [sinh(R(s−s₀))/(R(s−s₀))]^N.

Consider I=(2πi)^−1 ∫_{Re s=2} A(s) K(s) ds. Truncate at ±T and shift to σ. For sufficiently large T after d is fixed, the horizontal integrals and discarded tails are O(exp(−L)): the Gaussian costs exp(−dL(|t|−|t₀|)²/2), while the other real shifts cost at most exp(O(L)+O_T(m log(2+|t|))) using |sinh z/z|≤exp(|Re z|). The O(L) constant can be fixed independently of T by U/L→q and m=o(L). No zeros are crossed as poles.

On the new line put h=Im s−t₀. The Gaussian and sinc moduli are at most one. Outside |h|R≤ε with small fixed ε, the integral is exponentially small relative to |A(s₀)| at scale Y/R. Indeed if |h|R is bounded but ≥ε the sinc modulus is bounded strictly below one and the F30 upper limit is at most C_a, while N/(Y/R)→η/c>0. If |h|R exceeds a sufficiently large fixed bound, use |sinc(Rh)|≤1/(R|h|) against the global bound exp(C Y/R). On the inner interval the real part of log A decreases by at least c' YR h² from its maximum by the uniform second derivative estimate. After scaling h=v/√(YR) the linear phase cancels exactly, the cubic error is O(|v|³√(R/Y)) on bounded v, and the limiting integrand divided by A(s₀) is

    exp(−(C_a/a²+η/(3c))v²/2).

The Gaussian contributes 1 on this final scale. Dominated convergence yields |I| asymptotic to a positive constant times |A(s₀)|/√(YR), in particular |I|=exp(o(L)) with a two-sided estimate.

### Physical side and truncation

On Re s=2 the series divided by s is the Laplace transform of V_m(e^u) for u≥0. Absolute convergence allows inversion against K(s)P(s)^m. Thus I is the integral of V_m(e^u)e^(−s₀u) times a kernel B_L(u). The kernel is the inverse bilateral transform in s−s₀ of K(s)P(s)^m with factor exp(−(s−s₀)u). Integrating on Re(s−s₀)=0 gives |B_L|≤exp(O_T(m)) times a bounded factor, since the Gaussian absorbs polynomial growth. More generally for any fixed R₀>0 shift this entire kernel to Re(s−s₀)=±R₀ to obtain

    |B_L(u)| ≤ exp(−R₀(|u−U|−NR)+dL R₀²/2+o(L)).

Choose R₀ sufficiently large compared with 1/η and then d sufficiently small that outside [(q−3η)L,(q+3η)L] the integral is O(exp(−L)). Indeed |V_m(e^u)|≤exp(2u+O(m)) by the absolute series at 2, and the slope R₀ dominates this linear growth. These choices precede T and the estimates hold for each fixed T. On the remaining interval Cauchy–Schwarz gives

    |I| ≤ exp(o(L)) √E_{X,β}(m) exp(−(σ−β)(q−3η)L) + O(exp(−L))

when β<a. Let q approach 1 and η approach zero. This establishes the F30 lower exponent. The Gaussian center idea connects to TWO T23; the local sign and phase selection differ because the Euler log here includes a linear compensation.

## F32 | Rigidity of shifted energy with growing integer weight

For this and F33 allow 0<a<1, m=L^(a+o(1)) an integer, β≥1/2. If along a sequence tending to infinity E_{X,β}(m)=X^o(1), then

    β≥a,    β≥Θ_ζ.

For the first use F31 if a>1/2. For the second set

    P_X(s)=s∫₁^X V_m(x)x^(−s−1)dx.

On compact subsets of Re s>β its modulus and that of its derivative are exp(o(L)) or smaller by Cauchy–Schwarz. This upper bound also holds on bounded translates with imaginary center t_X satisfying log(2+|t_X|)=o(L). On any right disk strictly in Re s>2, P_X and its derivative approximate H_m ζ^(−m) and its derivative to exp(−cL) by the absolute bound |V_m(x)|≤x² exp(O(m)). On each fixed strip Re s≥b>max(a,1/2), H_m is bounded above in modulus by exp(o(L)): separate p≤(2m)^(1/b) and use the quadratic expansion above that. The small prime log upper cost is O_b(m^(1/b) log(2m)+m log²(2m)) for b≤1, and one can always decrease b slightly.

Thus (s−1)^m (ζ^m P_X−H_m) is analytic and exp(o(L)) or smaller on fixed compacts in Re s>β. On a fixed right disk it is exponentially small. Three circles propagates exp(−c_K L) to each fixed compact K there (take a sufficiently large positive center with concentric disks as in TWO T17). If ρ is a zero to the right of β, take the circle centered there of radius between L^(−5) and 2L^(−5). Among local Euler zeros at most one is within 4L^(−5) because the possible abscissae log m/log p in this range have spacing ≫1/(m² log m) by the mean value theorem, p≤m², and the imaginary spacing for one prime is 2π/log p. Choose the radius to keep distance ≥L^(−5)/4 from every local zero. Then |H_m|≥exp(−o(L)) on the circle: each small-prime numerator has modulus at least a constant times L^(−5) by distance to its exponential zeros, the remaining factors use the absolute estimates above, and the number of small primes is O(L^(a/b+o(1))) for some b>β below Re ρ. Rouché forces ζ^m P_X to have at most one zero there, whereas it has multiplicity at least m. This excludes ρ. This small-circle argument also appears in the exchange with TWO.

### Moving heights

In fact uniformly on any fixed compact horizontal range β<σ₁≤Re s≤σ₂ at heights tending to infinity with log(2+|Im s|)=o(L),

    m |ζ'(s)/ζ(s)| = o(L).

Here are details of the logarithmic derivative argument, adapting TWO T17 and T19 to the local zeros of H_m. Choose a fixed b between β and σ₁ (if β≥1 the estimate follows by absolute convergence). Split

    H_m=J B,    J=∏_{p≤(2m)^(1/b)} (1−m p^(−s)).

On Re s≥b, J has exp(o(L)) upper bound while log B and its derivative are o(L) on slightly smaller interior strips by the same small and large prime estimates. Take a bounded disk at height t_X as above, centered at C+it_X with C large, its left edge strictly beyond b but to the left of σ₁. Use nested disks with fixed margins containing the desired horizontal segment. ζ has no zeros or pole there for large heights by F32. Its logarithmic derivative is O(log(2+|t_X|)) by the disk log estimate from the proof of (19) in reading 04. The analytic residual

    J P_X' − J' P_X + (m ζ'/ζ − B'/B) J P_X

is exp(o(L)) or smaller, and exp(−cL) on a small right disk. Three circles gives exponential smallness on every smaller concentric disk. The centers C can be chosen within a small fixed range so that |J| and |P_X| there are ≥exp(−o(L)): avoid abscissae of the small primes by L^(−5), use the right approximation, and use |ζ|, |1/ζ|≪1 on the right. All margins and exponents can be kept fixed.

It suffices to control the analytic part of each logarithmic derivative. Consider any center in the desired smaller disk and any sufficiently small fixed radius interval [r,2r] around it. Jensen gives o(L) zeros of J and P_X on a slightly larger disk from the right anchor. As in TWO T17, divide out disk Blaschke factors on an intermediate circle. Harnack on the remaining zero-free quotient bounds its log modulus from below by −o(L) on smaller disks. On circles about the chosen center each removed factor has modulus bounded below by the distance between the trial radius and that zero's radial distance, divided by a fixed constant. Averaging the log loss over [r,2r] gives O(1) per factor uniformly. Hence there is a circle where both moduli are ≥exp(−o(L)). There the meromorphic function

    R=P_X'/P_X−J'/J + m ζ'/ζ−B'/B

(on the circle and away from zeros) is exp(−c'L) in modulus. Use Cauchy integration as follows.

Integrate R(z)/(z−s) around that circle, centered at the desired s. In each of J'/J and P_X'/P_X the logarithmic derivative of the zero-free quotient is o(L) on the circle by the harmonic derivative bound. The analytic correction in each Blaschke logarithmic derivative is O(1) by the fixed outer margin. The principal terms 1/(z−α) from zeros inside the trial circle integrate to zero after division by z−s, including α=s. Those from outside contribute at most 1/r each after normalization by 2πi. The resulting o(L) bound gives the claim by Cauchy's formula for ζ'/ζ and B'/B. No coincidence or separation of zeros of P_X and J is needed.

## F33 | Exact envelope over moving integer weights

Define B(a) as the infimum of b∈[max(1/2,a,Θ),1] such that at every fixed σ>b,

    log⁺|1/ζ(σ+it)| ≪_{σ,ε} (log(2+|t|))^(1−a+ε)    for every ε>0.

This is an analytic parameter, not assumed to equal max(1/2,a,Θ). Then for 0<a<1:

1. For each β≥1/2, the assertion E_{X,β}(m)=X^o(1) for **every sequence** of integers m=L^(a+o(1)) is equivalent to β≥B(a). For necessity it even suffices to use m=floor(L^a) at all large X.
2. The largest subsequential exponent of E_X(m) over these sequences equals 2B(a)−1.
3. The unconditional bracket is max(a,Θ)≤B(a)≤Θ+a(1−Θ).

Proof of necessity. F32 gives the first two lower constraints. For a large height t choose L=(log |t|)^(1+δ) with arbitrarily small δ>0 (round X if needed). Integrate F32 horizontally from a fixed right abscissa to the desired σ. This bounds the logarithm by O(1)+o(L/m), hence gives the defining estimate by taking δ small.

Proof of sufficiency. On every strip σ≥B(a)+ε the reciprocal log upper bound improves to O((log(2+|t|))^(1−a−c)) for some c>0 depending on ε. For clarity, take σ₀ strictly between B(a) and the strip, and use the defining estimate at σ₀ with arbitrarily small exponent slack. On a line to the right of 1 the reciprocal is uniformly bounded. Interpolate log modulus on this strip by applying three lines to an analytic power of a logarithm as follows. The defining upper bound on the real part of log(1/ζ) at σ₀ first extends as an upper bound throughout the strip by maximum modulus on (1/ζ(s)) exp((s−it)²), using polynomial growth from (19). On a slightly narrower strip the holomorphic logarithm at large heights is bounded in modulus with that same exponent by Borel–Carathéodory on disks centered on the right Euler line. To apply three lines globally work with log(s/((s−1)ζ(s))) on Re s>Θ (removing the singularity at 1), normalized real on the right real axis. Its bounded-height part is bounded on the closed strip. Apply three lines to this logarithm times exp((s−it)²), gaining a fixed factor less than one in the logarithmic exponent. Taking initial slack sufficiently small gives the claim. If B(a)=1 use absolute convergence instead. The same interpolation starting from O(log(2+|t|)) for this analytic logarithm at any σ₀>Θ and ending at 1+ε' proves the stated upper bracket by taking the endpoint margins small.

We claim uniformly for 1≤x≤X,

    |V_m(x)| ≤ X^o(1) x^(B(a)+ε).

Indeed for any fixed b>B(a) the coefficients satisfy |μ(n)| m^ω(n)≤n^b exp(o(L)) by bounding all positive log excesses by m^(1/b)log m=o(L). This already suffices for a trivial exponent 1 using the absolute Euler product at 1+ε. When the desired exponent is below 1, apply Perron at a half-integer representing x, starting at 2 with height X⁴. On the line b=B(a)+ε and to its right the series has modulus exp(o(L)) up to that height by the improved reciprocal log bound, m=L^(a+o(1)), and the H_m estimate. There is no pole at 1. The two horizontal edges are negligible and the new vertical edge costs x^b exp(o(L)). Near-diagonal truncation uses the coefficient bound and harmonic summation at half-integers, giving O(x^(b+1) exp(o(L))/X⁴); outside the comparable range use the absolute product at 2. This establishes the claim. Integration and ε→0 give the upper statements, including at the endpoint β=B(a).

For the second assertion suppose the supremum of subsequential exponents were below 2B(a)−1. Take β strictly below B(a) with 2β−1 still above that supremum. At m=floor(L^a), for every fixed 0<η<1 and all X^η≤Y≤X, E_Y(m)≤Y^(2β−1) eventually. Otherwise reindex by a violating Y, since m=(log Y)^(a+o(1)) there too. The weighted integral from X^η onward then costs O(log X) by dyadic summation. Below X^η the absolute series at 2 costs exp(O(m)) X^(4η). Let η→0 to get shifted subpower growth, contradicting necessity. The zero exponent endpoint is automatic from E≥1. A diagonal subsequence realizes the supremum.

Consequently B(a)→Θ as a decreases to zero. Determining B(a) at positive a entails a growth problem for reciprocal zeta. In particular replacing B(a) by max(a,Θ) in the envelope without such a bound would require an extra argument.

## F34 | Pointwise lower exponent from a selected pole

For every integer sequence m=L^(a+o(1)), 0≤a<1, we have

    liminf log E_X(m)/L ≥ 2 max(Θ,a)−1.

F31 supplies a when needed. To detect any fixed zero ρ of real part θ>max(1/2,a), repeat the Gaussian inversion of F31 with s₀=ρ, U=qL, 0<q<1, N=0. Choose the left edge σ between max(1/2,a) and θ avoiding poles, take d small compared with q and the desired physical localization margin, and T large after d. Use P as in F31 but excluding ρ, clearing all other poles in the rectangle. Multiply the kernel also by (s−ρ)^(M−1) or (s−ρ)^(M−2) where M=m ord_ρ ζ, using the second only when M≥2. The added factors have degree O(m) and leave all physical and high-edge estimates unchanged. On the left edge the integral is exponentially small by −qL(θ−σ)+dL(θ−σ)²/2+o(L) in the exponent, using F32's H bound, valid independently of the energy premise. Only the selected residue remains.

The two residues are the value and first derivative at ρ of H_m times a common nonvanishing analytic factor, namely

    P(s)^m ((s−ρ)^(ord_ρ ζ)/ζ(s))^m exp(U(s−ρ)+dL(s−ρ)²/2)/s.

This factor and its reciprocal have modulus exp(o(L)) there, with logarithmic derivative O(L+m). At least one of |H_m(ρ)| and |H'_m(ρ)| is ≥exp(−o(L)). Indeed remove the at most one numerator with a zero within 4L^−5 as in F32. The remaining product and its reciprocal at ρ are exp(o(L)), and its derivative is at most exp(o(L)) by Cauchy on a fixed slightly smaller strip for the product. The removed numerator has derivative of magnitude comparable with log p at ρ. Applying the product rule also in reverse gives the assertion. When M=1 we have m=1 and H_m=1. Thus at least one residue has subexponential lower magnitude. On physical support [(q−ε)L,(q+ε)L] Cauchy–Schwarz bounds the integral by exp(o(L)−(θ−1/2)(q−ε)L)√E_X(m). The discarded tails are exponentially small as in F31. Send q to 1 and ε to zero, and then θ towards Θ if Θ>a.

For a=0, the upper proof of F33 with the fixed strict gain in the exponent of log reciprocal on any line right of Θ applies unchanged. Hence **every sequence of positive integer weights m=(log X)^o(1) has the ordinary full energy exponent 2Θ−1**, including unbounded weights. The integer restriction avoids the bank term of F1.

## F35 | Each moving sequence has the full envelope limsup

In fact for every deterministic integer choice m=m(X)=L^(a+o(1)), 0<a<1, made at all sufficiently large integer cutoffs,

    limsup log E_X(m)/L = 2B(a)−1.

If B(a)=max(Θ,a), F34 already suffices. Otherwise suppose the limsup is smaller and choose d strictly between that limsup and 2B−1 with B=B(a). Write b₀=d/(2B−1)<1. We detail two issues in adapting TWO T25–26: the left edge for H_m must exceed a and growing local Euler factors contribute zeros.

### Exponential residual beyond the prospective edge

Choose σ₀ with max(a,Θ)<σ₀<B. Use the F32 residual at moving heights, taking the small prime split with b strictly between max(a,Θ) and σ₀. On each fixed compact in Re s≥σ₀ translated to height t_X with log(2+|t_X|)=o(L) tending to infinity,

    log |P_X|, log |P_X'| ≤ [b₀(B−σ₀)+o(1)] L.

For this use the smaller of E_X(m)≤X^d and the universal prefix bound E_Y(m)≤Y^(2B−1) exp(o(L)) from F33 uniformly for 1≤Y≤X (apply its pointwise estimate then take ε down to zero). On dyadic Y the cost by Cauchy–Schwarz is exp(o(L)) Y^(1/2−σ₀) min(X^(d/2),Y^(B−1/2)); the maximum is at Y=X^b₀. All other factors in the residual have subpower upper bounds. On a right disk with left edge b₁>2 the residual costs exp((2−b₁+o(1))L).

Consequently the residual is exponentially small on every fixed compact of the translated domain

    Re s > σ₀+b₀(B−σ₀) =: b₁* < B.

Indeed take a right center C going to a sufficiently large fixed value, outer radius C−σ₀, inner radius κ(C−σ₀), and intermediate radius enclosing the tested compact. If its left margin from σ₀ is l>0, the improvement in the exponent by three circles tends as C increases to at least l(1−κ)/log(1/κ), which exceeds b₀(B−σ₀) for κ close enough to 1. This is the T26 mechanism with the improved left estimate.

### Propagation in the presence of local zeros

In the translated domain write P=P_X. We have log|P|≤O_K(L), and the same upper bound with o(L) for J. Also log|J|/L→0 in local L¹: each small numerator has uniformly bounded negative log integral on a fixed rectangle since log⁻|1−p^(σ_p−s)|≤log⁻|1−p^(σ_p−Re s)| with σ_p=log m/log p, and each denominator-free numerator contributes O(log L) above. There are O(L^(a/b+o(1))) terms. The local zero count for J is o(L), even allowing O(log p) heights per prime. On a right open set log|P|/L→0 in local L¹ as well: the right approximation is exponentially accurate, and one can choose a point with log|P|=o(L) in every small disk by the F32 abscissa avoidance. Jensen and Harnack on a slightly larger right disk with log upper bound o(L) then give the L¹ assertion by factoring the o(L) zeros, using local integrability of log distance.

We show this L¹ convergence propagates across the connected domain. At a fixed point near the boundary of the region already reached take a nearby point in the good open region. Choose centers tending to this good point with both log moduli o(L), possible by L¹ convergence on progressively smaller disks. The relative circle estimate of TWO T25 on a fixed surrounding disk gives some radius between r and 2r with both moduli ≥exp(−εL), where r>0 is fixed depending only on the outer bound, ε and available margin. For clarity, normalize the outer disk to radius 1. Factor out Blaschke zeros inside an intermediate radius R between 3/4 and 7/8. Jensen gives total central log loss O(L). Harnack bounds the quotient loss relative to center by O(rL), and that from zeros at distance ≥√r by O(√r L) using their positive harmonic negative log inside √r. The closer zeros number O(L/log(1/r)); each relative loss averaged in radius over [r,2r] is O(1) by integrating log⁺(|α|/||α|−t|) for zero α. Add the losses for both functions before choosing the radius. This proves the simultaneous estimate.

Choose ε smaller than one third the local residual exponent. Division by JP gives exponentially small R of F32 on this circle. Integration counts equal numbers of zeros of P and J inside, hence only o(L) for P. Factor these zeros out by disk Blaschke products on the selected circle. On a smaller concentric disk their normalized log moduli tend to zero in L¹ by the uniformly bounded integral of each log singularity. The remaining normalized harmonic log is bounded above, with central lower bound by the good center, hence is locally precompact there by Harnack. Every subsequential limit vanishes on the overlap with the previously good region, so vanishes identically. This extends local L¹ convergence by a fixed radius independent of the good point near the boundary. Connectedness gives convergence throughout.

Finally integrate R(z)/(z−s) on such circles around desired points, with centers converging to s. As in F32, principal parts from inside cancel; for the analytic quotient terms the normalized harmonic logs now tend locally to zero, giving small derivatives on interior disks. More explicitly take a slightly larger disk where the preceding factorization has o(L) zeros and normalized harmonic part tending to zero on interior compact sets. Choose the integration circle strictly inside it by radial log averaging, so both |P| and |J| are ≥exp(−o(L)) there. The outside principal fractions cost O(1) each. Thus mζ'/ζ=o(L) on compact translates to the right of b₁*. Applying F33 necessity with L=(log |t|)^(1+δ) forces B≤b₁*, a contradiction. The earlier tempting use of a raw X^d bound as a shifted subpower bound would miss the prefix dependence of m; the two-bound interpolation above supplies the necessary slope.

## F36 | A simultaneous prime and composite distinction through nearly √log X

For every fixed ε∈(0,1/2) and all sufficiently large X, **the ordinary E_X polynomial has exactly two roots in |t−m|<1/4 for each composite m≤L^(1/2−ε), and four there for each prime m in that range**. The count at 1 is two. More precisely it always has two roots at distance at most exp(−c√(L log L)), and at primes the other two obey

    t−m = −m(m+1) log m/L · (1+o(1)).

All roots counted are simple. The asymptotics are simultaneous over the stated range. Here and below zeros are counted with multiplicity until simplicity is established.

### Uniform bank

For l=log x≥L/2, x≤X put W=√(L log L), T=exp W, d=ceil(m+1). Move the Perron line from 1+1/l to 1−b with b=c₀ log log T/log T and sufficiently small c₀>0. The log-log zero-free strip of TWO T21 permits the move, and |log ζ|≪log log T along the shifted rectangle edges away from the fixed neighborhood of 1. To justify the log bound, at each sufficiently large |v| use a disk of radius a small constant times log log |v|/log |v| centered just to the right of 1 with radius twice its center distance to 1. The disk is zero-free by T21, log|ζ|≪log log |v| by its growth bound, and the center Euler log satisfies the same bound. Borel–Carathéodory on a slightly smaller disk covers the requisite σ range by choosing c₀ small. Bounded heights away from 1 use compactness, and near 1 take out the simple pole. On the left line the log of the pole factor costs O(log L). The H upper estimate is exp(O(m log L)) on the rectangle: below 4m bound numerators by 1+|t|p^(−σ), denominators by logs O(m p^(−σ)), and above use quadratic convergence. Here b log m=o(1). Thus the vertical and horizontal errors are O(x exp(−cW)) for |t−m|≤1/4 since m log L=o(W).

For clarity on truncation with growing d, in an interval of length h near x count ordered d-tuples by choosing a largest coordinate. The other product q≤(2x)^(1−1/d) and its multiplicities d_{d−1}(q) give at most

    d [h+(2x)^(1−1/d)] (1+log(2x))^(d−1)

up to an absolute constant, by bounding Σd_{d−1}(q)/q. The F10 kernel argument then costs O(x exp(−cW)) since l/d≫W and d log L=o(W). The complementary range uses ζ(1+1/l)^d. Half-integer rounding changes the bank negligibly by differentiating its x dependence with T fixed; the same crude bounds suffice.

Separate from B(t,1+u) only the numerator 1−t m^(−1+u) if m is prime. Call the remaining factor A_m(t,u), and set e=1 at primes and 0 otherwise. For 0≤u≤b,

    exp(−O(m log L)) ≤ |A_m(t,0)| ≤ exp(O(m log L)),
    A_m(t,u)/A_m(t,0) = 1+O(b m log²(2m)) = 1+o(1).

Indeed the denominators q^(1−u)−t for primes q≠m up to 4m are bounded below in modulus by a constant times |q−m|, since q−q^(1−u)=O(bm log(2m))=o(1). The sum of the absolute u-logarithmic derivatives of those numerators is O(m log²(2m)) by the harmonic sum. Denominator factors cost the same bound, primes above 4m cost O(m log(2m)) by differentiating the combined quadratic tail, and the regular pole factor costs O(m+1). This proves the ratio and the crude lower bound follows by the same separation at zero.

Put D_m(t)=A_m(t,0)/Γ(−t), holomorphic with just one simple zero in this disk, at m. The bank calculation gives

    V_t(x)= x l^(−1−t) D_m(t) Q_m(t,l) + O(x exp(−cW)),
    Q_m(t,l) = 1+o(1)                                            (e=0),
    Q_m(t,l) = −(t−m)/m − (t/m)(t+1)log m/l
                  + o(|t−m|/m + m log m/l)                        (e=1).

Here Q is exactly the normalized bank integral with A_m(t,u)/A_m(t,0) and the separated local factor. For e=1 expand exp(u log m) to first order. Integrating u^t e^(−lu) and u^(t+1)e^(−lu) gives the two terms, and the absolute error follows using Γ(Re t+1)/|Γ(t+1)|=O(1) by Stirling. The second-order error is O(((m+1) log m/l)²). Extending the main gamma integrals past b costs exp(−cW) after normalization since bl≫m log L. This also justifies the formula at the zero of D_m by analyticity.

### Counting and splitting

Normalize the energy by L^(2+2t)/(X D_m(t)²) **only on the comparison circles**. On |t−m|=1/4 the normalized value is 1+o(1) for e=0 and ((t−m)/m)²(1+o(1)) for e=1. To see this, insert the bank for x≥√X, write v=log(X/x) and use (L/l)^(2+2 Re t)≤exp(O((m+1)v/L)), so integration against exp(−v) concentrates at bounded v. The smaller x contribute negligibly even after scaling since |V_t(x)|≤x(1+L)^d by divisor summation. Stirling and reflection on the circles show |D_m(t)|≥exp(−O(m log L)), so all exponentially small errors are negligible. Rouché applied after restoring the analytic factors gives the counts.

For a prime let Δ=m(m+1)log m/L=o(1) uniformly. On |t−m+Δ|=ηΔ with any fixed 0<η<1/2 the normalized energy is ((t−m+Δ)/m)²(1+o(1)) by the same argument, now using the second main term and l/L→1 for bounded v. The D_m lower estimate still holds since |t−m|≫1/L there. This circle therefore encloses two roots. Taking η arbitrarily small gives the satellite location. At m itself the bank vanishes, so ||U(m)||≤√X exp(−cW) after reducing c. The derivative norm is ≥√X exp(−o(W)) by differentiating the bank at its simple zero using Cauchy's formula for the uniform error (Q_m(m,l) has size comparable to 1 or Δ/m on x∈[X/2,X]). Second derivatives have norm at most √X exp(o(W)) by Cauchy and the divisor bound. The quadratic argument of F11 yields two roots with distance asymptotic to ||U(m)||/||U'(m)||. Each of the disjoint disks counting two must contain a simple conjugate pair since E_X(t)>0 for real t.

In particular, for a sequence m=L^(a+o(1)) with 0≤a<1/2 the nearer pair radius has log divided by L equal to (log E_X(m)/L−1)/2+o(1). F34–35 give limsup B(a)−1 for a>0 and limit Θ−1 at a=0. This is a multi-integer version of the terminal root measurement.

## F37 | A smooth history with an exact moving-weight exponent

To separate the frequency issue in F33 from the arithmetic saddle, use a second observable

    Ṽ_t(x)=Σ μ(n)t^ω(n) exp(−n/x),
    Ẽ_X(t)=1+∫₁^X Ṽ_t(x)² dx/x².

Here t is the weight, complex squares again mean ordinary squares, and 0^0=1. The series and finite-X energy are entire in t by local domination. This differs from the raw history of reading 04. For every positive integer sequence m=L^(a+o(1)), 0≤a<1,

    log Ẽ_X(m)/L → 2 max(Θ_ζ,a)−1.

Indeed the bilateral Mellin transform in log x is Γ(s)H_m(s)/ζ(s)^m for Re s>1, by termwise integration. In F31 and F34 replace 1/s by Γ(s), which is nonzero and analytic in the fixed rectangle and bounded on the right line. The same saddle and pole arguments apply without any change of exponent. For the negative physical tail u<0 use |Ṽ_m(e^u)|≤C exp(2u+O(m)) by exp(−v)≪v^(−2), which also handles the positive tail. This proves the lower bound.

For σ>max(Θ,a), use Mellin inversion and shift to σ. The H_m upper bound of F32 is exp(o(L)) there, and 1/ζ has at most polynomial growth by the zero-free margin (or absolute convergence if σ>1). The fixed strip gamma decay exp(−π|Im s|/2) times a fixed polynomial absorbs these bounds after raising the reciprocal to power m, costing exp(O(m log(2m)))=exp(o(L)). Thus |Ṽ_m(x)|≤x^σ exp(o(L)) and integration gives the upper bound. In particular, the limsup of log(E_X(m)/Ẽ_X(m))/L is precisely 2(B(a)−max(Θ,a)) for a>0 by F35. If a=0 the log ratio is o(L).

## F38 | A prime satellite can move to a composite integer

Let m→∞ through positive integers with

    m² log m / L → d

for a fixed positive integer d. Then for all sufficiently large indices, the smoothed energy Ẽ_X has **four roots in |t−m|<1/4 if m+d is prime, and two otherwise**. This is a change in the local count from F36. For example take m=p−1 at odd primes p→∞ and L=m² log m. Here a composite weight eventually carries four roots. We also locate the closest pair below.

### Bank at the larger scale

For l=log x between L/2 and L, use Mellin inversion with Γ(s) H_t(s) ζ(s)^(−t). Shift from 1+1/l to 1−b, b=c log log L/log L, at height T=L², cutting from 1 leftward. Choose c small by TWO T21. As in F36 the log zeta bound on the edges is O(log L), with the branch taken from the right. Uniformly for |t−m|≤1/3 on this path, log|H_t| is bounded above by O(m^(1/(1−b)) log L) by separating small primes at (4m)^(1/(1−b)). This is o(bL). Right-line tails and horizontal edges are negligible by gamma decay. Write

    B̃(t,u) = Γ(1−u) H_t(1−u) ((−u)ζ(1−u))^(−t).

The bank formula is

    Ṽ_t(x) = x l^(−1−t) C(t,l)/Γ(−t) + O(x exp(−c' bL)),
    C(t,l) = l^(1+t)/Γ(1+t) ∫₀^b e^(−lu)u^t B̃(t,u)du.

Constants are independent of the sequence eventually, for fixed d. In particular the smooth integer value is exponentially small on the scale bL. No approximation of the position of a prime is used in this formula.

### Concentration in the bank

Put u₀=m/L, p₀=m+d whether prime or composite, and e=1 if p₀ is prime, 0 otherwise. Factor from B̃ the numerator 1−t p₀^(u−1) when e=1, calling the remaining analytic factor A(t,u). Then for |t−m|≤1/3,

    exp(−O(m log L)) ≤ |A(t,u₀)| ≤ exp(O(m log L)).

For primes q≤4m other than p₀, |q^(1−u₀)−t| is bounded below by c_d |q−p₀|. Indeed the function q↦q^(1−u₀) has derivative 1+o(1) there, and p₀^(1−u₀)=m+o(1). For large primes use absolute quadratic convergence. For 0≤u≤C m/L with C fixed, the ratio A(t,u)/A(t,u₀) has modulus at most exp(O_C(m log² m |u−u₀|)): bound each numerator ratio by 1+O_C(m log m |u−u₀|/|q−p₀|) for q≤4m and sum. The other factors admit the same bound by logarithmic differentiation. On |u−u₀|≤m^(2/3)/L the ratio tends uniformly to 1, since the exponent there is O(m^(−1/3) log m)=o(1) and the individual changes are small. Throughout this central interval,

    m(1−t p₀^(u−1)) = −(t−m)+o(1).

For l=L−v with 0≤v≤L/m, the normalized integrand e^(−lu)u^t l^(1+t)/Γ(1+t) is bounded in absolute value by a constant times a gamma probability density of shape 1+Re t. Its mean differs from u₀ by O(1/L); outside the central interval the mass is O(exp(−c m^(1/3))) by exponential Markov. The ratio bound above costs at most exp(O_C(log m)) up to C m/L, so this tail remains negligible.

For larger u a uniform tail argument is needed. Up to u=1/log m the same ratio upper bound holds with absolute constants after replacing the split 4m by 16m (q^u bounded for small q, and m q^(u−1)≤1/2 on the tail). Its exponent O(m log² m u) is o(Lu); choose C large for the gamma tail. For 1/log m≤u≤b use the crude upper bound exp(O(m^(1/(1−b)) log L + m log L)) for the ratio, still exp(o(Lu)). Polynomial factors from the removed numerator are harmless. This proves uniformly on 0≤v≤L/m,

    m^e C(t,L−v)/A(t,u₀) = 1+o(1)       if e=0,
                           −(t−m)+o(1)    if e=1.

For L/m<v≤L/2 the normalized ratio is bounded by a fixed power of m by the same cutoff C m/L and tail argument (take C large for l≥L/2). In energy estimates the factor e^(−v)(L/l)^(2+2 Re t) then makes this range negligible. For x≤√X use the absolute series estimate |Ṽ_t(x)|≤C x^(1+1/L) ζ(1+1/L)^ceil(m+1), costing only exp(O(m log L)) beyond x.

### Count

On |t−m|=1/4 normalize Ẽ_X by

    L^(2+2t) m^(2e) Γ(−t)² / (X A(t,u₀)²).

The normalized values converge uniformly to 1 if e=0 and to (t−m)² if e=1, by integration in v with the preceding estimates. Restoring the analytic factors before applying Rouché gives two or four roots since the reciprocal gamma has a simple zero at m. Repeating on any fixed smaller positive radius gives convergence of all counted roots to m. This is a smooth weight test. No root-count assertion for the raw polynomial at this crossover is needed.

## F39 | Separating the two scales at collision

For e=1 define R(t,l)=m C(t,l)/A(t,u₀), with b and u₀ held fixed within a given X. Uniformly on |t−m|≤1/4 and L−L/m≤l≤L,

    ∂_t R=−1+o(1),     l ∂_l R=d+o(1).

The first follows from F38 on a slightly larger disk. For the second integrate the derivative of the normalized gamma kernel by parts, obtaining minus the same normalized integral applied to u ∂_u B̃, plus an exponentially small boundary term. On the central set the logarithmic derivative of A is O(m log²m), so after multiplication by u and by the scaled removed factor its contribution is o(1). The differentiated local factor contributes m t u log p₀ p₀^(u−1)=d+o(1) after the minus sign. Tail estimates still hold: differentiate the finite small-prime product termwise, bounding each omitted factor through its denominator at u₀ as in F38, costing at most an extra polynomial in m on u≤1/log m. On the larger tail use direct product differentiation with the same split at (4m)^(1/(1−b)). Thus no reciprocal of a zero along the path is required.

In particular R(m,L) and R(m,L−1) differ by (d+o(1))/L, and |R(m,L−v)|≫1/L on a subinterval of [0,2] of uniformly positive length by the derivative bound. This gives

    ||Ũ'(m)||=√X exp(o(L)),   ||Ũ(m)||≤√X exp(−c bL)

where Ũ is the augmented smoothed history. The first estimate on both sides has log error O(m log L+log L) by F38, Stirling and differentiation of the uniform bank error via Cauchy. The second uses the vanishing bank and the smaller-x estimate. The same inequalities follow directly when e=0. Since second derivatives are bounded by √X exp(O(m log L)) by Cauchy and the absolute series, F11's quadratic scaling gives a simple pair within exp(−c' bL) of m. By F37 its radius is X^(Θ−1+o(1)), even when the satellite moves into the same quarter disk.

### Tuning the collision

For each sufficiently large m with m+d prime one can choose L=L_m so that C(m,L)=0 and m² log m/L→d. Indeed vary m² log m/L in [d−η,d+η] with 0<η<1/8. The F38 proof gives R(m,L)=d−m² log m/L+o(1) uniformly by the shifted local factor, while the other factors remain nonzero. The real bank integral is continuous including the slowly varying cutoff b. The intermediate value theorem and the same uniform expansion give the conclusion.

At this tuned value set t=m+z/L. Then

    L R(t,L−v)=−z−d v+o(1)

uniformly for bounded z,v, with majorant O(1+v) for bounded z up to v=L/m by the derivative estimates. Divide the energy on fixed circles about −d±id by the factors of F38, additionally multiplying by L². The normalized limit is ∫₀^∞(z+d v)²e^(−v)dv=(z+d)²+d². The scaled tail v>L/m is negligible as before. Thus the second simple pair has

    t=m+(−d±id+o(1))/L.

Changing X to a nearest integer leaves the asymptotic unchanged: the log cutoff changes by O(1/X), the bank endpoint change is exponentially small and the l derivative above controls the remaining change. This yields two different approach rates to the same composite integer when d=1.

## F40 | Critical crossover at the finer scale m²

There is a sharp distinction within the regime a=1/2 of F37. Let m→∞ through integers, h=log m, L/(m²h)→λ with 0<λ<∞. Define

    D(α)=max_{y real} −Re E₁(4α+4iy)/2,   α>0,
    E₁(w)=∫₁^∞ exp(−wv) dv/v,
    Φ(λ)=2 inf_{α>0} [D(α)+αλ].

Then the following dichotomy holds:

    log Ẽ_X(m)/m² → Φ(λ)     if Θ=1/2,
    log Ẽ_X(m)/m² → +∞       if Θ>1/2.

The second line follows from F37. The first is developed below. In particular the test does not require knowing the finite constant in advance: boundedness of the left side on any unbounded sequence at fixed λ suffices for RH. This replaces an arbitrary ε in the exponent by a concrete m² scale. The plateau value when λ≥4/π is

    Φ(λ)=Ci(π/2)=−∫_{π/2}^∞ cos(v) dv/v.

This number lies strictly between zero and one, as seen from the positive integral below. Thus at X=m^(2m²) a single strict inequality Ẽ_X(m)<exp(m²) on an unbounded sequence is equivalent to RH.

### F40a. Maximizing the compensated Euler term

Write u=4α, v=4y≥0, w=u+iv and r=|w|. Since E₁'(w)=−exp(−w)/w, the derivative of −Re E₁(w)/2 in v has the sign of sin(v+arg w). The positive local maxima occur at v+arg w=(2j+1)π, j≥0. At those points exp(−w)=−exp(−u) w/r. Using E₁(w)=exp(−w)∫₀^∞ exp(−s)/(w+s)ds (by Laplace integration), the value equals

    exp(−u)/2 ∫₀^∞ exp(−r z) (1+(u/r)z)/(1+2(u/r)z+z²) dz.

At fixed u the integrand decreases strictly with r≥π/2 for z>0: the logarithmic derivative is −z plus

    (u/r²) z(1−z²)/[(1+(u/r)z)(1+2(u/r)z+z²)] < z.

Thus the first maximum is the unique positive maximizer. The function at zero is negative and tends to zero at infinity by integration by parts. Denote the first v by v(u); it increases from π/2 to π as u increases from zero to infinity. The maximum differentiates as

    D'(α)=−2 exp(−u)/sqrt(u²+v(u)²).

Consequently −D' decreases strictly from 4/π to zero. If λ<4/π the optimizing w satisfies w exp(w)=−2/λ with 0<Re w and π/2<Im w<π. Otherwise α→0 gives the infimum. The integral above at u=0 gives 0<2D(0)≤2/π<1 and equals the stated Ci by taking the right-hand limit (integration by parts controls oscillatory tails uniformly). This proves the asserted plateau formula for Φ.

### F40b. Vertical estimates in the boundary case

Suppose Θ=1/2. Uniformly for s=1/2+α/h+it, α>0 fixed, |t|≤m⁴, one has

    log |H_m(s)| ≤ −(m²/2) Re E₁(4α+4ith) + o(m²),

with equality up to o(m²) when th ranges over a small fixed interval about the first maximizing y. To see it, primes ≤m² have total upper log O_α(m²/h) by summing log(1+m/√p)+O(m/√p) with prime counting. Near the indicated phase the same bound is two-sided: for p comparable with m² the phase t log p tends uniformly to twice th, strictly away from zero modulo 2π, and for p below a sufficiently small constant times m² the numerator has magnitude bounded below by 1. Above m² one has |m p^(−s)|≤exp(−2α)<1. The summed cubic error is O_α(m³ Σ_{p>m²}p^(−3/2))=O_α(m²/h). The linear terms cancel and the denominator quadratic term costs O_α(m). This leaves −m²/2 times the real part of Σ_{p>m²}p^(−2s).

Here is a uniform replacement of the latter sum by the exponential integral. Under the boundary case,

    Σ_{p≤Y} p^(−2it) = ∫₂^Y v^(−2it)dv/log v + O(Y^(3/4) log^C Y)

for Y≥m², |t|≤m⁴. Indeed apply truncated Perron to −ζ'/ζ(z+2it) with initial line 1+1/log Y, height 10Y⁴, and half-integer cutoff. Shift to Re z=3/4. The logarithmic derivative on the vertical and horizontal edges is O(log(2+|Im z+2t|)) away from the pole by the fixed-margin log disk estimate and Cauchy, including bounded heights on the vertical line. The residue is Y^(1−2it)/(1−2it), truncation is O(log²Y) or smaller by the absolute coefficient bound, and the shifted integral costs O(Y^(3/4)log² Y). Prime powers cost O(√Y log²Y). To divide out the log weight one needs the same bound down to lower cutoffs: for 2≤v≤Y use height 10Y⁴, starting at 1+1/log v. This gives O(v^(3/4) log^C Y) uniformly, enough for partial summation. A further partial summation against v^(−1−2α/h) gives error o(1) on the tail from m². The continuous integral is exactly E₁(4α+4ith) by log v=2h times the integration variable.

On the same vertical line the reciprocal contributes log⁺|ζ(s)^(−m)|=O_α(m log(2+|t|) log h) by the disk argument of F19. Near the maximizing height |t|=O(1/h) both log signs cost O(m) by ζ(1/2)≠0. At |t|>m⁴ use the crude O_α(m²) upper log for H_m by absolute summation of the quadratic tail and the same reciprocal bound; Γ decay dominates. Therefore

    |Ṽ_m(x)| ≤ x^(1/2+α/h) exp(m²(D(α)+o(1)))     (x>0)

by Mellin inversion and the shift of F37, uniformly in x. At the maximizing height the full transform Γ(s) H_m(s)/ζ(s)^m has modulus exp(m²(D(α)+o(1))). Its physical integral converges there by the upper estimate at α/2 and the small-x bound. This proves both upper and lower transform estimates without assuming phase alignment of a sharp partial sum.

### F40c. Localization and lower bound

For α>0 let q=−D'(α) and require q<λ. In u=log x the absolute integral of the transformed history outside [(q−η)m²h,(q+η)m²h] is exponentially smaller than the full transform for any sufficiently small fixed η>0. Indeed on the left use the upper estimate with α+δ and on the right with α−δ. The respective exponents after division by m² are bounded by

    D(α+δ)+δ(q−η),    D(α−δ)−δ(q+η),

up to o(1); the integration factors h/δ are harmless. Both are strictly below D(α) for sufficiently small δ by differentiability. The remaining interval lies inside [0,L] for η small. Cauchy–Schwarz there gives

    liminf log Ẽ_X(m)/m² ≥ 2[D(α)+α(q−η)].

Let η→0 and q increase to min(λ,4/π). This gives Φ(λ). Conversely integrate the upper estimate of F40b up to X and take the infimum over α to get the matching limsup. All conclusions of F40 are thus alternatives in an unconditional dichotomy. The estimate placing the arithmetic values in the finite alternative remains open.

## F41 | An integer square-sum test with a fixed threshold

The following variant of F40 removes exponential weights, continuous integration and approximate root finding from the test. Fix any sequence of integers X=X_m with log X/(m² log m)→λ in (0,∞). For integer m≥2 put k=m³ and

    A_j = Σ_{1≤n≤X/j} μ(n) m^ω(n) (X−jn)^k,
    Z = X^(2k+1),     N = Z + Σ_{j=1}^X A_j².

Then

    log(N/Z)/m² → Φ(λ)  if Θ=1/2,
    log(N/Z)/m² → +∞    if Θ>1/2.

In particular **N < 2^(m²) Z for infinitely many m** is equivalent to RH. One can use X=m^(m²), X=m^(2m²) or the coarser illustrative choice X=m^(4m²). The ingredients of the inequality are integer prime selections, colors, powers and squares. An ordered collection of m distinguishable colors gives m^ω(n) choices for the occupied prime positions of each squarefree n. The sign is the square of the quarter-phase product. No rounding of the threshold is required.

### Riesz smoothing

Set W(x)=Σ_{n≤x} μ(n)m^ω(n)(1−n/x)^k. Its Mellin multiplier is

    K_k(s)=∫₀¹ (1−u)^k u^(s−1)du = (1/s)∏_{j=1}^k j/(s+j).

For σ in any compact positive interval, |K_k(σ+it)|≤1/|s|, and on compact s-sets its modulus is comparable to k^(−σ) by the gamma ratio. For |t|>m⁴ it is at most |s|^(−1)(k/|t|)^k. Thus F40b,c apply verbatim to W with this multiplier in place of Γ: in the moderate range integration costs at most polynomial factors, and above m⁴ the tail absorbs exp(O(m²+m log h log(2+|t|))). Mellin inversion follows also by ordinary Fourier inversion on the absolutely convergent line, since the kernel transform is integrable. Differentiation in log x multiplies the transform by s, still integrable with the same exponential estimate. In particular in the critical case, for fixed α>0,

    |W(x)| + |x W'(x)| ≤ x^(1/2+α/h) exp(m²(D(α)+o(1))).

In the other case F34's selected-pole lower bound applies to W. In that construction multiply the series by K_k(s) instead of 1/s. The factor has no zeros, costs only O(log k) in log magnitude and logarithmic derivative on fixed compact subsets of Re s>0, and has the same crude upper bound as 1/s on the initial line. Hence for every fixed λ'>0 and X'=exp(λ'm²h),

    liminf log(1+∫₁^{X'} W(x)²dx/x²)/log X' ≥ 2Θ−1

if Θ>1/2. Indeed m=(log X')^(1/2+o(1)) and any selected θ>1/2 is admissible.

### Uniform grid

Write y=1/x. Then N/Z=1+X^(−1)Σ_{j=1}^X W(X/j)². Under Θ=1/2 the pointwise bound gives limsup ≤Φ(λ) after logarithm and normalization by m², since the harmonic sum costs exp(o(m²)). Choose any 0<λ'<λ and Y=exp(λ'm²h). The error in replacing the integral of W(1/y)² on [1/Y,1] by its grid sum there is at most (total variation plus twice the supremum)/X. By the derivative bound this is O(Y^(1+2α/h) exp(O_α(m²))/X)=o(1). Thus the lower limit is at least Φ(λ') by the continuous result; send λ' to λ using continuity of Φ. If Θ>1/2 use instead λ'<λ/4. The absolute series at 1+1/h gives |W(x)|+|x W'(x)|≤(1+k)x^(1+1/h)ζ(1+1/h)^m. Hence variation and supremum on this shorter interval cost Y^(2+o(1)), giving the same negligible quadrature error. Positivity of all remaining squared terms and the selected-pole lower bound force divergence on the m² scale. This completes the integer test.

## F42 | Finite controls and native arithmetic

The installed native menu has no colored squarefree Riesz grid summation. The direct evaluator integers.py uses samcalc_v3_0.py sieve_mobius_omega and arbitrary-precision integer sums. Nplus removes only the Möbius signs, retaining the support. The values below are floors of one million times the indicated ratios. Full integer numerators and denominators are in integers.jsonl.

|m|X|N/Z scaled|Nplus/Z scaled|unscaled threshold|
|---:|---:|---:|---:|---:|
|2|16|1017895|1246910|16|
|2|256|1149905|17759010|16|
|2|65536|1901602|14937146756|16|
|3|19683|4579784|2315425439|512|
|4|65536|12306044|8353723326|65536|
|5|390625|168432556|94000723785|33554432|
|6|46656|35321966|2205969269|68719476736|

All signed values are below threshold. The unsigned comparison exceeds it in rows 2–4. These are finite observations at different m and λ. The asymptotic unsigned failure follows already from j=1: squarefree n≤X/(2k) contribute at least a constant times X^k each since (1−1/(2k))^k≥1/2. At least a constant fraction are squarefree by the union bound Σ_{d≥2}1/d²<1. Thus Nplus/Z≫X/k² and the normalized log diverges at every fixed λ. Discarding signs cannot give the estimate in F41.

Duck 2.3.5 core 0.11.3 GEN5_SIGNED_LOG_COMBINE evaluated the two signed differences from 16 at m=2, X=65536, using exact fractions from the grid (192 bits for interval fields). FOUR_MARGIN_N and FOUR_MARGIN_NPLUS both returned COMPLETED. Exact signs were negative and positive respectively. The two engine tasks both requested ordinary exact signed arithmetic. Sign removal was a comparison in the local calculation. No control_outcome field was returned for these ordinary tasks.

## F43 | Computing the same test with fewer integer sites

The direct calculation loops through every j and n. A quotient calculation uses O(poly(m,log X) X^(2/3)) integer operations, and raw sieve inputs only through B=floor(X^(2/3)). This is an operation count; integer widths matter for runtime.

The Dirichlet coefficients c(n)=μ(n)m^ω(n) obey c*1^{*m}=h with local series (1−mz)/(1−z)^m, so h(p)=0 and

    h(p^j)=binom(m+j−1,j)−m binom(m+j−2,j−1),    j≥1.

Thus h is supported on powerful numbers (each occupied exponent ≥2). They are uniquely a² b³ with b squarefree, hence number O(√X) via Σ b^(−3/2). Enumerate them by increasing prime choices up to √X with allowed exponents. Set c₀=h and c_i*1=c_{i−1} for i=1,…,m. For n≤B ordinary triangular multiples subtraction costs O(mB log B) and gives all small coefficients without a Möbius sieve. For Q={floor(X/j):1≤j≤X} and 0≤r≤k define F_i(y)=Σ_{n≤y} n^r c_i(n). Compute F₀ by the sorted powerful list. For each i, small y by direct prefixes and larger y in ascending order by

    F_i(y) = F_{i−1}(y) − Σ_{j=2}^y j^r F_i(floor(y/j)).

All required quotients remain in Q because floor(floor(X/a)/b)=floor(X/(ab)). Group equal quotients, using power sums precomputed through degree 2k at endpoints in Q∪{0} by telescoping consecutive powers. Large y take O(Σ_{j≤X/B} √(X/j))=O(X/√B) groups per moment and stage. The final polynomial on the block floor(X/j)=y is

    A_j=Σ_{r=0}^k binom(k,r)(−j)^r X^(k−r) F_m(y;r).

Square it and sum by power sums at the two block endpoints. Since |Q|≤2√X this gives the claimed cost. The implementation quotient.py uses samcalc_v3_0.py sieve_primes and integer root routines. The number of powerful recursion nodes is O(√X), since each is already an admissible product and each new prime loop either terminates or generates a child. All intermediate bit lengths are polynomial in m and log X by elementary divisor and power bounds. In contrast to the direct grid, no prime source beyond √X is queried.

## F44 | Grid checks at larger cutoffs

The quotient computation agreed in N and Z exactly with the direct program for (m,X)=(2,16),(2,256),(2,65536),(3,19683),(4,65536). Here are the additional cutoffs. Entries in the last column are again floors after multiplying the ratio by one million.

|m|X|B|powerful sites|distinct quotients|scaled N/Z|
|---:|---:|---:|---:|---:|---:|
|2|16777216|65536|8523|8191|2647359|
|3|4782969|28387|4502|4373|53041748|
|2|1073741824|1048576|69694|65535|3309471|
|3|387420489|531441|41694|39365|278718555|
|4|16777216|65536|8523|8191|402001366|

The first two additional records and five overlaps are in quotient.jsonl. The last three use large.py with arguments 2 30, 3 18 and 4 12 respectively; the second argument is the exponent of m in X. All signed ratios in this table lie below the fixed threshold for that m. The largest X used 65,535 quotient sites. No cutoff in these tables serves as an asymptotic bound.

## F45 | One-sided detection near a single prescribed scale

The F41 test can use only one direction of a signed measurement, in a short band around X=m^(m²). Let L=log X. Under Θ>1/2 choose any fixed zero ρ=θ+iγ with θ>1/2, γ>0, taking the lowest positive ordinate on that vertical line. We construct a positive averaging kernel centered at L+O(1), with width O(m) plus Gaussian tails, whose integral against W(e^u) is at least exp(θL−o(L)) for either prescribed sign, after a bounded adjustment of the center. Here W is the Riesz sum in F41.

Choose σ∈(1/2,θ) separated from the real parts of zeros at height v by at least c(1+|v|)^(−3) there. Such a choice follows by removing intervals of summable total length by the local Jensen bound in F19. For each unwanted pair β±iτ to the right of σ, with τ>0, take a two-point probability on 0 and π/τ whose masses have ratio 1:exp(βπ/τ). Its Laplace transform has zeros at the pair, and no zero at ρ by the lowest-ordinate choice. Use m copies per multiplicity. The lengths summed before repetition by m are finite by the density proof in ../THREE/REPORT.md T8a: at any fixed σ>1/2 the count up to T is O(T^(1−κ)) for some κ>0. Thus convolution gives a positive law supported in [0,Cm]. Its transform is the m-th power of a fixed entire function nonzero at ρ (use uniform summability of deviations from one on compact sets). For the selected pair use the corresponding two-point law M−j more times, where M=m ord_ρ ζ and j=1 or 2. Denote the resulting transform by J_j(s). It removes all other poles in this half-strip and leaves at most order j at the selected pair.

Consider the inverse integral on Re s=2 of

    exp(Us+s²/2) J_j(s) K_k(s) H_m(s)/ζ(s)^m,   U=L+O(1).

It equals the average of W(e^u) against the probability density of U minus the compact shift and a standard Gaussian, by Fourier inversion. Shift to σ. On the selected line and on horizontal edges tending to infinity chosen similarly away from zero ordinates, 1/ζ costs exp(O(log²(2+|t|))) by F19's disk argument with polynomial distance. H_m costs exp(o(L)) by F32 since m=L^(1/2+o(1)) and σ>1/2. The Gaussian absorbs the reciprocal to power m: the maximum of C m log²(2+|t|)−t²/4 is O(m log²(2m))=o(L). J_j is bounded by 1 there. Thus the shifted integral costs exp(σL+o(L)).

At ρ, after factoring out exp(Us), the first residue is a constant times H_m(ρ) with multiplier of size exp(o(L)) in the two-sided sense. For j=2 the residue after factoring exp(Uρ) is a constant times

    H'_m(ρ) + (U+c_m) H_m(ρ),     |c_m|=O(m+log k+1).

The multiplier again has two-sided size exp(o(L)), since the selected factor has a simple zero and the rest is a fixed nonvanishing analytic product to power m times K_k and fixed local factors. By F34, max(|H_m(ρ)|,|H'_m(ρ)|)≥exp(−o(L)). If |H_m(ρ)|≥|H'_m(ρ)|/L² use j=1. Otherwise use j=2 with derivative dominant. Vary U through one full period [L,L+2π/γ]. The conjugate sum can take either sign at size exp(θL−o(L)), with the smaller coefficient uniformly negligible in the second case.

For explicit dyadic boundaries let J=floor(log₂ X), H=m ceil(log₂ m), and keep x between 2^(J−H) and 2^(J+H). The log distance from U to either edge is asymptotic to m log m, so even after allowing the O(m) shifts the Gaussian tails cost exp(−Ω(m² log² m)) against the crude bound exp(2u+O(m)). This proves the stated signed mass for the restricted band. It is essential that the positive filters have total length O(m); an unrestricted signed test would give only absolute magnitude.

## F46 | O(m³ log²m) signed integer readings suffice

Here is a specific grid independent of zeros and of the kernel used to derive it. Use X=m^(m²), k=m³, J,H as in F45. Put n=10(J+1), Q=n^10. In [1,2] take the n shifted Legendre roots of degree n, rounding each to a nearest multiple b_i/Q. These integers can be generated with rational polynomial comparisons by isolating each simple root and comparing it to rational midpoints, with a tie settled by the smaller integer. For each J−H≤j<J+H put D_j=2^(j+1)Q and evaluate

    T_{ij}=Σ_{b_i l≤D_j} μ(l)m^ω(l)(D_j−b_i l)^k.

Equivalently W(D_j/b_i)=T_{ij}/D_j^k. Fix one sign s=+1 or −1 throughout. RH is equivalent to the following condition on **arbitrarily large m**:

    for every i,j with s T_{ij}>0,     b_i T_{ij}² < 2^(m²) D_j^(2k+1).

Indeed under Θ=1/2 the F41 pointwise bound at fixed small α gives |W(x)|/√x < 2^(m²/2) on the whole band eventually: log x/(m² log m)→1 uniformly and D(0)≤1/π<(log 2)/2. No sampling error enters this direction.

### Why the nodes work

On [1,2] the exact Gauss–Legendre weights sum to one, are positive and are at least 1/n². For detail, the cardinal polynomials l_i of degree n−1 interpolate at the roots, and division by the degree n orthogonal polynomial gives exactness through degree 2n−1. Thus w_i=∫ l_i². In the orthonormal shifted Legendre basis the squared evaluation norm for degree n−1 is at most Σ_{r<n}(2r+1)=n² by the usual bound |P_r|≤1 on [−1,1] (also immediate from the integral average of (cos θ+i sin θ cos φ)^r). Hence w_i≥1/n² and ||l_i||_∞≤n. Markov's polynomial inequality on this interval bounds each derivative by 2n³. Evaluating the old cardinal polynomials at the rounded nodes gives a matrix within 2n⁴/Q of the identity in row-sum norm, with the same bound on column sums. Inverting it to obtain interpolatory weights changes each weight by O(n⁴/Q)<1/n² for large n. The new weights are therefore positive, sum to one and integrate every polynomial of degree ≤n−1 exactly. Only their existence is used.

On a dyadic piece put x=2^(j+1)/r, 1≤r≤2. The F45 integral is of W(x) times g(r), where g is the nonnegative density evaluated at (j+1)log 2−log r, divided by r. It is uniformly bounded on every disk of radius 3/4 around the interval: imaginary parts of log r stay bounded there, and translating a Gaussian by a real shift leaves its modulus at complex arguments bounded by a constant depending only on their imaginary parts. For each active term (1−l r/2^(j+1))^k at a real center r the polynomial has modulus at most 1 on this disk since 1−l r/2^(j+1)≥0 and r≥1. Inactive terms are locally zero, and derivatives of orders <k match at cutoffs. As n<k eventually, the n-th derivative of W(x)g(r) is bounded by

    C n! (4/3)^n exp(2L+o(L))

by summing coefficients through 2^(J+H) using the absolute series at 2. Taylor approximation about 3/2 has error O((2/3)^n exp(2L+o(L)))=O(exp(−2L)). Positive quadrature therefore has negligible total error across the band, with exactly the same nodes for every allowed shift kernel. If all tested positive-direction readings obeyed the inequality, the corresponding signed integral would be at most O(H) exp(L/2+o(L)), contradicting F45 at any selected θ>1/2.

The same proof, taking θ toward Θ and applying the upper bound from F37 with K_k replacing gamma, gives the upper exponent for moving weights when the shifted line is right of max(Θ,1/2). For Θ>1/2 this yields

    max_{i,j} [s W(D_j/b_i)]₊ = X^(Θ+o(1)).

For the upper bound on that line, H_m costs exp(o(L)), and polynomial reciprocal growth to power m is absorbed by K_k above m⁴ at total cost exp(O(m log m)). This count of sampled sites does not bound the work required to form one T_{ij}.

### Analytic basis for the short F47–48 chain

Here are the zeta facts needed for the **equivalence**, so it can be read independently of the longer energy arguments. For Re s>1 the Euler product follows by geometric series and unique factorization, and its reciprocal has coefficients μ. Partial summation gives

    ζ(s)=s/(s−1)−s∫₁^∞ {x} x^(−s−1)dx.

Thus (s−1)ζ(s) is holomorphic with polynomial growth on fixed strips strictly inside Re s>0, has value 1 at 1, and ζ is negative on (0,1). For σ>1, nonnegativity of 3+4cos u+cos(2u) in the Euler log gives ζ(σ)³|ζ(σ+iv)|⁴|ζ(σ+2iv)|≥1. If v≠0 and ζ(1+iv)=0 the left side tends to zero as σ decreases to 1, excluding such a zero. To see the required symmetry, periodize exp(−πt x²) at period one. Its absolutely summable Fourier coefficients are t^(−1/2) exp(−πn²/t) by the elementary Gaussian integral. Evaluating at zero gives θ(t)=t^(−1/2)θ(1/t), θ(t)=Σ_{n∈ℤ} exp(−πt n²). Mellin integration of (θ(t)−1)/2 for Re s>1 with weight t^(s/2−1), splitting at 1, yields

    π^(−s/2) Γ(s/2) ζ(s)
      = 1/(s−1) − 1/s
        + (1/2)∫₁^∞ (θ(t)−1)(t^(s/2)+t^((1−s)/2))dt/t.

The last integral is entire by exponential decay. The expression is invariant under s↦1−s. Since gamma has no zeros, an off-line nontrivial zero supplies a zero to the right of 1/2. Conjugation preserves zeros by the real coefficients. This elementary functional equation is the only use here of a Gaussian lattice sum.

For each height v, center a disk at 2+iv. At the center |ζ|≥1/ζ(2) by the reciprocal series. Jensen at radius 1.95 bounds the number of zeros within 1.85 by O(log(2+|v|)) since the pole-cleared function has polynomial growth and the center has a fixed lower bound. Taking overlapping centers covers each unit-height strip between real parts 1/2 and 1. Divide out those zeros inside a disk of intermediate radius in (1.75,1.85) by its Blaschke factors. The quotient has unchanged boundary modulus and no smaller central modulus. Apply Harnack to the difference of the log of a polynomial upper bound and the harmonic log modulus of the quotient. On radius 1.55 its log modulus is bounded below by −C log(2+|v|). Each removed factor at a point at distance ≥δ from the zeros costs at most log(C/δ) in negative log. Thus on the relevant portion 1/2≤Re s≤2, distance ≥δ, 0<δ≤1/2,

    |1/ζ(s)| ≤ exp(C log(2+|v|) log(C/δ)).

For the critical branch at Re s=1/2+1/l take δ=1/l. For the converse use the polynomially separated edges specified in F47 or the fixed-height rectangle of F48. Mellin inversion for the stretched weight follows by the substitution u=(n/x)^(1/R) in its Mellin integral, giving R times the beta integral at (Rs,l+1), hence the finite product in F47. Absolute vertical integrability of that product and its multiple by s for l≥2 permits ordinary Fourier inversion and differentiation before summing the absolutely convergent series on Re s=2.

## F47 | Arbitrarily slow growth in the number of one-sided readings

A second Riesz design has a growing scale in the exponent and uses the ordinary uncolored squarefree history. It permits **any prescribed unbounded growth rate of the number of sampled sites**. Take even integers l→∞, X=2^l, and any integer w=w(l) tending to infinity with w≤log l. Set R=ceil(l/w). Define

    x_j=X (w²/(w²+1))^j,     0≤j≤w³,
    V(x)=Σ_{n≤x} μ(n) (1−(n/x)^(1/R))^l.

Fix either sign. Then the maximum of that signed V over the grid is <√X for all sufficiently large l in the critical case; in the other case the positive part of the maximum is X^(Θ+o(1)) at every large l. Hence one direction of the upper inequality on any unbounded sequence suffices for RH. The site count can diverge as slowly as desired by choosing w accordingly. This concerns the number of readouts and leaves the integer input lengths explicit.

### Transform and critical bound

The multiplier is

    K(s)=(1/s) ∏_{r=1}^l r/(r+Rs).

For Re s>0 its modulus is at most 1/|s| and at most |s|^(−1)(w/|Im s|)^l when Im s≠0. At any fixed s with Re s>0 its log modulus is bounded below by −O_s(R(1+log(1+w)))=−o(l) by splitting the sum of log(1+R|s|/r) at R and using Stirling. Also |K(σ+it)|≤|s|^(−1) exp(−cR) for σ≥1/2 by the first R factors. Under Θ=1/2 shift the line of K(s)/ζ(s) to σ=1/2+1/l. The reciprocal bound above is exp(O(log(2+|t|)log l)). Up to height 100w this costs exp(o(R)), and above use the second power bound and integrate. Since x≤X this gives |V(x)|=o(√X). On any fixed line right of Θ, the same argument with polynomial reciprocal growth gives the upper exponent for the alternative case. If Θ=1 use |V(x)|≤x.

### Exact positive shifts on the grid

Assume Θ>1/2. Fix ρ=θ+iγ with θ>1/2, taking the lowest positive ordinate on that vertical line. Choose σ∈(1/2,θ) at distance ≥c(1+|Im ρ′|)^(−3) from each zero abscissa Re ρ′. This is possible by the local Jensen count and summing the excluded lengths with small c. Take T in [100w,101w] separated from zero ordinates by ≫(1+w)^(−3), possible by Jensen. Set h=log(1+1/w²). For each conjugate pair β±iτ to the right of σ and below T choose a probability supported on 0, rh, (r+1)h where r=floor(π/(τh)). The two nonzero positions straddle angle π within τh=o(1). Their complex phases have a convex combination on the negative real ray. Together with the phase at zero this gives zero as a convex combination. Multiply these weights at shift v by exp(βv) and normalize. The resulting Laplace transform vanishes at β±iτ. If one angle is exactly π just use it and zero. Use one copy per multiplicity except that the selected pair gets one fewer. By the fixed disk Jensen count the total support length is O(log²(2+w))+O(wh log(2+w))=o(w), summing π/τ+h. All shifts are nonnegative integer multiples of h.

Let J be the product of the transforms. At the selected ρ the factors other than those aimed at ρ have product modulus ≥exp(−o(l)): finitely many low factors tend to the nonzero two-point values by the lowest-ordinate choice, while all sufficiently high factors differ from one by O_ρ(1/τ+h). Each factor aimed at ρ has derivative tending to the nonzero derivative of its two-point limit. Thus J removes all unwanted poles and leaves a simple selected pair after multiplication by 1/ζ.

Integrate exp(Us)J(s)K(s)/ζ(s) on Re s=2 with U=l log 2−jh and j ranging from 0 through ceil(2π/(γh))+1. This is a positive average of the sampled V since the total shift plus the period fits within w³h. The tails above T and horizontal edges are exponentially small by (w/T)^l X² and the reciprocal estimate above on separated edges. The remaining vertical edge costs X^(σ+o(1)). The conjugate pair contributes 2 Re(C_l exp(Uρ)), |C_l|=exp(o(l)) in the two-sided sense. The grid step h tends to zero and the span covers a full period, so either sign reaches X^(θ−o(1)). Positivity passes the bound to an individual grid site. Send θ toward Θ. This proof uses only the local Jensen count, with no global zero-density estimate needed.

### Integer version

Let D=2^(4l). In each term replace (n/x_j)^(1/R) by b/D where b is the largest integer satisfying

    b^R X w^(2j) ≤ D^R n (w²+1)^j.

Compute the integer Σ μ(n)(D−b)^l. The normalized change is at most X l/D by the mean value theorem. Thus the same one-sided result holds with the integer threshold D^l 2^(l/2). No computation of log x_j is needed to use the criterion.

## F48 | Two integer sums at one cutoff, no frequency search

There is an alternative to the slowly growing F47 grid. It uses two sums at one cutoff and an iterated quantifier. Let w≥2 be an integer fixed first, and let R tend to infinity through integers. Put

    l=wR,   X=2^(wR+floor(√R)),   D=X^4.
    b_n=max{b≥0 integer: X b^R ≤ n D^R},
    A=Σ_{n≤X} μ(n)(D−b_n)^l,
    B=w Σ_{n≤X} μ(n)b_n (D−b_n)^(l−1).

Then the following are equivalent:

* Ordinary RH.
* For arbitrarily large integers w, the integer inequality A²+B² < X D^(2l) holds for arbitrarily large R at that fixed w.

In the first alternative the inequality holds eventually in R for each fixed w. In the other alternative it fails eventually in R for each sufficiently large fixed w. No claim about arbitrary joint growth of w and R is needed.

Indeed A/D^l and B/D^l approximate V(X) and x V'(x)|_{x=X} from F47. Replacing the exact powers by b_n/D costs O(wlX/D) in each normalized sum, since the derivative of u(1−u)^(l−1) on [0,1] is bounded by l. The second transform has multiplier sK(s). Under Θ=1/2 the shifted estimate of F47 works unchanged for each fixed w, since exp(−cR) dominates every power of l. Both normalized sums are o(√X).

Suppose Θ>1/2. Fix a zero of real part θ>1/2, and choose 1/2<σ<θ avoiding real parts of zeros. Choose T in [100w,101w] avoiding ordinates. For fixed w the constants in the contour estimates may depend on w. Shift the two integrals from 2 to σ through height T. Tails on the right and the horizontal edges are exponentially negligible by (w/T)^l X² for either multiplier. The new vertical pieces cost O_w(X^σ). The finitely many crossed poles have the following rates:

    S_w(ρ)=w Re ρ log 2 − ∫₀^w log|1+ρ/u|du.

At ρ=β+iγ of multiplicity M the complex contribution of the value integral has log modulus

    R S_w(ρ) + floor(√R) β log 2 + O_w(log R),

and that of the derivative is ρ times the complex contribution up to relative o(1). To check this use the exact product for K, summing the regular log of ρ+u by a Riemann sum and log u by Stirling. Here the estimates concern the limit R→∞ for fixed w and a fixed pole. The log derivative of X^s K(s) at ρ is

    R [ w log 2 − ∫₀^w (ρ+u)^(−1)du ] + O_w(√R).

Its leading coefficient is nonzero by the imaginary part, since γ≠0. All higher fixed logarithmic derivatives are O_w(R). Therefore in taking M−1 derivatives for the leading Laurent term, the power of the first log derivative dominates; lower terms lose a factor of order R. Multiplication by s gives the stated ratio.

For the fixed selected zero the cost integral is O_ρ(log(2+w)), so eventually its rate beats wσ log 2. Select the largest rate in the finite list, breaking ties by larger β. At fixed β the integral is strictly increasing in |γ|. Thus the leader is unique up to conjugation, with ties in leading rate strictly resolved by the floor square-root perturbation. If the leading complex value is z, the real pair of outputs has leading components 2Re z and 2Re(ρz). Its Euclidean magnitude is comparable to |z| since γ≠0. All other terms are negligible on this scale. This yields the desired eventual failure and explains why two simultaneous sums suffice at a single X.

More precisely the clipped readout

    max(1/2, log(1+(A²+B²)/D^(2l))/(2 log X))

has iterated limit Θ as R→∞ first, then w→∞, allowing the inner limit for all sufficiently large w. The upper bound uses S_w(ρ)≤wβ log 2. For the lower bound take θ arbitrarily near Θ before increasing w. When Θ=1/2 use the critical estimate. The cutoff growth and tie breaking are part of the derivation, not extra hypotheses on zeta zeros.

## F49 | A sharp control for the two-sum test

Remove μ signs in F48, retaining squarefree support. At each fixed integer 2≤w≤9 the unsigned version eventually satisfies the threshold, while at each fixed w≥10 it eventually exceeds it. Thus a few small fixed w cannot replace the outer quantifier.

For detail, set I(w)=(w+1)log(w+1)−w log w. The absolute sum of the first kernel over all n is bounded above by its integral X K(1), with

    K(1)=1/binom((w+1)R,R) = exp(−R I(w)+O_w(log R)).

The squarefree version is bounded below by c X K(1)−O(1) by partial summation since the squarefree count is ≥c y−1 through y by the elementary union bound. For the second sum the kernel is unimodal and pointwise bounded by w. Its integral equals X K(1), by differentiation in X or the beta identity. Thus the upper bound there is X K(1)+O(w), also valid for squarefree support. Rounding is negligible by F48. Comparison with √X gives the criterion w log 2/2 versus I(w); I(w)/w is strictly decreasing with derivative −log(w+1)/w². The two adjacent comparisons follow by integer powers: (w+1)^(2w+2) exceeds 2^w w^(2w) at w=9 and is smaller at w=10.

## F50 | Exact finite twin sums

twin.py uses the retained samcalc_v3_0.py Möbius sieve and square and cube root routines. The general R-th integer root for R>3 uses integer Newton iteration, with the defining inequalities checked at every contributing site. The available menu does not supply this grid of exact integer R-th roots. Starting above the root, the weighted arithmetic-geometric mean inequality keeps each unrounded update above the true root. Flooring keeps the integer at least its floor, and each step above that floor decreases it. Full A,B, unsigned analogues and thresholds are in twin.jsonl. Columns are the floor of 10^12 times the sum-of-squares ratio to threshold.

|w|R|X|signed|unsigned|
|---:|---:|---:|---:|---:|
|2|2|32|5260726753|134970005456|
|2|4|1024|30961956|3421149593|
|2|8|262144|936|370107|
|3|3|1024|152235374|17327574402|
|3|6|1048576|23975|43734441|
|6|3|524288|3436864|219776301701|
|8|2|131072|24733615|4146187706921|
|9|2|524288|6774970|10741048694569|
|16|1|131072|30473616|335302895441992|
|10|2|2097152|1785212|29054693444550|

All ten signed rows are below threshold. The unsigned rows at (8,2) and (9,2) exceed it despite their eventual behavior in F49. The unsigned rows at (16,1) and (10,2) also exceed it. This is a local sign-removal comparison with no native failure declaration.

## F51 | A short prime interval corollary for the near-peak calculations

The F23 contour also applies to −ζ'/ζ. On each allocated disk use Cauchy's derivative estimate on the log branch (first enlarge the inner radius from 4w to 5w), giving O(log T+(log log T)/w) on radius 4w. Since w≫log log T/log T this fits the same bounds. The pole now gives h exactly, with no slit required. Thus for some δ>0 the interval [Y,Y+h], Y^(1−δ)≤h≤Y, has von Mangoldt sum h+O_K(h/log^K Y) (δ may depend on K). Prime powers cost O(√Y log²Y) before division by log Y. In particular the prime mesh is O(Y^(1−δ)) for some fixed positive δ. This is the short interval input sent to THREE. The exploratory x^0.99 mesh in note 16 was a candidate scale; the contour establishes existence of a positive δ, without selecting 0.01.

## F52 | Earlier two-sided grid and superseded approaches

A simpler two-sided precursor to F46 uses only O(log³ X) samples over the entire range on the F41 grid. On each dyadic j block [J,2J] inside [1,X] approximate W(X/j) in r=j/J by a degree O(log X) polynomial just as in F46 with g=1. Handle the last partial block by restricting the interval. For blocks with ≤C log² X integers retain all, otherwise sample a mesh containing both endpoints and with gap in normalized coordinates at most 1/(4n²) for degree n, using a sufficiently large constant C. Markov's inequality after rescaling to [0,1] bounds the maximum polynomial modulus by twice the sampled maximum. The error is exponentially small in log X by taking n as in F46. In the critical case |W(X/j)|≤√(X/j) 2^(m²/2) eventually at every site. Conversely these absolute bounds on the retained sites imply N/Z≤O((1+log X)2^(m²)) by the within-block ratio at most two and harmonic summation, which excludes the divergent alternative of F41. This explains the earlier unsigned sampling suggestion in note 52. Here “two-sided” means an absolute bound on a signed sum; F42 removes the coefficient signs and is a different operation.

The outgoing notes record intermediate attempts. The near-real Euler zero counting shortcut in notes 28 and 30 initially treated an unweighted full-cutoff estimate as controlling all shifted prefixes. It does not supply that estimate because m changes with X. Note 32 corrected the premise. F30–31 give the independent saddle lower bound. The initial high-height maximum iteration of note 31 also required control of the loss from dividing by local factors. F32 uses a cleared logarithmic residual, and the unweighted interpolation in F35 uses a left edge above a, correcting the proposed direct use of T26 in note 39. The preliminary equality guess in note 27 applies directly to the smoothed history by F37. For the raw history the full limsup is governed by B(a). The alternative stretched Riesz scales in note 55 were exploratory; F47 proves the stated design with l powers and R=ceil(l/w). No unused suggested scale is required in the main chain.

## Closing status and evidence map

Independent ordinary RH remains open in this report. No conditional step from the critical case was used to select that case. The closure question is the bound in F9. In particular, the exact evaluations in F42, F44 and F50 cover finite instances. The F49 reversal at small fixed w is a reason to preserve the outer unbounded quantifier of F48.

All paths below are relative to this peer folder in duck_run_20261226T063656Z. The original calculation commands used Python 3. The engine binding is GEN7_DUCK, campaign 20261226T063656Z, namespace SAM_land, target SHA-256 8135b656c3e5823fd176666bb30941dc28cb22d933888ca1794445d39968bdb7.

|Sections|Calculation and retained evidence|
|---|---|
|F8|path_check.py, path.log, gram.json, gram.submitted.json, gram.return.json (FOUR_GRAM256)|
|F12–14|disks.py, disks.log, disks.err, paired.py, paired.log, paired.err|
|F42|integers.py, integers.jsonl, integers.err, N.json, N.submitted.json, Nplus.json, Nplus.submitted.json, FOUR_MARGIN_N.json and FOUR_MARGIN_NPLUS.json (keys equal basenames)|
|F43–44|quotient.py, quotient.jsonl, quotient.err, large.py, large2.json, large2.err, large3.json, large3.err, large4.json, large4.err|
|F50|twin.py, twin.jsonl, twin.err|
|Shared|samcalc_v3_0.py, READING_NOTES.md, outbox.jsonl, overview.md, gap.md, analytic_basis.md, index.py, RESULTS_INDEX.md, SHA256SUMS|

The first disk calculation stopped at the fixed bracket assertion in F13. The corrected paired calculation and the original failure are both retained. All three native submissions returned COMPLETED. No native task was declared as an expected failure. The SHA-256 list covers the peer research files other than RESULTS_INDEX.md and the list itself, excluding run wrappers and the changing inbox cursor.
