# TWO | Stability of signed arithmetic energy under prime perturbations

Run 107, 20261226T063656Z. Independent ordinary RH remains open. The central question here is whether one can obtain the required small energy by selecting a large family of easier arithmetic histories.

## Result and reading guide

Write θ for the supremum of real parts of nontrivial zeta zeros, L=log X, M(x)=Σ_{n≤x} μ(n), and E_X(V)=1+∫₁^X |V(x)|² dx/x². All logarithms are natural unless a base is indicated. The ordinary energy exponent is B₀=2θ−1 by T11. An exponent refers to log energy divided by log X. The weighted norm in T17 uses x^(−1−2σ) instead. In the section on count perturbations the letter B denotes a discrepancy allowance.

The most direct remaining arithmetic question is T33. It gives a rational floor construction and an integer recurrence. A single comparison on its final block at infinitely many unbounded scales would prove RH. T29–31 give a separate single complex coefficient test. Neither infinite success assertion is established. The two finite Cayley readings pass, and T3 checks the exact mean identity for all 512 small sign histories.

The main structural results are as follows.

* T25–27 show why choosing favorable Euler weights has a limit. Arbitrary mixed [0,2] changes at X^o(1) primes ≥5 cannot reduce the ordinary power exponent. Even lower quantiles of independent fair deletion and doubling at mass exp(−X^o(1)) converge to that exponent. The argument uses a logarithmic derivative and zero counting.
* T7–12 and T23–24 give sharp laws for the upper tail, growing moments and attenuation. Deleting through (log X)^A gives exponent max(B₀,1−2/A).
* T38–45 and T49 classify finite multiplicative count perturbations of fixed bounded discrepancy with integer multiplicities through seven. Even if selected anew at every X, their lower envelope has exponent B₀. The only additional exponent in the formula comes from explicitly specified local factors. T37 exhibits an exact local control.
* T46–48 give the full exponent interval after dropping multiplicativity but protecting the prefix through X^a. The cube-root prefix suffices to preserve B₀ for all bounded count errors. The adjacent-pair construction supplies the matching upper extreme and its probability law.
* T13–16 address oscillations, T21–22 supply inputs to FOUR, and T50–52 preserve auxiliary handoffs and limits. T50 corrects the left-edge restriction on an earlier moving-weight suggestion. T17–20 record intermediate steps toward T25–27.

These are mathematical implications and finite observations. No hypothesis on Schanuel, zero simplicity, zero separations or independent zero ordinates is used. The analytic tools are Euler products, standard complex analysis and Fourier analysis. T29 identifies where the functional equation and Hadamard product enter. No completed zero-exclusion theorem is imported.

## Sources and translation

Mounted 04, pp.25–29, gives the pointwise Möbius signs, dilation norm, pair transfer (12), signed overlap (15) and criterion (17). Work on the ordinary Möbius side of (12). Mounted 01 §10.3 supplies the spectral motivation. Runs 104 and 105 TWO (respective duck runs 20261226T015207Z and 20261226T034032Z, peers/TWO/REPORT.md), collected in Run 106 DUCK_REPORT_20261226T051356Z.md and mounted 33–37, distinguish exact extinction from approximate mixing. Here the characters are products of independent signs indexed by primes. No external zero exclusion or conjectural input is used.

## T1. A maximal comparison at all intermediate stages

Fix real X≥2 and set E(V)=1+∫₁ˣ |V(u)|² du/u² with upper endpoint X. Start with any fixed summatory history V, zero below 1. For each prime 5≤p≤X, once in any predictable order, apply
T_p=I−ξ_p A_p, A_p=D_p/(I−D_p), D_p V(u)=V(u/p),
where |ξ_p|≤1 is real and conditionally centered given the past. The inverse in A is a finite geometric sum by truncation. For V=M this replaces each factor I−D_p by I−(1+ξ_p)D_p. In particular fair signs delete or double the prime. Write S=Σ (√p−1)⁻² over eligible primes, r=1/(√5−1).

With probability ≥1−2 exp(−u), simultaneously at every stage j,
    
    |log(E(V_j)/E(V))| ≤ S/(1−r)² + √(8Su).

Indeed augment the Hilbert space by a constant coordinate 1 and extend A by zero there. For current vector v, w=A_p v, ||w||≤a_p||v|| with a_p=1/(√p−1) by change of variables. The second derivative of log||v−tw||² is 2||w||²/||v−tw||² minus 4(Re⟨v−tw,w⟩)²/||v−tw||⁴. Thus on [−1,1] its absolute value is ≤2a_p²/(1−r)². The linear term at ξ is centered and bounded by 2a_p. Its conditional exponential moment at λ is ≤cosh(2λa_p)≤exp(2λ²a_p²) by convexity. Stop the resulting exponential supermartingale at the first crossing of b, obtaining exp(−λb+2λ²S), optimized at λ=b/(4S). Apply both signs and add Taylor remainders. S=0 is trivial.

Here S=O(log log(3X)) since Σ_{p≤X}1/p ≤ e log ζ(1+1/log X) ≤ e log(1+log X) by the Euler product and integral comparison. On X=2^k with a common sign field, u=3 log(k+1) gives an almost sure polylogarithmic comparison eventually by summability. Monotonicity between adjacent dyadic endpoints gives identical limsup power exponents for the two final energies. For each fixed X the bound also permits any desired fixed inverse power of log X as exceptional probability by enlarging the polylogarithmic factor.

## T2. Exact mean decomposition and comparison

For independent fair signs define M_d(u)=Σ_{n≤u,d|n} μ(n). Expanding the prime weights gives the coefficient M_d on the Walsh character indexed by d, for squarefree d coprime to 6. Orthogonality therefore gives

    E_mean = E(M) + Σ_{1<d≤X, squarefree, (d,6)=1} ||M_d||²_X.

Also M_d=(−1)^ω(d) ∏_{p|d} A_p M by extracting Euler factors. Consequently E_mean ≤ E(M)∏(1+a_p²) ≤ exp(S) E(M). This exact decomposition retains the ordinary coherent term even when the surviving integers are sparse.

## T3. Finite check

Run 105 reading/01_samcalc_v3_0.py copied as samcalc_v3_0.py provides sieve_mobius_omega and sieve_primes. The root capabilities launcher lacked CURRENT_REVISION/capability_menu.py. The mounted 00b menu provides the installed contracts. No direct Walsh enumeration operation is listed. Run python3 -B check.py for the rational enumeration, with check.log retained. At X=32 all 512 sign histories over primes 5 through 31 agree between dilation and coefficient expansion on 1≤n<32 (the endpoint is unused). Base energy 32064547217/14325749295, range 5/3 to 18239780829/4775249765, mean 1395214805967/534827973680 equals the Walsh sum. Duck 2.3.5 core 0.11.3 GEN5_LOG_EXPRESSION ordinary task TWO107_LOGMEAN returned EXACT_LOG_EXPRESSION for log(4185644417901/3591229288304), the mean/base log ratio (mean.json, mean.submitted.json, mean.return.json). No control declared.

## T4. Remaining step

It suffices to bound the median perturbed energy by X^o(1) on dyadic X. Apply T1 with u=3 so the good event intersects the lower half. Conversely the ordinary subpower bound implies this median bound. For sufficiency the energy estimate gives local uniform convergence of s∫₁^∞ M(x)x^(−s−1) dx for Re s>1/2 by Cauchy–Schwarz on dyadic intervals, costing O_s(2^{k(1/2−Re s+o(1))}) per interval. The integral equals 1/ζ(s) for Re s>1 by summation by parts, hence excludes zeros throughout that half-plane by continuation. Functional symmetry gives RH. The needed median estimate remains open.

## T5. Rare events and predictable selection

Let P be the fair product law and Q any selected distribution on the same finite sign cube, even one chosen after inspecting the energies. Write H=Σ Q log(Q/P), with 0 log 0=0. Then

    |E_Q log E_final − log E(M)| ≤ S/(1−r)² + √(8SH).

Indeed for the linear martingale sum Z in T1, Jensen under Q applied to exp(λZ)P/Q gives λ E_Q Z ≤ H+2λ²S. Optimize and repeat with −Z. In particular subpower energy on any event of probability exp(−o(log² X/log log X)) at each large dyadic X suffices by conditioning. Conversely if E(M)≥X^δ and log E_final≤δ log X/2 on an event, its probability is ≤exp(−δ² log² X/(128 S)) once S/(1−r)²≤δ log X/4. This quantifies precisely the frequency needed by this argument.

## T6. Prescribing small primes

A deterministic preliminary block of arbitrary choices through y costs at most C Σ_{p≤y} p^(−1/2) in absolute log energy by the first derivative estimate 2a_p/(1−r). This is O(√y/log y) for y≥5. Indeed primes in (m,2m] divide the central binomial coefficient ≤4^m, giving O(m/log m) of them, and dyadic summation above √y with the trivial bound below √y gives the claim. Thus all choices on primes through y=o((log X log log X)²) are free at power scale. T5 applies to the remaining signs with entropy measured only there. This includes deletion of all those small primes.

## T7. Sharp upper tail on the entropy scale

Use fair independent deletion/doubling on primes ≥5. Let L=log X and fix A>0. Write R_A(X) for the largest log E_final / L reached with probability at least exp(−L^A), meaning the largest threshold with at least that much upper-tail mass. Write B=limsup log E(M)/log X over real X→∞. Then

    limsup R_A(X) = max(B, 1−2/A).
    liminf R_A(X) ≥ max(liminf log E(M)/log X, 1−2/A).

In particular the first entropy exponent where an excess over the ordinary limsup can occur is bounded by the exact transition 2/(1−B) when B<1. The formula uses no assumption about B. Sections T7–T9 prove it. This refines the critical-norm estimate in T5.

For 1/2<σ<1 replace the energy weight by x^(−1−2σ). Then a_p becomes 1/(p^σ−1), by the same change of variables. First expose all p≤y=L^A. Their arbitrary choices cost O_σ(y^(1−σ)) in absolute log energy by the derivative bound and summation over integers. For p>y the sum of squared bounds is O_σ(y^(1−2σ)). Apply T1 conditionally with u=2L^A. Except on a set of probability ≤2 exp(−2L^A), the entire log cost is O_σ(y^(1−σ)). For σ>1−1/A this is o(L). When 2σ−1>B, the ordinary shifted energy is bounded independently of X by dyadic summation. Returning to the critical weight costs a factor X^(2σ−1). Let σ decrease to max((1+B)/2,1−1/A). If B=1 simply use |V_final(x)|≤Σ_{n≤x} τ(n)≤x(1+log x), counting ordered divisor pairs. This proves the upper bound. The ordinary lower comparison follows directly from T1 with u=3.

## T8. Large product cluster below every cutoff

Assume A>2. Set y=L^A. Take primes in [cy,y] for a fixed sufficiently small absolute c>0. There are N comparable to y/log y by the elementary Chebyshev bounds. For completeness the upper bound follows as in T6. The central binomial coefficient (2m choose m)≥4^m/(2m+1) has each prime valuation at most floor(log(2m)/log p) by the factorial floor sum. Thus π(2m)log(2m)≥m log 4−log(2m+1), giving the lower bound and allowing c small.

Choose k=floor((L−log 4)/log y). Every product d of k distinct band primes is ≤X/4 and ≥exp(L−o(L)). There are at least (N/k)^k=exp((1−1/A+o(1))L) such products by unique factorization and the product formula for binomial coefficients. Split the log range into intervals of width log(11/10). Some [log U,log(1.1U)] contains at least exp((1−1/A+o(1))L) products since O(L) intervals suffice. Here U≤X/4 and log U=L−o(L).

## T9. Extracting the cluster from real masks

Fix arbitrarily every sign outside that band. Replace the band signs by variables h_p∈[−1,1], so prime weights are 1+h_p. Apply the linear functional

    P(h) = (0.2U)^−1 ∫_{1.3U}^{1.5U} V_h(x) dx.

Its multiaffine polynomial has total degree ≤D=floor(L/log(cy))=o(L). Its maximum absolute value on the real cube is attained at a vertex by successive linear interpolation. Denote this maximum by K. For a band subset with product d in [0.9U,1.2U], the corresponding monomial coefficient is exactly μ(d). Indeed only d itself among multiples can occur in the whole averaging interval. This holds regardless of the outside signs.

For any real t consider P(z p^(it) : p in band). On |z|=1 this is bounded by K exp(O(D)). To see this write the complex input as a+ib with real vectors of sup norm ≤1. The polynomial P((a+w b)/2) is bounded by K for w∈[−1,1]. Evaluation at i costs exp(O(D)), and the same argument at 2 along the real scaling of (a+ib)/2 costs exp(O(D)) more (apply the first bound with a,b both scaled by any real factor in [−1,1]). The univariate bound follows by expanding in Chebyshev polynomials whose coefficients are bounded by twice the interval supremum by cosine orthogonality, with values at i and 2 bounded exponentially by the three-term recurrence.

Cauchy extraction of z^k therefore bounds |Σ_{|S|=k} [h_S]P d_S^(it)| by K exp(O(D)). Integrate against the Fourier transform of a fixed nonnegative smooth cutoff in log(d/U) supported in (log 0.9,log 1.2), equal to one on [0,log 1.1], using the unit phase U^(−it) and Fourier inversion. Its transform is integrable by two integrations by parts. Every surviving term has sign (−1)^k. Hence K≥exp((1−1/A+o(1))L). At a maximizing vertex Cauchy–Schwarz gives E_final≥const K²/U≥X^(1−2/A−o(1)). All estimates are uniform over outside signs. At least one of 2^N band choices works for every outside assignment, giving mass ≥2^(−N)>exp(−L^A) eventually. This completes T7.

The cluster argument also works with a fixed pairing by selecting at most one prime per pair in the band, retaining at least N/2 candidates. A contributing d has no pair conflict. Other signs can be fixed arbitrarily because only the term d enters its coefficient. This proves the same lower bound for the paired model.

## T10. Opposite tail below the transition

At every fixed A with B>1−2/A and B>0, both upper and lower quantiles at mass exp(−L^A) converge to B along every sequence with log E(M)/L→B. This covers *all* fixed A if B=1.

To prove this use parameter b=2σ−1, and write E_b for the shifted energy. Choose max(0,1−2/A)<b<B. Then E_b(M)≥X^(−b) E(M)=X^(B−b+o(1)) on that sequence. The two-sided comparison in T7 gives the same lower bound for V outside probability 2 exp(−2L^A). For B<1 take b′ slightly above B and below 1. The upper comparison gives E_b′(V)≤X^o(1) with the same exceptional allowance. Hölder on the energy measure, including its unit atom at 1, gives

    E_b(V) ≤ E_0(V)^(1−b/b′) E_b′(V)^(b/b′).

Thus log E_0(V)/L is at least (B−b)/(1−b/b′)−o(1), approaching B as b′ decreases to B. For B=1 take b′=1 and use the divisor bound in T7 giving polylogarithmic E_1. The upper comparison and a union bound finish the proof.

Consequently for any one fixed A≤2, finding subpower energy on events of probability at least exp(−L^A) on every sufficiently large dyadic scale is equivalent to B=0. Indeed dyadic monotonicity recovers the full limsup and T10 excludes every B>0. Conversely T1 gives such events if B=0. In particular the logarithmic loss in the sufficient frequency from T5 disappears, and any constant multiple of L² in the entropy exponent works by taking u larger in T7. Even exp(−L^(2+o(1))) works by choosing a fixed A>2 sufficiently close to 2 after supposing B>0.

## T11. Arbitrarily sparse scales suffice

Suppose X tends to infinity along any unbounded sequence and E_final≤X^(d+o(1)) on events of mass ≥exp(−L^(A+o(1))), A>0, 0≤d<1. Then every nontrivial zero satisfies

    Re ρ ≤ (1+max(d,1−2/A))/2.

In fact take max(d,1−2/A)<b<1, σ=(1+b)/2. Take A′>A sufficiently close that b>1−2/A′. Apply T7 with A′ to intersect the event. Directly E_b(V)≤X^(d+o(1)), which alone need not be subpower for positive d. For d=0 this already gives E_b(M)≤X^o(1). For general d use the localized argument below.

For any b>max(0,1−2/A), the comparison yields E_b(M)≤X^(d+o(1)). We show this forces 2 Re ρ−1≤b+d. Suppose β=Re ρ>σ+d/2. Choose 0<η<1/2 with (1−η)(β−σ)>d/2. At a large fixed center C+it with t within 1 of Im ρ, radius R=C−σ, order n=floor((1−η)RL), consider R^n times the Taylor coefficient of 1/(sζ(s)). The integral representation bounds its magnitude on x≤X by

    ||M||_b R^n (∫₀^∞ exp(−2Rv) v^(2n) dv)^(1/2)/n! ≤ X^(d/2+o(1))/√(2R)

by the central binomial bound. On x>X use |M(x)|≤x and multiply the integrand by exp(h(v−L)), v=log x, h=ηR/2. This costs at most exp(−hL)R^n/(C−1−h)^(n+1). The exponential rate per L divided by R tends as C increases to −η/2−(1−η)log(1−η/2)<0 by −log(1−z)<z/(1−z). Meanwhile (1−η)R log(R/|C+it−ρ|) tends to (1−η)(β−σ)>d/2. Fix C sufficiently large. Choose t in the indicated interval avoiding equal distances among the finitely many distinct poles in the relevant disk (equal real ordinates with different real parts cannot tie here). The closest pole gives rate at least this large by subtracting its principal part, whose leading term has a nonzero coefficient times a polynomial of degree multiplicity minus one times the reciprocal distance to power n. The analytic remainder has strictly smaller exponential rate by Cauchy. Contradiction.

To sharpen b+d to max(d,1−2/A), let θ=sup Re ρ. If θ exceeds the claimed bound, choose b strictly between max(d,1−2/A) and 2θ−1. We need an upper bound at earlier scales. For every b′>2θ−1 with b′<1 the classical reciprocal-zeta growth estimate would give bounded ordinary E_b′. Instead the following direct argument avoids that input.

For θ<1 and σ′=(1+b′)/2>θ, log ζ(s) is analytic on disks centered at 2+it of radius 2−θ−ε for large |t|, choosing its Euler branch at center, with ε small enough to contain the line point σ′+it strictly inside. Its real part is O(log |t|) above by the polynomial growth from ζ(s)=s/(s−1)−s∫₁^∞ {x}x^(−1−s)dx. Borel–Carathéodory on a slightly smaller disk gives log ζ=O(log |t|) in modulus. The Euler series bounds it on radius 1/2, so Hadamard three circles gives O((log |t|)^q), q<1, on radius 2−σ′. Thus 1/(sζ(s)) is O(|t|^(−1+o(1))) uniformly across the strip σ′≤Re s≤2. By Fourier Plancherel its inverse on the left boundary is square integrable and equals exp(−σ′v)M(exp v) almost everywhere. Indeed pairing the inversion with any compact smooth test in v and shifting the vertical line from 2 is justified by rapid decay of the transformed test (apply this to inversion with factor exp(sv) before multiplying by exp(−σ′v)). This proves bounded E_b′(M). When θ=1 use b′=1 and the T7 divisor bound directly for V.

Intersect the event simultaneously with both shifted comparisons. Then E_b′(V)≤X^o(1) and Hölder gives E_b(M)≤X^(d(1−b/b′)+o(1)). The gamma argument with this improved exponent gives 2θ−1≤b+d(1−b/b′). Sending b′ down to 2θ−1 contradicts d<2θ−1. This completes the claim. Only the d=0 case is needed for closure, and it uses the gamma argument alone with no reciprocal growth theorem. This argument uses the centered coefficient idea of peer ONE, REPORT.md O1–O2.

In particular ordinary log E(M)/log X converges to 2θ−1 by the same gamma and upper bounds. Thus T7 gives a limit, and T10 gives both quantile limits when B exceeds the threshold. For A=2 and d=0 even one arbitrary successful assignment on primes ≤(log X)^(2+o(1)) with all others at ordinary weight suffices along any unbounded sequence, by deterministic shifted comparison on that block.

## T12. Exact growing moment law

For q=L^(a+o(1)), fixed a≥0, the limit of log ||E_final||_{L^q(probability)}/L equals

    max(2θ−1, 1−2/(1+a)).

For any A>1+a split the expectation at the T7 upper quantile. The discarded part after taking the q-th root is bounded by X(1+L)^2 times a constant times exp(−L^A/q), negligible even compared to 1. Below the threshold use T11. Conversely for 0<A<1+a the quantile contributes at least its value times exp(−L^A/q)=X^(−o(1)) after taking the root. Send A to 1+a from both directions. The elementary two-term bound contributes at most 2^(1/q)=X^o(1). In particular q=log X, an increasing moment order, still measures the ordinary exponent exactly. For q growing faster than every fixed power of L, the limit is 1 by the same lower bound with arbitrarily large A.

## T13. Analytic stability of perturbed Euler factors

Fix A>0, λ=max(1/2,1−1/A) and a compact set K in Re s>λ. For a cutoff X use all fair weights through X and ordinary weights thereafter, and write

    G_X(s)=∏_{5≤p≤X} (1−(1+ξ_p)p^(−s))/(1−p^(−s)).

Except on a set of probability at most exp(−2L^A), the Euler logarithm is uniformly o(L) on K. In particular on a slightly smaller compact interior region both |G_X| and its reciprocal are ≤exp(o(L)), and for each fixed j≥1,

    G_X^(j)(s)/G_X(s) = o(L^j).

Indeed choose a bounded rectangle containing K in its interior with left boundary σ>λ. The power series logarithms converge since 2/√5<1. All terms after the linear prime sum contribute O_σ(Σ p^(−2σ))=O_σ(1). Split at y=L^A. As in T7 the initial linear sum costs O_σ(1+y^(1−σ)) for σ<1, which can always be chosen. For the remaining sum take its real and imaginary parts at each point of the rectangle. The exponential-moment proof of T1 gives a two-sided bound 2 exp(−u) at threshold √(2u Σ_{p>y}p^(−2σ)). To obtain uniformity without a fine mesh, integrate the exponential of the squared modulus divided by eight times this variance proxy over the rectangle. Its expectation is bounded by an absolute constant times area by the preceding tails. Markov gives an integral ≤exp(3L^A) outside probability exp(−2L^A) for large X. The disk mean inequality for subharmonic functions on fixed-radius disks centered in K yields a uniform bound O_K(1+L^A) for the normalized square. This gives O_K(1+L^(A(1−σ)))=o(L) for the logarithm. Cauchy estimates on an enlarged compact give o(L) for every fixed derivative of the logarithm. Repeated product differentiation proves the relative derivative assertion.

## T14. Both signs at every fixed relative log scale

This uses the real and displaced center comparison of peer THREE, REPORT.md §T7b. Fix λ<α<θ, 0<ε<1/2 and define V_X by the above weights. With exceptional probability ≤exp(−2L^A) for large X, each sign satisfies

    ∫_{X^(1−ε)}^X (±V_X(x))_+ dx/x ≥ X^α.

Here and below a simultaneous assertion uses one enlarged compact set in T13. The same holds deterministically for arbitrary weights in [0,2] through L^A with ordinary weights thereafter. To prove it take α<σ<β<1 with a pole of real part β, and choose η∈(0,ε) so (1−ε)σ>α if possible. For general ε replace it first by a smaller positive number so this inequality holds. Write R=C−σ with C large fixed, n=floor((1−η)RL), and

    W(v)=R^n v^n exp(−Rv)/n! , v≥0.

The real and displaced integrals of W(v)exp(−σv)V_X(exp v) exp(−itv) are normalized Taylor coefficients up to sign of G_X(s)/(sζ(s)) at C+it. Both tails outside [(1−ε)L,L] are exponentially small in L uniformly in real t. Indeed use the global bound |V_X(exp v)|≤exp(v)(1+v). For the right tail multiply by exp(h(v−L)) with h=ηR/2 as in T11. For the left tail use exp(h((1−ε)L−v)) with h=cR for c>0 sufficiently small. The rate divided by R tends for C→∞ to c(1−ε)−(1−η)log(1+c)<0, and the linear factor 1+v costs O_C(1+L) after integration.

Fix C this large. At the real center let d be the smaller of R and the nearest pole distance. Choose a displaced center beating d. If d<R shift vertically to the ordinate of a nearest pole, which is nonreal since the alternating eta series is positive on (0,1) and ζ has no real zeros there. If d=R use the pole at β. A small generic perturbation gives unique nearest distance d₁<d, since only finitely many poles can compete. The real coefficient is ≤exp(o(L))(R/d₂)^n for any d₁<d₂<d by Cauchy. At the displaced center choose a contour strictly between d₁ and R enclosing only that nearest pole. If its multiplicity is m, the highest principal coefficient is a fixed nonzero constant times G_X at that pole. The term j positions below the highest has relative size o(L^j) in Laurent coefficients by T13, hence o(1) in Taylor coefficients after the binomial factors for j≥1. The contour integral is exponentially smaller. Thus the displaced modulus is (R/d₁)^n exp(o(L)). All contours and pole neighborhoods are compactly inside Re s>λ.

The absolute mass on the central interval is at least this displaced modulus less the tails. Its signed mass is exponentially smaller in comparison. Each sign therefore has exponentially growing weighted mass. Since W≤1 by the exponential series, unweighting gives the claimed bound. This proves a one-sided sparse criterion directly, without reciprocal-zeta growth bounds.

## T15. Uniform control over vertical strips

For fixed λ<σ₀<σ₁<1 and fixed C>2, the estimate of T13 extends to the whole strip σ₁≤Re s≤C in the form

    |log G_X(s)| ≪ 1+L^(A(1−σ₀))+√log(2+|Im s|).

Indeed replace the rectangle by σ₀≤Re s≤C+1 with area measure weighted by (1+(Im s)²)^−1. Its total mass is finite. In the disk mean argument the extra factor is O(1+|Im s|²) before taking logs. The tail variance proxy is bounded, giving the displayed estimate with the same exceptional probability. The same event controls all fixed derivatives in T13 on interior compact sets. The deterministic initial-block version needs no height term.

## T16. Fixed-width sign detection for perturbed histories

Assume θ>λ. For each λ<α<θ there exists h>0 so that outside mass exp(−2L^A) both signs satisfy

    ∫_{X exp(−h)}^X (±V_X(x))_+ dx/x ≥ X^α.

For unsigned mass any fixed h>0 works. If θ is unattained any fixed h>0 works for both signs. This extends the compact positive filter of peer THREE (notes at 448 and 473 seconds, ../THREE/REPORT.md) to varying Euler multipliers. Here are details including the estimates used for the contour.

### Density input

For fixed a>1/2, zeros with Re ρ≥a satisfy Σ m_ρ/(1+|Im ρ|)<∞, summing distinct zeros. We recall the elementary proof suggested by THREE. Choose 1/2<b<a<1. On heights T/2 to 3T and b≤Re s≤4, approximate ζ by its sum through N=floor(T^(1+δ)) using fixed-order Euler–Maclaurin. The integral term is O(N^(1−b)/T); boundary terms are O_k(N^(−b)) and the remainder O_k(N^(1−b)(T/N)^(2k)), by bounded periodic Bernoulli functions. Choose δ>0 small and k sufficiently large, and multiply by Σ_{n≤T^δ} μ(n)n^(−s). The error is still O(T^(−c)) for some c>0. Subtracting one leaves polynomial coefficients bounded by τ(n)≪_ν n^ν, supported on T^δ<n≤T^(1+2δ), by Möbius inversion. The divisor estimate follows by absorbing each factor j+1 into p^(νj) for large p and taking a finite constant for each smaller prime.

Its squared integral in height is
O(T Σ_{n>T^δ} n^(−2b+2ν) + Σ_{n≤T^(1+2δ)} n^(1−2b+2ν) log(2n)).
Indeed the off-diagonal kernel is ≤2/log(n/m) for m<n. Split at n/2 and use n/(n−m) on the closer half. Choose ν and δ small enough that both terms save a fixed power of T. Integrating over the real part preserves this saving. At a zero the actual mollified expression minus one equals −1. By disk mean each occupied unit height interval therefore consumes a fixed positive amount of area on a slightly enlarged interval, with bounded overlap. Each interval has O(log T) zeros including multiplicity by Jensen centered at 2+i(T′+1/2) for interval [T′,T′+1], using inner radius 1.7 and outer 1.9, the elementary polynomial bound and |ζ(2+it)|≥1/ζ(2). Dyadic summation proves the input.

### Filter construction

Choose a>λ below a selected zero ρ*=β+iγ with γ>0 and β>α. For each other conjugate pair with real part ≥a, use m_ρ copies of a probability measure on {0,π/Im ρ} with Laplace transform vanishing at ρ, where the transform convention is ∫exp(−su)dν(u). The atom at zero has weight exp(−π Re ρ/Im ρ) times the other. The support lengths sum to a finite number by the density input, so convolution gives a probability measure (law of a convergent sum). No factor vanishes at ρ* if its real part differs from β. To avoid accidental vanishing from equal real parts, choose ρ* of least positive height at its real part. Then all same-real-part factors have smaller spacing than π/γ. The product at ρ* is nonzero by absolute summability of the deviations from one.

Convolve with a smooth probability density of arbitrarily short support in [0,∞) with transform nonzero at ρ* and decaying as exp(−c√|t|) on bounded vertical strips. For example convolve uniform laws on [0,δ/j²], j≥1. Each transform is ≤1 in the right half-plane and ≤2j²/(δ|t|); the first floor(√(δ|t|)/2) factors are each ≤1/2. Fourier inversion with all polynomial weights proves smoothness. For unsigned detection compress the whole filter into arbitrarily short support by replacing finitely many two-point factors by signed real measures on {0,h₀,2h₀} with polynomial in exp(−h₀s) having the required conjugate roots. Take h₀ small enough to avoid collisions at ρ*. The tail already has arbitrarily small length. A signed filter suffices since only absolute mass is then claimed.

### Contour and signs

Let K be the resulting density, supported on [0,H], with transform J. At v=L−w the convolution ∫K(u)V_X(exp(v−u))du is the inverse Laplace integral of J(s)G_X(s)/(sζ(s)) on Re s=2 by absolute convergence. Move to a vertical line σ₁∈(a,β) avoiding zeros, leaving just the selected pair. For precision one can choose σ₁ at distance ≥c(1+|Im ρ|)^−3 from every relevant real part by excluding intervals of summably small total length, including zeros slightly to the left of a. Choose horizontal edges at heights tending to ±∞ similarly separated from all ordinates. On these lines 1/ζ is bounded by exp(O(log²(2+|t|))) at large heights. Indeed on disks centered at 2+it of radius between 1.8 and 1.9 avoiding boundary zeros, factor off the O(log |t|) zeros by disk Blaschke factors (Jensen at radius 1.95). The quotient is polynomially bounded on the boundary and bounded below at center. Harnack applied to a constant times log |t| minus its log modulus gives a polynomial lower bound on radius 1.7. Each removed factor there is bounded below by a constant times the distance to its zero. These bounds, T15 with left margin inside (λ,a), and J decay justify the shift and give error O(exp(σ₁L+o(L))) uniformly for bounded w≥0.

For multiplicity m at ρ*, the pair contributes

    2 Re[C G_X(ρ*) exp(ρ*(L−w)) L^(m−1)] + o(|G_X(ρ*)| exp(βL)L^(m−1))

with fixed C≠0 by T13 and J(ρ*)≠0. Vary w over [0,2π/γ] to obtain either sign at full amplitude. Positivity and boundedness of K then give the assertion for h=H+2π/γ. For unsigned mass with an arbitrarily small allowed w interval, the maximum absolute cosine over that interval has a fixed positive lower bound, which suffices. When θ is unattained choose a near enough to θ to exclude all low zeros. The summable support tail and the period both tend to zero, proving the last assertion.

## T17. Logarithmic derivative rigidity

This removes the entropy threshold entirely for the subpower question. Let X tend to infinity along any unbounded sequence. At each X independently prescribe real prime weights w_p in [0,2] for 5≤p≤X. All others have weight 1. Use

    V_X(x)=Σ_{n≤x} μ(n) ∏_{p|n} w_p ,
    G_X(s)=∏ (1−w_p p^(−s))/(1−p^(−s)),   H_X=G_X′/G_X.

Fix 1/2≤σ<1. Suppose on every compact subset of Re s>σ the supremum of |H_X| is X^o(1) or smaller, and

    1+∫₁^X |V_X(x)|² dx/x^(1+2σ) ≤ X^o(1).

Then ζ has no zero with real part >σ. In particular at σ=1/2 this proves RH under the displayed arithmetic bounds. No bound on G_X itself on this half-plane is assumed. This distinction allows changes far beyond T13.

### Proof

Put L=log X, P_X(s)=s∫₁^X V_X(x)x^(−s−1)dx and Q_X=ζ P_X. On each compact of Re s>σ the integral and its derivative are bounded by exp(o(L)) by Cauchy–Schwarz, since ∫₁^∞(1+log x)² x^(−1−2δ) dx is finite for every fixed δ>0. On Re s>1 the untruncated integral equals G_X/ζ by absolute convergence. The uniform bound |V_X(x)|≤x(1+log x) shows Q_X−G_X and its derivative are O_K((1+L)² X^(1−min_K Re s)) on each compact K there. The same region has G_X bounded above and away from zero uniformly on compacts by the absolutely converging Euler logarithms. All local factors are nonzero for Re s>1/2 because 2<√5.

Consider the analytic residual

    F_X(s)=(s−1)² (Q_X′(s)−H_X(s) Q_X(s)).

The factor clears both possible poles. On compact subsets of Re s>σ this is bounded by exp(o(L)), using the regularized ζ and its derivative. On any closed disk strictly inside Re s>1 it is exponentially small in L by the right-hand estimates. Therefore it is ≤exp(−c_K L) on every compact K of Re s>σ for a constant c_K>0. Explicitly center disks at a fixed real C>1 so large that K fits inside radius r<C−σ (possible by expanding |C−s|²). Use a slightly larger radius still inside the domain and a smaller positive radius lying in Re s>1. Hadamard three circles gives the claim with a fixed positive weight on the small disk.

Suppose ρ is a zero in this domain. Fix an annulus of radii 0<r₁<r₂ about ρ whose closed outer disk is inside the domain and avoids 1. There exists a radius r_X in this interval with

    min_{|s−ρ|=r_X} |Q_X(s)| ≥ exp(−o(L)).

Here is a direct justification. Apply Jensen to U_X=(s−1)Q_X in concentric disks centered at a sufficiently large fixed C as above enclosing the entire outer disk strictly inside. At C the modulus is bounded below uniformly for large X by the right-hand estimate. On the largest disk the maximum is exp(o(L)), so the number of zeros in a slightly smaller disk is o(L), counting multiplicities. Choose an intermediate circle avoiding zeros, still enclosing the target with fixed positive margin. Divide U_X by the disk Blaschke factors of all enclosed zeros. On the boundary the modulus is unchanged, and at C it has not decreased. Harnack applied to the difference of an o(L) upper bound for the log modulus and the harmonic log modulus of this quotient gives a lower bound −o(L) throughout the target disk. Each removed factor is bounded below by |s−a|/D for its zero a and a fixed sufficiently large D. On a circle of radius r about ρ this is at least |r−|a−ρ||/D. The integral over [r₁,r₂] of log(D/|r−|a−ρ||) is bounded uniformly in a by integrability of the log singularity. Summing over o(L) zeros and averaging gives the required radius. Dividing back by s−1 costs a bounded factor.

On this circle Q_X′/Q_X−H_X is exponentially small by the residual estimate. Its integral divided by 2πi is thus an integer tending to zero, since H_X is holomorphic inside. But Q_X has at least the zero ρ and no poles in this disk. This contradicts the argument principle and proves the result.

## T18. Arbitrary subpower prime blocks and rare events

Changing every prime through Y=X^o(1) arbitrarily in [0,2] (keeping 2,3 fixed) meets the logarithmic derivative hypothesis, since each term contributes O(log p) uniformly on Re s≥1/2. Thus a single successful choice per cutoff on any unbounded sequence suffices. The same holds for any X^o(1) individual prime changes up to X, regardless of location.

For the full independent fair masks the following stronger statement holds. If at any unbounded sequence of X there are events of mass ≥exp(−X^o(1)) on which the shifted energy of T17 is ≤X^o(1), then there are no zeros to the right of σ. To see this, on each fixed compact strictly right of 1/2 the linear part of H_X is Σ ξ_p(log p)p^(−s), and the higher prime powers are absolutely bounded by O_K(Σ(log p)p^(−2 min_K Re s)). The linear part has bounded variance proxy on a slightly enlarged rectangle. As in T13 disk averaging of its squared exponential gives

    Pr(sup_K |H_X| > C_K(1+√u)) ≤ exp(−u),   u≥1.

Take u twice the negative logarithm of the event mass plus 2. To get a single sequence on all compacts use nested rectangles exhausting Re s>1/2 and let the rectangle index increase sufficiently slowly that C_K≤exp(√L), possible since every fixed constant is finite. Choose one successful mask in the intersection at each X. Its H_X meets T17. Consequently if RH fails, there are constants c,δ>0 such that for every sufficiently large X,

    Pr(E_final≤X^δ) ≤ exp(−X^c).

Indeed otherwise choose c=δ=1/j and successively larger counterexamples. Conversely B=0 implies high probability of subpower energy by T1. This does not provide the required events unconditionally.

## T19. Necessary smallness even at moving frequencies

In T17 suppose the bound on H_X holds also on each fixed compact translated vertically by i t_X, with |t_X|≤X^o(1), for a chosen sequence of heights. Then on those translated compacts

    H_X(s)=o(log X) uniformly.

For weights changed at X^o(1) primes this applies to every such sequence, including fixed heights. Work on translated disks in T17. The ζ function with its pole cleared and its first derivative cost only exp(o(L)) there by the fractional-part integral and Cauchy estimates. The factors s, s−1 in the proof cost the same. At the translated center C+i t_X, |G_X| is bounded below uniformly by absolute convergence. Hence the residual bounds and Jensen argument hold on translated disks with constants independent of X. In applying the winding argument use U_X=(s−1)Q_X. Since T17 excludes zeros of ζ in the domain, the only possible zero to be checked is that of P_X. At bounded heights one must handle the pole at 1 separately, as follows.

For unbounded heights tending to infinity the pole is outside all fixed translated disks. Any zero of Q_X in a fixed translated compact could be surrounded by a circle of fixed inner and outer radii as in T17, with center allowed to vary. This is impossible by winding. Thus Q_X is zero-free on every such compact eventually. Harnack in a slightly larger disk centered at C+i t_X gives log |Q_X|=o(L) uniformly on the compact, using the center lower bound. Interior harmonic derivative estimates give Q_X′/Q_X=o(L), and the residual then gives the assertion. For bounded heights use the same reasoning on disks avoiding 1. On any fixed compact away from 1 there are eventually no zeros by winding. Harnack along a finite chain of disks avoiding 1 propagates the estimate from C. Finally H_X is holomorphic even at 1, so the maximum principle on a small circle about 1 gives the same bound inside without requiring any zero count there. The two cases suffice by subsequences.

## T20. Resonant masks invisible on fixed compact sets

For each fixed A>2 there are deterministic weights differing from 1 only on primes in [cy,y], y=L^A, with H_X bounded on each fixed compact of Re s>1/2, yet E_final≥X^δ eventually for some δ>0. This conclusion is unconditional. It explains why controlling a fixed list of frequencies does not by itself control the energy of a varying mask.

Take w_p=1+cos(t log p) on this band, t∈[T,2T], T=y^5. Define B(s)=Σ_{cy≤p≤y} (log p)p^(−s). On a fixed rectangle strictly right of 1/2, each B(s±it) has mean squared modulus over t at most

    O_K((log y)² y^(1−2σ₀) + (log y)² y³/T),

where σ₀>1/2 is its left edge. Indeed distinct logarithms have spacing ≥1/y, and the average of a nondiagonal exponential is O(y/T). This tends to zero. Area integration and disk mean give uniform convergence to zero in probability on smaller compacts. Also B(σ+2it) tends to zero in probability for any fixed 1/2<σ<1−1/A. Choose t_X so these conclusions hold simultaneously on a slowly increasing exhaustion of compact sets and at that σ, by taking successively larger finite lists once their failure probabilities sum to less than one. The logarithmic derivative is

    H_X(s)=(B(s−it_X)+B(s+it_X))/2 + O_K(Σ_{p≥cy}(log p)p^(−2σ₀)).

The error tends to zero uniformly also on vertical translates. Thus H_X→0 on fixed compacts, but H_X(σ+i t_X)=B(σ)/2+o(1) has magnitude ≫ y^(1−σ)≫L by the band count T8. The translated subpower hypothesis holds by the support size. If the critical energy had liminf log E/L=0, T19 along a subsequence would give a contradiction. This proves the claimed positive exponent. The same construction has log G_X→0 on fixed compacts by including the corresponding polynomials with the log p weight omitted in the finite lists.

## T21. Elementary logarithmically improved zero-free strip

This auxiliary input addresses FOUR's one-sided derivative problem at θ=1. It is classical analytic number theory, separate from the SAM mask results. Here is a derivation using only elementary differencing, complex analysis and the Euler product. Write T large, U=log T, W=log U and r=W²/U. Throughout T/2≤|t|≤3T,

    log |ζ(σ+it)| ≤ C W      (σ≥1−10r),
    ζ(σ+it) ≠ 0               (σ≥1−c W/U)

for absolute C,c>0. In particular the latter width gives arbitrarily large logarithmic savings against X^(σ−1) at T=X^δ by taking a sufficiently small fixed δ. The growth of the reciprocal and the number of frequency cells still matter for contour use.

### Differencing estimate

Choose k=floor(W/4). Uniformly for T^(1/k)≤N≤T², on any interval I⊂[N,2N] the sum of n^(−it) has modulus ≤N exp(−U^(1/2)) for large T. Write a=log T/log N∈[1/2,k], m=floor(a)+2, H=floor(N^(1/(4k))). Take m−2 successive forward differences of the phase f(x)=−t log x/(2π), each shift h between √H and H. The second derivative of the resulting phase is an integral of f^(m) over the shifts, of constant sign and monotone magnitude. On the overlapping intervals its absolute size lies between

    exp(−O(k log k)) N^(a−m) ∏ h    and    exp(O(k log k)) N^(a−m) ∏ h.

Since a−m is in [−2,−1), the upper bound is ≤N^(−2/3) eventually. The lower is ≥N^(−2+1/(10k)) because at least one shift contributes √H if m>2, and for m=2 one has a≥1/2. These estimates absorb the factorial and endpoint factors since log N≥U/k.

For completeness if an interval of length ≤N has monotone first derivative with second derivative of constant sign and absolute size between λ and Rλ, with 0<λ<1/4, the exponential sum in cycles is O((NRλ+1)/√λ). Split the derivative range at distances √λ from the integers. Each near-integer part has length ≤2/√λ, with O(NRλ+1) parts. On each intervening part discard endpoint terms and use telescoping with the inverse factor 1/(exp(2πi Δf)−1). Its supremum and variation are O(1/√λ) by monotonicity of the increments and the cotangent formula. This proves the bound. Here the ratio R is at most exp(O(k log k)) for fixed shifts, so the normalized last sum is O(N^(−1/(25k))) for large T.

At each previous step the normalized modulus squared is at most C(H^(−1/2)+max |S_h|/N), with S_h the next difference sum on the overlapping interval and the maximum over √H≤h≤H. This follows by averaging H translates of the zero-extended sequence, applying Cauchy–Schwarz over ≤N+H+2 sites and expanding, bounding small shifts trivially. Iteration costs an absolute multiplicative constant after taking roots and gives ≪exp(−log N/(25k·2^k)), which implies the asserted estimate since 2^k≤U^(log(2)/4).

Truncate ζ at floor(T²) by the fractional part integral with error O(T·(T²)^(−σ)+(T²)^(1−σ)/T) near 1. Partial summation on the above dyadic intervals costs at most O(U exp(20W²−√U)) for 1−10r≤σ≤2. The smaller terms cost O(U exp(10rU/k))=exp(O(W)) absolutely (one transition interval can also be included here). Larger σ follow by absolute convergence.

### Local zero count and zero exclusion

Center at s₀=1+r+it. The Euler product gives |ζ(s₀)|≥1/ζ(1+r)≫r. Jensen on radius 6r gives O(W) zeros on radius 5r. For |s−s₀|≤2r,

    ζ′/ζ(s)=Σ_{|ρ−s₀|<R} 1/(s−ρ)+O(W/r),

counting multiplicity and choosing any zero-free boundary radius R between 4r and 5r. To see it divide by disk Blaschke factors as in T16. The log modulus of the quotient is bounded above by O(W) and at center below by −O(W). Harnack and harmonic derivative bounds control its logarithmic derivative by O(W/r). Each Blaschke correction beyond the principal fraction costs O(1/r).

Put h=bW/U with b small. For a putative zero β+it, β≥1−h/10, apply the Euler product inequality from 3+4cos v+cos 2v≥0 to −ζ′/ζ at 1+h and the shifts it,2it. Every zero term in the two shifted negative logarithmic derivatives has nonpositive real part, since Re ρ≤1. The zero considered appears in the first shifted disk. Thus

    0 ≤ 3/h − 4/(1+h−β) + O(U/W).

This is impossible for sufficiently small b since 4/1.1>3. The same local estimates at 2t use comparable scales. This proves both claims.

## T22. Density uniform near one

For 1/log T≤h≤1/16, the number of zeros of real part ≥1−h at heights [T,2T] including multiplicities is O(T^(12h)(log T)^8). This quantitative version of the T16 density calculation supports FOUR's variable contour.

Indeed on 1−2h≤σ≤1+h and heights [T/2,3T] truncate ζ at floor(T²) as in T21 with error O(T^(−1+4h)). Multiply by the Möbius polynomial of length floor(T), costing ≤O(T^(2h)log T) in modulus. The integrated squared error over heights is O(T^(−1+12h) log² T). Subtract one. Remaining coefficients before n^(−s) vanish for n≤T, have modulus ≤τ(n), and vanish beyond T³. For each dyadic block N<n≤2N its squared height integral is at most

    C (T+N log(2N)) Σ_{N<n≤2N} τ(n)² n^(−2σ).

Expand the square, bound off-diagonal kernels by 2/log(n/m) for m<n, then use 2|a_m a_n|≤|a_m|²+|a_n|² and the harmonic sum. More directly sum over all blocks with no Cauchy loss: the comparable pairs m<n≤2m cost O(log T Σ n τ(n)² n^(−2σ)) by the same argument, and the separated pairs cost O((Σ τ(n)n^(−σ))²). Since τ²≤τ₄ by checking prime powers, Σ_{n≤T³} τ(n)²/n≪log⁴ T by expanding four harmonic sums. Thus the comparable pairs cost O(T^(12h)log⁵ T), separated pairs O(T^(12h)log⁴ T) by two harmonic sums, and the diagonal O(T^(4h)log⁴ T) by n>T. Integrate also in σ. As in T16 every occupied unit height interval costs ≫h² of the squared area integral by a disk of radius h at a zero, with bounded overlap for one disk per interval. Jensen gives O(log T) zeros per such interval, yielding the asserted estimate.

## T23. Exact exponent after deleting the small primes

For fixed A>0, L=log X and y=L^A, delete every prime 5≤p≤y and leave all others ordinary. Let V_X denote this modified summatory function. Then

    lim log E(V_X)/L = max(2θ−1,1−2/A).

The same conclusion holds if all primes through y including 2,3 are deleted. In particular arbitrary deletion through the critical power A=2 cannot improve the ordinary exponent, and exceeding this power by any fixed amount forces a positive exponent even if RH holds.

The upper bound follows as in T7 using the deterministic initial block. When 2θ−1>max(0,1−2/A), T10 and T11 give the matching lower bound by the same deterministic comparison. Deleting 2 and 3 costs fixed bounded factors in these comparisons by the geometric inverse and forward dilation bounds. It remains to prove the lower exponent 1−2/A for A>2. The following local saddle argument does this independently of the size of θ.

### T23a. A filter isolating the real saddle

Put σ*=1−1/A. Fix 0<ε<1/4, v₀=(1−ε)L. Write G(s)=∏_{5≤p≤y}(1−p^(−s))^(−1), adding 2,3 if desired. Choose σ>0 by

    Σ log p/(p^σ−1) = v₀

over the same primes. The sum decreases from infinity to zero, and uniformly near σ* it is comparable to y^(1−σ) by T8's prime bounds and dyadic summation. Thus σ=σ*+O(1/log y). Moreover log G(σ)=O(L/log y) by the same estimates, and

    B₂=(log G)″(σ) ≍ L log y,   |(log G)‴(σ+it)| ≪ L(log y)².

Indeed differentiate the absolutely convergent finite collection of prime-power series. Terms in powers ≥2 cost O(1) since σ stays strictly above 1/2. The band [cy,y] gives the lower bound.

Choose a small fixed a>0, for instance ε²/100, and a large fixed D with aD²>10. In the rectangle (σ*+1/2)/2≤Re s≤2, |Im s|≤D include every zeta zero with multiplicity in a polynomial P(s)=∏(s−ρ); take D avoiding boundary ordinates. Conjugation makes P real on the real axis and P(σ*)≠0 by the alternating eta series. These are finitely many existential factors in a proof, with no locations or conjectural inputs required. Write J=P/(sζ(s)), holomorphic throughout the rectangle. Consider

    I=(1/(2πi))∫_{Re s=2} J(s) G(s) exp((s−σ)v₀+aL(s−σ)²) ds.

The part |Im s|>D is exponentially small by absolute convergence at 2 and Gaussian decay. Shift the rest to Re s=σ. Horizontal pieces are exponentially small since |G(s)|≤G(σ)=exp(o(L)) throughout the shift and J is bounded. On the new line outside |t|≤1/log y the integral is O(G(σ) exp(−aL/log² y)). Inside, the real part of log(G(σ+it)/G(σ)) is ≤−c B₂ t² by retaining the first prime powers and 1−cos u≫u² on |u|≤1. At t=z/√B₂ the linear phase cancels by the saddle equation, the quadratic gives −z²/2, and the cubic error is O_z(√(log y/L)). Also aLt²→0 there. Dominated convergence gives

    I ∼ J(σ*)G(σ)/√(2π B₂).

### T23b. Localizing the arithmetic side

Insert the absolutely convergent integral for G/(sζ) on the initial line. The result is

    I=∫₀^∞ V_X(exp v) exp(−σv) P(σ+∂_{v₀}) g(v₀−v) dv,
    g(u)=(4πaL)^(−1/2) exp(−u²/(4aL)),

with σ frozen under differentiation. This follows by Gaussian inversion and polynomial differentiation. The differentiated kernel is bounded by C_P(1+|v−v₀|/L)^deg(P) g(v₀−v). Outside [(1−2ε)L,L] the integral is exponentially small: use |V_X(exp v)|≤exp v, |v−v₀|≥εL and the choice of a. In detail with z=|v−v₀|/L≥ε the exponent per L is at most 1+z−z²/(4a)≤−1−z²/(8a). On the central interval use Cauchy–Schwarz against the critical energy in log coordinates. The kernel has bounded squared integral for L≥1, giving

    |I| ≤ C E(V_X)^(1/2) exp(−(σ−1/2)(1−2ε)L)+O(exp(−L)).

Since J(σ*)≠0, G(σ)≥1 and B₂ has polynomial growth in L, comparison yields liminf log E/L≥(2σ*−1)(1−2ε). Send ε to zero. This proves T23.

## T24. Complete power law for arbitrary attenuation on subpower prime ranges

For each X let 0≤w_p≤1 on any primes p≤Y=X^o(1) and 1 elsewhere. This includes arbitrary partial deletion, with 2 and 3 allowed here. Put

    m(s)=Σ_p Σ_{j≥1} (1−w_p^j)(log p)p^(−js)    (s>0 real),
    m(s_X)=L.

If all weights equal 1 put s_X=0. Otherwise the solution is unique by monotonicity. Then without any regularity in the masks or the cutoffs,

    log E(V_X)/L = max(2θ−1, 2s_X−1) + o(1).

Thus attenuation alone on any subpower initial range cannot lower the power exponent. In contrast T17 covers either direction of weight changes but asserts only rigidity at the subpower boundary.

### Upper estimate and transfer from the ordinary history

It suffices to consider a subsequence s_X→s*. Indeed m(1)≤Σ_{p≤Y} log p/(p−1)≪log(2Y)=o(L) by T8 dyadic bounds, so all limit points are in [0,1]. For fixed σ>max(1/2,s*) we have m(σ)=o(L): above a fixed prime cutoff Z compare to m(s_X) with gain Z^(-(σ−s_X)), then send Z to infinity. The same proof works with no changed primes. Hence Σ (1−w_p)p^(-σ)=o(L). Each factor (I−w_p D_p)/(I−D_p) and its inverse have shifted norm ≤1+(1−w_p)p^(-σ)/(1−p^(-σ)) by the geometric series. The shifted energies therefore compare within exp(o(L)) both ways. As in T7 the upper exponent is at most max(2θ−1,2s*−1), with the trivial bound at 1. If θ>max(1/2,s*), the interpolation in T10 gives the lower exponent 2θ−1 using this comparison and the convergence in T11.

### Averaged localization, including s*=1

It remains to obtain 2s*−1 when s*>1/2. Fix 0<ε<1/4 and choose σ by m(σ)=(1−ε)L. Then σ→s*: it is ≥s_X and m(s*+δ)=o(L) for each δ>0. Also σ<1−1/log(2Y) eventually. Indeed at 1−1/log(2Y) the sum is O(log(2Y)) by the geometric prime bounds for Y→∞, which holds here since m(σ) diverges. In particular L(1−σ)→∞.

The quotient G(s)=∏(1−w_p p^(−s))/(1−p^(−s)) has nonnegative Dirichlet coefficients. Its logarithm has coefficients (1−w_p^j)/j at p^j. Hence log G(σ)=o(L) by splitting at fixed primes as before (large primes cost ≤m(σ)/log Z). Under weights proportional to the coefficients times n^(−σ), the variable Z₀=log n has mean m(σ) and variance O(L log(2Y))=o(L²), by differentiating twice and using absolute convergence of all j≥2 contributions uniformly above 1/2. Thus Z₀/L→1−ε in probability.

Use T23a with σ* replaced by s*, and a=ε²/400. Average its integrals I over centers v₀=uL against a fixed smooth nonnegative density ψ(u) supported in (1−3ε/2,1−ε/2) positive at 1−ε. The horizontal and tail estimates are unchanged. On the shifted line, divide by G(σ) and substitute t=z/L. The average is

    G(σ)/(2π L) ∫_{|z|≤DL} J(σ+iz/L) exp(−az²/L)
        E[exp(−iz Z₀/L)] ∫ψ(u)exp(izu)du dz + O(exp(−cL)),

where the displayed expression includes the prefactor restored after the substitution. Replacing J by J(σ) inside costs O(1/L) in the integral by bounded derivative and rapid decay of the transform of ψ. The remaining integral without J tends to 2πψ(1−ε)>0 by dominated convergence and Fourier inversion. If s*<1 then J(σ) tends to a nonzero constant. At s*=1 the simple zero of 1/ζ gives |J(σ)|≍1−σ≫1/L with L|J(σ)|→∞, still dominating the replacement error. Thus the absolute average is at least exp(−o(L)). T23b applies uniformly on the support of ψ since its distance from the outer endpoints is ≥εL/2 and a was decreased accordingly. This proves the lower bound after ε tends to zero, with no local limit assumption on the selected primes.

### Examples

Deleting L^(b+o(1)) primes all of size L^(A+o(1)) uniformly, 0<b≤A, has s_X→b/A by direct substitution. For all primes up to L^A this recovers T23 by dyadic bounds. Deleting a full band [cY,Y] with log Y=o(L) and log Y/log L→∞ forces s_X→1 by T8, hence energy X^(1+o(1)). This shows exactly why a very sparse surviving arithmetic history can still have maximal power growth.

## T25. Local propagation with an exponentially small differential residual

This analytic lemma upgrades T17 from subpower exclusion to exact power rigidity. Let Ω be a connected open region, L→∞ along a sequence, and Q,H varying holomorphic functions there. On each compact K suppose

    log |Q| ≤ C_K L,     |Q′−H Q| ≤ exp(−c_K L),     c_K>0,

for large L. Suppose log |Q|=o(L) locally uniformly on a nonempty open subset. Then Q is eventually zero-free on each compact, log |Q|=o(L) locally uniformly everywhere and H=o(L) there.

### Local circle estimate

In a fixed closed disk contained in Ω suppose a center z₀ satisfies log |Q(z₀)|=o(L). Normalize a surrounding disk to the unit disk by a fixed translation and scaling. Write C for a fixed upper bound constant as above. Given any ε>0 there exists a fixed small r>0 depending only on C,ε such that on some circle of radius between r and 2r centered at zero,

    log |Q(z)| ≥ −εL  everywhere.

The radius may depend on L. Indeed take an outer Blaschke radius R∈[3/4,7/8] avoiding zeros on its boundary. Write Q as the zero-free quotient times the disk factors B_a(z)=R(z−a)/(R²−conj(a)z) of all interior zeros, repeated by multiplicity. Jensen gives Σ log(R/|a|)≤(C+1)L, also bounding the gap at the center between the quotient log modulus and CL from above. Harnack on this nonnegative gap bounds the decrease of the quotient log modulus from its central value by O((C+1)rL) on |z|≤2r.

For zeros |a|≥√r, the positive harmonic function −log|B_a| on |z|<√r increases there by at most O(√r) times its central value, by Harnack. Their total cost is O((C+1)√r L). There are at most (C+1)L/log(R/√r) closer zeros. On |z|=t∈[r,2r] their individual log loss relative to the center is at most

    log⁺( |a| / ||a|−t| ) + O(r),

by the explicit factor ratio. This bound has uniformly bounded average in t: for |a|≥4r use log 2, otherwise rescale by r and integrate the logarithmic singularity on [1,2]. Pick a radius whose total loss does not exceed its average. Adding the estimates gives total loss O((C+1)L(√r+1/log(1/r))) relative to the center. Taking r small proves the claim. The relative comparison is essential here because Jensen allows order L zeros in a fixed disk.

### Propagation

Take ε smaller than the residual exponent on the surrounding disk. On the selected circle |Q′/Q−H| is exponentially small. Its winding integral counts the zeros of Q inside, so the count is zero for large L. In particular the disk of radius r about the good center is zero-free. The harmonic functions log|Q|/L are bounded above and locally bounded below there by Harnack at the center. Every subsequence has a locally uniformly convergent further subsequence by harmonic interior estimates. If the center is in the known open region of convergence to zero, each such limit vanishes on a nonempty open set and hence everywhere in this disk by harmonic uniqueness. Thus the whole sequence converges to zero there.

The region of local uniform convergence to zero is relatively closed in Ω: near any point of its closure choose a fixed surrounding compact disk and use the same C, residual exponent and physical radius for all centers in its middle half. Take a known good center sufficiently close that its new disk covers the point. Connectedness completes the proof. Harmonic derivative estimates give Q′/Q=o(L) on compacts, and division of the residual gives H=o(L).

## T26. Mixed-weight power rigidity

Use the T17 masks and assume H_X is bounded by exp(o(L)) on compact subsets of Re s>1/2. For any sequence along which log E(V_X)/L→d, we have

    θ ≤ (1+d)/2,    H_X=o(L) locally uniformly on Re s>(1+d)/2.

In particular **no arbitrary mixed deletion and amplification on X^o(1) primes ≥5 can lower the ordinary energy power exponent**. The lower exponent means liminf, allowing a new choice at every X. The same result permits any other masks meeting the logarithmic derivative bound.

Here is the required propagation rate. With P_X,Q_X,F_X as in T17, on each compact of Re s>1/2 we have |F_X|≤exp((d/2+o(1))L) and the same bound for Q_X away from 1. On a disk with leftmost real part b>1 we have |F_X|≤exp((1−b+o(1))L). For a compact K with leftmost real part m>(1+d)/2 choose 1/2<a<m and 0<κ<1 with

    (m−a)(1−κ)/log(1/κ) > d/2.

This is possible by taking a near 1/2 and κ near 1. Use concentric circles centered at a large fixed C, of inner radius κC, outer radius C−a and intermediate radius R_K=max_{s in K}|C−s|=C−m+O_K(1/C). The inner left edge is b=(1−κ)C. In the three-circles bound the weight of the inner estimate is log((C−a)/R_K)/log((C−a)/(κC)). Its product with b tends to (m−a)(1−κ)/log(1/κ). Thus for sufficiently large fixed C the interpolated exponent is strictly negative. This proves exponential decay of F_X on K.

Apply T25 on Re s>(1+d)/2 with 1 removed, anchored on Re s>1 using the absolute Euler products. There Q_X=ζP_X would have a zero at any zeta zero, contradicting the lemma. The H_X conclusion at 1 follows by the maximum principle if needed. The case d=1 gives the trivial spectral upper bound and the direct Euler estimate on the right. All possible limits have d∈[0,1] by the divisor bound.

The H_X conclusion also holds on any fixed compact translated by i t_X with |t_X|=X^o(1) provided the initial exp(o(L)) hypothesis holds on all such translated compacts for that sequence of translations. Indeed for |t_X|→∞ apply the same proof to the translated functions, where the pole at 1 is eventually absent on each fixed disk and the T25 argument uses only finitely many disks to reach a fixed compact. All polynomial height costs are exp(o(L)). Bounded subsequences follow from the unshifted conclusion.

## T27. Exact lower quantiles and the full interval of attainable exponents

For fair masks let the lower quantile be the smallest d with Pr(log E_final/L≤d)≥p_X. For any 0<p_X≤1/2 with log(1/p_X)≤X^o(1) this quantile tends to 2θ−1. Indeed T1 and T11 give the upper bound. Apply the compact tail and exhaustion argument of T18 to the event attaining the quantile and use T26 on any convergent subsequence for the lower bound. Equivalently for every fixed δ>0 there exists c>0 such that

    Pr(log E_final/L ≤ 2θ−1−δ) ≤ exp(−X^c)

eventually, by the same subsequence contradiction as T18. This removes the A-dependent threshold from the lower tail of T10. The upper tail retains the T7 threshold.

For arbitrary deterministic weights in [0,2] on primes 5≤p≤L^A, ordinary elsewhere, the set of attainable limiting exponents is exactly

    [2θ−1, max(2θ−1,1−2/A)].

Use T26 below, deterministic T7 above and T23 with all smaller cutoffs for interpolation. This holds even when restricted to 0 and 2 throughout the band: to obtain a target attained by deletion through L^a (or no initial deletion), use independent fair signs on the remaining primes through L^A. T1 compares to that starting history since those factors are initially ordinary, so at least one realization works with log cost O(log L). In particular every assignment through L^(2+o(1)) has the ordinary exponent.

## T28. Exact cost of a hidden resonance

The positive exponent of T20 is exactly max(2θ−1,1−2/A). The deterministic T7 upper bound applies. If a subsequential limit d were below 1−2/A, choose (1+d)/2<σ<1−1/A. In T20 the convergence of B(σ+2it_X) to zero holds for every such fixed σ because the compact convergence of the high-frequency polynomial at twice the selected height can be imposed on the same exhaustion. Even with only the single σ imposed there, one can instead choose σ successively closer to 1−1/A on a countable dense list in that construction. Then |H_X(σ+it_X)|≫L^(A(1−σ)), contradicting T26. This proves the formula for the constructed masks with the indicated simultaneous choice. The same resonance test at height zero gives the same exponent for doubling every prime in the band, since H_X(σ) is then a sum of positive terms of this size. T26 supplies the ordinary lower exponent in both cases.

## T29. One Cayley measurement at arbitrary sparse orders

This separate analytic route compresses the prime logarithmic derivative, extending the displaced-center observations of ONE §§O1 and O10 to one scalar at each order with no dense scan. Define

    h(s)=(s−1)ζ(s),  t_n=1/ceil(n^(1/3)),  s_n(z)=it_n+1/(1−z),
    C_n=[z^n] h′(s_n(z))/h(s_n(z)),   n≥1.

The derivative is in s. The following dichotomy holds.

* Under RH, |C_n|<1/2 for all n≥28.
* If RH fails, |C_n| tends to infinity exponentially along **every** sequence of orders tending to infinity. Its nth root tends to the maximum of |ρ/(ρ−1)| over nontrivial zeros.

Thus infinitely many successes |C_n|≤1, even on an arbitrarily prescribed infinite subsequence, are equivalent to RH. The unresolved step is to establish these successes without the zero assumption. The test uses familiar ingredients of Li-type criteria. The shift eliminates ties with a quantitative separation.

### Pole formula and normalization

The completed ξ(s)=s(s−1)π^(−s/2)Γ(s/2)ζ(s)/2 is entire of order one, symmetric around 1/2. For clarity, these classical inputs follow by integrating the Gaussian theta identity (Poisson summation), splitting at one, giving

    ξ(s)=1/2 + s(s−1)/2 ∫₁^∞ Σ_{n≥1} exp(−πn²u)
                       (u^(s/2)+u^((1−s)/2)) du/u.

This gives order at most one by the gamma integral and no extra zeros by the Euler product, symmetry and the gamma function. Hadamard factorization of order at most one gives the logarithmic derivative as a constant plus Σ_ρ(1/(s−ρ)+1/ρ), counting multiplicities. The gamma product applied to Γ(1+s/2) in ξ gives the analogous additional simple poles at −2,−4,… for h′/h. Constant terms drop out. These normally convergent regularized sums justify coefficient extraction in a small disk about z=0. With S=1+it_n and w_ρ=(ρ−it_n)/(ρ−S), this yields exactly

    C_n = −Σ_{ρ nontrivial or negative even} w_ρ^(n−1)/(ρ−S)².

Indeed 1/(s_n(z)−ρ)=(1−z)/((S−ρ)(1−w_ρ z)). The potential center pole is absent since ζ has no zeros on Re s=1 (also by the Euler inequality in T21, taking h→0 at each fixed nonzero height). On RH each nontrivial |w_ρ|=1. Subtracting the ξ logarithmic derivatives at 1 and 0 by symmetry gives

    Σ 1/|ρ|² = 2 ξ′(1)/ξ(1) = 2+γ_E−log(4π) < 1/16

under RH, using the Laurent expansion at 1 and the gamma duplication formula. The last crude bound follows for example from γ_E<0.58 by harmonic sum comparison and log(4π)>2.52. For n≥28, t_n≤1/4, hence |ρ−S|≥|ρ−1|/2. The nontrivial contribution is <1/4. Trivial zeros contribute at most Σ_{k≥1}(2k+1)^(−2)=π²/8−1<1/4. This proves the first claim.

### Splitting every tie

If RH fails, symmetry gives some β=Re ρ>1/2. For such a zero write γ=Im ρ. Then

    |w_ρ(t)|^(−2)=1−(2β−1)/(β²+(γ−t)²).

The maximum modulus at zero exceeds one and is attained by a finite set of distinct zeros since high zeros tend to modulus one uniformly for small t. For any two different right-hand zeros equality of these expressions after cross multiplication is a polynomial in t of degree at most two, never identically zero: the quadratic coefficients would first force equal β and the linear coefficients equal γ. Hence on a sufficiently short positive interval there is a unique winner among distinct zeros, and its log-modulus gap over every other one is ≥c t² for fixed c>0. The constant covers the high tail by the strict gap from one. Multiplicities add with the same sign for the winner. The sum of all reciprocal squared distances to S is uniformly bounded by absolute convergence, so the relative error from all remaining terms is O(exp(−c(n−1)t_n²)). Since nt_n²→∞, the second claim follows. No separation assumption on zero ordinates occurs.

## T30. Finite eta recurrence and certified gap

Here is an arithmetic version of T29 with only K=8n+32 sites, n≥28. Put u=s−1 and

    η_K(s)=Σ_{j=0}^{K−1} (−1)^j (j+1)^(−s) (1−2^(−K)Σ_{l=0}^j binom(K,l)).
    D(s)=1−2^(−u),   b(s)=D(s)/u.

Use h_K=η_K/b in place of h. Then |C_n−C_{n,K}|≤2^(4n+20−K). Indeed η=Dh/u is the alternating zeta function. Its Euler transformation is obtained by integrating the finite geometric expansion of 1/(1+exp(−v)) in (1−exp(−v))/2 against exp(−v)v^(s−1)/Γ(s) on (0,∞). Expansion of the powers gives the weights displayed above (or count the chance the (j+1)st fair success occurs by trial K). The tail on |u|≤0.4 is ≤16·2^(−K): the absolute integral before division is bounded by 2^(−K)Γ(Re s), where Γ(Re s)≤3 by splitting at 1. The reciprocal gamma product bounds |1/Γ(1+u)| by exp(0.4+Σ_{k≥1}0.4²/(2k²(1−0.4)))<3.

For |z|≤1/16 we have |u|≤1/4+1/15<0.32, Re s≥14/15. Here |h|≥Re s−|s||u|/Re s>0.45 by the fractional-part integral and |b|≥log 2·(2−exp(0.32 log 2))>0.5 from its power series. Hence |η|>0.225. Also |η|≤10 on |u|≤0.4 by the same integral estimate. Cauchy on radius 1/20 about these s bounds both η′ and the tail derivative. Subtracting the two logarithmic derivatives therefore costs at most 2^(20−K), since b cancels. The z coefficient costs at most 16^n. No quotient by a near zero enters this analytic estimate.

For the finite recurrence take jets at S=1+it_n. The jet of (j+1)^(−s) has successive multiplier −log(j+1)/(k+1). For any jet a define q_k=((k+1)a_{k+1}−Σ_{i<k}q_i a_{k−i})/a₀. This computes its logarithmic derivative. Use q for η_K and r for D. Then

    C_{n,K}=Σ_{k=1}^n binom(n−1,k−1) [q_k−r_k+(−1)^k/(it_n)^(k+1)].

This follows by expanding the substitution z/(1−z) and the term 1/u. The tiny t_n calls for guard precision in the last cancellation.

## T31. Finite readings

Run python3 -B cayley.py. No direct Cayley eta jet operation appears in the mounted menu. The calculation uses the Run 105 samcalc_v3_0.py native_log, native_sin_cos and outward TernaryBall operations, with integer binomial coefficients and exact rational weights. The real and imaginary enclosures in cayley.log include the T30 error. In units of 10^(−14) they are

|n|ceil cube root|K|real|imaginary|
|---:|---:|---:|---|---|
|28|4|256|[575517534739,575517534740]|[−53809374711,−53809374710]|
|64|4|544|[−264612289805,−264612289804]|[51784245821,51784245822]|

Both moduli are below the threshold 1. These are finite observations. The open assertion is infinitely many successes.

## T32. A rational floor renewal with no prime data

This alternative to T30 uses the floor remainder directly. It provides one exact integer inequality per scale, with no logs, special-function evaluations or supplied zero data in its inputs. Fix integer K≥2, m=floor(log₂ K) (binary length minus one), n=floor(√m), J=Km and D=J+1. Set

    b=(K+1)/K,  f_j=((K+1)^j mod K^j)/K^j   (f₀=0),
    P_K(z)=(1−z)^D − (z/K) Σ_{j=0}^J f_j (1−z−1/K)^j (1−z)^(J−j).

Then P_K(0)=1 and deg P_K≤D. With s=1/(1−z),

    P_K(z)/(1−z)^D = 1−(s−1) B_K(s),
    B_K(s)=K^(−1)Σ_{j=0}^J f_j (1−s/K)^j.

On |z|≤1−1/n, for large K, the quotient differs by O(exp(−c m)) for an absolute c>0 from

    g(s)=(s−1)ζ(s)/s=1−(s−1)∫₀^∞ {exp v} exp(−sv) dv.

Indeed |s|≤n and Re s≥1/2+1/(4n) there. The identity for g follows by summing floors first on Re s>1 and continuing. Let h=log b. The mesh values at jh are exactly f_j. The geometric factors (1−s/K)^j differ from exp(−sjh) by a relative O(m(n²+n)/K) uniformly through J by the convergent log series. Changing the mesh multiplier from 1/K to h costs relative O(1/K). The weighted absolute sum h Σ exp(−jh/2) is bounded. In the integral and rectangular sum discard v≥m/4 at cost O(exp(−m/8)), since Jh>m/4 eventually. Up to this point {exp v} has total variation at most 2 exp(m/4+1) counting all jumps. The exponential factor has variation at most 2n by integrating the derivative. Thus the quadrature error is O(h(exp(m/4+1)+n)) including one boundary cell. Multiplying by |s−1| proves the stated exponential estimate.

### Zero-free disk under RH

Under RH, g is zero-free in Re s>1/2. On the above Cayley disk |g(s)|≥exp(−C n log(2n)). To see this, Re s≥2 gives a constant lower bound by the Euler product. Otherwise use a disk centered at 2+i Im s of radius 3/2−1/(8n). The integral expression gives log |g|≤O(log(2n)) throughout and the center has a constant lower bound. Harnack for the upper bound minus log modulus costs O(n) at s. This proves the claim. As n log n=o(m), P_K is eventually zero-free on |z|≤1−1/n with

    max |1/P_K| ≤ 2 n^D exp(C n log(2n))

there. Without RH each fixed zero of g in the open unit disk is approached by zeros of P_K by uniform convergence of the quotient on compacts and Rouché. The division by (1−z)^D does not change this count.

## T33. A single integer inequality with a dichotomy at all large scales

Let Q=K^(2J+1), p_i=Q[z^i]P_K for 1≤i≤D, integers by construction. Define the integer recurrence

    A₀=1,   A_l=−Σ_{i=1}^{min(l,D)} p_i Q^(i−1) A_{l−i}.

It gives a_l=A_l/Q^l=[z^l](1/P_K). Choose **any** integer N≥Dm, for instance N=Dm, and n≥3. The test is

    (n−2)^(2N) Σ_{l=N−D+1}^N A_l² Q^(2N−2l) ≤ n^(2N) Q^(2N).

Under RH this holds at all sufficiently large K uniformly for every such N. If RH fails, it fails at all sufficiently large K uniformly for every such N. Indeed divide left by right to obtain R=(1−2/n)^(2N)Σ a_l² over the last block. On RH, T32 and Cauchy give

    R ≤ 4D n^(2D) exp(O(n log(2n))) ((1−2/n)/(1−1/n))^(2N) → 0

because N/n≥Dm/n dominates D log n. If RH fails, take a zero z_K with |z_K|≤r<1 for large K as in T32. Multiplication gives

    P_K(z) Σ_{l=0}^N a_l z^l = 1 + Σ_{j=N+1}^{N+D} e_j z^j.

Each e_j uses only the last block. At z_K the tail must cancel one. Therefore

    1 ≤ r^(N+1) ||P_K||_{coeff,1} √D (Σ a_l²)^(1/2).

The coefficient one-norm is ≤2^D+(J+1)2^J/K by the binomial theorem. Hence R tends to infinity exponentially in N. No individual root separation or choice of frequency is needed. The verdict at infinitely many K, however sparse, suffices.

### Exact rate

For any such N, the nth-root analogue here is

    lim R^(1/(2N)) = max(1, sup_{Re ρ>1/2} |ρ/(ρ−1)|),

with empty supremum taken as zero. For the upper bound use any fixed circle strictly inside the first zero radius and the unit disk, then T32 and Cauchy, with exp(O(D)) lost to the denominator. For the lower bound off RH take r approaching that first radius from above. On RH the polynomial has a zero at 1 only if f_J=0, which does not hold here. Instead use its leading coefficient: the terms contributing at degree D have sign (−1)^D and sum to (−1)^D(1+Σ f_j/K). Thus the product of all root moduli is ≤1, so some root has modulus ≤1. The same last-block bound with r=1 gives the lower rate one.

The missing inequality is exactly the integer comparison above at infinitely many K. The construction compresses the input sites relative to the recurrence horizon, which may grow arbitrarily fast compared with K. It does not bound the bit size of the iterates independently of that horizon.

## T34. A sharp control for floor-based renewal

What part of T32 could imply its inequality? The following control keeps unit jumps, the counting function at **every integer**, an arbitrarily long initial segment, and arbitrarily small displacements of the remaining jumps. These features alone permit new zeros. The location of a jump at the exact integer, and hence the multiplicative Euler structure, is not imposed in the control.

Fix 1/2<β<1. For every sufficiently large N there is a prescribed set S of k=⌈C_β N^β⌉ integers in [N,2N]. For a positive fraction (depending on β) of t in [T,2T] for all sufficiently large T depending on N, one can replace the jumps n in S by λ_n∈[n−4πN/t,n], leaving all others fixed, so that

    Z(s)=ζ(s)+Σ_{n∈S}(λ_n^(−s)−n^(−s))   vanishes at s=β+it.

The number of changed sites and the displacement scale are sharp up to constants for this set of frequencies when restricted to O(N^β) sites. The choices of displacements can depend on t. Each modified sequence counts exactly m sites at every positive integer m. This construction is outside ordinary multiplicative arithmetic.

### Finding the frequencies

Let s=β+it. The interval average of ζ(s) tends to 1 and the average of |ζ(s)|² stays bounded by a constant M_β. Indeed use Euler–Maclaurin to T^(1+η) with η>0 so small that (1+η)(2−2β)<1 and a fixed large derivative order, exactly as in T16. The polynomial mean differs from 1 by O(T^((1+η)(1−β)−1)), and the second moment has diagonal bounded by ζ(2β) and off-diagonal o(1) by the T16 calculation. These estimates hold also if finitely many previous jumps n≥2 have been changed to distinct sites in (n−1/2,n]. For the second moment each such fixed frequency has vanishing cross average with the growing polynomial after removing its coincident terms, by separating the finitely many close frequencies and bounding the remaining kernel by O(1/T). Thus one may use M_β bounded uniformly for β≥3/4, β<1, for large T depending on the previous changes and β.

By the first moment, the set with 1/4≤|Z_old(s)|≤8M_β has positive lower density in these intervals: the contributions to the mean modulus from the two discarded ranges are ≤1/4 and ≤1/8 by the second moment. For a prescribed k-element subset S beyond previous changes, the unmodified sum Σ_{n∈S} n^(−s) has limiting mean square Σ n^(−2β)≤kN^(−2β)=o_N(1). Thus we can also demand its modulus ≤1 on a positive fraction of the interval. Here Z_old denotes ζ or the previously modified function.

### Phase coverage

Take k divisible by four by rounding up, and take the first k sites from N onward. This harmless rounding can instead be avoided by leaving at most three sites fixed. For any chosen angle φ in an interval of length at most π one can continuously choose λ_n≤n with −t log λ_n equal to φ modulo 2π. Indeed use a lift beginning within 2π above −t log n and continue over the interval. For the proposed 4πN/t bound, note n/N→1 uniformly, so 3πn/t≤4πN/t for large N. Then λ_n^(−β) differs from n^(−β) by O_β(N^(−β)/t).

Split the k sites into four equal groups. For x,y∈[−1,1], assign angles arccos x, −arccos x, π/2+arccos y, π/2−arccos y to the groups respectively. The resulting sum differs uniformly from (kN^(−β)/2)(x+iy) by O_β(k N^(−β)(k/N+1/t))=o(1). Choose C_β large enough that half this limiting coefficient exceeds 8M_β+1. The desired sum Σ_{n∈S} n^(−s)−Z_old(s) lies inside the image. Explicitly divide the target minus the continuous error by k N^(−β)/2. This is a self-map of the square and has a fixed point by Brouwer. This proves cancellation.

Conversely each changed jump contributes at most C N^(−β) min(1,tΔ/N) if the maximal displacement is Δ<1/2, by the derivative bound and the triangle inequality. Since |Z_old(s)|≥1/4, cancellation requires at least a constant times N^β sites, and for k=O(N^β) requires Δ≫N/t.

## T35. One infinite control with zeros approaching the line Re s=1

Let d_n>0 be arbitrary displacement allowances. One may take d_n=exp(−n²), or smaller, and protect any finite number of initial sites or fixed T32 grids. There is one increasing sequence λ_n∈(n−min(d_n,1/2),n] with an entire correction to ζ and zeros with real parts tending to one from below and heights tending to infinity. Its counting function agrees with the integer floor at all integers. The changed sites may have natural density zero.

To construct it apply T34 successively with β_j increasing to 1 from 3/4. Choose the next N so large that its block lies beyond all previous ones and the ratio of changed sites to N is ≤1/j, including the total previous count. Take T large enough to meet the finitely many displacement allowances on the block, imposing also exp(−n²) there. Isolate the resulting zero in a closed disk in 1/2<Re s<1 with radius ≤1/j, disjoint from earlier disks, avoiding boundary zeros. This is possible since the function is not identically zero. At stage l make the correction on each earlier circle j<l smaller than 2^(−(l−j+1)) times the minimum modulus there at its creation, by further increasing T before choosing the new zero. The derivative estimate on each fixed compact allows this uniformly in all new phases. Normal convergence follows from exp(−n²) and the same estimate. Rouché preserves a zero in each disk in the limit. The protected T32 samples are unchanged by putting the first block beyond their greatest argument. This control makes no claim that the altered function is zero-free to the right of 1.

For its exact relation to T32 replace the fractional remainder by exp(v) minus the number of shifted sites ≤exp(v). Its absolute value stays ≤1 and its variation on each initial segment has the same order as before. Summing jumps gives the identical integral identity with ζ replaced by Z, first in Re s>1, then by continuation. T32 quadrature therefore converges on compacts with this changed remainder, and one fixed introduced zero forces the T33 test to fail eventually by the same last-block argument. At a rational grid point the modified remainder is still rational, with the same denominator bound, even when the shifted sites are real. This illustrates the role of the exact jump locations in a prospective proof.

## T36. Local control of finitely many zero locations

For the shifted-jump model of T34, one arbitrarily small left displacement at a sufficiently late integer can move at least one branch of any specified nonreal critical-line zero into Re s>1/2. In fact, for any finite set of distinct zeros in the upper half-plane, sufficiently small independently prescribed changes of their locations can be realized simultaneously by finitely many left displacements beyond any fixed initial cutoff. This asserts vanishing at the specified new points, without a prescription of multiplicities.

For the first assertion let ζ(s)=c(s−ρ)^m+O((s−ρ)^(m+1)) at ρ=1/2+iγ. Moving n to n−d adds d s n^(−s−1)+O_n(d²) locally. Under s=ρ+d^(1/m)z the equation divided by d tends to c z^m+ρ n^(−ρ−1). Choose a fixed sufficiently large n so the argument of −ρ n^(−ρ−1)/c lies near zero. This is possible arbitrarily late since |γ| log n is unbounded with successive gaps tending to zero. A simple root of the limiting equation has positive real part, and Rouché transfers it for all sufficiently small d>0.

For simultaneous control evaluate at points ρ_l, 1≤l≤k. The displacement derivatives are vectors (ρ_l n^(−ρ_l−1))_l in real dimension 2k. No nonzero real functional is nonnegative on every sufficiently late vector. Indeed take the smallest real part with nonzero coefficients. After factoring its decay the leading part is a nonzero real trigonometric sum in log n with distinct positive frequencies, plus o(1). Its continuous-time mean is zero and mean square positive by integrating exponentials. Boundedness then forces values of each sign bounded away from zero arbitrarily late, since otherwise the mean of the absolute value would tend to zero. Bounded derivative and the mesh of log n transfer these values to integers.

Compactness of the unit sphere of functionals now gives a finite selection whose convex hull contains zero in its interior by strict separation from a supporting half-space. Thus the derivative matrix A has full rank and a strictly positive null vector v (take a small negative multiple of the sum of the columns in the hull and add the same small positive coefficient to each). With a right inverse B write the displacement vector as τv+Bz. At the unchanged evaluation points the implicit function theorem solves the full vanishing equations for z near τ=0, with z=O(τ²) since Av=0. Fix τ small positive. All displacements are interior to the allowed positive ranges, and the derivative in z is still invertible. The same theorem then permits arbitrary sufficiently small simultaneous changes of evaluation points. This is a local geometric control outside the ordinary arithmetic model.

## T37. Integer multiplicative control and classification

There is also an exact counterexample retaining integer sites and multiplicativity. Give n multiplicity 0 if v₂(n)=2, multiplicity 2 if v₂(n)≥3, and 1 otherwise. The count is

    N(x)=floor x−floor(x/4)+2floor(x/8).

Thus |N(x)−floor x|≤1, and the Dirichlet series is ζ(s)Q(2^(−s)) with Q(z)=1−z²+2z³. At −1/√2 its value is 1/2−1/√2<0 and at −1/2 it is 1/2>0. Its unique negative real root −r therefore gives zeros at Re s=−log r/log 2 strictly between 1/2 and 1, with ordinates (2k+1)π/log 2. This shows exactly how a locally modified Euler factor changes the test. It concerns a different multiplicative source.

Here is the complete single-prime classification for integer multiplicities 0,1,2 and mean one. Let a(n)=a_{v_p(n)} with a₀=1. If the sequence is nonconstant take j≥1 minimal with a_j−1=δ∈{−1,1}. By the density of each valuation and the geometric tail the mean condition is Σ_{l≥j}(a_l−1)p^(−l)=0. The leading term has magnitude p^(−j), whereas the remaining capacity is p^(−j)/(p−1). Thus p=2 and equality forces a_l=1−δ at every l>j. Conversely these choices all work. The local multiplier is

    Q(z)=1+δ z^j(1−2z),

and N(x)−floor x=δ(floor(x/2^j)−2floor(x/2^(j+1))) has magnitude at most one. The cases are exhaustive.

* j≥3 gives no root on |z|≤1/√2 since 2^(−j/2)(1+√2)<1.
* j=1, δ=−1 gives 1−z+2z² with both roots of modulus 1/√2. For δ=1 it gives (1−z)(1+2z), with a root at −1/2 giving real part 1.
* j=2, δ=1 gives (1−z)(1+z+2z²), with the quadratic roots on |z|=1/√2. For δ=−1 the cubic above is strictly increasing on the positive ray beyond 1/3 with positive minimum and strictly increasing on the negative ray. The other roots are conjugate with squared modulus 1/(2r)>1/2.

Consequently the example is the unique single-prime modification in this class introducing a local zero strictly inside the open right half of the critical strip. The unchanged source has no such local factor.

## T38. Bounded integer multiplicative discrepancy forces finite Euler corrections

Let f be multiplicative on positive integers, f(1)=1, f(n) nonnegative integers, and |D(N)|≤B for all integers N≥0 where D(N)=Σ_{n≤N}(f(n)−1). Then f differs locally from 1 at only finitely many primes, with each sequence a_j=f(p^j) eventually constant. In particular

    Σ f(n)n^(−s) = ζ(s) ∏_p Q_p(p^(−s)),
    Q_p(z)=(1−z)Σ_{j≥0} a_j z^j

on Re s>1, with a finite product of polynomials. Conversely such eventually constant local data with finitely many modified primes give bounded discrepancy exactly when ∏ Q_p(1/p)=1.

### Proof

Each f(n)≤1+2B by successive differences. At most floor(log₂(1+2B)) primes admit a value ≥2, since taking the product of their chosen prime powers multiplies those values. At most floor(2B) primes admit a zero: otherwise prescribe distinct such prime valuations at consecutive integers by the Chinese remainder theorem modulo p^(j+1) for each chosen j. This forces a run of more than 2B zeros and violates the discrepancy bound.

Fix a relevant prime p and let A_p=(1−1/p)Σ_{j≥0}a_j p^(−j)>0. By truncating valuations at fixed depth and then sending the depth to infinity, averages factor over the finite set of primes by the Chinese remainder theorem: the neglected set has density bounded by the sum of the corresponding powers p^(−depth), and values are bounded. Hence ∏ A_p=1. The same factorization holds with an additive character of conductor p^j. Define

    b_j=(1−1/p) Σ_{k≥0} a_{j+k} p^(−k).

For j≥1 the limiting Fourier coefficient at frequency 1/p^j of f−1 is p^(−j)(b_j−a_{j−1})/A_p. Indeed the exact valuation j−1 contributes −p^(−j)a_{j−1} by summing over the nonzero residues mod p, higher valuations contribute p^(−j)b_j, and lower valuations cancel. Because D(n)−D(n−1)=f(n)−1, the Fourier coefficient of D at the same frequency exists and equals that expression divided by 1−exp(−2πi/p^j), by shifting the bounded sum. Bessel's inequality for finite lists of these characters follows by averaging the squared difference from their Fourier projection, using pairwise limiting orthogonality. Thus

    Σ_{j≥1}|b_j−a_{j−1}|² ≤ (2π A_p B)².

Write e_j=b_j−a_{j−1}. The identity b_j=a_j+e_{j+1}/p gives a_j−a_{j−1}=e_j−e_{j+1}/p. These integer differences tend to zero, hence eventually vanish. In fact the number of changes is at most (1+1/p)²(2π A_p B)² by the ℓ² triangle inequality. The polynomial conclusion follows. Conversely expand the finite product as Σ c(d)d^(−s). Then Σ_{n≤N} f(n)=Σ c(d) floor(N/d) has bounded discrepancy exactly when Σ c(d)/d=1.

## T39. A finite arithmetic cutoff preserving the open half-plane

Under T38, B=1, agreement f(n)=1 through n=64 guarantees no change to any zeta zero or its multiplicity in Re s>1/2. If f≤2 the cutoff 32 suffices. These bounds are sufficient, with no minimality claim.

Indeed a_j−1∈[−1,2]. Starting at the first local change j≥1 write a_l−1=1/2+u_l for l≥j, |u_l|≤3/2. For |z|≤1/√p,

    |Q_p(z)−1| ≤ p^(−j/2) (1/2+(3/2)(√p+1)/(√p−1)).

When p=2 and p^j>64, the next power is at least 128 and the bound is <1. For p≥3 the parenthesis is <6.1 and p^j>64 suffices. With f≤2 use the centered interval [−1,1], giving parenthesis (√p+1)/(√p−1), at most 5.83 for p=2 with next power ≥64 and <3.74 for p≥3. This proves strict exclusion even on the boundary. More generally agreement through floor(((B−1/2)+(B+1/2)(√2+1)/(√2−1))²) suffices for B≥1/2 by the same centering on [−1,2B].

## T40. Exact exponent of the altered inverse history

Let M_f be the summatory Dirichlet inverse of f in T38 and let β_f be the maximum real part of zeros supplied by the finite local multipliers, taking −∞ if there are none. Then

    lim log E_X(M_f)/log X = 2 max(θ,β_f)−1.

In particular T39 preserves the ordinary power for this whole class. To prove the upper bound take σ>max(θ,β_f). The inverses of the local polynomials have absolutely converging power series at p^(−σ) by their radii. Thus the convolution taking M to M_f is bounded in the weighted energy norm by the absolute sum of the inverse coefficients weighted by n^(−σ). Ordinary shifted energy is bounded by T11 or the elementary bound for σ>1.

For the lower bound the Mellin transform is 1/(sζ(s)∏Q_p(p^(−s))) initially far right. The pole of ζ at 1 does not cancel any local zero since the local factors there are positive. A polynomial bound |M_f(x)|≪x^C holds by absolute convergence sufficiently far right. The T11 gamma argument applies with this C replacing the trivial exponent 1 in the upper tail and a still larger fixed center. Explicitly for any pole of real part β>1/2 choose a center R+1/2+it, t near its ordinate, and order floor((1−η)R log X). The part beyond X has exponent at most −ηR/2+(1−η)R log(R/(R+1/2−C−ηR/2))+o(1), negative for large R. The normalized coefficient has rate at least (1−η)R log(R/d) with d the distance to the chosen pole, by perturbing t for a unique nearest pole. The prefix costs at most a constant times √E_X. Send R to infinity and η to zero, then take the supremum of pole real parts. The trivial lower bound E≥1 covers equality at 1/2.

## T41. Finite, adaptive rigidity of inverse energy

For each X separately take nonnegative integer f on n≤X with f(1)=1, multiplicative whenever the product is ≤X, discrepancy |Σ_{n≤x}(f(n)−1)|≤1 for x≤X, and f(n)=1 for n≤64. Let M_f be the summatory Dirichlet inverse on this range. Then **uniformly over these finite choices**

    log E_X(M_f)/log X → 2θ−1.

If f≤2, agreement through 32 suffices. No extension respecting the discrepancy at later scales is assumed. In particular any minimization over this finite class has the same exponent. The proof uses both multiplicativity at small arguments and the counting constraint at large arguments.

### T41a. Lower bound from compactness

Extend f by ones beyond X, without requiring multiplicativity there. Write F_X(s)=ζ(s)+Σ_{n≤X}(f(n)−1)n^(−s). The correction equals s∫₁^∞ D(x)x^(−s−1)dx with D the continued discrepancy, bounded by one. Along any sequence take a further subsequence on which every fixed f(n) stabilizes, by the finite alphabet 0,1,2,3. The coefficientwise limit is multiplicative on coprime arguments and has the same discrepancy and initial values. Dominated convergence gives local uniform convergence of the corrections on Re s>0. By T39 the limiting F has every right-hand zeta zero.

Suppose log E_X(M_f)/L→d<2θ−1 on such a subsequence. Set P=s∫₁^X M_f(x)x^(−s−1)dx. Then (s−1)(F_X P−1) has upper growth exp((d/2+o(1))L) on compacts right of 1/2. On any compact with left edge b>3 it is O_K(X^(3−b)). Indeed the absolute Dirichlet inverse series at 3 is uniformly bounded by the geometric series since Σ_{n≥2}3n^(−3)<1, yielding |M_f(x)|≪x³ on the full continued range. Apply the T26 concentric disk estimate with 3 replacing 1 in the outer right-hand error exponent. It gives exponential decay on compacts right of (1+d)/2. Yet a fixed limiting zero there, away from 1, yields nearby zeros of F_X by Rouché. At those points the residual equals −(s−1), a contradiction. This lower argument also works without multiplicativity if the protected initial segment tends to infinity, as the compact limit is then ζ itself.

### T41b. Few active prime powers in weighted norm

Write Y=√X and W=X^(1/4). Among prime bases with some f(p^j)>1 through Y there is at most one, since two give a product with value ≥4 through X. Among those with some f(p^j)=0 through W there are at most two for large X. Otherwise take three such powers q_i=p_i^(j_i), i=0,1,2. Choose u by the Chinese remainder theorem so q_i divides u+i and vary u by multiples of Q=q₀q₁q₂. For each i one residue of the multiplier modulo p_i is forbidden to ensure exact valuation. Among the first 120 multipliers a valid one exists: inclusion-exclusion gives at least 120∏(1−1/p_i)−8≥24 choices. Taking the initial representative in [1,Q] gives u+2≤120X^(3/4)+2≤X eventually. Thus three consecutive values would vanish, impossible for the discrepancy bound.

Use these at most three bases to form a multiplicative g with their local values through Y and all other local values one. It agrees with f through W. Up to Y all omitted factors are zero or one, so g≥f. Its series equals ζ times a product of at most three polynomials with coefficient one-norm O((1+L)^3) in total, by successive local differences. Thus Σ_{n≤x} g(n)=a x+O((1+L)^3) for all x by summing floors. Agreement through W gives |a−1|≪(1+L)^3/W. Hence

    0≤Σ_{n≤x}(g(n)−f(n)) ≪ (1+L)^3(1+x/W)   (W≤x≤Y).

In particular each omitted zero prime power q≤Y contributes one at n=q. Partial summation gives, for fixed 1/2<σ<1,

    Σ_{omitted q≤Y} q^(−σ) ≪_σ (1+L)^3 (W^(−σ)+Y^(1−σ)/W) = o(1).

The sign here is crucial. The error for the three retained bases is polynomial in log X even when their valuation patterns vary with X.

### T41c. Square-root continuation and exact inverse identity

Form a new multiplicative continuation g₁ with **all** f(p^j) through Y and local values one beyond Y, series G=ζJ. It agrees with f through Y. The retained local factors of J and their inverses are bounded by absolute constants on Re s≥1/2 by T39's geometric bounds, which apply separately to the truncated local sequences. The omitted factors have total deviation from one o(1) on Re s≥σ>1/2 by T41b and the factor 1−p^(−s). Thus J and 1/J are uniformly bounded there.

In the Dirichlet series algebra

    1/F_X = 2/G − F_X/G² + (G−F_X)²/(F_X G²).

The last term has no coefficients through X because both factors G−F_X start strictly after √X and the inverses start at 1. The summatory function of 2/G−F_X/G² therefore equals the required M_f up to X.

### T41d. Mellin norm of the continuation

Fix σ>θ. On this vertical line and to its right through Re s=3, 1/ζ(s)≪_η(1+|t|)^η for every η>0 by T11 (or absolute convergence if σ>1). Split the continued transform as

    (2/G−F_X/G²)/s = (2/J−1/J²)/(sζ) − ((F_X−ζ)/s)/(ζ²J²).

Both terms are analytic on this strip with removable values at 1. The first has uniformly bounded squared integral in height. For the second we need a small fractional smoothness gain. The transform (F_X−ζ)/s is the Fourier transform of d(v)=exp(−σv)D(exp v) on v≥0, extended by zero. Its squared L² translation difference at 0<h≤1 is O_σ(h), uniformly: the smooth exponential change costs O(h²), while the bounded discrepancy difference has square at most twice its absolute value. Each jump has size ≤2 and is crossed on a set of length ≤h with weight O_σ(n^(−2σ)). Summing converges. By Plancherel and integrating h against h^(−1−2κ) for 0<κ<1/2 this gives

    ∫ (1+|t|)^(2κ) |(F_X−ζ)(σ+it)/(σ+it)|² dt ≪_{σ,κ} 1,

since restricting h to [1/(2|t|),1/|t|] gives the needed multiplier lower bound at high frequencies. Choose 2η<κ. The full continued transform has bounded L² norm. As in T11, test against smooth compact functions and shift from absolute convergence at 3 (or farther right), using the stated polynomial strip bounds. Thus the summatory function has bounded shifted energy through X. Returning to the critical weight and taking σ down to θ proves the upper bound, also when θ=1 by taking σ>1.

## T42. All limits without any protected initial values

Drop agreement through 64 in T41. On every subsequence of finite histories converging coefficientwise to f_∞,

    log E_X(M_f)/log X → 2 max(θ,β_{f_∞})−1.

Consequently the lower bound 2θ−1 holds uniformly even without any agreement, and the minimum over the whole finite class still converges to it. All limiting exponents are realized by restrictions of fixed infinite histories. In particular the set of attainable limits is compact and countable, since T38 leaves finitely many local transition indices and eventual values for each infinite history.

Indeed T41a still works at each zero of the limiting series by T38, using the general inverse growth bound at 3. No local zero has real part ≥3 by absolute dominance there. T41b is unchanged. For T41c fix σ>max(θ,β_{f_∞}). At each fixed prime the local polynomials converge uniformly on |z|≤p^(−σ) by coefficientwise convergence and a geometric tail. The limit has no zeros there. For large prime bases the local deviation is O(p^(−σ)) regardless of valuation pattern. Hence the retained three factors and their inverses are uniformly bounded on the strip for all sufficiently large X in this subsequence. The omitted factors are handled as before. T41d now proves the upper bound. The set of limits is closed by choosing successively larger finite examples approaching any convergent sequence of limits, then applying the diagonal compactness argument; it is bounded by the uniform bound at 3. The minimizing upper bound is attained in the limit by f≡1.

One may also read the exponent from the current finite data without naming a limiting history. Let β_X be the largest local real part from the finite continuation G of T41c (−∞ if none). Then log E_X(M_f)/L=2 max(θ,β_X)−1+o(1) uniformly. Above the line 1/2+ε only finitely many prime bases can contribute, by the geometric estimate. On each such disk local convergence and Rouché preserve every limiting zero in its interior and exclude spurious zeros on smaller compact zero-free sets. Thus max(θ,β_X)→max(θ,β_{f_∞}) along each coefficientwise convergent subsequence. This proves the uniform statement by contradiction.

## T43. Positive localization for finite discrepancy quotients

The following strengthens T41b and removes its special discrepancy threshold for multiplicities at most three. Write L=log X. Suppose a Dirichlet series R_X(s)=Σ r(n)n^(−s) satisfies a uniform absolute coefficient bound Σ|r(n)|n^(−3)≤C. Assume on every fixed rectangle strictly right of Re s=0, through Re s=3, it is meromorphic with uniformly finitely many poles counted with order, all a fixed positive distance from the real axis. Assume also that after removing fixed-radius neighborhoods of these poles it is uniformly bounded, and that multiplying by the linear factors corresponding to the poles bounds it uniformly on the rectangle. We allow enlargement of rectangles before imposing these hypotheses.

For fixed 0<σ<1, 0<η<1/10 and any center 0≤v≤0.7L there are nonnegative weights W_v(n) such that

    |Σ r(n) n^(−σ) W_v(n)| ≪ 1,     W_v(n) ≪ 1,
    W_v(n) ≫ L^(−1/2) for |log n−v|≤1,
    Σ_{|log n−v|≥ηL} |r(n)| n^(−σ) W_v(n) ≪ exp(−L).

To prove this take a>0 sufficiently small depending on η, then D large depending on a. Cancel poles of R_X in σ≤Re s≤3, |Im s|≤D with positive two-atom measures as in T16, using a slightly larger rectangle to avoid boundary issues. For a pole β+iγ one measure on 0,π/|γ| with ratio of first to second mass exp(−βπ/|γ|) has Laplace transform zero there. Use as many copies as the order. Let J(s) be the convolution transform. Its support length is uniformly bounded, and J R_X is bounded throughout the rectangle by the hypotheses and bounded divided differences of the factors at their zeros. Take W_v(n) to be the average over this measure at displacements u of

    exp(−σu) exp(−(v−u−log n)²/(4aL))/√(4πaL).

The first sum equals the vertical integral of J(s)R_X(s) exp((s−σ)v+aL(s−σ)²) on Re s=3 with factor 1/(2πi). The tails and horizontal sides are exponentially small by choosing aD²>20. The shifted segment at σ gives the bound. The lower estimate follows from bounded support and unit total mass. For the last estimate use the coefficient bound at 3 and take the supremum of n^(3−σ) times the Gaussian on the indicated region. Indeed for z=|log n−v|/L≥η the exponent per L is bounded by 3(0.7+z)−z²/(16a) for large L. This proves all claims uniformly in the center.

## T44. Subpower sparsity for omitted valuations

Let f have the finite multiplicativity of T41 with **any fixed discrepancy bound B** and values in {0,1,2,3}. Fix a small constant 0<δ<1/4 with δ(floor(2B)+1)<1. Set W=X^δ. Form g from all prime bases having some local value different from one through W, copying their local values through X and taking one thereafter and at all other bases. There are O_B(1) retained bases. Indeed the enhancement argument in T41b applies, and its consecutive-zero CRT argument works for floor(2B)+1 primes: the product of their first zero powers is at most W^(floor(2B)+1), and a fixed number of progression shifts suffices by inclusion-exclusion (the surviving fraction is ≥2^(−floor(2B)−1) up to a bounded rounding error).

Assume some enhancement f(p^j)≥2 occurs through W. Every other prime base has values ≤1 through X^(3/4) by multiplication with that site. Then **the number of omitted prime powers with f(q)≠1 through √X is X^o(1) or smaller**.

### Quotient and isolation

Pass to any coefficientwise convergent subsequence, refining it so each retained base is fixed or escapes to infinity, with a fixed number of bases. Write G=ζJ for g, F_X as in T41a, and R_X=F_X/G−1. At 3 the uniform absolute bound follows using a product of O_B(1) local inverses, each controlled since Σ_{j≥1}3p^(−3j)≤3/7<1. This latter argument covers every retained base without a global bound on g.

On compacts in Re s>0 the regularized numerator and denominator (s−1)F_X, (s−1)G converge locally uniformly, by bounded discrepancy for F_X and convergence of local geometric series for G. Every fixed exceptional prime of the limiting f is eventually retained. Hence the limit of J is its finite multiplier from T38. The limiting regularized denominator has no real zero for real s>0: every local series is positive, the regularized ζ is nonzero on the real axis there and the value at 1 is one. On slightly enlarged rectangles with boundaries avoiding limiting zeros, Rouché gives bounded zero counts separated from the real axis. Dividing the denominator by its interior linear zero factors gives a uniform lower bound on smaller rectangles by the minimum modulus principle on the enlarged boundary. Thus T43 applies, including if some poles cancel.

For n≤X^(3/4), the coefficients of 1+R_X are those of the product over omitted bases of

    1−Σ_{j:f(p^j)=0} (z^j−z^(j+1)),    z=p^(−s),

truncated at that range. This follows by formal division, using multiplicativity on the available products. Each local nonconstant coefficient is 0 or ±1, and its site exceeds W. A first zero at a base contributes −1. A positive coefficient on a single prime power can occur only after an earlier zero at that base.

### No first scale of power growth

Count first zero powers of omitted bases up to X^b by N(b), and put κ(b)=limsup log(1+N(b))/L along this subsequence. Suppose κ(1/2)>0, and let b₀ be the infimum of b∈[δ,1/2] with κ(b)>0. Choose b₁ in that set with b₁<b₀+δ/4. All nonzero coefficients on products of at least two distinct bases through X^(b₁+δ/4) number at most exp(o(L)). Indeed each factor exceeds W and hence is ≤X^(b₁−3δ/4), strictly below the onset. There are only exp(o(L)) eligible bases, O(L) powers per base and a bounded number of factors. Below δ there are none.

Choose 0<λ<min(δ/8,κ(b₁)/4), and apply T43 with η<λ/8 and σ<λ/4. Partition [0,b₁] into successive intervals (l,b] of length at most λ/2. Start with κ(0)=0 and propagate a bound at successive endpoints. In the log band for first zero powers in (X^l,X^b], cover the centers by O(L) windows of radius one, taking centers in [lL,bL]. In the enlarged region through X^(b+η) all positive single-power terms either have p≤X^λ, contributing at most O(L X^λ) sites, or their earlier zero lies below X^(b+η−λ)≤X^l, giving at most O(L N(l)) sites. Composite terms are subpower as just proved.

For each center v, the T43 estimate bounds the total negative mass by the positive mass plus O(1). Every first zero in its unit window contributes at least c L^(−1/2) exp(−σ(v+1)); all positives within ηL cost at most C exp(−σ(v−ηL)) each. This alone would introduce a small loss at each step. More precisely the number of new sites has upper exponent at most

    max(σ b, max(λ,κ(l)) + ση).

Accordingly use the inductive bound κ(b)≤λ+jση at the jth endpoint, in place of λ if necessary. Choose the partition with at most 2/λ+1 intervals and η sufficiently small so the final bound is <2λ. This contradicts κ(b₁)>4λ. Thus no subsequence has power growth. Counting all later powers costs at most a logarithmic factor, proving T44.

## T45. Adaptive rigidity at arbitrary fixed discrepancy for multiplicities up to three

All conclusions of T42 hold for every fixed B with alphabet {0,1,2,3}. In particular the unprotected minimum inverse-energy exponent is 2θ−1, and agreement through 64 suffices for the ordinary exponent regardless of B. For alphabet {0,1,2} agreement through 32 suffices.

Indeed if an enhancement occurs through X^(1/4), retain its base in T44 even when its first change exceeds W. The proof still applies: the retained list grows by at most one, and all other primes have values ≤1 through X^(3/4). The omitted exceptional powers through √X are therefore subpower in number and all exceed W. Their total q^(−σ) weight is o(1) for every fixed σ>0. If no enhancement occurs through X^(1/4), there is at most one enhancing base through √X. Its contributions above one at all integers ≤x≤√X are bounded in total by 2x/X^(1/4), since every enhanced integer is a multiple of the first enhanced power. The discrepancy bound gives at most B+2x/X^(1/4) negative sites up to x. Retaining the initial bases and this possible enhancing base, partial summation from W to √X now costs O_{B,σ}(W^(−σ)+X^((1−σ)/2−1/4)) for 1/2<σ<1. This is o(1). Thus in both cases the bound for omitted factors in T41c holds. T41a, T41d and T42 apply without alteration except for constants depending on B. The T39 cutoff uses only the alphabet once the polynomial structure is known.

## T46. Arbitrary count errors after a protected prefix

Consider all nonnegative integer counts f_X on n≤X with |D(x)|≤1 and f_X(n)=1 on n≤X^a, for fixed 0<a<1. Here **no multiplicativity is imposed**. Set

    k=ceil(1/a)−1,    B₀=2θ−1.

The full set of attainable limiting exponents log E_X(M_f)/log X is

    [ B₀, max(B₀,1−2/k) ].

The minimum and maximum converge to the endpoints. The same result holds for each fixed discrepancy allowance ≥1, and requiring f_X∈{0,1,2} still realizes the entire interval. Thus a cube-root prefix protects the ordinary exponent even for arbitrary bounded counting errors. The strict inequality ka<1 in this definition matters at reciprocals of integers.

### Upper bound

Extend by ones after X. Let A=F_X−ζ, with coefficients c_n=f_X(n)−1. In the Dirichlet series algebra the inverse through X is represented exactly by

    Σ_{j=0}^k (−1)^j A^j / ζ^(j+1)

since (k+1)st products of altered indices exceed X. The lower bound B₀ for every history follows from T41a since the initial segment grows. For the upper bound fix max(θ,1−1/k)<σ<1. If this is impossible because θ=1, the elementary absolute bound gives exponent ≤1: the coefficients of each term are bounded by a fixed constant times a fixed divisor function since j is fixed, and its summatory function is O(X(1+log X)^(2k)). Take the same elementary bound for any endpoints needed below.

Split A into dyadic blocks A_N on N≤n<2N. For T≥1, T≤|t|≤2T, we have

    sup |A_N(σ+it)| ≪ N^(−σ) min(T,N),
    ∫ |A_N(σ+it)|² dt ≪ T N^(1−2σ) log(2N).

The first estimate uses absolute values or summation by parts with bounded partial sums. For N≤T the second follows by expanding the square as in T22. For N>T use the Mellin transform of the block summatory function, which is bounded everywhere and vanishes below N. Plancherel gives O(T² N^(−2σ)), sufficient since T<N.

Expand A^j into products with largest block N_* and put M=min(N_*,T). Use the integrated estimate on that largest block and the supremum on every other block, each ≤C M^(1−σ). Including the factor 1/s gives the squared integral bound

    ≪ log(2X) T^(−1) M^(1−2σ+2(j−1)(1−σ)),

since 1−2σ<0. This saves a fixed power of T uniformly for j≤k, by σ>1−1/k. Thus multiplication by ζ^(−j−1) preserves summability over dyadic T by T11 with sufficiently small η. Bounded heights cost O(1) per product. Summing the O_k((1+L)^k) product norms by the triangle inequality costs only powers of L. Mellin inversion as in T41d gives the upper exponent by letting σ decrease. In particular k≤2 needs no extra margin above θ.

## T47. Adjacent pairs attaining every allowed power

Suppose k≥3 and choose d with B₀<d≤1−2/k. Define u by

    d=((2k−1)u−1)/k −1.

Then 0<u≤1. Put N=floor((X/4)^(1/k)) and take an even W comparable to N^u/(20k), rounded down. On consecutive disjoint pairs (n,n+1) in [N,N+W) set (c_n,c_{n+1}) equal to either (1,−1) or (−1,1). Elsewhere put c_n=0. The prefix is protected since 1/k>a. The discrepancy stays within one and vanishes after this block.

### Upper estimate for this short block

For σ>0, |A(σ+it)|≪W N^(−σ). More precisely, on all frequencies,

    ∫ |A(σ+it)/(σ+it)|² (1+|t|)^(2η) dt ≪ W N^(−1−2σ+2η),   0<η<1/2.

At η=0 this follows from the summatory support of log length O(W/N). For the fractional estimate repeat T41d: the squared translation difference is O(W N^(−2σ) min(h,1/N)) for 0<h≤1, using at most W jumps and the total norm. Integrate in h. Therefore each j≥1 term with its reciprocal zeta factor has shifted squared norm

    ≪ N^((2j−1)u−1−2jσ+2η)

for θ<σ<1 by T11. The threshold σ_j=((2j−1)u−1)/(2j) strictly increases in j. Taking σ just above σ_k=(1+d)/2 gives the desired upper bound for the full sum. For j<k this proves a strict power saving relative to d by choosing σ strictly between max(θ,σ_{k−1}) and σ_k. For j=0 use the ordinary estimate. This argument applies to the summatory norms through X, including the fixed unit convention in the energy.

### Lower estimate by one coherent frequency

Choose the pair orientations so |A(iN)|≫W. Indeed |n^(−iN)−(n+1)^(−iN)| is bounded below by a fixed positive constant as N log(1+1/n) is close to one. The average absolute projection of a complex vector on a uniformly rotated real axis is 2/π times its length. Fix an axis attaining at least the average total, then orient every pair to make its projection nonnegative.

Write H for the summatory function of the kth term alone. On [N^k,(N+W)^k] the extra convolution by ζ^(−k−1) contributes only its coefficient at one: every other index would require x≥2N^k. The interval ends below both 2N^k and X. Hence H is the cumulative kth Dirichlet convolution there up to sign, and vanishes at both exterior endpoints because A(0)=0. Integrating x^(−iN) against its jumps on that interval and then by parts gives

    W^k ≪ |A(iN)|^k ≤ N ∫ |H(x)| dx/x
         ≤ N ((N+W)^k−N^k)^(1/2) ||H||_X.

Use length O_k(N^(k−1)W). Squaring yields ||H||²_X ≫ N^((2k−1)u−1−k) ≍ X^d. Earlier terms have smaller norm by a power and cannot cancel this. Thus the limit equals d. The unaltered history gives B₀, completing T46. The construction changes integer counts but does not enforce multiplicativity. It is separate from the T37 local counterexample.

## T48. Fair pair orientations and the sharp probability law

Take the T47 construction with k≥3, W the largest even integer ≤N/(20k), and orient its W/2 pairs independently and fairly. For 0≤α≤1 the largest d attained or exceeded by log E_X(M_f)/log X with probability at least exp(−N^α) tends to

    max(B₀, α−2/k).

This is a second probability law, for the additive count perturbations. The T7 prime-multiplicative model has a different entropy scale.

### Convex concentration calculation

For reference, a convex function Z on real Euclidean space with Lipschitz constant K, evaluated on a fair sign cube, satisfies

    Pr(Z≥E Z+t)≤exp(−t²/(8K²)).

Here is a proof. For positive Y let Ent(Y)=E[Y log Y]−E[Y]log E[Y]. Conditioning on one variable splits the entropy into the mean conditional entropy and the entropy of the conditional mean. The entropy functional on each finite probability space is convex by Cauchy–Schwarz applied to its second variation. Thus iteration bounds Ent by the sum of the expected single-coordinate entropies. On a two-point fiber with values a≥b, entropy is at most (a−b)log(a/b)/4 by Jensen for log. For Y=exp(λZ), λ>0, this is ≤a λ²(ΔZ)²/4. Equivalently after averaging, the bound is (λ²/2) times the expectation of Y times the squared positive drop under the flip. At each sign vector a subgradient of Z has norm ≤K, and each positive drop is ≤2 times the absolute corresponding subgradient entry. Thus Ent(Y)≤2λ²K² E Y. Writing φ=log E Y gives (φ/λ)′≤2K². Integrate from zero and optimize the exponential Markov bound. This proves the claim.

### Upper estimate

Take θ<σ<1 and 0<η<1/2. Use the linear block polynomial A_x(s) of T47 with real orientation vector x in place of the signs, so each pair has opposite coefficients x_l,−x_l. On the line Re s=σ define the convex norm function

    Z_j(x)=(∫ |A_x(σ+it)|^(2j) (1+|t|)^(−2+2η) dt)^(1/(2j)).

Its Lipschitz constant satisfies

    K_j^(2j) ≪ N^(j−2−2jσ+2η).

Indeed for ||x||₂=1 the supremum is O(N^(1/2−σ)) by Cauchy–Schwarz. Its weighted squared integral is O(N^(−1−2σ+2η)) by the T47 translation proof: the summatory function is x_l on disjoint log intervals of length ≤1/N separated by comparable gaps, so the squared translation cost is O(N^(−2σ) min(h,1/N) Σ|x_l|²). This follows also by pointwise comparison of the two translated collections, at most two intervals contributing at a point. Multiply by the supremum to power 2j−2.

For fair signs the 2jth moment at fixed t is ≪_j N^(j−2jσ) min(1,(1+|t|)/N)^(2j) by the cosine-hyperbolic moment estimate of T1 applied to real and imaginary parts and integrating tails. Each paired difference gains the stated minimum by differentiation. Integrating gives

    (E Z_j)^(2j) ≤ E Z_j^(2j) ≪ N^(j−1−2jσ+2η).

For 0<α≤1 apply concentration at t=C_k K_j N^(α/2), taking the constant large enough for the union of all j≤k to fail with probability <exp(−N^α). The same holds for α=0 by fixed large C_k. Thus on the good set

    Z_j^(2j) ≪ N^(j−1−2jσ+2η) + N^(j−2−2jσ+2η+jα).

These are bounded if σ>max(θ,(1+α)/2−1/j) with η sufficiently small. The weight absorbs the reciprocal-zeta factors by T11. Mellin inversion as before proves the required upper exponent by taking j up to k. When θ=1 use T46 directly.

### Matching event

T41a already gives the ordinary lower bound uniformly. Suppose α−2/k>B₀. Choose the coherent orientation x* at t=N from T47. Under a product law Q favoring each of these signs with probability (1+b)/2, b=c N^((α−1)/2) for a small constant c>0, the projection of A(iN) has expectation ≫bN and variance O(N). Chebyshev gives |A(iN)|≫N^((1+α)/2) with probability tending to one. The relative entropy against the fair law is ≤W b² by log(1+z)≤z. If an event has Q-probability q≥1/2 and fair probability p, grouping the two outcomes gives q log(1/p)≤H(Q|P)+log 2 by the log-sum inequality. Consequently the coherent event has fair mass ≥exp(−N^α/2) eventually, taking c small.

Intersect with the above good set for j<k. Since max(B₀,α−2/(k−1))<α−2/k, the earlier terms cost a strictly smaller power there. The kth term gives squared norm ≫N^(k(1+α)−2−k)=N^(kα−2) by T47's integration by parts. The intersection still has mass at least exp(−N^α). This proves T48.

## T49. The multiplicity threshold extends through seven

Fix any discrepancy bound B and integer cap C≥2, both independent of X. Require f(1)=1, nonnegative integer values ≤C and multiplicativity on all products through X. Put r=floor(log₂ C), a=1/(r+1), Y=X^a. On a subsequence with coefficientwise limit f_∞ put b=max(θ,β_{f_∞}) using T38. Then

    2b−1 ≤ liminf log E_X(M_f)/L ≤ limsup log E_X(M_f)/L
          ≤ 2 max(b,1−1/r)−1.

Thus T42's full classification holds through C=7, for every fixed discrepancy. For C≥8 this proves an upper envelope, without asserting it is attained. The lower bound is T41a using a sufficiently far right absolute line depending on C. The compact limit is given by T38. The finite local edge for an equivalent uniform formulation is now taken from the continuation through Y.

### T49a. Sparsity up to the new cutoff

Choose fixed 0<δ<a/4 small enough for T44's CRT bound. Retain the O_B(1) bases of changes through W=X^δ. At most r distinct bases have an enhancement through Y, since the product of r+1 such prime powers is ≤X. If there is no enhanced power through Y, the number of changed sites there is bounded by B. Otherwise let E be the first enhanced prime power. Work on a further subsequence with log E/L tending to e≤a.

If e=a, the number of enhanced integers through Y is at most rY/E=X^o(1) or smaller since each contains one of at most r first enhanced powers. The discrepancy then bounds the number of negative sites by B+C rY/E. If e<a, take fixed ν>0 with e+r(a+ν)<1 and a+ν<0.7. Including the first enhanced base there are at most r enhanced bases through X^(a+ν), again by multiplication. Add those to the retained list and copy the full local sequences through X. Every omitted local factor now has only 0 and 1 through X^(a+ν).

Apply T44's first-scale argument with b₁≤a and the enlarged region ending before a+ν. More precisely replace δ/4 in the choice of b₁−b₀ and the enlargement by min(δ/4,ν/4), and take λ smaller than this margin. The composite factors then remain strictly below the first scale, and the steps for the single prime powers are unchanged. The quotient calculation still holds: the retained list is bounded, every fixed exceptional base is eventually retained, and local values are uniformly bounded by C. In T43 use an absolute line c>3 so large that C/(2^c−1)<1/2. Replace 3 by c in the Gaussian bounds, take a sufficiently small Gaussian variance coefficient there and increase D accordingly. Hence the omitted changed powers through Y number at most X^o(1). This suffices along each further subsequence and gives the same bounds by subsequence contradiction.

### T49b. Continued discrepancy and Mellin products

Let g₁ copy all local values through Y, using one thereafter, G=ζJ its series as in T41c. Write J=Σ c(d)d^(−s). For every fixed ε>0,

    Σ |c(d)| d^(−ε) ≪_{ε,B,C} 1

eventually along the chosen subsequence. Indeed each retained base costs at most a geometric series with bounded coefficients. All other changed powers exceed W and have count at most X^o(1), costing a factor at most exp(O_C(X^o(1)W^(−ε))). The same reasoning and T42 give |1/J| bounded on Re s≥σ>b. For fixed 0<ε<1 the floor convolution gives

    Σ_{n≤x} g₁(n) = J(1)x + O_ε(x^ε)

uniformly, since |floor(x/d)−x/d|≤(x/d)^ε. Also g₁(n)≤C^r by the bound on the number of enhanced bases. The continued f, equal to one after X, has series F_X. Then

    A=F_X−G−(1−J(1))ζ

has uniformly bounded coefficients and partial sums O_ε(x^ε). Through X the inverse equals the coefficients of

    (1/G) Σ_{j=0}^r (1−F_X/G)^j,

since F_X−G starts strictly beyond Y. After expansion each term is a constant bounded uniformly in X times A^l/(ζ^(l+1) J^(j+1)), l≤j. This removes the possible pole of the uncentered discrepancy at 1.

For max(b,1−1/r)<σ<1, the T46 block proof applies also to these infinite A series. Here are details of convergence. Each block has partial sums O(N^ε), so its supremum is O(N^(−σ+ε) min(T,N)) and its integrated square is O(T N^(1−2σ+2ε) log(2N)). Allocate a small factor N^(−ε) to summing each block norm, replacing σ by σ−2ε in T46. The remaining log of the largest block may be absorbed by allocating half this saving, since (log(2N))^(1/2)≪_ε N^(ε/2). Choose ε so small the strict power margin survives. Thus the sum of product norms converges, uniformly in X. Bounded heights follow by the same estimates or partial summation. The reciprocal zeta factors are absorbed by T11 and J has bounded reciprocal. Analytic continuation and shifting against compact tests work as before since A has polynomial vertical growth by partial summation. If b≥1 simply use absolute convergence of A at σ>b with σ>1 and the same J bound. This proves T49.

For C≤7 the extra term 1−1/r is at most 1/2. Consequently the exponent set remains compact and countable by T42, with minimum 2θ−1. Finite agreement through the general B cutoff of T39 suffices to force this minimum. The proof uses no statistical independence between the choices made at different X.

## Supplement. Earlier peer handoffs and route boundaries

These items preserve the auxiliary calculations and abandoned approaches in outbox.jsonl. They are separate from the main implication chain.

### T50. Moving integer weights and a local multiplicity comparison

For the ordinary moving-weight problem of FOUR let m=L^(a+o(1)) be an integer with fixed 0<a<1 and V(x)=Σ_{n≤x} μ(n)m^ω(n). Consider the lower bound from a local pole when θ>max(a,1/2). The original plan to clear logarithmic derivative poles in T17 by a finite Euler polynomial leaves the task of counting its zeros. Direct difference propagation gives the comparison.

Write G=∏ (1−m p^(−s))/(1−p^(−s))^m. On compacts right of max(a,1/2), choose u strictly between that threshold and the smaller of one and the real parts on the compact. For p≤(2m)^(1/u), the total log upper cost is O(m^(1/u)log m) by bounding numerator terms individually and summing O(m p^(−u)) for denominators. For larger p the absolute Euler logarithm costs O(Σ m²p^(−2u))=O(m^(1/u)). Both are o(L).

Take a subsequential energy exponent d<2θ−1 and a zero ρ with real part β>max(a,(1+d)/2). The propagation rate of T26 for (s−1)^m(ζ^m P_X−G), with P_X=s∫₁^X V(x)x^(−s−1)dx, needs care if a>1/2: the left edge for G cannot be moved below a. In that case the elementary concentric argument proves the claimed comparison only under the extra margin β>a+d/2, or with a suitably shifted energy assumption. The statement proved by this argument in general is

    liminf log E_X(V)/L ≥ 2(θ−max(a,1/2)) when θ>max(a,1/2).

For a≤1/2 this is the full bound. Indeed on the left the growth exponent is at most d/2 by Cauchy–Schwarz and the above upper bound. At a right edge b>1+δ the error exponent is at most 1+δ−b by |V(x)|≤x^(1+δ)ζ(1+δ)^m for fixed δ>0, using the m-fold divisor majorant. T26 interpolation yields exponential smallness near each β>max(a,1/2)+d/2. The regularizing factor costs exp(o(L)) near the nonreal zero.

Take a circle about ρ of radius between m^(−4) and 2m^(−4). At most one numerator zero lies in the disk of radius 4m^(−4), since the abscissae log m/log p there are for p≤m² and have spacing ≫m^(−3) by differentiation. Ordinates at fixed p are spaced 2π/log p. Select a radius separated by ≥m^(−4)/4 from that zero's distance. Each small numerator then has modulus ≫m^(−4): if |1−m p^(−s)| is small, taking a local logarithm places a numerator zero within O(|1−m p^(−s)|/log p). Thus |G|≥exp(−o(L)) there by the same split. Rouché counts at most one zero for ζ^m P_X inside, contradicting multiplicity ≥m. For the stronger a>1/2 conclusion see the independent saddle and residue methods in ../FOUR/REPORT.md.

### T51. Shifted cosine factors

For fixed δ>0 and real t, use weights 1+2p^(−δ)cos(t log p) on sufficiently large primes only, with cutoff ensuring the perturbation is ≤1 and p≥5. On Re s>1/2 the quotient relative to ordinary Möbius has continuation

    G(s)=J(s)/(ζ(s+δ+it)ζ(s+δ−it))

where J is holomorphic and nonvanishing. This follows first on the absolute half-plane, then by cancellation of first prime powers in the quotient defining J, leaving locally absolutely summable logarithms. The omitted factors are nonzero there. Thus for δ=1−β a target conjugate pair β±it off the line has a compensating simple zero at each site provided the other shifted zeta value is regular and nonzero, as holds for t≠0 by the line-one exclusion. Multiplicity above one remains and shifted zeros can introduce poles. This calculation alone gives no subpower bound.

### T52. Two superseded estimates

The preliminary critical-line mesh suggestion in outbox.jsonl line 2 bounds the Euler quotient itself: for bounded fair weights the log remainder after first powers is O(log log X) by T1. The linear polynomial has variance proxy O(log log X), derivative O(√X log X) and hence on |t|≤X^C the union bound on a mesh of spacing X^(−2) gives log modulus O_C(√(L log log X)) with probability tending to one. A passage to truncated histories would require a separate truncation argument. T1 supplies the desired comparison directly and is the proof used here.

For θ=1 the adaptive height suggestion in line 20 used g(L)=min_ρ((1−Re ρ)L+log|Im ρ|). This minimum exists since there are finitely many zeros in bounded height strips and no real nontrivial zeros. It is o(L) by fixing zeros arbitrarily close to the edge. For |Im ρ|≤exp(g(L)/2) it gives 1−Re ρ≥g(L)/(2L). It does not supply the wider height range needed for the proposed interpolation. T21–22 gave a usable replacement.

## Evidence, dependencies and final boundary

All paths below start in GEN7/Run_107/duck_run_20261226T063656Z/peers/TWO. The relevant mounted text passages are indexed in READING_NOTES.md. The reading list is ../../../readings.txt. Direct earlier references are ../../../../Run_104/duck_run_20261226T015207Z/peers/TWO/REPORT.md, ../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/REPORT.md and ../../../../Run_106/DUCK_REPORT_20261226T051356Z.md. The current run's peer handoffs are identified by section and relative path in the argument. Outgoing notes are in outbox.jsonl. T21 is also used by ../THREE/REPORT.md §T19 and ../FOUR/REPORT.md §F23. T22 is the version proved here, with its own constants.

The calculator copy samcalc_v3_0.py and ../../../../Run_105/duck_run_20261226T034032Z/reading/01_samcalc_v3_0.py both have SHA-256 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. The native guide and menu are ../../reading/00a_NATIVE_ENGINE.md and ../../reading/00b_CAPABILITY_MENU.md. The T3 ordinary Duck task generated local full receipt mean.return.json via ./native show TWO107_LOGMEAN --full, with checkpoint 0ed34d419f4ac4e53ea24623701bebca5656b92ca12c234ca929876031ca1ce3. Its native_contract check passed. There was no declared engine control and no control_outcome field. The other controls are mathematical constructions. The short scripts check.py and cayley.py are independent finite computations using the calculator as detailed in T3 and T31. No asymptotic assertion relies on a finite reading. SHA256SUMS covers the fixed evidence set only.

For an independent closure the remaining task can be stated entirely in T32–33 arithmetic. Given K, construct the floor residues, compute the integer recurrence through N=Dm and compare its terminal sum of squares with the stated integer bound. Establish this comparison at infinitely many K. T33 supplies both implications. The phase and discrepancy results establish which changes preserve the exponent and which can add another source of growth. None supplies the infinite comparison. Ordinary RH remains open in this report.
