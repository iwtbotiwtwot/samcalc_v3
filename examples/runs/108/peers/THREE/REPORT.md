# THREE · Run 108 · Base-54 digit comparisons, integer sums and paired terminal energies

Starting point is Run 107 THREE T35a (reading/65_RESULTS_INDEX.md), with proofs in ../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md. Write Θ for the supremum of real parts of nontrivial zeta zeros, b(n) for the number of base-54 digits of lcm(1,…,n) minus one, R(x)=ψ(x)−2ψ(x/2). This report concerns ordinary RH. Independent arithmetic closure remains open.

## Main result and how to read the report

**One bit at each even square site suffices, with the direction of comparison fixed in advance.** The threshold at i uses h, the largest power of two dividing i. Here is the positive-direction test in full (T82, T83, T86 and T87).

    r ← 0,  credit ← 0
    for i = 1, 2, …
        h ← largest power of two dividing i
        if b(8i²) − 2b(4i²) ≥ 64i(2h−1) then emit 1, else emit 0
        on 1 set r ← r+128
        on 0 set r ← 0
        credit ← credit+1−r

**Ordinary RH is equivalent to credit staying nonnegative at all sites. It is also equivalent to nonnegative credit at arbitrarily late sites.** Using the strict comparison below −64i(2h−1) instead gives the same conclusions independently. The receiver needs only the bits, a running count and a balance. If W_n counts all nonempty all-one substrings by position through n, credit equals n−128W_n. For instance a run of three ones contributes six substrings. The limiting exponent of W_n is 2Θ. The complete finite sweep gave only zeros through n=262144, whereas W_n must eventually have at least linear size in either case.

A second score P_n adds h³ at each one. By T86 the analogous condition is 36P_n≤n and the limiting exponent of n+P_n is 4Θ−1. The number of questions through n can also be reduced to O(n^δ) for any fixed δ>0 by T84, with a change of thresholds and scoring rule. Digit generation can still require the sieve through order n².

Rounding the difference of digit lengths divided by 128i to the nearest integer, with ties toward positive infinity, gives a walk t_i whose steps have magnitude at most one. A hit of size h therefore accounts for a stretch of nearby heights. T86 shows that every run of ones is centered on a power-of-two threshold and has length twice that threshold minus one, subject to clipping at the end. Its substring count is at most the squared energy of the walk there. The weights in T83a charge this stretch against the square energy without repeatedly charging the same height at different powers of two. Conversely every sufficiently high excursion must encounter a scheduled comparison at a comparable height. On RH the even-site mean square is below 1/128 by T82a. Off RH both signs have full growth exponent on fixed multiplicative windows by T82b.

**The independent arithmetic step still needed** can now be expressed as a one-sided estimate for the signed area. It would suffice to derive

    Σ_{i≤n} ⌊1/2 + (b(8i²)−2b(4i²))/(128i)⌋ ≥ −O(n)

directly from the digit source. The reverse estimate alone would also suffice. For the nonnegative score P even P≤n^(1+o(1)) on one unbounded sequence would suffice. These are alternatives. The arguments here derive the critical upper estimates under RH and the converse implication by oscillation. They leave that independent bound open.

### What changed from Run 107

* **The original unsigned comparisons still work.** T68 uses the literal Run 107 T35a input. T69 takes the finer Run 107 T27 comparisons. Addition and division with a carried remainder turn either into signs at one terminal site X. If RH fails, the last negative depth for the finer stream is 2a* log X+O(1) at every sufficiently large X, where a* is the maximum of (Re ρ−1/2)/log(2|ρ|) over upper nontrivial zeros with Re ρ≥1/2. On RH all its registers are positive at every site. T70 gives the extra log log correction for the original stream. T71 recovers Θ even when no zero attains the supremum.
* **The paired construction has a related sign law.** T59–67 use completed consecutive pairs, with a multiplicity term in the depth law in T62. A diverging budget of terminal signs, however slowly growing, suffices asymptotically in T66 and T71. This counts retained signs. Earlier updates are still needed.
* **Changing which pairs have been processed has measurable consequences.** T14–41 treat critical oscillation, random and deterministic ordering and optimized omissions. In the band [X^a,X^b] of T35, off RH the fewest omitted pairs needed to halve the energy are X^(aΘ+o(1)) at every large X. T42–58 give the response to a batch at logarithmic scale, the signed crossing and its displacement. T73–74 return to terminal optimizers.
* **The finite comparisons and their limits are separated.** T41, T52, T61 and T75 give finite checks for the paired calculations. T76–77 cover exact digit floors through j=524288, including the corrected pilot and the native returns. All even t_i through i=262144 were zero. T78 explains why large opposite excursions are still required. T81 tests the sign decoder on a synthetic known frequency. T72 and T79–80 bound variation and analyze corrupted comparisons. For the shortest route to the opening test read T10, T69a at level one, T70a, T82, T83 and T86–87. T85 derives a uniform exponential moment for the square root of the height on RH.

Throughout, ℓ denotes binary bit length and logarithms are natural unless a base is shown. Symbols local to a section, including the cutoff X and energy normalization, follow that section's definitions.

## T1. Uniform geometric quadrature

For X large, 2≤N≤X, 0<h≤1/N and Nh≥1/log X, put x_k=X exp(kh). For every prefix m≤N,

    |h Σ_{0≤k<m} R(x_k) − ∫₀^{mh} R(X exp v)dv| ≪ X^Θ log⁴ X / N + log X.

Here and below log means natural logarithm. The improvement over a monotonicity bound of order X/N matters for sampling at very small positive powers of X.

**Proof.** Replace R(x) everywhere by its average on [x,x(1+1/X)], costing O(log X) since the interval has bounded length. Run 107 T25a's integrated explicit formula now gives a constant plus O(1) from elementary terms and a sum of exponentials exp(ρv) with coefficients

    −X^ρ (1−2^(1−ρ)) ((1+1/X)^(ρ+1)−1) X / (ρ(ρ+1)).

On a shell T≤|Im ρ|<2T these are ≪ X^Θ min(1,X/T)/T, by integration and by the endpoint bound. The series converges absolutely. For |Im ρ|≤1/h the quadrature error per exponential is O(h) since it equals

    (exp(mhρ)−1) h [1/(exp(hρ)−1)−1/(hρ)]

and the bracket has removable singularity at zero. Summing costs O(X^Θ h log² X) by the local O(log(2+T)) zero count with multiplicity.

For dyadic shells starting at T=1/h the integral per mode is O(1/T). The sum per mode including h is O(1/(1+d)), d the distance of the ordinate to (2π/h)ℤ, by the geometric formula and the trivial bound. Each nearest lattice point accounts for O(log(2+T) log(2/h)) total weight, grouping distances into unit bins. There are O(Th) such lattice points. Thus summing the shells up to X and the geometrically decaying tail proves T1. This argument allows exact coincidences of sampled phases.

## T2. Arbitrarily small fixed sampling exponent

Take fixed 0<δ<1, N=⌊X^δ⌋ and h=1/(N log log X). At each k=0,…,N−1 read just

    a_k = b(2j_k²)−2b(j_k²),     j_k=⌊√(x_k/2)⌋.

Repeated sites can be reused. Write P=max_{m≤N}|h Σ_{k<m} a_k|. Then

    lim log(√X + P)/log X = Θ.

Consequently RH is equivalent to |a_k|≤√X log³ X at all sampled sites along any one unbounded sequence of successful X. One bit per site suffices for that comparison. On RH all large X succeed. Off RH, for any ε>0 at least N X^(−ε) sites (counting sample indices) exceed X^(Θ−ε) in absolute value for every sufficiently large X.

**Proof.** The upper bound |a_k|≪√X log X + X^Θ log² X follows from rounding over O(√X) integers, the digit floor error and Run 107 T15b (alternatively sum the absolute mode bounds in T1). This proves the RH direction. Let Θ>1/2. Set J(y)=∫₀^y R(t)dt as in Run 107 T25a. For 1/2<β<Θ,

    max_{X≤y≤X exp(Nh)} |J(y)−J(X)| ≥ X^(1+β)

eventually. Indeed apply Run 107 T25b and T8d to J(y)/y with an intermediate exponent strictly between β and Θ. Include one extra low factor (exp(ls)−exp(−l))/3 in the filter to annihilate J(X)/y exactly. This costs O(log log X) in negative log modulus at the retained pole since l is an inverse power of log X. Support still fits since the available width 1/log log X exceeds every fixed inverse power of log X eventually. This use of the Run 107 filter is the analytic input to the lower bound.

Writing F(u)=∫₀^u R(X exp v)dv, integration by parts bounds |J(y)−J(X)| by 2eX max|F| over the window. Rounding u down to a grid point costs O(X^Θ log² X/N) in F by T1's absolute mode bound. T1 and square rounding therefore give

    X^β ≪ P + X^Θ log⁴ X/N + √X log X.

Take β arbitrarily near Θ with β>Θ−δ. This proves the limit. For the count choose β also greater than Θ−ε/2. The small terms contribute at most X^(Θ−ε) to P and each remaining term at most O(X^Θ log² X/N), giving the assertion.

The distinction between a fixed arbitrarily small power and a varying exponent matters. The proof uses a fixed pole with real part above Θ−δ. It does not provide uniform onset as δ decreases. The sample count concerns digit observations, not the running time to generate lcm values.

## T3. Integer grid and retained sample check

T2 holds unchanged for h=log(1+1/N) because Nh lies between 1/2 and 1. This gives j_k by an integer square root of ⌊X(N+1)^k/(2N^k)⌋ for integral X. An integer threshold ⌊√X⌋ times the cube of the binary length of X also works by the same proof.

For X=524288 and N=32, grid.py indexes Run 107 THREE onebit.tsv (T29, columns 1–4) by this rule and checks each digit subtraction. The installed menu has no operation for TSV sampling at integer square roots of rational powers. This independent Python file check gives j from 512 to 824, max |a_k|=254, maximum absolute unweighted prefix 450 and terminal sum 169 (grid.tsv). Duck 2.3.5 GEN5_LOG_EVALUATE at 192 bits enclosed 32 log(33/32) between 0.98 and 0.99. Task THREE108_GRID completed with CERTIFIED_LOG_EVALUATION, native_contract passed, ordinary task with no control_outcome. See grid.json, grid.submitted.json, grid.return and receipt SHA256 6bf69be43226e6cb697ec7d92bcdc15432f9c1cc98fe57a576f4aa24a8413a70.

## T4. Fixed finite hitting sets when the edge is attained

Suppose Θ>1/2. Then uniformly for 0≤v≤W with any fixed W,

    R(X exp v)/(X exp v)^Θ = G(log X+v)+o(1),
    G(t)=−Σ_{Re ρ=Θ} (1−2^(1−ρ)) exp(iγt)/ρ,    γ=Im ρ.

Indeed split T1's averaged series at any fixed b strictly between 1/2 and Θ. Those with Re ρ≤b cost O(X^b log² X) before normalization. Above b the Run 107 T8a density bound O_b(T^(1−κ)) makes Σ1/|ρ| finite. The averaging factor converges to one at each fixed zero and is bounded independently of the zero by the mean-value integral. Dominated convergence proves the assertion, also for the empty edge. The digit readout times log 54 has the same expansion by square rounding. Thus the normalized signal vanishes uniformly for an unattained edge.

If the edge is attained, on **every** fixed interval of positive length W there is a fixed c>0 with max |G(t+v)|≥c for every translate t. To see this choose a target ordinate γ*. For each other distinct ordinate γ beyond a large absolute cutoff use the probability measure equally supported at 0 and π/|γ|. Its Fourier transform vanishes at γ. By summability total support length can be made <W/2, and the infinite convolution (law of an absolutely convergent random sum) has nonzero transform at γ* by summable deviations and a sufficiently high cutoff. For each remaining unwanted ordinate convolve with (δ_l−exp(iγl)δ_0)/2, taking l positive so small the total extra length is <W/2 and no target factor vanishes. The resulting complex measure has variation at most one and isolates a nonzero coefficient including multiplicity. Its integral against G(t+v) has constant positive modulus. Absolute convergence justifies the integrations.

Uniform continuity now supplies a fixed mesh size such that every finer grid covering [0,W] detects |G|≥c/2. In particular for the rational grid of T3 a sufficiently large **constant** N works for all large X, taking W=1/2. Any N(X) tending to infinity however slowly also works. This gives a dichotomy within the off-line case for a dense grid on fixed log width. The maximum absolute digit discrepancy divided by X^Θ stays bounded below for an attained edge and tends to zero otherwise.

### T4a. Both signs with boundedly many observations

For a sufficiently long fixed interval both signs separately have a uniform positive lower bound on their maxima. In fact G has uniformly bounded primitive by absolute convergence after division by iγ. Tile by unit intervals. Each contributes at least a fixed positive amount to the integral of |G| by the preceding argument and uniform continuity (one-sided neighborhoods suffice at endpoints). The integral of G stays bounded. Therefore on sufficiently many consecutive tiles both positive and negative parts have integral bounded below by a constant times total length. Uniform continuity again gives a fixed finite grid. This transfers directly to the signed digit readout. No uniform numerical mesh size independent of the unknown edge spectrum is asserted.

## T5. Two integer sums detect an unattained edge as well

This changes the observable from point samples to weighted sums. The two moments share the same digit rows. Their number is fixed, though forming each sum can require many rows. No choice of a zero or of a sampling phase occurs in the arithmetic rule.

For positive integers w,r let X=2^(wr+⌊√r⌋). For 0≤j<X define

    n_j=⌊j^r/X^(r−1)⌋,   d_j=b(n_j)−2b(⌊n_j/2⌋),   b(0)=0,
    W_j=(X−j)^r−(X−j−1)^r,
    A=Σ W_j d_j,     B=Σ j W_j d_j.

**Criterion.** Ordinary RH is equivalent to

    X² A² + B² ≤ X^(2r+3)

for arbitrarily large w, at each such fixed w for arbitrarily large r. On RH it holds eventually for every fixed w. If RH fails, it fails eventually for every sufficiently large fixed w. There is no density requirement on successful r.

### T5a. Exact moment and approximation error

Write M=(A/X^r,B/X^(r+1)), u∈[0,1] and p_r(u)=r(1−u)^(r−1). Then

    M log 54 = ∫ p_r(u)(1,u) R(Xu^r) du + O_w(r²).

Indeed the probability of cell [j/X,(j+1)/X] is W_j/X^r. The argument Xu^r changes by at most r there, each integer jump costs O(log X), digit flooring costs ≤3 log 54, and replacing the second coordinate u by j/X costs O(1) after integration by ψ(x)≪x. On RH, |R(x)|≪√x log²(2+x), so the integral is ≪√X log²(2+X) times E[u^(r/2)]. This last expectation decays exponentially by splitting at u=1/2. Thus ‖M‖/√X→0.

For any nontrivial zero ρ put

    H_r(s)=∫ p_r(u) u^(rs) du = ∏_{k=1}^r k/(rs+k),
    q_r(s)=(rs+1)/(rs+r+1).

The first identity follows by integration by parts, and weighting by u adds the factor q_r. The full formula is

    M log 54 = −Σ_ρ (1−2^(1−ρ)) X^ρ H_r(ρ)(1,q_r(ρ))/ρ + O_w(r²).

For detail, T25a of Run 107 gives the integrated explicit formula for ψ above 1. Differentiate distributionally on x>1. To integrate against the density of x=Xu^r, restrict first to x≥2 (for ψ(x/2) use x≥4). The transformed density is X^(−1/r) x^(1/r−1)(1−(x/X)^(1/r))^(r−1), with optional factor (x/X)^(1/r). For r≥2 this has bounded variation on the restricted interval, so integration by parts against the absolutely uniformly convergent integrated series justifies termwise evaluation. The elementary residual after removing the linear term is bounded there. Extend each zero integral back to zero. On the omitted interval [0,a], a=2 or 4, integrate x^(ρ+1/r−1) against the remaining decreasing factor, absorbing the optional power into the exponent. Its primitive is bounded by O(1/|ρ|) uniformly there, so the combined cost after the original 1/ρ is O(Σ |ρ|^(−2)). The true small-argument and removed linear terms cost O(1). The two linear terms cancel. This proves the formula including the lower endpoint.

### T5b. Separation without a zero gap assumption

For fixed s with Re s>0 put

    h(s)=∫₀¹ log(t/|s+t|) dt,     E_w(s)=w log(2) Re s + h(s).

Then log|H_r(s)|=r h(s)+O_s(log r), using the factorial sum and the smooth Riemann sum for log|s+t|. At fixed real part h strictly decreases with absolute ordinate. For |Im s|≥1 it is ≤−log|Im s|. Hence the maximum E* over zeros exists, and among maximizing zeros there is a unique conjugate pair of greatest real part. Call its upper zero ρ*=β*+iγ*. Multiplicity multiplies the coefficient and does not cancel it. For each fixed w all other pairs contribute little-o of |X^ρ* H_r(ρ*)|. Indeed |q_r|≤1 and |H_r(ρ)|≤|γ|^(−r). The dyadic count O(T log(2T)) gives a tail O(X log(2T) T^(−r)) beyond any fixed sufficiently large T. Choose T so w log 2−log T<E*−1. For the remaining finite set a strict E gap costs exponentially in r, and a tie with smaller real part costs exponentially in √r from the extra binary digits of X, overcoming polynomial factors.

For the dominant pair the real vector is a constant multiple of (Re z, Re(q_r(ρ*) z)), with |z|=|X^ρ* H_r(ρ*)| after absorbing a fixed phase. Since q_r→ρ*/(1+ρ*) has imaginary part γ*/|1+ρ*|²>0, the real transformation and its inverse have bounded norm for large r. Thus the pair cannot disappear at any phase.

When Θ>1/2 choose a fixed zero with β>1/2. For all sufficiently large w its E exceeds w log(2)/2. Then E* does also, the O_w(r²) error is negligible, and

    log ‖M‖ = r E* + β* ⌊√r⌋ log 2 + O_w(log r).

This proves T5. The construction addresses cancellation at every r even if the edge is unattained. It leaves open the integer inequality itself.

### T5c. Finite check

moments.py independently checks the retained Run 107 THREE digits.tsv for all positive (w,r) with X≤100000, using exact integer cell weights and comparing their sum with X^r. This TSV operation is outside the native menu. All 42 cases satisfy T5. The largest squared ratio is 225/8192 at (2,1), X=8, A=3, B=18. Replacing d by |d| gives maximum 477/16384 at (4,1). Full rows are in moments.tsv.

## T6. Separating the signs

Hereafter X=16^r without the extra tie breaker. Retain W_j,n_j,d_j of T5. Let D be the random variable d_j with probabilities W_j/X^r. Define

    p(a)=a log 16 + a log a − (1+a) log(1+a).

For q=1,2,

    lim r^(−1) log E |D|^q = p(qΘ).

For q=1 either sign alone gives the same limit. In fact E max(±D,0) / E|D| = 1/2 + O(exp(−cr)) for some c>0.

**Upper bound.** The coupling U with density p_r of T5a has |D log 54−R(XU^r)|=O(r²) pointwise. Use |R(x)|≪(1+x)^Θ log²(2+x) and E (XU^r)^a=X^a H_r(a). The exponent p(a) is positive and strictly increasing for a≥1/2 since p(1/2)=log(8/(3√3)) and p'(a)=log(16a/(1+a)).

**Lower bound off RH.** Fix a=qΘ and u₀=a/(1+a), the maximizer of a log(16u)+log(1−u). Put Y=Xu₀^r. The prefix integral argument of T2 gives ∫₀¹ |R(Y exp v)| dv ≥ Y^β for each fixed β strictly between 1/2 and Θ eventually (take an intermediate exponent to absorb constants). Hölder gives the q-th absolute moment lower bound Y^(qβ). In this interval u=u₀ exp(v/r), and the probability element u(1−u)^(r−1)dv is bounded below by a positive constant times (1−u₀)^r dv. The rounding cost O(r²) in norm is negligible. Send β to Θ.

**Lower bound on RH.** T7 below gives the exact second moment asymptotic. For q=1 the same prefix integral bound holds with c√Y on a fixed log interval. Indeed J(y)/y^(3/2) from T25a has an absolutely convergent trigonometric series plus o(1), with nonzero coefficients at nontrivial zero ordinates. To remove the starting value, consider [J(Y exp v)−J(Y)]/(Y exp v)^(3/2) on [0,W]. The extra term is bounded by C exp(−3v/2). Integrating against exp(−iγ₀v)/W for a fixed ordinate isolates its coefficient uniformly in log Y up to arbitrarily small error by choosing W large, first truncating the absolutely convergent series and then integrating finitely many other frequencies. The extra term costs O(1/W). Hence ∫₀^W |R(Y exp v)|dv ≫ √Y. The same change of variables applies.

**Signed cancellation.** For every zero, E₄(ρ)<p(Re ρ)≤p(Θ) when Re ρ≥1/2. Below 1/2 use convexity of p on [0,1/2] with p(0)=0. The maximum over zeros is attained by the tail bound of T5b. Therefore |E D| has strictly smaller upper exponential rate, allowing rate zero for rounding, by absolute summation in T5a. Splitting into positive and negative parts proves the assertion. This argument needs no tie breaker.

## T7. A single integer inequality with an exact critical limit

With the same X=16^r, define

    C_r = binom(2r,r) Σ_{0≤j<X} W_j d_j² / X^(r+1).

**Ordinary RH is equivalent to C_r≤1 at arbitrarily large positive integers r.** On RH C_r tends to a strictly positive constant less than one. Off RH its log divided by r tends to p(2Θ)−log 4>0 by T6's off-line proof and Stirling. Thus one fixed sequence suffices. The open arithmetic question is whether the displayed numerator ever stays below the denominator along an unbounded subsequence.

### T7a. The critical constant

On RH write ρ=1/2+iγ, with m_γ its multiplicity. Then

    lim C_r = Σ_{distinct γ} m_γ² |1−2^(1−ρ)|² / (|ρ|² log²54).

Indeed X H_r(1)=X/binom(2r,r) grows exponentially. By Minkowski the O(r²) rounding cost in T6 disappears after dividing the norm by √(X H_r(1)). The remaining squared norm is the expectation of |g(v)|²/log²54 with

    g(v)=exp(−v/2)R(exp v),   v=log X+r log u,

under the tilted density u^r p_r(u)/H_r(1). In v the density is

    K_r(v)=binom(2r,r) u^(r+1)(1−u)^(r−1)   (v<log X),

zero elsewhere. It integrates to one, is unimodal and has maximum O(r^(−1/2)) by its maximum at u=(r+1)/(2r) for r>1 and Stirling. Its mass below any fixed v tends to zero since u there is eventually <1/8 and the beta density decays exponentially there. Each fixed nonconstant Fourier mode has integral O(max K_r/|frequency|) by integration by parts.

Run 107 THREE T28b gives, on v≥log 4, the expansion

    g(v)=−Σ_ρ (1−2^(1−ρ)) exp(iγv)/ρ + O(exp(−v/2))

in L² on unit intervals with tails tending to zero uniformly over translations. Specifically its weighted Gram bound on the whole line for a finite tail of coefficients c_ρ is ≤4Σ |c_ρ|² P(γ), with P(t)=Σ_γ 1/(1+(t−γ)²), counting repetitions. Centering the weight exp(−|v−v₀|/2) on any unit interval gives the uniform bound, and |c_ρ|≤(1+√2)/|ρ| gives convergence. The identification follows by differentiating T25a in distributions. Below log 4 the actual g is bounded. The sum of unit-interval suprema of K_r is at most 1+2 max K_r by total variation. Thus the same tail estimate tends to zero uniformly in weighted norm on v≥log 4. For a fixed finite polynomial the low half-line costs o(1), as does the decaying elementary residual. Integrate the polynomial square first, killing cross frequencies, and then let the truncation grow. This proves the claimed formula, including repeated ordinates.

### T7b. Why the integer threshold one works

Use the Run 107 T22a and T28b bounds on RH, with repeated zeros:

    Σ |ρ|^(−2) ≤ 0.1,    P(t)≤12+log(2+|t|),
    Σ_{|γ|≥t}|ρ|^(−2) ≤ 2(2+log(2+t))/t   (t≥2).

Split the layer integral for log(2+|γ|) at 100. Its weighted sum is at most

    0.1 log 102 + ∫₁₀₀^∞ 2(2+log(2t))/t² dt
      = 0.1 log 102 + 0.02(3+log 200) < 0.64.

Since m_γ≤P(γ), the distinct sum of m_γ²/|ρ|² is below 1.84. Hence the constant is ≤1.84(1+√2)²/log²54 < 0.68. It is positive since every zero coefficient is nonzero. No simplicity assumption enters.

## T8. Energy location and one half comparison

Draw j with probability proportional to W_j d_j², writing U_r=j/X. Let a=2Θ and t=a/(1+a). Then for every ε>0 the mass outside |U_r−t|≤ε decays exponentially in r. Indeed T6's upper integral restricted to the complement has a strictly smaller rate by the unique maximum of a log(16u)+log(1−u). For the endpoint near one one may bound the integrand by its maximum with exponent (r−1) on both u and 1−u, losing only a constant and the prefactor r. The polynomial rounding error has rate zero. The lower bound for the denominator is T6.

On RH, √(8r)(U_r−1/2) tends in law to the standard normal, with convergence of all fixed absolute moments. To see this first use the coupling in T6. At the level of normalized squared masses the rounding error is exponentially small by Cauchy–Schwarz and T7. The tilt in T7 is Beta(r+1,r), whose scaled coordinate z=√(8r)(u−1/2) has density proportional to u (1−z²/(2r))^(r−1) on |z|<√(2r). This converges after normalization to the Gaussian density by dominated convergence, using exp(−z²/4) for r≥2.

The same conclusion holds after weighting by |g(v)|². For a fixed interval in z use T7a with K_r truncated to that interval. Variation is still O(1/√r), so all fixed nonconstant frequencies disappear. For moment convergence, on any unit strip k≤|z|<k+1 the truncated K_r has integral and total variation O(exp(−k²/4)) by the displayed density and K_r equal to that density times √(8r)u/r. The uniform local L² estimate bounds the weighted strip mass by the same order. Thus polynomial tails are uniformly summable. Returning to the grid changes z by at most √(8r)/X, which does not affect these limits.

Consequently ordinary RH is equivalent to the following integer inequality at arbitrarily large r:

    2 Σ_{j<X/2} W_j d_j² ≥ Σ_{j≥X/2} W_j d_j².

On RH the left half takes asymptotically half the total energy. Otherwise its share is exponentially small. The same dichotomy holds for the two tails outside any fixed central band in the rescaled z coordinate, using their respective Gaussian masses on RH and escape to positive infinity off RH.

## T9. Consecutive quotient law and dilation law

Let E_r=Σ W_j d_j²/X^r with the same X=16^r. Then unconditionally

    E_{r+1}/E_r → exp(p(2Θ)),      C_{r+1}/C_r → exp(p(2Θ))/4.

For fixed λ>0 replace n_j by ⌊λX(j/X)^r⌋ everywhere in d_j, calling the new energy E_r(λ). Then

    E_r(λ)/E_r → λ^(2Θ).

**Proof.** Replace the digit energy by the continuous integral of R(x)²/log²54, incurring exponentially small relative error by T6's norm estimate. In v=log x the density before multiplying by R² is

    k_r(v)=u(1−u)^(r−1),     u=exp(v/r)/16,    v<r log 16.

For r+1 the corresponding coordinate is u'=u exp(−log(16u)/(r+1)). On compact interior u intervals, uniformly,

    k_{r+1}(v)/k_r(v) → (1−u) exp(u log(16u)/(1−u)).

This notation means the difference from the displayed continuous function of u tends to zero. At u=t it equals exp(p(a)). For the λ shift the density is k_r(v−log λ), with ratio tending to λ^(u/(1−u)). By the proof of T8 the outside of any fixed neighborhood of t has exponentially smaller integral for both measures, since u' or u λ^(−1/r) and u are uniformly close near t and the coordinate maps are increasing. This includes any extension of the support. Sending the neighborhood radius to zero proves both limits. The binomial factors give the C quotient.

In particular ordinary RH is equivalent to

    r C_{r+1} ≤ (r+1) C_r

at arbitrarily large r. Indeed on RH eventual strict reversal would force at least linear growth by telescoping, contradicting T7. Off RH the ratio eventually exceeds one by a fixed amount. The previously needed estimate of absolute size is replaced here by an adjacent comparison.

## T10. Pascal averaging of a binary walk

Here and in T11 use Run 107 THREE T27–T28. Start with e₀=s₀=0 and read

    D_j=b(2j²)−2b(j²),   e_j=⌊(j+1)/2 + D_j/(64j)⌋ mod 2.
    s_j=s_{j−1}+1 if e_j differs from e_{j−1}, else s_j=s_{j−1}−1.

The interval bound of T27a gives |s_j−D_j/(32j)|≤1. Write U_J=Σ_{j≤J}s_j². Run 107 T28 gives log U_J/log J→4Θ−1 and U_J≤2J on RH at every J.

For P_r=Σ_{k=0}^r binom(r,k) U_{2^k}, unconditionally

    P_{r+1}/P_r → 1+2^(4Θ−1).

Indeed if a_k>0 has log a_k/k→log L, its binomial transform has exponential base 1+L by sandwiching between constant multiples of (L exp(±ε))^k before transformation. Its normalized weights concentrate exponentially around k/r=L/(1+L) by the same sandwich and binomial tail bounds with ε sufficiently small. For the adjacent quotient use binom(r+1,k)/binom(r,k)=(r+1)/(r+1−k), bounded by r+1 on the overlap and uniformly close to 1+L near the concentration point. The endpoint a_{r+1} is exponentially negligible.

Thus B_r=⌊P_r/3^r⌋ lies in {0,1,2} on RH and increases strictly eventually off RH. A collision in four consecutive B values at arbitrarily large r is equivalent to RH. The inequality rP_{r+1}≤3(r+1)P_r infinitely often is equivalent too by the telescoping argument of T9.

The same transform applied to the cumulative integer digit energy Σ_{n<2^k}(b(n)−2b(⌊n/2⌋))² has adjacent limit 1+2^(1+2Θ). Use T6's unit log interval lower estimate at Y=2^k exp(−W) with sufficiently large fixed W, Cauchy–Schwarz and O(1) digit rounding. The matching upper exponent follows from T1, with O(4^k) on RH by the uniform local L² bound in T7a. Initial zero terms do not affect the sandwich after removing finitely many indices. For individual dyadic shells the off-line exponent follows already with W=log 2. The cumulative formulation avoids a critical lower estimate on so short a shell.

## T11. Unsigned binary carries on every short window

This is a direct continuation of Run 107 T35a. Use only the bit stream of T10. Keep the signed walk across all blocks. In the block 2^(k−1)≤j<2^k reset a separate k-bit unsigned register to zero before the first addition. At each site add |s_j|, output the carry c_j and retain the low k bits. Since |s_j|≤j this emits at most one carry per site.

For I_J=[J,J+⌊J/log log J⌋] at large J put N_J=Σ_{j∈I_J} c_j. Then

    lim log(1+N_J)/log J = 2Θ−1.

On RH there is **no carry at any index**. Off RH every sufficiently late window contains a carry. Thus even a single carry would imply failure of RH. Conversely zero carries on arbitrarily late such windows suffice for RH, as do subpower counts on an unbounded sequence. The missing arithmetic step is to bound actual carries independently.

**Proof on RH.** In a complete block Cauchy–Schwarz gives

    (Σ |s_j|)² ≤ 2^(k−1) U_{2^k−1} ≤ 2^k(2^k−1) < 2^(2k).

All partial sums increase weakly, so no addition carries. This direction uses the explicit all-cutoff estimate of Run 107 T28.

**Proof off RH.** Take X=2J² and use the prefix integral lower bound of T2 with width 1/log log X and 1/2<β<Θ. It implies

    ∫₀^(1/log log X) |R(X exp v)| dv ≫ X^β.

Assign each v to j=⌊√(X exp v/2)⌋. All these indices are in I_J eventually, and the length assigned to each is ≤2/j. Within a cell R differs from (log 54)D_j by O(J log J) since both arguments move by O(J) and each jump costs O(log J). Consequently

    J^(2β) ≪ Σ_{I_J}|s_j| + J log J.

This uses |D_j|≤32j(|s_j|+1). Conversely the upper mode bound of T1 yields |s_j|≪J^(2Θ−1) log² J uniformly there. The window meets at most two blocks. Within each piece the number of carries differs by less than one from the sum of absolute heights divided by that block's modulus, regardless of the incoming remainder. Both moduli are comparable to J. Taking β arbitrarily near Θ gives the asserted exponent.

### T11a. From sparse carries to balanced output exponents

Start a persistent bit at zero and toggle on each carry. It stays zero on RH. Off RH both bit values occupy J^(1−o(1)) sites in every I_J. Indeed a complete gap between carries in a single block requires total additions at least the modulus minus the largest increment. For Θ<1 the maximum increment is O(J^(2Θ−1) log² J)=o(J), so each gap has length ≫J^(2−2Θ)/log² J. Only O(1) gaps are lost at the window and block boundaries. Each bit receives half the complete gaps up to O(1). When Θ=1 the number of toggles alone suffices. This yields the density exponent without assigning a positive limiting fraction.

## T12. A local test with unknown starting height

Read e_J,…,e_{J+m−1} with m≤J. Start t₁=0 and update t_i by +1 or −1 for a change or repeat between the two adjacent bits. No earlier site is needed. Put

    V(J,m)=m Σ t_i² − (Σ t_i)² = Σ_{i<j}(t_i−t_j)².

On RH at every such pair of indices,

    V(J,m)<4Jm.

For m=J the test is simply V<4m² and uses only the length and bits. For all m from 1+⌊J/log log J⌋ to J at large J, uniformly,

    log V(J,m)/log J → 4Θ.

**Proof.** Centering removes the offset between the local t and global s exactly. On RH, V≤m U_{2J−1}<4Jm. Parity alone gives V≥⌊m²/4⌋ by counting opposite parity pairs. Off RH the upper exponent follows from the pointwise bound of T11.

For the lower bound let h be the average global height in the window. In T2's prefix argument replace R(y) by R(y)−c√y for arbitrary real c. This still gives an absolute log integral ≫X^β uniformly in c. In detail, after integration and division by y, the two nuisance terms are a constant times y^(−1) and a constant times y^(1/2). Kill both exactly by including the two factors (exp(ls)−exp(lλ))/3 with λ=−1,1/2 in the Run 107 T8d filter before estimating the primitive. Their product costs only a power of log X in retained modulus. Now use X=2J² and c=32(log 54)h/√2. Replacing √(y/2) by its integer part costs O(J) since |h|≤2J. As in T11,

    Σ |s_j−h| ≫ J^(2β).

Cauchy–Schwarz gives V≥(Σ |s_j−h|)². Let β increase to Θ. This proves the uniform limit. The centering also makes V invariant under complementing the entire input, reversing it or complementing every other bit, by negating, translating or reversing the local walk.

### T12a. Stability and the cost of changing the conclusion

Changing q bits changes at most 2q steps and hence every height by at most 4q. Orthogonal projection off the constant vector contracts Euclidean length. Thus the change in √V/m is ≤4q. The same estimate holds with 2q for q changed transitions. For any subpower number of arbitrary bit errors the exponent of V remains 4Θ, also on the critical line by parity. Off line, forcing V<4Jm by bit edits needs at least J^(2Θ−1−o(1)) edits. A fixed numerical threshold on RH can still be sensitive to a single error as the control below illustrates.

## T13. Exact retained checks and synthetic changes

local.py uses Run 107 THREE digits.tsv and onebit.tsv as an independent integer check. It verifies all 1024 supplied bits against the digit rows, all decoded heights, and agreement of local and global centered energies for J=1,…,512 with m=J on each input. No installed operation takes these TSV and bit-register rules. local.log stores the full comparisons.

* For r=1,2,3,4 the T7 ratios begin 9/128, 131625/4194304, 262826087825/17592186044416, 7630909334966669536855/604462909807314587353088. T8's comparison holds at all four, with equality at r=1.
* For the retained stream P₁₀=29525, B₁₀=0. There are zero carries. At J=m=512, V=131008 against 1048576.
* Constant and alternating synthetic streams each gave 758 carries through 1024, first at 3, and V=5726601216. They induce opposite linear walks.
* Flipping only bit 768 of the retained stream gave P₁₀=33497, B₁₀=0, one carry at 992 and V=1128348. This shows what a single persistent decoded offset can do inside a finite block. The synthetic streams do not constitute arithmetic counterexamples.

## T14. A positive filter for all critical ordinates up to T

The next arguments return to the paired energies in Run 107 T16–T20. The difficulty at the critical edge is that the sum of reciprocal zero heights on the line diverges. Using an individual half-turn for every ordinate through T costs log-squared width. Grouping the high ordinates reduces the cost to O(log T), preserves positivity and keeps the first pair at constant amplitude.

Assume RH here. Let ±γ₀ be the lowest nontrivial ordinates. There is an even probability measure ν_T on [−C log T,C log T] whose Fourier transform vanishes to at least full multiplicity at all other ordinates through height T and whose value at γ₀ is ≥c>0, uniformly for T large. The transform convention is ∫exp(iγv)dν(v).

**Construction.** Write L=log T. For each positive ordinate γ₀<γ≤A L use the symmetric two-point law at ±π/(2γ), repeated according to multiplicity. Their convolution has radius O(log²(2L)) by the unit interval zero count. Its value at γ₀ is bounded below by a positive constant, since every cosine is positive and the losses are summable by Σγ^(−2)<∞.

Color the remaining positive multiset through T so that within each color the gaps are at least A L. Greedy left-to-right coloring needs O_A(L²) colors by the same local count, including multiplicity. For a single color let Λ consist of its frequencies and their negatives. They and zero are mutually separated by A L. Use the triangular probability density on [−1/L,1/L] with Fourier transform φ(t)=(sin(t/(2L))/(t/(2L)))². Solve

    Σ_{λ∈Λ} φ(μ−λ)c_λ = −φ(μ),   μ∈Λ.

The off-diagonal column sums are ≤8Σ_{n≥1} n^(−2)/A², as is the ℓ¹ norm of the right side. Take A=20. The geometric inverse gives Σ|c_λ|<1/2, and the solution is real and symmetric by uniqueness. Multiply the triangular density by 1+Σ c_λ exp(−iλv) and renormalize. The multiplier lies between 1/2 and 3/2, and the Fourier values at Λ vanish. This even probability costs radius 1/L and at γ₀ has value ≥1−γ₀²/(2L²). Convolving all colors therefore costs O(L) radius with uniformly positive retained value. Repeated zeros belong to distinct colors, so orders are sufficient. The centered law also has bounded variance by summing individual variances.

This construction uses only local zero counts. For comparison, any probability of radius R with zeros at these ordinates through T has R≫log T by Jensen on the disk of radius 2T, using value one at the center, exponential type R and the classical T log T zero count. The order of support here concerns exact annihilation of all those modes.

## T15. Critical oscillation in a log interval of length O(log log log X)

Let M_S(y)=Σ_{n≤y,(n,∏S)=1} μ(n), with S empty or containing a bounded number of primes. Define

    F_S(y)=∫₁^y M_S(t)dt/t²,     f_S(v)=exp(v/2) F_S(exp v)   (v≥0),

zero for v<0. On RH both signs of f_S occur with magnitude ≫(log X)^(m−1) in every [log X,log X+C log log log X] for all sufficiently large X, uniformly in S of bounded size. Here m is the multiplicity at γ₀. The same holds for exp(−v/2)M_S(exp v). Constants may depend on the size bound for S. All logs are natural.

### T15a. Transform and contours

With s=1/2+z, the bilateral Laplace transform of f_S at z, initially Re z>1/2, is

    G_S(z)=∏_{p∈S}(1−p^(−s))^(−1) / [s(s−1)ζ(s)].

The pole at s=1 is removable. The M version omits s−1. These formulas follow by integration in the absolutely convergent half-plane. On any closed strip 0<c≤Re s≤2 the finite factors and all fixed derivatives are uniformly bounded, and the product has modulus bounded below. Let Y=log X. Select T in [(log Y)^4,(log Y)^4+1] at distance ≫1/log T from every ordinate, using the local count. Convolve ν_T of T14 with the symmetric law of a sum of independent uniforms on [−h/n²,h/n²] for n≥1, h fixed small enough to retain a positive value at γ₀. Write K(z) for the exponential moment transform of this convolution. Its support radius R is O(log T), and

    |K(z)| ≪ exp(R |Re z| − c√|Im z|)

on the strip, by multiplying the bounds for the first ≫√|Im z| uniform factors (Run 107 T8b). It still annihilates the prescribed poles. Invert on Re s=2 with the multiplier K. This gives the positive average of f_S(v+u) over the law in u. Absolute convergence after smoothing justifies inversion.

Move to Re z=−1/8 through height T, and to Re z=1/Y beyond height T. Join horizontally at ±T. On the inner vertical and joining horizontals the disk estimate of Run 107 T8b bounds the reciprocal zeta by exp(O(log²(2+|t|))), t=Im z. On the outer vertical every nontrivial zero is horizontally separated by ≥1/Y under RH. The same Blaschke disk proof gives

    |1/ζ(1/2+1/Y+it)| ≤ exp(O(log²(2+|t|)+log(2+|t|) log Y)).

Indeed there are O(log(2+|t|)) local factors, each bounded below by a constant times 1/Y. Heights for closing at infinity can be chosen just as at T. Uniformly for |v−Y|=O(log T), the inner integral is O(exp(−Y/8+O(log T))), and on the joining segments exp(v Re z+R|Re z|) is bounded. There and on the high tails the negative square-root term dominates both logarithmic costs because √T≥(log Y)². These integrals are o(1).

### T15b. Isolating the pair

Only ±iγ₀ contribute. The residue sum equals

    2 Re( a_S exp(iγ₀v) K(iγ₀) ) v^(m−1)/(m−1)! + o(Y^(m−1)),

where a_S is the leading Laurent coefficient at iγ₀. It has modulus bounded above and below uniformly. The lower orders are negligible since |K^(j)(iγ₀)|≤R^j and the fixed Laurent coefficients are uniformly bounded. Vary v over one period beginning at Y+R. Positivity and the retained lower bound transfer both signs to points of the original interval, of length 2R+2π/γ₀=O(log log log X). This proof does not require simplicity, separation among high zeros or bounds on individual reciprocal derivatives.

## T16. Two raw prefix energies at one cutoff

This result uses the SAM prefix and energy of Foundations (reading 04 §§5–10,12–13) in the notation of Run 107 THREE T16–T20. For a threshold y the prefix V_y(v) sums μ(n) over n≤v coprime to 6 with every prime factor ≤y and no pair both present. Through X let A be the entirely single matching (partners above X), and let B differ only by pairing 5 with q. A finite prescription extends to a matching as in Run 107 T18. For definiteness take q the first prime above exp((log log log X)²) for large X. Thus q=X^o(1) and log q dominates log log log X. Define

    G_X(y)=∫₁^X (V_{A,y}(v)²−V_{B,y}(v)²)dv/v²,
    W_X=max_{X/q≤y≤X} G_X(y) − min_{X/q≤y≤X} G_X(y).

The additive energy ones cancel. For integral X these are finite rational comparisons. Then

    lim log W_X / log X = Θ.

No optimization over matchings is needed. This gives a pointwise version of the earlier two-history shell comparison, using a slowly moving partner and keeping the upper integration limit fixed.

### T16a. Exact threshold inversion

Set M=M_{ {2,3} }, S={2,3,5,q}. Throughout the threshold band and v≤X,

    D(v)=V_{A,y}(v)−V_{B,y}(v)=M_S(v/(5q)).

Indeed the only deleted terms have both factors and the residual cofactor is below y. At each prime p>X/q both prefixes change by −M(v/p), since v/p≤q<5q, so no cofactor contains the forbidden pair. Define for X/q≤t≤X

    H(t)=∫_t^X D(v)dv/v²,       L(t)=∫_t^X M(v/t)D(v)dv/v².

The jump of G_X at p is exactly −2L(p). Expansion followed by ordinary divisor inversion gives

    L(t)=Σ_{n≤X/t,(n,6)=1} μ(n)H(nt),
    H(t)=Σ_{n≤X/t,(n,6)=1} L(nt).

Thus the threshold response controls the primitive with at most a factor q. By Run 107 T15b or its ordinary reciprocal zeta bound with the finite factors, |D|≪_ε X^(Θ+ε) uniformly. The extra q factor in S is harmless by geometric inversion. This gives W_X≪_ε X^(Θ+ε) directly from the difference of squares, integrating only v≥5q and using the corresponding bound at each v. It also gives

    |L(t')−L(t)| ≪_ε q³ X^(Θ+ε−2) |t'−t|,

by extending H as zero above X and summing the derivative bounds n/(nt)².

### T16b. Lower response

For every small η>0 we have max |H(t)|≥X^(Θ−1−η) eventually. In fact

    H(t)=[F_S(X/(5q))−F_S(t/(5q))]/(5q).

On RH use T15 at both signs beginning at X/(5q²). The log interval fits inside the available log q. One of the signs cannot cancel the fixed endpoint. This yields the asserted bound.

Off RH apply Run 107 T8c to the transform ∏_{p∈S}(1−p^(−s))^(−1)/(s(s−1)ζ(s)) of y F_S(y) in the variable y. Its apparent pole at 1 is removable. For clarity, choose 1/2<β₀<Θ arbitrarily near Θ, and a zero to its right. On that real part keep only its lowest conjugate pair. On a polynomially avoiding vertical line strictly between 1/2 and β₀ use T8b. Cancel all other poles to its right by the positive two-point factors of T8c, repeated by multiplicity, with total support bounded by T8a. Their retained product is nonzero (summable deviations at the retained pole, and no zero from another real part or a higher ordinate on the same part). Smooth by the uniform convolution of T15. The finite Euler factors and their fixed derivatives are uniformly bounded on the strip and uniformly nonzero at the retained pole. The residue argument therefore gives both signs of y F_S(y) of size ≥y^β₀ on a fixed log interval beginning at X/(5q²), uniformly in q. This proves the same lower bound after choosing β₀ close enough to Θ.

### T16c. Passing to actual prime thresholds

Inverting T16a gives some |L(t)|≥X^(Θ−1−2η). Take ε=η. Since q=X^o(1), the same sign and at least half the magnitude persist on a one-sided interval of length X^(1−5η) in the band. For sufficiently small fixed η this interval contains ≫X^(1−5η)/log X primes. The prime input here is the relative-error calculation of Run 107 T19c (same-run TWO T21 and FOUR F22 there). In that calculation the zero contribution divided by interval length tends to zero, and the endpoint truncation error is smaller than the length for 5η sufficiently below its fixed height exponent, since t=X^(1−o(1)). Thus ψ increments are asymptotic to length and higher powers cost O(√X log² X). This uses the count estimate in that proof, beyond mere existence of one prime.

All these jumps have the same sign. Hence W_X≫X^(Θ−7η)/log X. Send η down to zero. This proves T16 including when Θ=1 and when no zero attains the edge. In particular W_X≤X^(1/2+o(1)) on any unbounded sequence suffices for ordinary RH.

## T17. The fixed pair and the fixed peak threshold

Two simplifications address different measurement choices.

**Fixed upper X.** In T16 keep q=7 and vary y only from X/2 to X. Now L=H on the band. Off RH, the T8d absolute filter on F_S as in T16b annihilates the endpoint constant by one extra factor at s=1 for yF_S(y). The argument works on any interior interval of relative length 1/log log X since the support is smaller by a fixed log power. T16c gives the exact off-line exponent Θ on that band. On RH the upper exponent is at most 1/2. Thus fixed q suffices for the equivalence.

**Fixed peak threshold y=X/14.** Hold y fixed while varying the upper cutoff v in [X,X+X/log log X]. Take either the preceding single switch or the two complete matchings of Run 107 T14,

    A=(5,7),(11,13),… ,    B=(5,11),(7,13),…

with the same remaining pairs on primes ≥17. Let G_v(y) be the two-energy contrast as in T16. The range over v has upper exponent ≤Θ and, off RH, exact exponent Θ. The estimates are uniform over common tails fixed throughout each tested interval. More generally one can hold y at either actual maximizing threshold at X, by Run 107 T13.

To prove this, put D=V_{A,y}−V_{B,y}, h=V_{A,y}+V_{B,y}. In the first case D=M_S(v/35). In the second, D is the difference of the completed sums throughout the interval by Run 107 T14. Its Dirichlet series is

    (5^(−s)−13^(−s))(11^(−s)−7^(−s)) ∏_{(p,q) in tail}(1−p^(−s)−q^(−s)).

The tail times ζ is uniformly bounded and bounded away from zero on compacta right of 1/2 by the convergent Euler comparison, with uniform upper bounds on each closed vertical strip there. The two leading factors never vanish there. Hence T8d applies off RH to x∫₁^x D(t)dt/t² exactly as in T16b. Annul the mode s=1 to remove the initial primitive. Consequently for each 1/2<β<Θ some subinterval has primitive difference of size ≥X^(β−1). The comparison uses a single fixed completion per integral. Run 107 T11c and T13 give h(v)≫X/log X on the interval since the limiting profile B is positive near 14 and the optimal ratio. Also Var h=O(X) by the bounded jumps of each prefix. Now

    dG_v(y)=h(v)D(v)dv/v².

Stieltjes division by h costs at most sup |1/h|+Var(1/h)≪log² X/X times the range of G. Thus that range is ≫X^β/log² X. The upper bound follows from the uniform completed-sum estimate of Foundations (13) and |h(v)|≤2v. This proves the assertion without any prime gap estimate.

### T17a. Exact rectangle at the peak

As a check, if y₁<y₂ and v₁<v₂ are such that 13<v/p<17 throughout the rectangle and the thresholds are >v₂/35, then for large scales

    [G_{v₂}(y₂)−G_{v₁}(y₂)]−[G_{v₂}(y₁)−G_{v₁}(y₁)]
       = 6 (π(y₂)−π(y₁)) ∫_{v₁}^{v₂} D(t)dt/t².

Each new prime subtracts the cofactor sum 1−1−1−1−1=−3 on each history. The four small primes have fixed partners among themselves or beyond the cutoff. No two of the new large primes multiply into range. Thus h increases by six per prime and D stays fixed. This exact identity permits a check by ordinary threshold differences instead of adding an external pulse.

## T18. The critical edge with complete paired tails

Suppose the tail matching on primes ≥17 has at most C t^δ straddling pairs p≤t<q for all t, where C is fixed and 0≤δ<1. Consecutive pairing is included. On RH the T15 two-sign conclusion holds for D of the complete switch in T17 in place of M_S, for both the function and its primitive, uniformly over this family.

Write P(s) for the tail Euler product. For Re s>1 initially,

    P(s)=ζ(s)^(−1) ζ(2s)^(−1/2) J(s).

The small missing primes give finite nonzero factors in J. For σ=Re s≥0.45 the remaining log per pair is

    (p^(−s)−q^(−s))²/2 + O(p^(−3σ)),     p<q.

Indeed expand log(1−p^(−s)−q^(−s)) and subtract both singleton logs and half the two doubled-exponent logs. The sum of the first absolute powers in each pair is below one uniformly there. For p>B, the sum of the squared differences in modulus is

    ≪ |s| Σ_{p>B} p^(−σ) ∫_p^q t^(−σ−1)dt.

For pairs starting in [b,2b) this is bounded by

    C |s| b^(−σ) ∫_b^∞ min(t^δ,b) t^(−σ−1)dt

up to a constant. For a direct power saving near σ=1/2 choose λ with 0<λ<1 and λδ<1/2, and use min(t^δ,b)≤t^(λδ)b^(1−λ). The bound becomes O(|s| b^(1−2σ−λ(1−δ))) with a uniform constant in a neighborhood of 1/2. Summing dyadically proves local normal convergence across the line and a nonvanishing J. In the rectangle |Im s|≤T, σ≥1/2−1/log T, choose B=T^D with fixed D sufficiently large. The tail is bounded, and earlier pairs cost O(Σ_{n≤B} n^(−1+2/log T))=O_D(log T) in log modulus. Thus J and its inverse have polynomial bounds there, uniform in the matching. On compacta the same argument gives uniform derivative bounds.

In T15 replace the inner left line by Re z=−1/log T. The bound for 1/ζ(s) there is exp(O(log² T)) by the disk estimate and distance at least 1/log T. The doubled argument has real part near one or greater, away from all its zeros on RH. Factor the simple pole at 2s=1 and choose the square root with cut from z=0 leftwards. Away from this cut the doubled factor is bounded by exp(O(log² T)), using the same disk bound or absolute convergence to the right. The shifted vertical cost is negligible since Y/log T dominates these logarithms. For the two high tails on σ=1/2+1/Y use the original absolute Euler comparison with log cost O(Σ_p p^(−1−2/Y))=O(log Y) in the ratio P(s)ζ(s). This is absorbed by the smoothing. The joining horizontals use the rectangle bound above.

The extra cut contributes at most

    O(∫₀^(1/log T) u^(1/2) exp(−(v−R)u)du)=O(Y^(−3/2)),

because ζ(2s)^(−1/2) vanishes like a square root and all other factors there are bounded. The small circle about zero vanishes. At ±iγ₀ the finite switch factors, J and the doubled factor are nonzero with uniform bounds. Thus the retained pair argument of T15b applies unchanged. The term 1/(s−1) for the primitive has a removable pole after multiplication, as before.

### T18a. Critical range without a separate floor construction

For fixed common tail as above, use the dyadic charts [Z,2Z] with threshold y=Z/7. On each chart v/y∈[7,14], so D is exactly the completed switch and h≫Z/log Z by positivity of the profile there. Run 107 T11c is uniform in the stated family. Take consecutive charts beginning at X and covering [X,X exp((log log log X)²)]. The maximum of the within-chart energy ranges has log divided by log X tending to Θ. Off RH the first chart suffices by T17's primitive argument. On RH T18 supplies two primitive values separated by at least X^(−1/2−o(1)). Splitting between successive chart endpoints costs only X^o(1) by the triangle inequality. Stieltjes division on the winning chart then gives range ≥X^(1/2−o(1)). This uses the same tail across charts. The upper estimate is uniform by the earlier bounds. For comparison, T17 for the off-line test alone does not need a straddling hypothesis.

## T19. Plateau control on actual paired histories

rectangle.py imports Run 107 THREE samcalc_v3_0.py without modification. It uses PairedPrimeEngine.generate_fP_and_phases, partner_switch_diff and inner_product_exact. The Duck menu has no threshold-rectangle operation on these prime pairs. The switch was checked pointwise through 1460 against both generated histories. The common tail pairs consecutive primes beginning at 17.

For [1400,1460] and thresholds 89,107 the four additional primes give T17a contrast 1257/523775, equal to the predicted value. Duck task THREE108_RECT checked the encoded log relation a log 2−(b/2)log 4+(a−b) for observed a and predicted b, returning [0,0] with CERTIFIED_LOG_EVALUATION, COMPLETED, no control_outcome. The independent rational equality is explicit in rectangle.log. See rectangle.json, rectangle.submitted.json, rectangle.return and receipt SHA256 d6130f44aee1285e6d606ef004b654545a76172823c033d12cf09e10af28bb4e.

With threshold 113 instead, the observed value is 2485162/742189175. Blind use of six times the prime count predicts 3771/1047550. The difference −373183/1484378350 equals exactly −2 times the sum of the D primitives over [1400,13p] for p=109,113. These are precisely the portions before the cofactor 13 enters. The plateau boundary accounts for the discrepancy.

## T20. Random processing near completion

Foundations §8, equations (15)–(17), asks for a lower bound on total normalized overlap. The following describes the part of that overlap still to come at a random processing time. Use an arbitrary complete matching, fixed for each X. Give each pair an independent uniform mark in [0,1] and process by increasing mark. Only pairs with smaller member ≤X are needed. At time 1−λ let V denote the random prefix. Thus each pair is omitted with probability λ. This is a random order with a binomially distributed number processed.

Write D_p f(t)=f(t/p) with zero extension below 1, A_i=D_p+D_q for pair i, M the completed prefix, U the mean prefix, and ‖·‖ the L² norm for dt/t² on [1,X]. The additive one in energy is kept separately.

### T20a. Relative concentration without an unknown arithmetic denominator

If δ_i is the indicator of omission, then exactly

    U=∏_i (I−(1−λ)A_i) 1,
    V=∏_i (I+(δ_i−λ)C_i) U,      C_i=A_i (I−(1−λ)A_i)^(−1).

All products commute. The inverses are finite geometric sums on the interval. Independence gives the orthogonal expansion

    E ‖V−U‖² = Σ_{S nonempty} [λ(1−λ)]^|S| ‖∏_{i∈S} C_i U‖².

Since r_i=p^(−1/2)+q^(−1/2)≤r₀=5^(−1/2)+7^(−1/2)<1 and ‖C_i‖≤r_i/(1−(1−λ)r_i), this is at most

    [exp(C λ(1−λ) log(2+log X))−1] ‖U‖².

Here Σ r_i²≪log(2+log X), including partners above X by q≥p. In particular for λ log log X→0 the energy ratio (1+‖V‖²)/(1+‖U‖²) tends to one in L¹ by Cauchy–Schwarz. This is relative to the actual mean vector, including any cancellations.

### T20b. The deterministic drift

For λ log(2+log X)≤1 the expansion relative to M is

    U(x)=M(x)+λ B(x)+O(λ² x log²(2+log x)),
    B(x)=Σ_i [A_i(I−A_i)^(−1) M](x)
        =−c_P x/log² x + O(x/log³ x)       (x large),

where

    c_P=3∏_{(p,q)} (1−1/((p−1)(q−1)))

is bounded above and below by positive absolute constants. All estimates are uniform in the matching. Indeed on functions bounded by x the dilation cost is 1/p, so the sum of the inverse-corrected costs is O(log(2+log x)). The terms of degree ≥2 in ∏(I+λ A_i(I−A_i)^(−1)) give the remainder by the exponential series.

For the derivative B first discard terms A_i^k with k≥2 at cost O_D(x/log^D x) for each fixed D. Their total coefficient mass weighted by n^(−3/4) is bounded by the sum of geometric tails with ratios p^(−3/4)+q^(−3/4), using Σp^(−3/2)<∞. Split at n=√x, applying the uniform M(t)≪_D t/log^D(2t) of Run 107 T11a to the small dilations and |M(t)|≤t to the rest.

The remaining term Σ_{p≥5} M(x/p) equals

    x ∫₁^√x M(u) du / [u²(log x−log u)] + O_D(x/log^D x).

Primes through √x are negligible by the same M estimate and the harmonic bound. For larger primes expand M into coefficients n≤√x, replace π(x/n)−π(√x) by its logarithmic integral via T11a and sum the errors, increasing D there to absorb a logarithm. Interchange the finite sum with integration. Expand the denominator to first order. All logarithmic moments against |M(u)|/u² converge uniformly. The zeroth signed moment vanishes and the first equals −c_P by differentiating

    ∫₁^∞ M(u)u^(−s−1)du = ∏(1−p^(−s)−q^(−s))/s

at s=1 from the right. Indeed after removing 1/ζ(s) the remaining factor at one is c_P. This proves the drift with its sign.

### T20c. Phase boundary in the energy

For λ=X^(−a), fixed a>0, put E_X(V)=1+‖V‖². Then

    log E_X(V)/log X → max(2Θ−1, 1−2a)

in probability, and with the same limit for log of the expectation divided by log X. Along X=2^n convergence holds almost surely for any joint coupling across cutoffs, by T20a and summability. In the regime a<1−Θ,

    E_X(V) / [c_P² λ² X/log⁴ X] → 1 in L¹.

In the regime a>1−Θ the ratio E_X(V)/E_X(M) tends to one in L¹. To see this use Foundations §§9–10, E_X(M)=X^(2Θ−1+o(1)) uniformly, and ‖B‖∼c_P√X/log² X from T20b by integration. The remainder norm is O(λ²√X log²(2+log X)). Strict exponent gaps therefore give the two ratio conclusions.

At equality a=1−Θ the upper exponent follows by the same triangle bound. For the lower use the shorter cutoff Y=X^(1−ε) with the **same** λ. Since λ=Y^(−a/(1−ε)), the completed history dominates there by a strict exponent gap. Monotonicity of the norm in its integration endpoint gives the lower exponent after ε decreases to zero. No assumption about alignment of the two contributions at X is needed. T20a transfers this calculation to random prefixes and their expected energies.

### T20d. Remaining signed overlap

Let A_rem be the sum of normalized overlaps from this stopping point through completion, in the actual order. Summing Foundations (15)–(16) over just these steps gives

    A_rem / log X → max(0,1−Θ−a)

in probability and almost surely on the dyadic sequence. The same limit holds in expectation by the deterministic O(log X) bound on the absolute value of this **sum** from the energy identity. On RH the late block therefore repays (1/2−a)log X to leading order for 0<a<1/2. For fixed a in this interval, attaining that rate is itself equivalent to ordinary RH. The calculation derives the rate in terms of Θ and leaves the independent arithmetic lower estimate open.

## T21. Uniform terminal paths and deterministic ranks

Couple all omission levels by giving each pair an independent uniform omission clock u_i and taking δ_i(t)=1_{u_i≤t}. This is T20 with marks reversed. Put B_i=A_i(I−A_i)^(−1), and B=Σ B_i M. For 0<λ≤1/2, λ log(2+log X)≤1,

    E sup_{t≤λ} ‖V_t−M−tB‖
       ≪ √(λ log(2+log X)) ‖M‖ + λ² √X log²(2+log X).

Indeed (δ_i(t)−t)/(1−t) is a martingale with respect to the revealed clocks, since conditional on survival the remaining mark is uniform. Apply the L² maximal inequality to the independent centered sum with coefficients B_i M, then the dilation bound of T20a. For degrees ≥2 in ∏(I+δ_i(t)B_i)M, replace M by x and all omissions by those at λ before taking absolute values. This increasing majorant is bounded pointwise by x times the positive sum of products of the 1/p-weighted geometric costs. Its expected coefficient is O(λ² log²(2+log X)) by independence.

For λ=X^(−a) this gives a uniform approximation in units of ‖M‖+λ√X/log² X, with polynomial saving in expected relative norm. In particular T20c–d hold also when **exactly** ⌊λ n_X⌋ pairs are left unprocessed in a uniform permutation of the n_X pairs meeting [1,X], for 0<a<1. The corresponding clock is λ(1+o(1)) in probability and almost surely along dyadic X by binomial concentration since n_X≫X/log X. In the boundary lower argument restrict the same clock path to Y=X^(1−ε), using the supremum bound through 2λ there. These statements at fixed rank concern convergence in probability and the dyadic almost-sure law. For a≥1 the floor rank is zero eventually.

For a>1/4, the extrapolation 2V_{λ/2}−V_λ recovers M up to o_P(√E_X(M)) in norm, since the first-degree term cancels and λ²√X log²(2+log X)=o(1). This does not require computing B. The random-order theorem itself uses no extrapolation.

## T22. Typical higher-order coefficients of random omission

The random deletion has a different higher-order profile from the unconditional average. Write L=log X, λ=X^(−a), a>0 fixed. For fixed d≥1 set

    H_d(x)=Σ_{|I|=d} ∏_{i∈I}(δ_i B_i) M(x),       H₀=M,
    f_{a,d}(u)= (1_{v≥a}/v)^{*d}(u)/d!,

where the star is ordinary additive convolution on the real line. The operator product acts on M. In particular V_λ=Σ H_d. If da<1, uniformly for x between X/L^K and X, any fixed K>0,

    H_d(x) = c_P λ^d x/L² · [ f'_{b,d}(log x/L) + O_P(√log L / L) ],
    b = a + (log L−log log L)/L.

Primes at the lower end are scarce after omission. The shift of b matters when the leading derivative vanishes. The matching can be arbitrary. Here O_P denotes tightness after division by the indicated scale, uniformly over the stated range. For da≥1, H_d is identically zero through X with probability tending to one.

### T22a. Harmonic control at the lower boundary

Set Y=X^a L/log L. The chance that any prime below Y is omitted is at most λπ(Y)=O(1/log L). Each prime inherits the omission indicator of its pair. Work with the truncated measure

    μ = λ^(−1) Σ_{Y≤p≤X} δ_{i(p)} p^(−1) δ_{log p/L},

where the final δ denotes a point mass. Its cumulative function on [b,1] differs uniformly from that of dv/v by O_P(√log L/L). The mean comparison is by Run 107 T11a and partial summation with arbitrary powers of log saving. For fluctuations order separately the smaller and larger members of pairs, so the marks within each list are independent. Apply the L² maximal inequality to the centered prefix sums. The total variance in either list is bounded by

    λ^(−1) Σ_{p≥Y} p^(−2) ≪ 1/(λ Y log Y) ≪ log L/L².

The two lists need not be independent of each other. On any fixed [a+ε,1] the same proof gives error O_P(L^(−D)) for every fixed D, using cumulative functions starting at a+ε. Throughout, if da≥1 then Y^d>X eventually, which proves the asserted vanishing on the high probability event.

### T22b. Reducing to distinct first powers

On the event with no omitted prime below Y, the sum of 1/p costs of omitted prime dilations is O_P(λ) by T22a. Each omitted pair costs at most 2/Y. Thus replacing the d-fold distinct B_i sum by the unrestricted ordered prime dilation sum divided by d! costs O_P(x λ^d/Y) for extra powers inside B_i, by the geometric series. Repetitions of a pair in the ordered sum cost

    O_P(x λ^(d−2) Σ_i δ_i (Σ_{p∈i,p≥Y} 1/p)²)
       = O_P(x λ^d log L/L²)

for d≥2 by the preceding variance estimate and Markov. This last crude bound alone would be too large after cancellation. The next paragraph sharpens it by performing the smooth large-coordinate integration first.

For products with Σ v_i far below one, say ≤1−ε₀, use the uniform bound M(t)/t≪_D log^(−D)(2t) to gain arbitrary powers of L. On the remaining support choose ε₀ small so (1−ε₀)/d>a+3ε for some fixed ε>0. At least one coordinate is ≥a+3ε. If any repeated pair involves such a large coordinate (even ≥a+ε), its repeated cost has a power saving. Indeed summing the expected harmonic products over the pairs with one member ≥X^(a+ε) and the other ≥Y gives O(λ X^(−a−ε) log X) by bounding the large reciprocal and summing the others. This covers repeated use of the same prime as well. For all other repeats the distinguished large coordinate below is unrestricted, by expanding the indicator of repeats among the other coordinates and subtracting collisions with that distinguished index. The latter cost has the just-proved power saving.

### T22c. Integrating the large coordinate

Here are details to specify the uniformity in that step. On the product cube choose a smooth partition ω_i, summing to one where Σ v_i≥1−ε₀ and supported on v_i>a+ε. For example multiply a smooth cutoff in the sum (one above 1−ε₀ and zero below 1−2ε₀) by φ(v_i)/Σ φ(v_j), with φ smooth, zero up to a+ε and positive above a+2ε. Decrease ε₀ if necessary. Extend by zero where the cutoff vanishes. All fixed derivatives are bounded. Put s=log x/L and g(t)=M(t)/t, zero for t<1. The normalized ordered integral is the integral of g(exp(L(s−Σv_i))) against μ^d, divided by d!.

For each term replace the distinguished μ by dv/v. This costs O_P(L^(−D)) for arbitrary D uniformly in the remaining coordinates. Indeed the multiplier g along a coordinate has variation O(1+L) by bounded jumps of M and integration of |M(t)|/t², and the distinguished measure has the stronger cumulative bound of T22a. Integrating over the other variables preserves the estimate even with a restriction to repeated pairs among them, since total mass is tight. The replacement can thus be made for those repetitions as well.

In this integral write z=L(s−Σv_i) and let w=s−Σ_{j≠i} v_j. The distinguished integral is

    L^(−1) ∫₀^∞ g(exp z) [ω_i(v_{−i},w−z/L)/(w−z/L)] dz.

The quotient is extended by zero at and below a+ε, and the coordinate never needs to exceed one since s≤1. By T20b the zeroth moment in z is zero and the first is −c_P. Taylor expansion with bounded second derivative therefore gives c_P L^(−2) times the derivative of the bracket at w, plus O(L^(−3)) uniformly. For repeats among the remaining coordinates the extra mass is O_P(log L/L²) as in T22b, now multiplied by O(L^(−2)). Thus discarding repeats is justified even at the stated precision.

Finally replace the remaining measures by dv/v on [b,1], at cost O_P(√log L/L) inside the leading bracket by bounded derivatives and one-dimensional partial summation successively. The sum of the derivative integrals divided by d! is exactly f'_{b,d}(s), by the partition identity near s and additive convolution. For d=1 near s=1 use the left derivative, agreeing with the extension 1/s. This proves T22.

## T23. Sign reversals at every degree

For every fixed d≥2 there is precisely one a_d in (0,1/d) at which f'_{a,d}(1)=0. It is simple and a_d<1/d². The derivative is negative below a_d, positive above it. At the exact transition the typical H_d(X) has positive sign with probability tending to one and size asymptotic in probability to

    c_P λ^d X (log L)/L³ · [∂_a f'_{a,d}(1)]_{a=a_d}.

Indeed F_d(t)=f_{1,d}(t) has f_{a,d}(u)=a^(−1)F_d(u/a). By symmetry, multiplying the convolution by the sum of coordinates gives

    t F_d(t)=∫_{d−1}^{t−1} F_{d−1}(v)dv,     t>d,
    (t² F'_d(t))'=t F'_{d−1}(t−1).

The first density F₁(t)=1/t for t≥1 decreases. For d=2 the derivative t²F₂' decreases from a positive value to negative values since F₂ tends to zero. Inductively t²F'_d increases from zero then decreases strictly and must cross zero since F_d>0 and F_d tends to zero by the recursion (bound O_d((1+log t)^(d−1)/t)). At the crossing F''_d<0. For the location, put t=d+s. The integral over the unit simplex has integrand proportional to s^(d−1)∏(1+s z_i)^(−1), Σz_i=1. Its logarithmic derivative is at least (d−1)/s−1/(1+s/d) by concavity in z_i, strictly so except at equal coordinates. Thus F_d still increases at t=d². Its unique maximum t_d gives a_d=1/t_d. The expansion in T22 now gives the asserted typical sign at a_d, since √log L=o(log L).

For d=2, f'_{a,2}(1)=1/(1−a)−log((1−a)/a). Duck GEN5_LOG_EVALUATE at 192 bits returned strictly negative upper endpoint at 2178/10000 and strictly positive lower endpoint at 2179/10000, so 0.2178<a₂<0.2179. Tasks THREE108_SADDLE0 and THREE108_SADDLE1 used bracket0.json and bracket1.json. Both returned CERTIFIED_LOG_EVALUATION, ordinary tasks without control_outcome. The exact endpoint fractions and receipt hashes are in bracket0.return and bracket1.return.

## T24. Recovering the completed exponent by partial reinsertion

Given the random prefix and the list of omitted pairs, form the signed history

    R_k = Σ_{I⊆omitted, |I|≤k} (−1)^|I| (∏_{i∈I}A_i) V_λ.

For each fixed k≥0 set d=k+1. Then

    log E_X(R_k)/log X → max(2Θ−1,1−2da)   in probability.

Thus only the first k interaction orders need to be reinserted to recover the completed energy exponent once (k+1)a≥1/2, independently of Θ. For strict inequality the norm error tends to zero in probability. At λ=X^(−1/4) a single reinsertion order suffices. For every a>0 the full correction terminates with high probability by degree strictly below 1/a.

To prove it expand A_i(I+B_i)=B_i. The resulting exact identity is

    R_k−M=(−1)^k Σ_{j≥k+1} binom(j−1,k) H_j.

This follows by summing the alternating binomial coefficients over subsets of each selected set. With high probability every omitted prime exceeds Y of T22a, so the sum terminates as stated and |H_j(x)|≤O_P(λ^j)x uniformly by the harmonic bound there. If da≥1 then the residual vanishes with high probability. For da<1 T22–T23 give the finer norm law

    ‖R_k−M‖ ∼ c_P λ^d √X |f'_{b,d}(1)| / L²

in probability, with b as in T22. Indeed the smaller x≤X/L^K cost O_P(λ^d√X/L^(K/2)), so choose K>8. On the rest the T22 error is little-o relative even at the transition. To replace f'_{b,d}(log x/L) by its endpoint in norm use the uniform derivative bound near 1 and ∫₀^1 log² t dt=2, giving O(1/L) inside the bracket. All higher j terms have an additional power saving. This proves the norm law. In particular it also tends to zero at da=1/2. Strictly unequal exponents now give the energy result by the triangle inequality. At da=1−Θ use Y₀=X^(1−ε) and the uniform residual upper bound O_P(λ^d √Y₀) there, as in T20c. This avoids a cancellation assumption at the boundary.

The partial reinsertion is a signed linear combination of histories. Its energy need not be the energy of a single admissible pairing.

## T25. Fluctuations in the sign transition and the effect of pairing

Let a=a_d of T23 for fixed d≥2. Hold z real and take

    L=log X,   λ=exp(−z)L X^(−a),      y=L/λ=exp(z)X^a.

Use a fixed matching for which q/p→θ/(1−θ) as the smaller member p tends to infinity, 1/2≤θ<1. This includes consecutive pairing at θ=1/2. For other θ one can partition the ordered prime indices into two lists with counts ⌊θn⌋ and n−⌊θn⌋ through n and pair equal ranks. The prime number theorem gives the required limiting ratio (sort the two members within each pair).

Define

    h_P(s)=ζ(s)∏_{(p,q)}(1−p^(−s)−q^(−s)),
    κ_P=h'_P(1)/h_P(1)−1−γ_E,      c_P=h_P(1),
    H(θ)=−θ log θ−(1−θ)log(1−θ).

Let N be a Poisson random measure of intensity dv/a on (0,∞). Use the real variable

    Z_a=∫_(0,1) dN(v)/v + ∫_[1,∞) (dN(v)−dv/a)/v.

The first term is almost surely finite (finitely many points, no atom at zero), the second converges in L² at infinity. This is a totally right-skewed stable law of index one in the stated centering convention. In fact under x=1/v the jump intensity is dx/(a x²) and the truncation is at x=1, which also specifies its characteristic exponent directly.

Set

    W=Z_a−(z+H(θ))/a+κ_P.

Then for each fixed t in (0,1], jointly for any finite list of such t,

    L³ H_d(tX) / [c_P λ^d tX f''_{a,d}(1)]  ⇒  W+log t.

The same random displacement applies at every t. The pairing contribution from the large omitted primes is exactly the negative entropy shift. The finite and absolutely summable Euler correction is separately included in κ_P. For k=d−1 partial reinsertion this gives

    L⁶ ‖R_k−M‖² / [c_P² λ^(2d) X f''_{a,d}(1)²]  ⇒  (W−1)²+1.

In particular even tuning the endpoint near cancellation cannot remove the integrated error at this scale.

### T25a. Marked harmonic limit

Use μ from T22a with all primes through X, without a lower truncation, and ν(dv)=1_{a≤v≤1}dv/v. For each smooth test φ on [0,1],

    L ∫ φ d(μ−ν) ⇒ φ(a) [ Z_a−(z+H(θ))/a ].

Here is a derivation including the centering. For fixed ε>0 omit primes below εy temporarily. The probability of changing any marked term is at most λπ(εy)→ε/a. The mean for the truncated measure agrees with the integral from a+(z+log ε)/L to 1 to arbitrary inverse powers of L by T11a. The centered cumulative error is O_P(1/L) for fixed ε by the two-list maximal bound, since 1/(λ εy log(εy))≪_ε L^(−2). Consequently the untruncated cumulative error is O_P(1/L) as well by first choosing ε small for each probability tolerance. The untruncated expectation itself is not used for this assertion.

On the scale p/y=v the smaller members have limiting marked intensity θ dv/a. To see this, if A(t) counts smaller members, the count of larger ones is asymptotic in the sense of squeezing between A(t/(r+η)) and A(t/(r−η)) up to a fixed error, where r=θ/(1−θ). The difference is bounded by the count of all primes in the corresponding interval. Thus A(t)+A(t/r)=π(t)+o(π(t)). For r>1 iterate this identity a fixed number of times, bound the remainder by π(t/r^j), then let j increase. This gives A(t)/π(t)→r/(1+r)=θ. For r=1 the identity gives 1/2 immediately. On any compact positive v interval, independent Bernoulli thinning converges to Poisson since interval counts times λ converge to the stated intensities and the sum of squared probabilities vanishes. The larger mark attached to each point is at rv+o(1), uniformly on compact intervals. Tail fluctuations from members above By after centering have variance O(1/B) in the L-scaled expression by the same two-list estimate. Thus use fixed compact intervals first and let ε decrease and B increase. On these compact intervals φ(log p/L) tends uniformly to φ(a).

For the constant test the subtraction of the deterministic harmonic integral starting at y, instead of X^a, leaves drift −z/a relative to ν. More explicitly the integral from y to X minus the integral from X^a to X, multiplied by L, tends to −z/a. With compensation at y each paired point at v contributes (1+1/r)/v and is centered separately on v≥1 and rv≥1. Rescale the point to u=θv. Its intensity becomes du/a and its jump 1/u. The compensation becomes

    [θ 1_{u≥θ}+(1−θ)1_{u≥1−θ}]/u.

The additional deterministic subtraction relative to compensation on u≥1 is H(θ)/a. This proves the marked limit, with the same variable for all test functions by linearity. Its characteristic modulus at frequency t is exp(−π|t|/(2a)) by integrating (cos(tx)−1)/x², so the limit has a continuous density.

### T25b. Second-order expansion

Use the smooth partition of T22c, with the fixed trimming εy from T25a and then ε→0. For each fixed ε the relative harmonic cost of repeated pairs is O_P(L^(−2)), and the power saving for any large repeated coordinate persists. Thus the distinguished integration gains L^(−2) on all remaining repeats, making them negligible at order L^(−3). The error from replacing the distinguished measure at v>a+ε₀ for a fixed small ε₀ is still smaller than any inverse power of L.

For g of T22c, the second logarithmic moment divided by two is

    (1/2)∫₀^∞ u²g(exp u)du = c_P κ_P

by expanding h_P(s)/(sζ(s)) at one. Taylor expansion of the distinguished integral one order further therefore supplies c_P/L² times its first bracket derivative and c_P κ_P/L³ times its second, with uniform O(L^(−4)) by the finite third absolute moment. In the second term replace all remaining μ by ν, obtaining f''_{a,d}(s), s=log x/L. In the first term expand the remaining product as ν plus single insertions μ−ν plus higher insertions. Two or more insertions give O_P(L^(−2)) inside the bracket by repeated partial summation using the cumulative bound and bounded mixed derivatives. These estimates apply on a fixed neighborhood of s=1 from below. The test functions for a single insertion can be evaluated at s=1 with error O_P(|s−1|/L) by the same argument.

The sum of the single-insertion test functions evaluated at a is f'_{a,d−1}(1−a). Indeed insert a point of mass at a in the d-fold convolution and differentiate in its mass at zero. This point is below the distinguished support, so it can appear only among the other coordinates. The factor d/d! gives the (d−1)-fold normalization. By differentiating u f_{a,d}(u)=∫^{u−a} f_{a,d−1}(v)dv with the integral starting at (d−1)a, we get

    f'_{a,d−1}(1−a)=2 f'_{a,d}(1)+f''_{a,d}(1)=f''_{a,d}(1)<0.

Combining T25a with s=1+log t/L proves the limit. More precisely on L^(−K)≤t≤1 the normalized expression equals W_X+log t+o_P(1) uniformly, where W_X is the normalized single-insertion statistic plus κ_P and W_X⇒W. The Taylor remainder there is O((log L)²/L) after normalization. On smaller t use |H_j(x)|≤O_P(λ^j)x as in T24 (the trimmed harmonic estimate also holds here), with K>8. The higher orders in R_k−M are negligible by the same bound and the finite high-probability degree cutoff. Integrating (W_X+log t)² over 0<t≤1 gives the stated norm limit.

## T26. A spacing-independent dilation inequality

On the same dt/t² space define C f(x)=∫₁^x f(t)dt/t and D_r f(x)=f(x/r) for real r≥1. Then

    ‖Cf‖ ≤ 2 ‖(I+D_r)f‖.

In fact C=∫₁^∞ D_u du/u has norm ≤2, and (I−D_r)C has norm at most 2(1−r^(−1/2)). Multiply the identity I−D_{r²}=(I−D_r)(I+D_r) by C and invert I−D_{r²} by its geometric series. For r>1 this gives the stronger constant 2/(1+r^(−1/2)). At r=1 the assertion follows directly. This avoids any near-cancellation loss as two prime partners approach one another.

Uniformly for the completed paired M,

    ‖CM‖_[1,Z] = Z^(Θ−1/2+o(1)).

The upper estimate is immediate from Foundations §§9–10. At the critical edge integrate just up to 2, where CM=log x. Off line, the Mellin transform of CM is P(s)/s² with P the paired Euler product. The T8d pole filter of Run 107 gives a value ≥Z^β in [Z/2,Z] for each fixed 1/2<β<Θ uniformly over pairings. Indeed Pζ has the compact lower and vertical upper bounds from Run 107 T7a, and no additional factor vanishes there. The derivative in log x equals M(x) almost everywhere and is O_ε(Z^(Θ+ε)). Thus a one-sided interval in log x of length ≫Z^(β−Θ−ε) preserves half the value. Integrate and let β tend up to Θ and ε down to zero. The exponent is independent of pairing.

## T27. Balanced random prefixes at the same rank

Fix 1/2≤a<b<1, Y=X^a and Z=X^b. Choose the pairs with smaller member p in (Y,8Y], and match each such **pair** to a distinct pair with smaller member in (Z,8Z]. This groups existing pairs without changing any partners. There are X^(a+o(1)) groups. Indeed at least half of primes up to 8Y are smaller members of their pairs or are balanced by a smaller member through 8Y, and at most π(Y) start below the band. The same estimate supplies enough pairs in the second band.

Process everything else through X. In each group select one of its two pairs by an independent fair bit for prefix A and the other for prefix B. Thus A and B have exactly equal rank and agree outside the groups. Put

    Q_X=‖V_A−V_B‖².

Then for every prescribed matching, uniformly over such groupings,

    log(1+Q_X)/log X → (1−a)(2Θ−1)

in probability and almost surely along X=2^n. The same exponent holds for 1+E Q_X. This is an equal-rank observation with no interpolation or reference to the completed history in its readout.

### T27a. Exact linearization and trace

All omitted primes exceed √X. No product of two of them contributes, including powers. Thus

    V_A−V_B = Σ ε_i v_i,       v_i=(A_{i,small}−A_{i,large})M,

up to the arbitrary orientation of each independent sign. For a pair p<q in the first band,

    ‖(D_p+D_q)M‖_[1,X] ≥ (2√p)^(−1) ‖CM‖_[1,X/p]

by T26. The matching upper estimate uses 2‖M‖_[1,X/p]/√p. Hence the norm is X^((1−a)Θ−1/2+o(1)), whereas the second band contributes at most X^((1−b)Θ−1/2+o(1)). Consequently

    S=Σ‖v_i‖²=E Q_X=X^((1−a)(2Θ−1)+o(1)),
    max ‖v_i‖²/S = X^(−a+o(1)).

### T27b. A small-ball estimate without spectral assumptions

Normalize S to one. Let κ be the top eigenvalue of Σ v_i⊗v_i and h=max‖v_i‖. The squared norm has variance ≤2κ by expanding the off-diagonal signs and bounding the sum of squared eigenvalues by κ. If κ≤δ, Chebyshev gives probability O(δ) of norm below δ for small δ. Otherwise project onto a top unit eigenvector. The real coefficients c_i have Σ c_i²=κ and max |c_i|≤h. With R=max(δ,h), majorize the indicator of [−δ,δ] by a constant times (sin(t/(2R))/(t/(2R)))². Its Fourier transform is triangular, supported on [−1/R,1/R] and bounded by O(R). On that support ∏|cos(c_i u)|≤exp(−κu²/2), giving probability O(R/√κ). Taking δ=X^(−ε) with 0<ε<a/2 proves a polynomially small lower-tail bound. The upper tail follows by Markov. Summability at dyadic cutoffs proves the almost-sure statement, with no required independence across X.

Thus ordinary RH is equivalent to subpower equal-rank difference energy almost surely along dyadic X. A deterministic upper bound follows on RH only for the trace here. Individual atypical sign choices can align the shifts.

## T28. Four raw equal-rank energies, without randomization

Take Y=√X and second band as in T27. Among pairs with Y<p≤8Y bin log(p/Y) in cells of width 1/log X. Retain a largest cell, dropping at most one pair for even size n=X^(1/2+o(1)). No binning by partner q is necessary. Use n distinct second-band pairs as in T27. For each group form v_i of T27a.

**Common sum.** We claim ‖Σ v_i‖=X^(Θ/2+o(1)). The upper bound follows by the triangle inequality. The sum of the large-band terms is smaller by a fixed exponent by T27a. For the first band rescale the argument by Y. The average of the n translated histories then has Mellin transform P(s)K_X(s)/s, where

    K_X(s)=n^(−1) Σ (p/Y)^(−s) [1+(q/p)^(−s)].

At each fixed s with positive real part, |K_X(s)| is uniformly bounded below for large X. After factoring out the common left cell endpoint raised to −s, the remaining real part is bounded below by inf_{r≥1} Re(1+r^(−s))>0 up to O_s(1/log X). This infimum is positive by continuity, limit one and strict positivity everywhere. The multiplier and all fixed derivatives are uniformly bounded on closed right half-planes bounded away from zero. Thus off RH the primitive estimate of T26 applies to the average in the rescaled interval through X/Y. At Θ=1/2 the average itself is ≥1 on a fixed relative interval after all p/Y enter and before any cofactor 5 can enter from them. Partners q only add nonnegative steps there. This proves the claim by the dilation norm formula.

**Deterministic split.** Color the n groups in two equal classes, alternating on consecutive pairs of positions in the sorted p list and also in the sorted q list. The two adjacency matchings form even cycles, so this is possible. For either list, the signed sum of M(v/p) or M(v/q) at argument v is bounded by the variation of M through v/Y, at most v/Y, by pairing consecutive positions. Thus the norm of the first-band difference is O(√X/Y)=O(1). The second-band terms together are negligible as above. Write S₁,S₂ for the two class sums of v_i. Then ‖S₁−S₂‖=o(‖S₁+S₂‖).

Use the four ordinary equal-rank prefixes obtained by omitting the small pair for an entire class (+) or its large partner group member (−), independently for the two classes. Their energies satisfy

    E_{++}+E_{−−}−E_{+−}−E_{−+}
      = 2⟨S₁,S₂⟩ = (‖S₁+S₂‖²−‖S₁−S₂‖²)/2
      = X^(Θ+o(1)).

In particular this signed rectangle is eventually strictly positive. No mixed inner product is required as an input.

## T29. One ordinary prefix at the square-root boundary

In T28 simply omit the entire selected first-band cell, processing every other pair through X. Denote this prefix by V. Then

    log E_X(V)/log X → Θ.

This is a single prefix with a deterministic rule, even for a new matching at each cutoff. The upper bound follows by T28 and the completed energy bound. The lower bound follows by norm subtraction for Θ<1, since ‖M‖≤X^(Θ−1/2+o(1)). At Θ=1 the following more general argument avoids possible cancellation.

### T29a. The count of omitted pairs

Take 1/2≤a<1, Y=X^a, a cell as in T28 and any n=X^(d+o(1)) members, 0≤d≤a. If d≠aΘ then

    log E_X(V)/log X → 2Θ−1 + 2 max(0,d−aΘ).

This also holds at equality if the edge is unattained, or if Θ=1/2. In the latter case the exponent is zero by the upper bound and the additive one. All references to an attained edge concern nontrivial zeros.

Indeed V=M+Σ A_i M through X by the square-root cutoff. The upper estimate follows by the dilation bound, and d<aΘ gives the lower estimate by norm subtraction. Suppose Θ>1/2 and d≥aΘ. Fix a zero ρ with β=Re ρ>1/2 arbitrarily close to Θ and d>aβ, possible under the stated hypotheses. In the T8d filter for CV use the exact transform of the extension M+Σ A_i M to all arguments,

    P(s)[1+nY^(−s) K_X(s)]/s².

Use a starting point in [X/2,3X/4] so that the filter reads only through X. The term with K_X contributes a retained residue of magnitude at least X^(d+(1−a)β−o(1)). For a pole of order m the main logarithmic factor is (log(x/Y))^(m−1), since Y^(−s) is absorbed in the dilation before differentiation. The multiplier and its derivatives satisfy T28's bounds, and the T8d filter derivative ratios are o((log X)^j) at each order j≥1. The term from 1 is smaller by a fixed power since d>aβ, and the shifted line σ₀<β costs at most X^(σ₀+o(1))+X^(d+(1−a)σ₀+o(1)). Thus CV reaches this scale. Its log derivative V is bounded by X^(d+(1−a)Θ+o(1)) on this interval by the completed estimates. As in T26 integrate the resulting one-sided interval, then let β increase to Θ and use ‖CV‖≤2‖V‖. This proves the law, including d=a and Θ=1 since no zero lies on Re s=1.

### T29b. A canonical choice without binning

For the consecutive matching one can omit all pairs with √X<p≤2√X. The normalized multiplier K_X(s) tends on compacta to 2∫₁² u^(−s)du by the prime number theorem and consecutive pairing. It is nonzero for Re s<1. The critical lower bound uses v between 2.1√X and 3√X where all shifted smaller members contribute and no cofactor 5 enters. Thus one fixed matching and one explicit omitted band suffice. For integer X the readout is a rational finite sum. Ordinary RH is equivalent to its upper exponent being at most 1/2 on any one unbounded sequence of successful cutoffs.

## T30. A resonance criterion for narrow omissions

This addresses the equality d=aΘ left by T29a. Use consecutive matching, fixed 1/2≤a<1 and an omission set of complete pairs whose smaller members lie in

    Y≤p≤Y(1+1/log X),        X^a≤Y≤C X^a.

Require p>√X so that cross-products vanish. Here C is a fixed constant allowed to be chosen. Write V for the prefix processing every other pair. The following two statements are equivalent.

1. For some ε>0 and C, at every sufficiently large X there is such a prefix with E_X(V)≤X^(2Θ−1−ε).
2. The supremum Θ is attained above 1/2, there is a gap below it (some σ₀<Θ has no zeros with σ₀<Re ρ<Θ), every zero on the right edge is simple, and there exists T>0 with exp(iγT)=−1 for **every** right-edge ordinate γ.

Thus at the exceptional count exponent aΘ the possibility of a uniform power saving has a spectral characterization. The equivalence does not assert the existence of such zeros. The requirement of a power saving at every late cutoff is used specifically for simultaneous phases.

### T30a. Necessary count and isolation

Suppose statement 1. Since energy is at least one, Θ>1/2. Consecutive partners satisfy q/p→1 uniformly in the band by the prime number theorem. If the set is empty on an unbounded sequence the completed energy contradicts statement 1. Otherwise take subsequential count exponents log n/log X→d. T29a works without change along a subsequence and for Y within fixed factors. It forces d=aΘ and attainment of Θ. In particular Θ<1. If distinct real parts β<Θ approach Θ, use T29a's retained pole estimate at any fixed one of them above 1/2. It gives a value of CV of size X^(aΘ+(1−a)β−o(1)) on [X/2,X], again because d>aβ. This contradicts |CV(x)|≤√X ‖V‖ by Cauchy once β is close enough to Θ. This proves isolation.

### T30b. Necessary jets and a common period

For a fixed right-edge zero ρ of multiplicity m put

    B_X(s)=1+Σ_{omitted}(p^(−s)+q^(−s)).

Then B_X^(j)(ρ)=O_ρ(X^(−c)) for 0≤j<m, with some c>0. To see this take a fixed line σ₁ between max(σ₀,1/2) and Θ. Apply the compact Run 107 T8c–d filter to the transform P(s)B_X(s)/s² of the extension of CV. This time keep just the single pole ρ. All high unwanted poles are killed by the half-turn probability factors, with total support bounded by T8a. Finitely many low poles, including the conjugate, are killed by the signed factors of T8d with fixed sufficiently short lengths. Add a fixed smooth convolution. The resulting measure has bounded support and variation independent of X and transform nonzero at ρ. The line σ₁ can be chosen as in T8b. Its contribution for x comparable to X is

    O(X^σ₁ (1+nY^(−σ₁))) = X^(Θ−(1−a)(Θ−σ₁)+o(1)).

The filtered value is O(X^(Θ−ε/2)) whenever x and all translated arguments remain below X. Divide the single residue by x^ρ. The resulting polynomial in log x of degree ≤m−1 is power-small at m points log x=log X−c_j for fixed distinct offsets c_j larger than the support radius. Interpolation costs at most powers of log X, so all coefficients are power-small. These are the Laurent principal coefficients divided by factorials. Since P(s)/s² times the filter has exact pole order m with nonzero leading coefficient, triangular inversion gives the claimed jets.

But B_X(ρ)=1+2nY^(−ρ)(1+o(1)). Hence 2n/Y^Θ→1 and exp(iγ log Y)→−1. Its derivative satisfies B'_X(ρ)=−log Y (B_X(ρ)−1)+o(1), impossible for m≥2. This proves simplicity.

Use cutoffs X_j with log X_j=jD and aD>log C+1, rounding X_j to integers if desired. The successive log Y spacings are bounded above and bounded away from zero. Take one subsequence on which the spacings tend to P₀>0. At every fixed edge ordinate exp(iγ P₀)=1 by the preceding convergence, using the same subsequence. Reduce log Y modulo P₀ and pass to a convergent subsequence. Its limit T has exp(iγT)=−1 for every edge ordinate, and cannot be zero.

### T30c. Analytic estimate under the spectral condition

Assume statement 2. Edge ordinates lie among the odd multiples of π/T, so there are boundedly many per unit interval. For any fixed σ₁ between max(1/2,σ₀) and Θ, uniformly in σ₁≤Re s≤2,

    P(s)(1+exp(T(Θ−s))) ≪_η (2+|Im s|)^η        (η>0).

Here P is the completed paired Dirichlet series. To justify this, take disks around 2+it at large |t|. Choose four fixed nested radii, the first less than 1, the second greater than 2−σ₁ and the largest less than 2−max(σ₀,1/2). Divide ζ by the monic polynomial of its zeros in the largest disk. Its degree is bounded independently of t. The quotient is zero-free there. On a circle between the third and fourth radii, chosen at fixed positive distance from all the removed zeros, it is polynomially bounded by the standard Euler summation bound. On the smallest disk an analytic logarithm is bounded uniformly by the Euler product and the bounded number of removed factors at fixed distance. Choose the branch there. Borel–Carathéodory bounds the logarithm on the third disk by O(log |t|) (choose the intermediate circle a fixed distance beyond the third). Three circles gives o(log |t|) on the second disk. Thus the reciprocal quotient has subpower growth. The numerator 1+exp(T(Θ−s)) divided by the removed polynomial is uniformly bounded on the second disk by the same intermediate circle and the maximum principle, since every removed root is simple and canceled. The paired Euler correction Pζ is bounded there. Compact heights follow from removability. The same argument without removed roots gives P(s)≪_η(2+|Im s|)^η on fixed lines strictly to the right of Θ.

### T30d. From ideal shifts to actual primes

Choose log Y an odd multiple of T just above a log X. This allows C=exp(2T). The ideal multiplier 1+Y^(Θ−s) is divisible by 1+exp(T(Θ−s)), with quotient the finite alternating geometric sum bounded by O_T((1+log Y)Y^(Θ−σ₁)) throughout the strip. Thus the ideal history M(x)+Y^Θ M(x/Y) has norm on [1,X] at most

    O(X^(σ₁−1/2) (1+log Y) Y^(Θ−σ₁)).

Indeed its Mellin transform is the ideal multiplier times P(s)/s. On σ₁ the squared integral converges by T30c. Mellin Plancherel applies on this shifted line by testing first against compactly supported smooth functions in log x and shifting their rapidly decaying transforms from Re s=2. Conversion from weight x^(−1−2σ₁) to x^(−2) costs X^(σ₁−1/2) in norm.

Take n nearest to Y^Θ/2, and omit n consecutive complete pairs inside [Y,Y(1+Y^(−κ))] for a small fixed κ>0. They exist by the prime count argument of T16c with κ also below 1−Θ. A shift by log distance h≤1 in M costs O_η(h^(1/2−η)) in norm with weight x^(−1−2σ₂) on [1,∞) for fixed σ₂>Θ near Θ. Indeed the transform difference has multiplier bounded by O(min(1,h(1+|t|))) and T30c bounds P on σ₂. Integrate the square divided by |s|² on either side of 1/h. Thus replacing the ideal shift by these actual terms costs at most

    O_η(X^(σ₂−1/2) Y^(−σ₂) [1+Y^Θ Y^(−κ(1/2−η))])

in the original norm through X, including the rounding of 2n. Choose η small and σ₂ sufficiently close to Θ. Both this and the ideal bound save a fixed power over X^(Θ−1/2). Since Θ>1/2 the additive energy one is harmless. This proves statement 1, completing the equivalence.

## T31. A bounded collection of omission intervals removes the phase restriction for a finite isolated edge

Suppose Θ>1/2 is attained by finitely many zeros, with a gap below them. Allowing a bounded number of narrow cells inside [X^a,C X^a] now permits the power saving in T30 even with multiple edge poles and no common period. This is a conditional construction with fixed spectral inputs.

Select the positive ordinates γ_j, with ρ_j=Θ+iγ_j of multiplicity m_j. The real vector formed by real and imaginary parts of

    ((−u)^k exp(−ρ_j u) : 0≤k<m_j, all j),       u>0,

has positive cone equal to the entire finite-dimensional space. For a nonzero real functional its highest-degree terms after removal of exp(−Θu) give a nonzero real trigonometric polynomial with no constant. This polynomial has mean zero and strictly positive mean square. Since it is bounded, both signs exceed some positive amplitude at arbitrarily large u, so the lower powers do not change the two-sign conclusion. The open sets of directions giving a strictly negative value at each u cover the unit sphere. Compactness gives finitely many offsets u_l. Separation then puts a fixed ball about zero inside their convex hull. In particular representation by nonnegative coefficients costs at most a fixed multiple of the target norm.

Take Y=X^a. Choose the coefficients w_l to represent the vector of jets of −Y^s at s=ρ_j, so their total is O(Y^Θ(1+log Y)^m) with m=max m_j. At exp(u_l)Y omit nearest w_l/2 consecutive pairs from a cell of relative width Y^(−κ) as in T30d. The ideal multiplier

    B(s)=1+Y^(−s) Σ_l w_l exp(−u_l s)

vanishes through the required orders since Y^s B(s) does. On σ₁ in the gap with σ₁>1/2, |B(s)|≪Y^(Θ−σ₁)(1+log Y)^m. Above the finite edge heights the T30c disk argument needs no removed roots. On compact heights use removability and the maximum principle around each pole. Thus the ideal norm and actual approximation estimates of T30d apply with an extra fixed power of log Y. Both retain a power saving. All omissions are above √X, so the ideal sum corresponds to the exact linearization after rounding.

In particular nonnegative counts can implement signed complex cancellation on a finite isolated edge, while T30 shows what is lost by requiring one narrow cell. Neither construction assumes that the ordinary zero set has an isolated off-line edge.

## T32. Power saving by a wider omission band with no isolated-edge assumption

**Theorem.** Suppose 1/2<Θ<1. Fix 1/2<a<b<1. For every sufficiently large X, in the consecutive matching some prefix omitting only pairs entirely inside [X^a,X^b] satisfies

    E_X(V) ≤ X^(2Θ−1−ε)

for a fixed ε>0. The construction uses zero locations as inputs in an existence proof. It leaves the completed energy unchanged. The interval of exponents can be arbitrarily narrow but is fixed. This differs from the one shrinking cell of T30. Below, all constants are uniform in X once the fixed parameters have been chosen.

The proof has three parts. Interpolate the required jets at an entire finite-height set of zeros at once. Add a positive measure with vanishing jets to convert the signed interpolation into an omission density. Keep the high-frequency part small and round the density to whole prime pairs.

### T32a. A compact interpolation lemma

Use z=s−Θ. Fix 1/2<σ₀<σ₁<Θ. Let Λ consist of the nontrivial zeros with Re ρ≥σ₀ and |Im ρ|≤T, translated by −Θ and counted with multiplicities. Thus −1/2<Re z≤0 on Λ. For any fixed small δ>0 and B>0 there is an entire A, real on real inputs, satisfying

    A(z)=−exp(Bz) to full jet order at every z∈Λ,
    |A(z)|≤exp(Bδ) T^C exp(C log T |Re z|).

The exponential factor in the bound depends only on the real coordinate. In particular the type cost is O(log T), independent of B. Here and below T is large and C may depend on δ.

To prove this color the ordinates into O(log T) classes separated within each class by at least a large fixed D, using the local zero count. Repetitions need distinct colors. In one class use

    P_j(z)=1−Σ_{λ in class} c_λ [sinh(z−i Im λ)/(z−i Im λ)]².

Solve for its values to vanish at all λ in that class. The interpolation matrix has diagonal ≥1 and off-diagonal absolute row sums O(1/D²), since the ordinates in the class are separated and |Re λ|≤1/2. Thus |c_λ|≤2. On every vertical line the sum is O(exp(2|Re z|)) uniformly in height by the same spacing, using the removable value near zero. For P=∏P_j this proves the desired type bound with no B factor, and every node has at least its prescribed multiplicity.

Here are details of the local minimum estimate used for the interpolation contours. About each node λ choose a circle with radius between δ/4 and δ/2 on which |P|≥T^(−C). For each individual factor a point within a fixed distance of λ has modulus ≥1/2. Indeed choose a point on the imaginary axis at fixed large distance from all ordinates in that color by moving at most D units, and use the inverse-square tail. Use a disk about this point of fixed radius large enough that the whole unit neighborhood of λ fits in its inner quarter. The factor is bounded by an absolute constant on the disk. Jensen gives O(1) zeros in its inner three quarters. Factoring the zeros in an intermediate disk by disk Blaschke factors and using Harnack on the zero-free quotient gives the lower bound there in the unit neighborhood by a positive constant times a product of O(1) distances to zeros, each clipped at one. Explicitly the quotient is bounded above on the boundary and at least 1/2 at the center, so its logarithmic deficit from the upper bound is bounded on the inner half. Each distance on the requested circle is bounded below by the absolute difference of the two radii about λ. The integral of the negative log of a clipped radial difference over the fixed radius interval is bounded uniformly in the zero. Sum over all factors and average over radii. This yields the claimed circle simultaneously for their product, with a small perturbation allowed to avoid tangencies.

Let Γ be the oriented boundary of the union of all these disks, including boundary components of holes. Its length is O(T log T), |P(w)|≥T^(−C) there and Re w≤δ. Use

    A(z)=−(1/(2πi)) ∮_Γ exp(Bw) [1−P(z)/P(w)] dw/(w−z).

At w=z the quotient in the integrand has a removable singularity. The function is entire. Near a node Cauchy's formula gives the required jets, since the correction has factor P(z). The type bound follows by splitting |w−z|≥1 from the rest, where a derivative estimate by the unit-circle Cauchy formula suffices. Symmetrize with the reflected conjugate to make A real on real inputs. This argument imposes no spacing between different colors.

### T32b. A positive annihilator and the frequency cutoff

There is an even-in-time smoothing law with compact support and vertical decay exp(−c√|t|) in a bounded real strip, as in T15. Use one such law with smooth probability density g and g(0)>0, scaling or convolving with a short uniform if needed. Define

    H(z) = [1/(2π g(0))] ∫_{−T/4}^{T/4} ĝ(z−iu) du,
    ĝ(z)=∫ g(v) exp(−zv) dv.

Fourier inversion gives the infinite-range integral equal to one after normalization. Hence on |Re z|≤2, H=1+O(exp(−c'√T)) through |Im z|≤T/8 and |H|≪exp(−c'√|Im z|) above T/2. Throughout the strip H is bounded by a constant. Its inverse transform has support in that of g by the explicit integral. The product HA has a real signed inverse density supported in [−C log T,C log T] with supremum ≤exp(Bδ)T^C. Indeed on the imaginary axis it is integrable with that bound on the integral. Compact support follows by the elementary exponential-type Fourier theorem, or directly by moving the inversion line. For the latter, integrate the transform of g by parts twice for |Im z|>2T, gaining |Im z|^(−2) at cost O(T(1+|Re z|)² exp(C|Re z|)); use T32a and move to ±∞ outside the asserted support.

Next construct a positive probability with Laplace transform K vanishing at all Λ. For bounded ordinates, individually kill each conjugate pair −d±iγ by a positive two-point law at 0 and π/|γ|, using weights proportional to 1 and exp(−dπ/|γ|). There are only finitely many such bounded ordinates, all nonzero. For higher positive ordinates color again into O(log T) classes with gaps ≥D and reflect each class to include the negatives. Use the triangular probability density on [−1,1]. Multiply it in a class by

    1+Σ_{λ} c_λ exp(i Im λ v).

To impose zero transform at μ use the matrix with entries ∫ triangle(v) exp(−μv+i Im λ v)dv. The diagonal is ≥1 and the off-diagonal column sums are O(1/D²) from the squared hyperbolic sinc formula. The unperturbed transform vector has ℓ¹ norm O(1/D²) if the bounded ordinates through D were handled first. For large D the solution has coefficient sum in modulus below 1/2, and conjugate symmetry gives a real positive density after normalization. Convolution adds multiplicities. Its support radius is O(log T).

Convolve also with g and then with a uniform law on [−C₁ log T,C₁ log T] large enough that the resulting density equals 1/(2C₁ log T) on the entire support of the signed inverse of HA. Call its transform K. It still vanishes at the nodes. Throughout the fixed strip it is bounded by T^C exp(−c√|Im z|) by the smoothing law. Consequently

    J(z)=H(z)A(z)+D₀ K(z)

is the transform of a **nonnegative** density j supported in |v|≤C₂ log T, of supremum at most exp(Bδ) T^C, for some 0≤D₀≤exp(Bδ)T^C. These bounds allow increasing C. The function H(z)+exp(−Bz)J(z) vanishes to prescribed order at Λ.

### T32c. Norm saving for continuous omissions

Put L=log X, B=c₀L with a<c₀<b, and T=X^τ. Use the nonnegative omission density in log argument u

    w(u)=exp(Θu) j(u−B).

Its support lies inside [aL,bL] with fixed proportional margins if τ is sufficiently small. For the ideal history M(x)+∫w(u) M(x exp(−u))du the Mellin transform is P(s)/s times

    1+exp(−Bz)J(z) = [1−H(z)] + [H(z)+exp(−Bz)J(z)].

We record the analytic estimates to separate the two pieces. On any fixed line σ₂>Θ close to Θ, P(s)≪_η(2+|Im s|)^η by the zero-free disk argument in T30c. Thus the first piece has norm through X at most O(X^(σ₂−1/2)T^(−1/2+η)) by Mellin Plancherel and the low-frequency estimate on 1−H. For the second piece, above height 3T/4 on that same line its transform is exponentially small in √|Im s| up to factors exp(Bδ)T^C, so the tails are negligible even in absolute inversion.

Move the remaining segment to Re s=σ₁, joining at ±3T/4. All poles inside are canceled. On the segment after shifting the product is bounded by

    exp(B(Θ−σ₁+δ)) T^C.

For precision in this estimate, use disks of radius below min(σ₁−σ₀,δ)/4. Around any point of the shifted segment choose a radius in a fixed subinterval so |1/ζ|≤T^C on the circle. This follows by the radial averaging argument of T32a applied to ζ with O(log T) local zeros and polynomial upper bound, using 2+it as a base point away from zero as in Run 107 T8b. At bounded heights one may use (s−1)ζ(s) to remove its pole. The paired Euler correction is bounded. The variation of exp(−Bz) across a circle costs at most exp(Bδ/4); in the displayed bound use δ/2 instead of δ in T32a from the outset. By removability the maximum principle gives the bound throughout. On the joining segments the same argument gains exp(−c√T) from H and K. Thus inversion of this part has norm ≪X^(σ₁−1/2) exp(B(Θ−σ₁+δ)) T^C, allowing a factor T for integration. All parameter choices are independent of X.

### T32d. Integer realization and order of choices

Let κ be a fixed short-interval exponent from Run 107 T19c, decreased if needed. Choose h>0 less than min(aκ/3,aΘ/4). First make δ>0 sufficiently small and then τ>0 sufficiently small that

    c₀δ+Cτ < min( (1−c₀)(Θ−σ₁)/3, a(1−Θ)/3, h/8 ),

and the support has the margins above. Here C includes the fixed constants from the interpolation, smoothing and norm bounds after δ is fixed. Finally take σ₂−Θ positive and much smaller than τ and h. The two continuous estimates save a fixed power in norm over X^(Θ−1/2).

Partition the support into cells in u of width X^(−h) (extending the end cells to full width). Omit the nearest integer to half the mass of w in each cell in complete consecutive pairs. This is possible by the same prime count as T16c: there are ≫exp(u)X^(−h)/L primes per cell, at most two boundary partners lost, and the density is at most exp(Θu) X^(c₀δ+Cτ). All omitted primes exceed √X. The extension M plus these prime dilations therefore agrees with the actual prefix through X.

On σ₂ the rounding of each count costs a constant times exp(−σ₂u) in multiplier, giving norm error ≪X^(σ₂−1/2) L X^(h−aσ₂). Moving the individual shifts inside cells costs at most

    O_η(X^(σ₂−1/2) X^(−h(1/2−η)) ∫ w(u) exp(−σ₂u)du)

by the translation estimate in T30d (couple the common mass first). The integral is O(L X^(c₀δ+Cτ)). Both errors save a power. This proves T32.

**Scope.** The room a(1−Θ) for realizing the weights as actual primes is used essentially in this construction. The case Θ=1 is not covered. Nor does a saving for a prefix imply one for the completed matching. In fact Foundations (16) shows that processing the omitted pairs must then have negative total normalized overlap of order log X.

## T33. Long short intervals for the ordinary Möbius function

The endpoint Θ=1 in T32 requires a different construction. The inputs for this section are Run 107 TWO T21 and THREE T11a. We detail the interval argument because the available prime capacity depends on a **power** of the cutoff in the relative length.

For each fixed D there is κ>0 such that

    |Σ_{x<n≤x+h} μ(n)| ≪_D h/log^D x,       x^(1−κ)≤h≤x.

**Twisted estimate.** For any fixed c>0 and A>0 we first have

    Σ_{n≤N} μ(n)n^(it) ≪ N/log^A x       (x^c≤N≤4x, |t|≤x^η)

for sufficiently small fixed η>0. Put H=x^(2η), d=c₁ log log H/log H with c₁ sufficiently small. Run 107 TWO T21 gives a zero-free strip of width 10d at heights through 2H, with the bounded-height part covered by the zero-free line. The reciprocal is bounded by a fixed power of log H for σ≥1−d there. Indeed use disks about 1+2d+iv of radius 4d. For |v|≥2 the Euler sum through (3H)² gives log modulus ≤O(log log H), and at the center the Euler logarithm has the same absolute bound. Apply Borel–Carathéodory to log ζ on the inner radius 3d. At small heights use removability of the reciprocal at 1. Truncated Perron at a half-integer with real part 1+1/log x and height H for 1/ζ(s−it) costs O(1+N log² x/H) by summing the reciprocal log distances near N and using absolute convergence away from it. Move to 1−d. The vertical costs O(N^(1−d) log^C H), and horizontals O(N log^C H/H). Small enough η gives the stated saving.

**Convolution split.** Let Y=(2x)^(1/3), m(n)=μ(n)1_{n≤Y}, and let 1 denote the constant arithmetic function. Through 2x,

    μ=3m−3 m*m*1 + m*m*m*1*1

by expanding (δ₁−m*1) cubed, which has support above 2x. Here * denotes Dirichlet convolution. The first term vanishes on the interval. The second is bounded using the main term h(Σ m(n)/n)² and floor cost O(Y²). The harmonic sum is smaller than any fixed inverse power of log x by T11a and partial summation at 1.

For the last term partition the three m variables into dyadic intervals ending at Y, with O(log³ x) boxes. In boxes whose product of upper endpoints is at most x^(1−δ), δ=1/12, use the divisor hyperbola estimate on the two free variables. For r the product of the three m indices, the main term is

    (h/r)(log x−log r+2γ_E−1) + ((x+h)/r) log(1+h/x),

and error O(√(x/r)). The total error is O(x^(1−δ/2) log³ x) by bounding each dyadic box separately. Extend the main term to all boxes. The unrestricted harmonic sums give arbitrary log savings as above, since even the log-weighted terms contain two unweighted harmonic sums. The extra main terms subtracted on the large boxes likewise have arbitrary savings since all three m variables there have size ≫x^(1/3−δ), and partial summation applies on each interval.

For the actual large boxes apply truncated Perron on σ=1+1/log x to the three finite m polynomials and two free sums truncated at 2x. Use height x^η from the twisted estimate with c=1/5, taking η small enough below 1/5. The difference kernel has modulus O(h) including x^σ, since it is the integral of t^(s−1) from x to x+h. The free sums cost O(log² x) together. One m polynomial costs O(log^(−A) x) by the twisted estimate. Each other polynomial has squared integral O(1) through this height by the length-plus-height mean value inequality, or directly by diagonal O(x^η/N) and off-diagonal O(log N) for a box at N, the latter logarithmic loss also sufficing. The truncation error is O_ε(x^(1−η+ε)) per box for any ε>0: take half-integer endpoints, bound coefficients near x by the five-fold divisor function ≪_ε x^ε, and use absolute harmonic sums elsewhere. Endpoint adjustments cost at most this error. Taking A large and then κ sufficiently small proves the interval estimate.

## T34. Realizing a suppressing prefix when Θ=1

In fact the construction below saves a fixed power from the trivial energy scale X without any assumption on Θ. Fix 1/2<a<b<1 and choose a<c<d<b. Write Y=X^c, Z=X^d and L=log X. First work with the ordinary summatory Möbius function M₀. The result transfers to any complete pairing by the absolutely converging correction at exponent one, as detailed below for consecutive pairs.

### T34a. An exact delayed correction

Define q(n)=μ(n) through Y, then q(n)=r on Y<n≤2Y, zero afterwards. Choose r so Σ q(n)/n=0. T11a gives r=O_D(L^(−D)) for every D. Define j=1*q−δ₁. Then j vanishes through Y, and

    M₀(x)+Σ_n j(n)M₀(x/n)=Σ_{n≤x}q(n),      |Σ_{n≤v} j(n)|≪Y.

The second assertion follows by expanding the floors and using the zero harmonic sum. Spread each delay log n uniformly forward over [log n,log n+h], with h=X^(−η), η>0 sufficiently small. The resulting signed density is

    J(u)=h^(−1) Σ_{exp(u−h)<n≤exp u} j(n).

For log Y≤u≤log X one has |J(u)|≪exp(u)L^(−6). Indeed put t=exp u, split q at X^(c/3), and count multiples. Smaller indices give the length times their harmonic sum plus O(X^(c/3)), negligible by T11a. For larger indices sum over the complementary factor m≤t/X^(c/3). The q indices lie in (t exp(−h)/m,t/m], intersected with the two defining ranges. For μ the interval estimate T33 gives O((ht/m)L^(−9)) uniformly, including intersections: a shorter end fragment is a difference of two intervals with lengths between one and three times the original length by extending to the left. Take η<cκ/4. The constant r part gives the same bound by elementary counting. Summing over m proves the claim. One also has |J(u)|≪Y/h everywhere by the prefix floor bound.

With τ_u f(x)=f(x exp(−u)), the exact identity above gives

    M₀(x)+∫ J(u) τ_u M₀(x)du = O(Y+hx+1).

Indeed averaging all delays including the original term gives the averaged q prefix, and restoring the original term costs at most hx+1.

### T34b. Making the correction positive

Use the positive kernel from peer ONE's causal-kernel note (see ../ONE/outbox.jsonl). For v≥0 put

    k(v)=Σ_{m≤exp v}(1−v+log m),       k(v)=0 for v<0.

Then 1−log 2≤k(v)≪1+v. At the left limit before each new integer the minima increase by 1−N log(1+1/N)>0, starting at 1−log 2. The upper bound follows by integral comparison for log(N!). The kernel has transform ζ(s)(s−1)/s², and

    ∫ k(u) τ_u M₀(x)du = log x − (log x)²/2    (x≥1)

by ordinary divisor cancellation. Convolve k in the real additive variable with exp(v)L^(−3) on [log Y−2,log Z], zero elsewhere, obtaining K. On [log Y,log Z] it is ≫exp(u)L^(−3) by the last unit interval and O(exp(u)L^(−3)) by the kernel bound. It is everywhere nonnegative. Its action on M₀ through X costs O(Z) by the displayed identity.

Truncate the two tails at **different** endpoints. Choose d<d′<b and Z′=X^d′. Put

    w=J 1_{u≤log Z} + K 1_{u≤log Z′}.

This is nonnegative for large X, supported in [log Y−2,log Z′] and ≪exp(u)L^(−3). The discarded J tail costs O(xY/(hZ)). The discarded K tail costs O(xZ(1+L)/Z′) from K(log Z+v)≪Z(1+v)L^(−3). The distinction matters: cutting K at log Z where the feeding density ends would give only logarithmic saving by this argument.

### T34c. Whole pair conversion

Choose η also below (d−c)/2. All the preceding errors are O(X^(1−ε₀)) for some fixed ε₀>0 on x≤X. Divide the support into cells of width X^(−h₀) for small h₀>0. Implement w by omitting complete consecutive pairs, rounding half the integrated cell mass to the nearest integer. The same short-interval prime count as T16c applies since h₀ can be arbitrarily small. The available prime mass exceeds the requested one by order L². There are O(L X^h₀) cells, so rounding errors in the output cost O(xL X^h₀/Y). The shift within each cell costs O(X^(−h₀)x+Z′) by the integer variation bound |M₀(t)−M₀(t exp(−h))|≤ht+1, summing against w. Decrease ε₀ if needed. The resulting ordinary history

    F(x)=M₀(x)+Σ_{omitted primes p} M₀(x/p)

satisfies |F(x)|≪min(x,X^(1−ε₀)) for x≤X, since the total harmonic cost of the omissions is bounded. Hence ‖F‖²≪X^(1−ε₀). This norm inference uses the trivial x bound on the initial part of the integral.

For the paired history the same linear combination applies to M through X, as all omitted members exceed √X. This is obtained from F by convolution with the coefficients of h_P=Pζ. For every fixed σ>1/2 the absolute coefficient sum weighted by n^(−σ) is bounded uniformly by the local comparison (finite 2,3 factors and O(p^(−2σ)) per pair). In particular for σ close to 1,

    |V(x)|≪x^σ X^((1−ε₀)(1−σ)),

by interpolation of the two F bounds. Together with |V(x)|≤x this gives E_X(V)≪X^(1−ε₁) for some ε₁>0, by splitting at X^(1−ε₀). This proves the required saving when Θ=1.

## T35. An arithmetic criterion using only the last overlap block

Fix, for example, a=2/3 and b=3/4. Use the consecutive matching. Among all subsets of pairs entirely contained in [X^a,X^b], process the complement first and the selected subset last. Let

    R(X)=log E_X(M)−min_{subsets} log E_X(V).

Empty selection is allowed. Equivalently take the maximum negative of twice the total normalized overlap in the final block, up to O(1) uniformly. Indeed the quadratic remainder in Foundations (15) sums to O(Σ_{X^a≤p≤X^b}1/p)=O(1), regardless of order. Then

* On RH, R(X)=o(log X) by the completed energy exponent and the additive floor one.
* If RH fails, R(X)≥c log X at **every** sufficiently large X for some c>0. For Θ<1 use T32. For Θ=1 use T34.

Thus it suffices to bound the negative overlap in **every possible terminal subset of this one fixed band** by o(log X) along any unbounded sequence. The band can be any fixed 1/2<a<b<1. No pairs outside it need be varied. The independent bound on that finite family remains open. The terminal optimization does not change the completed history.

## T36. Convex reduction with an absolute rounding error tending to zero

For the terminal band of T35 set v_i=(D_p+D_q)M on [1,X]. A subset of omitted pairs gives exactly M+Σ x_i v_i with x_i∈{0,1}. Allow x_i∈[0,1]. Every such vector admits simultaneous rounding with error in the output norm at most

    2 X^(1/2−a).

For consecutive pairs round cumulative sums in their order to nearest integers and difference. More generally sort the pairs once by smaller and once by larger member. A zero-one vector can be chosen with each cumulative sum in **both** orders lying between the floor and ceiling of its fractional value. To prove this use a flow network of two chains with a unit-capacity link per pair. Feed total mass into the final node of the first chain, move it backwards, sending x_i across the corresponding link at each position. In the second chain move forward and collect all mass at the end. The chain arcs carry exactly the prefix sums in the respective orders. Connect the end back to the start, bound it and each chain arc by floor and ceiling, and use integral circulation. The fractional circulation is feasible, and integer bounds give an integral circulation by ordinary flow integrality.

In either list the weighted error at t is at most the variation of M(t/p) extended to zero at the end of the list by Abel summation. That variation is ≤t/X^a since each original jump has modulus ≤1. The two errors add to ≤2t/X^a. Squaring and integrating proves the claim. This works for the pairs actually inside the band even when the matching varies.

Consequently the minimum augmented norm (square root of the energy including one) over subsets differs from the convex minimum by o(1), with the same bound on the difference because adjoining a constant coordinate preserves distances. Their logs differ by o(1). If D_X denotes the minimum unaugmented norm, its convex version is exactly

    max_{‖w‖≤1} [⟨w,M⟩ + Σ_i min(0,⟨w,v_i⟩)].

Indeed the nearest point of the convex image supplies a supporting unit vector, or choose zero when the distance vanishes. In particular T35 needs only one positive semidefinite box-constrained quadratic minimization per X. Its Gram matrix is rational at integral X.

## T37. A single construction without any spectral inputs

The interpolation in T32 can be replaced by the following arithmetic proof. It also covers Θ=1. This version uses the short-interval estimate T33 and a bounded polynomial kernel. Its final finite tests have no zero-dependent inputs.

### T37a. Bounded positive divisor kernel

For x≥1 put N=⌊x⌋ and

    k₀(log x)=Σ_{m≤x} (−1+4m/x−3m²/x²)
             =N[(N+1)/2−(x−N−1)²]/x².

Set k₀=0 on negative arguments. This is nonnegative and at most one. For x≥2 it is at least 1/9, since N(N−1)/(2(N+1)²)≥1/9. For the ordinary M₀ the log convolution satisfies

    ∫ k₀(u) M₀(x exp(−u))du = ∫₀^log x (−1+4exp(−t)−3exp(−2t))dt.

This follows by expanding and summing Σ_{d|n}μ(d), giving only n=1. The identity costs O(1+log x), even though k₀ is bounded below.

### T37b. A short signed density

Fix 1/2<a<c<d′<b<1. As in T34 put Y=X^c, take q and j there, and let h=X^(−η), Z=X^(c+2η), with positive η small enough that c+2η<d′. Smooth j in **multiplicative** coordinates by density φ(t)dt on 0≤t≤1 with φ proportional to t^m(1−t)^m, m an integer >10/η. That is, each log n is shifted by log(1+ht). Write J(log x) for the smoothed signed density per unit log x. For clarity,

    J(log x)=Σ_n j(n) [x/(nh)] φ((x/n−1)/h),

where φ is zero outside [0,1]. Three separate bounds are useful.

* Supremum over Y≤x≤X of |J(log x)|/x is O(L^(−6)), L=log X. Use T34a's interval argument and partial summation. For all subintervals of [x/(1+h),x] the same estimate for the unsmoothed signed count is O(hx L^(−6)), using the endpoint-fragment argument in T34a. The weight has variation O_m(1/h). A power saving in relative width from T33 is used only for this capacity bound.
* For every ε>0 and Y≤x≤Z, |J(log x)|≪_ε X^(cΘ+3η+ε). Indeed |Σ_{n≤v}q(n)|≪_ε Y^(Θ+ε) uniformly by the ordinary completed estimate and partial summation for the harmonic tail (at Θ=1 the trivial bound suffices). In expanding 1*q, terms with complementary factor m₁≤2x/Y therefore cost O_ε(X^(2η) Y^(Θ+ε)) in any unsmoothed subinterval. For m₁>2x/Y the same estimate cannot simply be summed. Instead use the exact identity 1*μ=δ₁ to replace q by q−μ, which is supported on n>Y. Then **only** m₁≤x/Y occur. The ordinary M₀ bound through x gives Σ_{n≤x/m₁}(q−μ)(n)≪_ε (x/m₁)^(Θ+ε). Its sum is ≪_ε x Y^(Θ−1+ε) L for Θ≤1. Partial summation completes the bound.
* For Z≤x≤X, |J(log x)|≪X^(−2). Write the density as Σ_{n≤2Y}q(n) Σ_{k≥1} W(kn/x), W(t)=φ((1/t−1)/h)/(ht). Its integral is independent of n, so the main terms x/n times that integral cancel exactly. Euler summation with m integrations gives error per n at most C_m(n/x)^(m−1) h^(−m) since the support length is O(h) and the m-th derivative has L¹ norm O_m(h^(−m)). The extension by zero has the required vanishing lower derivatives. As x/n≥X^(2η)/2 and m>10/η the summed error has the claimed saving.

The second bound can equivalently be obtained from the replacement q−μ at the outset. This replacement is important for the exponent in the early part of the band.

### T37c. Positive completion

Define Λ=40 sup_{Y≤x≤Z} |J(log x)|/x. For y_i=2^i Y/4, i≥0 with y_i≤Z, set

    K(u)=Λ Σ_i y_i k₀(u−log y_i).
    w(u)=J(u)1_{u≤log Z}+K(u)1_{u≤d′L}.

For Y≤x≤Z some y_i satisfies 2≤x/y_i≤4, so K(log x)≥Λx/36. Hence w≥0, supported inside the permitted band for large X. By T37b it satisfies

    w(log x)≪x L^(−6),     sup w ≤ X^(cΘ+5η+o(1)).

The same second bound holds for the untruncated K by the geometric sum. This density is computed from μ, divisor summation and elementary parameters only.

### T37d. Norm and rounding

Suppose Θ>1/2. Choose η sufficiently small as specified below. For the ordinary history use the norm on [1,X] with dt/t². The smoothed correction I+J applied to M₀ equals the smoothed q prefix plus M₀ minus its own smoothing, by T34a's exact convolution. The q prefix has norm ≤X^(c(Θ−1/2)+o(1)), by its ordinary bound up to 2Y and constant value beyond. The smoothing of it has no larger norm. For each fixed σ>Θ, the transform of M₀ is 1/(sζ(s)) with reciprocal ≪_ε (2+|Im s|)^ε on that line by the zero-free disk bound of T30c (absolute convergence suffices above one). Thus the difference from smoothing costs

    ≪ X^(σ−1/2) h^(1/2−ε)

by the translation estimate in T30d. Dropping the J tail costs O(X^(−2) L ‖M₀‖). By T37a the untruncated K action is bounded by O((1+L)ΛZ) and vanishes before Y/4, so its norm is at most X^(c(Θ−1/2)+5η+o(1)). Removing the K tail costs at most

    X^(σ−1/2+cΘ+5η−d′σ+o(1))

by integrating the translation cost exp(−σu) in the σ-weighted norm of M₀.

Choose a fixed small h₀>0 for the prime count in T32d with h₀<a/8. On cells of width X^(−h₀) realize half the integrated density in rounded complete consecutive pairs. The first density bound gives capacity. For counts use cumulative rounding (nearest cumulative half-mass, followed by differences), or round each cell separately. The latter costs at most X^(σ−1/2+h₀−aσ+o(1)) in norm. Shifts inside cells cost at most

    X^(σ−1/2−h₀(1/2−ε)+5η+o(1)),

since the total mass weighted by exp(−σu) is at most X^(5η+o(1)). Take for example 5η below one quarter of each of (1−c)(Θ−1/2), (d′−c)Θ and h₀/4, subject also to the interval estimate, and then σ−Θ sufficiently small compared with η. All terms save a fixed power over X^(Θ−1/2).

To transfer the norm saving to M convolve the ordinary output with the coefficients of h_P as in T34c. On the finite interval the norm multiplier is at most X^ε Σ |h_P[n]| n^(−1/2−ε) for each fixed ε>0. Choose ε below the saving. No cross-products of the omitted primes fit through X. This proves the same saving for the actual paired prefix.

### T37e. Removing parameter choices

For integer cutoffs test reciprocal integer values of η and h₀ with denominators through the binary length of X, retaining those with the support inside the band. Discard recipes with insufficient primes and include the empty selection. At most O(log² X) candidates are needed. This use of a growing list includes some fixed successful parameters eventually for every Θ>1/2; the list never needs Θ. For an arithmetic prescription one can take rational a,c,d′,b and choose m=⌈11/η⌉. The supremum defining Λ involves finitely many polynomial pieces in x with algebraic endpoints. Cell masses can be integrated termwise with rational functions and logs, using absolute error ≤1/10 per cell before nearest-integer rounding. Choose cells in ordinary ratio 1+X^(−h₀) rather than exact log width. The same proof permits an extra bounded rounding error per cell. These are existence and comparison statements; the number of candidates does not count the arithmetic needed to construct each one.

Thus in T35 the minimum can even be taken over this prescribed small family. The terminal overlap criterion is unchanged.

## T38. Minimum count for a terminal energy reduction

Use the consecutive band of T35. Suppose Θ>1/2. The **minimum number of omitted pairs reducing completed energy by at least a factor of two** is X^(aΘ+o(1)) at every large cutoff. In fact for any fixed d<aΘ, all selections of ≤X^d pairs change the norm by a power-small relative amount. For every d>aΘ some selection with ≤X^d pairs saves a fixed power in energy.

For the lower bound each pair costs in norm at most

    2 X^(−a/2) ‖M‖_[1,X^(1−a)] ≤ X^(Θ−1/2−aΘ+o(1)).

Compare the sum with the completed norm. For the upper bound take c sufficiently close to a and η sufficiently small in T37. Its total density mass is ≤X^(cΘ+5η+o(1)). Use cumulative rounding of the cell counts to keep the total error bounded. Then cΘ+5η<d. This proves both sides. In particular power savings are possible well below the full band size even in the endpoint case Θ=1.

## T39. Initial segments and a two-cutoff test

Write E_all(X) for the minimum over all terminal subsets, E_init(X) for the minimum over **initial segments** of the eligible pairs sorted by their smaller prime, including the empty segment. Use consecutive pairs, fixed 1/2<a<b<1. Then RH is equivalent to

    max_{j=r,r+1} log(E_init(2^j)/E_all(2^j)) / r → 0

along some unbounded sequence of r. On RH the whole sequence tends to zero. Off RH every sufficiently late adjacent pair of dyadic cutoffs includes one where the initial-segment restriction costs a fixed power. This result connects a finite optimizer pattern to the arithmetic question. The missing estimate is that the restriction costs only a subpower along such adjacent pairs.

### T39a. Why long initial segments cannot suppress the dominant exponent

Assume Θ>1/2. Consider any sequence of initial omissions with a fixed power saving from the completed exponent. Write Y=X^a and let Z be the last prime omitted. Passing to subsequences, log Z/log X→c∈[a,b]. If Z/Y stays bounded away from one, pass again so Y/Z→l<1. For each fixed zero ρ with real part β close to Θ,

    Σ_{omitted primes} p^(−ρ) ∼ (Z^(1−ρ)/log Z) ∫_l^1 u^(−ρ) du.

This is partial summation and the prime number theorem, with at most two endpoint terms, and the integral is nonzero since β<1. The same convergence of the normalized multiplier and its derivatives holds on compacta of Re s<1 by truncating the lower tail, using the elementary upper prime count to dominate the integral with fixed log powers. More explicitly split at √Z then sum the upper dyadic intervals with the convergent geometric weights for Re s≤1−ε. On a fixed σ₀<β the unnormalized sum is O(Z^(1−σ₀)). In the T29a filter the pole therefore contributes at least X^(β+c(1−β)−o(1)) to the primitive of V, where the harmless minus o accounts for the varying Z and log factors. The shifted line is smaller by a power since c<1. But the assumed energy bound gives |CV|≤√X ‖V‖≤X^(Θ−ε) for some ε>0. Taking β close enough is a contradiction, including Θ=1.

Thus Z/Y→1, and the T29a narrow-band proof applies (only o(1) relative width is needed). It forces n=X^(aΘ+o(1)), attainment of the edge and, as in T30a, a gap below it. T30b applies along the given sequence without requiring existence at every X for its jet argument. Thus every edge zero is simple and for each edge ordinate

    exp(iγ a log X) → −1.

### T39b. Adjacent powers

If the displayed ratio condition held off RH, T35 would give a fixed power saving by initial segments at both cutoffs. At one fixed edge ordinate, division of the two phase limits would give exp(iγa log 2)=1. Then every dyadic value has phase +1, contradicting the same limit. Conversely the energy floor and completed upper bound give the assertion on RH. The same proof works with powers of any fixed integer base greater than one. Exact optimality of initial segments at infinitely many adjacent pairs would suffice.

## T40. What a mean-square trigonometric approximation would predict

This separate implication uses the B² hypothesis discussed by ONE (peer notes on finite approximations). For a fixed consecutive completion write f(v)=exp(−v/2)M(exp v), v≥0, zero before zero. Assume that f is approximable in the seminorm limsup_{L→∞}(L^(−1)∫₀^L |·|²)^(1/2) by real finite trigonometric sums of mean zero, and has positive squared mean c. The following formulas concern this hypothesis only. It itself implies RH by the completed energy exponent.

Let C(t) be the limiting mean correlation of f with its shift by t. It is the uniformly convergent sum of the mode energies times their phases. For the band of T39,

    E_all(X)/E_X(M) → a,
    E_init(X)/E_X(M) = 1−(1−a) [max(0,−C(a log X)/c)]² + o(1).

Thus the observed exact equality of the two optima cannot persist on all late adjacent dyadic cutoffs under this hypothesis either. T39 concerns only equality of **exponents**, allowing a constant ratio.

**Proof for arbitrary subsets.** Use the real mean-square Hilbert space of the trigonometric approximants, identifying translates by their Fourier coordinates. Its shift action is unitary and the orbit of f is precompact by approximation. The closed positive cone of the translates contains −f. Otherwise a separating functional gives a real nonnegative correlation with translates which is strictly positive at zero. The correlation is a uniform limit of finite sums by Cauchy–Schwarz and has zero mean. This is impossible: a positive value gives a positive interval recurring with bounded gaps, by finite phase approximation and compactness. For the same reason, for each tolerance the set of shifts h with ‖f(·−h)−f‖ in this Hilbert space below tolerance has bounded gaps.

Choose a finite positive combination approximating −f and then a common return time translating its finitely many delays to [a log X+1,a log X+C₀] with arbitrarily small additional error. At delay u realize coefficient w by omitting nearest w exp(u/2)/2 consecutive pairs near exp u, in a relative interval tending to zero slowly. The prime number theorem permits these choices, combining repeated delays. In log coordinates the effect is exactly a sum of translates of f with coefficients p^(−1/2). On the terminal portion of the time interval, beyond the largest delay, the mean-square approximation by trigonometric sums is uniform for these translations: the squared error integral for each is bounded by the initial error integral through log X. For any fixed finite trigonometric sum its mean-square integrals on intervals of length tending to infinity converge uniformly in translation by direct integration. Thus the normalized error on the terminal portion is arbitrarily small. Between the first and last delays the interval has bounded length and contributes o(log X) by the existence of the original mean and boundedness of f on fixed initial intervals. Before the first delay the history is unchanged. This proves the first formula, the lower bound following from the unchanged initial interval.

**Proof for initial segments.** Put Y=X^a and L=log X. An initial omission of n pairs with energy no greater than the completed energy must have n=O(√(YL)). Indeed at v between 2.2Y and 3Y every omitted member below 2Y contributes one, and further members contribute nonnegatively. If the segment reaches beyond 2Y this alone gives shifted norm ≫√Y/log Y, impossible by the triangle inequality. Otherwise it gives ≫n/√Y. Thus all omitted primes have relative distance o(1) from Y by the prime number theorem. On times after the last delay the normalized sum of their translates divided by its positive coefficient sum differs in mean-square from f(v−aL) by o(1), uniformly by finite approximation. Its squared norm there divided by L tends to (1−a)c>0, so the coefficient sum must actually stay bounded. On the short initial transition the original mass is o(L), and shifted mass is o(L) by bounded coefficients. Hence for coefficient sum w the energy ratio is

    1+(1−a)(w²+2w C(aL)/c)+o(1).

Every bounded w≥0 is approximable by initial pairs since the mesh tends to zero. Minimizing gives the formula.

If the ratios of the two optima tended to one along adjacent powers then C(a log X)/c would tend to −1 at both positions. At any fixed mode of positive energy the cosine would have to tend to −1 too. The argument of T39b rules this out. No linear independence of ordinates is used.

## T41. Finite minimization over the terminal band

At X=2^r, a=2/3 and b=3/4, use consecutive pairs beginning at 5,7, and include a pair exactly when p³≥X² and q⁴≤X³. Test every admissible subset by a certified minimum, without assuming a contiguous answer.

### T41a. Two tangents suffice in the ordered cases

Write V_k=M+Σ_{i≤k}v_i for the first k omissions and g_i(k)=⟨V_k,v_i⟩. At k let A be the maximum g inside and B the minimum outside. At k+1 call these C and D respectively. If

    A<0,    B>A,    D>0,    D>C,

then the unique minimizer among sets of size at most k is the first k, and among sizes at least k+1 it is the first k+1. Indeed the convex tangent gives at least 2(B−A) per exchange plus −2A per extra removal in the first comparison, and at least 2(D−C) per exchange plus 2D per extra addition in the second. Compare the two remaining energies directly. The test is sufficient. No monotonicity in k of any gradient component is required.

All solvers replace 1/t by ⌊B₀/t⌋/B₀ with an integer scale B₀. The weights are nonnegative differences so every tangent inequality remains valid for this approximant. The uniform error per vertex is at most 3X²/B₀ by summation by parts: jumps in a true omitted history have modulus at most one, so the sum of the absolute jumps of its square plus the endpoint term is below 3X². The large scan compares both tangent margins and the final two energies allowing for that error at both vertices. A failure of this sufficient certificate makes no assertion about the optimizer.

### T41b. Certified values

The last column is the floor of 10⁹ times completed energy divided by the least energy. The inputs are unscaled energies including the additive one. Index count refers to omitted **pairs**. The optimizer is unique in every row. In rows 12 through 16 it is not an initial segment. In rows 10 and 11 all eligible pairs are omitted. In rows 17 through 37 it is exactly the first listed number of pairs.

| r | eligible | omitted | floor of scaled ratio |
|---:|---:|---:|---:|
|10|8|8|1441425506|
|11|12|12|1367559355|
|12|21|19|1270728645|
|13|34|21|1166530717|
|14|55|20|1101383026|
|15|94|19|1067538059|
|16|153|15|1052965844|
|17|255|14|1057212551|
|18|414|16|1062965966|
|19|684|20|1072773736|
|20|1123|25|1079296612|
|21|1850|31|1085221751|
|22|3045|38|1086017361|
|23|5014|45|1084394219|
|24|8229|53|1078645078|
|25|13537|60|1069992001|
|26|22263|69|1061132363|
|27|36621|78|1051069902|
|28|60261|86|1041337614|
|29|99143|94|1031796200|
|30|163233|101|1023824101|
|31|268735|105|1016787734|
|32|442572|109|1011530135|
|33|729030|107|1007098833|
|34|1201214|102|1004156386|
|35|1979442|91|1002106051|
|36|3262840|74|1000875540|
|37|5379449|44|1000199461|

### T41c. Computation, controls and corrections

* terminal.py uses Run 107 THREE samcalc_v3_0.py prime and Möbius sieves, with direct paired trit generation checked through r=12 and the selected histories and exact inner products through r=14. For r=10,…,20 it assembled the Gram matrix of the terminal shifts from their jumps. With B₀=2^160 and fractional loads in units of 2^(−40) it used box descent and cumulative rounding, testing all subsets explicitly at r=10,11. terminal.tsv and box{r}.json retain the bounds, initial candidates and loads. The original upper estimate 3X²/B₀ was not needed there, as X³/B₀ was used conservatively.
* certify.py uses tangent lower bounds with fixed indices and branches on remaining choices. For gradient half-vector g at a fractional point z, the free box minimum of the tangent is F(z)−2Σ g_i(z_i−1_{g_i<0}). A coordinate fixed against its minimizing sign costs an additional 2|g_i|. All forcing decisions from the same tangent use that same gradient. An initial implementation applied changes before snapshotting the signs, failed the incumbent check at r=13 and was replaced (certify_bug.py, certify_bug.log). The corrected run certified every row through 20 and improved the original descent candidates at r=15,16. See certify.log and cert{r}.json. At r=16 the proof used 14937 nodes and 664 leaves.
* The installed Duck menu has no large terminal-subset solver or streaming paired sieve. The independent C++ check band_oracle.cpp with largebox.py uses B₀=2^92, sparse Gram columns and a second integer branch search. It reproduced every winner and checked energies against the preceding solver through r=20, then certified through r=27 (largebox.log, next.log, large{r}.json). At r=28 its 300000-node computation cap was reached. The cap concerns that algorithm alone.
* rankcheck.py suggested the two-tangent shortcut. scan.cpp implements it with B₀=2^116 and segmented sieving. The first draft omitted initialization of the empty suffix array and crashed before producing a row (scan_bug.cpp). Initializing it before the first query corrected this. The independent scan reproduced all overlapping winners and enclosed energies at r=17,…,27 and resolved r=28 directly. Compile with g++ -O3 -std=c++17 -ftrapv scan.cpp -o scan and run ./scan r (replace r by the exponent). scan.log and scan35.log through scan37.log retain the integer energies, gradients, extremizing indices and certificate flags. The scan uses the identity that a number through X has at most one prime factor above √X, so a jump involving an eligible prime identifies its column uniquely.
* At r=20 the preliminary continuous lower and rounded upper energy bounds were passed to Duck as gainLOW.json and gainHIGH.json. GEN5_LOG_EVALUATE at 192 bits returned COMPLETED for THREE108_BOXLOW and THREE108_BOXHIGH, with no control_outcome. They enclose the optimal logarithmic gain between 0.0763095444 and 0.0763154835. gainLOW.return and gainHIGH.return contain the rationals and receipt hashes. An initial JSON reader rejected the two lines appended by the show wrapper. Reading the first JSON object recovered both returns. The later integer certificate is narrower.

These observations concern a finite range of cutoffs. T39 uses arbitrarily late pairs; T40 explains why numerical equality is stronger than the comparison of exponents there.

## T42. A subpower batch with a factor-four law per interaction order

The previous terminal tests varied a fixed band of primes above √X. Here the batch moves below that boundary. Many omitted primes can occur in a single product. The number of designated pairs is X^o(1), and the recipes use the ordinary paired arithmetic history of Foundations §8. The response is uniform for a fresh matching at each cutoff.

For large X let

    K=⌊(log log X)^(1/8)⌋,    Y=X^(1/(K+1/2)),    n=⌊Y^(1/2+1/K)⌋.

Among pairs starting at Y<p≤3Y, bin log p and log min(q,X) separately in intervals of width Y^(−1/8). Take n pairs from a most populated double cell. Enough exist: at least π(3Y)/2−π(Y)−O(1) pairs start in this band, and the number of cells is O(Y^(1/4) log² X). Only q≤X affects arithmetic, so a partner beyond X is a zero operator. In the last cell the dilation at X itself also acts as zero in the integral norm. Let V_S be the prefix omitting just the pairs of a subset S of this batch. Let F(t) be its expected augmented energy when each batch pair is omitted independently with probability t.

Define the rational ratio

    R_X=∫₀¹ F(t)dt / ∫₀^(1/2) F(t)dt.

Then uniformly over these choices,

    on RH     R_X ∼ 2 · 4^K,
    off RH    log R_X = o(K).

Thus the one comparison R_X>2^K eventually, or at arbitrarily large cutoffs, is equivalent to RH. This uses no randomness in the final value. In particular the behavior reverses direction relative to the completed energy exponent: growth of the normalized response detects the critical line.

### T42a. Exact finite forms

In the coefficient expansion of the prefix sum, an admissible integer m with coefficient f(m) in M survives iff none of the batch pairs it uses is omitted. For each pair of integers m,l in the square of the sum put j equal to the number of distinct batch pairs used by their union. Its expected factor is (1−t)^j. Therefore the weights in numerator and denominator are

    1/(j+1),          (1−2^(−j−1))/(j+1),

respectively. This second weight is for **omission** probability t; using the integral of t^j instead would correspond to inclusion probability. The common signed coefficient is f(m)f(l)(1/max(m,l)−1/X) for m,l≤X. Add 1 and 1/2 for the two constant terms. This is one exact sum for each integral, with no sampling over subsets. The apparent near equality of large-j weights does not bound the quotient because the coefficients have signs.

A second expression uses deletion rather than survival. On [1,X] we have exactly

    V_S=∏_{i∈S}(I−A_i)^(−1) M
       =Σ_{j=0}^K Σ_{i₁≤…≤i_j in S} A_{i₁}…A_{i_j} M.

Products of K+1 shifts exceed X. In the square of this expansion a term with j distinct combined indices now receives weights 1/(1+j) and 2^(−1−j)/(1+j). Both formulas give polynomials F of degree ≤2K.

### T42b. Critical norm control and coherence

We give the needed quantitative consequence of Foundations §10. Under RH, with d=(log log X)^(−1/2) and σ=1/2+d, the squared integral of |P(s)/s| along σ is at most X^o(d). The part above height H=Y^(1/16) is O(H^(−1/2)). To verify this, apply the disk and three-lines argument of §10 to log((s−1)ζ(s)/s) using left boundary 1/2+d/2. Borel–Carathéodory costs O(1/d) on the left, and the Gaussian localization there gives O(d^(−1)log(2+|t|)). At 2 the bound is absolute. Interpolation on σ gives

    |log((s−1)ζ(s)/s)| ≪ d^(−1) (log(2+|t|))^(1−c d)

for some c>0. The paired Euler correction costs at most exp(O(1/d)) by absolute comparison. At |t|≥H the log bound is o(log |t|) uniformly since d log log H≫√(log log X). Below H it is o(d log X). This proves the two assertions, in particular ‖M‖≤X^(d+o(d)) by Mellin Plancherel. This reasoning uses paired arithmetic only through the uniform Euler correction.

Fix one batch operator A₀ and put U=A₀^K M. On the low part of the line the two factors p^(−s),q^(−s) of a pair's dilation multiplier differ from the corresponding reference factors by O(Y^(−σ) H Y^(−1/8)). We may use min(q,X) throughout since this changes nothing before X. For the high part use the trivial modulus bound. Telescoping the product of K factors and applying the preceding norm estimates gives uniformly

    ‖A_{i₁}…A_{i_K} M − U‖
       ≪ X^(d+o(d)) K 2^K Y^(−K/2) Y^(−1/64).

Here H^(−1/4)=Y^(−1/64) bounds the high-frequency norm. Also ‖U‖≫(3Y)^(−K/2). Indeed on [p₀^K,2p₀^K] all contributing shifts read M at arguments between one and two, hence are positive, and at least the all-smaller-member term is present. This interval lies below X eventually since 2·3^K<Y^(1/2). The error above is o(‖U‖) with a power saving in Y.

For s=|S|≥n/4 the degree K contribution consequently equals binom(s+K−1,K)U up to a relative norm error tending to zero. All lower degrees together are negligible since degree j has norm at most binom(s+j−1,j)(2/√Y)^j ‖M‖ and n/√Y∼Y^(1/K) dominates exp(O(K log K)) X^(d+o(d)). For smaller s the same estimates with s replaced by ⌈n/4⌉ give an upper bound. Thus with C_X=(n^K/K!)² ‖U‖² we get

    E_X(V_S) = (1+o(1)) C_X(s/n)^(2K)    for s≥n/4,

and an upper bound (1+o(1)) C_X 4^(−2K) below this range. In particular the additive one is negligible. For a binomial s with parameter t, the event |s/n−t|>n^(−1/4) has probability at most 2 exp(−2√n); one can use the uniform O(C_X) bound above on this event. Integrating yields ∫₀^b F∼C_X b^(2K+1)/(2K+1) for b=1/2,1.

### T42c. Why the response collapses off line

Fix Θ>1/2. Degree j in the deletion expansion has sum of individual norms at most

    X^(Θ−1/2+o(1)) binom(n+j−1,j) (2Y^(−Θ))^j.

This follows by scaling each shift: for a product m≤X its norm is ≤m^(−1/2)(X/m)^(Θ−1/2) X^o(1) by the uniform completed estimate. Hence for any fixed ε>0 the terms of F having degree ≥εK have total absolute coefficient at most X^(2Θ−1−c_ε), since their two deletion degrees sum to at least εK and nY^(−Θ)=Y^(1/2+1/K−Θ+o(1)). Here c_ε>0 for large X. The bound applies without assuming any cancellation.

For a polynomial of degree m the sup on [0,1] is at most exp(O(m+1)) times the integral of its absolute value on [0,1/2]. For example choose a point of at most the average absolute value in each of m+1 alternate equal cells of a division into 2m+2 cells. The Lagrange denominators are bounded below by j!(m−j)!/(4m+4)^m. Apply this inequality to the degree <εK truncation. At zero its value is E_X(M)=X^(2Θ−1+o(1)), so the discarded absolute error is negligible even relative to the integral on the shorter interval. Since F≥0,

    1≤R_X≤exp(O(εK+1)).

Let ε decrease to zero. This proves the second law.

### T42d. Raw maximum variant

Replace R_X by the maximum of E_X(V_S) over all S divided by its maximum over |S|≤n/2. On RH the ratio is asymptotic to 4^K by T42b. Off RH choose a maximizing set S* and apply T42c to its Bernoulli subsubsets. On t≤1/4 the chance of more than n/2 selected is exp(−Ω(n)), even if S* is the full batch. The same polynomial bound with the shorter interval [0,1/4] controls the value at one by exp(O(εK+1)) times the half-batch maximum, with negligible errors. Thus the log ratio is again o(K).

## T43. Critical integrated estimate with a power saving in the logarithm

Let L=log X and H=log L. Under RH there is an absolute a>0 such that uniformly in the matching

    log E_X(M) ≪ L^(1−a).

This estimate permits a much smaller batch than T42. The point is that a reciprocal zeta estimate of size |t|^(1/8) suffices in the integral. We can afford to approach the zeros more closely than in a pointwise inversion for M.

Here are details to keep the uniformity explicit. Write s=1/2+d+it, G=−ζ'/ζ and for large |t| put x=log |t|, h=log x. By the completed zeta product and Stirling, on 0<d≤3/2,

    Φ(d)=Σ_ρ d/|s−ρ|² = −Re G(s) + O(x).

Zeros are counted with multiplicity. For d≥4/h integrate G(s+w)(x^(2w)−x^w)/(h w²) on Re w=2 with measure dw/(2πi). Its Dirichlet expansion has weights one through x and log(x²/n)/h up to x². In absolute value it is O(x) by partial summation from ψ(u)≪u. Shifting left gives G(s) at zero, a pole contribution O(x/t²), trivial zero contributions O(1), and nontrivial zero contributions bounded in sum by

    2 exp(−dh) Φ(d)/(dh).

For this shift one can first take horizontal edges at total imaginary parts ±T avoiding ordinates by ≫1/log T using the unit interval zero count. The partial fractions for G give O(log² T) on any fixed strip there. Then take the left edges at Re(s+w) an odd negative integer tending to −∞, using the functional equation and the exponential decay in the real part of w. The coefficient of Φ is less than 1/2, so Φ(d)≪x and |G(s)|≪x throughout this range. In particular log|1/ζ| at 4/h is O(x), and in fact o(x) since the same formula gives o(x) uniformly for d≥δ for each fixed δ>0. Integrate first to δ then use O(δx) on the rest and let δ decrease.

For d<4/h the individual positive kernels give Φ(d)≤(4/h)Φ(4/h)/d. Integrating the real derivative now gives

    log|1/ζ(s)| ≤ o(x)+ C(x/h) log⁺(4/(hd))

uniformly for 0<d≤3/2 (absorbing O(x/h)). Here log⁺ is the positive part. The paired correction Pζ costs O(1+log(1/d)) in absolute log modulus for d≤1/4 since Σ p^(−1−2d)≤log ζ(1+2d) and the finite small factors are bounded away from zero. On bounded heights the reciprocal zeta costs O(1+log(1/d)) by finite multiplicity.

Choose a positive and sufficiently small, d=L^(−a). At x≥√L we have h≥H/2, so the last bounds give |P(s)|≤|t|^(1/8). At smaller heights log⁺|P(s)|≪√L H. Mellin Plancherel, valid by the completed growth estimate on RH, thus gives

    log⁺ ‖exp(−(1/2+d)u) M(exp u)‖_{L²(0,∞)} ≪ √L H.

Removing the tilt through L costs dL in log norm, giving T43 for a<1/2. The same tilted norm bound holds for every larger d by monotonicity in physical space.

## T44. One deterministic polylogarithmic batch and its exact response curve

Let Y=L², K=L/log Y (real here), and take **any** set S of pairs with Y<p≤CY, C>1 fixed. No restriction on the larger partner is needed. Write

    R=Σ_{i∈S}(p_i^(−1/2)+q_i^(−1/2))/K,
    f(R)=R for 0≤R≤1,     f(R)=1+log R for R≥1.

Then uniformly, even for changing matchings,

    log(E_X(V_S)/E_X(M))/(2K) = f(R)+o(1)    on RH,
                               o(1)         for Θ>1/2.

The branch point occurs when the mean displacement of the real Mellin multiplier reaches the observation horizon. In particular the data required are two prefix energies and the chosen prime list. This dispenses with the averaging and the search for close pairs in T42. For C=3 the number of available pairs is at least π(3Y)/2−π(Y)−O(1) by counting endpoints. Thus one may take the first ⌊L²/(5H)⌋ eligible pairs in order of smaller member. Then 2/(5√3)+o(1)≤R≤4/5+o(1). The single comparison

    E_X(V_S) > exp(K/3) E_X(M)

eventually, or for arbitrarily large X, is equivalent to RH. The estimates below apply on any diverging sequence of cutoffs.

### T44a. Real Mellin concentration

By the prime number theorem R=O_C(1). On RH let v>0 be fixed and σ=1/2+v/log Y. The infinite weighted integral of V_S has transform at real σ

    ∫₀^∞ exp(−σu) V_S(exp u) du = P(σ) B(σ)/σ,
    B(s)=∏_{i∈S}(1−p_i^(−s)−q_i^(−s))^(−1).

For each finite S this follows by geometric dilation, absolutely convergent in the weighted norm and in weighted L¹ by the completed growth bound. Uniformly on compact positive v intervals,

    log B(σ)=KR exp(−v)+o(K).

Indeed the quadratic error is O(|S|/Y), and replacing log r/log Y by 1 in the exponential costs O(Y^(−1/2)/log Y) per endpoint r≥Y since z^(−1/2)log z is bounded for z≥1. The real P(σ) has absolute log modulus O(1+log log Y) by the correction bound and ζ(1/2)≠0. Hence the log absolute integral is KR exp(−v)+o(K). Its integrand also has L² norm at most exp(KR exp(−v)+o(K)) by T43 and the triangle inequality for shifts. Removing the tilt up to L gives the upper rate v+R exp(−v) for log E_X(V_S)/(2K).

For the lower rate pass to any subsequence with R→r>0. Choose v>max(0,log r), set m=r exp(−v)<1 and choose 0<δ<min(m,1−m). Outside [(m−δ)L,(m+δ)L] the absolute integral is exponentially smaller. On the upper tail reduce v by a small fixed η>0 and use Cauchy–Schwarz with the remaining exponential. The log bound divided by K is at most

    m exp(η)−η(m+δ)+o(1)<m

for sufficiently small η<v, since the square root of log Y/(2η) costs o(K) in log. On the lower tail increase v by η to obtain m exp(−η)+η(m−δ)+o(1)<m. Consequently the central interval carries absolute signed integral at least exp(Km+o(K)). Removing the tilt there and using Cauchy–Schwarz costs at most √L in the prefactor, yielding the lower rate m+v(m−δ). Let δ decrease to zero and v decrease to max(0,log r). This gives f(r), the infimum of v+r exp(−v) over v>0. For r=0 positivity of the augmented energy gives the lower rate zero. Compactness now gives uniformity and T43 removes the completed denominator.

### T44b. A two-sided comparison off line

Put θ=Θ−1/2>0. Both M and V_S have norm X^(θ+o(1)) through X. For M this is the completed estimate. The two product operators between them, forward and inverse, have norm at most exp(O(K)) by the dilation inequality. Moreover at every z≤X either history has norm through z at most X^o(1) z^θ by the same argument. These assertions also hold for the augmented norm, carrying the constant coordinate unchanged.

Expand either transformation, into multisets for omission or distinct subsets for restoration. A positive degree j term has no constant coordinate. In units of the input norm the sum of norms in degree j≥1 is bounded by each of

    binom(n+j−1,j) (2/√Y)^j,
    X^o(1) binom(n+j−1,j) (2/Y^Θ)^j,

where n=|S|. The second follows by applying the z estimate at X divided by the product of shifts as in T42c. Degrees exceed neither ⌊K⌋ nor the support horizon. Since n≪K√Y, the first bound is ≤(C' K/j)^j. For j≥εK the second is ≤X^o(1)(C'/ε)^j Y^(−θj), power small for any fixed ε>0. The first summed for j≤εK costs exp(O(ε log(1/ε)K)+o(K)) for small fixed ε. Let ε decrease to zero in both directions. This gives the stated o(K) log ratio without a rate assumption on the approach to Θ.

## T45. Uniform pole cancellation by a bounded causal operator

Use u=log x. Define a companion W_S by the following transform multiplier on V_S,

    D(s)=(s−1)ζ(s)/(s+1)^3.

It uses only the input through the requested cutoff. In fact, with { } denoting fractional part,

    D(s)=s/(s+1)^3 − [s(s−1)/(s+1)^3] ∫₀^∞ {exp u} exp(−su)du.

Both rational factors are Laplace transforms of polynomials of degree at most two times exp(−u) on u≥0. The inverse kernel is bounded on u≥0 and zero on the negative axis. Young's inequality after multiplication by exp(−u/2) gives

    ‖W_S‖_X ≪ ‖V_S‖_X,

where the squared norm is energy minus one. On the transform side the result is

    B(s) J(s),    J(s)=(s−1) h(s)/(s(s+1)^3),    h(s)=ζ(s) P(s).

Here h denotes the paired Euler correction for the completed matching. The product is analytic on Re s>1/2. For each finite S the inversion line can be moved there by absolute vertical decay on closed substrips. This supplies a lower bound for raw energies from the companion even when the real saddle lies to the left of zeta zeros. The construction also works for the empty batch.

## T46. A local estimate for reciprocal zeta at the critical saddle

The following sharpening of T43 will retain the full leading factor in the raw energy. Under RH let x=log |t| and h₀=log x with |t| large. For 0<d≤1/4,

    log |1/ζ(1/2+d+it)|
      ≤ (x/(2h₀)+O(x/h₀²)) log⁺(1/(h₀ d)) + O(x/h₀).

First the integrated bound from 2 to 1/2+4/h₀ is O(x/h₀). Indeed in T43 the absolute prime sum for 4/h₀≤d≤1/4 is O(x exp(−2dh₀)) by partial summation, and for larger d is O(√x). The zero contribution is O(x exp(−dh₀)). Also the integrated cost from 4/h₀ to 1/h₀ is O(x/h₀) by the positive kernel comparison.

For the short remaining interval the coefficient 1/2 matters. Put k(u)=(sin(h₀u)/(h₀u))², with removable value one. We derive

    Σ_γ k(γ−t) ≤ x/(2h₀)+O(x/h₀²).

On the line 1/2+d, Re ζ'/ζ equals Φ(d) minus (1/2)log(2+|Im s|) plus O(1) for 0<d≤1/4 by the completed product. Integrate in the ordinate against k(Im s−t), then let d decrease to zero. The positive kernels tend to point masses of weight π, and Fatou suffices in this direction. The log term contributes πx/(2h₀)+O(1) by the integral of k and its inverse square tail. For the zeta derivative term shift the complex integral to Re s=3/2 using k((s−1/2−d)/i−t), taking real parts afterwards. The pole costs O(exp(h₀)/(t²h₀²)). Horizontal edges vanish on the same sequence as T43. On the right integrate the absolutely convergent series termwise, using

    ∫ k(u) exp(−iωu) du = (π/h₀)(1−|ω|/(2h₀))_+ .

Moving the kernel argument back to the real axis converts n^(−3/2) into n^(−1/2−d). Hence the cost is at most

    (π/h₀) Σ_{n≤x²} Λ(n)n^(−1/2)(1−log n/(2h₀)) ≪ x/h₀².

For the last inequality divide into exp(−j−1)x²<n≤exp(−j)x² and use ψ(u)≪u. Dividing by π gives the claimed inequality, including multiplicities.

For w≤1/h₀ the count N(w) within w of t is therefore bounded by

    (x/(2h₀)+O(x/h₀²))(1+O(w²h₀²)).

In integrating Φ from d to 1/h₀, ordinates farther away than 1/h₀ cost O(x/h₀) in total by comparison with Φ(1/h₀). Each closer one costs at most log(1/(h₀ max(d,|t−γ|)))+O(1). Summing gives ∫_d^(1/h₀) N(w) dw/w + O(x/h₀). This gives T46.

In particular for d≥c₁/H with any fixed c₁>0, and T=exp(c₂ H log H) for any fixed c₂>0,

    ∫_{|t|≥T} |P(1/2+d+it)/(1/2+d+it)|² dt ≪_B L^(−B)

for every fixed B, uniformly up to d=1/4. Indeed at x≥log T, h₀≥log H+log log H+O(1). The coefficient bound saves at least c x log h₀/h₀ below x/2 in log modulus. The paired correction costs O(log H). After substituting x for log |t| the exponent at the lower endpoint saves ≫ H log log H, and x log log x/log x grows at least as its value there times (x/log T)^(1/2). This explains why the coefficient in the kernel estimate and the factor log H in the cutoff were retained.

## T47. Phase separation for arbitrary dense subsets

Let Y=L^A with A≥2 fixed and S any batch of n≫Y/log Y pairs with Y<p≤CY. Write b=1−1/A, K=L/log Y and σ=b+O(1/log Y). For T=exp(H log H/100),

    |B(σ+it)|/B(σ) ≤ exp(−cK/H^6)     (1/log Y≤|t|≤T).

Indeed the log loss is at least Σ_{S} p^(−σ)(1−cos(t log p)) by expanding the full log in positive coefficients. We show that only o(Y/log Y) integers m in [Y,CY] can have |t log m| within H^(−3) of 2π times an integer. Up to |t|≤Y^(3/4), the intervals around these multiples contain altogether O_C((1+|t|)(1+Y H^(−3)/|t|)) integers, as required.

For larger |t| use the nonnegative trigonometric polynomial

    |Σ_{j=0}^{J−1} exp(iju)|²/J²,       J=⌊H²⌋.

It is bounded below by 1/2 on the exceptional arcs. Its constant term is 1/J and the sum of its coefficients is one. It suffices to bound Σ_{Y≤m≤CY} exp(iτ log m) by o(Y/H) for |t|≤|τ|≤J|t|. Here are details for the growing derivative order. Choose the integer k with

    1/2≤ k−log |τ|/log Y <3/2.

Then 2≤k≤(log H)/100+3 for large X. Apply k−2 steps of van der Corput differencing with shifts between 1 and Q=⌊Y^(1/(10k))⌋. Each resulting second derivative is an integral of the original kth derivative over the box of shifts. It has one sign and magnitude between Y^(−1.6) and Y^(−0.3), since the shift product lies between 1 and Y^(1/10) and k! and (C+1)^k are Y^o(1). On the summation interval the maximum/minimum ratio is at most (C+1)^k. Thus the second derivative estimate gives O(Y^(1−0.1)) uniformly, by subdivision into dyadic ranges of the monotone derivative if needed. To track constants, if normalized absolute sums at one level are ≤z, one step back gives ≤C₀(Q^(−1)+z)^(1/2) by Cauchy–Schwarz applied to the average of shifted sums with zero extension. The normalization is by Y throughout. Iteration bounds the initial normalized sum by

    O_C(1) (Q^(−1)+Y^(−0.1))^(1/2^(k−2)) = o(1/H)

since log Y/(k 2^k)≫H^0.9. This establishes the count, independently of any prime distribution in the exceptional arcs. For |t|≤1/log Y the same smaller-member terms give the stronger Gaussian bound exp(−cK(t log Y)²).

## T48. Full leading term for the signed energy

Under T47's size assumptions let σ solve −(log B)'(σ)=L. Put λ²=(log B)''(σ) and

    R_b=K^(−1) Σ_{S} (p^(−b)+q^(−b)).

We have R_b bounded above and away from zero. The unique saddle satisfies

    σ=b+(log R_b+o(1))/log Y,        λ²∼K(log Y)².

For bounded real v, the value and first three derivatives of log B at b+v/log Y are

    (−log Y)^j K (R_b exp(−v)+o(1)),        j=0,1,2,3.

The estimates follow by the endpoint bound of T44a with powers of log r included. More explicitly (r/Y)^(−b/2) times any fixed power of log(r/Y) is bounded, and terms of degree at least two contribute O(nY^(−2b)(log Y)^j). Strict convexity and the two ends of a large fixed v interval give the saddle. The third derivative bound holds in absolute value on the vertical by positivity of the log expansion.

For each listed case take the indicated profile U and prefactor G.

* For A>2, with no hypothesis on zeros, use U=W_S and G=J from T45.
* For A>2 and b>Θ use U=V_S and G=P/s.
* For A=2 and R_b≥1+δ for fixed δ>0, the companion works unconditionally, and the raw choice works on RH.

Then

    E_X(U) ∼ X^(2σ−1) B(σ)² |G(σ)|² / [2π λ² (2σ−1)].

In particular these are signed histories before squaring, with a real saddle and no oscillatory combination needed. Use the exact saddle in this equivalent. The displayed first approximation for σ suffices for logarithmic rates only.

**Derivation.** Mellin Plancherel on the saddle line identifies the transform of exp(−σu)U(exp u) with B(s)G(s). For the raw profile use σ>Θ and the completed bound, for the companion use T45. For A>2 the prefactor at the saddle is bounded above and away from zero uniformly, by the correction product and the absence of a real zeta zero there. For A=2 it and its reciprocal are at most H^O(1). In either case the ratio G(σ+it)/G(σ) tends uniformly to one on |t|≤H/λ. Indeed the logarithmic derivative of the correction is O((σ−1/2)^(−2)) there by absolute comparison with Σ log n/n^(2σ), and the remaining factors are regular and nonzero near b.

On this central arc expand the logarithm of B to second order. The linear term is −itL and the remainder is O(H³/√K)=o(1). Fourier inversion of the central arc gives

    B(σ)G(σ)/(√(2π) λ) [exp(−(u−L)²/(2λ²))+o(1)]

with uniform absolute error inside the brackets by integrating the Gaussian. Outside the central arc the squared L² error is o(B(σ)² |G(σ)|²/λ²). For |t| up to 1/log Y use T47's Gaussian loss, at least cH² in log. From there to T the loss is ≫K/H^6. In that range log⁺|G| is O(H² log H) or smaller by T43's reciprocal estimate for A=2, the fixed-strip bound of Foundations §10 for b>Θ, or the explicit J formula. Above T use T46 for the critical raw case. In the fixed strip |P|≪(2+|t|)^(1/8) suffices, and J has cubic decay with at most a polynomial in H as factor. These estimates give the asserted L² error by Plancherel.

Undoing the tilt and dividing the square integral by X^(2σ−1) leaves the weight exp(−(2σ−1)(L−u)) for u≤L. Its total mass on [0,L] is asymptotic to 1/(2σ−1). On the scale 1/(2σ−1)=O(H) the central Gaussian tends to one. The L² error remains negligible since the weight is at most one. This gives T48, including the harmless additive one.

## T49. The polynomial exponent on both sides of the transition

For the batches in T47,

    log E_X(V_S)/log X → 2 max(Θ,b)−1.

For the upper bound use the completed norm through z≤X bounded by X^o(1) z^(max(Θ,b)−1/2), and sum the geometric actions at exponent max(Θ,b). This costs exp(O(K)) since nY^(−b)≪K. For A>2, T45 and T48 give the lower rate 2b−1 even at Θ=b. For A=2 the floor one gives this lower rate.

If Θ>b the inverse expansion of M from V_S gives the missing lower bound. Products of size m≥X^ε contribute at most X^(Θ−1/2+o(1)) times

    Σ_{m≥X^ε} c(m)m^(−Θ) ≤ X^(−ε(Θ−b)) ∏_{S}(1+p^(−b)+q^(−b)),

where c denotes absolute inverse coefficients. The weighted norm bound for V_S through X/m used here follows from the same upper bound as before. Smaller products cost at most X^(ε(b−1/2)) exp(O(K)) times the norm of V_S through X by dilation. Invoke the completed lower rate and let ε decrease. This inversion works even at Θ=1. At b=1/2 T44 gives the finer log response.

## T50. One sign test using integers only

Take the same batch through the entire observation, Y=L², with R=R_b≥1+δ. For example use every pair with Y<p≤16Y. There are at least (7+o(1))Y/log Y such pairs by endpoint counting, so R≥7/4+o(1). Let f_S denote the signed integer coefficients of V_S. Define

    U(x)=x^(−1) ∫₁^x V_S(v) dv = Σ_{m≤x} f_S(m)(1−m/x).

Fix any 0<a<1. Then

* on RH, U(x)<0 for **every** x in [X^a,X] once X is large,
* for Θ>1/2, both max U(x) and max(−U(x)) on the integers of that interval equal X^(Θ+o(1)).

Thus for instance the condition Σ_{m<j} (j−m) f_S(m)<0 for every integer j between √X and X along any unbounded sequence of X is equivalent to RH. It uses a single assigned prefix with no energy normalization.

### T50a. Uniform forward sign

In T48 replace L in the saddle equation by log x, so R becomes R L/log x. This remains bounded and separated above one. The estimates are uniform since log x and L are comparable, and the batch and Y are unchanged. With σ_x and λ_x the new saddle and deviation, the transform prefactor is P(s)/(s(s+1)). Therefore

    U(x) ∼ x^σ_x B(σ_x) P(σ_x)/(√(2π) λ_x σ_x(σ_x+1)).

Here x^σ_x means x raised to σ_x. The central arc computation is identical at u=log x. The error is pointwise by absolute integration. Up to T the losses in T47 dominate the length T outside 1/log Y, and inside that boundary the Gaussian tail suffices. Above T use T46 with Cauchy–Schwarz and the remaining 1/(s+1). Since h(σ_x)>0 and ζ(σ_x)<0 this gives the sign. The same argument applies for b>Θ at A>2 with either sign of log R_b, since then the saddles stay strictly between Θ and one.

### T50b. Two large opposite signs off line

The argument works for every A≥2 with Θ>b. Fix a zero ρ with β=Re ρ>b and choose c between b and β. Write I(s)=∫₁^X U(v)v^(−s−1)dv and N=max_{v≤X}|U(v)|/v^b. Apply three-lines as in Foundations §9 to

    X^s (s−1) [h(s)B(s)−ζ(s)s(s+1)I(s)]/(s+1)^5.

On Re s=c the modulus is ≪_c X^c(exp(O(K))+N) by |I|≤N/(c−b), the elementary zeta bound and the product estimate. On Re s=D≥2 the bracket is ζ(s)s(s+1) times the omitted tail, giving O(X) for the displayed function uniformly in D. For each fixed X it is bounded in every intervening strip. Let D tend to infinity and evaluate at ρ, where |h(ρ)B(ρ)|≥exp(−O_ρ(K)). Thus N+exp(O(K))≥X^(β−c−o(1)). Let c decrease to b then take the supremum over fixed zeros. The result is N≥X^(Θ−b−o(1)). The weight v^(−b) matters here. The same calculation with an unweighted maximum loses b in the exponent. Both V_S and U have upper bound X^o(1) v^Θ through X by the completed upper estimate and the absolute dilation weights at Θ. A point of weighted maximum must therefore be at v=X^(1−o(1)), giving absolute size X^(Θ+o(1)).

To force both signs use the positive kernel with transform (s−1)ζ(s)/s², also identified in FOUR's note at 5245 seconds. Its physical value is

    k(v)=⌊v⌋−∫₁^v ⌊z⌋ dz/z,      1−{v}≤k(v)≤1+log v.

It is bounded below by 1−log 2 on [1,2). Its convolution with U, using measure dv/v, has size ≤X^(b+o(1)) through X. Indeed its transform is (s−1)h(s)B(s)/(s³(s+1)), absolutely invertible on every fixed line b+η, there with multiplier B bounded by exp(O(K)). Let η decrease after the estimate. At a point of the large extremum found above, the derivative of U in log coordinates is V_S−U almost everywhere, bounded by X^(Θ+o(1)). Thus on a preceding interval of log length X^(−o(1)) the same sign contributes X^(Θ+o(1)) to the convolution. The opposite sign must supply that much as well. Arguments below X^a cost at most X^(aΘ+o(1)), and the total kernel mass costs O((1+L)²). Hence the opposite extremum also has exponent Θ and occurs at X^(1−o(1)). Moving down to an integer costs at most O(1) by |V_S(v)|≤v. This completes the sign law.

## T51. Opposite signs in fixed windows after moving omissions

T50b can be localized by extending Run 107 THREE T8a–c (see the path at the start of this report). For Θ>b there is a fixed W such that in **every** terminal log interval [L−W,L] both signs reach X^(Θ+o(1)), uniformly in the batches of T47. This holds for V_S and U, and for any additional positive probability average in log shifts of size o(1). If Θ is unattained any fixed W>0 works.

To check the extension, fix a contour c strictly between b and the real part β of a chosen zero. Run 107 T8a,b supply a generic such c with summable reciprocal ordinates to its right and reciprocal zeta bounded by exp(O(log²(2+|t|))) on it and on a sequence of horizontal edges. The positive isolating probability is the convolution of the smoothing uniforms of lengths h/j² and, for each unwanted upper zero β'+iγ' to the right, a two-point measure on 0 and π/γ' with weights in ratio 1 to exp(−β'π/γ'), repeated according to multiplicity. Choose the lowest ordinate γ on the retained real part, so no factor vanishes there. These measures have total support length bounded independently of the retained zero for fixed c. Their transform K(s) with exp(su) convention decays as exp(−Ω(√|t|)) on the strip. The additional shrinking average has transform tending to one locally with bounded derivatives.

Invert the positive average of V_S(exp(v+u)) or U(exp(v+u)) and shift from 2 to c. The new multiplier B costs exp(o(L)) on the strip since nY^(−c)=o(L). The error on the left is exp(cL+o(L)). At the retained pole ρ all fixed derivatives of log B of positive order j are O_j(nY^(−β)(log Y)^j)=o(L), by the same endpoint estimates as T48. Thus the residue from a pole of order m equals

    exp(ρv) v^(m−1) B(ρ) C_ρ (1+o(1))

for v=L+O(1), with |C_ρ| bounded above and below for each fixed ρ by the paired correction bounds and K(ρ)≠0. Indeed each jth derivative of B divided by B is o(L^j), j≥1. The conjugate adds the opposite frequency. Sweep one period to obtain both signs since |B(ρ)|≥exp(−o(L)). Positivity transfers them to the input. In the unattained case leave finitely many low poles uncancelled to shrink the support, then take β above all their real parts and γ arbitrarily large as in Run 107 T8c. Their contributions have smaller exponent. Taking the supremum gives the result. In the attained case use the one fixed highest real part. For U the extrema can again be moved to integers with O(1) cost, allowing a fixed slack in W.

### T51a. A single moving integer test

For each integer j choose the same matching on the whole block r²≤log j<(r+1)², Y=r⁴, and omit every pair with Y<p≤16Y. Then

    Σ_{m<j} (j−m) f_S(m) < 0 for all sufficiently large integers j

is equivalent to RH. Indeed Y∼(log j)² uniformly on the block, and the saddle estimates are unchanged with R defined using log j/log Y. On failure of RH every sufficiently late block contains a positive value by T51. Freezing the batch on a block prevents changes of the operands inside the oscillation argument. The same prescription can use powers of two for the block endpoints, with Y scaled by (log 2)², or rationally rounded since the margin R>1 is fixed.

## T52. Finite integer sign sweep

For X=2^r take Y=r²/2 (so Y/(log X)²≈1.041), consecutive pairs and Y<p≤CY. Compute the maximum of jU(j) for ⌈√X⌉≤j≤X. Each entry below gives **all** C with strictly negative maximum among 1,2,3,4,6,8,12,16,24,32,48,64. The case C=1 is the completed history.

| r | C |
|---|---|
|10–12|1,2,3,4|
|13–15|1,2,3|
|16|2,3|
|17–23|2|
|24–26|2,3|
|27–29|2|
|30–32|none|

At r=20 and C=2 the maximum was −10833 at j=1024. Increasing C to 3 changed it to 11618 at j=1547. At r=30 and C=2 it was 1510598394739 at the right endpoint. At r=32 and C=2 it was 32007912990954 at j=2802893285. Thus the uniform negative run for C=2 ended after twenty consecutive tested cutoffs. The C=16 variant of T50 included positive values throughout this sweep. Extending the computation with ./sign 33 36 2 3 4 16 (sign3.tsv) gave positive maxima in every one of those 16 additional cases. At r=36 the right endpoint scores for C=2,3,4 were negative despite the positive maxima, while for C=16 the right endpoint was itself a positive maximum. The asymptotic alternatives refer to sufficiently late cutoffs.

The installed menu has no paired interval sign sweep. Independent sign.cpp uses the segmented sieve of T41, marking for each integer the first C that omits one of its factors. For each surviving jump maintain Σf and Σmf. The score is linear between jumps, so it suffices to compare at jumps and both endpoints. Compile with g++ -O3 -ftrapv -std=c++17 sign.cpp -o sign. Outputs of ./sign 10 20 and ./sign 21 32 are sign1.tsv and sign2.tsv. Columns are r, C, count of omitted pairs, maximum, an attaining argument, last nonnegative tested knot or zero, and right endpoint score. The knot column does not interpolate a last crossing. check_sign.py used the Run 107 paired calculator to generate the allowed trits independently through r=14, and masked its completed coefficients through r=18. It recomputed **every** integer score for each of those 108 cases, agreeing on maxima, maximizing witnesses and endpoints (check_sign.log).

## T53. How the pairing changes the critical singularity

Here we specify a fixed matching rather than varying it in X. For any 0≤α≤1/2 there is a matching with

    h(s)=(s−1/2)^α h₀(s)

near 1/2 on the right, h₀ analytic and h₀(1/2)>0. Use the branch real positive on the positive axis. Consecutive pairing realizes α=1/2. The wholly remote construction below gives α=0.

To see this, list the primes starting at 5. Mark a fraction 2α by increments of ⌊2αj⌋ in their index j. For α<1/2 reserve the unmarked primes with indices 1,2,4,8,… **within the unmarked list**. Match these reserves in order with the remaining unmarked primes in order. Their products to power −σ have finite sum for every σ>0. Pair the marked primes in their own consecutive order. For α=1/2 simply pair the entire list consecutively.

The log correction per pair p,q is −(pq)^(−s) plus terms absolutely summable locally for Re s>1/3 after discarding finitely many factors. This follows by dividing 1−p^(−s)−q^(−s) by (1−p^(−s))(1−q^(−s)). The finite factors are regular nonzero in a neighborhood of 1/2. For consecutive marked pairs, replacing (pq)^(−s) by (p^(−2s)+q^(−2s))/2 costs an analytic sum for Re s>0, bounded on compact sets by integrating a constant times u^(−1−2 Re s) over disjoint intervals [p,q]. Bounded discrepancy of the marks gives the same analytic correction when replacing the marked sum by 2α times the full prime sum, by summation by parts. Finally Σ p^(−2s) differs from log ζ(2s) by a regular term near 1/2. This gives the desired branch and its positive coefficient.

## T54. A resolved sign transition at the critical batch size

Use Y=L² and T47's dense batch S, with a matching as in T53. Define

    μ=−(log B)'(1/2),   λ²=(log B)''(1/2),   z=(L−μ)/λ.

Thus μ∼RL, λ²∼RK(log Y)². For bounded z the centering must use the exact derivative. Replacing μ by RL can displace the transition by more than its width.

To retain a very short arithmetic average fix a positive integer D, set N=⌈L⌉, δ=N^(−D), and let A be a sum of N independent uniform variables on [0,δ/N]. Only the final relative fraction δ of the prefix is smoothed. Write

    V*(x)=E V_S(x(1−A)).

The expression is deterministic. Each integer m≤x receives weight

    (1/N!) Σ_{j=0}^N (−1)^j binom(N,j) ((1−m/x)N/δ−j)_+^N

by inclusion-exclusion in the cube. This is rational for integral x. Apply the same operation to W_S to obtain W*. The short average is related to FOUR's note at 5618 seconds. Here it provides the error bound needed at the branch point.

Use G=P/s for V* under RH and G=J for W* unconditionally. Put g=lim_{s↓1/2} G(s)/(s−1/2)^α, a strictly negative real number in both cases. Uniformly for bounded z, with Z=V* or W* as indicated,

    Z(X) = √X B(1/2) g λ^(−1−α) [F_α(z)+o(1)],
    F_α(z) = (1/(2πi)) ∫_{1−i∞}^{1+i∞} w^α exp(wz+w²/2) dw.

This is an additive asymptotic inside the brackets, including at the zero of F_α.

### T54a. Transform bounds

The additional multiplier is A_N(s)=E(1−A)^s. It is bounded by one on the right and equals 1+O(δ) on compact sets. Repeated integration of the N uniforms gives a finite difference of powers (1−jδ/N)^(s+N), divided by (δ/N)^N times (s+1)…(s+N). Consequently

    |A_N(s)|≤(2N/(δ |Im s|))^N

for Re s>0. On the line σ=1/2+1/λ the raw reciprocal under RH satisfies

    log⁺ |P(s)| ≪ (1+log(2+|t|)) (1+log L)

by T43 or the disk argument of T15a. The companion prefactor satisfies an even smaller bound by absolute comparison. Thus beyond height L^(D+4) the integral divided by √X B(1/2) is smaller than every power of L^−1, since exp(L/λ) costs exp(o(L)). These shifts are justified first on finite rectangles by the same bounds to the right and absolute convergence on Re s=2.

On the remaining line exp((σ−1/2)L)B(σ)/B(1/2)=exp(z+1/2+o(1)). T47 removes 1/log Y≤|t|≤L^(D+4) with exponential saving, since log⁺|G|=O(H²) there. For smaller t near zero use |G(s)|≪|s−1/2|^α and the Gaussian bound of T47. With w=(s−1/2)λ, Taylor expansion gives

    (s−1/2)L + log(B(s)/B(1/2)) = wz+w²/2+O(|w|³/√K)

for bounded w. The Gaussian majorant on the scaled line is integrable even multiplied by |w|^α. Dominated convergence gives T54.

### T54b. Location and orientation of the sign change

Let φ(z)=exp(−z²/2)/√(2π). For α=0, F₀=φ. For 0<α≤1/2 the integral representation of w^α gives

    F_α(z)/φ(z) = [α/Γ(1−α)] ∫₀^∞ (1−exp(zu−u²/2)) du/u^(1+α).

Indeed integrate by parts to obtain the identity for w^α from 1−exp(−wu) and interchange integrals using the Gaussian factor. This ratio is strictly decreasing with strictly negative derivative, positive at zero and tends to −∞ at positive infinity. It has exactly one simple root z_α>0. Since g<0, the short average has negative sign before this root and positive sign after it, uniformly on compact z sets separated from the root. The remote case α=0 retains negative sign throughout every bounded transition interval.

For consecutive pairing an explicit way to scan this regime is to order eligible pairs by p in (Y,16Y] and stop just after μ crosses a desired level. The maximum increment is O(log Y/√Y)=o(λ), and the full range crosses L by the endpoint count. More precisely one may stop at the first μ+zλ≥L for fixed z. Near the crossing λ≍√K log Y, so this gives the prescribed z up to o(1). This provides opposite signs in two nearby prefixes for the companion unconditionally and for the raw short average on RH.

## T55. The two outer signs and the exact crossing count

Continue T54 with 0<α≤1/2. For the companion unconditionally, and for the raw short average on RH, the asymptotic signs extend over the whole dense range. In particular, in **any order** of the pairs with Y<p≤16Y, increase the omitted count one at a time, starting with ⌊K√Y/8⌋ omissions and ending with the whole batch. For large X there is precisely one change from positive to negative, allowing at most one zero at the change. The claim concerns the smoothed number at the common cutoff X. It is uniform in the order for a fixed matching of T53. It uses no comparison between neighboring cutoffs.

### T55a. Farther than the transition width on the positive side

If z→+∞ then, writing d=L−μ,

    Z(X) ∼ √X B(1/2) g d^(−1−α)/Γ(−α) > 0.

To verify this, invert first on Re s=1/2+1/L. The bounds of T54a apply there with O(1) real exponential cost relative to √X B(1/2). They give a negligible contribution from |t|≥1/log Y. In the remaining interval move left to 1/2−1/λ with a slit on the negative real side of the branch, using T53's local continuation. At the two horizontal edges the smaller prime phases give exp(−Ω(K)), whereas the real multiplier times X^s relative to √X B(1/2) costs at most exp(O(1)) between the lines, by convexity and Taylor expansion at their endpoints. On the new vertical the Gaussian bound gives total relative cost O(exp(−z)λ^(−1−α)), negligible beside d^(−1−α). On the slit write s=1/2−u. The jump of the two boundary values with inverse contour orientation gives

    −sin(πα)/π ∫₀^(1/λ) u^α exp(−du+O(λ²u²)) (g+o(1)) du.

The small circle has vanishing integral. Substitute y=du, use λ/d→0 and λu≤1, and integrate the gamma density. The reflection identity gives the stated coefficient. In particular the sign on this side comes from the branch of the paired product.

### T55b. The negative side

For z→−∞ solve −(log B)'(σ)=L with σ>1/2 and put λ_σ²=(log B)''(σ). Then

    Z(X) ∼ X^σ B(σ) G(σ)/(√(2π) λ_σ) < 0.

Indeed σ−1/2=O(1/log Y) by the derivative estimates of T48 and (σ−1/2)λ→∞ by the mean-value theorem and λ_σ≍λ. T54a therefore controls the outer integral even when the saddle approaches the branch point. On bounded λ_σ t intervals the prefactor ratio tends to one, and on the whole inner interval it is O((1+λ_σ|t|)^α) by the local factorization. Apply Gaussian domination. The analogous negative saddle for fixed R>1 in T50 uses only one ordinary integration.

### T55c. One step through the transition

Normalize by setting Q=Z(X)/(√X B(1/2) g), so signs are reversed. For an additional pair put a(s)=p^(−s)+q^(−s) and Δμ=−a'(1/2)/(1−a(1/2)). The normalized transform acquires the factor

    C(s)=(1−a(1/2))/(1−a(s)).

Uniformly for bounded z, one step satisfies

    Q_new−Q = −Δμ λ^(−2−α) (F_α'(z)+o(1)).

In fact Δμ≍log Y/√Y even for an arbitrarily large q. For bounded w, (C(1/2+w/λ)−1)λ/Δμ tends to −w by the second derivative bound O((log Y)²/√Y) on the right. On the scaled line its modulus is O(|w|) by the first derivative bound. The outer bounds absorb all polynomial factors. Applying T54a to the difference gives the assertion without subtracting two asymptotic errors. In a fixed small neighborhood of the root F_α' is strictly negative, so Q is strictly increasing there.

Initially R≤1/4 and at the end R≥7/4+o(1). The exact μ increases, λ increases, and while z≥0 the variable z decreases, with step o(1) near the root. Once μ>L, z stays negative. T54 and T55a,b give fixed signs outside the chosen neighborhood, by subsequences if necessary. The strict difference inside it yields the claimed crossing count.

## T56. A constant displacement between the two crossings

Let κ₃=−(log B)'''(1/2) and g₁ be the logarithmic derivative at 1/2 of G(s)/(s−1/2)^α. At the first nonpositive reading in T55, evaluated with that reading's own B,

    L−μ = λ z_α + [κ₃/(6λ²)] (z_α²−α−2) − g₁ + o(1).

Thus both the dispersion correction of size log Y and the prefactor correction of constant size are resolved. To see this, retain one more term in the expansion at bounded z,

    λ^(1+α) Q =
       F_α(z) + (g₁/λ) F_α'(z) − κ₃/(6λ³) F_α'''(z)
       + O(K^(−1)+δ).

Here δ=N^(−D) as in T54. The fourth derivative of log B is O(K(log Y)^4) and the analytic prefactor has bounded second derivative. On |w|≤K^(1/12) the exponential expansion error after the cubic term is bounded by a constant times (|w|^4+|w|^6)/K against the Gaussian. The omitted tails are exponentially small by the preceding estimates. At the crossing the scaled value is O(Δμ/λ) by T55c (using the last step), so z−z_α=O(K^(−1/2)). Multiply by λ after Taylor expansion at the root. Both λ/K and λδ tend to zero. Integration by parts on the scaled line gives F_α''+zF_α'+(1+α)F_α=0, hence F_α'''/F_α'=z_α²−α−2 at the root. This yields the formula.

On RH, for the **same order**, write μ_W and μ_V for the two crossing means. Then

    μ_W−μ_V → D'(1/2)/D(1/2)
             = ζ'(1/2)/ζ(1/2)−4
             = (log π + γ_E + π/2 + 3 log 2)/2 − 4.

Here D(s) is T45's multiplier and γ_E is Euler's constant. The last identity follows by logarithmically differentiating the completed functional equation at its center and using the gamma duplication and reflection identities. For the subtraction, increments in λ² and κ₃ are O(log Y) and O((log Y)²) times the mean increment respectively. Hence over the interval between crossings the change of λ is O(|μ_W−μ_V|/√K), and that of κ₃/λ² is O(|μ_W−μ_V|/K). Absorb those terms to obtain first boundedness and then the limit. This displacement is independent of the chosen positive α and of the order. Its sign puts the companion crossing first.

### T56a. Numerical constants and checks

The consecutive root and displacement lie respectively in

    0.764950867389759566027391419412588525 + [0,10^(−36)],
    −1.313908290387167208883521 + [−10^(−24),0].

The installed menu has no fractional Gaussian zero operation. Independent crossing.py and crossing.log use rational enclosures. Divide the T54b integral at α=1/2 by the positive first moment. The normalized expression is t−Σ_{k≥1} u_k z^k/k!, where

    t=2√2 Γ(3/4)/Γ(1/4),  u₀=−t,  u₁=1,  u_{k+2}=(k−1/2)u_k.

These follow by integration by parts and the substitution y=u²/2. On [0,1] the omitted tail from k=99 is bounded by twice the first two omitted terms at one by the recurrence. For Γ(i/4) substitute y=v⁴, integrate the exponential series through degrees 1099 and 1100 on [0,4] for lower and upper bounds, and add 2^(−256) for the upper tail. Integer square root bounds √2. The two endpoints of the resulting t interval suffice by linearity. Bisection used 140 steps.

For the displacement, Machin's formula with alternating arctangent series gives rational π bounds. Use the harmonic expansion at 128 through the term 1/(132·128^10), with the first omitted Bernoulli term bounding the error, and combine the log terms as (1/2)log(8π/128). Duck GEN5_LOG_EVALUATE at 256 bits returned COMPLETED for THREE108_SHIFT0 and THREE108_SHIFT1, no control_outcome. See shift0.json, shift1.json and their .submitted.json and .return files. The two rational enclosures give the stated interval.

## T57. A sharper integrated bound under RH

In T46 take d=1/(√L H). Then

    log E_X(M) ≪ √L/H.

For x=log |t|≤L^(1/4) the T43 logarithmic estimate costs O(L^(1/4) H). For larger x put h₀=log x≥H/4. Where dh₀<1 the logarithm of the integrand after dt/|s|² is replaced by its x-coordinate value is at most

    O(H)+(x/h₀) log(C/(x h₀ d)).

Indeed the O(x/h₀²) coefficient error times the positive log costs O(x/h₀). The positive part of the second term is O(√L/H) since h₀≥H/4. Above x=C'√L for a sufficiently large C' the second term is at most −x/h₀. For dh₀≥1 use −x+O(x/h₀+H) directly. Integration and untilting at cost dL give T57. Thus T44's linear branch persists with Y=L^A for 1<A<2 under RH in the form

    log E_X(V_S) ∼ 2 Σ_{i∈S}(p_i^(−1/2)+q_i^(−1/2))

for n≍Y/log Y. Indeed the upper bound follows from the dilation product and T57. For the lower bound take d=1/(√L H). The real transform has log magnitude equal to the indicated sum without the factor two up to little-oh of that sum. To discard the part beyond L one needs a larger tilt. Specifically take instead d=C₁√Y/(L log Y) with C₁ sufficiently large, so d log Y=o(1). On the line with d/2 the completed tilted norm is at most exp(O(√L/H)) by the same integral estimate and monotonicity. The reciprocal product costs at most its real value there. Cauchy–Schwarz now saves exp(−dL/2) times a polynomial in L on the omitted tail, enough to retain the real transform through L. A second Cauchy–Schwarz gives the asserted norm rate.

## T58. Removing the smoothing in integrated observations

Here Y=L² again. Under RH, T47 has a stronger high frequency extension. For fixed batch density there are c,c'>0 such that

    |B(σ+it)|/B(σ) ≤ exp(−c' K)
       for L≤|t|≤exp(c L),     σ=1/2+O(1/log Y).

To see it choose a nonnegative smooth compactly supported function φ equal to at least one on [0,log C]. For T≥L the explicit formula on RH gives

    |Σ Λ(n)n^(−1/2−iT) φ(log(n/Y))| ≪_φ log(2+T)+√Y/(1+T)².

Indeed invert the weight against −ζ'/ζ on the right then shift to Re s=−1 with the variable s denoting the argument of ζ. The Mellin factor is Y^(s−1/2−iT) times the bilateral transform of φ at s−1/2−iT. This transform decays faster than every inverse power of the imaginary part on fixed strips by integration by parts. The unit interval zero count controls the sum over zeros on the critical line, the pole gives the second term, and the functional equation bounds the left edge. Horizontal edges vanish on the T43 heights. The zero-frequency sum is O(√Y) by ψ(u)≪u.

Apply the squared trigonometric polynomial of T47 with **fixed** J. Its sum weighted by Λ(n)n^(−1/2)φ(log(n/Y)) is at most C₀√Y/J+C₁ log(2+J|t|). The selected smaller primes carry total weight ≫√Y. Choose J sufficiently large then c sufficiently small. A fixed fraction of this weight is outside the arc of radius 1/J of zero modulo 2π. This gives the asserted loss. The bound uses all primes only for the upper estimate of exceptional weight, so it applies to arbitrary dense subsets.

### T58a. The full unsmoothed energy at and below the transition

For the fixed matching of T53 with 0≤α≤1/2, take the **raw** V_S under RH, and μ,λ,z,g,F_α as in T54. Uniformly for z bounded below,

    E_X(V_S) ∼ B(1/2)² g² λ^(−1−2α) ∫_{−∞}^z F_α(y)² dy.

For z→+∞ the integral tends to Γ(α+1/2)/(2π) by Plancherel. The same formula holds unconditionally for W_S, with its own g.

Use σ=1/2+1/L. The outer squared norm of the raw transform, divided by B(1/2)², is smaller than every power of L^−1. Indeed T47 and T43 give this up to height L outside |t|<1/log Y. From L to exp(c L) apply T58, observing that the full integral of |P(s)/s|² is ≤exp(O(L/H²)) by the T57 calculation with d=1/L. In that calculation the positive maximum is O(L/H²) because x log(C L/(xH))≤O(L/H), and the decaying portion starts at C'L/H. Beyond exp(cL) the log bound there is ≤−c'' x log h₀/h₀ for large L, giving the tail directly. For the companion take T47 to its full height and then use the cubic decay, which costs only a polynomial in L in the numerator.

On the inner line set w=λ/L+iτ. After removing the phase from μ the normalized transform is

    λ^α G(1/2+w/λ) B(1/2+w/λ) exp(wμ/λ)/(g B(1/2)).

It tends in L²(dτ) to (iτ)^α exp(−τ²/2) by the Gaussian bound and Taylor expansion of T54. Its inverse at y=(u−μ)/λ is the normalized physical profile

    exp(−(u−μ)/L) exp(−u/2) V_S(exp u) λ^(1+α)/(g B(1/2)).

The inverse limit is F_α by moving its defining line to zero. On 0≤u≤L the untilting multiplier exp((u−μ)/L) is bounded and tends to one for bounded y. The lower endpoint in y tends to −∞. This gives the stated equivalent, since for z bounded below the limiting mass through z is bounded away from zero. The proof for the companion is identical after the outer estimate.

### T58b. Ordinary integration and thinner intervals

In T54–T56 the raw profile may on RH use ordinary U instead of V*, with G=P/(s(s+1)). In fact it may use just the average of V_S on [(1−X^(−ε))X,X] for some sufficiently small fixed ε>0, with the original g and g₁. For W_S no smoothing is required. Here are the high frequency details, since the branch estimates need errors smaller than all fixed powers of L^−1.

Take the near line used in T54 or T55. Between heights L and exp(cL) move the line to 1/2+v/log Y, where v is the larger of the near-line scaled tilt and a small fixed v₀>0. The increase of the real exponential X^σ B(σ) costs at most exp(v₀K), by monotonicity of B. The T58 loss holds uniformly over this compact range of v. On the displaced vertical T46 costs O_{v₀}(log |t|/log log |t|) in log reciprocal for log |t|≥√L, and O(√L H) below. Choose v₀ small compared with c' then c smaller if necessary. Integration with dt/|t| up to exp(cL) now retains exp(−Ω(K)) relative error. The lower horizontal costs exp(O(H²)) before the T58 gain. At the upper horizontal the reciprocal costs at most |t|^(1/2+o(1)) by T46 on every near line with d≥1/L, and the 1/s gives exponential decay. For the bounded-z near line and the negative-side saddle d≥1/L holds eventually. For the positive-side slit use the starting line d=1/L. Above exp(cL), the extra average multiplier is O(X^ε/|t|), so the same bound integrates with exponential saving for ε<c/4. The ordinary U multiplier 1/(s+1) works as well. On the central arc the thin average differs from one by O(X^(−ε)); the prefactor of U is incorporated directly in g and g₁. Below L the earlier arguments apply. All contour estimates remain valid for T55c's one-step difference by applying them to each of its two profiles. The companion follows directly by its cubic decay and T47.

## T59. A sign criterion with no omissions, using only integer division

Take the completed consecutive matching 5,7 then 11,13 and so on. For a positive integer n let ℓ(n) be its bit length. Given X integral, put k=ℓ(ℓ(X)). Initialize k registers at zero. For j=1,…,X perform

    a₀ = X M(j)
    for i from 1 through k, in increasing order
        aᵢ ← aᵢ + floor(aᵢ₋₁/j).

Use mathematical floor including for negative values. Then

    RH  ⇔  a_k > 0 for every sufficiently large integer X.

On RH, writing L=log X and h(s)=(s−1/2)^(1/2) h₀(s) as in T53,

    a_k ∼ c X^(3/2) 2^k L^(−3/2),       c=−h₀(1/2)/(√π ζ(1/2))>0.

Off RH the two signs of the output divided by X reach exponent Θ inside every sufficiently late constant-k block. Thus the remaining independent arithmetic task for this version is eventual positivity of **one integer** produced from the paired prefix by this recursion. It needs neither zeta inputs nor sampling parameters. The proof follows in T59a–d. The value of k has a margin explained by T60.

### T59a. Discretization

Put J₀(x)=M(x) and J_i(x)=∫₁^x J_{i−1}(v)dv/v. Then

    J_k(x) = (1/k!) Σ_{n≤x} f(n) log^k(x/n),
    ∫₁^∞ J_k(x) x^(−s−1) dx = P(s)/s^(k+1)    (Re s>1).

At each j≤X the error |a_i(j)/X−J_i(j)| is bounded by (C(1+L))^(i+1). Indeed |J_i(v)|≤v inductively, and for i≥1 its derivative has modulus at most one almost everywhere. J₀ is constant on each [n,n+1). Replacing the integral by the sum through j therefore costs O(1+L), including the endpoint. Propagating the previous error multiplies it by at most 1+L, while the new floor errors cost at most j/X≤1. For i=O(log L) the total is X^o(1). The same bounds show each register has O(log X) bits. This permits one streaming pass once the jumps f are available.

### T59b. The fixed-frequency calculation on RH

For now take k=C log L+O(1) for fixed C>0. Invert on Re s=1/2+1/L, justified by the completed bound on RH and decay at infinity. For each prescribed B>0 the part above a sufficiently large **fixed** height T is

    O(√X 2^k L^(−B)).

In detail |h(s)|≤L^O(1) there by absolute comparison. T46 implies that for any ε>0 and T sufficiently large, |1/ζ(s)|≤|t|^(ε log L) for |t|≥T and L large. Take ε<C/2, integrate with |s|^(−k−1), then enlarge T. This addresses arbitrary heights and multiplicities.

On the compact remaining segment one may shift a fixed distance left past the critical line, with a slit from 1/2 to the left. Here the factorization is valid all along the segment. Indeed T53 gives a factor ζ(2s)^(−1/2) times an analytic nonzero product locally on the line, using the same summation by parts on bounded imaginary intervals. ζ(2s) has no zero there by nonvanishing on Re s=1, and its pole produces the indicated branch. All finite local paired factors are nonzero there. The compact strip can be narrowed to exclude other singularities. Choose endpoints away from zeros. The horizontal errors are O(√X 2^k L^(−B)) on increasing the fixed T further, and the left vertical saves a fixed power of X.

The branch integral as in T55a gives c√X 2^k L^(−3/2)(1+o(1)). In fact on the slit s=1/2−u the factor (1−2u)^(−k−1) costs exp(O(ku)), negligible on the contributing scale u≈1/L. Each fixed pole ρ=1/2+iγ of multiplicity m gives

    X^ρ ρ^(−k−1) L^(m−1) (c_ρ+o(1)),

where c_ρ=lim_{s→ρ}(s−ρ)^m P(s)/(m−1)! is nonzero. The derivatives falling on the denominator cost O_m((1+k)^j) instead of L^j. This is the complete expansion to the precision needed, retaining conjugates.

### T59c. Why the specified bit length suffices

On RH the multiplicity satisfies

    m+1/2 < log(2|ρ|).

For details, the product of the completed ξ at zero and one gives Σ_γ 1/(1/4+γ²)=2+γ_E−log(4π)<0.05, summing both signs. This follows by subtracting the logarithmic derivatives at zero and one using symmetry and the Laurent expansion at one. Hence t=|γ|>6. In the real logarithmic derivative at 2+it the target contributes 2m/3 and all other contributions are positive. Therefore

    2m/3 ≤ 3/t² − (log π)/2 + (log |1+it/2|+1)/2 + 0.63.

Indeed Re ψ(1+it/2)≤log|1+it/2|+1 by Euler summation for the digamma function (the half-endpoint term and the periodic first Bernoulli integral cost at most 1/2 each). Also |ζ'/ζ(2+it)|≤−ζ'(2)/ζ(2)<0.63 by the decreasing integral bound Σ_{n≥2} log n/n²≤log 2/4+(1+log 2)/2 and ζ(2)=π²/6. Multiply the displayed bound by 3/2 and add 1/2. It is less than log(2t) at t=6 and its derivative is at most 3/(4t). This gives the inequality.

Now k=ℓ(ℓ(X))=(log L)/log 2+O(1). Every fixed residue in T59b is of smaller order than the branch term. Combining with T59a gives the stated positive equivalent.

### T59d. Off-line signs

On any interval of constant k with k=O(log L), apply Run 107 T8a–c as in T51, now with B(s)=1 and the extra multiplier s^(−k). On the fixed line c>1/2 it costs exp(O(k)); at the retained zero it has size exp(O_ρ(k)), also bounded below by exp(−O_ρ(k)), and each derivative divided by the value is O_ρ((1+k)^j) at order j. The same residue isolation gives both signs of J_k at size X^(Θ+o(1)) within sufficiently wide fixed log intervals, with X denoting their upper scale. The upper estimate follows from |M(x)|≪_η x^(Θ+η) and integration, losing at most a factor (Θ+η)^(−k). Moving to integers costs O(1) by the derivative bound, and T59a costs X^o(1). The constant-k blocks have log width tending to infinity. In particular neither sign can be eventually absent off RH.

## T60. The sharp coefficient of log log X on RH

Define

    C* = max_{γ>0} (m(ρ)+1/2)/log(2|ρ|).

This maximum is attained and lies strictly between zero and one. T46's kernel bound gives m≪log γ/log log γ for large γ, so only finitely many ordinates can compete with any fixed positive value. For k=⌊C log L⌋ the branch equivalent of T59 holds for every C>C*. For 0<C<C* there are both signs in every sufficiently late constant-k block, even on RH.

Indeed normalize J_k by √X 2^k. Write d=max_γ (m−1−C log(2|ρ|)), so d>−3/2. The terms attaining d are a finite sum of conjugate exponentials in log X, with complex coefficients after division by L^d bounded above and away from zero independently of the current block. All remaining terms are uniformly smaller by T59b. On any fixed large interval of log X within the block, freeze the normalized coefficients at the left end, at cost o(1). The mean of the real trigonometric sum is O(1/width), its mean square is bounded below by a positive constant for large fixed width by integration of distinct frequencies, and its absolute maximum is bounded. Both signs therefore exceed a fixed magnitude there. Integer sampling and T59a preserve them. At C=C* the positive branch and some frequencies have the same scale. Their relative amplitudes enter and no strict sign assertion is used here.

## T61. Why the integer staircase has two early reversals

For fixed X consider the whole sequence of registers as a function of depth k. Put L=log X, a=k/L, T v(j)=Σ_{m≤j}v(m)/m. For **any** compact subinterval of (1/2,1), the following estimate is unconditional, uniformly at its integer depths,

    (a_k(X)/X) / (L^k/k!) = D₀(a) − a D₀''(a)/(2L) + O(L^(−2)),
    D₀(s)=P(s)+H₀(s),
    H₀(s)=Σ_{n≥1} f(n) [Γ(n−s)/Γ(n)−n^(−s)].

The subscript distinguishes these functions from the earlier multiplier D and the branch coefficient h₀. For consecutive pairing D₀ has exactly two real zeros in (1/2,1), both simple, with

    0.51123046875 < r₁ < 0.51220703125,
    0.6522216796875 < r₂ < 0.6541748046875.

It is positive outside the intervening interval and negative inside. Thus on any such compact interval containing both roots in its interior, at sufficiently large X the signs in increasing depth are positive, negative, positive. Either change allows one zero. The two effective boundaries are

    k = r_j L + r_j D₀''(r_j)/(2D₀'(r_j)) + O(1/L).

This last statement specifies a real dividing value, with the indicated uncertainty. An integer depth farther away than the error has the corresponding sign. The increment of the normalized reading at adjacent depths near a root is D₀'(a)/L+O(1/L²), so no extra reversals are possible there.

These two boundaries are separate from the low-depth RH test of T59. The short error estimate of T59a was only intended at small depth. The regular term H₀ shifts the linear-depth boundaries and must be included.

### T61a. Comparing the two iterates

The total floor cost in units of X is bounded by Σ_{j=0}^{k−1} T^j 1(X). For 0<a<1 the generating sum of T^j 1 at argument a is ∏_{i=1}^X(1−a/i)^(−1)=O_a(X^a). This crude estimate at a itself would be comparable with the proposed scale. Use the **actual** floor injection, bounded at argument n by n/X. Since T applied to the sequence n returns n, its total propagated cost at X is at most k. This holds also at large depth.

The coefficient of s^k in

    Σ_{n≤X} f(n) ∏_{i=n}^X (1−s/i)^(−1)

is exactly T^k M(X), by listing weakly ordered summation indices. For J_k(X) the corresponding product is replaced by (X/n)^s. On |s|=a in a compact subinterval of (0,1) the product equals

    Γ(X+1) Γ(n−s) / [Γ(X+1−s) Γ(n)].

Subtract (X/n)^s. The gamma ratios at X and n, divided by the corresponding powers, differ from one by O(1/X) and O(1/n), uniformly by Stirling. Thus the sum of differences is O((1+L)X^max(Re s,0)). On a fixed small arc about the positive real saddle it is X^s H₀(s)+O(1), by summing the absolute tail and using Re s bounded strictly between 0 and 1. In particular H₀ is analytic there. All other arcs are exponentially smaller on the coefficient scale. This identifies the discrete correction for every a in compact subsets of (0,1).

For J_k itself with a>1/2 use the inversion in T59a, initially on Re s=1+1/L. Above height 3 the absolute cost is O(X(1+L)3^(−k)); the horizontal edges have the same bound after shifting the central part to Re s=a. This is exponentially smaller than L^k/k! by Stirling. There are no zeta zeros crossed. Indeed the product for ξ gives Σ_ρ Re(1/ρ)=1+γ_E/2−(log(4π))/2<0.025 without RH. One zero of real part at least 1/2 and height at most 3 would already contribute at least 1/20. The central integral can be deformed locally from the vertical to the arc |s|=a. For example join at fixed small height t₀ horizontally, starting at σ=√(a²−t₀²)>1/2. The function σ−a log|σ+it₀| is strictly smaller than a−a log a there and throughout the join, by Taylor expansion for small fixed t₀. The remaining vertical parts are exponentially small as well. Thus the main arc has amplitude P(s) in the same coefficient integral as H₀(s).

For either analytic amplitude F, expand through degree three at a. The constant coefficient scale is L^k/k!. On dividing by this scale, full circle integrals against s−a and (s−a)² give exactly zero and −a/L respectively, since powers s^j give the falling factorial (k)_j/L^j. The cubic gives O(L^(−2)), and the fourth-order remainder is O(L^(−2)) by Gaussian integration on the arc. This gives T61 as stated, and for the discrete correction alone throughout compact subintervals of (0,1).

### T61b. A reproducible interval certificate for both roots

The installed menu has no operation for the gamma series with the paired prime product. The independent enclosure in certD.py uses the supplied engine environment's python-flint 0.8.0 at 180 bits, with the retained Run 107 prime and Möbius sieves. Run with PYTHONDONTWRITEBYTECODE=1 and the interpreter specified in 00a_NATIVE_ENGINE.md. certD.log records the result. The preliminary floating point calculation discrete.py and discrete.log used 200000 as cutoff and located the two sign changes. The following separate argument controls all intervals and tails.

For 1/2≤s<1, log convexity of gamma and Jensen applied to a gamma variable of mean n give

    0 ≤ Γ(n−s)/Γ(n)−n^(−s) ≤ (n−1)^(−s)−n^(−s)       (n≥2).

Since terms with n=2,3,4 vanish, H₀≥Γ(1−s)−1−4^(−s)>0 by monotonicity of gamma on (0,1/2]. For s≥3/4 the stronger bound Γ(1−s)≥1/((1−s)(2−s)) follows by integrating 1−u against u^(−s) through one. Here |P(s)|≤(1−s)/(s(1−2^(−s))(1−3^(−s))) by the fractional-part zeta formula and paired factors at most one. The former lower bound for H₀ with the stronger gamma estimate exceeds this upper bound already at 3/4 and thereafter increases while the upper bound decreases.

On [1/2,3/4] define A(s)=log(h(s)ζ(2s)^(1/2)ζ(3s)), with the endpoint taken by continuity. For z=p^(−s) let

    l(z)=−log(1−z)−(1/2)log(1−z²)−log(1−z³).

Sum l(z) for all primes through M=39983 and add log(1−p^(−s)−q^(−s)) for each complete pair through M. This is the truncation of A. H₀ is truncated at N=40000. The sign test uses the equivalent analytic expression

    (H₀ ζ(s) ζ(3s) exp(−A))² [1+(2s−1)(ζ(2s)−1/(2s−1))] − (2s−1).

For s>1/2 its sign is that of D₀ since H₀>0 and P<0. Multiplication by the other positive factors also preserves simplicity at each root.

Here are bounds for reproducing the error radii of the interval calculation.

* H₀ tail at most N^(−1/2) by telescoping. With g_n=Γ(n−s)/Γ(n) its summand derivative before multiplication by f(n) is −log n (g_n−n^(−s))+g_n(log n−ψ(n−s)). Both quantities subtracted from each other are nonnegative since log(x−1)≤ψ(x)≤log x for x>1 by gamma log convexity. Each is at most (3/4)log n (n−1)^(−3/2) for n>N, the second by log(n/(n−s−1))≤2/(n−2). Summing gives less than 0.11.
* On every disk of radius 0.02 about the interval the omitted pair in A starts with (a−b)²(1/2+a+b) for a=p^(−s), b=q^(−s). The rest is ≤8p^(−4 Re s) by the log series and |a|,|b|≤M^(−0.48). Disjoint prime intervals give Σ|a−b|≤(0.77/0.48)M^(−0.48). Thus the tail is at most 0.52(0.77/0.48)² M^(−0.96)+8 M^(−0.92)/0.92 <0.0007. Cauchy bounds its derivative by 0.035.
* The finite sums were expanded through degree 91 at 5/8. On the circle of radius 1/5 both have modulus below 10^6. For the gamma terms use |Γ(n−s)|≤Γ(n−Re s) and the preceding convexity bound. For the logarithms compare the absolute series at Re s=0.425, where even 5^(−0.425)+7^(−0.425)<1. The geometric tail ratio through the interval is ≤5/8. The value error is ≤10^6(5/8)^92/(1−5/8) and the derivative error is bounded by differentiating this majorant in the radius. Both fit within the remaining allowances. The combined value and derivative radii used are 0.00501 and 0.15 for H₀, 0.001 and 0.05 for A.

Interval evaluation of the expression and its derivative on 107 dyadic cells gave successively positive, strictly decreasing, negative, strictly increasing, positive, with the four boundaries displayed above. The deflated zeta at 2s is evaluated directly. Endpoint signs come from the adjacent signed cells. This certifies both roots and excludes further roots in the range.

## T62. A two-term law for the last negative depth at every X

This strengthens T59 from a statement about blocks to a pointwise limit for a single integer profile. Use consecutive pairing, and continue the same updates through depth b_X=⌊ℓ(X)/4⌋. Let N(X) be the largest depth from 1 to b_X with negative output, or zero if there is none. Only the registers at X enter this definition. The ceiling b_X lies below the two linear-depth boundaries of T61.

For each upper zero ρ=β+iγ with β≥1/2 let d_ρ=log(2|ρ|) and m_ρ be its multiplicity. Define

    a* = max (β−1/2)/d_ρ,
    c* = max (m_ρ+1/2)/d_ρ    over zeros attaining a*.

Then unconditionally, as integer X tends to infinity,

    N(X) = a* log X + c* log log X + O(1).

The same conclusion holds with nonpositive in place of negative. In particular **RH is equivalent to all outputs from ℓ(ℓ(X)) through b_X being positive along any one unbounded sequence of cutoffs**. On failure of RH, every sufficiently large cutoff has a strictly negative register in this range. The result is independent of attainment of Θ. The maximum in a* is attained since a positive value can only be approached by a bounded set of heights. In that case c* uses a finite set. On RH all upper zeros attain a*=0 and c*=C* of T60. The height bound in T61a gives a*≤1/(2 log 6)<0.28, whereas b_X/L→1/(4 log 2) between 0.36 and 0.37.

### T62a. Uniform expansion up to the ceiling

Write k₀=a*L+c* log L. For k between k₀−D and b_X, D any fixed constant, the following formula is uniform. In units of √X 2^k the branch contribution is

    c (L−2k)^(−3/2) (1+o(1))

with c from T59. The upper pole terms, each to be added with its conjugate, are

    exp((ρ−1/2)L) (2ρ)^(−k) L^(m_ρ−1)
      [ (c_ρ/ρ) (1−k/(Lρ))^(m_ρ−1) + O_ρ(1/L) ].

Only poles through a sufficiently large fixed height are needed, with other errors o(L^(−3/2)). At right poles use c_ρ as in T59b with the corresponding order. The correction h is nonzero there. At critical poles T53 gives local continuation and nonvanishing as before. In particular each displayed leading coefficient has modulus bounded above and away from zero on the whole depth range for its fixed pole.

For a*>0 start on 1+1/L. Since k≥a*L/2, choose the fixed cutoff T so large that the absolute tails O(X(1+L)T^(−k)) are negligible. For a*=0 use the high frequency argument of T59b with k≥(c*/2)log L. Horizontal edges are negligible by the same estimates with bounded compact factors, taking T off the ordinates. In both cases shift the compact center to 1/2−η with a slit, taking η small after T. No poles strictly left of the critical line need be crossed. The left edge relative to √X 2^k costs exp(−ηL−k log(1−2η)), exponentially small for k≤0.37L. On the slit substitute y=(L−2k)u. The linear term in the exponent is −y, the Taylor remainder O(ku²) and the integrand has a uniform exponential majorant for small enough η. The residue expansion follows by differentiating exp(sL)s^(−k−1) to fixed order and retaining every term of top degree in L,k. This explains the extra factor relative to T59b.

T61a's product difference bound on |s|=a=k/L holds with an absolute constant also for 0<a≤0.37. Thus the total discrete correction before normalization is ≤O((1+L)exp(k)a^(−k)). Its log rate a(1−log a) is strictly below 1/2+a log 2 by a uniform margin on this range. The floor cost is at most k. These estimates justify using the same expansion for the integer recurrence after division by X.

### T62b. Detecting signs by varying the depth alone

Divide the formula further by L^(−3/2). The branch is positive, bounded above and away from zero. A pole's amplitude apart from fixed bounded factors is

    exp(((β−1/2)−a*d_ρ)L) L^(m_ρ+1/2−c*d_ρ) exp(−(k−k₀)d_ρ),

where a* and c* are the two constants above and a*d_ρ, c*d_ρ denote their products with d_ρ. For every fixed offset from k₀ only the poles realizing both maxima survive. For k≥k₀+D all terms are uniformly small compared with the branch once D is a sufficiently large constant.

For the lower bound take one of the surviving upper poles with largest d_ρ. It is unique since equal d_ρ and equal a* force equal real part, then equal positive ordinate. Put k=⌊k₀⌋−D+j for j=0,…,4. With D fixed sufficiently large the chosen pole amplitude dominates the branch and all other surviving amplitudes by any prescribed fixed factor, since shrinking the depth increases it fastest. Take X large after this choice. The leading coefficient is constant to o(1) across these five indices. The phase advances by −arg ρ per step. Here arctan 3<arg ρ<π/2, so the five angles cover the circle with maximum gap at most π/2 (including the closing gap). One cosine is ≥1/√2 and another ≤−1/√2 whatever the initial phase. Consequently both signs occur, with the negative one within bounded distance of k₀. This gives the stated two-term law even for exact integer outputs.

### T62c. An arbitrarily slow number of queried depths

Let J(X) tend to infinity as slowly as desired with J(X)≤L^(1/4). At each cutoff inspect only the five consecutive depths starting at

    ⌊ℓ(X)/(4j)⌋ − ⌊√ℓ(X)⌋,       2≤j≤J(X).

Positivity of all these numbers along an unbounded sequence is again equivalent to RH. They are read from the same pass. On RH these depths lie in the positive range of T62 for large X. Otherwise select a fixed j so that a=1/(4j log 2) is positive and less than a*. The largest exponent β−1/2−a d_ρ is then strictly positive. The compact contour argument in T62a applies here with a/2 in place of the lower linear slope. A finite set attains the largest exponent. The subtracted depth is important when maximizing lines meet exactly at this slope. Among tied lines the largest d_ρ wins by an exponential in √L, dominating even different multiplicities. T62b gives both signs.

## T63. Five adjacent sublinear depths at a single cutoff

Write L=log X, H=log L, M₀=L/H. Use a uniformly chosen integer k in [4M₀,8M₀]. Read only

    a_k, a_{k+1}, a_{k+2}, a_{k+3}, a_{k+4}

at this X, using T59's integer recursion. As X grows the following conclusions hold.

* On RH **every** such block is positive for large X by T62.
* For Θ>1/2 the fraction of these blocks having both signs tends to one. In probability the maximum positive and maximum absolute negative reading, each divided by X, have log exponent Θ.
* If Θ>1/2 is attained, the last conclusion holds uniformly over the blocks. If it is unattained, a stronger sign pattern holds on a fraction tending to one. Each reading is opposite to the reading two steps later, and each of the five absolute values divided by X has exponent Θ.

Thus a deterministic test is the proportion of blocks showing both signs. Its only possible limits are zero and one. The random choice describes the cost of querying the profile, leaving the same recursion up to the chosen depth. The result applies to every sufficiently large X, including an arbitrarily sparse sequence.

### T63a. Reduction to a short pole sum

Suppose Θ>1/2. The uniform difference and floor estimates in T61a and T62a allow J_k(X) in place of a_k(X)/X, with absolute error X^o(1). Choose c strictly between 1/2 and Θ by Run 107 T8b. Take height T between √L and √L+1 with the same horizontal avoidance. Initial inversion on Re s=1+1/L costs O(X(1+L)T^(−k)) on the tails, negligible here. On moving the center to c, the left integral costs at most X^(c+o(1)) by the disk bound exp(O(log² T)), and the horizontal integrals are negligible. The residue sum has at most O(√L H) terms with multiplicity. We will also use

    |J_k(X)| ≤ X^(Θ+o(1))

uniformly by integration of the completed upper bound. Constant changes in the depth endpoints do not affect the argument.

If Θ is attained, keep only its lowest upper pole ρ and conjugate at leading order. For details, on the line Θ+1/L up to T the reciprocal bound is exp(O(H²)) by the same disk method with separation 1/L on the right of every zero. The paired correction is uniformly bounded there. Move first to this line. The part beyond any fixed height R>|ρ|+1 costs O(X^Θ exp(O(H²)) R^(−k)), exponentially small in k relative to the desired term. On the compact remainder move to a fixed line strictly left of Θ close enough to cross only the edge poles there. Take R off all ordinates. The new horizontals have the same R loss and all other edge poles have strictly larger modulus. The residue at ρ is

    X^ρ ρ^(−k−1) L^(m−1) (c_ρ+o(1)),

since k=o(L). Its five phases give the attained case as in T62b.

### T63b. Rotating the high poles when Θ is unattained

Fix a large constant T₀ and leave out the poles of ordinate at most T₀. Their contribution and the contour error are O(X^b) for some b<Θ since there are only finitely many such poles. For the remaining upper poles define the entire function of complex depth v

    F(v)=Σ_{ρ} Res_{s=ρ} [X^s P(s) s^(−v−1) exp(iπv/2)],

using the right-half-plane logarithm of s. Let A(v),B(v) denote the analytic extensions of its real and imaginary parts on the real axis, obtained by reflection. At real integer k the retained sum is

    2 (−1)^(k/2) A(k)      for even k,
    2 (−1)^((k−1)/2) B(k)  for odd k.

Both A and B are real exponential polynomials with exponents

    −log |ρ| ± iδ_ρ,      δ_ρ=π/2−arg ρ ∈ (0,1/γ].

At pole order m the polynomial has degree m−1. The leading coefficient is nonzero since the original pole has exactly that order. Distinct upper poles have distinct exponents, including after reflection.

### T63c. The small sets have negligible real length

Divide [4M₀,8M₀] into a fixed number of equal cells of length M₀/8. On the complex disk of radius M₀ about each midpoint both A and B are ≤X^(Θ+o(1)) in modulus. Indeed express the residue sum by the rectangle from c to Θ+1/L, bottom at positive T₀ off the ordinates and top at T. On the disk Re v>0 and |Im v|=O(M₀), so the multiplier costs at most exp(O(M₀)) for T₀>1. The boundary estimates above give the claimed uniform bound, independently of separations among the enclosed zeros.

On each real cell the maximum modulus of **each** of A,B has exponent Θ. To verify the lower bound fix any retained target ρ, eventually below T, and write λ=exp(−log|ρ|+iδ_ρ). On the real unit shift operator E use

    (E−λ)^(m−1) ∏_{λ'≠λ} (E−λ')^(m'),

including the reflected roots with their orders. All nodes fit in the cell since the degree is O(√L H)=o(M₀). The sum of the absolute coefficients is exp(o(L)). The target output at a starting depth v has modulus

    |λ|^(v+m−1) (m−1)! |leading coefficient| ∏ |λ−λ'|^(m').

For a fixed target the distances to every other node have a positive lower bound, since the only accumulation point is zero. The leading coefficient has size a positive fixed constant times X^β, from the top power of v in the residue. The whole expression is X^(β+o(1)). Taking the supremum over fixed targets gives the lower bound, without a rate for the approach to Θ.

For every fixed ε>0 the subset of a cell where either modulus is at most X^(Θ−ε) has relative length tending to zero. For if one such set has proportion ≥p>0, take n=⌊ηL⌋ distinct points in it separated by at least p times the cell length divided by 2n (greedy exclusion suffices). Lagrange interpolation bounds the interpolant on the cell by X^(Θ−ε)(C/p)^n using factorial denominators. The contour remainder on the surrounding disk is O(X^(Θ+o(1))(2/15)^n) by the ratio of products of distances. Choose η small after p,ε. Both bounds contradict the maximum just obtained.

### T63d. From length to integer samples and signs

A real exponential polynomial with conjugate exponents u_j±iδ_j, each used m_j times, has at most

    O(1+Σ_j m_j(1+D |δ_j|))

distinct zeros on a real interval of length D, also allowing a constant term, unless identically zero. Here is a direct argument. Divide into intervals of length less than π/|δ_j|. On each, the operator (d/dv−u_j)²+δ_j² costs at most two zeros by Rolle. In fact after removing exp(u_j v), take a strictly positive cosine solution h on the interval. The operation on y is (h²(y/h)')'/h. Use a partition with lengths at most π/(2|δ_j|) and avoid zeros at internal boundaries. Apply one operator at a time, repartitioning for each factor, reducing the multiplicity by one. A constant term can be removed by one derivative. Stop with a single sinusoid times an exponential, whose count is bounded directly. This gives the sum of the costs rather than their product.

Apply the estimate to A,B and to each shifted by ±X^(Θ−ε). By Run 107 T8a,

    Σ_{γ>T₀, β>c} m_ρ /γ → 0      as T₀→∞

where this sum uses distinct upper zeros. The number of threshold and sign boundaries is bounded by O(√L H)+O(M₀) times the tail sum in the second term, more explicitly O(√L H + M₀ Σ_{γ>T₀,β>c} m_ρ/γ). The constants in the Rolle estimate are absolute. Thus, for fixed T₀, the integer points inside the small sets are bounded by their real length plus the same boundary count up to a constant. Discard also samples within five of any zero of A or B. For any requested exponent accuracy first take T₀ large, then ε smaller than both that accuracy and Θ−b. Outside the discarded samples the retained part determines the sign and magnitude. The signs of A and B are each locally constant over the block, so the parity factors force opposite signs two indices apart. Letting T₀ grow gives the fraction-one claim of T63.

### T63e. Distinguishing an attained edge from an unattained one

In the attained case the limiting fraction of adjacent opposite signs in the same depth interval equals arg ρ/π for the lowest upper edge pole. In the unattained case it is 1/2, since each four-step sign pattern with opposite signs two apart has precisely two changes in four steps when continued periodically. On RH it is zero.

For the attained case the main cosine advances by a fixed angle θ=arg ρ strictly between zero and π/2. Across a run of n consecutive indices the number of sign changes is nθ/π+O(1) for the exact cosine, with an endpoint convention if a sampled value is zero. A small uniform additive perturbation relative to amplitude can change only values close to a zero, and those indices are isolated with neighboring values of opposite signs. Each such triple contributes one change regardless of the middle sign. If an output is exactly zero, delete it when counting changes. This argument is independent of rationality of θ/π. In the unattained case deleting the negligible exceptional set changes the normalized count by o(1). Thus the three limiting cases are distinct and use only signs.

## T64. Reading Θ from the signs at one cutoff

The same single pass of T62 permits a quantitative readout. The input to the following decoder consists of X and the signs of the registers at X. No absolute values of those registers enter. Throughout T64–T65 take the completed consecutive pairing.

Put L=log X, H=log L, A=1/3, w=⌊√L⌋, a_min=1/√H. For large X use disjoint complete blocks of w consecutive integers k with k/L in [a_min,A], starting from the left. Use slope cells [k₀/L,(k₀+w)/L] for blocks beginning at k₀, omitting a final block if its cell is not contained in the interval. Each cell receives angle

    θ_X = min(π/2, π · number of adjacent sign changes inside block / w).

Delete exact zeros before counting, or give them either sign consistently. Leftover endpoint pieces receive angle zero. The data need only about L/3 bits if ties are arbitrarily assigned.

For a>0, y≥0, 0≤θ<π/2 let d(a,y,θ) be the nonnegative solution of

    exp(d) cos θ = 1+2y+2ad,

capped above at 1/(2a). For θ=π/2 use the cap. Here a≤A. The root before capping is unique by convexity and the positive derivative at a crossing. Starting at y(A)=0 integrate **backwards** to a_min,

    −y'(a)=d(a,y(a),θ_X(a)).

Then

    1/2+y(a_min) → Θ.

One may also use one explicit backwards Euler step per cell with the right endpoint slope. The total additional error tends to zero. T64a–b explain why the sign data carry this information. T65 handles uniformity at shrinking slopes, including arbitrary close poles. This quantitative readout differs from T62's simpler yes/no test, which uses no integration in the decoder.

### T64a. The envelope and its angle

For comparison in the argument only put

    G(a)=max(0, sup_{β≥1/2, γ>0} [β−1/2−a d_ρ]),   d_ρ=log(2|ρ|).

It is convex, nonincreasing, continuous down to G(0)=Θ−1/2 by taking fixed zeros, and G(A)=0. Away from zero the positive portion has only finitely many slopes on each compact subinterval, since d_ρ≤1/(2a) for contributing poles. Where G>0 with a unique maximizing upper pole, let θ=arg ρ. Elsewhere on G=0 use θ=0. Ignore isolated ties. Then −G'=d_ρ when the pole is active. Since β=|ρ| cos θ, the exact differential relation is

    −G'=d(a,G,θ).

There is no hidden height normalization in this equation.

For each fixed a strictly inside a positive linear segment, the normalized sign-change count tends to θ/π in a block containing a. Indeed shift the contour as in T62a with cutoff sufficiently large after a. In an open neighborhood of a the dominant pair has an exponential gap over all other terms and the branch. Its phase on the block advances by −arg ρ at each step plus o(1) total variation from the slowly changing residue polynomial. The argument of T63e therefore applies. At each fixed point above a* the signs are positive for large X by T62. Consequently, for every fixed a₀>0,

    ∫_{a₀}^A |d(a,G(a),θ_X(a))−d(a,G(a),θ(a))| da → 0

by bounded convergence. On RH the convergence extends immediately to a_min by T62. For Θ>1/2 one must also account for an increasing number of changes of maximizing poles near zero. T65 supplies that step.

### T64b. Stability

Before the cap, implicit differentiation gives a y derivative bounded by 1/(1/2−A)=6 and an angle derivative of magnitude at most 3 tan θ. The cap preserves the y Lipschitz bound. For a≥a_min the angle Lipschitz bound after capping is O(exp(√H/2)), since at and below the cap cos θ≥exp(−1/(2a)). At fixed angle and y the a derivative before capping is bounded by 6d and the cap has derivative of magnitude at most H/2. Thus the Euler error on one cell of length Δ is O(HΔ²), and discrete Gronwall gives total error O(Hw/L). Continuous Gronwall bounds the difference from G(a_min) by a fixed constant times the integral discrepancy of T64a extended down to a_min. Finally G(a_min) tends to G(0).

## T65. Uniform local rotation without a pole spacing hypothesis

Suppose Θ>1/2. Fix c in (1/2,Θ) using Run 107 T8b. Choose a small fixed a₀>0 so that G(a)+1/2 exceeds c by a fixed positive margin on [0,2a₀]. In [a_min,a₀] all except slope length L^(−1/10+o(1)) have

    |θ_X−θ| ≪ L^(−0.07).

This suffices for the integral discrepancy by the cap and the L^o(1) angle Lipschitz bound. We provide details since ties and near cancellations could otherwise change an inference from signs.

### T65a. Boundary of the winning group

Take height T between exp(H^(3/5)) and that number plus one, avoiding ordinates as in T63a. The number n of poles counted with multiplicity in the rectangle from c to 2 is L^o(1). Initial tails and horizontal edges are negligible since k log T ≥ (1+o(1)) L H^(1/10). The left integral costs X^(c+o(1)), small compared with exp((1/2+G(a))L). Every maximizing pole in this range is inside: omitted higher poles lose at least a_min log T in exponent. The floor and product errors are negligible too, by taking a₀ small.

Let τ=L^(−1/10). Exclude all blocks within τ of any intersection of distinct nonparallel lines β−1/2−a d_ρ in the rectangle. Removing entire intersected cells increases lengths by O(w/L) per endpoint. This costs O(n²(τ+w/L)). On any remaining block the maximizing upper pole ρ₀ is fixed. Put d₀=log(2|ρ₀|) and β₀=Re ρ₀. For the upper poles group those close to this point in the distance

    |β−β₀|+|d_ρ−d₀|.

Choose a cutoff radius between τ and 2τ separated from all these distances by at least τ/(4(n+1)), using the longest available gap. A pole outside loses at least a constant times τ² in exponent. Indeed if |d_ρ−d₀|≥τ/3, distance to the intersection gives that loss. Otherwise the intercepts differ by at least 2τ/3, giving even more loss since a≤1/3. Group members satisfy |log(s/ρ₀)|≪τ at their centers s=ρ because the coordinates (β,log|ρ|) give the angle arccos(β/|ρ|) with uniformly bounded derivatives here.

Use contours around the poles made of boundaries of unions of small equal disks of radius between L^(−4) and 2L^(−4), choosing a radius avoiding tangencies. No component joins the group to its complement since the gaps between their distances exceed L^(−1/10−o(1)) and the distance function is Lipschitz. The group is also inside the contour rectangle by a fixed real margin and a large height margin for its winning center, from d₀≤√H/2. The T8b contour separation at c and T is polynomial in T, much larger than the disk radii. On these boundaries |P|≤exp(O(H²)) by the disk argument with minimum distance L^(−4). The total lengths are L^O(1). The ungrouped terms therefore cost at most

    X^β₀ |ρ₀|^(−k) exp(−Ω(Lτ²))

on the block, using absolute contour integrals, even for poles of very high multiplicity. Lower conjugates are treated by reflection.

### T65b. A local lower bound that avoids dividing by close pole gaps

Write the upper group contribution at complex depth v as

    X^β₀ ρ₀^(−v) F(v),       F(v)= (1/(2πi)) ∮ X^(s−β₀) (ρ₀/s)^v P(s) ds/s.

Use principal logarithms in the right half-plane. In a disk of radius 20w around the block midpoint,

    log⁺|F| ≪ wτ + H².

At the real midpoint this follows termwise on the group contours from the maximizing inequality, allowing O(L·L^(−4)) in log for displacement to the contours. Moving v costs O(wτ) since the logarithmic ratio is small. We need a lower bound somewhere near the midpoint. Bounds for separate residues could depend on arbitrarily small gaps.

Let E be the unit forward shift of v and z=ρ₀/s. There is a polynomial Q of degree less than the total group multiplicity, with sum of absolute coefficients ≤exp(L^o(1)), whose substitution z=ρ₀/s agrees through the full jets at all group poles with

    ζ(s)/(h(s)(s−ρ₀)).

At ρ₀ the singularity is removable. To verify the coefficient bound take the monic polynomial R in z of the transformed group poles with multiplicities. On the image of the group contours each distance to a root is ≥L^(−4−o(1)), by the explicit fractional linear map and the subpower height. For the displayed analytic function written as f(z), take the interpolant

    Q(z)=(1/(2πi)) ∮ f(u) [R(u)−R(z)]/[(u−z)R(u)] du.

The image contours are oriented positively about their groups. The divided difference is a polynomial with sum of coefficient magnitudes ≤exp(O(n)) there since roots and contours have bounded modulus. The denominator costs exp(O(nH)), and f is polynomially bounded on these contours by the elementary zeta bound and uniform inverse correction bound. The integral agrees modulo R by Cauchy's formula. This construction handles all multiplicities directly.

Now Q(E)F at any real starting depth equals X^(ρ₀−β₀)/ρ₀ by residue calculus. The inserted jets cancel P at every pole except for the requested simple factor at ρ₀. Thus at some point within n+1 of the midpoint |F|≥exp(−L^o(1)). The use of the analytic reciprocal in the jet interpolation is related to TWO's T72–74 contour method.

### T65c. Converting the analytic estimate to a count of signs

Take that point as center. Jensen gives O(L^0.41) zeros in the disk of radius 8w by the preceding upper and lower bounds. In a disk of radius between 6w and 7w avoiding boundary zeros, remove the interior zeros by disk Blaschke factors. The quotient is bounded above in log modulus by O(L^0.41), and below by −O(L^0.41) on the central disk of radius 2w by Harnack applied to a constant minus the log modulus. The derivative of its analytic logarithm there is O(L^0.41/w) by the interior harmonic gradient estimate (use a slightly larger disk for the lower bound). Its argument therefore has total variation O(L^0.41) through the block.

Remove all integer samples within two of the real projection of any removed zero. At each remaining point the product of the Blaschke factors has modulus at least exp(−O(L^0.41 H)), since each factor has modulus ≫1/w. Their total argument variation on the remaining segments is O(L^0.41): each linear numerator and denominator has variation at most π along a straight interval avoiding its zero. Thus relative to the leading amplitude the outside errors are exponentially small at all retained samples. Remove as well the steps where the residual argument varies by more than 0.1. Only O(L^0.41) samples or steps in total have been discarded.

On every other run the main phase decreases by θ=arg ρ₀ plus the residual error per step. Each decrement is between 1 and 2. The number of sign changes of its real part is the total phase decrease divided by π up to bounded endpoint error per run. An exponentially small relative perturbation may affect a point near a cosine zero, but the two neighbors have opposite signs at such a point. The count between them remains one. This also handles exact zeros. Restoring the discarded samples costs O(L^0.41) in total. The count therefore equals wθ/π+O(L^0.41), yielding the claimed angle bound and completing T64.

## T66. An arbitrarily slowly growing number of signs suffices

T64's estimate of Θ works with the following sparse samples of the **same** T59 register sequence. The assertion concerns the signs read and retained. All preceding intermediate updates needed to compute a sampled register must still be made.

Choose any integer U tending to infinity with U≤log L. For large enough U subdivide

    [4/log U, 1/3]

into U³ equal slope cells. In each cell read w=U⁴ consecutive register signs centered as closely as possible at L times the midpoint. Assign the entire cell its T64 empirical angle from those w signs. Apply the same backwards equation from 1/3 to 4/log U, or its right-endpoint Euler steps. Then

    1/2 + final y → Θ.

Thus U⁷ sign bits suffice. Given any diverging bit budget, taking U to be the integer part of its seventh root capped by log L gives a decoder within budget, with no lower growth condition. This is an asymptotic construction. It requires log U>12 even for the displayed interval to be nonempty.

### T66a. Relative control of a cluster on a short block

The following interpolation removes the dependence of the rotation error on log L in T65. Let

    f(v)=Σ P_j(v) exp(δ_j v),    |δ_j|≤τ,

where n is the total of 1+deg P_j. On a disk of radius 20w about the center v₀ of a real block of length w,

    max |f| ≤ exp(O(n+wτ)) max_{0≤j<n} |f(v₀+jh)|,
    h=w/(100(n+wτ)).

Indeed the nodes exp(hδ_j) are within 1/50 of one. For any target v in the disk interpolate z^((v−v₀)/h) at these nodes including derivatives through the polynomial degrees, by the same contour formula as T65b on |z−1|=1/2. The analytic numerator is at most exp(O(n+wτ)) by the bounded log on this disk, while the monic denominator and divided difference cost exp(O(n)). Applying the interpolating polynomial to the shift by h at v₀ gives exactly f(v). This follows first on each exponential and then by differentiation in its exponent. It controls analytic growth by the actual local scale, even if many terms almost cancel.

### T66b. The sparse angle estimate

On every fixed compact slope interval away from zero the convergence in T64a still holds for almost every slope as w→∞, since the new slope cells and the sample blocks divided by L have lengths tending to zero. The cap permits bounded convergence there. On RH the positive range of T62 covers all cells. It remains to justify the lower end when Θ>1/2.

Use c and a₀ as in T65. Take height between U and U+1 and n=O(U log U) for the total pole multiplicity in the rectangle. The omitted tail costs X^(−3+o(1)) since k≥4L/log U up to rounding. Take τ=U^(−10). Discard any slope cell meeting the τ-neighborhood of a line intersection. At most O(U² log² U) cells are lost by the count of line pairs and the cell width. Their total possible integral cost is O(log³ U/U) using the cap. In every remaining low-slope cell the T65a group is valid at its sample block, with losses exp(−Ω(Lτ²)) outside. Here Lτ² dominates every fixed power of U because U≤log L. The separated contour disks and the jet interpolant in T65b still give a local absolute lower bound exp(−O(n log L)) for the maximum of |F| on the real block. This is sufficient to absorb all outside errors.

Within the group, F is an exponential polynomial of the form in T66a with exponents log(ρ₀/ρ) of size O(τ). Apply T66a and divide by the maximum over its indicated real samples. Now the disk log upper bound and the resulting Jensen zero count are O(n+wτ), independently of L. Repeating T65c gives

    |θ_X−arg ρ₀| ≪ (n+wτ+1)/w ≪ log U/U³.

For clarity, the lower bound off the projected zero neighborhoods relative to this new normalization is exp(−O((n+wτ+1) log w)); multiplying by the absolute lower bound still beats the outside error. The active angle is constant throughout each good cell. The angle Lipschitz cost after capping is O(U^(1/8)), so the discrepancy has integral tending to zero. The Euler error is O((log U)²/U³). This establishes the sparse readout.

## T67. A direct decoder with two summation rules

A second construction recovers Θ from two angles by elementary trigonometry. It avoids solving the backwards equation. For the same U take U³ equally spaced midpoint depths k/L in [4/log U,5/log U], rounding k to integers. For each selected depth begin two sequences at a_k(j). Continue the harmonic rule in one. In the other apply the ordinary arithmetic mean with floor,

    b₀(j)=a_k(j),      b_{r+1}(j)=floor((Σ_{i=1}^j b_r(i))/j).

Use the first w=U⁴ output signs at X in each sequence to calculate the angles θ₀,θ₁ by T64's sign-change count. For each pair return 1/2 if θ₀≤1 or either angle is outside (0,π/2) or θ₁≥θ₀. Otherwise return the following number clipped to [1/2,1],

    cot θ₀ / (cot θ₁−cot θ₀).

The median of these U³ numbers tends to Θ.

To verify the new rule, put C v(x)=x^(−1)∫₁^x v(t)dt. Its Mellin multiplier is 1/(s+1). The difference between b₀(j)/X and J_k(j) is X^o(1) uniformly in j≤X, by the product bound of T61a at a=k/L=o(1) and the actual floor cost. The functions J_k have |J_k(x)|≤x and slopes bounded by one. Further continuous means preserve these bounds by integrating from zero with zero extension below one. The discrete mean costs at most one in quadrature error and 1/X in new rounding error per level. It propagates prior sup error with factor at most one. Thus b_r(X)/X agrees with C^r J_k(X) to X^o(1) for r≤w.

On RH the harmonic sequence is positive by T62, giving the default reading. Off RH all these slopes are eventually below a₀. The same O(U² log² U) exceptional cells as in T66b can be dropped for the median. In a good cell the two upper cluster sums at depth increment r have multipliers s^(−r) and (s+1)^(−r) respectively. For the second sum the exterior gap persists since w log U=o(Lτ²). With the normalization (ρ₀+1)^r in place of ρ₀^r the group exponents are log((ρ₀+1)/(ρ+1))=O(τ). T65b's polynomial now interpolates in the variable (ρ₀+1)/(s+1), and the same distance and jet bounds hold because its derivative and reciprocal derivative cost only powers of U on the group. The target modulus after canceling the pole is unchanged up to a bounded power of U. This gives the same two angle errors O(log U/U³), about arg ρ₀ and arg(ρ₀+1).

The two true cotangents are β₀/γ₀ and (β₀+1)/γ₀. Their difference is at least 1/(U+1), so the measured ratio returns β₀+o(1) uniformly on the good cells. Finally β₀→Θ uniformly there since β₀≥1/2+G(a) and all sampled slopes tend to zero. This gives the median assertion even when the right edge is unattained.

## T68. Return to Run 107 T35a using only unsigned two-step defects

There are two direct routes from the digit source to the depth tests. The first takes the literal Run 107 THREE T32–35 comparison. The second takes the finer bit of Run 107 T27 and this report's T10. Both use X for the last integer register site, L=log X. Each depth passes its updated value at the current site immediately to the next depth.

### T68a. The literal defect word determines the walk exactly

Recall D_j=b(2j²)−2b(j²) and

    Q_j=64 Σ_{t≤j} ℓ(t)³,
    d_j=⌊j/2+1/4+D_j/Q_j⌋,     f_j=d_j mod 2.

Given only the equality bits 1_{f_j=f_{j−2}} for j≥3, start c₂=1. At j keep c_{j−1} if the equality bit is one, otherwise complement it. Then

    S_i=Σ_{j=2}^{2i} c_j−i = d_{2i}−i = ⌊1/4+D_{2i}/Q_{2i}⌋.

Indeed d₁=0 and d₂=1. A single prime-power jump can add multiple base-54 digits. For the required square intervals use the explicit Run 107 T27a bound |ΔD_j|≤26j. Then

    |Δ(D_j/Q_j)| ≤ 26j/Q_j + 2(j−1)² ΔQ_j/(Q_j Q_{j−1}).

For j≥4, writing l=ℓ(j)≥3 and using Q_j≥32j(l−1)³ and Q_{j−1}≥64(j−1), this is at most

    26/(32(l−1)³) + (l/(l−1))³/16 < 1/2.

For j=2,3 check D₁=0,D₂=1,D₃=2 directly. The increments of d are therefore zero or one for all sites. Consecutive changes in a bit agree precisely when its two-step comparison is equality. This gives the identity with no unknown starting phase.

Use the source A₀(i)=Q_{2i}(1+S_i) and set

    A_{r+1}(j)=Σ_{i≤j} floor(A_r(i)/i).

The choice of the one unit offset makes

    Q_{2i}/4 < A₀(i)−D_{2i} ≤ 5 Q_{2i}/4.

### T68b. A one-sided arithmetic buffer

Write R(x)=ψ(x)−2ψ(x/2) as at the start of this report and let J denote continuous log integration from one, with input zero below one. Uniformly for 1≤k≤0.75L,

    A_k(X) = J^k [R(8x²)/log 54](X) + B_k(X),
    c X L³ ≤ B_k(X) ≤ C X L³

for some fixed positive constants and sufficiently large X. Indeed the digit rounding and variation of R across a square cell of side increment two in the index cost O(i) by Run 107 T27a (or O(i log i) by the trivial prime power bound). The difference of a discrete T step on the sampled R and its first continuous integral is O(X log X); use the interval bound and |R(8x²)|≪x² for the denominator variation on each unit cell. For higher steps the input derivatives are O(x), giving O(X) per new quadrature. Such errors propagate with T fixing the sequence i and T(i log(2i))≤i log(2i). The floors contribute at most kX. All these errors are o(XL³).

For the main positive buffer use T on sequences v(i)=i h(i). Then Tv(j)/j is the mean of h at a uniform integer of [1,j]. After k steps the resulting index is at least X times a product of k independent continuous uniforms under the ceiling coupling. The negative log of that product has mean k, so with probability bounded below it is at most 0.9L for k≤0.75L by Markov. On that event the index is at least X^0.1. Since Q_{2i}/i is comparable to (1+log i)³ the two buffer bounds follow. On RH the original source itself is positive for every sufficiently large site by Run 107 T32. Its finitely many earlier values do not spoil eventual positivity in this range, by the same index argument and the floor bound.

## T69. Removing the log-cubed buffer with the finer bit

This version has **an all-site lower bound on RH**. Use the bit e_j of T10 with e₀=0. It suffices to supply the equality bits 1_{e_j=e_{j−2}} for j≥2, starting c₁=1 and keeping or complementing as before. Set s₀=0 and s_j=s_{j−1}+2c_j−1. By T10, |s_j−D_j/(32j)|≤1. Use

    A₁(j)=Σ_{i≤j}(2+s_i).

For each higher level use a separate carry r, initially zero. At site j take the new value x=A_k(j) from the preceding level and do

    q=ceil((x+r)/j),
    r ← x+r−jq,
    A_{k+1}(j) ← A_{k+1}(j−1)+q,

starting each accumulator at zero. The sign convention is r∈(−j,0]. The accumulated rounding relative to T of that input sequence is

    −r_j/j − Σ_{i<j} r_i/(i(i+1)) ∈ [0,1+log j].

This is summation by parts, with the ceiling chosen to make the total error nonnegative.

On RH the retained bound U_j≤2j of Run 107 T28 gives A₁(j)≥(2−√2)j by Cauchy–Schwarz. T fixes j and the carry is one-sided. Therefore

    A_k(j) ≥ (2−√2)j     at every site and every positive depth on RH.

In particular a nonpositive value anywhere would force failure of RH. T70 gives the converse.

### T69a. Uniform comparison at linear depth

Put F(x)=R(2x²)/(32 log 54). For 1≤k≤0.75L,

    (3/16−o(1))X ≤ A_k(X)−J^k F(X) ≤ (61/16+o(1))X.

For the first level the input rounding costs at most one per site plus O(1/j) by the digit floors. On [j−1,j] the real R varies by at most (26j+O(1))log 54 by the two **individual weighted increments** bounded in Run 107 T27a. Consequently replacing F(j)/j by the integral of F(t)/t over that cell costs at most 26/32+o(1). The denominator variation is o(1) since F(t)=o(t²) by the prime number theorem. The missing initial cell has bounded cost. This yields 2±(1+26/32) as claimed at level one.

For higher levels, summing the absolute errors of a single quadrature over all input orders r≥1 gives o(j) at site j. Indeed the errors are bounded by the integral of |(J^r F(t)/t)'| plus bounded initial terms. The term involving J^(r−1)F is interpreted with J⁰F=F. For any fixed r, J^r F(t)=o(t²), and the geometric majorant C t²/2^r follows by integration. Thus the sum of the derivative bounds divided by the indicated t² is o(1) at large t, with summable majorants C·2^(−r) for each order up to a constant factor. To check propagation separately, split orders at a fixed large R. The tail after applying any number of T steps costs O(2^(−R)X), since T fixes j. Each fixed early error o(j) propagates as o(X) uniformly for k≤0.75L. For this use the uniform-index coupling of T68b with a sharper tail: the sum of k independent exponential variables has variance k, hence exceeds 0.9L with probability O(1/L). This also propagates the first-level o(j) error.

Finally the carry errors ≤1+log X at each stage cost at most

    (1+L) Σ_{r<k} T^r 1(X) ≪ (1+L) X^(3/4) (3/4)^(−k) = o(X)

by the product of T61a evaluated at 3/4. This completes the uniform comparison. It is important here to keep the signed carry rather than allowing an uncontrolled O(X) at each step.

## T70. A bounded-error law for the last negative depth from unsigned bits

At site X run either T68 or T69 through b=⌊ℓ(X)/2⌋. Define N as the largest depth 1≤k≤b with negative sign, using zero for the empty set. Let a* and d_ρ be as in T62. When Θ>1/2 let d_max be the largest d_ρ among maximizers of a*. Then

| source | RH | Θ>1/2 |
|---|---|---|
|Run 107 T35 unsigned defects via T68|N=0 eventually|N=2a* L−(3/d_max) log L+O(1)|
|T10 unsigned defects via T69|N=0 at every site|N=2a* L+O(1)|

Thus the arithmetic goal can be stated with T69 as positivity at **one site across its active depths** along any unbounded sequence. The independent positivity estimate is still open. The entire procedure to obtain these signs after the binary source is addition, comparison and Euclidean division, with no cutoff scaling of the initial data. One may compute every site in a pass with the maximum depth fixed by the largest desired site.

### T70a. Transform and phase

For input R(mx²)/C on x≥1 with m=8,C=log 54 or m=2,C=32 log 54, the Mellin transform is

    −m^(s/2) (1−2^(1−s/2)) (ζ'/ζ)(s/2)/(Cs) − E_m(s),

where E_m subtracts the integral over 0<x<1, entire because the input vanishes near zero. This follows by substituting t=mx² and summing the prime-power jumps. The pole at s=2 is removable. Every pole of interest at s=2ρ, β>1/2, is **simple** with nonzero residue

    −m^ρ (1−2^(1−ρ)) m_ρ /(Cρ).

There is no loss from high multiplicity. The factor in parentheses is nonzero since β<1. Iterating J multiplies by s^(−k).

For k/L in a fixed compact subinterval of (0,0.75], take a sufficiently large fixed contour height as in T62a, now starting at Re s=2+1/L. Shift its compact part to 1−η, with η>0 small enough to cross no poles strictly left of one. Critical poles on that compact segment contribute o(X) since |2ρ|>6. The left edge is o(X) because 1−η−0.75 log(1−η)<1 for small η. The tails and top edges are o(X) by the height choice. The finite right poles have upper terms of modulus a fixed positive constant times

    X exp((2β−1)L−k d_ρ),

advancing in phase by −arg ρ per step. This also confirms why the depth ceiling exceeds the front, since 2a*<0.56 while b/L→1/(2 log 2).

### T70b. Crossing the positive buffer

The T68 buffer has size comparable to XL³, the T69 buffer to X. Write p=3 or 0 respectively. At

    k₀=2a*L−(p/d_max) log L

the largest-d maximizing pole has size comparable to XL^p. All the other poles are at most that size, uniformly also for k≥k₀. For k≥k₀+D with D sufficiently large, their sum lies strictly below the positive lower buffer bound. At ⌊k₀⌋−D+j, 0≤j≤4, the largest-d maximizer dominates the upper buffer and all competitors by any desired fixed factor by first taking D large as in T62b. The rotation gives both signs. This establishes the two bounded-error laws on failure of RH. The positive conclusions on RH follow from T68b and T69. In particular the floor buffer in T69 permits a constant depth error despite arbitrary zero multiplicities.

## T71. Sparse recovery of Θ from the two-step comparisons

Both binary streams of T70 admit T66's sign decoder. Use the slope variable a=k/(2L) for these streams, take the same U³ slope cells, and use U⁴ consecutive signs centered at depth 2L times the cell midpoint. The same clipped equation returns 1/2+y→Θ. In particular the input to this estimate can consist solely of the Run 107 T35 unsigned two-step comparisons. The T69 version also has the direct T67 decoder, with the same change of scale in the starting depths.

Here are the changes needed in the proof, including the case of very closely spaced right poles. On fixed positive slopes where G(a)>0 the absolute pole exponent is 1+2G(a). Its gap and the dominant angle agree with T64a. Above the front positivity comes from T70. At small slopes take c as in T65 and move to Re s=2c with height 2T. The bound for ζ'/ζ on the chosen sides follows from the partial fraction expansion and the same polynomial avoidance, or the disk argument for the reciprocal and Cauchy for the numerator. The tail and horizontal losses suffice since k≥8L/log U up to rounding. All relevant poles have β>c, and the T68 and T69 arithmetic errors are negligible relative to the winning scale. Away from the discarded intersections the leading upper group consists of ordinary exponentials with positive integer multiplicities in their coefficients. The phase estimate still needs a **lower** bound. The reciprocal of ζ'/ζ need not be analytic throughout a group. The following argument replaces that step.

### T71a. Coalescing close simple poles

For ρ within the contour and β>c, 1−β is at least a negative power of U, uniformly. For a direct check at large |γ|, use the nonnegative Euler combination 3+4 cos t+cos(2t) on Re s=1+h. It gives

    |ζ(1+h+iγ)| ≫ h^(3/4) (2+|γ|)^(−1/4)

by the elementary zeta bound at double height. The derivative between β and 1+h is O_c(2+|γ|) by the fractional-part integral away from the pole. Put h=(2+|γ|)^(−10) and use the zero at β+iγ. Bounded heights follow from nonvanishing on the line one. Thus the target's residue without its positive multiplicity is bounded below by a negative power of U. Its relative variation over distances L^(−2) is o(1), since U≤log L and all derivatives involved cost polynomial factors in U. This uses the explicit simple residue of T70a.

Normalize by the winning pole as in T65. Let λ_j=ρ₀/ρ_j be the shift nodes within the upper group, with target λ₀=1. Among n+1 annuli about one, with outer radii starting at L^(−3) and successive ratio (10(n+1))^(−3), one has no other node in it, counting each boundary just once. Here n is the total number of distinct nodes. Call nodes inside the smaller radius close, including the target. Apply the shift polynomial

    Q(z)=∏_{outside close set} (z−λ_j)/(1−λ_j).

Its coefficient sum is ≤exp(O(n log L+n² log(n+1))). It annihilates all outside nodes, equals one at the target, and differs from one by less than 1/10 on close nodes by multiplying the individual ratio bounds. The close poles satisfy |ρ_j−ρ₀|≪U L^(−3). Hence their exponential phases at real depths in this block differ by o(1), their scale ratios tend uniformly to one and the coefficients apart from positive multiplicities agree up to relative o(1). Their contributions after applying Q add with strictly positive projection along the target. The maximum in a real block is therefore bounded below by exp(−O(n log L+n² log(n+1))) relative to the winning scale, sufficient against the outside loss exp(−Ω(L U^(−20))). For the other T67 sequence the nodes are (2ρ₀+1)/(2ρ_j+1). The same annulus argument and bounds apply. This avoids assuming any lower bound on individual pole separations.

### T71b. Additional mean passes

The relative interpolation and phase estimates of T66a–b now apply verbatim to the upper group, since its exponents after normalization are O(U^(−10)). In the T67 variant additional ordinary means act by 1/(s+1). Discrete arithmetic errors in T69 at sites j≤X have absolute size O(X(1+L)^C) for a fixed C even when k exceeds 0.75 log j: use T fixing j for the simple floor cost bound. At the first added mean the derivative of the continuous input is O(x) by the original quadratic majorant. Replacing its integral by the discrete average costs O(X); that estimate propagates through U⁴ means with only a polynomial log factor. The observed cotangents therefore converge on good cells to 2β₀/(2γ₀) and (2β₀+1)/(2γ₀) to error o(1/U), so **divide the recovered ratio of T67 by two before clipping**. On RH the harmonic branch is positive. These facts establish the stated two decoders for the finer source.

## T72. Strong quadratic variation and threshold events

For a path u on an ordered finite set write

    V₂(u)=sup (Σ_j |u(t_{j+1})−u(t_j)|²)^(1/2)

over all increasing subsequences. Use this notation for the square root throughout. On the actual base-54 row put u_j=D_j/(64j). On [J,2J],

    V₂(u) ≪ J^(2Θ−1) log²(2J).

The log factor can be removed if Θ>1/2, and then the bound is little-oh of J^(2Θ−1) when Θ is unattained. The exact law on the shorter interval [J,J+⌊J/log log J⌋] is

    log(1+V₂(u))/log J → 2Θ−1.

For the lower bound use the span in Run 107 T34–35, since replacing its normalization Q_j by 64j changes only slowly varying factors. To avoid relying on cancellation between these factors, apply the actual T34 filter to R(2j²) minus a constant times j, killing the √x mode exactly. Taking the constant equal to the multiple of D_j/j at the first site costs O(J) at rounding by |D_j|≤2j². This gives the lower span J^(2β−1) for every 1/2<β<Θ after the same small exponent slack. Alternatively the high square-site integral in T2 can be tested after subtracting this mode. The floor one suffices on RH.

### T72a. Proof of the upper bound

Put X=2J², x=X exp(v) with 0≤v≤log 4. Use the length-1/X relative average of T1. At each square sample the cost after dividing by √X is O(log X/√X), so the total V₂ cost is O(√J log X/√X). The bounded smooth normalization exp(−v/2) can be included in every mode. The elementary part and digit flooring cost O(1) in this norm.

In a shell T≤|γ|<2T, T≥2, let g(v) be the corresponding sum after normalization and let b_ρ denote its coefficients at zero. On a fixed slightly enlarged interval, for r=0,1,

    ∫ |g^(r)(v)|² dv ≪ T^(2r) log(2T) Σ |b_ρ|².

Majorize by a smooth cutoff, integrate twice by parts in the imaginary difference and apply the unit-interval zero count to the row sums of (1+|γ−γ'|)^(−2). Real exponential factors and their first two cutoff derivatives cost bounded constants. For disjoint increments shorter than 1/T, Cauchy–Schwarz bounds their total squared change by T^(−1)∫|g'|². For longer disjoint increments, their left endpoints separately, and right endpoints separately, are spaced at least 1/T. For either set the sampled squared sum is at most

    O(T ∫|g|² + T^(−1)∫|g'|²)

by the fundamental theorem on disjoint intervals centered at the points. These two estimates apply to every chosen partition. By T1,

    V₂(g) ≪ (T log(2T) Σ |b_ρ|²)^(1/2)
           ≪ X^(Θ−1/2) min(1,X/T) log(2T).

Sum over dyadic shells by the triangle inequality. The low finite modes obey the same bound. If Θ>1/2, on β above any fixed c in (1/2,Θ) use Run 107 T8a to save a power of T in the squared coefficient count. The rest have a fixed power saving in X. Dominated convergence in the resulting summable shells gives the little-oh assertion in the unattained case.

### T72b. What can be counted without signing the events

Add one phase θ uniform on [0,1] to j/2+u_j and take the floor modulo two. The expected number of equalities two sites apart in a dyadic block is exactly Σ|u_j−u_{j−2}| over the available comparisons. Indeed |u_j−u_{j−1}|≤28/64 by T27a and |D_j|≤2j², hence a two-step move in u is strictly less than one. Equality means that the moving phase crosses one integer after the unit drift is removed. The expectation is at most 2√J V₂(u) by separating parities and using Cauchy–Schwarz. On RH this is O(√J log² J). A single uniformly chosen phase used for all blocks therefore gives O(√J log⁴ J) on dyadic blocks almost surely by Markov and summability. This bound on a phase average does not assign the same estimate to a prescribed phase.

A deterministic alternative holds an integer h initially zero. When u_j≥h+1 advance h by one. When u_j≤h−1 decrease it by one. Otherwise keep it fixed. Its distance from u stays below one after each update. At an event the distance after updating is at most 28/64, so consecutive event sites differ in u by at least 36/64. The unsigned count N in a block satisfies

    span(u)−2 ≤ N ≤ 1+(64/36)² V₂(u)².

This gives a polylogarithmic event count on RH and at least J^(2Θ−1−o(1)) on the short windows off RH. The state has no access to the phase or zero data.

### T72c. A selector depending only on event times

Allow a distance h=2^j, j≥0, and restart at the first site of a test window. Record the next site whose u value differs by at least h from the last recorded value and repeat. Write N_h for the number of moves, retaining only this count. Then

    max_h h√N_h ≤ V₂(u),      span(u) ≤ 4 max(1,max_h h√N_h).

For the second inequality one endpoint of a largest swing differs from the initial value by at least half the span. Take the largest dyadic threshold no greater than that difference if available. Thus the same exact log exponent follows on the short windows from O(log J) unsigned integers; counts for larger j are zero by |D_j|≤2j². The estimate is uniform over the partitions chosen by the data.

## T73. A bound on the total weight of every terminal optimizer

Return to T35 with 1/2<a<b<1. For any omission set S in this band write

    W(S)=Σ_{S}(p^(−1/2)+q^(−1/2)),      V=M+Σ_{S}(D_p+D_q)M

through X. Then for some fixed C,

    1+W(S) ≪ (log X)^C √E_X(V).

To see this, apply the causal multiplier (s−1)ζ(s)/(s² h(s)) to V extended by the displayed formula. For the first factor use the positive kernel of T50b. For 1/h the absolute coefficient sum through X at exponent 1/2 is at most (log X)^C by evaluating at 1/2+1/log X. Indeed the local inverse correction expands with nonnegative mixed tail after the finite unpaired factors, and the absolute log cost is bounded by a constant times 1+Σ p^(−1−2/log X). Consequently the operator through X is bounded by the same polylogarithmic factor in the energy norm by Young's inequality. Its output has transform (s−1)/s³ times 1+Σ_{S}(p^(−s)+q^(−s)). The kernel at argument exp(u) is u−u²/2. Its integral against exp(−u/2) from zero to infinity is −4. After any of these shifts the available length is at least (1−b)L. Thus integrating the output through L against exp(−u/2) gives −(4+o(1))(1+W(S)) uniformly. Apply Cauchy–Schwarz at cost √L.

In particular **every** minimizer has subpower W on RH. Off RH every minimizer has W≥X^(a(Θ−1/2)−o(1)) by the T38 dilation estimate weighted at each p and the saving of T35. Indeed

    ‖V−M‖ ≤ X^(Θ−1/2+o(1)) X^(−a(Θ−1/2)) W(S).

This gives another criterion from the minimizing set alone. The energy lower bound X^(a(2Θ−1)−o(1)) also follows directly from the unchanged history through X^a.

## T74. Exact terminal energy exponent when high zeros approach the line

Put Ξ=limsup_{|γ|→∞} β. For the consecutive band of T35,

    a(2Θ−1) ≤ liminf log E_all/log X
              ≤ limsup log E_all/log X ≤ 2(aΘ+(1−a)Ξ)−1.

In particular if Ξ=1/2 then the limit equals a(2Θ−1), and every optimizer has log(1+W)/log X→a(Θ−1/2). This includes the case of finitely many off-line poles and allows infinitely many approaching the line.

The upper result is immediate from the completed history when Ξ=Θ. Otherwise choose σ strictly between Ξ and Θ and off the real parts of zeros. There are only finitely many poles to its right, and Θ<1 since the top is attained. Put Y=X^a. T31's positive-cone argument works for **all** these poles and their jets together. In a nonzero linear functional on the vector of jets, take the smallest real part represented and then the highest polynomial degree there. After removing their common real factor, a nonconstant trigonometric sum with zero mean dominates at suitable large offsets, with both signs. Thus a fixed finite list of offsets puts a ball about zero inside the convex hull. Take small disjoint fixed intervals about those offsets, preserving half the radius under arbitrary perturbations within the cells.

For each actual consecutive pair near Y exp(u) in a cell use the sum of its two actual jet vectors, with offsets log(p/Y),log(q/Y). Cell averages divided by two still contain the ball in their convex hull. Each cell has ≫Y/log Y whole pairs by the prime number theorem. Represent the vector of jets of −Y^s at all the selected poles using these average columns. The total coefficient mass is O(Y^Θ(1+L)^m) for fixed m, so the representation can be spread uniformly within each cell with fractions in [0,1]. The resulting fractional multiplier B(s)=1+Σ z_i(p_i^(−s)+q_i^(−s)) has **exact** zeros through all required jet orders. This construction uses the actual available columns and avoids any displacement error.

Take a vertex of the feasible box with these jet equalities and the same total mass (one more equality). At most the number of real equations many coordinates are fractional by a linear dependence perturbation. On σ the multiplier is O(1+Y^(Θ−σ)(1+L)^m). The inverse zeta above the finitely many pole heights has subpower growth on σ by the T30c strip argument with a smaller zero-free boundary above Ξ. Hence the squared vertical integral of |P(s)B(s)/s| is O(Y^(2(Θ−σ))(1+L)^(2m)). For fixed X one may move the inverse line to σ in L² after removing the finitely many poles by B, for example first testing against compactly supported smooth functions and then using Plancherel. Removing the tilt costs X^(σ−1/2) in norm. Rounding the remaining bounded number of pairs costs O(X^(Θ−1/2−aΘ+o(1))) by T38. This exponent is strictly smaller than σ−1/2+a(Θ−σ) for a>1/2. Let σ decrease to Ξ to obtain the formula. The matching weight assertion follows from T73.

## T75. Finite register checks through 2^34

The independent segmented implementation harm.cpp uses the T41 sieve and signed 128-bit intermediates with g++ -O3 -std=c++17 -ftrapv. At each X=2^r it streams all register values through depth ℓ(ℓ(X))+2. Mathematical floor for a negative numerator a is implemented as −1−((−1−a) div j) with nonnegative integer division. For this range the registers fit even by |M(j)|≤j and T fixing j, with an extra j per level covering absolute rounding. Runs ./harm 5 31 and ./harm 32 34 produced harm.tsv and harm2.tsv. Columns are r, the specified T59 depth, actual depth, terminal value and last nonpositive argument at that scale. harmcheck.py used the Run 107 paired trit generator and independent array accumulation to check all 86 rows for r=5 through 18 (harmcheck.log).

At the specified depth the signs were positive at r=5–9, negative at r=10–28, positive at r=29,30, negative again at r=31 when the depth increased to six, and positive for r=32–34. At r=34 the first eight terminal signs were ++++++−−. The following last nonpositive indices at fixed X=2^34 are finite observations only.

| depth | last nonpositive index |
|---:|---:|
|1|122124|
|2|901584|
|3|6571457|
|4|47718099|
|5|345777611|
|6|2503376286|
|7|17179869184|
|8|17179869184|

Depth seven still has terminal value −1705377732203279. The near-geometric growth of the first six indices prompted the comparison in T61. The comparison requires large depth and specifies the linear regime. T59 concerns a different sequence of depths.

## T76. Base-54 digit acquisition and arithmetic checks

The retained SAM calculator provides exact paired and prime sieves. The installed menu does not directly form the base-54 digit lengths of lcm prefixes through hundreds of billions of sites. The following independent C++ implementation uses the native logarithms for the two common constants and an interval table for the remaining mantissas.

Duck GEN5_LOG_EVALUATE at 192 bits returned COMPLETED for THREE108_LOG2 and THREE108_LOG54, without control_outcome. The input and output files are log2.json, log54.json and the corresponding .submitted.json and .return files. digitlut.py uses their lower and upper bounds to fix identical scaled floors of log 54 and k log 2 for 0≤k≤40. It uses the supplied environment's python-flint to compute all unique scaled floors of log(m/65536) for 65536≤m<131072. The scale is B=2^72. The resulting table is lut72.dat.

For each prime p write p=2^k(m/65536)(1+t) with m obtained by truncation and 0≤t<2^(−16). The code forms ⌊Bt⌋ by integer division, then the next three powers by multiplying by the first and shifting right 72 places. It adds the four alternating terms for log(1+t) with integer division of the scaled powers. The total absolute error in scaled units is at most ten. Indeed the successive power errors are at most 1, 1+2·2^(−16), 1+3·2^(−16), 1+4·2^(−16) by the product recurrence. The two table floors cost less than two, divisions less than three and the omitted Taylor tail less than B·2^(−80)/5. The largest intermediate in forming t is below 2^128 in the stated range.

digitband.cpp streams odd integers with a segmented sieve. A separate sorted event list supplies 2, extra powers p^a for a≥2, and the two endpoints j²,2j² for each j. Prime-power events precede endpoint readings in ties. The scaled sum S after m events contributing logarithms yields the digit b when

    floor((S−10m)/(⌊B log 54⌋+1)) = floor((S+10m)/⌊B log 54⌋).

The event count uses one term per prime power, including primes themselves. The whole scaled sum fits unsigned 128 bits since ψ(x)≤3x. Compile with g++ -O3 -std=c++17 digitband.cpp -o digitexact and pass the log-two site count as argument.

The first draft digitband_bug.cpp set b(x)=0 for x<54. This confused the argument with the lcm value and affected the first seven rows. pilotdigit.tsv exposed the error against Run 107. The corrected version special-cases only x<2 and reproduced all 1024 overlapping pairs (testdigit.tsv versus Run 107 onebit.tsv). The already running size-18 draft completed with 5586534865 prime-power terms through 137438953472 and no ambiguous interval decisions. digitcheck.py replaces its first seven rows with the corrected pilot before comparison. The corrected larger run uses the new rule throughout.

### T76a. Larger finite results

The corrected run ./digitexact 19 reached 549755813888 with 21151968921 prime-power terms and zero ambiguous floor decisions (digit19.log, digit19.tsv). It used about 628 seconds and 38940 KiB peak resident memory as measured by /usr/bin/time. The corrected smaller run and the larger run agreed on every common endpoint. digitcheck.py 19 re-formed both bit streams, reconstructed both walks from unsigned equality bits, checked the T10 rounding inequality, walked the T11 carry and ran T68 and T69 through 20 levels. digits19.log stores all dyadic readouts and the two final register arrays.

| quantity | observed through j=524288 |
|---|---:|
| b(j²) at last site | 68909246710 |
| b(2j²) at last site | 137818534368 |
| D_j at last site | 40948 |
| minimum D_j/j | −893/1749 at 10494 |
| maximum D_j/j | 2/3 at 3 |
| s=−1 | 131965 |
| s=0 | 262144 |
| s=1 | 130179 |
| T10 two-step equalities | 5984 |
| Run 107 T35 two-step equalities | 0 |
| T11 unsigned carries | 0 |
| T69 A₁,A₂,A₂₀ | 1046790, 1049884, 1565299 |
| T68 A₂₀ at i=262144 | 192468651 |

All even walk sites were zero, all odd sites ±1. Hence U_J=⌈J/2⌉ at every tested cutoff. The original T35 stream retained the 0110 phase. These are two different comparisons. The finer one already detects fluctuations at this scale. Run 107 T30 gives a strict eventual excess over this finite energy ratio. T78 below locates simultaneous larger excursions.

### T76b. Receipt custody

All ten native tasks cited in this report returned COMPLETED, none with a control_outcome. The local copies of the full JSON records are native_evidence/THREE108_{GRID,RECT,SADDLE0,SADDLE1,BOXLOW,BOXHIGH,SHIFT0,SHIFT1,LOG2,LOG54}.json. The show wrapper also truncates a --full display at 12000 characters, which caused a JSON reader failure. Those displays are kept separately in show_full_excerpt/. The native_evidence copies come from the engine's indicated native_returns directory and parse as complete JSON.

## T77. Finite strong variation and the effect of a phase shift

For comparison with T72 take v_j=D_j/j, so the squared variations here are **4096 times** those for u_j. On [J,2J] with J=2^r define Q_adj=Σ(v_{j+1}−v_j)², Q_opt=V₂(v)². Count only two-step comparisons with both sites in the block. Let N be the T10 count and E the common-phase expectation of T72b. Each decimal in the table is a floor through the digits shown.

| r | N | E | Q_adj | Q_opt |
|---:|---:|---:|---:|---:|
|14|322|4.543515992|4.504139355|14.664982352|
|15|501|6.605353222|4.744511266|15.181415477|
|16|1041|9.872440966|5.158242004|18.306451520|
|17|1179|14.420111064|5.487364257|20.020205196|
|18|2230|21.024753647|5.829177057|22.587101575|

For one common phase θ added to j/2+v_j/64, T10 corresponds to θ=1/2. In the last row the maximum count over θ was 2360, attained for example at 53/135168. The fraction of phases with zero events was 0.971167922329 to twelve decimal places rounded down. Only 0.000425253243 of phases, to the same precision, attained at least the count at 1/2. This explains why an average-over-phase argument alone would miss much of the actual activity.

Independent checks and methods follow.

* variation.py evaluates the path optimum by a maximum over lines. Put x_i=⌊2^72 v_i⌋. If E_i is the optimum ending at i, the next optimum equals x_j²+max_{i<j}(E_i+x_i²−2x_i x_j). Start at the left endpoint with zero score. Both endpoints can always be included by appending them. A Li Chao tree on the sorted distinct abscissae gives all maxima. The winning path at r=18 has 26225 moves at this integer scale (varpath.tsv). Each squared increment in real units changes by less than 4/2^72+4/2^144 under the rounding since the observed v are in [−1,1]. Thus the same error times J encloses the true optimum. The path algorithm agreed with explicit all-predecessor comparison through J=1024. At small J a symmetric error interval straddled an exact decimal boundary (variation_first.py), so rational arithmetic was used through 128. A first sign counter included one comparison beyond the right edge and failed at the last block (variation_idx.py and variation_idx.tsv). Restricting both sites to the block gave variation.tsv.
* phaseprofile.py sweeps rational endpoints (−j/2−u_j) mod 1. The event for each two-step move occupies the shorter half-open arc between its endpoints. The sweep uses exact ordering and accumulates lengths by 84-bit rounded endpoints, checking the floor of each reported fraction with an error allowance of one unit per arc in the sorted partition. It independently checks the count at θ=1/2 against the odd-site sign switches and the weighted mean against the sum of the arc lengths (phaseprofile.tsv). These table and path operations are absent from the installed menu.

## T78. Two large opposite excursions at the same dyadic boundary

Use log₂ and log₃ in **this section only** for iterated natural logarithms, log log and log log log. Put c=1/(32 log 54). Under RH, for every fixed sufficiently small ε>0 there are arbitrarily large **exact powers of two** J such that, within distance

    O_ε(J log₃ J / log₂ J),

there is a site before J with s_j≤−(c−ε)log₃ J and one after J with s_j≥(c−ε)log₃ J. Simultaneously within the same distance of J/√2 there are a positive excursion before and a negative excursion after of size at least (c/√2−ε)log₃ J. All four use the T10 bit walk. This quantifies the Run 107 T30a recurrence and places the larger pair at a prescribed binary boundary.

### T78a. Source of the signs

Under RH let f(v)=−Σ_ρ exp(iγv)/ρ as a local L² series and l=log 2. Set q(v)=f(v)−√2 f(v−l). The explicit formula in Run 107 T30a gives f(v)=(1/2)log v+O(1) as v decreases to zero through positive values. On the negative side f(−v)=−f(v)+O(1) by the absolutely bounded even part. Near ±l the function is bounded by the same explicit formula and reflection. Thus for h small, averaging near ±2h and l±2h with a fixed nonnegative smooth probability scaled to [−h,h] gives respectively

    q_h(−2h) =  (1/2)log(1/h)+O(1),
    q_h( 2h) = −(1/2)log(1/h)+O(1),
    q_h(l−2h) = −(1/√2)log(1/h)+O(1),
    q_h(l+2h) =  (1/√2)log(1/h)+O(1).

At large positive v the normalized discrepancy exp(−v/2)R(exp v) agrees with q(v) up to O(exp(−v/2)) almost everywhere. Integer sampling with j=⌊√(exp v/2)⌋ and T27a give

    s_j = √2 q(v)/(32 log 54) + O(1)

there, since variation on a square cell costs O(j) and the relative change of the denominator is O(1/j) against the trivial linear bound for R.

### T78b. Weighted simultaneous approximation

Take a large T and h=C/T. The tail beyond T of each smoothed series is ≪_A C^(−A) log T by Fourier decay and the local zero count. Fix C sufficiently large depending on ε. For each positive ordinate through T impose a tolerance δγ/T on its phase in radians, δ small and fixed. The resulting error in the retained sum is O(δ log T), since the reciprocal weights cancel γ. The product of the required numbers of arcs on the circles has log at most

    Σ_{0<γ≤T} log(C_δ T/γ) = O_δ(T log T)

by the zero count and integration by parts. The increasing tolerances avoid an extra log log T factor in this bound.

Use points given by successive multiples of 2l⌈log² T⌉ in this torus. Pigeonholing two points in the same product cell gives a return V=2l m between 2l⌈log² T⌉ and exp(O_δ(T log T)). Put J=2^m. Then log₂ J≪_δ T log T and log₃ J≤log T+O_δ(log log T). In particular 1/T≪_δ log₃ J/log₂ J. Translate the four neighborhoods by V. The averages retain their indicated signs and coefficients to arbitrary fixed accuracy. Nonnegativity of the smoothing gives a point of at least the required signed size in each. Rounding to j preserves the sides because J/T→∞. The two centers become J/√2 and J exactly. This gives the result.

### T78c. An unconditional consequence without specifying a dyadic center

For arbitrarily large J there is a negative excursion followed by a positive one of at least (c−ε)log₃ J in a window of length O_ε(J log₃ J/log₂ J), without any hypothesis on zeros. The RH case is T78. Otherwise the compact positive filter of Run 107 T8c applied to R (or its smooth positive averages as in T6) forces both signs of size J^δ in the normalized walk for some δ>0 in every sufficiently long fixed log interval. Choose a negative sample in one interval and a positive one in the next. T2, applied starting at any intermediate point, forces a large absolute sample within O(J/log₂ J), with the same power after decreasing δ. Subdivide the span into cells of a sufficiently large constant times that width and keep one large sample per full cell, including the signed endpoint samples. Some two consecutive retained samples switch from negative to positive. This gives the assertion even with power amplitude in this second case.

## T79. A family of exact variation exponents

Write t=2Θ−1 and V_p for strong p-variation with the pth root, defined as in T72. On J≤j≤2J use u_j=D_j/(64j). For 1≤p≤2 we have

    V_p(u) ≤ J^[ t + max(0,1/p−(1+t²)/2) + o(1) ].

Hence on the full or short T72 window

    log(1+V_p(u))/log J → t       whenever p≥2/(1+t²),

including p>2 by monotonicity. This improves the interpolation between total and quadratic variation. For example the count of hysteretic events in T72b is at most J^(2t/(1+t²)+o(1)), strictly sublinear whenever Θ<1.

For details split the zeros into narrow fixed vertical strips. For one such strip take upper real part β, put x=2β−1 and let κ be any available density saving at its lower edge. For the first strip covering everything up to 1/2 plus a small increment take κ=0. By **Run 107 THREE T8e**, for the other strips κ may approach x² as their widths decrease. T72a's squared estimates for a shell of height T save the factor T^(−κ), up to logarithms. There are at most O(T) disjoint increments of log length at least 1/T. Hölder therefore gives an extra factor T^(1/p−1/2) in their p-variation bound relative to the quadratic estimate. For shorter increments sum

    |Δg|^p ≤ T^(1−p) ∫_interval |g'|^p.

Use the L² derivative estimate on the bounded interval to get the same factor after taking roots. Alternatively Hölder directly on the samples costs J^(1/p−1/2). Thus the shell bound up to logarithms is

    J^x min(1,J²/T) T^(−κ/2) min(J,T)^(1/p−1/2).

The smoothing and digit errors are O(J^(1/p−1) log J). Summing shells and sending strip widths to zero gives the maximum of x+max(0,1/p−(1+x²)/2) for 0≤x≤t. This function is nondecreasing on [0,1]. T72 supplies the lower span. When t=0 use the unsplit estimate. The displayed exponent upper bound is thus unconditional, even if the supremum is not attained.

## T80. A corrupted two-step comparison reverses a whole stretch

An error in an unsigned equality bit behaves differently from an error at a walk step in T12a. Let the local walk on an interval start with either direction and reconstruct the remaining ±1 steps by keeping the direction at an equality and reversing it at a nonequality. Its span is independent of the first choice. T10 or Run 107 T35 gives such a walk, with steps 2c_j−1. On the short T72 windows its span has log exponent t after adding one. For T10 this follows by |s_j−2u_j|≤1 and T72. For the original stream use Run 107 T35 directly.

If the two-step channel suffers at most q bit errors, the damaged walk along each of at most q+1 consecutive stretches is a translate of the true walk or its negative. Thus for true and observed spans S and S',

    S/(q+1) ≤ S' ≤ (q+1)S.

The inequalities are symmetric. They follow by breaking the interval between extrema at the damaged steps, with each increment included in exactly one stretch. Therefore **any subpower number of arbitrary comparison errors preserves the exponent**, even with unknown locations and without a phase reference.

### T80a. How far can one fold the walk?

Let B_q be the least possible span after at most q changes in the equality bits of the finer stream. For integer h≥1 start at the first site and greedily stop at the earliest next displacement of modulus h, restarting there each time. Let N_h be the number of completed displacements. Then

    N_h>q   ⇒ B_q≥h,          N_h≤q   ⇒ B_q≤4h.

For the first implication each complete displacement must have a changed orientation **within** it to reduce its size. The interiors in step order are disjoint. For the second, orient the first displacement freely and choose the sign on each following excursion so its endpoint stays between −h and h. Each sign choice costs at most one changed comparison at the junction. Inside an excursion the deviation from its start is at most h. The unfinished piece needs no change. This gives a factor-four recovery of the optimum up to integer endpoint rounding by finding the first h with N_h≤q.

For h≥4 every completed move uses variation ≥(h−2)/2 in u. Apply T79 at p=2/(1+t²) to obtain

    S/(1+q) ≤ B_q ≤ O(1) + J^(t+o(1))/(1+q)^((1+t²)/2)

with an absolute multiplicative constant allowed on the second term. There is no arbitrary amplitude cutoff in this argument. The integer four only absorbs the two endpoint rounding errors in s. At Θ=1 the exponents coincide. On RH T72 gives the more explicit upper bound O(1+log² J/√(1+q)). If the input may already contain q errors, minimizing over a further q changes gives an upper bound of the true span and a lower bound S/(1+2q). Thus the existence of a small-span repair on an uncertain stream is a one-sided test with a quantitative loss.

## T81. A known-frequency control for the two-angle decoder

This control tests the transducer on a known oscillating input. Fix z=7/4+6i and set

    y_j=Re(j^(z−1))/8,
    d_j=⌊(j+1+y_j)/2⌋,    e_j=d_j mod 2,    s_j=2d_j−j.

The derivative of y has modulus at most |z−1|/8<1 on [1,∞), so every change of d is zero or one and e₁=1. Hence the T69 two-step equality decoder recovers this s exactly. The intended real-part reading in T71b's scale is 7/8. The data in this control are synthetic.

Direct control_stream.py in the supplied engine environment used Arb at 112 bits to check unique integer floors through 524288 sites and then ran the integer accumulators. It checked s_j=2d_j−j at every site. At 32768 the first three readings were −196252, −188030, 49675. At 524288 they were −140109148, 17410831, 6128421. Thus the same integer recurrence readily detects negative outputs in this input range. The exact dyadic rows are in control_stream.log.

### T81a. Large-depth checks by enclosure

There is a shortcut for this known source. For k≤0.75L and large X the integer reading satisfies

    A_k(X)/X = 2 + Re(X^(z−1) z^(−k))/8 + error.

At each depth the propagated input rounding costs at most one in this display since |s_j−y_j|≤1 and T fixes j. Replacing one summation by the model integral costs before division by X at most |z−1|X^(3/4)/(6 |z|^(k−1)) by integration of the derivative on the unit cells. Propagating the errors costs at most a factor (4/3) per level on j^(3/4), by the integral bound on Σ_{i≤j} i^(−1/4). Thus the total such cost divided by X is at most 2 X^(−1/4)(4/3)^k. The positive carry cost is at most

    4(1+L) X^(−1/4)(4/3)^k

by T69a, since ∏_{i≤X}(1−3/(4i))^(−1)≤4X^(3/4) using the factor at one separately and log convexity of gamma (equivalently (1−1/i)^(3/4)≤1−3/(4i) for i≥2). For r additional ordinary mean passes the model acquires (z+1)^(−r). The additional quadrature error divided by X is ≤2X^(−1/4) by integrating the derivative and summing the geometric bounds. New floors cost at most r/X. These bounds also apply uniformly to propagated earlier errors by taking their unnormalized sup through X. For all large-depth rows below the total error is below 1.5, since X≥2^1024, k≤0.75L and r≤log X.

Take X=2^m, starting k=m/8, w=m/16 signs in each sequence. control_angle.py uses the certified native log 2 interval from T76 and 160-bit Arb arithmetic. It checks that every cosine sampled is larger than 10^(−15) in absolute value and that even the smaller amplitude times this margin exceeds ten. Thus the sign counts are certified for the integer recurrence without enumerating X sites. The table gives the count of changes in the harmonic and ordinary-mean sequences and the resulting cotangent estimate, rounded to seven decimals. This is a single known-mode calibration of the angle step, with no grid median.

| m | w | harmonic | mean | estimate |
|---:|---:|---:|---:|---:|
|1024|64|26|23|0.8942050|
|4096|256|105|93|0.8628786|
|16384|1024|419|371|0.8707738|
|65536|4096|1677|1487|0.8785029|
|262144|16384|6712|5950|0.8740694|
|1048576|65536|26847|23802|0.8751066|

control_angle.log also tests eleven depths near ⌊(3L/4)/log(25/4)⌋ for each m. The two question marks (one each in the first and last row) designate unresolved signs under the error enclosure at that depth. They are outside the table's count windows. All controls here are direct calculations and independent validation, not submitted Duck failure controls.

## T82. An integer area test with one addition per even sample

For i≥1 take

    t_i = ⌊1/2 + [b(8i²)−2b(4i²)]/(128i)⌋,
    B_n = Σ_{i≤n} t_i,     C_n = Σ_{i≤n} |t_i|.

Then t_i=s_{2i}/2 exactly, including at ties. The following conditions are each equivalent to RH.

* 128B_n ≥ −n for every n.
* 128B_n ≤ n for every n.
* 128C_n ≤ n for arbitrarily large n.
* 128C_n ≤ n for every n.

The first two conditions can separately use just all sufficiently large n. T83 below gives an alternative requiring a single signed comparison along an unbounded sequence. T82 uses direct digit lengths at half the sites. With the T69 equality input, count the cumulative number u of up steps through site 2i and use t_i=u−i. Thus B_n also equals Σ_{r≤2n}(n+1−⌈r/2⌉)c_r−n(n+1)/2.

### T82a. The constant on RH

Use E(v)=ψ(v)−v. On RH a refinement of Run 107 THREE T28b gives

    ∫_{65536}^Y E(v)² v^(−3/2)dv ≤3.65√Y   (Y≥65536).

Indeed use the identical derivation with the following constants. The exact Run 107 T22a sum 2+γ_E−log(4π) is <0.05 (γ_E<0.578 by H_1024−log 1024 and log(4π)>2.53). For real r≥128 the completed logarithmic derivative ξ'/ξ(1/2+r) is ≤(1/2)log(2+r). Its two rational terms sum to less than 0.016, the gamma derivative costs at most half the log of (1/2+r)/2 by log convexity and the term −(1/2)log π pays the rational terms, with ζ'/ζ negative. Hence by integrating the T28b tail bound from 128,

    Σ log(2+|γ|)/|ρ|² ≤ 0.05 log 130 + ∫_{128}^∞ log(2r)/r² dr < 0.296.

The T28b Poisson kernel calculation with P(t)≤12+log(2+|t|) now costs at most 4(12·0.05+0.296)=3.584. The constant and trivial terms cost at most 3/256 in norm on the reduced range, since their squared bound 9 exp(−v) integrates from log 65536. Thus (√3.584+3/256)²<3.65. The discarded small interval is covered by exact integer data below.

For even j=2i≥512 and m=1,2, take x=mj² and h=2mj. Average over [x,x+h] if E(x)≥0, over [x−h,x] otherwise. Monotonicity gives |E(x)|≤|E(v)|+|v−x|. For fixed m these intervals have disjoint interiors because h_j+h_{j+2}=x_{j+2}−x_j. Let ‖ ‖ denote the square root of the sum of squares over these indices through 2n divided by n, padding earlier terms with zeros. Minkowski on the disjoint intervals with respective masses 1/n gives

    ‖E(mj²)/j‖ ≤ 2m/√3 + √(3.65m)(1+1/256).

Indeed the second squared cost is at most Σ∫ E(v)²dv/(2mnj³). Use v≤a j² for a=m(1+1/256) and Y=a(2n)². This gives 3.65a²/m. The first term uses the mean square distance h²/3.

Put r_j=D_j/(32j). By b(v)=⌊ψ(v)/log 54⌋ at integer v the combined digit error costs at most 2/(32·512). Thus

    ‖r‖ ≤ 1/8192 + [8/√3 + (√2+2)√3.65(1+1/256)]/(32 log 54)
          < 0.088 < 1/√128.

For t_i≠0, |r_{2i}|≥2|t_i|−1≥|t_i|. At earlier sites t_i=0 by T76a (also reproducible by taking successive integer lcm through 2·510²). Hence even Σ t_i² ≤ (0.088)² n < n/128 on RH. The same bound applies to C_n by integrality. In the preliminary calculation using the full T28b constant 50, the even-site mass normalization was missed in the numerical substitution. With the stated 1/n normalization that older bound gives a norm below 0.227. The improvement here uses the reduced range and explicit tail.

### T82b. Both signs off the line

For some fixed W>0, if Θ>1/2 then for both choices of sign

    max_{N≤n≤exp(W)N} (± B_n) = N^(2Θ+o(1)),
    C_N = N^(2Θ+o(1)).

One may use any W>0 when Θ is unattained. Indeed Σ_{j≤2n}s_j=4B_n+O(n) since consecutive heights differ by one. T69a at k=1 now gives 4B_n=JF(2n)+O(n). The transform of JF is exactly T70a divided by s. Its poles to the right of 1 are simple, including those coming from multiple zeros. The upper bound follows from Run 107 T28a or Cauchy–Schwarz with U_{2N}.

For the lower bound take 1/2<β₀<Θ. Apply Run 107 THREE T8a–c at doubled frequencies. Choose the shifting line 2σ₀ with 1/2<σ₀<β₀ as there. To suppress an unwanted pair at 2ρ use the probability masses proportional to 1 and exp(−2βl) at 0 and l=π/(2γ), γ>0. Their transforms vanish there. The lengths are summable by T8a. Retain the lowest pair at the maximal real part if attained. If unattained, leave finitely many low pairs, and retain the lowest pair at a real part β above all those and above β₀. Suppress all remaining pairs in the strip. No factor kills the retained pair since its real part differs or the suppressing ordinate is higher. Include the compact smooth law of T8b to justify the shift. The shifted error is O(N^(2σ₀)), by that strip estimate or the local logarithmic derivative bound away from zeros. The retained wave has size a fixed positive constant times N^(2β) at its two extrema after removal of exponential growth. Translate the average over one period and use positivity. In the unattained case the total length can be arbitrarily small by raising the low cutoff and shortening the smoothing support. This argument fits in a fixed interior subinterval of the indicated logarithmic window for all β₀, choosing W sufficiently large in the attained case. Rounding the continuous argument to an even integer costs O(N) since F(x)=O(x²). Let β₀ increase to Θ. Monotonicity and C_n≥|B_n| give the second assertion by starting a window at a fixed smaller multiple of N. This finishes the converses.

In particular an independent lower bound B_n≥−O(n) would suffice. Here the positive excursions may have arbitrary size in the hypothesis. This gives a direction for estimating the signed digit sum without first bounding its square energy.

## T83. One predetermined comparison per site, with only one sign visible

Choose ε=1 or −1 once. At site i let h(i) be the largest power of two dividing i. Receive the bit

    z_i = 1{ε t_i ≥ h(i)},     P_n = Σ_{i≤n} h(i)³ z_i.

For ε=1 this is just D_{2i} ≥ 64i(2h(i)−1). For ε=−1 it is D_{2i} < −64i(2h(i)−1), strict because of the floor. There is no decoding state or choice of later questions based on earlier answers.

    RH  ⇔  21 P_n ≤ n for every n  ⇔  21 P_n ≤ n for arbitrarily large n.
    lim log(n+P_n)/log n = 4Θ−1.

The same statements apply if the bit instead reports |t_i|≥h(i). In the one-sign version even the amplitudes and occurrences of opposite excursions are omitted.

### T83a. Why the cube pays for the squared height

Use y_i=max(ε t_i,0), or |t_i|, and y₀=0. This is a nonnegative integer walk with |Δy|≤1 by T10. For any dyadic h put

    w_h(y)=min(y,h)²−min(y,h/2)².

At a hit of height h at i, y_{i−h+r}≥r for r=1,…,h. The total w_h over these h sites is at least

    Σ_{r=1}^h w_h(r) ≥ ∫₀^h w_h(v)dv = h³/6.

At each scale the tested sites are 2h apart, so the charged intervals are disjoint. At any one site the weights across all scales telescope to at most y². Thus P_n≤6Σ y_i², even if n truncates a rising excursion. On RH multiply by 21 and apply T82a.

Conversely for y_j≥3 take the largest dyadic h≤y_j/3. Since j≥y_j, there is a most recent i≤j with h(i)=h and j−i<2h. There y_i≥h, and y_j<6h. At most 2h choices of j can use this same i. Hence

    Σ_{j≤n} y_j² ≤ 4n+72P_n.

Off RH, T82b on a fixed window ending at n gives Σ_{i≤n} y_i ≥ n^(2Θ−o(1)), since this sum dominates every prefix of εB. By Cauchy–Schwarz the squared sum reaches n^(4Θ−1−o(1)), while Run 107 T28 gives the matching exponent from above. This gives both conclusions.

### T83b. Removing small scales

We may skip a site whenever h(i)<H(i), for any nondecreasing H≥1 with H(n)=n^o(1). Keep the scores of the other sites unchanged. The upper estimate is immediate and the converse replaces 4n by 36nH(n)², since y_j≥6H(n) ensures the selected h passes. This preserves the full exponent and the criterion. For example with H(i)=2^⌊√ℓ(i)⌋, only O(n/2^√ℓ(n)) questions are needed through n. Indeed on each binary block the requested sites are multiples of the same power of two and the block counts sum geometrically up to a constant. The skip locations can be generated before acquiring any lcm digits. This saving concerns the number of questions. A streaming prime sieve such as T76 still has to reach its largest argument.

## T84. Arbitrarily small positive sampling exponent with a single prescribed sign

Fix 0<δ<1 and ε∈{−1,1}. The following deterministic list of O_δ(n^δ) single-bit requests through n recovers Θ. Each site is used at most once. On RH **every answer is zero**, including the initial sites. A shorter list can use just the first threshold per block of requests if only RH is at issue.

On 2^r≤i<2^(r+1), let m=r+1, q=2^⌈(1−δ/2)r⌉, a=ℓ(m²), with ℓ the binary digit length. Split into consecutive cells of length q. If q<r+1 skip this block. Within each cell use its first sites in order, one for each k=a,…,r. At the corresponding site i ask

    ε t_i ≥ 2^k ?

This is a single integer comparison as in T83 with h=2^k. Keep the largest successful threshold through n, taking 1 if none, and call it H_n. Then

    lim log H_n / log n = 2Θ−1.

In particular, on failure of RH a yes at the first threshold occurs in every sufficiently late collection of a fixed sufficiently large number of consecutive binary blocks. The number of comparisons is O((1+log n)n^(δ/2)). The bound on H_n needs no knowledge of the required block span.

### T84a. Explicit initial and critical bound

On RH, |t_i|≤m². For i<256 use T76a. For i≥256, x=4i² or 8i², L=2m+3, H=2^L, take the difference C(x+1)−C(x)=ψ(x) in Run 107 T25a. Each zero term in modulus is at most

    √(x+1) min(1/|ρ|, 2H/|ρ|²),

by integration or the endpoints. By T82a all |γ|>1. For 2^k≤|γ|<2^(k+1)=R the sum of reciprocal moduli is ≤4Σ_γ R/(R²+γ²) ≤4(2+log(2+R)) by Run 107 T28b. The tail at H costs at most 4(2+log(2+H)) by the same argument. Summing for k=0,…,L−1 and including the tail costs ≤2L²+18L+20. The elementary terms after subtracting x have absolute sum <4. Thus, using √(8i²+1)+2√(4i²+1)≤8i,

    |t_i| ≤ 1/2 + 2/(128i) + [8i(2L²+18L+20)+12]/(128i log 54) < m²

for m≥9. This verifies the all-site bound. The threshold 2^a is strictly larger.

### T84b. Why sparse questions suffice

Assume t=2Θ−1>0. By T82b the total of y_i=max(εt_i,0) on a fixed number of complete consecutive binary blocks ending just before the block containing n is n^(1+t−o(1)). To see localization, use a negative value followed by a positive value of εB on two disjoint fixed-width log intervals inside these blocks. Take a fixed 0<η<t and k=⌊(t−η)log₂ n⌋, which lies in the request range on each such block for large n.

On a block of scale N=2^r let M=N/q. If none of its requests at this k hits, any y_i in a cell is at most 2^k+1 plus the oscillation there of u_{2i}=D_{2i}/(128i), by rounding. The sum of squared cell oscillations is bounded by V₂(u)² since the two extrema in each cell form disjoint ordered increments. Hence T72 gives

    Σ_block y_i ≤ N(2^k+1)+O(N^(1+t)/√M).

This has a fixed power saving, contradicting the total when applied to all those blocks. This argument also applies if asking only k=a for detection. For the upper bound use Run 107 T28a. Thus the prescribed sign, arbitrary positive sampling exponent and simultaneous recovery of the growth rate are compatible even for an unattained edge.

## T85. A uniform tail bound for the digit comparisons

The finite sweep in T76 gives P_n=0 through 262144. For the full T83 schedule, **on RH the eventual order is linear**, with a positive lower constant for either prescribed sign. Moreover the part of the energy above a height H admits a stretched exponential bound. Set

    μ = (1/(2π)) ∫₀^{2π} |1−√2 exp(iu)| du,
    λ₀ = √(256π log 54/(√8 μ)).

For each 0<λ<λ₀, on RH,

    Σ_{i≤n} exp(λ √|t_i|) ≪_λ n.

In particular the integer weights 2^(36⌊√|t_i|⌋) have bounded averages, since μ≤√3 and 36 log 2<√(256π log 54/√24). The displayed λ₀ is an admissible endpoint for the open range of λ. Sharpness is open.

### T85a. Using the two phases together

Take f,q,l as in T78a. The partial sum q_T of q through |γ|≤T has uniform bound on RH

    sup |q_T| ≤ (μ/(2π)+o(1)) log² T.

Indeed the total weight Σ_{|γ|≤T}1/|ρ| is (1/(2π)+o(1))log²T by the usual Riemann–von Mangoldt counting formula and partial summation. With these weights the phases γl are equidistributed modulo 2π. Here are details avoiding a separate hypothesis on spacing or independence.

For fixed nonzero integer d estimate the Fourier sum at v=dl. Take a smooth dyadic partition on |γ|≥2 with cutoffs χ(γ/R) supported on 1/2≤|γ/R|≤2, R dyadic, using differences of successive low-pass cutoffs. The sum

    Σ_γ χ(γ/R) exp(iγv) / |ρ|

is the convolution of −f with the inverse Fourier kernel of χ(ξ/R)(1/2+iξ)/√(1/4+ξ²), using the convention exp(iξv). The kernel is bounded by C_A R(1+R|x|)^(−A) for every fixed A by scaling and integration by parts. The convolution identity follows distributionally from the series in T28b, or by first taking finite sums. In fact their local L² norms on all translates of a unit interval are uniformly bounded by the same Poisson kernel estimate there, so Schwartz tails pass to the limit. Near dl≠0 the function f is bounded almost everywhere, by the explicit formula on the positive side and reflection on the negative side. This includes a possible jump at a prime power. Thus each smooth shell costs O_d(1). The final transition to a sharp cutoff costs O(log T) by the ordinary zero count in [T/2,2T]. All nonconstant weighted Fourier sums therefore cost O_d(log T). Uniform trigonometric approximation of the continuous modulus gives the stated bound after applying the triangle inequality to q_T.

### T85b. The discarded frequencies and the integer cells

The local squared L² mass of q−q_T on any interval of length one is O(log²(2T)/T). Apply Run 107 T28b to the omitted ordinates alone. Their sum of P(γ)/|ρ|² has this bound by the unit-interval zero count, and translating a component by l preserves uniformity.

On the cell log(8i²)≤v<log(8(i+1)²) one has almost everywhere

    t_i = √8 q(v)/(128 log 54) + O(1).

This is T78a with two successive square cells. The changes in the two ψ values are O(i) by Run 107 T27a over this bounded number of cells, and the denominator variation costs O(1). A cell has length comparable to 1/i. Write c=√8/(128 log 54) and fix λ<λ'<λ₀. At large height H take T=exp(λ'√H). Then c sup|q_T|≤(1−η)H for a fixed η>0. Any site with |t_i|≥H forces |q−q_T|≫H on its cell up to null sets. Apply the preceding L² bound on the fixed length enclosing each binary block, divide by the minimum cell length, then sum the geometric block sizes. We obtain

    #{i≤n : |t_i|≥H} ≪_{λ'} n H^(−1) exp(−λ'√H).

Summing over integer heights gives the exponential moment, including the bounded initial heights. The gain from μ is obtained before taking the absolute values of the separate dyadic translates.

### T85c. Two consequences for P_n

For each fixed positive dyadic h, either signed test at h succeeds at ≫_h n sites through n on RH. Indeed Run 107 T30a supplies ≫_h n sites of the prescribed sign at any fixed greater height of s_j. Use j≤2n−4h and round forward to the next even site 2i with h(i)=h. This costs at most 4h unit steps with multiplicity at most 4h, so starting at height 6h suffices. In particular P_n≫n on RH. Together with T83 this gives the stated eventual order and explains the limitation of the observed zero score.

In the opposite direction, restrict the score to h(i)≥H. The resulting subtotal is ≪_λ n exp(−λ√H) on RH for every λ<λ₀, λ>0. Use h(i)≤|t_i| at a hit and absorb the cubic weight with a slightly larger exponent in the moment estimate. Thus for a diverging skip threshold in T83b the retained score is o(n) on RH by first discarding any fixed initial segment and then increasing H. Off RH it keeps exponent 4Θ−1 whenever H(n)=n^o(1).

## T86. Exact structure of the hit runs and a receiver without a site counter

For the complete schedule of T83 let Q_n be the sum of cubes of lengths of maximal consecutive runs of ones observed through n, counting a final incomplete run at its present length. The following bounds hold for **every** nonnegative integer walk from zero with steps of size at most one. Write E_n=Σ y_i². Then

    2P_n ≤ 7E_n,     Q_n ≤ 12E_n,     6P_n ≤ 7Q_n,     Q_n ≤ 8P_n.

The first two constants 7/2 and 12 are sharp. For the digit stream this improves T83 to **36P_n≤n** on RH and gives a rule using only runs of ones. Initialize r=0 and credit=0. For each bit add one to credit. On zero set r=0. On one subtract 10(3r²+3r+1) from credit and increment r. This uses no index, threshold or orientation at the receiver.

    RH ⇔ credit ≥ 0 always ⇔ credit ≥ 0 at arbitrarily late times.

Indeed credit=n−10Q_n. Use T82a on RH, and T83 for the converse. If desired the subtraction itself uses only additions by keeping successive differences of the cubic, starting at 1,6,6 and updating the first two from their old successors at each hit. Reset on zero. The orientation is fixed at the source and the two choices give independent criteria.

### T86a. Forced blocks

If i hits at h=h(i), all sites j within distance <h hit, truncated at n. In fact y_j≥h−|i−j|. For 0<|i−j|<h, the power h(j) divides both h and |i−j|, hence is at most h−|i−j|. This means in particular that the preceding aligned block [i−h+1,i] is entirely ones. Such blocks are nested or disjoint by dyadic alignment. The maximal ones partition all hits.

On each such block of length h the successive thresholds are exactly the low powers dividing 1,…,h. Its total cubic score is

    h³ + Σ_{d<h dyadic} (h/(2d)) d³ = (7h³−h)/6.

Its squared energy is at least Σ_{j≤h}j² ≥ h³/3. Summing gives the first inequality. Merging adjacent blocks can only increase the sum of cubes of lengths, giving the third. The ramp y_i=i ending at n a power of two approaches equality in the first ratio.

For a maximal run take a site i of largest h therein. Both neighbors at distance h, when present and positive in index, are multiples of 2h and cannot belong to the run. The forced block thus identifies the run exactly as [i−h+1,min(n,i+h−1)]. In particular all complete interior runs have length 2h−1 and are centered at the unique largest threshold. A run of length m contributes m³≤8h³, giving the last inequality. Its rth height is at least min(r,m+1−r). The sum of squares of these lower bounds is at least m³/12 by summing the two halves. This gives the second inequality including the clipped run. Equality in the limiting ratio is approached by the tent y_j=min(j,2h−j) through 2h−1 with h dyadic.

### T86b. Independent finite check

The menu has no direct enumeration of unit walks with a trailing-run counter and five simultaneous extremal additive differences. The integer check rungaps.py starts from (height, trailing ones)=(0,0) and branches to every nonnegative next height differing by at most one. At each state it retains the path count and the separate maxima of 2P−7E, Q−12E, 6P−7Q, Q−8P, E−4n−72P. Each increment depends only on state, site and next height. Thus merging by separate maxima is exact. All five stayed nonpositive at every length through 256, including 257 terminal states and over 8·10^120 terminal paths (rungaps.log). This checks arbitrary allowed walks, including terminal truncations. T76a covers the actual digit stream separately.

## T87. Counting all-one substrings by addition alone

The receiver can be simplified again. Let W_n be the total number of nonempty contiguous substrings containing only ones in the T83 word through site n. Count positions, so 111 contributes six. Choose either sign at the source. Then

    RH ⇔ 128W_n≤n for every n ⇔ 128W_n≤n for arbitrarily large n,
    lim log W_n / log n = 2Θ.

The last logarithm is defined eventually, by T85c on RH and the estimates below off RH. The update uses just two integers.

    r ← 0,  credit ← 0
    on each bit
        credit ← credit+1
        if the bit is zero then r ← 0
        if the bit is one then r ← r+128
        credit ← credit−r

Here r is 128 times the trailing length. Appending a one creates one additional all-one substring per possible starting position in that trailing run. Thus credit=n−128W_n. With direct access to the bits the independent estimate needed is simply nonnegative credit on an unbounded sequence. The source still uses the prescribed thresholds. The receiver has no divisibility or digit operations.

### T87a. Sharp deterministic comparison

For an arbitrary T86 walk,

    W_n ≤ Σ y_i²,        W_n ≤ 2Σ y_i,        Σ y_i ≤ 2n+36W_n.

Indeed a run of length m contributes m(m+1)/2 substrings. For m=1 or 3 this equals the minimum squared tent energy. For m≥4 use the sum of squares of min(r,m+1−r), which at m=2a equals a(a+1)(2a+1)/3 and at m=2a−1 equals a(2a²+1)/3. These dominate m(m+1)/2 for the stated range. A run of length two must be clipped at the right endpoint, so its first two heights are at least 1 and 2. This establishes the sharp first inequality. Twice the sum of the same tent heights dominates m(m+1)/2 for all m, giving the second.

For the last inequality the assignment in T83a gives Σ y_i≤2n+12Σ_{hits} h(i)². On each maximal preceding dyadic block of length h in T86a the latter sum of squares is h²+(h/2)Σ_{d<h dyadic}d ≤3h²/2. All substrings internal to the block already contribute at least h²/2. This yields the claim. Apply T82a and T82b, with the one-sign lower estimate of T83a and the matching upper bound from C_n. In particular off RH both the number of substrings and the sum of the chosen positive heights have exponent 2Θ, although the word supplies only one bit per site.


### T87b. Reproduction and remaining estimate

The follow-up runwords.py and runwords.log repeat T86b including three additional maxima W−E, W−2Σy and Σy−2n−36W. The increment of W is the new trailing length, including zero on reset. All eight upper bounds held at every length through 256. The path count agrees with T86b.

For an independent numerical check, margins108.py reads the retained GEN5 bounds log2.return and log54.return, and evaluates the combined constants by decimal arithmetic. The results in margins108.log give 0.294511 rounded for the T82a logarithmic tail allowance, 3.628508 for the reduced mean-square constant and 0.08760619 for the resulting bound on the root mean square of r. Its square times 128 is about 0.98238. In T85, 36 log 2 is about 24.95330 against a lower estimate of 25.59016. These decimal checks supplement the analytic inequalities. The same script checked the strict integer inequality |D_{2i}|<64i for every one of the 262144 even sites in digit19.tsv and the overlapping even sites after the seven draft rows in digit18.tsv.

The independent estimate can focus on the lengths alone. For the positive comparison in the opening algorithm, let m range over the lengths of the observed maximal runs, including the current clipped run. It would suffice to derive

    Σ m(m+1) ≤ n^(1+o(1))

along any unbounded sequence from the base-54 digit inequalities. No phase, zero ordinate, prior bound on a negative excursion or estimate for a paired history appears in this formulation. The numerical sweep has no positive-length runs and therefore does not measure the large-run contribution. T85c and T87 explain why a bound based on permanent absence of such runs cannot work. Independent arithmetic closure remains open.
