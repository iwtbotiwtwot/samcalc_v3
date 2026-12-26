# FOUR | Signed arithmetic, terminal overlap and the energy above the leading power

## Reading guide for Run 108

The starting points are the three alternatives in Run 107 FOUR F9, indexed in reading/66_RESULTS_INDEX.md. Throughout, Θ is the supremum of real parts of nontrivial zeta zeros. RH means Θ=1/2. The local letters L, H, J, P and B are reused in separate derivations. Each group defines its own operands.

**What is settled here.** The arithmetic criteria below are equivalences, with explicit results in both branches. The finite zero enclosures through height 65536 and the estimates expressed in terms of Θ are unconditional. The calculations of critical profiles and boundary constants are conditional on RH as marked. The independent arithmetic implication Θ=1/2 remains open. A specific remaining step is to derive sublinear hit counts in F172 along an unbounded sequence of rows directly from their arithmetic. The alternative F132 needs fewer than half nonconstant disjoint triples at unbounded N. There is no assumed tensor theorem in this route.

### How to read the integer criterion

Start with F172 for the test and F176 for the exact remaining inequality. In this route μ(1)=1, μ(n)=0 if a prime square divides n, and otherwise μ(n) is (−1) to the number of distinct prime factors. The alternate Liouville input is (−1) to the number of prime factors counted with multiplicity. Logs are natural unless a base is indicated. The bit length of N is 1+floor(log₂ N).

For the derivation, F126 and F131 bound the entire residual on growing disks. F133–135 relate it to the finite products and determine the limiting real sign. Only the disk factorization in the first paragraph under “A bound for vertical phase movement” in F170 is needed for F172. The later singular integral estimate serves the two-sign variants. F173 reports the finite measurements, F174 explains the four endpoint hits, and F175 removes the assumption Θ<1 for the growing terminal block.

### Shortest routes to the results

* **Recommended real integer test, F172–175.** One row replaces the complex grid. At each N/2<j<N start H=1, U=0. For n through 2^N update H to (Nn−j)H, then U to NnU+μ(n)H. Save the final U_j. Count positions where 2|U_j|>3|U_{j+1}|. The count divided by N tends to Θ−1/2. The Liouville signs work too. The measured last four hits at N=15 through 25 for μ have an explanation in a double zero of the limiting series. F174 gives the exact endpoint correction. F175 establishes that precisely those four pairs hit in a growing terminal block for both inputs unconditionally.
* **From three signs to two, F169–171.** The linear taper shortens the grid when Θ is attained. A common real parameter gives two signs at almost every parameter on prescribed schedules. The derivative version needs only real integers. The neighbor version F172 drops the derivative and uses telescoping in place of the singular integral bound.
* **Raw sign test, F132–136.** Put X=2^N, B=bitlength(N), σ=1/2+1/floor(√B). For j through floor(N/B) read the sign of the real part of Σ_{n≤X} μ(n) ∏_{r≤n}(1−(σ+3ij/N)/r). On RH these signs are eventually all negative. Off RH almost every consecutive triple contains both signs. This has a short-register integer recurrence, a Liouville input using only ±1, and a version estimating Θ from the fraction of active rows. F125–131 give the increasing-disk proof behind this test and short cosine grids with either sign at full exponent. The initial measurements F136 expose a real finite-size effect.
* **Actual terminal overlap, F50–64 and F137–155.** The energy increase is the excess of hyperbolic length over progress to the boundary point 1, with summably small error (50.1). The half-height width of the signed response recovers the energy (F60). F142 gives a single dyadic displacement for the original Run 107 F6 question. The normalized response tends to 1 on RH and 0 otherwise, uniformly in pairing. F163 sharpens the F59 limiting upper bound for the squared angle cosine to 0.00002568. F153–155 identify the surviving edge modes and the window test for their presence.
* **Size of the error term, F137–152.** With L=log X, on RH the log of the original energy is O(L^(2/5)/log L). For 1/2<Θ<1 its excess above (2Θ−1)L is bounded above by O_Θ(L^((1−Θ)/2)/log L). The proof counts how often fine concentrations can occur by high moments of prime sums. Equations (143.1) and (147.1) give a sharp limsup constant and a zero-cluster frequency condition on RH. F146 gives a direct unconditional comparison between supports.
* **Literal Run 107 F41 grid, F85–92.** Either sign by itself has the full growth exponent. At X=m^(m²) the original base 2 test works for μ. For consecutive pairing the critical log rate exceeds 0.70, so base 2 fails even on RH. Base 3 works uniformly. F90 needs averaging only over the last 2^(−m) fraction of each prefix. F65–72 give related Taylor tests, including the prime-free polynomial bit construction F68 for μ and the local cancellation count F69 for arbitrary matchings.
* **What removing that average costs, F93–119.** The finite weighted raw estimate F93 is equivalent to RH with the stated square-root reciprocal bound. F99 interpolates the smoothing requirements. The high-frequency differences F100 separate the extremal reciprocal constant from the low prime contribution. Complex colors measure the argument (117.1). F106–112 connect vanishing, maximal values and local zero counts. F120 gives a direct real prime grid for the same alternatives.
* **Matching dependence, F73–84.** The largest and smallest disk readings have distinct explicit formulas. The smallest is a finite-frequency dual optimization, and no fixed matching can sustain that minimum. Integer divisor convolution gives these laws unconditionally. Prescribed matched frequencies read the local complex Taylor data, also unconditionally.
* **Finite count, F156–160 and F162–163.** Integer Euler–Maclaurin sign brackets and an independent horizontal count agree on 86078 simple positive critical ordinates through 65536. F162 records the discarded phase computation and its correction. F163 uses a rotated half-plane to keep the requested height.
* **One fixed weight, F161 and F164–165.** The exceptional real parameters have Hausdorff dimension zero. A computable common parameter works for raw and linearly tapered products, as do its finite rational stage midpoints. With taper the log error at an attained edge has the same upper order as the energy excess above.
* **Growing numbers of colors, F166–168.** For m of order (log X)^a, 0<a<1/2, the raw one-sided energy threshold is determined by Θ and the growth order of the reciprocal to its right. The threshold tends to Θ as a decreases to zero.
* **Earlier independent routes and checks.** F1–9 continue Run 107 F48. F10–28 give short filters, a rational unit test from the first index (F15), finite converses and sign estimates. F29–40 give local predictors, enclosures and a positive four-moment completeness bound for all 31 positive ordinates through 104. F41–49 return to the paired histories and the one-bit stream of reading 04, including an integer readout of 2Θ−1 robust to specified errors.

Only this report is delivered. The proof steps, formulas, numerical scales and comparisons are included here. Local filenames name the reproduction records in peers/FOUR. Native receipt keys refer to campaign 20261226T080141Z. Failed attempts, corrections and the distinction between ordinary comparisons and declared controls are recorded with the corresponding experiments.

## F1 | A scalar short interval criterion

Run 108, duck_run_20261226T080141Z. Start from Run 107 FOUR REPORT.md F47–49 (../../../../Run_107/duck_run_20261226T063656Z/peers/FOUR, indexed by reading/66_RESULTS_INDEX.md). Write Θ for the supremum of the real parts of nontrivial zeta zeros. Fix integer w≥2 and let R run through positive integers. Set

    l=wR, X=2^(wR) floor(2^√R), D=X^4,
    b_n=max{integer b≥0 : X b^R ≤ n D^R},
    A=Σ_{1≤n≤X} μ(n)(D−b_n)^l.

The floor in X is **outside** the exponential. Equivalently the factor is the largest integer q with log₂(q)²≤R where the square acts on the logarithm. Below we give a purely integer substitute. A success means A² < X D^(2l).

For any H=H(N) with √N=o(H) and H≤N, the fraction of successes in N≤R<N+H tends to one under RH for each w, and tends to zero off RH for every sufficiently large fixed w. Thus positive upper frequency on such blocks for arbitrarily large w suffices. Even the one-sided test A<√X D^l has limiting frequencies one and one half respectively.

### Derivation

Use V=Σ_{n≤X} μ(n)(1−(n/X)^(1/R))^l. Rounding costs at most Xl/D in A/D^l. Its Mellin multiplier is

    K_R(s)=Γ(1+wR)Γ(Rs)R/Γ(1+R(w+s))
          = (1/s) ∏_{j=1}^{wR} j/(j+Rs).

On Re s=2 invert X^s K_R(s)/ζ(s). For fixed w choose T between 100w and 101w avoiding zero ordinates. The right tails and horizontal crossings down to any fixed σ>1/2 avoiding real parts of zeros are O_w(X² 100^(−wR)), using the product and integrating t^(−l−1) on the tails. On σ the product is bounded by (w/(w+σ))^l apart from 1/s. Under RH choose σ so close to 1/2 that 2^(σ−1/2) w/(w+σ)<1. This gives eventual success.

Otherwise fix a zero with real part θ>σ>1/2, and take w sufficiently large to include it. For each crossed pole ρ=β+iγ of order M define using principal logs

    f(s)=ws log 2+w log w+s log s−(w+s)log(w+s).

Stirling on a small disk gives X^s K_R(s) equal to

    √R (2πw/(s(w+s)))^(1/2) exp(R f(s)+s√R log 2)(1+O_w(1/R)).

The analytic error admits the same bounds for fixed derivatives on a smaller disk. Since f'(ρ) has nonzero imaginary part, the residue is

    C_ρ R^(M−1/2) exp(R f(ρ)+ρ√R log 2)(1+O_w(R^(−1/2))),

with C_ρ the displayed square root coefficient at ρ times f'(ρ)^(M−1) times the leading Laurent coefficient of 1/ζ divided by (M−1)!. In particular its phase has constant offset up to o(1). The selected zero beats wσ log 2 in real rate for large w since its cost ∫₀^w log|1+ρ/u|du is O_ρ(log(2+w)). Maximize Re f, then β. Strict cost increase in |γ| at fixed β leaves one conjugate pair. All other terms are exponentially smaller in √R or R. After division by twice the leading magnitude the signed sum is therefore

    cos(aR+b√R+c)+o(1),    a=Im f(ρ), b=γ log 2≠0, c=arg C_ρ.

The threshold on this scale tends to zero. For each fixed nonzero Fourier harmonic h, the phase increments h[a+b/(√(R+1)+√R)] are monotone and either stay away from 2π integers or have distance comparable to N^(−1/2) on the block. Telescoping the exponentials after division by exp(i increment)−1 costs O_h(√N) by monotonicity of the cotangent. Hence all normalized nonconstant harmonics vanish. Uniform phase distribution gives both frequencies by squeezing with fixed neighborhoods of the two cosine zeros and shrinking them.

This is an equivalence. Establishing positive frequency independently for unbounded w remains open.

## F2 | Two adjacent values, including exact resonance

Replace the extra factor in X throughout by the integer

    q_R = floor_root(R², 2^floor_root(2,R^5)),

where floor_root(d,y) denotes the largest integer k with k^d≤y. Thus log q_R=√R log 2+O(R^(−2)). The F1 argument is unchanged. There is a stronger local conclusion for absolute successes. Under Θ>1/2 and for each sufficiently large fixed w, eventually no two consecutive R succeed.

Indeed, expand the residue in F1 one term further. Its relative factor is 1+d_ρ/√R+O_w(1/R), where d_ρ=(M−1)log 2/f'(ρ). The only relative term of order R^(−1/2) comes from one derivative of the √R exponent replacing one derivative of Rf. All second logarithmic derivatives and lower Laurent orders cost at least a full inverse power. The normalized signed output is now

    (1+Re d_ρ/√R) cos(aR+b√R+c+Im d_ρ/√R)+O_w(1/R).

A success forces the phase within O_w(1/R) of π/2 modulo π. Two consecutive successes force a+b/(2√R)+O_w(1/R) within O_w(1/R) of π. Here and below distance to π means distance to πℤ. For a outside πℤ this is eventually impossible by fixed separation, and inside πℤ it is impossible since b≠0. The same reasoning works for any fixed positive gap, so the minimum separation between late successes tends to infinity if infinitely many exist. In particular every expanding block has vanishing success fraction, regardless of its length relative to √N.

For each fixed g≥1 the maximum of the two absolute normalized sums at R and R+g is at least a constant times the leading magnitude divided by √R by the same phase separation. Consequently the clipped logarithm

    max(1/2, log(1+max_{j=0,g}|A(R+j)|/D(R+j)^l(R+j))/log X(R))

has iterated limit Θ (R first, then w). Indeed its inner limit off line for large w is Re f(ρ)/(w log 2), bounded above by Θ by nonnegative cost and asymptotically at least any fixed θ>1/2 from a zero. Under RH the clipped limit is 1/2 directly. This removes the derivative observable at the price of changing cutoff between measurements.

## F3 | Integer measurements and native comparisons

Independent operand construction in scalar.py uses Run 107 FOUR samcalc_v3_0.py unchanged. The 254-operation menu has no stretched Möbius summation or batched floor-root operation. The script forms integer operands and checks each used floor between consecutive powers. Duck 2.3.5 core 0.11.3 GEN5_SIGNED_LOG_COMBINE at 192 bits compares each squared ratio with 1. S uses μ, U uses |μ|. Entries below are floors after multiplying the squared ratio by 10^12, from scalar.log.

| w | R | X | S | U |
|---|---|---|---|---|
|6|2|8192|256264016|375503992808|
|6|3|786432|2496197|164956885148|
|10|1|2048|1843856210|6362215021550|
|10|2|2097152|1784719|14529849138448|

Full returns in evidence/FOUR_SCALAR_w_R_S.json and corresponding U files take precedence over truncated .return displays. Seven direct comparisons COMPLETED, signs negative except both w=10 U positive. FOUR_SCALAR_6_3_S FAILED with OverflowError('int too large to convert to float'). The integer comparison survives this implementation fault. For the replacement use (floor+1)/10^12 as an upper bound. All submissions are ordinary tasks with no control_outcome.

FOUR_SCALAR_6_3_S_BOUND (bound.json) COMPLETED with EXACT_SIGNED_LOG sign −1 for 2496198/10^12 minus one. This preserves the comparison with the same threshold.

## F4 | One common dilation removes the second reading almost everywhere

Keep the integer q_R of F2 and now use X=floor(t 2^(wR) q_R) with a common real parameter 1≤t≤2. For almost every t the following holds simultaneously for the entire countable family of w. RH is equivalent to a single absolute success for arbitrarily large R at each of arbitrarily large w. The clipped scalar exponent has iterated limit Θ. The exceptional dilations even have Hausdorff dimension zero.

Indeed the leader is unchanged for fixed large w off line. Its exact complex residue at continuous cutoff t 2^(wR) q_R equals the exponential factor in F1 times t^ρ times a polynomial in log t of degree ≤M−1 with R-dependent coefficients. After removing C_ρ R^(M−1/2) that polynomial is 1+O_w(R^(−1/2)) in C¹ uniformly on [1,2], by the same derivative expansion. Consequently its total phase as a function of log t has derivative γ+O_w(R^(−1/2)). The integer cutoff perturbation changes the relative residue by O_w(2^(−wR)), by the same formula on a slightly extended interval. Other poles and contour errors together are O_w(exp(−c_w√R)) relative to the leader for some c_w>0, including rounding.

For each large R the set where the continuous leader cosine has magnitude ≤exp(−R^(1/3)) is covered by O_w(1) intervals of length O_w(exp(−R^(1/3))) by monotonicity and the derivative bound. For every d>0 their d-powers sum over R to a finite total. The limsup set thus has zero d-dimensional measure by the tail covers. Take the countable union over w. Outside it the normalized absolute output eventually exceeds exp(−R^(1/3)) times the leading complex magnitude, sufficient for both conclusions. Under RH F1 works uniformly for every t. The generic parameter statement does not select a particular rational dilation.

## F5 | One predetermined integer sum, no exceptional parameter

There is a deterministic substitute for the almost-everywhere statement in F4. It needs no zeros, signed observations or target exponents as inputs. Fix any effective length-lexicographic enumeration of binary Turing programs in a standard polynomial-overhead model with binary input and output. The conclusion holds for every such choice. Put h=bitlength(R), J=h^4. Simulate each of the first h programs on input R for R steps. Accept any completed pair of binary rationals (u,v) with 1/h≤|v|≤h. These are predictions in units of π. For j=0,…,J−1 reject the site j if some accepted pair satisfies

    dist(u+v j/J, 1/2+ℤ) ≤ h^(−4).

Use the least surviving j, defaulting to zero if necessary. Put

    X = 2^(wR) floor_root(R², 2^floor_sqrt(R^5))
        + floor(2^(wR) q_R (Σ_{k=1}^R (j/J)^k/k!)).

Here q_R is the same floor root as in F2. Thus log X = wR log 2+√R log 2+j/J+O(R^(−2)), uniformly. This construction uses only integers and rational operations and costs polynomial time in R for fixed w. It can be much slower than F2's simple cutoff.

**Scalar criterion.** For arbitrarily large w require A²<X D^(2l) at arbitrarily large R, with just this single cutoff per (w,R) and the definitions in F1. This is equivalent to ordinary RH. For all sufficiently large fixed w the clipped scalar exponent converges as R increases, and those limits tend to Θ.

### Avoidance and computability

Each pair excludes at most (|v|+3)(1+2J h^(−4)/|v|) sites, by counting half-integers and then mesh points per interval. This is O(h) per program. Eventually O(h²)<J. For a fixed sufficiently large w in the off-line case there is a program predicting

    u=(aR+b√R+c)/π, v=γ/π

to error ≤h^(−6) each in polynomial time in h. These predictions use F1's constants. The program need only exist in the enumeration. It may contain w, a rational seed near the fixed leading zero, its fixed integer multiplicity M, a fixed branch choice for the argument of C_ρ and fixed precision margins. It never needs to decide dominance or compare different zeros. Eventually its index is ≤h and its running time is ≤R. Its v is admitted since γ is fixed and nonzero. The F1 phase remainder is O_w(R^(−1/2)) uniformly for 0≤j/J≤1, smaller than h^(−4). Hence the true cosine is bounded away from zero by a constant times h^(−4). The other residues and errors remain negligible. This yields the same scalar exponent and eventual failure as in F4. The critical case follows from F1 with bounded dilation.

Here are details that ensure the prediction is effective. Around any fixed nonreal zero in 1/2<Re s<1, use a closed disk inside that strip avoiding zeros of 1−2^(1−s). The alternating Dirichlet series multiplied by Γ(s) has integral kernel t^(s−1)/(e^t+1) by pairing terms and integrating. Expand the latter denominator factor as e^(−t) Σ_{k≥0}(1−e^(−t))^k/2^(k+1). After division by Γ(s) this gives

    (1−2^(1−s))ζ(s)=Σ_{k≥0} 2^(−k−1) Σ_{j=0}^k (−1)^j binom(k,j)(j+1)^(−s).

The integrated remainder after K terms is O_disk(2^(−K)) by the integrable e^(−t) majorant times t^(Re s−1). On a smaller disk the same rate holds for any fixed number of derivatives by Cauchy. Finite sums use polynomial bit work at p bits with K=O(p) and fixed extra linear guard bits. The normalized absolute binomial weights sum to 1/2 per row. Elementary logs use binary scaling and the atanh series on [1,2], exponentials use argument reduction and Taylor series, and π can use the arctangent addition formula with arguments 1/5 and 1/239. These procedures and fixed-order derivatives take polynomial work.

Apply Newton iteration to ζ^(M−1), whose zero is simple. A fixed sufficiently near dyadic seed lies on a disk where the iteration map has derivative bounded by 1/2 and the denominator is bounded away from zero. O(p) iterations with O(p) precision and a fixed guard margin give p accurate bits by the contraction estimate. The leading Laurent coefficient is M!/ζ^(M)(ρ). All nonzero constants entering the phase have fixed neighborhoods permitting local elementary evaluations, including a rotated local logarithm for the argument. Taking p=O(h) with sufficient margin absorbs multiplication by R. This supplies the program used above even for multiple poles.

The enumeration is a way to exclude phase cancellation without identifying a leading zero. The remaining arithmetic question is whether the scalar inequality occurs with the stated nested quantifiers.

## F6 | A single scale and a single scalar for almost all fixed dilations

The two nested limits can be removed simultaneously with the second observable. Use even l, X=2^l, arbitrary integers w=w(l)→∞ with w≤log l, R=ceil(l/w), and

    V(x)=Σ μ(n)(1−(n/x)^(1/R))_+^l,    x=X exp(z),   0≤z≤1.

The positive part applies before exponentiation. Outside a single set of z of Hausdorff dimension zero, simultaneously for all such schedules, the clipped logarithm max(1/2, log(1+|V(x)|)/log X) tends to Θ. Under RH all z satisfy |V(x)|<√X eventually. Thus |V(x)|<√X on any unbounded selection suffices for ordinary RH for each nonexceptional z.

Use Run 107 FOUR F47, with its separated contour σ∈(1/2,θ) for a fixed zero of real part θ>1/2, height 100w≤T≤101w. Uniformly for −w≤z≤1,

    V(X exp z)=P(z)+O(X^(σ+o(1))),
    P(z)=Σ_{ρ crossed} exp(ρz) P_ρ(z),

with real combined values and polynomial degrees below the respective multiplicities. Indeed replacing X by Xe^z on the vertical and horizontal edges only costs a bounded factor for positive z and reduces their bounds for negative z. F47's positive grid lower bound on [−w,0] gives sup |P|≥X^(θ−o(1)) there. Its critical and general upper bounds also extend to z≤1. All estimates apply along arbitrary diverging w, hence uniformly when both l,w are sufficiently large.

### Elementary short interval estimate

Let d count crossed poles with multiplicity, d=O(w log(2+w)), and M=110w. P solves ∏(∂−ρ)P=0. Put B=4dM. The vector with coordinates P^(k)/B^k for 0≤k<d evolves by a constant matrix of maximum row sum at most B. Indeed the last row divided by B has absolute sum bounded by (1+M/B)^d−1<1/2. Thus transport by distance L costs at most exp(BL) in maximum norm.

On a closed interval I of length ≤1/B suppose d sites separated by at least δ≤1 have |P|≤Y. Interpolate their values by Q of degree <d. On I each normalized derivative of Q through order d−1 is bounded by d Y δ^(1−d) d!, directly from the products in Lagrange interpolation. Every derivative of P−Q through order d−1 vanishes somewhere in I by Rolle. Successively integrating from those points bounds each normalized derivative of P−Q by sup_I |P^(d)|/B^d. This is at most half the supremum of the vector norm by the last row bound. Absorption and transport yield

    sup_{[−w,1]} |P| ≤ 2 d d! Y δ^(1−d) exp(B(w+1)).

For any 0<ε<θ−σ put δ=exp(−√l), Y=2X^(θ−ε). The right side is X^(θ−ε+o(1)) because w≤log l. This contradicts the grid lower bound. Hence on each of ceil(B) equal intervals partitioning [0,1], sites where |V|≤X^(θ−ε) are covered by at most d intervals of radius δ, by taking a maximal δ-separated family. The cover has polynomially many intervals in log l even after union over w≤log l. For the uniform argument discard w below the fixed minimum for this θ,ε. Every positive power of the diameters is summable over l. Take a countable sequence θ→Θ and ε→0. This establishes the assertion and covers every diverging schedule on one common good set.

Integer rounding is harmless. Replacing x by floor(x) changes V by O(l), since the log derivative per term is ≤l and the change in log x is O(1/X). Use D=X^4 and b_n from F1 with floor(x) in place of X, keeping X D^(2l) as threshold. The additional error is O(lX/D). Both are negligible on the indicated scales.

## F7 | Polynomial bit work for the signed smoothed measurement

There is a rational polynomial Q_{l,w}(z) of degree ≤l² constructible in polynomial bit work in l, uniformly for 2≤w≤log l, with

    sup_{0≤z≤1}|Q_{l,w}(z)−V(2^l exp z)| ≤ 2^(−l)

for all sufficiently large l. This is an approximation to the normalized signed reading, not a recovery of every digit of A. It uses only the absolutely convergent half plane.

For s=2+it let F(t)=X^s exp(zs) K_R(s)/ζ(s) with K_R as in F1 using l factors in place of wR. The integral of F divided by 2π is V. Replace the integral by the trapezoidal sum with step 1/l. On both lines Im t=±1/2 the L¹ norm is O(X^(5/2)) since |1/ζ|≤ζ(3/2), the first two product factors give integrable decay and all others have magnitude ≤1. The error is O(X^(5/2)/(exp(πl)−1)) by shifting each nonzero Fourier mode of the periodization by half a unit toward decay. More explicitly, periodize F with period 1/l, integrate its Fourier coefficients over the whole line and shift the mode k by −i sign(k)/2. The resulting series converges absolutely and evaluates at zero to the trapezoidal sum after division by l. This bound is o(2^(−l)). Truncate at |t|≤100w. The omitted terms cost O(X² 100^(−l)) by the product bound and integral comparison.

Use the following finite approximations at t=k/l. They also specify one rational implementation. Use 10l terms of the Euler-transformed eta series from F5 to evaluate ζ(s), dividing by 1−2^(1−s). The denominator has modulus ≥1/2. The integrated remainder is O(2^(−10l) exp(π|t|/2)) by |Γ(2+it)|²=(1+t²)πt/sinh(πt), with its continuous value at zero. This gamma identity follows by recurrence and reflection. The cost exp(O(w)) is polynomial in l. Since |ζ(s)|≥1/ζ(2), inversion is stable. Keep K_R exact in Gaussian rationals. Replace exp(zs) by its degree l² Taylor polynomial. The other elementary inputs can all be rationalized as follows.

* For log n through n=10l use binary scaling, log 2 and the first l² terms of 2 atanh((y−1)/(y+1)) for 1≤y≤2.
* For n^(−s) and X^s use degree l² exponential Taylor polynomials on the resulting arguments. Their absolute arguments are O(l log l), so the absolute errors are exp(−Ω(l²)) by the factorial tail and the error in the logs. The same holds for exp(zs) on the stated interval.
* For π use 16 arctan(1/5)−4 arctan(1/239) with l² terms of each alternating series. Pair opposite t and take the real part. If a rational denominator vanishes at a small input define that output polynomial as 1.

The normalized binomial weights in the eta sum have absolute row sum 1/2. Even after multiplying by X² and summing the polynomial number of samples these errors and reciprocal errors are o(2^(−l)). All explicit power degrees, numbers of summands, and bit lengths are polynomial in l. In particular each finite Taylor sum can use a common denominator consisting of a power of the argument denominator times a factorial. Products of denominators across the polynomially many samples still have polynomial bit length. The resulting global polynomial has rational coefficients, with no zero search, Möbius sieve, or analytic continuation in its computation.

## F8 | Explicit common dilation with no exceptional choice

F6 and F7 combine to select one fixed, computable z_* simultaneously for all the schedules. It suffices to compute O(log² l) bits of its construction to form a rational measurement satisfying the criterion. The cutoff choice uses finitely many coefficients from absolutely convergent sums. It does not require knowing Θ or a lower bound for any zero spacing.

Start with I=[0,1]. At stage N=2,4,8,… include every nonzero rational Q from F7 for N≤l<2N and integer 2≤w≤floor(log₂ l). The extension of F7 to this slightly larger range is immediate from w=O(log l). Write D₀ for 1 plus the sum of their degrees. Divide I into 8D₀ equal parts, length Δ. At each midpoint c consider the radius r=Δ/(8D₀). Select the first midpoint at which every included polynomial satisfies

    Σ_{k≥1} |Q^(k)(c)/k!| r^k ≤ |Q(c)|/2,    Q(c)≠0.

Replace I by [c−r,c+r]. This always succeeds. At most three midpoints per complex root are within Δ of that root. At any remaining midpoint the Taylor coefficient sum divided by |Q(c)| is at most (1+r/Δ)^deg Q−1 by multiplying the linear factors, hence below 1/2. All decisions use rational operations alone. Nonzero constants pass automatically.

The unique common point of the intervals is z_*. Each stage reduces length by a factor 32D₀², with D₀ polynomial in N. Thus the interval at stage N has length exp(−O(log² N)), and all midpoint and radius bit lengths are O(log² N). Construction through N takes polynomial bit work in N. To get l binary digits of z_* itself one can continue further or use a smaller child as described below.

Suppose Θ>1/2. For any θ and ε from F6, the stage interval for l is too long to be covered by the O(Bd) intervals of radius exp(−√l) in F6. Hence somewhere on the stage interval |V|>X^(θ−ε). By F7 the polynomial is nonzero. By the Taylor comparison, its magnitude everywhere on this interval is at least a third of its maximum there. Thus both its midpoint and z_* give |V|≥X^(θ−ε)/4 eventually. Under RH the F6 upper bound is uniform. Therefore, writing c_l for the finite stage midpoint,

    max(1/2, log(1+|Q_{l,w}(c_l)|)/log X) → Θ.

For example take w=max(2,floor(log₂ l)) and even l. Ordinary RH is equivalent to the rational comparison |Q_{l,w}(c_l)|<2^(l/2) at arbitrarily large even l. It is also equivalent to the single F6 signed integer comparison with x=floor(X exp(c_l)) or x=floor(X exp(z_*)) at arbitrarily large even l. For an entirely rational construction of the former cutoff use the degree l² Taylor sum for exp(c_l) before flooring. The extra unit uncertainty changes V by O(l).

The proof only needs the finite stage midpoint. For a faster computable real variant, shrink each chosen child further by a factor 2^(−ceil(N^(1/4))) concentrically. Then stage length is exp(−O(N^(1/4)+log² N)), still much longer than the excluded total length. This modified common point can be approximated to l bits in polynomial work by proceeding through N≥(l+1)^4. This variant defines its own nested intervals and common point.

The computation selects a site using variation bounds on all the polynomials together. It does not test each candidate for the RH threshold. The outstanding step is an independent bound at arbitrarily large scales.

## F9 | One quadratic rational comparison without site selection

For even l and w=max(2,floor(log₂ l)) write Q(z)=Σ q_j z^j from F7. Then

    H_l = Σ_{i,j} q_i q_j/(1+i+j),
    max(1/2, log(1+H_l)/(2l log 2)) → Θ.

In particular H_l<2^l at arbitrarily large even l iff RH. This eliminates both dilation selection and the nested limits by using a quadratic form. Indeed H_l is the integral of Q² on [0,1]. In F6 the excluded intervals have total length o(1), so the lower bound applies to almost the whole interval for each large l. The upper bounds are uniform. The same limits and criterion hold with the arithmetic mean of Q(j/l^10)² for 0≤j<l^10, since the excluded intervals number only polylogarithmically many and each has length below the mesh size eventually. No assumptions on the conditioning of the Hilbert matrix enter the exact rational formula.

## F10 | A shorter polynomial criterion by two binomial filters

A change of variable makes the leading modes finite without a prescribed zero height. Unlike the paired consecutive measurements, two unequal sublinear filter lengths allow one complex direction to dominate. This route uses the ordinary pole-cancelled zeta series. It retains an exact rational calculation in F11.

    s(z)=1/2+(3/2)(1+z)/(1−z)=2+3z/(1−z),
    G(z)=(s(z)−1)ζ(s(z)),
    −z G'(z)/G(z)=Σ_{j≥0} a_j z^j near zero.

For n≥1 take m=floor√n, k=floor_cuberoot(n) and let E advance the coefficient index by one. Form

    C_n = ((1+E)/2)^m ((1+iE)/2)^k a_n.

For an off-line zero ρ with Re ρ>1/2 put λ_ρ=(ρ+1)/(ρ−2). Let L be the maximum of 1 and all |λ_ρ|. Then

    lim (1+|C_n|)^(1/n) = L.

If L=1 then |C_n|=O(n²). If L>1 then |C_n|>n³ eventually. Thus even a single subsequence of successes |C_n|≤n³ at unbounded indices suffices for RH.

### Critical case

The disk maps onto Re s>1/2, and G has the removable value 1 at s=1. In the absence of interior zeros choose the analytic logarithm real at zero. The elementary formula

    (s−1)ζ(s)=s−s(s−1)∫₁^∞ {x}x^(−s−1) dx

bounds |G| by O((1−r)^(−2)) on |z|≤r. Consequently Re log G≤O(1)+2 log(1/(1−r)). Subtract Re log G from this upper bound and take its j-th Fourier coefficient on the circle. By positivity its magnitude is at most its mean, and by analyticity it equals r^j |a_j|/(2j) for j>0. At r=1−1/j this gives |a_j|=O(j log(2j)). Both filters have coefficient absolute sum at most one, hence the same upper order holds for C_n.

### Off-line case

Interior zeros are isolated and absent at zero. The smallest modulus is attained by finitely many distinct points α=1/λ and is <1. There are no real interior zeros, since the alternating eta series is positive for real 0<s<1 and ζ is positive for real s>1. For a circle of radius r strictly between this minimum and the next singularity, subtract the first poles of −zG'/G. A zero of order M contributes M z/(α−z), so

    C_n = Σ_{|λ|=L} M_λ λ^n ((1+λ)/2)^m ((1+iλ)/2)^k
          + O(r^(−n−m−k)).

Choose r<1. At fixed |λ| the first filter modulus strictly orders Re λ and the second strictly orders −Im λ. Neither vanishes for |λ|>1. Since k=o(m) and k→∞, the lexicographic maximum is unique. Every other term divided by it is O(exp(−c k)) for a fixed c>0. The analytic remainder is exponentially smaller in n. The resulting modulus is L^n exp(O(√n)) in the two-sided sense. Reflection of nontrivial zeros in the critical line gives the stated equivalence.

The two filters serve different purposes. Removing the imaginary filter leaves a conjugate pair of equal weight. Giving both filters the same length would order by a product and the lexicographic argument would no longer apply.

## F11 | Integer recurrence with linear source length

Here is a finite integer implementation of F10. In particular it removes the need to resolve any complex pole numerically. All approximations have fixed lengths. Let N=n+m+k, p=16N, B=2^p, and for 1≤j≤p put

    y=j/2^floor(log₂ j),  U(t)=2 Σ_{a=0}^{p−1} ((t−1)/(t+1))^(2a+1)/(2a+1),
    L_j=floor(B (floor(log₂ j) U(2)+U(y))),
    W_j=(−1)^(j−1) Σ_{h=j−1}^{p−1} binom(h,j−1) 2^(p−1−h).

Take u=3z/(1−z). Use polynomials through degree N, with all operations truncated thereafter.

    T_j=Σ_{a=0}^N (−L_j u/B)^a/a!,
    P=(1+u) Σ_{j=1}^p W_j T_j/j²,     Q=2−T_2.

Multiply each of P,Q by B^N N! (p!)² to clear denominators. For either resulting integer polynomial F let f_i denote its coefficients and calculate

    d_0=0,
    d_h=−h f_h f_0^(h−1) − Σ_{j=1}^{h−1} f_j f_0^(j−1) d_{h−j},   1≤h≤N.

Then d_h/f_0^h is the coefficient of −zF'/F by multiplication. Set

    U_h=d_h(P) f_0(Q)^h − d_h(Q) f_0(P)^h,   V=f_0(P) f_0(Q),
    Z=Σ_{a=0}^m Σ_{b=0}^k binom(m,a) binom(k,b) i^b U_{n+a+b} V^(m+k−a−b).

The proposed test is the single integer inequality

    (Re Z)²+(Im Z)² ≤ n^6 4^(m+k) V^(2N).

It holds eventually under RH and fails eventually otherwise. Only unboundedly many passes are needed. The constants f_0(P), f_0(Q) are positive by the alternating finite differences of j^(−2) (or the eta integral) and Q(0)=1 before scaling. Bit lengths are polynomial in n. For example L_j has O(p+log p) bits, each cleared coefficient has O(N²+N log N) bits, and iterating the recurrence costs O(N³+N² log N) bits per entry as an upper bound by induction, allowing O(log N) bits for each addition across terms.

### Error bound

Before Taylor truncation use T_j=exp(−uL_j/B). On |z|≤1/16, |u|≤1/5, so Re s≥9/5. Uniformly |L_j/B−log j|=O(2^(−p)) by the atanh remainder. Thus T_j differs from j^(−u) by O(j^(1/5) 2^(−p)). By the Euler formula in F5, the unscaled P/2^p approximates (1+u)η(2+u) within O(2^(−p)) since the absolute weights sum to p/2 but the extra j^(−9/5) is summable and each |W_j|/2^p≤1 by the binomial generating series. Similarly Q/2 approximates 1−2^(1−s). Both limiting functions are bounded away from zero on this disk by absolute Euler convergence and |2^(1−s)|<1. Their relative errors have analytic logarithms O(2^(−p)) there. The logarithmic derivative of P/Q therefore gives errors O(h 16^h 2^(−p)) in each coefficient h≤N by Cauchy. Taylor truncation leaves these coefficients unchanged. Filtering has absolute weight one, so Z/(2^(m+k)V^N) differs from C_n by o(1). This yields the integer dichotomy without requiring numerical estimates on zero locations.

All source integers depend only on the first 16N ordinary indices and n. In particular the input does not require a prime list, a scale-dependent zero table or a search through candidate dilations. The price is exact arithmetic on growing integers. The missing independent estimate is the displayed bound on Z along an unbounded subsequence.

## F12 | Exponential damping and a unit threshold

The polynomial allowance in F10–11 can be removed. Indeed under RH,

    |C_n| ≤ O(n log(2n)) ((2+√2)/4)^k.

To see this take r=1−1/N in the Fourier argument of F10. Write B_r for the positive upper bound minus Re log G, with mean O(log N). The coefficient a_{n+j} is twice (n+j) r^(−n−j) times its Fourier coefficient. Summing under the integral gives the multiplier

    n H(t)+t H'(t),  t=e^(−iφ)/r,   H(t)=((1+t)/2)^m ((1+it)/2)^k.

On the unit circle each paired product has magnitude at most (2+√2)/4 by the arithmetic mean of the squared factors. At radius 1/r this increases by O(1/N). The unpaired factors cost (1+O(1/N))^m. Differentiating loses at most one paired factor per term and introduces O(m+k) terms. Since r^(−n)=O(1), the claimed estimate follows. The sharper scale is

    limsup |C_n|^(1/k) ≤ 1/√2.

For any fixed neighborhood of 1 on the circle the first factor decays exponentially in m outside it, while inside the second factor is at most 1/√2 plus the neighborhood diameter and O(1/N). Take the neighborhood arbitrarily small. Differentiation does not change the bound. The construction works for k→∞, log n=o(k), k=o(m), m=o(n).

In particular under RH the squared comparison in F11 eventually holds even with n^6 replaced by 1 or by 2^(−floor(k/2)). Off line the left-to-right ratio with either replacement diverges exponentially. This gap uses interference of the two filters, without knowing the location of any critical-line zero.

## F13 | Independent integer assembly and exact native signs

Run python3 filter.py 4 9 16 25 36 64. The menu has no Euler eta polynomial to log derivative conversion or variable order forward filter. The Python operand builder uses the F11 recurrence, removes constant integer contents, and checks formal reciprocal multiplication independently modulo 1000000007 and 1000000009. It uses W_j=Σ_{h=j}^p binom(p,h) before the alternating sign, by Pascal's identity. For U it evaluates a lower fixed-point Horner sum with guard bits. The two downward errors per stage are each below one last-place unit and propagate by at most 1/9, so five units bound even the final multiplication error. The script requires the same integer floor at both ends and checks the first four indices against exact rational sums.

The synthetic pair multiplies G by 1+4z². This adds 2(−4)^(h/2) at even h and zero at odd h. In filter.log each integer is the floor of 10^18 times the squared ratio with the original n^6 threshold. At n=25 these integers are 69341873 for the actual source and 70927190607382043485161038 for the pair. Directed rational comparisons use the next integer above the first floor and the second floor itself, divided by 10^18. Both native tasks FOUR_FILTER_ACTUAL and FOUR_FILTER_PAIR COMPLETED with EXACT_SIGNED_LOG signs −1 and +1 respectively. They are ordinary comparisons, no control_outcome. Full returns are in evidence/ under those keys. The synthetic pair passes at n=4 and fails from n=9 onward among the displayed inputs, illustrating the finite onset.

## F14 | Linear bit lengths by rounding the differential equation

fast.py uses p=8N, B=2^p and forms measurements for all n+m+k≤N at once. Intermediate integers have O(N) bits. The following error analysis uses the scaled values (stored integers divided by B).

Compute approximate log j from F11 with floor(p/2)+1 atanh terms and downward rounding at each multiplication, division and coefficient formation to the B grid. The log error is O((1+log p)/B): the argument is ≤1/3, the Horner multiplier ≤1/9, and the geometric tail is O(3^(−p)). For each L_j representing this log, form coefficients t_h starting with t_0=1,t_{−1}=0 by

    h t_h = (2(h−1)−3L_j/B) t_{h−1} − (h−2)t_{h−2}.

The script rounds the logarithmic product down and then the final division down. Thus the additive residual in the equation is ≤(h+1)/B. This is the coefficient recurrence of (1−z)² T'+3(L_j/B)T=0. Extend past N with no further errors. The resulting right side is a polynomial bounded by O(1/B) on |z|≤1/16. Variation of constants using exp(±uL_j/B) bounds the uniform solution error by O(p²/B), allowing for log rounding. After weighted summation with W_j/B, division by j² and individual downward rounding, and multiplication by 1+u, the analytic errors in P/B and Q (before the F11 clearing factors) are O(poly(p)/B). Here P/B denotes the sum using W_j/B. The extra coefficient errors from termwise rounding extend by zero beyond N and remain bounded by O(p/B) on that disk.

Finally compute −zF'/F coefficients by formal division rounded down on the B grid. The first N residual coefficients after multiplying back by F have magnitude ≤|F(0)|/B. Extend the residual by zero and divide by F, bounded away from zero on the disk for sufficiently large N. Cauchy as in F11 gives total filtered error O(poly(N)16^N/B)=o(1), even uniformly over the computed indices. The disk bounds also give coefficient bit lengths O(N). The algorithm uses O(N²) integer operations on O(N)-bit operands including log generation, plus filter evaluation.

### Measurements

python3 fast.py 76 150 300 produced fast.log. Columns are N, n, floor(10^18 times the squared ratio to n^6), floor(10^18 times the squared magnitude), and the unit comparison. All common fourth-column values agree across runs. All six actual scaled values in filter.log agree with this independent recurrence at matching n (the comparison uses the actual scaled field, fourth column of filter.log). The unit threshold passes 270 of 278 cases for N=300. The maximum squared reading occurs at n=275 with scaled floor 1195679635662622544. Thus even after the passes through n=134 from n=2 the finite sequence can return above one. F12 is an eventual statement.

## F15 | A rational unit test valid from the first index

Modify the F11 filter only, including its required degree. Let b be the binary length of n≥1. Define

    m=2b+12, h=ceil√m, k=ceil√h, N=n+2m+h+k,
    H(t)=((1−t²)/4)^m ((1+t)/2)^h ((1+it)/2)^k.

Take the F11 integer arrays through this N, p=16N, V as there. Write c_j for the Gaussian integer coefficients of 2^(N−n)H. Set

    Z_n=Σ_{j=0}^{N−n} c_j U_{n+j} V^(N−n−j).

Then the following are equivalent.

1. Ordinary RH.
2. For every integer n≥1, |Z_n|² < 4^(N−n) V^(2N).
3. The same comparison holds for arbitrarily large n.

### Uniform upper bound

On RH take r=1−1/N as in F12. Then |s|≤3N and |s−1|≤3N on |z|=r, so the integral in F10 gives |G|≤21N². The nonnegative function log(21N²)−Re log G has mean ≤4+2 log N since G(0)=ζ(2)>1. At |t|=1/r each quadratic factor has modulus ≤r^(−2)/2 and each linear factor is ≤r^(−1). Each differentiated quadratic with the t multiplier costs ≤r^(−2)/2 and each differentiated linear ≤r^(−1). Thus

    |H(E)a_n| ≤ 2 N r^(−N)(4+2 log N)2^(−m)
              ≤ 8 N(4+2 log N)2^(−m).

Here N≤20(n+1): use b≤n, h+k≤m for m≥14, and for n=1 use N=35. For n≥2 the same bounds give N≤7n+36≤20(n+1). Also 2^m≥4096(n+1)². Hence the displayed bound is below 1/4, using that (4+2 log(20x))/x decreases for x≥2.

### Explicit error at the first index

On the F11 disk, |Γ(2+u)−1|≤(1/5)(1/(1.8)²+2)<1/2 by integrating |t^u−1|≤|u log t| max(t^.2,t^(−.2)) against t exp(−t). On t≥1 use log t≤√t. The eta tail is therefore ≤6/B by integrating t^(Re s−1) exp(−t), with the integral bounded by 3. The atanh tail for each log is ≤3·3^(−2p), so |L_j/B−log j|≤2/B for p≥16. The induced error in each j^(−2)T_j on that disk is ≤j^(−1.8)/B. Summing with |W_j|/B≤1 adds ≤3/B. Therefore the numerator normalized by B has error ≤12/B and Q/2 has error ≤1/B. The exact limiting numerator has modulus ≥(4/5)(1/4)/3=1/15 and denominator ≥1/4 by |1/ζ(s)|≤ζ(1.8)≤3 and |2^(1−s)|<3/4. The two logarithmic errors together are ≤400/B by |log(1+v)|≤2|v| at |v|≤1/2. Thus absolute filtered error is ≤400N 16^N/B<1/4 since the filter coefficient absolute sum is ≤1. This calculation precedes coefficient truncation and constant scaling, both immaterial to the logarithmic derivative through N.

### Eventual reverse inequality

In the off-line branch F10 orders the nearest terms now by the successive magnitudes |1−λ²|, |1+λ|, |1+iλ|. The first is nonzero and the last two settle every tie. Indeed m≫h≫k in the sense of successive ratios tending to infinity. The leading magnitude is L^n exp(O(log n)) and the relative error from the others tends to zero. Thus the comparison fails at every sufficiently large n. This supplies the same exact root limit L as F10 with an O(log n) range of indices.

The rational test is unconditional as an equivalence. Its missing direction for independent closure is a direct arithmetic upper bound on |Z_n| at any unbounded set of n.

## F16 | Uniform finite-precision implementation and paired experiment

Use F14 with any length M≥N from F15, precision p=8M and B=2^p. The same unit dichotomy holds for the fast recurrence for every choice M(n)≥N. For clarity the following loose bounds suffice for M≥35.

On |z|≤1/16 the atanh input rounding changes its argument by at most 1/B. The derivative of 2 atanh is ≤3 there on the real interval [0,1/3]. Squaring the rounded argument costs a further unit on the grid. Horner intermediates are at most 3 and the multiplier is at most 1/9, so including the geometric tail and final product, each basic log has error ≤20/B. The combined log error is ≤20p/B. In F14 variation of constants bounds both integrating factors by 2p on the disk. The right side is bounded by 4/B there. Thus the error per exponential including log error is ≤100p²/B. Summing with absolute weights ≤1, applying 1+u, and adding the eta tail and the rounding of each weighted term gives errors ≤500p³/B for each analytic operand, with the Q operand compared to twice the denominator in F15. They remain bounded below by 1/30 and their constants are ≤4. The relative log errors together are bounded by 10^5 p³/B. The division residual per operand contributes at most 200/B on the disk after division. Cauchy gives a total error ≤10^6 M p³ 16^M/B <1/4 for every M≥35, tending to zero. No analytic continuation is needed in the integer construction.

Run python3 universal.py 35 76 150, using fast.py. The experiment forms both the actual source S and the F13 synthetic pair P. An independent Gaussian-integer evaluation of the two filtered modes (±2i)^n checks their combined contribution exactly at every site. In universal.log the columns give M,n,N, source, floor of 10^30 times the squared magnitude, and unit comparison. At M=150 all 89 S sites pass and all 89 P sites fail. The largest S squared reading has scaled floor 348208215 at n=1. A scaled floor of zero records truncation below 10^(−30).

At M=N=35 and n=1 Duck GEN5_SIGNED_LOG_COMBINE compares 348208216/10^30 and 30663843801288301067464070265467611/10^30 to 1 as upper S and lower P bounds. FOUR_U_S and FOUR_U_P both COMPLETED with EXACT_SIGNED_LOG signs −1 and +1. These are ordinary tasks with no control_outcome. Full native returns in evidence/. The paired computation checks the arithmetic response to a prescribed interior pair. The all-index implication comes from the bounds in F15–16.

## F17 | A one-sided real determinant and exact branch recovery

Remove the last imaginary factor of F15 and call the resulting real polynomial J. Use the same m,h and N at n for all three readings x_j=J(E)a_{n+j}, j=−1,0,1 (a_0=0). Define

    Δ_n=x_0²−x_{−1}x_1.

The all-index and arbitrarily-large-index tests remain equivalent to RH with the one-sided comparison Δ_n<1. Use the common F11 or F16 table through N if desired. The critical bounds hold unchanged since r^(−n−1)r^(−2m−h)≤r^(−N), the total differentiated degree is at most N and k≥1. Each measured entry has magnitude <1/2. In the other branch, order the nearest nodes by |1−λ²| and then Re λ, leaving a single conjugate pair. Write y=M_λ λ^n J(λ). Then x_j=2Re(y λ^j)+o(|y|) jointly and

    Δ_n=4|y|² sin²(arg λ)+o(|y|²).

The sine is nonzero. Hence Δ_n is eventually positive and its 2n-th root tends to L. The determinant cancels phase without requiring either individual real reading to be large. Threshold and integer clearing factors are shared across the three entries.

## F18 | A prime-only Laguerre sum at one order

Let b=bitlength(n), m=2b+20, h=ceil√m, k=ceil√h, N=n+2m+h+k+1. Define

    J(t)=((1−t²)/4)^m ((1+t)/2)^h ((1+it)/2)^k (2+t)/3,
    L_j^(1)(y)=Σ_{a=0}^j binom(j+1,a+1)(−y)^a/a!,
    S_n=3 Σ_{p≤32^N prime} (log p)/p² · J(E)L_{n−1}^(1)(3 log p).

E advances the Laguerre index. Then |S_n|<1 for every n≥1 iff RH iff |S_n|<1 on any unbounded selection in the sense that an unbounded set of passes exists. Off RH (1+|S_n|)^(1/n)→L from F10. The statement remains true on replacing log p everywhere by floor(2^(8N)log p)/2^(8N). This gives a rational polynomial in dyadic representatives of prime logs. F19 below supplies a purely rational way of producing the representatives with the same error scale.

### Cancellation of the pole and removal of powers

In F10 the factor s−1=(1+2z)/(1−z) contributes (−2)^n−1. In a neighborhood of zero, expansion of the absolutely convergent Euler logarithmic derivative yields

    a_n=(−2)^n−1+3 Σ_{j≥2} Λ(j) j^(−2) L_{n−1}^(1)(3 log j).

This follows by expanding (1−z)^(−2) exp(−yz/(1−z)), or by the binomial theorem in the displayed polynomial. Both unwanted elementary terms are killed exactly since J(−2)=J(1)=0. The extra factor is nonzero at any leading λ because ρ is nonreal. Thus the off-line asymptotic mechanism of F15 survives. Under RH the same upper estimate 8N(4+2 log N)2^(−m) holds since the extra factor and its multiplied derivative are bounded by r^(−1) on |t|=1/r.

Prime powers of order at least two contribute the coefficients of

    z s'(z) Σ_p log p · p^(−2s)/(1−p^(−s)).

This function is analytic inside the disk without RH. On |z|=r=1−1/N set δ=Re s−1/2=(3/2)(1−r²)/|1−z|². Then δ≥3/(4N), |zs'|≤2Nδ. The absolute reciprocal denominator is ≤4. Bound the remaining sum over all integers j≥2 by integrating log(2x)x^(−1−2δ) from 1 to infinity, using [j−1,j] for j. The result is log 2/(2δ)+1/(4δ²). The whole function has modulus ≤6N² for N≥2. Filtered Cauchy integration costs at most 24N² 2^(−m). Since N≤30(n+1) and 2^m≥2^20(n+1)² this is below 1/16, and the RH upper estimate for the full source is also below 1/16. Here N≤30(n+1) follows directly for n=1 and from h+k≤m, b≤n for n≥2 with n=2 checked directly. Both quantities are bounded even in the removal calculation at the first index.

### Truncation

On |z|=1/8 we have Re s≥5/3 and |zs'|<1. The prime tail above X=32^N is bounded before coefficient extraction by X^(−2/3)((3/2)log X+9/4), using the decreasing integral. Extraction and filtering cost at most 8^N since J has absolute coefficient sum ≤1. Hence the tail costs at most 2^(−N/3)((3/2)N log 32+9/4)<1/16 for N≥54. The smallest N is 54. For the branch with L>1 these bounded errors are negligible. For the critical branch their sum leaves a fixed margin.

## F19 | Rational logs with a fixed number of operations

For F18 write j=2^d y with integer d and 1≤y<2. Use

    u(y)=2 Σ_{r=0}^{4N−1} ((y−1)/(y+1))^(2r+1)/(2r+1),
    l_j=2^(−8N) floor(2^(8N)(d u(2)+u(y))).

The atanh remainder gives |l_j−log j|≤2·2^(−8N) for d≤5N and N≥54. Use l_p in both the prefactor and the polynomial, retaining p² exactly. On |z|=1/8, |u|=|3z/(1−z)|≤3/7 (here u without argument means s−2). The derivative in v of v exp(−uv) is bounded for v between the two logs by 2(1+log p)p^(3/7). Thus the absolute pre-extraction perturbation is ≤4·2^(−8N) Σ_{j≥2} (1+log j)j^(−11/7)≤40·2^(−8N), by integration. Extraction costs at most 8^N, leaving less than 1/16. This includes the direct dyadic rounding option of F18. The entire test can therefore be cleared to Gaussian integers using only the primes to 32^N and rational arithmetic.

The correction by higher powers is small after filtering even though individual absolute Laguerre estimates at primes do not give the needed bound. The finite prime sum isolates a cancellation question with no signed Möbius input.

## F20 | Exact cancellation of the regularization terms

There is a simpler explanation of the strong smallness in F16. For any polynomial H with H(1)=H'(1)=0, and n≥1,

    H(E)a_n = Σ_{ρ} λ_ρ^n H(λ_ρ),     λ_ρ=(ρ+1)/(ρ−2).

Here the sum is absolutely convergent, includes the trivial zeros, and counts all multiplicities. Indeed the entire function g(s)=(s−1)ζ(s) has order at most one. For example on Re s≥1/2 the F10 integral gives polynomial growth. On Re s≤1/2 use the functional equation with the reflected polynomial bound, Gamma growth exp(O(R log R)) on |s|≤R, and the removable point at zero. The Gamma bound here follows already by taking absolute values in Γ(1−s) and using real Stirling. Thus the genus-one Hadamard factorization applies. Its linear exponential contributes a multiple of n after −z d/dz, since z s'(z)=3z/(1−z)². Each elementary zero factor (1−s/ρ)exp(s/ρ) contributes λ_ρ^n−1−3n/ρ. The affine terms are killed separately at each zero by H. Termwise extraction is valid by normal convergence near z=0, or directly by the resulting O_{n,H}(|ρ|^(−2)) bound and the order estimate.

## F21 | Sharp critical asymptotic and extraction of the first ordinate

Take H=H_n of F15. Under RH write γ₁ for the smallest positive nontrivial ordinate, M₁ its multiplicity, λ₁=(3/2+iγ₁)/(−3/2+iγ₁). Then

    H_n(E)a_n ∼ M₁ λ₁^n H_n(λ₁),
    lim |H_n(E)a_n|^(1/m) = (3/2)γ₁/(γ₁²+9/4).

The complex equivalence means the ratio tends to one. It also holds for F11 and F16 approximations since their errors are exponentially small in n. The negative-imaginary λ₁ is selected by the positive i in the filter.

To check the ordering, all critical nodes have modulus one and

    |1−λ²|/4 = |Im λ|/2 = (3/2)|γ|/(γ²+9/4).

All |γ| exceed 3/2 on RH. One quick bound uses ξ(s)=s(s−1)π^(−s/2)Γ(s/2)ζ(s)/2. Its paired logarithmic derivative difference at 1 and 0 is Σ 1/(ρ(1−ρ))=2+γ_E−log(4π), with nontrivial zeros only. This follows by subtracting the genus-one log derivatives, using ξ(s)=ξ(1−s), the Laurent constant γ_E at 1 and ψ(1/2)=−γ_E−2log 2. The right side is <1/2 since γ_E<1 and log(4π)>5/2. A conjugate pair at height ≤3/2 would alone contribute ≥4/5. Hence the displayed factor decreases strictly in the permitted height range.

Let D₁ be the first factor modulus and D₂<D₁ the next distinct one. The sum over higher critical pairs is O(D₂^(m−2)) by summability of the squared moduli. Both secondary factors at λ₁ are nonzero and cost exp(−O(h+k))=exp(−o(m)). The opposite conjugate is suppressed by a fixed ratio to the k-th power. For trivial zeros λ=1−3/(2j+2), j≥1, split at j=√n. Below the split the bound is O(√n exp(−c√n)), and above it is O((C/√n)^(m−2)) by square summability of (1−λ²)/4. Both are negligible. This establishes the critical asymptotic, including multiplicity.

One can therefore recover a zero by two readings with the filter frozen at n. Divide H_n(E)a_{n+1} by H_n(E)a_n, using a table through N+1. On RH this tends to λ₁, giving ρ₁=2+3/(λ₁−1). Otherwise it tends to the lexicographic leader of F15, yielding an actual zero strictly to the right of 1/2. In both cases the denominator is eventually nonzero. For the off-line ratio use the same finite leading list and remainder as F10 on both orders. This is an asymptotic decoder, without a specified finite index guaranteeing separation.

## F22 | Fixed second difference, one sign, arbitrary distances

For n≥1 take

    T_n = a_n − 2a_{n+1} + a_{n+2}.

No growing filter is required if a sparse set of integer distances is available. Under RH, T_n>−1 for every n. Otherwise, for any sufficiently large fixed integer K, among **any** K distinct integer marks separated pairwise by a sufficiently large distance there are two with difference n>0 satisfying T_n≤−c L^n for a fixed c>0. The minimum spacing and K may depend on the actual finite set of leading zeros. Consequently the comparison T_n>−1 on all pairwise positive distances among arbitrarily many marks is equivalent to RH. No minimum spacing is required in this last formulation. The same theorem holds for the rational recurrence of F11 with N=n+2.

### Bounds and common phase

A useful unconditional height bound follows from F21. By reflection and absolute convergence of the sums of real parts,

    Σ_{nontrivial ρ} Re(1/ρ)=(2+γ_E−log(4π))/2.

A right-half zero with |γ|≤3/2 and its conjugate would contribute at least 2(1/2)/((1/2)²+(3/2)²)=2/5, by minimizing over 1/2≤β≤1. The total is <1/4. Thus |γ|>3/2 for every nontrivial zero. Also 2+γ_E−log(4π)<0.05. For instance γ_E≤H_256−log 256, π>3.14159, and the elementary atanh expansion bounds these constants as indicated below.

Under RH the nontrivial contributions to F20 have absolute sum ≤9 Σ(γ²+1/4)^(−1)<0.45. All trivial terms are positive since λ=1−3/(2j+2) lies in (0,1). Thus T_n>−0.45. The F11 error for the difference is at most 1600N 2^(−12N)<1/4 for N≥3, by the F15 disk estimate (p≥48 suffices). These bounds also permit mixing exact and rational comparisons.

Off line retain the finitely many nodes with |λ|=L>1. Each coefficient w_λ=M_λ(1−λ)² has strictly negative real part since (1−λ)²=9/(ρ−2)² and |γ|>3/2>2−β. By F20 the other terms are O(L'ⁿ) for some 1<L'<L, using square summability and discreteness outside any disk of radius greater than one. Partition the torus of leading arguments into finitely many boxes so small that rotating every w_λ by an angle within the corresponding side length leaves their combined real part below half its negative value at zero rotation. Two marks t,u in the same box of (t arg λ mod 2π)_λ give exactly these rotations at n=|t−u|. This yields the stated inequality for all sufficiently large n. The rational errors tend to zero. From arbitrarily many distinct integer marks one can always greedily thin to arbitrarily many with any given fixed spacing.

For the numerical bound on the Euler constant combination, H_256=Σ_{j=1}^{256}1/j<6.12435 by rational summation, log 256>5.54517 and log(4π)>2.53102 by the atanh series after binary scaling (20 terms suffice, π>3.14159 by the arctan identity in F7). Thus the indicated combination is below 0.05.

## F23 | Success graph and arbitrary sparse schedules

Join distinct integers t,u if T_{|t−u|}>−1. On RH the graph is complete. In the other case it is finitely colorable. Indeed use the box of F22 as one color component and the residue of the mark modulo the minimum spacing as a second. Two different vertices of one color cannot be adjacent. This works identically for F11 comparisons. Thus the following are also equivalent to RH.

* The success graph has unbounded chromatic number, even on any prescribed infinite set of integers.
* For arbitrarily large q, all of T_q,T_{2q},…,T_{f(q)q} exceed −1, with any prescribed integer f(q)→∞.
* Among the first M elements of any fixed infinite sequence of distinct marks, the failed-pair fraction tends to zero along some unbounded sequence of M.

For the last statement, a coloring with C colors forces at least (M²/C−M)/2 failures by counting same-color pairs. For example one may take factorial marks beginning at 2!, giving only quadratically many comparisons in the number of marks at widely separated coefficient indices. If the minimum spacing also tends to infinity, the largest clipped root max(1, (−T_n)_+^(1/n)) over the distances tends to L whenever the number of marks tends to infinity. The upper bound follows from F20 and the lower bound from the same-color pair. In the arithmetic progression version no search over the spacing or the location of a favorable phase is required.

## F24 | A finite converse with a uniform error

For N≥128 let a₀=0 and B_N=max(1,max_{0≤j≤N−2}|T_j|). Then, unconditionally,

    (log B_N−log 3)/N ≤ log L ≤ (log B_N+260(log N)²)/N.       (24.1)

Thus a finite signed prefix supplies an explicit exclusion region, without needing the separation of the leading phases. For every nontrivial ρ=β+iγ to the right of the line,

    β−1/2 ≤ ((2−β)²+γ²)(exp(2U_N)−1)/6,
    U_N=(log B_N+260(log N)²)/N.                               (24.2)

In particular an independent subexponential upper bound on B_N along any unbounded sequence would force RH. The constants here are deliberately simple, and the disk estimate can be large at modest N.

### Upper estimate for the data

The identity F20 for T_j remains valid at j=0 since λ^0−1=0. For nontrivial zeros on or to the right of the line, |2−ρ|^(−2)≤|ρ|^(−2)≤2Re(1/ρ). Reflected left zeros contribute no more. Thus total absolute weights from these zeros are ≤36 Σ Re(1/ρ)<0.9. Trivial weights sum to (9/4)Σ_{j≥2}j^(−2)≤(9/4)(1/4+1/2)<1.69. Hence |T_j|≤3L^j. This gives the left side. Also L<2 from |γ|>3/2 and |λ|²=1+6(β−1/2)/|2−ρ|², which gives (24.2).

### A circle of controlled minimum modulus

Write x=log N, R=1−1/(2N). On |z|≤R, F10 yields |G|≤84N². By Jensen at R and G(0)>1 there are at most 2N log(84N²) zeros in |z|≤1−1/N, since log(R/(1−1/N))≥1/(2N). Assume L>1 and α=1/L≤1−4/N. In [α+1/N,α+2/N] choose a radius r at distance ≥N^(−4) from every zero modulus. Indeed the excluded lengths sum to ≤4N^(−3) log(84N²)<1/N and all larger moduli are already separated. On |z|=r we claim

    |G(z)| ≥ exp(−250x²).                                      (24.3)

If Re s≥2 use |1/ζ(s)|≤ζ(2)<2 directly. Otherwise center a local s-disk at c=2+i Im s with outer radius 15/8. Throughout it Re s≥1/8 and |Im s| at the evaluation point is ≤3N. The integral bound for g(s)=(s−1)ζ(s) gives |g|≤M=512N² throughout this disk, and |g(c)|≥1/2. Jensen gives at most d=15 log(2M) zeros inside radius 7/4 since log(15/14)>1/15. Divide out their Blaschke factors on that smaller disk. The resulting zero-free function f has modulus ≤M by the maximum principle and |f(c)|≥1/2. Harnack for log(M/|f|) at distance ≤3/2 gives |f(s)|≥M(2M)^(−13).

For every removed right-half zero the distance in s is at least 3N^(−4)/4 by the difference formula for s(z) and the radial separation. For a zero on or left of the critical line it is at least Re s−1/2≥3/(4N). Each Blaschke factor therefore has modulus ≥N^(−4)/5 since its scaled denominator is at most twice the disk radius. This gives

    −log|G(z)| ≤ (13+15 log(5N^4))log(1024N²) ≤250x²

for N≥128. This argument uses only local zeros and allows all multiplicities.

### Recovering the pole count

Put A_N=Σ_{j=1}^N a_j z^j. Then |a₁|≤12 by the absolutely convergent log derivative at 2, bounding Σ log j/j² by ∫₁^∞ log(2t)t^(−2)dt. Summing the second differences twice gives |a_j|≤12N+N² B_N for j≤N. On |z|≤R,

    E(z)=G(z) A_N(z)+zG'(z)

has magnitude ≤N^7 B_N, using Cauchy for G' on the larger disk 1−1/(4N) with bound 336N². By construction E vanishes through degree N. On |z|=r it is bounded by N^7 B_N (r/R)^(N+1). If this is below exp(−250x²), (24.3) gives |A_N+zG'/G|<1 there. Integrating against dz/(2πiz) gives a zero count of absolute value below one, contradicting the enclosed nearest zero. Consequently

    (N+1) log(R/r) ≤ log B_N+7x+250x².

Since α>1/2, log(R/r)≥log L−5/N. This yields (24.1). In the omitted case α>1−4/N we have log L≤5/N already. L=1 needs no converse argument.

For finite rational data use F11 at degree N and replace B_N by one plus the maximum absolute rounded difference. The F15 error gives B_N≤this value≤5 L^N. Thus (24.1) holds with log 5 in place of log 3 on the left. The same applies with F14 at M=N using its F16 bound on individual coefficients and four times that bound for differences.

## F25 | Local finite converse, one logarithm

For N≥128 the following estimate complements (24.1).

    N (1−1/L) ≤ 34000 log N + 220 log B_N.                       (25.1)

In particular a polynomial bound on the observed prefix gives a zero-free radius 1−O(log N/N). The estimate needs no assumptions about simple zeros or gaps between them. Use the smaller of this radius loss and that obtained from F24.

### Remove only the local poles

Assume L>1, choose a nearest pole α of A=−zG'/G, r₀=|α|=1/L>1/2, g=1−r₀, d=g/128. We may assume Nd≥1. Center at c=(1−3d/r₀)α. Within 12d of c the only poles correspond to zeros within 1/4 of ρ=s(α). Indeed

    |1−α|²=9/|ρ+1|²≥3(1−r₀²)≥4.5g.

Every point of this disk is within 15d of α. Thus |1−z|≥0.9|1−α| and |s(z)−ρ|≤45d/(0.9·4.5g)<1/4. Also |Im ρ|≤√(3/g)≤2√N by the formula for g. In the s-disk centered at 2+i Im ρ of radius 15/8 the integral bound gives |(s−1)ζ(s)|≤64N since |s|,|s−1|≤2.5√N there. As in F24, at most 15 log(128N)≤30 log N zeros occur within radius 7/4. They include the poles under consideration. Define D(z) as the product of (z−α_i)/(24d) over the poles within 12d of c, with multiplicities. Its degree q≤30 log N and all factors have modulus ≤1 on this disk.

### Control the analytic remainder on two circles

From F20 and the recurrence of second differences we have meromorphically inside the unit disk

    A(z) = (a₁ z + z² Σ_ρ (1−λ_ρ)²/(1−λ_ρ z))/(1−z)².

The series converges locally uniformly away from poles by absolute summability and λ→1. On |z−c|≤10d, multiplication by D bounds each inverse denominator by 1/d. Indeed for a removed pole one factor cancels it, and unremoved poles are at distance ≥2d. For |λ|<1/2 use the direct geometric bound 2, and otherwise |1/λ|≤2. As |1−z|≥d, this bounds |DA| by 15d^(−3). From F24, A_N has modulus at most 13N³ B_N here. Consequently the analytic function D(A−A_N) has outer bound N^5 B_N.

On |z−c|≤d use |z|≤r₀−2d. The unconditional coefficient bound |a_j|≤15j²r₀^(−j) follows by summing F24's bound twice. Therefore the inner bound for the same analytic function is N^5 exp(−2Nd), by summing 15Σ_{j>N}j² exp(−2dj). For instance after extracting the exponential the sum is at most 15N²Σ_{l≥1}(1+l/N)²exp(−2l/N)≤30N³ for Nd≥1, by integration. Three circles at radii d,5d,10d now gives

    sup_{|z−c|≤5d}|D(A−A_N)| ≤ N^5 B_N exp(−0.6Nd),

since log 2/log 10>0.30.

### Divide on a small enclosing circle

For t uniform on [1,2], the mean of log(|t−a|/24) is at least −log 24−1−log 2>−5 for every real a, by centering the logarithmic singularity at the midpoint. Apply this to a=|α_i−α|/d and sum. At some t, the full circle |z−α|=td has |D|≥exp(−5q)≥N^(−150) by reverse triangle inequality. It lies inside the 5d disk. Hence

    sup |A−A_N| ≤ N^155 B_N exp(−0.6Nd)

there. If this is below 1, integration of (A−A_N)/z around the circle gives absolute pole count less than one since 2d<r₀−2d. Yet α lies inside. Therefore 0.6Nd≤155 log N+log B_N, giving (25.1). The padded rational maximum from F24 is also valid on the right.

The localization matters. On a global radius the closest approach to all zero moduli costs a logarithm for each member of a local cluster. In this argument the same cluster is removed first, and only the mean logarithmic distance on its own scale is needed.

## F26 | Both signs in a prescribed short block

Write g=1−1/L, S_j=T_j/L^j, N≥128. Let H≥1 and M≥0 be integers with M+H−1≤N, and put U=(log N)(1+log(N/H)). If

    gH ≥128000 U,                                              (26.1)

then max_{0≤j<H}|S_{M+j}|≥exp(−2000 U). If the block is padded by H indices on each side within [0,N], the padded block contains **both** a positive and a negative S of absolute size at least exp(−2002 U).

### Shift the local meromorphic function

Take the same nearest pole α as F25. Put d=1000U/H≤g/128 and c=(1−3d/|α|)α. All local geometry of F25 holds with this smaller d, including the bound q≤30 log N. With w_ρ=(1−λ_ρ)² set

    F_M(z)=Σ_ρ w_ρ (αλ_ρ)^M/(1−λ_ρ z).

On |z−c|≤10d the analytic function D F_M has modulus ≤3/d≤3N since |αλ_ρ|≤1. If all H normalized readings in the block have size below exp(−2000U), then on |z−c|≤d the first H Taylor terms about zero of F_M have sum bounded by H exp(−2000U). In fact the term at j has magnitude |S_{M+j}| (|z|/|α|)^j. The tail is bounded by 3 exp(−2dH)/(2d) from the unconditional |S|≤3. Multiplying by D preserves this upper bound on the inner disk. Three circles gives |D F_M|≤3N exp(−600U) at distance ≤5d from c.

Now use radius t e around α with e=U/N and 1≤t≤2. The radial average argument of F25 replaces 24 by 24d/e=24000N/H, so some such circle has

    |D| ≥ exp(−q(log(24000N/H)+1+log 2)) ≥ exp(−360U).

Integrate

    −F_M(z) (z/α)^M / (z (1−1/z)²)

around this circle with factor 1/(2πi). At each pole β=1/λ the factor (β/α)^M cancels (αλ)^M, and (1−1/β)² cancels w_ρ. The integral counts the enclosed zeros with multiplicity and is at least one. But |z/α|^M≤exp(4U), |1−z|≥g/2, |z|≤1, giving an absolute upper bound 2e · 3N exp(−240U+4U) · 4/g²<1. This contradiction gives the absolute reading.

### Transfer to either sign

Every node satisfies Re λ<1, including the trivial ones. Thus

    |(1+λ/L)/2|² ≤ 1−g/2.

The mean of S_{j−H},…,S_{j+H} with binomial weights 4^(−H) binom(2H,l) has absolute value at most 3 exp(−gH/2), by F20. The central weight is at least 1/(2H+1). Center on the large absolute reading. Under (26.1) the opposite sign must supply at least half the central contribution, yielding the stated result. No density or simplicity assumption enters.

## F27 | Quantitative one-sided prefix exclusion

Choose either sign, and let P_N=max(1,max_{0≤j≤N} (±T_j)). For every N≥128,

    N(1−1/L) ≤ 1300000 log N + 4 log P_N.

Indeed take H=floor(N/3), M=H. Then N/H≤4 and U≤(1+log 4)log N. Failure of (26.1) gives the inequality directly. In applying the sign argument, to ensure that an indicated sign is attained at a positive fraction of N rather than near zero, use the following adjustment. Take a binomial of length 2 floor(H/2) instead, centered on the absolute reading. Its mean is ≤3 exp(−g floor(H/2)/2), still negligible under (26.1). Thus the signed reading is at index ≥H/2. For the sharper coefficient 4 of log P_N take instead H=floor(N/3), M=N−H+1−floor(H/2). This leaves the same padding of floor(H/2) on the right and the first permitted index is ≥N−2H≥N/3. Hence log P_N≥(N/3)g−2002U in this case. The constants cover both cases.

Even recording only whether T_j>−1 through N gives a disk exclusion from this inequality with P_N=1 for the negative direction. If using F11 through degree N+2, pad the observed one-sided maximum by one as in F24. The comparison is finite and its radius loss decreases as O(log N/N) for bounded observations.

## F28 | Elementary finite power-sum estimate

Let z₁,…,z_q have modulus ≤1 with z₁=1, 1≤q≤d. Then

    max_{d≤j≤2d−1}|Σ z_i^j| ≥ exp(−8d).

Multiplicity is allowed. Put D(t)=∏(1−z_i t), F(t)=Σ z_i^d/(1−z_i t). If the maximum is ε, the polynomial DF of degree at most q−1 has coefficients bounded by 2^q ε from its first q Taylor coefficients. On |t|≤3/2 this gives |DF|≤d 3^d ε. Choose a circle about 1 of radius r in [1/4,1/2]. For |z_i|≤1/2, |1−z_i t|≥1/4 on all such circles. Otherwise the lower bound is |r−|1/z_i−1||/2. The uniform mean logarithm of this last bound is at least −1−log 16>−4 by the centered-singularity estimate of F25. Thus a circle exists with |D|≥exp(−4d). Integration of −t^(d−1)F(t) counts at least one pole with multiplicities, since each nonzero z_i gives residue one at its reciprocal after this weighting. Therefore 1≤(1/2)(3/2)^(d−1)d 3^d exp(4d) ε. This implies the stated bound. The argument is a direct form of a Turán power-sum estimate.

## F29 | Height-local finite exclusion with logarithmically many Taylor orders

Translate the expansion center and change to an affine variable. This removes the height-squared factor in (24.2) when data near the requested height are available. For real τ set

    s=2+iτ−(3/2)z,   G_τ(z)=(s−1)ζ(s),
    b_j(τ)=[z^j] (−zG_τ'/G_τ)=Σ_ρ ((3/2)/(2+iτ−ρ))^j, j≥2.

Here F20's genus-one argument kills all regularization terms above degree one. Let T≥0, |τ|≤T, d=ceil(80 log(T+5)), m≥100 an integer, and let

    B=max(1, max_{d≤k<2d}|b_{mk}(τ)|),
    L_τ=max(1,max_ρ (3/2)/|2+iτ−ρ|).

Then

    (log B−log(4(T+4)²))/(2md) ≤ log L_τ ≤ (log B+9d)/(md).   (29.1)

To see this, write λ=(3/2)/(2+iτ−ρ). We have Σ |λ|²≤4(T+4)². Indeed |2+iτ−ρ|≥1, |ρ|≤(T+3)|2+iτ−ρ| and Σ |ρ|^(−2)<1 by reflection and the real-part sum used in F24, including Σ(2j)^(−2) for the trivial part. This proves the lower inequality in (29.1). If L_τ>1, keep the nodes within distance 7/4 of 2+iτ. There are at most d of them by the local Jensen argument of F24 with M=24(T+5)², since 15 log(2M)≤80 log(T+5). Divide their λ by a selected λ of largest modulus and raise to power m. F28 supplies some k in the indicated range with normalized sum of magnitude ≥exp(−8d). The remaining normalized terms cost ≤4(T+4)² (6/7)^(md−2)<exp(−9d). Thus B≥L_τ^(md) exp(−9d). This gives (29.1).

For any zero β+iγ with |τ−γ|≤η and U=(log B+9d)/(md), the distance formula now yields

    β−1/2 ≤ 3U + (2/3)η².                                    (29.2)

Indeed 3(β−1/2)−(β−1/2)²≤(9/4)(1−exp(−2U))+η², and β≤1. A mesh of spacing at most 1/√m therefore costs O(1/m) in the exclusion. Under RH every site has B≤4(T+4)² including at finite orders.

For an integer-only choice of parameters d may be increased to 80 times the bit length of ceil(T+5), and one may use spacing 1/ceil√m. If T→∞ and m→∞, with any relative rates, take the maximum of (1+|b_{mk}(τ)|)^(1/(mk)) over all sites and these orders. Its limit is (3/2)/(2−Θ). The upper bound uses the squared sum and the lower uses F28 near any selected ordinate. Thus the construction reads the ordinary horizontal extremum, while F10 reads the nearest mapped disk singularity. No finite attainment of Θ is needed.

## F30 | A single Taylor order on a short height grid

A refinement of F29 permits either sign of a single real component, and a fixed arithmetic grid. This uses more height points than F29. Write d=ceil(160 log(T+5)), N≥d and U any integer between d(1+log(N/d)) and 4d(1+log(N/d)). Assume N≥10^10 U in F30–31. The large constant simplifies uniform tail bounds. For |τ|≤T and L_τ≥1 attained by a node, put

    f(v)=Re((−i)^N b_N(τ+v)).

There is an integer j with |j|≤16U such that

    |f(j/(16N))| ≥ L_τ^N exp(−70U).

In particular when N is a multiple of four this uses only real parts of the ordinary affine reading.

### A consecutive-order estimate

For q≤d unit-disk nodes z_i including 1, repeat F28 with powers N through N+d−1. Use F(t)=Σ z_i^N/(1−z_i t) and integrate −t^(N−1)F on a circle centered at 1 with radius between d/(4N) and d/(2N). Now |t|^(N−1)≤exp(d/2) and the mean logarithmic bound for each factor is ≥−4−log(N/d). The first d coefficients still control DF by d 3^d times their maximum. Thus some consecutive power sum has magnitude ≥exp(−8U).

Apply this to the doubled nodes w=−iλ and their conjugates, λ=(3/2)/(2+iτ−ρ), within the same distance cutoff 7/4 as in F29. Divide by one w of maximum modulus before applying the estimate. The list has size ≤d. The omitted terms at any power ≥N, divided by the corresponding power of L_τ, have total modulus ≤8(T+4)²(6/7)^(N−2)≤exp(−9U). The real analytic continuation of f is formed by averaging the holomorphic function and its conjugate-reflected version. Thus in F(z)=f(Uz/N)/L_τ^N the coefficient of degree j is

    (2U/(3N))^j binom(N+j−1,j) Σ w^(N+j)/(2L_τ^N),

with both sets of nodes included. At the selected j<d the prefactor before the sum excluding 1/(2L_τ^N) is at least (2/3)^d. Consequently some coefficient is ≥exp(−10U) in magnitude. On |z|≤8 the function is bounded by exp(10U), since each term changes by at most (1−8U/N)^(−N), and the F29 squared-sum bound controls the normalized series.

### Interpolate the short real grid

Use nodes j/(16U) for −16U≤j≤16U. The degree 32U interpolant differs from F on |z|≤1 by at most (8/7)exp(10U)(2/7)^(32U+1), by the contour interpolation remainder on |z|=8. Its supremum on the unit disk is at most (2e)^(32U) times the maximum node value, by summing the Lagrange basis bounds 2^(32U)(16U)^(32U)/(l!(32U−l)!). Cauchy's estimate and the large coefficient force the claimed reading.

## F31 | Positive translations recover both directions

Keep the F30 assumptions. For either choice of sign there is an integer j with |j|≤1100000U such that

    ±f(j/(16N)) ≥ L_τ^N exp(−72U).

Let v be the displacement of the large reading in F30. Take m=16384U independent increments equal to ±4/N each with probability 1/128 and zero with probability 63/64. Write Y for their sum. The distribution is symmetric unimodal by repeated convolution (a symmetric unimodal mass is a mixture of centered uniform integer intervals after scaling). Thus Pr(Y=0)≥1/(2m+1). The shifts are all on the indicated grid.

We show |E f(v+Y)|≤L_τ^N exp(−100U). For |λ|<0.99, the absolute change factor is ≤(1−(4m+U)/N)^(−N) since |1/(2+iτ−ρ)|≤1. These terms together after normalization cost at most 4(T+4)²·0.99^(N−2) exp(2(4m+U)), below exp(−110U). For the other terms set κ=1/(2+iτ−ρ). Then

    (0.99/1.5)² ≤ Re κ ≤1,   |Im κ|≤1/2.

The lower bound uses 2−Re ρ≥1. With X a gamma variable of shape N and rate 1, the mean relative to the unshifted term is exactly

    E_X exp(−iκ v X) (1−1/64+cos(4κX/N)/64)^m.

This follows by integrating the elementary gamma density, valid because the real part of the shifted rate is positive. For 0.95≤X/N≤1.05 the cosine has nonpositive real part (the real angle is between π/2 and 3π/2) and modulus ≤cosh(2.1)<4.2. The parenthesis therefore has modulus ≤exp(−1/128) by squaring. Including the initial translation costs at most exp(U). On the remaining event bound the entire integrand by exp((2m+U)X/N). Its expectation restricted there is ≤exp(−0.0004N). For example Cauchy–Schwarz gives the square root of (1−2(2m+U)/N)^(−N) times the square root of the exceptional probability. The gamma Chernoff bound for that probability is ≤2exp(−0.001N), by optimizing its elementary moment generating function. The squared-sum bound of F29 now gives the stated mean estimate. Therefore the opposite direction to the central reading must contribute at least half the central mass times its magnitude. This is ≥L_τ^N exp(−72U), and the grid range covers v and every shift.

The translations are used in the argument only. No random sampling is needed to evaluate the finite grid.

## F32 | Either sign at fixed height, no logarithm of the order in the loss

Let T≥0, d=160 bitlength(ceil(T+5)), m≥256 an integer and |τ|≤T. At j≥2 write

    y_j(τ)=(−1)^j Re b_j(τ).
    I={mk+l : d≤k<2d, |l|≤32d}.

For either sign let P=max(1,max_{j∈I} ±y_j). Then

    log L_τ ≤ (log P+11d)/((m−32)d).                           (32.1)

Under RH each |y_j|≤2d, at every height and order indicated. To see this, the near terms are ≤d/2 in number by F29 and each has modulus ≤1. The remaining terms cost at most 4(T+4)²(6/7)^(j−2)<1. This is stronger than the general squared-sum bound.

For L_τ>1 use the F29 argument with the near list doubled by adding every conjugate before taking the stride. F28 tolerates repeated powers even when two modes coincide. At some J=mk, |y_J|/L_τ^J≥exp(−10d), accounting for division by two and the discarded tail. Now the binomial mean of y_j/L_τ^j on J−32d,…,J+32d has absolute value ≤4(T+4)² 2^(−32d). Indeed all λ have positive real part, so |(1−λ/L_τ)/2|≤1/√2. The central weight is at least 1/(64d+1). Thus both signs in the block occur with normalized magnitudes ≥exp(−11d), which gives (32.1).

In particular, sample the τ grid of spacing 1/ceil√m in [−T,T], including endpoints. Suppose every tested reading for just one chosen sign is ≤10d. Substituting P≤10d in (32.1) and using (29.2) excludes every zero at height ≤T with

    β−1/2 > 3(11+log(10d)/d)/(m−32) + 2/(3m).

Thus these one-sided comparisons at a fixed sign hold for all integer T≥1,m≥256 iff they hold on some sequence with both parameters diverging iff RH. The order set uses at most d(64d+1) terms per height. Its normalized maximum max_{τ,j}(1+(±y_j)_+)^(1/j) tends to (3/2)/(2−Θ). The upper bound uses F29 and the lower uses the normalized reading in the proof of (32.1) at a site approaching any fixed ordinate.

## F33 | Remove order alternation by modest height shifts

For m≥10^9 use j=mk alone for d≤k<2d and shifts τ+4l/j with integer |l|≤4096d. Either sign of Re b_j at some shifted site has magnitude ≥L_τ^j exp(−12d) whenever L_τ>1. Use the large real part at J from F32, then F31 with v=0 and 4096d increments of size 4/J. The mean in absolute value after normalization is ≤exp(−25d), by the same cosine bound exp(−32d), gamma exceptional tail and 4(T+4)² squared-sum bound. The central mass ≥1/(8192d+1) gives the result. All shifted heights lie within T+1, so the critical near and tail bounds of F32 hold with the same d by the slack in 160 bitlength(ceil(T+5)). The shifted formula tests the same real direction at every order.

## F34 | Prime version of the translated tests

In F30–33 replace b_j(τ) at j≥100 by

    p_j(τ) = ((3/2)/(1+iτ))^j
             − (3/2)^j/(j−1)! Σ_{p≤9^j prime} (log p)^j p^(−2−iτ).

The uniform absolute error is below 500. Thus in F32–33 the all-index 10d threshold still works on the given ranges, with room for an additional absolute error of 1. In a finite converse using observed prime readings replace P by P+501 in (32.1). Exponential lower readings in F30–31 transfer with this additive allowance.

Indeed expansion of (s−1)ζ(s) gives exactly the displayed first term minus the full Λ sum with (log n)^(j−1). The higher-power contribution in absolute value is bounded directly as follows. Use θ(x)=Σ_{p≤x} log p≤4x by summing the dyadic central binomial bound θ(2n)−θ(n)≤2n log 2 up to the next power of two. For a≥2 let f(t)=(a log t)^(j−1)t^(−ba), b=2 for a=2, b=15/8 otherwise. In the latter case take out the factor 2^(−a/8) from p^(−2a). At the maximum t₀ of f, integrating up to t₀(1+1/a) gives t₀ f(t₀)≤a exp(2) ∫₁^∞ f. Partial summation and discarding the increasing part give

    Σ_p log p f(p) ≤4(t₀ f(t₀)+∫ f) ≤36a ∫ f,
    ∫ f=(j−1)!/(a(b−1/a)^j).

Since b−1/a≥3/2, the resulting total is ≤36(1+Σ_{a≥3}2^(−a/8))<410. Finally the omitted prime tail is bounded by the decreasing integral of (log t)^j/t² above 9^j. With y=log t and c=log 9, on y≥cj multiply by exp((1−1/c)(y−cj))≥1. After normalization the bound becomes

    j c ((3/2)c exp(1−c))^j.

Here log((3/2)c)+1−c <−0.004, which alone is not used to charge a factor j. A sharper direct bound follows from the endpoint logarithmic derivative j/y−1≤1/c−1. It gives

    ((3/2)^j/(j−1)!) (cj)^j exp(−cj)/(1−1/c)
      ≤ √(j/(2π)) exp(−0.004j)/(1−1/c)

by the elementary Stirling lower bound for j!. This is below 10 for j≥100. Hence the stated uniform error. The cutoff 9^j is the first integral base above the large solution to log((3/2)c)+1−c=0 after exponentiating c.

## F35 | Integer assembly at translated heights

Use affine.py with the unchanged samcalc_v3_0.py for exact ternary intervals. The menu has no translated eta-series coefficient operation. Take rational τ and let N be the maximum desired order, T=1+floor|τ|, p=4N+4T+128, B=2^p. Use W_j of F11 for 1≤j≤p. On the B grid take real log j and both components of exp(−iτ log j) to errors ≤2/B each. The script asserts this containment from the interval endpoints with working trit count floor(2p/3)+32. For an arbitrary input one may refine the intervals until this holds. Form the coefficients of

    V_j=exp(−iτ log j) exp((3/2)z log j),
    P=(1+iτ−(3/2)z) Σ (W_j/B) V_j/j²,
    Q=2−V_2.

The constant multiplier in P/Q does not affect its log derivative. Generate V_j by v_h=(3 log j/(2h))v_{h−1}, using the rounded log. Round components down to the grid after each step and weighted summand, then after each scalar multiplication in forming P. Formal log division as in F14 uses one complex quotient per coefficient, rounded down in each component. Its difference for P and Q is the assembled b_j.

### Error of the displayed coefficients

For N≥4 the absolute error is below 10^(−22). Here are bounds with slack. On |z|≤1/4, Re s≥13/8 and |Im s|≤T+1. The Euler tail in F5 is ≤2^(−p) exp(π(T+1)/2). Indeed for σ≥1 the product formula for Γ gives

    log(Γ(σ)/|Γ(σ+it)|)=½ Σ_{l≥0} log(1+t²/(σ+l)²) ≤ π|t|/2

by integral comparison. The individual coefficient rounding errors in V_j have generating function on the disk bounded by 10p²/B. For example an error at h propagates to order h+l with factor bounded by (1.5(log p+2/B))^l/l!, so the sum after radius weighting costs at most twice p^(3/8) per error before the factor 4^(−h). The same bound covers perturbation of the exponential by the initial log and phase errors. Extend the recurrence without rounding past N for this estimate. Using |W_j|/B≤1 and summing the additional rounded terms gives total analytic operand error at most 100p^4 exp(π(T+1)/2)/B for each operand. The exact limits (s−1)η(s) and 2(1−2^(1−s)) have modulus ≥1/16 by absolute convergence of 1/ζ, Re s≥13/8 and |s−1|≥5/8. As in F14 the formal division residual is bounded coefficientwise by 2|F(0)|/B for each operand F, with |F(0)|≤4(T+2). Set its higher coefficients to zero before dividing by F. Cauchy applied to this residual and the analytic log errors gives a total per coefficient ≤10^5 p^5 4^N exp(π(T+1)/2)/B, below 10^(−22) for N≥4,T≥1. For the last inequality use exp(π/2)<5 and check N=4,T=1, after which the bound decreases in both variables. The F29–33 comparisons tolerate an additive unit for this implementation, or use one plus the observed maximum in the finite converses.

Run python3 affine.py N 0 14 14.134725 21 22 at N=64 and 128. In affine64.log and affine128.log the last four entries are scaled by 10^20. The first two are downward-rounded real and imaginary parts of b_j. The final two give the finite estimate 2+iτ−(3/2)b_{j−1}/b_j with component rounding in the ratio. All 25 common rows agree in these fields. No precision claim for a ratio is inferred from coefficient accuracy alone. For example at τ=0 the printed b_128 vanishes at this display precision, while the internal ratio suggests a node at −2.

## F36 | Direct local enclosures from the affine readings

At j=128, τ=14 and τ=21, the respective ordinate estimates are

    t₁=14.13472514173469379047,    t₂=21.02203963877155499264.

Each disk of radius 10^(−15) centered at 1/2+i t_j contains exactly one zero, simple and on the critical line. These enclosures use independent evaluations at the estimated centers. The chosen seed heights 14 and 21 only locate the expansion centers. The additional seed 14.134725 was a near-center comparison.

Run python3 local.py with affine128.log. At each center it evaluates 384 Euler rows of η, using the exact W_j and 256-trit enclosures of 1/√j (integer square root), log j and sine and cosine. The derivative multiplies each summand by −log j. In local.log the four rows after each rational ordinate are real and imaginary components of the value then derivative, enclosed in units 10^(−30). Each value component has modulus <10^(−18) and each real derivative exceeds one. For the tail on the disk of radius 1/4 around either center, the gamma ratio bound of F35 applied at s+1 costs an extra |s|/Re s<100 by recurrence. Thus the omitted value is bounded by 100 exp(23π/2)2^(−384) and the derivative at center by four times this. Both are below 10^(−90).

On the same disk |η(s)|≤|s|/Re s<100 by integrating s x^(−s−1) over the disjoint intervals [2j−1,2j]. Cauchy bounds the Taylor terms of order ≥2 on radius r=10^(−15) by 100(4r)²/(1−4r). The linear term dominates the constant and this remainder together. Rouché gives one zero with multiplicity. The factor 1−2^(1−s) has none on this disk, and reflection in the line fixes the unique zeta zero.

## F37 | Two moments exclude every additional nontrivial zero through height 22

This check also identifies which pair is used in F21, independently of the critical branch. From F22 every positive ordinate exceeds 6. Indeed for β≥1/2 and γ≤6 the conjugate pair contributes at least 1/(36+1/4)>0.025 to Σ Re(1/ρ). Use b_k(0), k=4,8. Remove the first 500 trivial terms exactly and the F36 pairs by substitution at their centers with 10^(−12) allowance per pair. This allowance dominates the variation of 2Re((3/2)/(3/2−it))^k over the indicated enclosures by differentiation. The remaining trivial terms are positive. A conjugate pair at a≤γ≤b contributes at least

    2 (9/(4(b²+4)))^(k/2) (1−2k²/a²)

when the bracket is positive, by cos u≥1−u²/2 and arctan((2−β)/γ)≤2/a. For k=4 both remaining height bands and everything higher give positive contributions. Once these bands are excluded, k=8 is positive on the remaining range. In local.py the coefficient upper input is the displayed scaled floor plus 2 units to include assembly error. The residual upper bound is rounded upward to 14 decimal places.

| k | band | single pair lower | residual upper | native key |
|---|---|---|---|---|
|4|6–9|9/57800|865637947/12500000000000|FOUR_BAND_6|
|4|9–16|49/540800|865637947/12500000000000|FOUR_BAND_9|
|8|16–22|6561/14518416572416|10523/25000000000000|FOUR_BAND_16|

All three Duck GEN5_SIGNED_LOG_COMBINE comparisons COMPLETED with EXACT_SIGNED_LOG sign +1 for lower minus upper. No control_outcome was declared or returned. Full records are in evidence/. Thus an extra pair in any band would individually exceed the entire residual. This finite coverage is obtained from the same coefficient construction and the two local evaluations. It supplies a short check of the method and its normalization.

## F38 | A positive local completeness check from four affine coefficients

For a=3/2 and real t put

    K(z)=(1−z²/a²)^(−4),   R(t)=Σ_{nontrivial ρ} Re K(ρ−1/2−it).

Every summand is positive without assuming RH. For z=x+iy with |x|≤1/2 the absolute argument of 1−z²/a² is bounded by arcsin(|x|/a) by maximizing 2|xy|/(a²−x²+y²) over y. Thus the real projection factor after raising to −4 is ≥cos(4 arcsin(1/3))=17/81. If |y|≤1/2, then |1−z²/a²|≤10/9: squaring shows the maximum over x²∈[0,1/4] is at zero since the derivative has sign x²+y²−a². Hence each such zero contributes at least

    (17/81)(9/10)^4=1377/10000.

A list of enclosed zeros is complete through height T if at the integer mesh 0,…,T the residual after subtracting their certified contributions stays strictly below this threshold. Conjugation covers negative heights. Unlike a sign scan this also counts multiplicities and catches unlisted off-line pairs.

### Readout formula

For s=2+it let

    C₁=Re b₁(t)+(a/2) Re(ψ(1+s/2)−log π),
    C_j=Re b_j(t)−Σ_{l≥1} Re(a/(s+2l))^j,  2≤j≤4.

Here ψ is the logarithmic derivative of Γ. Then

    R(t)=2(5 C₁/32 + 5 C₂/32 + C₃/8 + C₄/16).

Indeed the partial fractions of (1−u²)^(−4) have the same coefficient at (1−u)^(−j) and (1+u)^(−j), namely binom(7−j,3)/2^(8−j). Reflection ρ→1−conj ρ makes the two real sums equal. For j≥2 use F29 with the trivial zeros removed. For j=1, Re ξ'/ξ(s)=Σ Re(1/(s−ρ)) by the genus-one log derivative and reflection about 1/2. The real constant vanishes by antisymmetry at the center, which is not a zero. Now ξ(s)=g(s) Γ(1+s/2) π^(−s/2), giving C₁. All the real sums converge absolutely.

## F39 | Integer-center discovery and direct enclosures through height 104

The scan in scan.py uses only consecutive integer centers, with no table of ordinates. Reproduce using python3 scan.py 0 68 and python3 scan.py 68 105, directing stdout to scan0.log and scan1.log. At each t it computes F35 through order 32 and retains the first four complex coefficients and the ratio estimate 2+it−(3/2)b₃₁/b₃₂. The latter components have scale 10^18. A candidate is retained if its estimated real part differs from 1/2 by at most 0.1 and its estimated ordinate differs from t by at most 0.6. Nearby duplicates within 1/4 of the last accepted ordinate in each file are skipped. These choices affect discovery only. Completeness is checked separately in F40.

Run python3 locate.py scan0.log scan1.log > locate.log. Starting at each candidate, iterate the imaginary coordinate by subtracting Im(η/η') on the line, using lower endpoints in the step and a 10^(−24) grid. The step is only a predictor. For inclusion the script evaluates 384 Euler rows at 112 trits and checks the value and derivative intervals anew. The five columns are integer seed, refined center in 10^(−24) units, update count, upper absolute component in 10^(−30) units, and lower largest absolute derivative component in 10^(−6) units. There were 31 distinct positive centers with separation above 1. The maximum displayed upper component is 389372049574 and the minimum displayed derivative lower is 1561873 in their respective units.

The F36 tail calculation now uses |s|/Re s<500 and |Im s|<107, giving a value tail ≤500 exp(107π/2)2^(−384) and at most four times that for the derivative. Both are below 10^(−38). The Cauchy bound on the larger disk now uses 500 in place of 100. Thus all 31 radius 10^(−15) disks each contain a unique simple critical-line zero. For convenient reproduction their positive centers are given below in units of 10^(−24).

    14134725141734693790457252
    21022039638771554992628480
    25010857580145688763213791
    30424876125859513210311806
    32935061587739189690707748
    37586178158825671257217764
    40918719012147495187398127
    43327073280914999519496123
    48005150881167159727942473
    49773832477672302181916785
    52970321477714460644147295
    56446247697063394804368362
    59347044002602353079653649
    60831778524609809844259904
    65112544048081606660875055
    67079810529494173714478829
    69546401711173979252926858
    72067157674481907582522108
    75704690699083933168326917
    77144840068874805372682665
    79337375020249367922763593
    82910380854086030183164838
    84735492980517050105735312
    87425274613125229406531662
    88809111207634465423682553
    92491899270558484296261483
    94651344040519886966597926
    95870634228245309758865890
    98831194218193692233324421
    101317851005731391228785448
    103725538040478339416374832

## F40 | Completeness margins and deletion checks

Run python3 coverage.py and python3 coverage104.py. Their outputs coverage.log and coverage104.log use units 10^(−20). For each b_j component use the printed floor plus two units as upper input by F35. In C₁ shift ψ by 256 via its recurrence, then use Re ψ(w)≤log|w|+1/Re w. This follows from comparing Σ_{l=0}^{n−1}1/(w+l) with the integral from 0 to n using the integral of the absolute derivative, bounded by 1/Re w. Evaluate the real log and π by samcalc_v3_0 at 64 trits. In C₂ through C₄ remove the first 256 trivial terms with upward rounding and add (3/4)^j 256^(1−j)/(j−1) for the omitted absolute tail. Subtract each listed critical contribution at both signs of the ordinate with upward rounding of the resulting negative term, then add 6·10^(−15) per term for interval variation. Indeed the derivative in y of (1+y²/a²)^(−4) has absolute value ≤8/a<6.

| Centers tested | Largest residual upper bound | Location | Native comparison |
|---|---|---|---|
|0 to 100|0.00273383058330374498|0|FOUR_COVER_100|
|0 to 104|0.07587611711029135378|104|FOUR_COVER_104|

Both GEN5_SIGNED_LOG_COMBINE tasks COMPLETED with EXACT_SIGNED_LOG sign +1 for 1377/10000 minus the indicated maximum. Full returns in evidence/. Both are ordinary tasks without control_outcome.

Consequently all nontrivial zeros with |Im ρ|≤104 are the indicated pairs through that height. The result is finite. It checks discovery, counting, exact scale and sign together using four low affine coefficients for the count and two higher ones for the predictors.

For a deletion diagnostic run python3 deletions.py. Removing any one of the 31 pairs leaves at least its positive component at the nearest integer center. Even the smallest such lower bound in deletions.log is 0.66460314831708887598 at t=92. Each omission therefore crosses the threshold, using positivity of all the other missing contributions. No engine failure is expected in this comparison.

## F41 | Transfer to the reversible trit history with a bounded absolute cost

Return to reading 04 pp. 25–27, especially (9) and (14). For a complete pairing of the primes ≥5 use F_P(s)=Σ f_P(n)n^(−s)=∏(1−p^(−s)−q^(−s)). Define c_P(n) by −log F_P=Σ c_P(n)n^(−s) on Re s>1. Explicitly at n=p^a q^(r−a) for a single pair and r≥1 it is binom(r,a)/r. All other coefficients vanish. Equivalently from the signed history alone, with c_P(1)=0,

    c_P(n) log n=−f_P(n)log n−Σ_{d|n, d<n} c_P(d)log d · f_P(n/d).

This is multiplication by F_P after differentiation. It also applies to the formal Dirichlet series on a finite prefix. The oriented choice within a pair disappears on squaring as in (9).

Use t=log n and the normalized gamma density

    G_j(t)=(3/2)^j t^(j−1) exp(−3t/2)/(j−1)!,
    A_j(P,τ)=((3/2)/(1+iτ))^j
      −Σ_{2≤n≤9^j} c_P(n) (log n)/√n · G_j(log n) exp(−iτ log n).

For every j≥100 and real τ,

    |A_j(P,τ)−b_j(τ)| <1500.                                  (41.1)

The same estimate holds when the cutoff is 9^(j+1). All constants are independent of the pairing, even if it changes at each reading.

To see this compare with F34. Missing first powers of 2 and 3 cost <3 since G_j≤3/2 by the exponential series. For r=2 and integer v≥0, terms with v≤log n<v+1 involve at most π(exp((v+1)/2)) pairs by using the smaller prime. Each pair has total coefficients 2 at this length. By θ(x)≤4x and splitting at √x, π(x)≤9x/log x. Thus the mass c_P(n)(log n)/√n in a unit interval is ≤36 exp(1/2)<60. Summing the interval suprema of the density costs at most 1+2 sup G_j≤4 by unimodality. This gives 240.

For r≥3, write p<q. The absolute mass at length r from the pair is

    ((log p)/√p+(log q)/√q) (1/√p+1/√q)^(r−1).

Summing over these lengths costs ≤120(log p)/p^(3/2), since (log q)/√q≤2(log p)/√p for p≥5 and 1−2/√5>1/10. Summing over p costs <480 by the integral from 4. Hence their reading is ≤720. Together with F34 the total is below 1500. The argument only charges nonnegative masses and permits restriction to the finite cutoff.

## F42 | Pure trit-history observation with the large pole removed

A direct paired test needs no external exponential comparator. For τ≥5 and integer j define

    D_j(P,τ)=Σ_{2≤n≤9^(j+1)} c_P(n)(log n)/√n · G_j(log n)
             · [−(log n)/j cos(τ log n)
                + ((log n)/j−1) sin(τ log n)/τ].

It is evaluated with one cutoff. The square roots cancel against the density to give n^(−2). This is the real part of applying

    q_τ(E)=i(1−(1+iτ)E/(3/2))/τ

to A_j with that common cutoff. The pole cancels exactly. The coefficient absolute sum of q_τ is less than 1, so by F41 the difference from Re q_τ(E)b_j is below 1500.

For integer T≥6 and m≥256 put d=160 bitlength(T+5), I as in F32. At every grid point τ from 5 to T spaced by 1/ceil√m choose any pairing for each order. Choose either sign once. Then the following three statements are equivalent.

* Ordinary RH.
* Every reading at these parameters satisfies ±(−1)^j D_j(P,τ)≤10d for all T,m and every pairing.
* Along some unbounded selection with T,m both tending to infinity every reading satisfies that inequality, allowing favorable choices of pairings separately at each site.

Moreover, the maximum of (1+(±(−1)^j D_j)_+)^(1/j) tends to (3/2)/(2−Θ) uniformly in those pairings. The proof is quantitative.

### Why removing the pole preserves detection

At each near node λ=(3/2)/(u+iv), u=2−β and v=τ−γ, |u+iv|≤7/4. Thus

    Re q_τ(λ)=(u−v/τ)/(u²+v²) ≥ (1−7/20)/(7/4)² >1/5.

All node weights have modulus ≤2 since |λ|≤3/2. In F28 replace each summand z_i^d/(1−z_i t) by its product with the corresponding complex weight. The contour integral is now a sum of enclosed weights with multiplicities, real part ≥1/5. Consequently the power-sum lower bound holds with exp(−9d) instead of exp(−8d). This argument tolerates equal nodes after the stride. Doubling the list uses conjugated weights for conjugated nodes, retaining the positive real part. Thus F32 gives at some stride a normalized real magnitude ≥exp(−11d), and the same centered binomial mean gives each sign with magnitude ≥exp(−12d) at some j∈I. Under RH the near terms contribute ≤d and the remainder <1. With 1500 added this is <10d on the specified range.

If every observation for the chosen sign is ≤10d then

    log L_τ ≤ (12d+log(10d+1500))/((m−32)d)

whenever L_τ>1. Apply (29.2) to the nearest grid point, using F22 to exclude heights below 5. This gives the converse as m,T diverge. For the limit use the upper bound from F29 with the extra factor 2 on the squared-sum estimate, and the detected lower reading near each fixed off-line zero. At Θ=1/2 the positive clipping gives the matching lower bound 1.

The source in this formulation is the completed paired arithmetic rather than an analytic zero table. For each term n≤9^(j+1) its coefficient uses only the reversible history through that cutoff. The remaining arithmetic problem is to bound these oscillatory readings simultaneously along an unbounded selection.

## F43 | Direct linear observation of the actual signed history

Reading 04 eq. (9) supplies f_P, with sign given by the phase square. For s(z) of F10 the disk series of F_P(s(z)) is particularly useful. The Euler relation is

    F_P(s)=J_P(s)/ζ(s),
    J_P(s)=(1−2^(−s))^(−1)(1−3^(−s))^(−1)
         ·∏_{(p,q)} (1−1/((p^s−1)(q^s−1))).

For Re s≥1/2+δ the absolute log of every paired correction is bounded by C(pq)^(−1/2−δ), since 1/((√5−1)(√7−1))<1. Summing by the arithmetic-geometric inequality and Σ_p p^(−1−2δ)≤log ζ(1+2δ) gives upper and lower bounds for |J_P| by fixed powers of 1+1/δ uniformly in the pairing. On compact subsets of the open half plane the derivatives to each fixed order are bounded as well. Thus the poles of F_P there are precisely the zeros of ζ, with the same multiplicities.

For n sufficiently large let

    m=floor(n/bitlength(n)), h=floor√m, k=floor√h, N=n+2m+h+k,
    H(t)=((1−t²)/4)^m ((1+t)/2)^h ((1+it)/2)^k.

Write H(E)[z^n] for the coefficient combination advancing n while freezing H. Define

    V_n=H(E)[z^n] F_P(s(z)).

Under RH it tends uniformly to zero. Otherwise (1+|V_n|)^(1/n)→L>1 uniformly, including when a new pairing is chosen at each n.

### Uniform upper and lower alternatives

On |z|=1−1/N we have Re s−1/2≥3/(4N), |s|≤3N. On RH, |1/ζ(s)|≤exp(O(log² N)) there. For instance apply F24's local Blaschke and Harnack argument, now using the real-part separation ≥3/(4N) from every zero. This is enough since |H(1/z)|≤2^(−m)|z|^(−N+n) and m/log² N→∞. Hence the critical bound is 2^(−m) exp(O(log² N)).

Off line retain the same nearest finite list as F15. At α=1/λ of order M the term with highest pole order has coefficient c_P(1−λz)^(−M), with |c_P| bounded above and below by positive constants from the J_P estimate. The lower principal parts are uniformly bounded. On a fixed circle beyond the nearest list and before the next pole the analytic remainder has uniformly bounded supremum. Filtering the highest coefficient gives

    c_P λ^n H(λ) n^(M−1)/(M−1)! · (1+O(m/n+1/n)).

Indeed binom(n+j+M−1,M−1) is a fixed polynomial in n+j. Each power j^l in the filter sum gives (t∂_t)^l H at λ, bounded by O_l((1+m)^l |H(λ)|) since none of its three base factors vanishes there. Lower principal parts lose a power of n. In comparing distinct nodes, the successive lengths m,h,k all dominate log n and satisfy k=o(h), h=o(m), m=o(n). Thus unequal multiplicities cannot defeat the lexicographic comparisons of F15. The single winner gives the claimed uniform limit.

As a result, a single linear complex sum on the unmodified signed history suffices. Truncate F_P to j≤32^N before coefficient extraction: on |z|=1/8 the absolute tail is ≤(3/2)(32^N)^(−2/3), which remains o(1) after multiplying by 8^N. No inverse Dirichlet recurrence is needed for this observation.

## F44 | One complex sum on the one-bit stream

Use reading 04 p.31 §11, including its upward tie. Let s₀=0 and d_r=s_r−s_{r−1}=+1 if M_P(r²)≥3r s_{r−1}, else −1. The ordinary M stream is also allowed. Define

    W(s)=Σ_{r≥1} d_r r^(1−2s),   Re s>1.

For real x≥1, s_floor(x)=M_P(x²)/(3x)+O(1) by §11 and |s_floor(x)|≤x. Consequently

    W(s)=(2s−1)∫₁^∞ s_floor(x) x^(−2s) dx
        =(2s−1)/(6s) · F_P(s) + E_P(s),

where E_P is analytic for Re s>1/2 and |E_P|≤C|2s−1|/(2Re s−1). Use F_P=1/ζ for ordinary M. The factor (2s−1)/(6s) is nonzero throughout this half plane. Hence the F43 derivation applies unchanged. On |z|=1/8 the absolute bit tail beyond 5^N is at most (3/4)5^(−4N/3); multiplying by 8^N still gives o(1).

Here is the resulting finite sum, with no height scan and no nested quantifiers. Put

    P_j(y)=Σ_{l=1}^j binom(j−1,l−1)(−y)^l/l!,    j≥1,
    w_{n,r}=r^(−3) H(E) P_n(6 log r),   1≤r≤5^N,
    Y_n=Σ_{r≤5^N} d_r w_{n,r}.

The formula is the expansion of r^(1−2s(z)). Under RH |Y_n|→0 and off line |Y_n|=L^(n+o(n)). This is uniform in every allowed sequence of pairings, with one pairing used for each entire input stream. In particular |Y_n|<1 at arbitrarily large n is equivalent to RH. The cumulative excursion of the walk is not used in the observation.

## F45 | Integer weights and stability under bit errors

In F44 replace log r by the dyadic approximation of F19 (r≤5^N). For |z|=1/8 the difference in r^(−3) exp(−6z log r/(1−z)) is bounded by C·2^(−8N) r^(−3+6/7). Summation and coefficient extraction cost O(2^(−5N)). Now form the Gaussian integer g_{n,r} by rounding each component of 2^(4N) times the resulting rational weight down. This adds at most √2 (5/16)^N to the normalized total error. Thus the single integer comparison is

    |Σ_{r≤5^N} d_r g_{n,r}|² < 2^(8N).                         (45.1)

Moreover |w_{n,r}|≤2^(−m) for every r. Indeed on |z|=r₀<1 the input r^(1−2s(z)) has modulus at most one, so Cauchy after filtering gives ≤r₀^(−N)2^(−m); take r₀ up to one. Changing any ≤2^(m−3) input signs changes the exact normalized sum by ≤1/4. The integer approximation error holds for every sign pattern. Thus even with adversarial flips chosen afresh at each index, RH gives eventual passage of (45.1) and the other branch gives eventual failure. The bit error here concerns the recorded increments after generation, not feedback into future decisions.

The allowed bit errors can follow any prescribed count e_n with log(1+e_n)=o(n) by choosing m=o(n) with m≥log₂(1+e_n)+3 and m≥√n, retaining h,k as above. This flexibility changes the known weights, and retains one sum and one cutoff per index.

## F46 | Prefix error and block permutations

F45 permits much more than isolated bit flips. If two input streams differ by increments δ_r with every prefix sum bounded in modulus by D, then

    |Σ_{r≤5^N} δ_r w_{n,r}| ≤ C D N² 2^(−m).

Indeed differentiate the input r^(1−2s(z)) with respect to log r. On |z|=1−1/N the derivative costs |1−2s|≤6N and the input is bounded by one. Cauchy as in F45 bounds the weight derivative by 24N 2^(−m). Integrate over log r up to N log 5, then sum by parts. Thus D≤2^(m/2) is admissible with vanishing error. This includes arbitrary permutations inside consecutive blocks of length ≤2^(m/2−1), even if a positive fraction of all bits change. It also allows retaining just the block sums, multiplying each by a weight at one block endpoint, by the same total variation bound. The endpoint replacement error is bounded by the block length times total variation. For integer component rounding the total absolute mass remains ≤5^N.

## F47 | A sharp moving disk for SAM bits, giving the horizontal exponent

The fixed disk gives the nearest mapped pole. Here the disk expands in the s variable so that its coefficient growth gives 2Θ−1 itself. Keep a single raw bit stream per cutoff, allowing a different pairing at every cutoff. Write

    n≥8, R=2^n, b=bitlength(n)+4, a=b²,
    l=floor(n log 2), N=(b−1)(b−2) l,
    s_a(z)=1/2+a(1+z)/(1−z),
    C_j=[z^j] Σ_{r≤R} d_r r^(1−2s_a(z)).

For either fixed sign,

    lim (1/n) log₂ max(1,max_{1≤j≤N} ±C_j) = 2Θ−1.            (47.1)

The additive four in b makes the finite examples convenient. Any fixed additive constant giving positive b eventually has the same limit. The bit source is exactly reading 04 §11, including the ordinary option. No spectral data are supplied as input.

### Uniform truncation and upper estimate

Work initially with the untruncated W of F44. On |z|=1−1/b, 2Re s_a−1≥2b²/(2b−1)≥b. The discarded coefficient error through N is at most

    (1−1/b)^(−N) R^(1−b)/(b−1) ≤ R^(−1)/(b−1)

by −log(1−1/b)≤1/(b−1). Put D=2Θ−1. On |z|=1−(D+ε)/a, Re s_a≥Θ+ε/2, |s_a|=O_ε(a²). Here W grows at most polynomially in a for fixed ε>0. Indeed J_P and the bit error satisfy F43–44. For 1/ζ use the F24 local disks with every pole separated in s by ε/2, so the product loss is at most a fixed power of 2+|s|. Thus

    |C_j|≤O_ε(a^C) exp((D+ε+O_ε(1/a))j/a)+O(R^(−1)).

Because N/a∼log R this gives the upper bound. On RH a stronger estimate is max |C_j|≤exp(O(log² n)) by using |z|=1−1/N, where Re s_a−1/2≥a/(2N), |s_a|≤2aN+1 and the same local estimate as in F43 applies. All bounds are uniform in the pairing.

### A lower bound from the analytic residual

Take a fixed zero ρ=β+iγ, β>1/2. Let α=(ρ−1/2−a)/(ρ−1/2+a), so

    −log|α|=(2β−1)/a+O_ρ(a^(−3)).

Put g(s)=(s−1)ζ(s) and let P be the Taylor polynomial of W(s_a(z)) through degree M=N−6n. In Re s>1/2,

    g W=(s−1)(2s−1) J_P(s)/(6s)+g E_P

is analytic, and its value at ρ is bounded below in modulus by a fixed positive constant independent of the pairing. Here the subscript P on J and E denotes the pairing, distinct from the Taylor polynomial. For ordinary bits take J=1. On |z|≤r=1−ε/a, 0<ε<2β−1, g and gW are bounded by a fixed power of a by the elementary integral formula and F43–44. Since g(W−P) vanishes through degree M, evaluation at α gives

    c_ρ ≤ C_ε a^C (M+2)(1+max_{j≤M}|[z^j]P|) (|α|/r)^(M+1).

Thus the absolute maximum has lower logarithmic rate ≥2β−1−ε. Send ε down to zero and β toward Θ. The upper estimate shows orders below 6n have only subpower size, so a large reading lies between 6n and N−6n for D>0.

### Both signs without a sign hypothesis

Set k=6n. At each center k≤j≤N−k the symmetric binomial mean

    4^(−k) Σ_{h=0}^{2k} binom(2k,h) C_{j−k+h}

is bounded by an absolute constant. Use the finite input and integrate the coefficient formula on the circle mapped to Re s=2, enclosing zero and tangent at z=1. On it write

    z=(−a+3/2+it)/(a+3/2+it),   B=(a−3/2)²+t².

Then |z|^(−j)≤exp(3aj/B), while |(1+z)²/(4z)|≤(t²+9/4)/B≤exp(−(a²−3a)/B). Since j≤an and k=6n, their product with the latter raised to k is ≤1. The input has absolute sum ≤ζ(3), the minimum |z| exceeds 1/2 and circle length is at most 2π. Tangency is handled by circles corresponding to Re s≥2 with an arbitrarily small arc around 1 cut off inside the disk on the Re s≥2 side. Equivalently approach by concentric smaller circles in this mapped disk and use dominated convergence for each fixed j,k. The input stays bounded there.

At the large absolute reading the central weight is at least 1/(2k+1). The opposite sign must therefore occur within k orders with at least the same exponential rate. This gives (47.1). It also shows that for D>0 either sign can be read in the last fixed positive fraction of the orders, since the upper estimate suppresses every earlier fixed fraction.

### Relation to the supplied energy target

By reading 04 equations (1), (17), (20), this gives the same logarithmic exponent as paired energy at R and the binary excursion through R. For (17) the conversion is −D/2=1/2−Θ. The observation uses one real direction of linear sums of bits. The independent arithmetic input would be subpower growth of that one direction on any unbounded selection.

## F48 | Integer moving-disk kernel with stable rounding

For F47 take B=2^(8n+64), and L_r an integer approximation to B log r with error ≤2, for instance from the interval log implementation below. One can also use F19 with its N replaced by n+8 for large n. In defining l use floor(n L₂/B) if desired. The difference of at most one has no effect on the limits. For each bit index r set x=4aL_r/B. Generate grid values v₀=1, v_{−1}=0 by

    j v_j=(2(j−1)−x)v_{j−1}−(j−2)v_{j−2}.

Round the product x v_{j−1} down to the B grid before subtracting, and round the result of division by j down again. Accumulate the integer weights floor(2^(3n) r^(−2a) v_j) against d_r. The observed quantities are the resulting sums divided by 2^(3n).

The recurrence comes from (1−z)²V'+x V=0 for V=exp(−xz/(1−z)). The residual polynomial after extension without further rounding has coefficient errors ≤(j+1)/B at degree j−1. On |z|≤1−1/N its magnitude is O(N²/B). Even if V is large, the normalized calculation is stable. In the variation-of-constants integral use the path w/(1−w)=t z/(1−z), 0≤t≤1. The disk maps to a disk, so the path stays inside it. Its length in the transformed coordinate is ≤N. Since Re(z/(1−z))≥−1/2, the normalized exponential transport has magnitude at most r^(−2a)exp(x/2)≤exp(4a/B) for x≥0. Take L₁=0. Thus the normalized error from the recurrence is O(N³/B) on the disk. Input log rounding costs O(aN/B) by differentiation. Cauchy and the final integer floors give total error O(2^n(N³+aN)/B+2^(−2n))=o(1) uniformly over all bit patterns.

For either fixed direction, eventual passage of the comparison against 2^floor√n for all pairings, or passage along an unbounded selection with a favorable pairing, is equivalent to RH. Under RH the F47 exp(O(log² n)) bound fits this threshold. In the other case the exponent is 2Θ−1. The same alternatives hold if the stream suffers any disturbance whose cumulative prefix error is ≤2^(√n/2). Indeed the weight of a bit has absolute value ≤1 by taking a Cauchy radius up to one. Its derivative in log r is O(aN) by using radius 1−1/N. Summation by parts costs O(1+aN log R) times the prefix error. More generally the exact rate (47.1) tolerates prefix error R^o(1), since this cannot change a positive exponential rate and clipping handles the zero rate.

## F49 | Measured bit responses and implementation correction

The engine menu lacks an operation for building the arithmetic square walk and evaluating its Laguerre recurrence across all orders. Independent construction in bitread.py uses the Run 107 calculator's sieve_mobius_omega, sieve_primes, native_log and TernaryBall. Run python3 bitread.py 12 8, or reuse streams_12.json and call assemble(n,stream) for n=8,…,12 as in the corrected run. The original attempt in bitread_initial.py stopped on a reversal assertion (bits_initial.err). The reversed index was one below the intended value for nonmultiples of 16. The input stream was already built. The corrected run checks the reversal against XOR 15 and uses the retained identical stream. The fault preceded any completed output row.

For n=12 there are 4096 bits, generated through the square cutoff 16777216, and 336 tested nonconstant orders. bits_12.json retains all outputs. In bits.log the final column is the common divisor, 68719476736 in this case. The observed extrema before division are

| input | maximum order | maximum | minimum order | minimum |
|---|---|---|---|---|
| ordinary M |290|76716282922|289|−69255650251|
| consecutive pairs |329|42304600970|327|−38502337144|
| paired, each 16 reversed |180|45065460745|240|−43818781270|
| constant +1 |334|212549201603|335|−208755770329|
| alternating, first −1 |254|36478608483|180|−36406088913|

For a finite contrast the positive maximum minus one was submitted to Duck at 192 bits using GEN5_SIGNED_LOG_COMBINE. Keys FOUR_BIT_MU, FOUR_BIT_PAIRED, FOUR_BIT_REVERSE16, FOUR_BIT_ONES, FOUR_BIT_ALTERNATING all COMPLETED with respective EXACT_SIGNED_LOG signs +1,−1,−1,+1,−1. Full returns in evidence/. These are ordinary tasks with no control_outcome. The unit contrast here is different from the asymptotic F48 threshold. The constant stream has W(s)=ζ(2s−1), adding a pole at 1. The alternating stream has the pole removed. Both measure the response of the transform to known inputs.

## F50 | Geometry of the terminal root in volume 04 §13

For real X tending to infinity set

    V_t(x)=Σ_{n≤x} f_P(n) t^ω(n),
    P_X(t)=1+∫₁^X V_t(v)² dv/v²,
    M=V₁, D=∂_t V_t|₁, B(X)=∫₁^X D(v)² dv/v².

Extend P bilinearly as a polynomial, with no conjugation. Work with a fixed pairing along each path, including ordinary arithmetic as an option. Uniform estimates permit fresh choices between paths. Write z(X)=x(X)+i y(X) for its upper root near 1 and ℓ[A,X] for its upper half-plane length ∫_A^X |z'|/y. Define the Busemann function toward 1 by β₁(z)=log(y/|1−z|²).

For sufficiently large A and all X≥A,

    ℓ[A,X] − (β₁(z(X))−β₁(z(A)))
       = log(P_X(1)/P_A(1)) + O_K((log A)^(−K))              (50.1)

for each fixed K>0. The left side is nonnegative and additive on adjacent intervals. This identifies the energy growth with accumulated excess of path length over progress toward the real boundary point 1. In particular there is no need to assume a lower bound on the angle at which the root approaches 1. The same formula holds with length replaced by the sum of hyperbolic distances between consecutive integer samples when A and X are integers.

### Local normalization

The ingredients are Run 107 FOUR F10–11 and the uniform estimates of Run 108 THREE T20b. With L=log X they give

    M(X)=O_K(X/L^K),   D(X)∼c_P X/L²,   B(X)∼c_P² X/L⁴,

where c_P is bounded above and below by fixed positive constants, equal to one for ordinary arithmetic. The derivative here is with respect to t, so its sign is opposite the omission derivative in T20b. Below, a relative error called rapid is O_K(L^(−K)) for every fixed K, uniformly over the pairings.

For clarity a local argument suffices. For |t−1|≤L^(−20), termwise differentiation using ω(n)≤log₂ n gives |∂_t^j V_t(v)|≤C_j v(1+log v)^j. At t=1 the constant and linear Taylor coefficients of P_X are X times rapid errors by the M estimate. The quadratic coefficient is B times one plus a rapid error. The third derivative is O(X L³). On any circle |t−1|=L^(−k) with fixed k≥20, the quadratic term therefore dominates for large X. There are exactly two roots inside, simple conjugates since P_X(t)≥1 on the real axis. Their distances from 1 are rapid and their branch varies continuously, differentiably between integers. Define

    Q_X(t)=P_X(t)/((t−x)²+y²).

On the L^(−20) circle Q_X/B=1+O(L^(−13)), hence throughout it by the maximum principle. Cauchy gives bounds by powers of L for fixed t derivatives on the half disk. At t=1, x and z, Q_X/B=1 plus a rapid error: use the coefficient of (t−1)² in the product, since all terms involving a derivative of Q carry at least one rapid factor. In particular

    |z−1|²=P_X(1)/Q_X(1),    y²=P_X(x)/Q_X(x).

## F51 | Exact motion and the length identity

Use the analytic square root of Q positive on the local real interval and put W_X(t)=V_t(X)/√Q_X(t). Implicit differentiation at noninteger X gives

    z'= i W_X(z)²/(2y X²),
    (|z'|−y')/y = (Im W_X(z)/y)² / X².                       (51.1)

All squared quantities on the right of the second identity are real. The divided imaginary part equals D(X)/√B times one plus a rapid error. Indeed integrate W_X' with respect to t on the segment from x to z. Its term from differentiating V_t has that asymptotic by the preceding bounds. The term from differentiating the square root has an extra V_t(X)=X times a rapid error and at most fixed powers of L in the normalized derivative. Thus the right side is (B'/B)(1+rapid). Since B'/B=O(1/X), its integrated error is O_K((log A)^(−K)) for every K. Consequently

    ℓ[A,X]=log(y(X)B(X)/(y(A)B(A))) + O_K((log A)^(−K)).

Subtracting the Busemann difference gives (50.1) by the endpoint formula for Q_X(1). Nonnegativity also follows pointwise from the hyperbolic norm one of the gradient of β₁, checked by differentiation. This identity concerns the actual nonlinear roots.

## F52 | Why integer samples suffice

On [j,j+1] let h_j be the path length. From y²Q_X(x)≥1 and (51.1), the speed is bounded by a constant times |V_z(X)|²/X², hence rapid. Thus h_j is rapid. We give the angular control needed to add the errors over many steps.

The factor V_z(j) has modulus at least y D(j)/2 for large j by its divided imaginary part. Its variation in argument over a step is O(h_j) since V_t' is bounded by 2D(j) at the branch. For Q use a fixed circle on this step of radius (log(j+1))^(−20) about 1. On that circle differentiation of the quotient at fixed t gives

    ∂_X Q_X(t) = [ V_t(j)²/X² + 2((t−x)x'−yy') Q_X(t) ] / ((t−x)²+y²).

After division by B this is bounded by L^C(1/X+|z'|) for an absolute C. The same holds inside by analyticity and the maximum principle. The change of evaluation point adds at most L^C|z'| in the relative derivative. Thus the variation in argument of Q_X(z) is rapid, using ∫|z'|≤sup y ·h_j. Therefore the direction of z' in (51.1) varies by a rapid amount, and y varies by a relative O(h_j).

The hyperbolic chord length

    d_j=2 asinh(|z(j+1)−z(j)|/(2√(y(j)y(j+1))))

equals h_j times one plus a rapid error by projecting the Euclidean velocity onto its initial direction and using the relative y estimate. The sum of h_j through X is O(log X) by F51 and the upper bound on y and B, with a fixed sufficiently large starting cutoff. The constants can be chosen uniformly by y²≥1/Q_X(x). Summation by parts against arbitrary inverse powers of log j gives Σ_{j≥A}(h_j−d_j)=O_K((log A)^(−K)). This establishes the integer statement in F50.

## F53 | Height and speed exponents, including Θ=1

The two coordinate laws are

    y(X)=X^(Θ−1+o(1)),      ℓ[A,X]/log X → Θ

for any fixed sufficiently large A. The same length limit holds for the integer polygon. The upper height bound follows from |z−1| and reading 04 (1). To get the lower bound we show P_X(x)≥X^(2Θ−1−o(1)).

For Θ<1 restrict the defining integral to [1,X^u] for fixed 0<u<1. On this interval the norm of V_x−M is O(|x−1| X^(u/2) log X), of exponent at most Θ−1+u/2. This is below u(Θ−1/2) by (1−u)(1−Θ). Apply the triangle inequality including the constant coordinate and let u increase to one.

For Θ=1 suppose along a sequence P_X(x)≤X^(1−ε). Then |x−1|≥X^(−o(1)) from the full norm of M and the elementary derivative upper bound. Take k=floor(v log X), 1−ε<v<1. Run 107 FOUR F2 gives the gamma moment ∫₁^∞ M(t)t^(−3)(log t)^k dt/k! exponentially small in k by analyticity at s=1. The corresponding D moment is asymptotic to c_P/k². Equivalently this follows from D(t)∼c_P t/log² t and gamma concentration. Restrict both moments to X^(v−h)≤t≤X^(v+h) for 0<h<min(1−v,v−1+ε). The lost tails are O(X^(−c)) for fixed c>0 by exponential Markov for the gamma density and the elementary growth bounds. The Taylor remainder of V_x in that band contributes O(|x−1|² log² X), negligible against |x−1|/k² since the root displacement is rapid. Thus the band moment of V_x has absolute size X^(−o(1)). By Cauchy–Schwarz it is at most X^(−(v−h)/2) √P_X(x), a contradiction. This treats the possible approach to the real axis even at Θ=1. The length law follows from F51.

## F54 | Additive nonnegative version of the signed overlap target

Set c_j=d_j−β₁(z(j+1))+β₁(z(j)). Every c_j≥0. Then

    Σ_{j=A}^{X−1} c_j / log X → 2Θ−1

where the division is applied to the sum. By (50.1) and reading 04 (16), on any shell [A,X] the sum equals −2 times the change in cumulative overlap up to O(log(2+log X)). This applies also to the integrated common-weight quantity in (23). In particular the missing lower bound on cumulative signed overlap is equivalent to finding one unbounded selection with Σ c_j=o(log X). The new terms are geometric and nonnegative. Their partial sums increase, and no choice of starting phase or prime processing order is needed.

## F55 | A direction-only law

Let p=−x'/(|z'|−y'), r=|z−1| and χ=(y p−(x−1))/r. From (51.1), p=Re W_X(z)/Im W_X(z). Set d=(|z'|−y')/y. Then exactly

    x'=−y d p,   y'=y d(p²−1)/2,
    |z'|/y=d(1+p²)/2,   |z'|/y−β₁'=d χ².

Consequently each of p² and χ² has logarithmic mean 2Θ−1: integrate with dX/X and divide by log X. Indeed d=(1+o(1))/X by F51. The means follow by squeezing the nonnegative integrands using F53–54. In addition

    χ=(1+rapid) M(X)√B/(D(X)√P_X(1)) + rapid.

To see this insert the divided imaginary part of F51 and expand Re W_X(z) as (M+(x−1)D)/√B with relative rapid error on each displayed term and absolute error O(r²√X L^C). Divide by rD/√B and use r²Q_X(1)=P_X(1). Since D/√B∼1/√X, the logarithmic mean square difference between χ and √X M(X)/√P_X(1) tends to zero. The latter has squared integral log(P_X(1)/P_A(1)) for log measure.

Even the integer chord direction alone suffices. Replace p on [j,j+1] by p_j=−Δx/(|Δz|−Δy). Then

    Σ_{j=A}^{X−1} p_j²/j = (2Θ−1+o(1)) log X.

Here is control near an almost upward tangent. Since |W_X(z)|=|Im W_X(z)|√(1+p²), differentiation along the branch bounds the contribution from V to |(arg W)'| by C|z'|/(y√(1+p²)). The Q contribution is O(L^C(1/X+|z'|)) by F52. Multiplying both bounds by 1+|p| gives a rapid quantity. Indeed y(1+|p|) is rapid by V_z(X)/D(X), the speed |z'|/y is rapid and (1+p²)/X is rapid by the exact speed identity. Thus |p'|/(1+|p|) is rapid, since p is a cotangent. On a step p differs from its initial value by a rapid multiple of 1+|p|. The velocity directions lie on a connected arc avoiding upward vertical and of angular length less than π. Their integral lies in the same cone, so p_j lies between the extreme p values. The resulting squared error in the mean is bounded using ∫(1+p²)dX/X=O(log X). Replacing log(1+1/j) by 1/j has summable error by partial summation. Thus RH is equivalent to sublogarithmic total squared direction on an unbounded selection, with no root radii in the observable.

## F56 | Integer path measurements

Independent check rootpath.py adapts Run 107 FOUR disks.py, including the integer Schur recursion. There is no certified polynomial-root path tracker in the installed menu. For both supports it forms the polynomial about 1 using prefix binomial counts of ω and interval weights 1/(j(j+1)) scaled by 2^384. The code tracks absolute coefficient errors separately. Newton predicts each upper root on a 2^(−160) grid. For each approximate root the assertions compare the constant and quadratic Taylor error with the linear term on radius 2^(−96). Horner rounding costs at most twice the coefficient count in grid units of the polynomial evaluation since the point is inside the unit disk. The second-order bound uses Σ i² |a_i| and the coefficient uncertainty is counted on the full disk. Root containment and the Schur count two on the enclosing centered disk select the nearest pair at each sample.

Each trace root_MODE_START.log records integer argument, real offset from 1 and height scaled by 2^160, cumulative chord length scaled by 2^120, and energy scaled by 2^384. For a chord use 2 atanh of the distance divided by the distance to the reflected endpoint, checked below 1/10, with 16 terms. The tail is below 10^(−32) per step. Root perturbation at the checked heights above 1/1000 changes each hyperbolic distance by less than 10^(−24) by triangle inequality. Endpoint logs use 100-trit native_log in the retained calculator. In rootpath.log the last five columns have scale 10^18 and give length, Busemann change, cost, log energy ratio and difference. Rounded observations for steps of total width 2048 are

| history | start | cost | log energy change |
|---|---:|---:|---:|
| ordinary |65536|0.0010220657|0.0001336342|
| ordinary |262144|0.0001283809|0.0000080171|
| ordinary |1048576|0.0000724472|0.0000507176|
| consecutive |65536|0.0012110162|0.0007280773|
| consecutive |262144|0.0005672597|0.0004047100|
| consecutive |1048576|0.0001555671|0.0001187541|

The differences are positive in these six windows. The asymptotic identity controls absolute error. These measurements show that treating it as an exact ratio at the measured cutoffs would change the observed values.

## F57 | Compact causal inverses for arbitrary pairings

An endpoint angle estimate needs control uniform in the changing matching. This section uses the phase inequality in ONE's Run 108 analysis of reciprocal pair factors and the local mass bound of F41. Use the right half plane Re s>1/2 and the Hardy norm with measure dt/(2π) on the boundary. Write J_P as in F43, and

    H_P(s)=(s−1/2)(s−1)ζ(s) J_P(s)^(−1)/(s+1)^12.

The family is relatively compact in H². Every limit has as inner factor exactly the Blaschke product of the right-hand zeros of ζ, counted with multiplicity, up to constant phase. The ordinary case J=1 is included. Here and below a limiting matching may leave some primes unpaired. It still has the same inverse factors at 2,3 when obtained from paired inputs.

### Boundary estimates

Write log of the inverse pair product as

    G(s)+R(s),   G(s)=Σ_{(p,q)}(pq)^(−s).

R converges absolutely and uniformly up to the boundary, with each term O(p^(−3/2)) when p<q. This follows by expanding the log and both geometric denominators, using the uniform gap at the smallest pair. The factors at 2 and 3 are bounded. For U≥2 put G_U equal to the part with log(pq)≤U. Uniformly in σ≥1/2 and t≠0 there is an absolute c>0 such that

    Re G_U(σ+it) ≤ (1/2−c/(1+t²)) log U + C + (1/4)log(2+|t|+1/|t|).     (57.1)

Indeed let a=p^(−s), b=q^(−s). The identity 2Re(ab)=|a|²+|b|²−|a−conj b|² and the Lipschitz constant √(1+(t/σ)²) of r↦r^(1+it/σ) give

    2|Im a| ≤ (1+√(1+4t²)) |a−conj b|

and similarly for b. Bound each pair above by the sum of the two terms p^(−2σ)(1/2−c₀ sin²(t log p)/(1+t²)) and its q analogue for sufficiently small fixed c₀>0. These are nonnegative. Enlarge to all primes ≤exp U with exponent 1. The elementary comparison with exponent 1+1/U costs O(1) in these harmonic sums by the Chebyshev bound, both for the change below exp U and for the tail. Thus Σ1/p=log U+O(1), and the cosine sum at 2t is at most log|ζ(1+1/U+2it)|+O(1)≤log(C(2+|t|+1/|t|)) by the integral formula. This gives (57.1) with room in the last coefficient.

The increment G_{2U}−G_U has absolute coefficient mass O(1) and mass O(1/U) in each unit interval of log(pq), uniformly in σ≥1/2, by the mixed r=2 estimate in F41. Hence its L² norm in t on any interval of length one is O(U^(−1/2)). For a direct check majorize the interval indicator by a translated Gaussian times a constant. Expand the square and sum the Gaussian transform over unit difference blocks, using the stated local mass. This also gives local L² convergence of G up to the boundary by summing over dyadic U.

By |exp v−1|≤exp(|v|)|v| the analogous exponential increment on any such interval I avoiding zero has L² norm at most

    C sup_I(2+|t|+1/|t|)^(1/4) U^(−c/(1+sup_I t²)).

This is summable over dyadic U. On unit intervals with |t| comparable to T≥1 the sum costs O((1+T)^(9/4)). On dyadic intervals |t| comparable to δ≤1 it costs O(δ^(−1/4)). The factor s−1/2 is helpful on the boundary near zero. For interior lines even without this factor the cruder bound can be sharpened as follows. In (57.1) replace 1/|t| by min(1/|t|,U) using the trivial cosine estimate. On intervals |t|≤1, the unweighted L² norm of each exponential increment is uniformly bounded by the mass estimate times the trivial U^(1/2) bound. In particular for 1/2<σ≤1, putting η=σ−1/2, the sum over U≤1/η is O(1+log(1/η)). For U>1/η the extra factor exp(−ηU) in the increment makes the remaining sum bounded. Thus η times the local L² norm is uniformly bounded. For the |t| part use the dyadic δ bounds. Together with the growth O((2+|t|)²) of (s−1)ζ(s) on this strip these estimates give the Hardy bound for H_P. Further right the log product converges absolutely with uniform bounds for σ≥1 (at σ=1 use Σ p^(−2) for the pair products). The ordinary analytic factor has the same polynomial bounds. 

### Compactness and inner factors

On the actual boundary the estimates on dyadic small intervals and unit large intervals give uniformly small L² tails for H_P at zero and infinity. On each compact frequency set away from zero the exponential series has uniformly small L² tails by (57.1). From any sequence of pairings select a diagonal subsequence of the individual pair indicators, giving a partial matching. Every finite G_U then stabilizes. The absolutely convergent correction R also converges uniformly, since the term with a fixed small p tends to zero if its partner escapes to infinity. Thus the boundary functions converge in L² and hence in H², with the stated analytic limit by compact interior convergence.

For specificity the Hardy facts used here are the half-plane Paley–Wiener isometry, canonical inner–outer factorization, and the cyclic subspace theorem for outer functions. To identify the inner factor, log modulus of the pair part converges locally in L² to the boundary by the G estimate and the bounded corrections. The other factors extend analytically across every finite boundary point, with at most logarithmic singularities of their log modulus at isolated zeros. There is no finite singular inner measure. In detail, the outer log modulus converges in distributions to its boundary function by Poisson integration. On a compact boundary interval the Blaschke factors from a bounded neighborhood are finite in number, as ζ extends across the line. The remaining factors have log modulus tending locally uniformly to zero by the Blaschke sum. Thus the distributional boundary limit of the full log modulus leaves no singular measure. An exponential inner factor at infinity is also excluded by the polynomial asymptotic of H_P on the positive real axis, since any remaining Hardy factor is bounded there by the reproducing kernel estimate. The only inner zeros are the indicated ones, because J_P never vanishes inside the half plane and the pole at 1 is canceled.

## F58 | Only zeros attaining the right edge survive at the endpoint

Let u=log X. In L²(0,∞) define the reversed terminal history

    f_{P,u}(v)=1_{0≤v≤u} exp(−(u−v)/2) M_P(exp(u−v))/√P_X(1).

Its norm is ≤1. Use the isometric Laplace transform with variable s−1/2. Let B_* be the Blaschke product of zeros with Re ρ=Θ>1/2, including multiplicity. Use B_*=1 when there are none. Every weak subsequential limit of the transformed f_{P,u}, including varying pairings as u→∞, lies in

    K_* = H² ⊖ B_* H².

Here is the argument. Let B_F be any finite conjugation-symmetric subproduct for right-hand zeros with real part strictly below Θ. Pass to a further subsequence with H_P converging strongly by F57. Division by B_F is an isometry on this subspace. The transform H_P/B_F has real causal kernel h_{P,F}. Its convolution with the unreversed history exp(−t/2)M_P(exp t) has transform

    (s−1/2)(s−1) / (s(s+1)^12 B_F(s)).

Indeed the history transform is F_P(s)/s, initially for Re s>1. The rational inverse consists of polynomials times exponentials of rates at most max(−1/2, max_{ρ∈F}(Re ρ−1/2)). This identity holds at every positive time by continuity of convolution on compact intervals. Pairing the reversed normalized history against any fixed right shift of h_{P,F} evaluates just this inverse at a shifted u, divided by √P_X(1). It tends to zero by reading 04 (1), since the rate is strictly below Θ−1/2. The same holds when Θ=1/2 and F is empty, by exponential decay.

Pass to the weak history limit and strong kernel limit. All causal shifts of the limiting kernel are annihilated. Their closed span is (B/B_F)H², where B is the full right-hand Blaschke product by F57. As F exhausts the zeros strictly below Θ, these subspaces together are dense in B_* H²: the remaining extra products tend locally to one with the standard normalizations, and multiplication of any Hardy vector by them converges weakly and then strongly by norm preservation. This establishes the assertion. In particular the transformed histories converge weakly to zero under RH **or** when Θ is unattained.

## F59 | Uniform terminal angle ceiling

Let q_X=⟨M,D⟩_X/√(P_X(1) B(X)). The normalized reversed D profile converges strongly to exp(−v/2) by F50. Indeed there is pointwise convergence by the derivative asymptotic and the norms are one, with compact-interval convergence uniform in pairing. This test vector is the unit kernel at s=1. Its projection onto K_* has norm squared 1−|B_*(1)|² by the reproducing property and the isometry of inner multiplication. Consequently

    limsup sup_P |q_X|² ≤ 1−∏_{Re ρ=Θ>1/2} |(1−ρ)/ρ|²
                         ≤ Σ_{Re ρ=Θ>1/2} (2Re ρ−1)/|ρ|²
                         < 0.006.                              (59.1)

For the last estimate bound each summand by Re(1/ρ). F22 gives their total budget, and none of the 31 enclosed conjugate pairs of F39 belongs to the strict right half plane. In angle.py the harmonic estimate with n=4096 gives the full budget below 23156741639/10^12 and the listed pairs alone exceed 17290625054/10^12 using the high endpoints of their disks. The remaining bound 5866116585/10^12 was compared with 3/500 by FOUR_ANGLE, COMPLETED with EXACT_SIGNED_LOG sign −1. Ordinary comparison without control_outcome. See angle.log and evidence/FOUR_ANGLE.json.

Differentiating the F50 factorization at 1 gives

    (1−x)/r = q_X + rapid,   y/r = √(1−q_X²) + rapid.

Indeed the Q derivative term is O(r L^C) after normalization. Thus liminf y/r≥√(1−0.005866116585), uniformly even when the matching varies with X. In the empty-edge cases y/r→1 and the radius becomes vertical asymptotically. With no assumption on edge attainment the roots cannot approach 1 along nearly real directions. This strengthens the exponent-only lower height estimate of F53.

## F60 | Terminal overlap profile and the half-height radius

Write J_X(t) for the actual integrand in reading 04 (23). For ordinary arithmetic include 2 and 3. Use z,x,y,r and q_X as in F50–59. For each fixed compact v interval in [0,∞),

    (rv)J_X(1−rv) = v(v−q_X)/(1−2q_X v+v²) + rapid.          (60.1)

The error is rapid also after one derivative in v. In particular this is the universal function v²/(1+v²) plus o(1) under RH and also whenever the strict supremum is unattained.

For the derivation the derivative-corrected integrand is −P_X'(t)/(2P_X(t)). The difference from J_X(t) is a normalized quadratic form of the inverse corrections from (23), with operator norm O(log(2+log X)) for 0≤t≤1. On differentiating in t the corrections have the same bound, since each summand and its derivative cost O((p^(−1/2)+q^(−1/2))²) with uniformly bounded geometric denominators. Extend the quadratic forms by zero on the constant coordinate. At t=1−rv the normalized history and its v derivative have bounded norms by F59 and the bound r‖∂_t V_t‖/√P_X(t)=O(1) on compact v intervals. Multiplication by rv thus makes these errors rapid, including after differentiation. In the corrected integrand, factor out Q_X as in F50. Its logarithmic derivative costs a fixed power of log X, negligible after multiplication by r. Substitution of (1−x)/r=q_X+rapid gives (60.1).

The limiting expression minus 1/2 equals

    (v²−1)/(2(1−2q_X v+v²)).

Its derivative on [1/2,2] is bounded below by a positive constant for |q_X|≤0.08, since its numerator is 2v−q_X(1+v²) over the squared denominator. Hence there is a unique half-height crossing δ_* in [r/2,2r] for large X. No earlier crossing is possible by the uniform error down to v=0. It satisfies

    δ_*/r=1+rapid,     B(X)δ_*² / P_X(1)=1+rapid.

This measures the full energy from the terminal response even for changing pairings. The angle also has a direct readout from the slope at the crossing: δ_* times the δ derivative of δ J_X(1−δ) there is 1/(2(1−q_X))+rapid.

## F61 | A single dyadic width for the original common-weight target

For an integer cutoff X use b=bitlength(X), l=bitlength(b), h=max(1,floor√l) and

    δ_X=2^(−max(2,floor(b/2)−floor(4b/h))).

Then uniformly over all pairings the following dichotomy holds.

    δ_X J_X(1−δ_X) → 1 under RH,     → 0 otherwise.

Thus a single comparison >1/2 on any unbounded selection of successful cutoffs and pairings suffices. This replaces the family of fixed powers α approaching 1/2 in Run 107 FOUR F6. The dyadic formula is an asymptotic test and has a long initial regime because of the maximum with 2.

### Critical estimate used to reach this width

Put L=log X, η=1/√(log L). Under RH, uniformly for 1/2+η≤σ≤2 and |t|≤X²,

    log⁺|1/ζ(σ+it)| = o(η L).

Here are details to avoid interchanging fixed and moving line bounds. For |t|≥4 use an analytic logarithm of ζ on the disk centered at 2+it of radius 3/2−η/4, agreeing with its Euler branch at the center. Its real part has upper bound O(log(2+|t|)) by the elementary integral estimate. Borel–Carathéodory gives modulus O(η^(−1) log(2+|t|)) on radius 3/2−η/2. On radius 1/2 the log itself is uniformly bounded by absolute convergence. Three circles for the logarithm on radius 3/2−η bounds its modulus by C η^(−1) (log(2+|t|))^(1−cη) with fixed c>0. This is o(η L) since η log L tends to infinity faster than log(1/η). For smaller t remove the pole and use compactness and F22. By F43 the same upper log estimate holds for F_P.

Perron inversion on 1+1/L at half-integers up to X+1/2, height X², has truncation error O((1+X)L/X²) by absolute coefficients ≤1 and summing the near terms harmonically. Moving to 1/2+η costs at most x^(1/2+η) exp(o(ηL)) including the vertical log and negligible horizontal integrals. It follows by integration that √P_X(1)≤√(1+L) exp((1+o(1))ηL). Since B∼c_P² X/L⁴ and

    log(δ_X√X)=(4√(log 2)+o(1))ηL,

we have δ_X/r→∞ on RH. Off RH, r=X^(Θ−1+o(1)) gives δ_X/r→0. Taylor expansion of the history in norm through the first derivative costs O(δ_X²√X L²), and of the derivative costs O(δ_X√X L²). The dominant vector is therefore −δ_X D in the critical case, while the original history dominates in the other case. Inserting into the corrected integrand and bounding the correction by O(δ_X log(2+L)) gives the dichotomy.

## F62 | Two interior rational energies suffice

At the same δ=δ_X use only P_X(1−2δ) and P_X(1−δ/2). Their ratio tends to 16 on RH and to 1 otherwise. In particular

    P_X(1−2δ)>4 P_X(1−δ/2)

eventually holds for all pairings on RH and eventually fails uniformly otherwise. At any δ comparable to r the difference of the two sides equals 3(δ²B−P_X(1)) up to a rapid multiple of P_X(1). The cross term cancels exactly in the linearized model. At integer X each energy is 1+Σ_{j<X} V_t(j)²/(j(j+1)), so both observations use interior trit weights with dyadic coordinates only. No evaluation of a complex root enters this test.

## F63 | No large gain from any fixed number of common weights

Fix m≥1 and 0<ε<1. At cutoff X, choose up to m real parameters in [ε,1], allowing them to vary or coalesce as X changes. From the common-weight histories of reading 04 §13 form

    R=V₁+Σ_{j=1}^m c_j (V_{t_j}−V₁)/(t_j−1),

using a derivative at t_j=1. Any real coefficients are allowed, without a size bound. More generally repeated nodes may use successive derivatives of this secant family. Uniformly,

    liminf (1+‖R‖²_X)/P_X(1) ≥ |B_*(1)|^(2m) ≥ (1−0.005866116585)^m.    (63.1)

The lower bound is 1 when RH holds or the strict supremum is unattained. Thus even arbitrary fixed-order extrapolation cannot reduce the energy by a power. For m=1 this includes the full range of V_t at t∈[ε,1]. For repeated nodes at 1 it improves Run 107 F3 from an exponent to a fraction. The lower bound uses the same pairing in every column at a cutoff. Any conclusion about different pairings in different columns would require a separate argument.

### Uniform limiting subspace

Use the isometry sending a history V on [1,X] to exp(−(L−v)/2)V(exp(L−v)) for 0≤v≤L, zero otherwise, L=log X. The span of the m secants, with the repeated-node convention, tends uniformly to

    S_m=span{ exp(−v/2)v^j : 0≤j<m }.

For ordinary repeated identical columns one can enlarge the span by adding missing derivatives. Here are details ensuring that near-collisions cost nothing.

The expansion of Run 107 FOUR F10 extends through any fixed m on a complex neighborhood of [ε,1] by retaining m Taylor coefficients of the factor B(t,1+u) in its final slit integral. The remainder O(u^m) integrates to O(l^(−1−Re t−m)), l=log x. The external contour and truncation errors there are smaller than every fixed inverse power of l times x. Thus

    V_t(x)=x l^(−1−t) (Σ_{i<m} B_i(t) l^(−i)+O(l^(−m))).

Every B_i vanishes at 1 from the sine factor, and B₀/(t−1) is nonzero uniformly on a sufficiently small neighborhood by the Euler product bounds of that expansion. The same expansion for V_t−V₁ can be divided by t−1, since the normalized analytic remainder now vanishes at 1 and Cauchy's estimate applies on a smaller neighborhood. Multiply the reversed secant by exp(−L/2)L^(1+t)(t−1)/B₀(t). In L² the result is

    exp(−v/2) Σ_{i<m} (B_i(t)/B₀(t)) L^(−i) (1−v/L)^(−1−t−i)

on 0≤v≤L/2, with remainder O(L^(−m)). The omitted tail is exponentially small by the divisor majorant |V_t(x)|≤Σ_{j≤x}τ(j) and analyticity, also for derivatives. Expand the finite sum through total degree m−1 in 1/L, now extending the resulting polynomials in v to infinity. The error is still O(L^(−m)) by the finite exponential moments. In the row multiplying exp(−v/2)v^j the coefficient is

    L^(−j) ((1+t)(2+t)···(j+t)/j! + O(1/L))

with empty product one. All errors admit uniform bounded-order t derivatives by holomorphy. Replace columns by successive Newton divided differences at the chosen nodes including Hermite limits for coincidences. This leaves the span unchanged, including after multiplication by the nonvanishing normalization. Each row scaled by L^j now gives a triangular limiting matrix with diagonal 1/j!, bounded entries and uniformly bounded inverse. The remainders retain order O(L^(−m)) by the integral formula for divided differences. Multiplication by the unscaled inverse costs at most O(L^(m−1)), giving the claimed subspace convergence with O(1/L) error.

### Projection cost

Under the Laplace transform of F58, S_m is the span of the first m normalized disk monomials at s=1, namely s^(−1)((s−1)/s)^j. These form an orthonormal system by the half-plane change of variable. Compress multiplication by the inner B_* to this span. Its matrix is triangular of diagonal B_*(1), and every singular value is ≤1. The least singular value is therefore ≥|B_*(1)|^m. The same is true for the adjoint, which preserves the span. Thus each unit vector in S_m projects onto K_* with squared norm ≤1−|B_*(1)|^(2m). Apply F58 to any subsequence of normalized histories, using strong convergence of their finite-dimensional projections and the uniform subspace comparison above. At most this fraction of P_X(1) can be removed by projection. This establishes (63.1).

## F64 | Consequence for a power-saving terminal mask

If a family of histories W_X has energy o(P_X(1)), then for any fixed m the distance from W_X to the affine class of F63, divided by √P_X(1), has liminf at least |B_*(1)|^m. This follows by triangle inequality with the common constant coordinate. In particular a mask giving the off-line saving of THREE T35 cannot be reproduced in this norm by any bounded number of common weights bounded away from zero. This separates the role of individual prime choices from common-weight variation. It does not restrict the number of variable mask coordinates used in T35.

## F65 | Compressing the Run 107 F41 square-sum criterion

This returns to the second route in Run 107 FOUR F9. The integer square grid had X=m^(m²) or larger. The following coefficient test preserves the critical profile with a changed scale variable, and its complete input can be generated in polynomial bit work in m. In particular it does not need a sieve through √X.

Take m≥2, b=bitlength(m), h=log m, A=4b, a=A−1/2,

    s(z)=A+2az/(1−z),   F_m(s)=∏_p(1−mp^(−s)),
    c_j=[z^j] F_m(s(z)),    N/(a m² h)→λ>0,
    C_±=max(1,max_{1≤j≤N} ±c_j).

The product at the expansion center is absolutely convergent. Its Dirichlet coefficients are the same signed colored trit coefficients μ(n)m^ω(n) as in Run 107 F41. For either sign,

    log C_± /m² → Φ(2λ)/2                         under RH,
    log C_± /(N/a) → 2Θ−1                          off RH.      (65.1)

The function Φ is Run 107 FOUR F40. For the completely integer choice N=A m² b, λ=1/log 2 and Φ(2λ)=Ci(π/2)<2/π<log 2. Thus C_±²<2^(m²) is eventually true on RH and eventually false otherwise. One may take the sum of squares over the same positive or negative part instead of its maximum square, since log N=o(m²). F68 gives a rational realization. The original grid and the compressed reading are different finite expressions with the same logical criterion and the indicated common critical rate after matching scales.

## F66 | Critical coefficient saddle

Write D(α)=max_y −Re E₁(4α+4iy)/2, E₁(w)=∫₁^∞ exp(−wv) dv/v and Φ(u)=2 inf_{α>0}(D(α)+αu). The vertical estimate used here is Run 107 FOUR F40a–b (in the F1 source path). On RH, for r_α=(a−α/h)/(a+α/h),

    log max_{|z|≤r_α}|F_m(s(z))| = m²(D(α)+o(1)).

Here are details of the transfer. The minimum real part is 1/2+α/h and |s|=O_α(a²h) on the disk. Write F_m=H_m/ζ^m with H_m=∏(1−mp^(−s))/(1−p^(−s))^m. The primes through m² have upper log O(m²/h) by Chebyshev and Σ_{p≤m²} m/√p=O(m²/h). Beyond that cutoff log H_m has real part −(m²/2) Re Σ_{p>m²}p^(−2s)+o(m²) by cancellation of the linear terms and summing the cubic tail. For σ=1/2+α'/h, α' in a compact subinterval of (0,∞), the tail sum is E₁(4α'+4ith)+o(1) uniformly by the F40b partial summation. Its RH twisted prime count error O(Y^(3/4) log^C Y) for Y≥m² applies at these smaller heights. For α' large the absolute prime tail becomes arbitrarily small by partial summation. The reciprocal contributes at most O_α(m log²(2+a²h))=o(m²) by the disk estimates above. Since D is decreasing this proves the upper bound.

For the lower evaluation take t=y/h at the positive maximizing y of F40a. The left branch of the disk image at that height has σ=1/2+α/h+o(1/h), by its circle radius of order a²h. The phase on primes comparable with m² tends to 2y, separated from zero modulo 2π. Thus the small-prime bound is two-sided, and ζ is regular and nonzero near the evaluation point. This gives the lower estimate.

As −log r_α=(2α+o(1))/(ah), Cauchy gives the upper exponent inf(D(α)+2αλ). For the reverse, choose any 0<λ'<min(λ,2/π). Select α by −D'(α)=2λ', possible by F40a, where −D' decreases from 4/π to zero. At |z|=r_α only indices with |j/(am²h)−λ'|<ε are needed to attain the maximum at exponential accuracy. Indeed bound the low indices by Cauchy at r_(α+u), and the high indices by Cauchy at r_(α−u), with fixed u>0 sufficiently small. The corresponding summed exponents divided by m² are at most D(α+u)+2u(λ'−ε)+o(1) and D(α−u)−2u(λ'+ε)+o(1). Both are strictly below D(α), and the geometric factors cost O(log(ah/u)) in the log. Hence some coefficient in the middle block has log at least m²(D(α)+2α(λ'−ε)−o(1)). Take ε down to zero, then λ' up to min(λ,2/π). This recovers the full profile for absolute values including its plateau.

## F67 | Moving colored poles, including coinciding local zeros

Suppose Θ>1/2. On the disk |z|≤1−ε/a the functions H_m(s) and (s−1)^m H_m(s) have upper log o(m²h). Indeed Re s≥1/2+ε/2. Split at (2m)^(1/(1/2+ε/2)) for 0<ε<1. Below the split bound the log from above by O(m p^(−σ)) per prime and above by O(m² p^(−2σ)). Integral comparison gives O_ε(m^(1/(1/2+ε/2))) and the extra factor costs O(m log a). On the disk of radius 1−(2Θ−1+ε)/a, Re s≥Θ+ε/2, and ζ^(−m) costs O_ε(m log(2+a)) in upper log. This proves the required upper exponent.

Fix a zero ρ=β+iγ with β>1/2. At its mapped point α=(ρ−1/2−a)/(ρ−1/2+a), at least one of the value or first z derivative of (s−1)^m H_m(s) has magnitude ≥exp(−o(m²h)). To see this, temporarily omit the numerator factor 1−mp^(−s) at the prime nearest to m^(1/β), if it lies within distance 1/2. In a tie omit just one. At every other prime below (2m)^(1/β) the radial separation |1−mp^(−β)| is at least c_β m^(−1/β) by the mean value theorem. Thus the total lower log loss is O_ρ(m^(1/β) log m), including the denominator estimates. The larger primes cost O_ρ(m^(1/β)) by quadratic summation. The stripped product including (s−1)^m has logarithmic derivative at ρ of at most polynomial size in m by the same bounds with log p inserted. If the omitted factor has magnitude at least m^(−C) for a sufficiently large fixed C, restore it in the value. Otherwise its derivative has magnitude comparable to log m and dominates the term from the stripped derivative. The coordinate change has nonzero derivative of polynomial size with reciprocal of polynomial size. This covers exact coincidence as well as arbitrary near coincidence.

Put P=Σ_{j≤M} c_j z^j with M=N−ceil(6N/a). The analytic residual

    R(z)=(s−1)^m H_m(s) − ((s−1)ζ(s))^m P(z)

vanishes through M at zero. At α its value and first derivative agree with those just bounded because m≥2. On |z|=1−ε/a it has upper bound exp(o(m²h))(1+max_{j≤M}|c_j|) by the integral bound on (s−1)ζ(s). Use the zero at the origin to propagate this bound to a circle of radius a^(−3) about α. There the gain is exp(−(2β−1−ε+o(1))M/a). Cauchy also bounds the first derivative at polynomial extra cost. Thus the absolute maximum has lower rate at least 2β−1−ε, yielding the off-line claim after taking limits.

### Both signs in both branches

At the large absolute reading of either F66 or F67, apply the tangent-circle argument of F47 with binomial half-width ceil(6N/a). On Re s=2 the absolute input is ≤exp(Cm) since Σ p^(−2)<∞. The resulting signed average costs at most O(exp(Cm)), negligible in either regime. For F66 the large reading was taken strictly inside the index band. For F67 indices below the half-width are exponentially insufficient by the upper estimate. The central mass costs only a polynomial, so both signs have the asserted rates.

## F68 | Prime-free rational realization of F65

Use the integer parameters of F65, N=A m² b. Define integers l_j by

    j l_j=m^j−Σ_{d|j,d<j} d l_d,    1≤j≤N.

They count primitive cyclic words on m letters by separating words according to least period. Hence 0≤l_j≤m^j. Comparing coefficients of log Euler factors gives

    log F_m(s)=−Σ_{j≥1} l_j log ζ(js)

in the absolutely convergent range m·2^(−Re s)<1. Only use this identity near z=0.

Set p=64AN and B=2^p. Use F11's W_v and L_v for 1≤v≤p, with that p. Truncate every z series after degree N. Put u=2az/(1−z) and

    T_{j,v}=v^(−jA) Σ_{k=0}^N (−j u L_v/B)^k/k!,
    Z_j=(Σ_{v≤p} (W_v/B) T_{j,v})/(1−2 T_{j,2}),
    Y=−Σ_{j≤N} l_j Σ_{r=1}^{p} (−1)^(r−1) (Z_j−1)^r/r,
    C=Σ_{r=0}^{p} Y^r/r!.

The numbers C'_j=[z^j]C are rational, with nonzero denominators since 1−2^(1−jA)>0. The integer test after clearing denominators is

    Σ_{j=1}^N max(0, ±C'_j)² < 2^(m²).

Either direction can be used. There is no squarefree sieve, log oracle or prime input in the recurrence. The integer divisions for the l_j can be performed by trial divisibility on the indices.

### Accuracy and size

On |z|≤1/4, Re s≥1/2+3a/5≥3A/5 and |u|≤2A/3. Thus |ζ(js)−1|≤4·2^(−3jA/5) by absolute summation. The omitted necklace series beyond N costs O((m 2^(−3A/5))^(N+1))=o(4^(−N)). Before truncating in z use the full exponential in T. The eta tail for js costs ≤2^(−p) exp(π j A/3) by F35. Approximation of the logs changes each exponential in absolute value by at most O(j A/B) v^(−3jA/5) using the F15 error bound. The denominator stays separated from zero. Consequently Z_j differs from ζ(js) by at most 2^(−p/2) uniformly for large m. The log and exponential series in the algorithm converge there with tails O(2^(−p)) for large m since |Z_j−1| and |Y| are then uniformly below 1/2. Even summing the errors with weights l_j the final function differs from F_m by o(4^(−N)) on the disk. Cauchy gives o(1) error throughout the needed coefficients. Formal truncations in z do not change them.

All loop lengths are polynomial in m. Bit lengths remain polynomial: one may use common denominators for the initial Taylor polynomials, then multiply denominators across v at each j, use powers through N+1 of the nonzero constant denominator in formal division, and clear across j before the final powers. Only a fixed number of these stages occurs. Exponents jA, p, N and bit lengths of m^j are polynomial. This is a complexity bound, not a claim of a practical speedup for small m. No finite F68 implementation was used as evidence for (65.1).

## F69 | The multiplicity reserve survives arbitrary pairing

Return to the paired histories of volume 04. For each m let P be any perfect matching of primes ≥5. Use the F65 variables but now set

    F_{P,m}(s)=∏_{(p,q)∈P, p<q} B_{pq}(s),   B_{pq}=1−m(p^(−s)+q^(−s)),
    H_{P,m}=ζ^m F_{P,m}.

Thus each occupied pair has m colors, and its two arms remain mutually exclusive. As in F67, define H in Re s>1/2 by grouping the numerator with (1−p^(−s))^(−m)(1−q^(−s))^(−m). Include the two unpaired denominator factors for 2 and 3. The grouped tail converges normally there by linear cancellation.

Fix ρ=β+iγ a zeta zero with β>1/2, γ>0. The number of pairs satisfying |B_{pq}(ρ)|<m^(−12) is O_ρ(log m), uniformly in P. To prove it let δ=m^(−12), t=log(q/p), v=1+exp(−ρt). On t≥0, |v| is bounded below by a positive constant depending only on ρ, by continuity, nonvanishing and its limit 1. Since Re v>0 we can use the principal argument. A near cancellation implies

    log p=(log m+log|v|)/β+O_ρ(δ),
    G(t)=arg v−(γ/β) log|v|=(γ/β)log m+O_ρ(δ) modulo 2π.
    G'(t)=(|ρ|²/β) exp(−βt) sin(γt)/|v|².

On each half-period starting at T=kπ/γ, G is monotone with bounded range, so there are O_ρ(1) candidate intervals. The integral of |sin γt| over any subinterval of length d in the half-period is ≫_ρ d². Thus each candidate has length O_ρ(√(δ exp(βT))). On it the candidate center (m|v|)^(1/β) for p has derivative O_ρ(m^(1/β) exp(−βT)). Including the radial tolerance gives an interval of width O_ρ(m^(1/β)√δ)<1, permitting at most one p and hence one pair. Beyond t=12 log m/β, all candidates together have p=m^(1/β)+O_ρ(m^(1/β)δ). This proves the count. It holds even when the pairing is chosen after m and ρ.

## F70 | Uniform off-line rate for the paired coefficients

For either sign and N as in F65, off RH,

    log C_± /(N/a) → 2Θ−1

uniformly for F_{P,m}. To see this, the upper bounds on H in F67 apply with the split at (4m)^(1/(1/2+ε/2)) for the smaller prime p since q>p. It remains to furnish a large jet of order <m at ρ.

Write J=(s−1)^m H_{P,m}, and remove only the k=O_ρ(log m) near numerator factors of F69 to obtain J₀. At ρ, log|J₀|≥−O_ρ(m^(1/β) log m) by summing the losses 12 log m per retained small numerator up to p≤(4m)^(1/β), bounding denominator contributions by O_ρ(m p^(−β)), and using quadratic summation above. On |s−ρ|≤r=m^(−30), J₀/J₀(ρ)=1+o(1). Indeed each small retained numerator varies by O_ρ(mr) since x^(−β+r) log x is bounded, so logarithmic derivative costs O_ρ(m^13) per pair. Above the split the grouped derivative costs O_ρ(m² p^(−2β+2r) log p), summable with polynomial bound, and the remaining factors are regular.

Each stripped B has derivative at ρ given by

    B'(ρ)=(1−B(ρ)) log p + m p^(−ρ) t exp(−ρt),

of magnitude comparable to log m. Its second derivative throughout the r-disk is O_ρ(log² m) by p comparable to m^(1/β) and boundedness of t² exp(−(β−r)t). Choose a radius in [r/4,r/2] at distance ≥r/(16(k+1)) from the moduli of all linearized roots measured from ρ, possible by length. Taylor's bound gives |B|≫_ρ r log m/(k+1) everywhere on that circle. Hence |J|≥|J₀(ρ)| exp(−O_ρ(log² m)) there. On the outer r-circle |J|≤2|J₀(ρ)| since all stripped factors are small. Its Taylor tail of orders ≥m on the chosen circle is therefore ≤4·2^(−m)|J₀(ρ)|. Some Taylor coefficient of order j<m multiplied by r^j has modulus ≥|J₀(ρ)| exp(−O_ρ(log² m)).

The F67 residual in the s coordinate has exactly these first m Taylor coefficients at ρ since ((s−1)ζ(s))^m vanishes to order ≥m. Cauchy on the r-circle forces the residual maximum there to be ≥exp(−o(m²h)). The entire circle maps inside the F67 neighborhood of the mapped zero. Propagation from the origin and sign recovery now follow F67 unchanged, since on Re s=2 the absolute colored series is bounded by exp(m Σ p^(−2)). This proof uses the order m at the zero and avoids assuming simplicity or a lower spacing from pair-factor zeros.

## F71 | Critical paired expansion and the cost of small factors

Assume RH. Use r_α of F66 with fixed α>0, L=64m² and s=σ+it in its disk image. Uniformly in P,

    m^(−2) log|F_{P,m}(s)| ≤ −(1/2) Re Σ_{p>L} p^(−2s)
                              − Re Σ_{(p,q)∈P, L<p<q} (pq)^(−s) + o(1).   (71.1)

As in F66, the reciprocal zeta upper log is o(m²). The small pairs cost O(m²/h) in upper log by Σ_{p≤L} m/√p, and for p>L the local logarithm expands through degree two with error bounded by O(m³ p^(−3/2)+m p^(−2σ)) after linear cancellation. The former sums to O(m²/h) by Chebyshev, the latter to O_α(m) on this tail. A large prime omitted from the diagonal because its mate is small costs at most 1/L before multiplying by m², and there are O(L/log L) omissions.

For lower evaluations at |t|≤√h, use the left boundary real part σ₀(t) and allow σ between σ₀ and σ₀+h^(−2), still inside the disk for large m. Here h(σ−1/2)=α+o(1) by the circle radius in F66. Both sums change by o(1) under this displacement, by partial summation or by taking half the exponential decay to absorb the log derivative and bounding the residual sums by AM–GM. For some such σ equality holds in (71.1) up to o(1). Indeed |ζ(s)| has polynomial upper bound there. For the small numerators let f(σ)=Re B_{pq}(σ+it). Its derivative has at most one zero unless constant. Each of the at most two intervals |f|<ε has length O(√ε) for 0<ε<1/16. For three successive points of spacing d inside one interval, the shift E by d gives

    (E−p^(−d))(E−q^(−d)) f = (1−p^(−d))(1−q^(−d)) ≤4ε.

Since p,q≥5 this bounds d by O(√ε). The constant case has f=1. Integrating the sublevel bound min(1,C h² exp(−u/2)) at ε=exp(−u) for large u shows that the mean negative part of log|B| costs O(1+log h) for each small pair. Their summed mean is o(m²). This proves the lower evaluation even if a numerator vanishes exactly at the chosen height and original boundary.

## F72 | Integer paired criterion at the original cutoff

Set X=m^(m²), N=floor(A m² b/16). Use the exact F19 rational log l_n with this N, and the uncolored signed paired history f_P(n) of F41. Compute through order N

    V(z)= Σ_{n≤X} f_P(n) m^ω(n) n^(−A)
                     Σ_{k=0}^N (−2a l_n z/(1−z))^k/k!,
    U_±=Σ_{j=1}^N max(0, ±[z^j]V)².

Then for either sign, uniformly even if the pairing is changed at every m,

    U_± < 2^(m²) eventually on RH,
    log U_± /(2N/a) → 2Θ−1 off RH.

All comparisons clear to integers, and only pairs with both primes ≤X can affect the exclusion rule inside the cutoff. The Taylor approximation has o(1) error per coefficient. Indeed on |z|≤1/4 the absolute tail is ≤X^(−A/4) exp(O(m)), since σ−A/4≥2 eventually. The log approximation costs O(A 2^(−8N)) exp(O(m)) as in F68. Here log₂ X≤5N eventually. Cauchy extraction costs 4^N and (A/4)log₂ X∼4N. This proves the off-line statement using F70.

On RH use (71.1) at α=1. AM–GM bounds the right hand side by E₁(4)+o(1) using the untwisted F66 estimate. Cauchy gives

    limsup log(1+U_±)/m² ≤ 2(E₁(4)+1/(8 log 2)) < log 2,

since E₁(4)≤exp(−4)/4 and log 2>2/3. This keeps the original Run 107 square grid cutoff while allowing every matching. The polynomial bit construction F68 was for the unpaired product. No representation of an arbitrary matching is assumed in its complexity estimate.

## F73 | Exact upper envelope over matchings on the critical branch

Write M_P(α)=m^(−2) log max_{|z|≤r_α}|F_{P,m}(s(z))|, with α fixed positive. Let

    dμ(v)=exp(−4αv) dv/v, v≥1,     W=μ([1,∞))=E₁(4α),
    k_y(v)=−cos(4yv),     K(y)=½∫ k_y dμ.

On RH,

    lim_m sup_P M_P(α) = max{ W/2, sup_{y≥0} (K(y)+½∫ max(k_y,0) dμ) }.       (73.1)

There are two ways to realize the peak. At bounded th, matching can select a favorable region. At diverging th, matching can align the mixed phase while the single-prime phase disappears.

**Upper.** Take the boundary by maximum modulus. Pass to subsequences for h(σ−1/2) and |t|h. If the former diverges, (71.1) and absolute summation give upper limit zero. If the latter diverges with the former bounded, the diagonal is o(1) by F66 and integration by parts. The mixed term costs ≤W/2+o(1) by AM–GM. Otherwise |t|h→y finite and h(σ−1/2)→α since only the left branch is possible. Pairs with log(q/p)>√h are negligible by comparison with exp(−√h/2) Σ_{p>L}p^(−2σ). For closer pairs the mixed cosine differs by o(1) from each endpoint cosine. By AM–GM the favorable terms cost at most

    ½ Σ_{p>L} p^(−2σ) max(−cos(2t log p),0)+o(1).

The prime measure in v=log p/(2h) tends to μ by partial summation, first on bounded intervals, then by the exponential tail. This gives (73.1) as upper bound.

**Bounded frequency attainment.** Fix y and t=y/h. Divide log p above log L into cells of length 1/h. In cells where k_y is positive at the center in v coordinates match adjacent primes, leaving at most one unmatched. The sum of the reciprocal weights of one leftover per cell is O(h/L). Match all remaining primes remotely by repeatedly taking the least unused p with a remaining q≥p⁴. There are infinitely many unselected primes for fixed y, including y=0. For pairs inside selected cells the sizes have ratio 1+o(1), so the mixed term agrees with half the selected endpoint sum up to o(1). Remote pairs with p>L contribute o(1) by absolute comparison. F71 now gives the asserted value as a lower bound for the maximum.

**Diverging frequency attainment.** Put t=√h and partition log p into cells [jπ/t,(j+1)π/t). Ignore the initial partial cell above L, whose mass is o(1). Match first to last, second to penultimate and so on within each full cell. The normalized ranks in the cell differ from normalized log positions by o(1) uniformly. Indeed the prime density in log coordinates is exp(u)/u, varying by a ratio 1+O(1/t) within a cell. The RH counting error O(exp(u/2) u²) at any endpoint divided by the cell main term is O(t u³ exp(−u/2))=o(1) for u≥log L. Thus t log(pq)=(2j+1)π+o(1) uniformly for matched primes. Leave one or two per cell as required for parity and infinite supply, together with primes below the full cells, and match these arbitrarily. The omitted mass above L is o(1). AM–GM is attained asymptotically since q/p→1 uniformly for the cell matches. F71 gives W/2, as the diagonal tends to zero. This proves (73.1).

## F74 | Exact lower envelope and finite frequency dual

Keep α>0. On RH,

    lim_m inf_P M_P(α)
       = min_{0≤θ≤1} sup_{y≥0} ½∫ (1+θ) k_y dμ
       = max_{π} ½∫ (k_π + min(k_π,0)) dμ =: B(α) > 0,             (74.1)

where θ is measurable, π runs over *finitely supported* probability distributions on [0,∞) and k_π=Σ π(y) k_y. The minimizing θ is unique up to null sets and equal to 1 where k_π<0 and 0 where k_π>0 for any maximizer. Thus the worst suppression has a specific pattern of occupied log scales even though the individual prime partners need not be unique.

**From pairings to densities.** At bounded th=y take the evaluation of F71. For endpoints p>L paired with q>L, assign each endpoint the weight

    w(p)=2(pq)^(−σ*)/(p^(−2σ*)+q^(−2σ*)),   σ*=1/2+α/h.

Use weight zero if the mate is below or equal to L. These numbers lie in [0,1]. The mixed term equals

    ½ Σ_{p>L} w(p) p^(−2σ*) k_y(log p/(2h)) + o(1),

by the same split in log gaps as F73, using also F71 for the small displacement. From any sequence of matchings one can extract a weakly convergent subsequence of these weighted prime measures by tightness and domination by the full measures. The limit is θ dμ with 0≤θ≤1, independent of y. Evaluation at every fixed y now gives the first lower bound.

**Optimization.** The density box is weak-star compact in L∞(μ) and the objective lower semicontinuous, so a minimizer θ₀ exists. All responses are uniformly positive somewhere. For example average k_y with probability density proportional to y² exp(−4y²) on the positive half-line. The Gaussian transform and two derivatives give (2v²−1) exp(−v²)>0 for v≥1. This proves B≥½∫(2v²−1) exp(−v²) dμ>0 for the density minimum. For fixed θ the response is analytic in |Im y|<α and tends to zero along the real axis at infinity by integrability. Thus at θ₀ the active frequencies form a nonempty finite set S.

There can be no admissible θ strictly improving every member of S. Otherwise by continuity the improvement holds on fixed neighborhoods, and elsewhere the response of θ₀ has a uniform gap, so a small convex step improves the supremum. Separate the convex compact set of response differences at S from the open strictly negative orthant. The separating vector is nonnegative and can be normalized to a probability π on S. Thus θ₀ minimizes the π average, whose minimum by pointwise choice is the second integral in (74.1). Every π yields a lower bound by averaging. Since k_π is entire and −1 at zero its zero set has measure zero. Every optimizing θ must minimize this same average and therefore agree almost everywhere with the indicated sign selection. This proves duality and uniqueness without compactifying the frequency domain.

**Recovery by matchings.** First approximate θ₀ in L¹(μ) by an indicator of finitely many bounded intervals, possible by the sign description and isolation of zeros on compact sets. For that indicator, pair consecutive primes in each selected interval in v, discarding at most one there. Pair the rest remotely as in F73. For bounded th the desired response follows immediately. In fact throughout |t|=O_α(a²h) replacing the mixed term inside each chosen interval by half the corresponding diagonal costs o(1). For adjacent p,q use

    |(pq)^(−s)−(p^(−2s)+q^(−2s))/2| ≤ C|s| p^(−2σ) log(q/p).

The gaps are disjoint with total log length O(h) in the bounded v range, giving cost O(|s|h/L). At |t|h→∞ the partial diagonal is o(1) by the same F66 partial summation on intervals and integration by parts. The remote contribution is negligible. Taking maxima by the boundary argument in F73 and then letting the approximation error go to zero proves the reverse inequality. In particular every sequence asymptotically attaining the minimum must have its weighted measures converge to θ₀ dμ, by uniqueness.

## F75 | A fixed pairing cannot sustain the minimum

Define D=D(α)=max K(y), as in F66. On RH at each α>0,

    0<B(α)<D(α)=min_{P fixed} limsup_m M_P(α).
    limsup_m M_P(α)=D(α)  iff  Σ_{L<p<q,(p,q)∈P} (pq)^(−1/2−α/h) → 0.    (75.1)

In this case M_P(α)→D(α) and the condition holds simultaneously at every positive α. To see strict B<D, the density zero has value D but cannot equal the F74 optimizer, which is one on a positive-measure subset of [1,∞). Indeed the finite cosine combination k_π returns arbitrarily close to its value −1 at zero at arbitrarily large v. This follows by simultaneous approximation, or by taking differences of far-separated indices in a convergent subsequence of integer phase vectors on the finite torus.

**Proof of the fixed-pairing statement.** Use α-independent weights w₀(p)=2√(pq)/(p+q) for each p with mate q, even when q≤L. Replacing w by w₀ in the F74 weak measures costs o(1): at log gaps ≤√h the weights differ by O_α(1/√h) by the Lipschitz bound on sech, larger gaps have both weights exponentially small, and missing mates at the cutoff cost O(1/log L). Replacing L by m² costs the same order by prime counting. Set

    ν=Σ_{p≥5} (w₀(p)/p) δ_{log(log p/2)},    r=log h,
    g(u)=1_{u>0} exp(−4α exp u) k_{y*}(exp u),

where y* maximizes K. The ν-masses of unit intervals are bounded by prime partial summation, and for any fixed d>0 the masses of [x,x+d] are ≤d+o(1) as x→∞. The lower evaluation at y* shows

    M_P(α) ≥ D + ½∫ g(x−r) dν(x)+o(1).

Suppose limsup M_P(α)≤D. Then for all real r→∞ the integral has limsup ≤0. This extends from r=log log m because adjacent spacings tend to zero, the tails are uniformly negligible, g is smooth away from 0 and the mass near the jump is bounded as above. Take any sequence r_j→∞. A subsequence of translates ν(r_j+dx) converges vaguely to f(x)dx on the whole line with 0≤f≤1. Thus for all real t,

    ∫₀^∞ g(u) f(t+u) du ≤ 0,       ∫₀^∞ g(u) du = 2D>0.

Integrating over t∈[−R,R] gives 2D∫_{−R}^R f ≤ 2∫₀^∞ u|g(u)|du, by translating the endpoints. Hence f is integrable. Integrating the inequality on the whole line gives f=0 almost everywhere. Every translate limit vanishes, so the mixed absolute sum tends to zero by the weight comparison and exponential tail, for every fixed positive α. Conversely this condition makes the mixed term uniformly negligible throughout the disk, and F66, F71 give M_P→D. A fixed remote matching q≥p⁴ realizes the condition. This proves (75.1).

Equivalently the fixed minimizers are exactly those with vanishing reciprocal mass on bounded-ratio partners in every window m²<p≤m⁴: for each fixed C>1 sum 1/p over endpoints with C^(−1)≤q/p≤C. This follows from the formula for w₀, using finitely many translated windows to cover bounded v and then letting the ratio cutoff grow. At the other extreme a fixed consecutive matching has M_P→2D, since disjoint log gaps in bounded v give the F74 replacement on every such interval, and the absolute tail can be made small. F66 localization therefore gives log C_±/m²→Φ(λ) for this matching (localize at −D'(α)=λ' and let λ' increase to min(λ,4/π)). For a fixed minimizer the F65 rate Φ(2λ)/2 holds by the same argument.

## F76 | Read all the envelopes with finite one-sign square sums

For rational α>0 take any positive integer J satisfying αJ>1/(2α)+1. Use

    N=J A m² b,   X=m^(16J m²),    h'=l_m from F19,
    r'=(a h'−α)/(a h'+α),   V of F72 with this N,X,
    Q_±=1+Σ_{j=1}^N (r')^(2j) max(0,±[z^j]V)².

Then, uniformly for all matchings,

    (log Q_±)/(2m²) = M_P(α)+o(1)                 on RH,
    (log Q_±)/(2N/a) → 2Θ−1                      off RH.

Hence the fresh and fixed pairing extrema of F73–75 refer to rational readings clearing to integers. The precision of F19 suffices by exactly F72's estimates, since (A/4)log₂ X∼4N, and the radii differ negligibly even after powering through 2N. Off RH use F70 and −N log r_α=O(m²).

On RH the Taylor tail on r_α beyond N−k, k=ceil(6N/a), costs exponentially little by Cauchy at r_(α/2). Indeed the upper exponent divided by m² is ≤E₁(2α)−αJ/log 2+o(1)<0. The geometric denominator costs O(log(ah)) in the log. Thus some weighted coefficient through N−k has log ≥m²(M_P(α)−o(1)). The first k coefficients have upper log o(m²) in the limsup sense, by Cauchy at r_T for any large fixed T, since k/(a m² h)→0 and E₁(4T)→0. By F74 the large index is ≥k. Apply F47's symmetric mean to the unweighted coefficients at this index. The average is O(exp(Cm)), and changing the index by ≤k changes the radial log weight by o(m²). Both signs therefore attain the stated rate, with the upper bound following directly by Cauchy. This argument does not require differentiability of an envelope.

## F77 | One permanent matching with all subsequential readings at fixed α

Fix α>0. On RH there is one P for which the cluster set of M_P(α) is the whole closed interval from (74.1) to (73.1). In fact it is enough to prescribe just the two endpoints on interlacing subsequences.

At stage j take m_j so large that L_j=64m_j² exceeds all primes used at earlier stages. Choose a matching within 1/j of the desired extremum there. Copy all pairs with both endpoints in (L_j,m_j^(2j)] (start j≥2). Match the remaining endpoints inside that band to distinct unused primes beyond m_j^(2j), and settle the least still-unused prime by one more pair. Continue to obtain a perfect matching. Terms involving p>L_j and q>m_j^(2j) cost o(1) in (71.1) by Cauchy–Schwarz on the two prime tails. To justify transfer of the maxima, the lower evaluation in F71 also works at any sequence of boundary points with h(σ−1/2) bounded and |t|=O(a) provided there is room for the inward displacement. In that range the left branch has distance of order a²h from the right branch, ζ has polynomial upper bound, and the same averaging argument applies. Every maximizing point has h(σ−1/2) bounded by F74 and the absolute tail bound, hence |t|=O(a) by the circle equation. Thus the copied and original maxima differ by o(1).

Finally M_P(α) changes by o(1) between neighboring m. For clarity at a bitlength jump write the disk image with x=σ−1/2 and d=α/h as

    t² ≤ (x−d)(a²/d−x).

On the relevant range |t|=O(a) the smaller solution is x=d(1+t²/a²)+o(1/h) uniformly. Going from m to m+1 preserves this x up to o(1/h) at fixed t, including jumps since the ratio of the a values tends to 1. Changing the cutoff by O(m) changes the diagonal by O(1/m) and the mixed sum by O(1/m) using its smaller endpoint. The derivative estimate of F71 handles the changed x. Transfer the maximum in both directions as above. This proves the vanishing step size, so every intermediate value is approached. The same matching works for any countable list of α's by interlacing stages for each endpoint of each α, with the stage error and tail tending to zero at each fixed α.

## F78 | Unconditional pairing laws by an integer convolution

Keep the paired input d(n)=f_P(n)m^ω(n). Form

    d⁺(n)=Σ_{i₁⋯i_m j=n} d(j),     i_l,j≥1.

Replace d by d⁺ in F76, obtaining Q⁺_±. In the disk maximum use H_{P,m} instead of F_{P,m}, obtaining M⁺_P. Then **unconditionally**

    log Q⁺_± = 2m² M⁺_P(α) + O_α,J(log m).

All pairing laws (73.1), (74.1), (75.1), F77 hold for M⁺ without RH. The convolution uses the same cutoff X and nonnegative integer multiplicities. For each n only its divisors are needed.

Here is the required prime estimate, with a route to it included to separate its dependence from RH. In F66 at heights |t|=O_α(a²h) on p>L the classical prime number theorem with error O(x exp(−c√log x)) in the Chebyshev sum suffices. Indeed the error from partial summation for p^(−2s) is bounded by

    O((1+|s|) ∫_{log L}^∞ exp(−c'√u) du)=o(1)

including endpoints, and the error divided by a F73 cell count is O(t exp(−c'√log L)) at t=√h. The estimates also apply to subintervals. The main integral under u=log p/(2h) is exactly the F66 integral up to an O_α(1/h) lower endpoint adjustment.

For completeness this prime number theorem strength follows by the local disk method of F24. At height T≥3 and 1≤σ≤1.1 it gives

    −Re ζ'/ζ(σ+iT) ≤ C log T − Σ Re(1/(σ+iT−ρ))

with nearby zeros counted with multiplicity. Indeed at center 2+iT the number in radius 1.6 is O(log T) by Jensen at 1.9, the center value bounded below by the Euler product, the maximum polynomial by the integral formula. Remove the zeros within 1.6 by dividing by the corresponding linear factors normalized at the center. On radius 1.8 each inverse factor costs at most 8. The residual is zero-free on radius 1.6 and its log has derivative O(log T) on radius 1.2 by the real-part disk bound. This also gives the complex estimate just to the left of σ=1. Positivity of 3+4cos u+cos(2u) applied to the absolutely converging logarithmic derivative at σ, σ+iT and σ+2iT gives for any nearby zero β+iT

    4/(σ−β) ≤ 3/(σ−1)+C' log T.

Taking σ=1+c₀/log T with small c₀ gives 1−β≫1/log T. The same positivity as σ decreases to 1 excludes zeros on Re s=1 at any fixed nonzero height, by comparing pole coefficients, so compact heights are covered by continuity after removing the pole. Thus in σ≥1−c₁/log(3+|T|) with sufficiently small c₁ the complex log derivative after pole subtraction is O(log²(3+|T|)) up to σ=1.1 by the same local zero count and separation.

For x a half-integer integrate −(ζ'/ζ)(s)x^s/s on 1+1/log x to height H=exp(√log x) in both directions. The truncation error is O(x log² x/H) by summing Λ(n)(x/n)^(1+1/log x) min(1,1/(H|log(x/n)|)) (integration by parts in the Perron kernel), splitting at x/2 and 2x and using the harmonic sum near x. Shift to 1−c₁/log(3+H), retaining residue x. The new vertical costs O(x^(1−c₁/log(3+H)) log³ H) and horizontals O(x log² H/H). Removing prime powers costs O(√x log² x), giving the stated estimate.

Consequently F71 holds unconditionally for H, deleting the reciprocal contribution. F73–75 and F77 now apply directly to the disk maxima, with no change to the pairing arguments. The consecutive and remote coefficient rates also transfer by F66 localization.

For the finite statement the absolute series on Re s≥2 now costs at most ζ(2)^m exp(Cm), so the rational approximation and the exponentially small radial tail of F76 still apply. Moreover at positive real z=r_α, s=1/2+a²h/α, the full function is 1+o(1) by absolute summation. Hence the positive and negative weighted coefficient sums through N differ by O(1). Their total is between exp(m² M⁺_P)−O(1) and (N+1)exp(m² M⁺_P)+O(1) by triangle inequality and Cauchy. It grows exponentially by F74. Squaring each sign separately and comparing ℓ¹ and ℓ² loses only O(log N) in the log. This argument works without the binomial mean for the weighted test.

## F79 | A finite comparison that cancels the matching profile

For F76 and F78 put R_±=Q_±/Q⁺_±. Then uniformly over the same pairing in numerator and denominator,

    |log R_±| = O_α,J(m (log h)²)               on RH,
    log R_± /(2N/a) → 2Θ−1                     off RH.

On RH the last paragraph of F78 applies also to F, giving the same finite loss. The upper disk comparison uses the local disks in F78 (or F24) at heights O_α(a²h), losing O(log h) per zero in log|1/ζ| by distance ≥α/h, with O(log h) zeros. For bounded heights remove the pole and use finitely many local factors, with 1/ζ regular at 1. The opposite direction uses H=ζ^m F on a maximizing point for H. By the F71 absolute tail bound and the uniform positive F74 minimum, such points have σ=1/2+O_α(1/h), hence stay away from 1, and |ζ| is polynomial in h. This costs only O_α(m log h) on that side. Off RH the convolution sum has log O_α,J(m²) by F78 and (71.1), negligible in F76's second normalization.

For example take α=1, J=2. The rational comparison Q_± < 2^(m b) Q⁺_± passes eventually on RH and fails eventually otherwise. The artificial color growth of order m², which can vary with the matching, cancels to an error o(m log m) on RH. Establishing the comparison independently for even one sequence of matchings on infinitely many m remains open.

## F80 | A fixed matching that selects any prescribed height

The high-frequency term of F73 can be used to measure local data on Re s=1/2 **without RH**. Fix τ>0. There is a single matching P_τ for which the H maximum on the F78 disk occurs at

    s=1/2 ± iτ + (α+o(1))/h,      M⁺_{P_τ}(α)→E₁(4α)/8,              (80.1)

where the error is complex and we may take α=1/1024. The location holds for every point attaining the maximum within o(m²) in ordinary log magnitude. In particular the error in height is o(1/h).

Order primes p_i≥5 increasingly. Put θ_i=(1−cos(2τ log p_i))/2. Select endpoints by increments of floor(Σ_{j≤i} θ_j), so the counting error on every consecutive block is ≤2. Pair selected primes consecutively. Pair the remaining primes remotely as in F73. Both lists are infinite by the prime count in fixed log intervals. One can also use any rational θ'_i in [0,1] within 1/p_i² of θ_i, since the counting error remains bounded. For rational τ these choices need only finite rational arithmetic by the atanh series of F19 and the cosine series with Taylor remainder, followed by clipping. To determine pairs internal to a finite prefix in the remote step always choose the least eligible q≥p⁴. If none is within the prefix, mark p external and continue through the prefix. Choices beyond the prefix cannot affect any remaining internal eligibility.

For h(σ−1/2)=α' bounded in the disk, define

    L_{α'}(y)=Re E₁(4α'+4iy).

The H upper log divided by m² is bounded by

    −(3/4)L_{α'}(th) + (1/8)L_{α'}((t−τ)h) + (1/8)L_{α'}((t+τ)h) + o(1).    (80.2)

Indeed consecutive selected pairs contribute half their selected diagonal by the disjoint gap argument F74 after cutting at bounded v, with at most one crossing each endpoint. The discrepancy of their selection changes the full weighted diagonal by O((1+|s|)/L) by summation by parts. Multiply by θ and use the cosine product formula and F78. At t=τ the F71 lower evaluation for H attains W/8+o(1).

To verify separation, at bounded th the first term is at most 3D(α')/2≤3/(2π) by Run 107 FOUR F40a, since D(0+)=Ci(π/2)/2≤1/π. Here W≥log 256−1>4, by integrating exp(−v)≥1−v from 1/256 to 1. Thus W/8>3/(2π). At unbounded |t|h the first term tends to zero, and at most one shifted term can survive. Its largest value requires α'→α and (|t|−τ)h→0 by strict decrease of the untwisted integral and strict cosine loss at every nonzero scaled displacement. Unbounded α' gives negligible upper log by absolute tails. This proves (80.1).

## F81 | Unconditional local value and multiplicity from two finite histories

Use F76 with P_τ, α=1/1024 and J as there, for example J=600000. Let g(s)=(s−1)ζ(s), regular at 1, and let U(s) be a nonzero analytic function of the form

    U(s)=P₀(s)+P₁(s)g(s),

where P₀,P₁ are fixed real rational-coefficient polynomials. Write Q[U] for either sign reading made from H_{P_τ,m}(s) U(s)^m. In particular Q[1]=Q⁺_±. At ρ=1/2+iτ let k be the order of U (zero if nonvanishing), and c=U^(k)(ρ)/k!. Then unconditionally

    (Q[U]/Q[1])^(1/(2m)) = |c| (α/h)^k (1+o(1)).                        (81.1)

In particular use U=g to read a critical-line zero multiplicity by the limit of −log(Q[g]/Q[1])/(2m log h), and its first nonzero Taylor magnitude by rescaling. To recover the complex value of g itself, use U=g, g+1, g+s. If the limiting magnitudes are A₀,A₁,A_s, then

    Re g(ρ)=(A₁²−A₀²−1)/2,
    Im g(ρ)=(A_s²−A₀²−|ρ|²−Re g(ρ))/(2τ).

**Finite input.** Expand U^m by the binomial rule. For the term with j factors of g use d⁺ convolved with j further copies of the constant sequence 1. Multiply the corresponding series by binom(m,j) P₀(s)^(m−j) ((s−1)P₁(s))^j. Use the cutoff and log approximation of F76, s=s(z) exact in these polynomial factors, and truncate formally at N. This uses only the original uncolored histories and integer arithmetic after clearing. The absolute-series estimate on |z|≤1/4 now costs exp(O_U(m log A)), which leaves the F76 coefficient errors exponentially small. On the larger r_(α/2) disk the extra upper log is O_U(m log h) by the integral bound on g. The same estimate holds at positive r_α. Thus both the radial tail and the one-sign log loss in F78 remain valid whenever the new maximum is exponentially large in m².

**Proof.** At any maximizing point for H, (80.1) gives |U|=|c|(α/h)^k(1+o(1)) by Taylor expansion and conjugation. This supplies a lower bound for the product maximum. Conversely any product maximizing point has H within O_U(m log h) of its log maximum by the preceding lower bound and polynomial growth of U. It therefore obeys (80.1) as well, giving the matching upper bound. The two discrete log losses O(log N) are o(m), proving (81.1). This calculation does not require evaluating U at any zero as an input.

## F82 | One extra convolution suffices, including complex derivatives

The power m on U in F81 can be dropped if the two signs are combined and the constant coefficient retained. This also avoids root extraction at large m. For real analytic multipliers V (real symmetry V(conj s)=conj V(s)) regular on Re s>0 with polynomial growth on Re s≥1/2, write

    [V,W]_m=Σ_{j=0}^N (r')^(2j) [z^j](H V) [z^j](H W),
    B_m(V)=[V,1]_m/[1,1]_m.

Here all transforms use s(z), H=H_{P_τ,m}, and the finite rational versions are as in F81 with only one copy of U, or with polynomial products thereof. More generally the formula applies whenever the finite coefficient errors are exponentially small as there. If V has order k and Taylor lead c at ρ, then

    (h/α)^(2k) [V,V]_m/[1,1]_m → |c|²,
    (h/α)^k ( B_m(V) − i B_m((s−1/2)V)/τ ) → c.                     (82.1)

For V=g this needs a single extra divisor convolution over d⁺. The order follows first from log of the norm ratio divided by −2 log h.

**Proof.** By Parseval on r_α, [V,W]_m is the integral of |H|² V conjugate(W) with normalized angular measure, up to negligible errors. Indeed Cauchy at r_(α/2) gives an exponentially small ℓ¹ tail at r_α for each transform. Before the cutoff the log approximation is exponentially accurate on the scale N, and using r' in place of r_α changes weights relatively by O(N exp(−cN)). Cauchy on r_α bounds all weighted coefficients by exp(m² M⁺) times a polynomial in h. The integral of |H|² is ≥exp(2m² M⁺)/(4(N+1)) by the Taylor tail bound and Cauchy–Schwarz at a maximizing point.

The resulting probability measure with density proportional to |H|² puts exponentially small mass outside any fixed scaled neighborhoods |h(s−(1/2±iτ))−α|<ε. Otherwise by the denominator bound a sequence outside would have normalized log magnitude within o(1) of the maximum, contrary to F80. The neighborhoods have equal mass by conjugation. On them (h/α)^k V is within O_V(ε)+o(1) of c or its conjugate. Outside them the polynomial growth costs at most a power of h. Taking ε to zero proves (82.1), including the sign in the imaginary component from Re(ic)=−Im c.

For fixed k one may take V=g^(k) directly, reading all complex derivatives regardless of vanishing. Use the product rule on (s−1)ζ and insert (−l_n)^k, (−l_n)^(k−1) into the extra divisor column only, with the lower power multiplied by k. On the small disk the extra log powers have bounded absolute sums at real part ≥2, so the F81 tail argument applies (use one more unit of real margin if needed). Analytic growth follows from the integral formula for g on a slightly enlarged half-plane and Cauchy. Thus a single selected pairing supplies an entire local Taylor expansion with a fixed number of extra columns for each derivative.

## F83 | Two finite uncolored batches replace the full compensated product

There is also a construction using only raw signed trits of a finite set of pairs, with no color and no convolution in the selecting polynomial. The pair locations perform the frequency selection. Fix τ>0 and for integer n tending to infinity put

    l₀=(2n+1)π/τ,   l₁=(2n+3)π/τ,   M=n⁶,
    a=n²,   d=1/n,    r=(a−d)/(a+d),
    s=1/2+x+it=1/2+a(1+z)/(1−z).

Choose M disjoint pairs in each of the two bins |log p−l_j|≤n^(−12), both arms in the indicated bin. Existence for all large n follows from F78 since the bin width dominates its relative counting error by every fixed power of n. Consecutive pairing of all primes already supplies such subsets. Form

    T_n(s)=∏_{2M pairs}(1−p^(1/2−s)−q^(1/2−s)),
    L(x)=Σ_{j=0,1} log(1+2 exp(−x l_j)).

On |z|=r the probability density proportional to |T_n|² with respect to angular measure concentrates at

    s=1/2 ± iτ + (1+o(1))/n.

Outside each fixed ε-neighborhood in the scaled coordinate n(s−1/2∓iτ) of 1, the joint exterior mass is O_τ,ε(exp(−c_τ,ε n²)). The imaginary sign is equiprobable. This selects the *first* aligned positive frequency, despite infinitely many odd harmonics and a competing peak near zero.

**Proof.** Write x(t) for the smaller solution of t²=(x−d)(a²/d−x). At bounded t it is

    x(t)=d+(t²/n⁵)(1+o(1)).

At t=τ all center phases are π modulo 2π, giving log magnitude M L(x(τ))+o(1). Throughout the circle x≥d and |x+it|≤n⁵. Replacing both arms by their bin centers in each upper bound for the modulus costs at most O(n^(−7)) per factor by the derivative in log p. Thus the log upper bound is M L(x)+o(1), using log of the triangle bound ≥0. Near d, −L'(x) is comparable to n on [d,2d] with constants depending on τ. Hence whenever x≥x(τ)+c/n⁵ there is a log loss ≫_τ,c n² relative to the peak evaluation. In particular points within o(n²) of the maximum obey x≤x(τ)+o(n^(−5)), so |t|≤τ+o(1).

For these points both center radii 2 exp(−x l_j) are bounded above and below by positive constants. Relative to L(x), the log loss per copy in bin j is at least a positive constant times dist(t l_j,π+2πℤ)², up to the same O(n^(−7)) error. This follows by squaring the center modulus and using the sine bound, with the additive perturbation taken before the logarithm. Since M(L(d)−L(x(τ)))=O_τ(n²), each phase distance is O_τ(n^(−2)). Subtracting the two phases gives t within O_τ(n^(−2)) of an integer multiple of τ. Zero is impossible since then t l₀=o(1). Thus every such point satisfies t=±τ+O_τ(n^(−2)). This sequential argument gives a uniform positive multiple of n² as the log gap outside the stated neighborhoods.

To pass from maximum to integral, within angular distance n^(−16) of any maximum all factors stay bounded below and the total log changes by o(1). Indeed |ds/dθ|=O(n⁸) on the circle, each factor derivative in s is O_τ(n), and there are 2n⁶ factors. This proves the mass assertion and shows why retaining the curvature term t²/n⁵ matters.

## F84 | Finite coefficient version and size

Replace H by T_n in F82, r' by r, h/α by n and N by 16n⁹. Both limits (82.1) hold unchanged with these substitutions. On the larger radius (a−d/2)/(a+d/2), the product is bounded by 3^(2M). The radial tail after N at r costs at most

    poly(n) exp((2 log 3−16+o(1))M),

including fixed multipliers of polynomial growth. Thus F83 and Parseval prove the assertion. Each base coefficient is generated by truncating the 2M local factors at N and multiplying, with arm

    p^(−n²) exp(−2n²(log p) z/(1−z)).

The input consists of 4n⁶ prime labels of O_τ(n) bits. Finding the labels by a direct sieve can take exponential work in n. Given those labels the coefficient arithmetic has polynomial bit cost in n. In detail, on |z|≤1/4 use F19 logs with parameter N throughout. Arm errors there are O(n² 2^(−8N)) since Re(s−1/2)≥3n²/5. They remain negligible after multiplication by 2M factors and Cauchy extraction at cost 4^N. For the multiplier g use the F68 eta quotient for j=1 with precision p=64(n²+1)N, center A=n²+1/2 and the present a. Approximate the half-integer powers at center to relative error 2^(−p) by integer square-root bisection. On the small disk their contributions to the error sum are O(2^(−p)) by absolute convergence, and the other bounds of F68 apply. Polynomial bit length follows by the common denominator method there, since even the product over the supplied labels has polynomial total input length. No enumeration of the 3^(2M) signed histories is required.

## F85 | Back to the literal Run 107 square grid, now with one sign

Use Run 107 FOUR F41 exactly, or replace μ by the paired f_P of F41 here. Denote either colored coefficient by d(n), and take k=m³, log X/(m²h)→λ>0. Define

    W(x)=Σ_{n≤x} d(n)(1−n/x)^k,   A_j=X^k W(X/j),
    Z=X^(2k+1),    N_±=Z+Σ_{j=1}^X max(0,±A_j)².

Thus even when using just one sign the comparison involves integers. The following are results for the actual Riesz grid, independently of the Taylor coefficient variants.

* Off RH, log(N_±/Z)/log X→2Θ−1 uniformly over matchings, including fresh ones, and for μ.
* On RH, log(N_±/Z)/m²→Φ(λ) for μ and →2Φ(λ/2) for consecutive pairing.
* On RH for all matchings, limsup log(N_±/Z)/m² ≤ 2 inf_{α>0}(E₁(4α)+αλ).

At X=m^(m²) the original threshold 2^(m²) works for μ and either sign. For consecutive pairing the log rate on RH actually exceeds log 2, so that extension of the threshold fails. The single threshold **3^(m²)** works for all matchings at this same cutoff, for either sign. These statements also apply to the full sum by adding the signs. F86–89 supply the proofs.

## F86 | Recovering the exact off-line energy exponent

Write K=K_k=(1/s)∏_{j≤k}j/(s+j), F=H/ζ^m as before and g=(s−1)ζ. Put Y=X^v for fixed 0<v≤1,

    E(Y)=1+∫₁^Y W(x)² dx/x².

For each fixed δ>0,

    |W(x)|+|x W'(x)| ≤ x^(Θ+δ) X^o(1),    x≥1.                        (86.1)

Indeed invert F K on Re s=Θ+δ, moving from the absolutely convergent line. The H upper log is o(log X) by the F70 split, uniformly in height. The reciprocal factor costs O_δ(m log(2+|t|)) in upper log by the F24 disks or absolute convergence. Beyond |t|=m⁴, K costs at most |s|^(−1)(k/|t|)^k, absorbing even the derivative factor |s|. These bounds apply across the shift. Thus limsup log E(Y)/log Y≤2Θ−1.

Fix a zero ρ=β+iγ with β>1/2 and choose σ₀=1/2+δ<β and arbitrary fixed b>2. Consider the analytic function in this strip

    Y^s exp(s²) [ (s−1)^m H(s)K(s) − g(s)^m ∫₁^Y W(x)x^(−s)dx/x ].

On σ₀ its magnitude is at most Y^(σ₀+o(1))√E(Y) by Cauchy–Schwarz and ∫₁^∞ x^(−2σ₀)dx<∞. The Gaussian absorbs all factors (2+|t|)^O(m) at cost exp(O(m log m)). On b the bracket is g^m times the omitted integral, so the bound is Y^(1+o(1)) by the absolute series at 1+1/h costing ≤ζ(1+1/h)^m. The strip interior is bounded for each m by the same elementary estimates before using cancellation.

On |s−ρ|≤m^(−30) the maximum is at least Y^(β−o(1)). Indeed the first m Taylor coefficients of the bracket are those of (s−1)^m H K. The proof of F70 applies including K with the stripped product, since on this fixed neighborhood K has log magnitude O_ρ(log k) and logarithmic derivative O_ρ(log k) by the finite product. The single-arm case of F67 works identically with at most one stripped factor. Neither the exponential nor Y^s loses more than Y^o(1) there. Three-lines at the maximizing point gives

    β ≤ (b−β)/(b−σ₀) · (σ₀+½ liminf log E(Y)/log Y)
         + (β−σ₀)/(b−σ₀).

Send b to infinity, δ down to zero and β toward Θ. This proves log E(Y)/log Y→2Θ−1. It also handles Θ=1, arbitrary multiplicities and the varying pairings.

## F87 | Positive cancellation forces both signs

For x≥1 use the kernel

    f(x)=floor x−∫₁^x floor u du/u,    1−{x}≤f(x)≤1+log x.

Extend by zero below 1. Its Mellin transform for Re s>1 is (s−1)ζ(s)/s². The displayed bounds follow by inserting u−1≤floor u≤u. Write f_m for its m-fold convolution with measure dx/x. Then

    |(f_m * W)(x)| ≤ x^(1/2+δ) X^o(1)

for any fixed δ>0 by inversion and shifting the product H K ((s−1)/s²)^m, which has no zeta poles. The F86 estimates suffice. Also

    ∫₀^∞ f_m(exp u)² exp(−u) du ≤ exp(O(m)),

by Young's convolution inequality for f(exp u) exp(−u/2), whose L¹ and L² norms are finite.

Suppose Θ>1/2. For any fixed 0<v<1, Y=X^v, F86 yields a point x₀≤Y with |W(x₀)|/√x₀ ≥Y^(Θ−1/2−o(1)), by bounding E by log Y times the maximum squared. The derivative estimate with δ arbitrarily small ensures the same lower rate and sign on a log interval to its left of width Y^(−o(1)). More explicitly the log derivative in the sense d(W(x)/√x)/d log x has sup ≤Y^(Θ−1/2+o(1)) up to Y by taking the infimum of the limsup bounds in (86.1). Use half the ratio of the large value to that bound, capped at 1/100. Let x₁=x₀ exp(m/3). On the indicated interval f_m(x₁/x)≥exp(−O(m log m)): take the first m−1 convolution log arguments in [1/3,1/3+1/(100m)]. The last is also in [0,1/2] and every factor is ≥2−exp(1/2)>0.

Divide the convolution at x₁ by √x₁. The contribution of that sign alone is ≥Y^(Θ−1/2−o(1)), including the weight √(x/x₁). The signed total is ≤Y^(δ+o(1)), strictly smaller in exponent. The other sign must therefore have the same lower bound. Cauchy–Schwarz and the weighted kernel norm show for both signs

    1+∫₁^{Y exp(m/3)} max(0,±W(x))² dx/x² ≥ Y^(2Θ−1−o(1)).

Finally put u=1/x. By (86.1) the total variation and supremum of each squared part on the resulting interval cost ≤Y^(2Θ+o(1)), since Y exp(m/3)=Y^(1+o(1)). The mesh 1/X gives error ≤Y^(2Θ+o(1))/X, negligible relative to the lower bound for v<1. The grid upper bound follows directly from (86.1), summing j^(−2Θ−2δ). Let v increase to 1. This proves the first part of F85. The positive smoothing here controls the two signs without a zero separation condition.

## F88 | Sharp critical rates on the grid

On RH, F71 with absolute tail bound applies at σ=1/2+α/h for all t, using the reciprocal log cost O_α(m log(2+|t|) log h) of Run 107 F40b. For the original μ product the sharp H bound through |t|≤m⁴ is D(α) on dividing the upper log by m², by that same section. For consecutive pairs the corresponding constant is 2D(α) at bounded th, but a disjoint-gap estimate by itself would only cover heights much smaller than m². The following modification of the inversion cutoff avoids that issue.

For any fixed small c>0 one has a negligible Riesz tail beyond |t|=m^(5/2) only if the kernel decay is checked at this smaller height. In fact for k=m³ at t=m^(5/2) the log damping is already of order m^(5/2) by the factors j≤|t|/2. This still leaves a gap for consecutive pairing near t=m². Instead take |t|≤m² h and discard all p≤m² h⁴ in the mixed **quadratic tail** p>L. Their total reciprocal mass is O(log h/h) by partial summation. Above m² h⁴, the disjoint gap replacement in F74 costs o(1) even at |t|=m² h: on bounded v the gap sum is O(h), and |s|h/(m² h⁴)=o(1). At most one crossing pair is lost. The remaining large v tail is arbitrarily small. Thus the consecutive mixed sum is half the diagonal up to o(1), uniformly through m² h. Beyond this height and through m⁴, at least floor(m² h/2) factors of K each have modulus ≤1/2, beating exp(O_α(m²)) and the reciprocal cost. Beyond m⁴ apply F86. This proves, for D₀=D in the original case, 2D for consecutive pairing, or E₁(4α) for the general upper bound,

    |W(x)|+|x W'(x)| ≤ x^(1/2+α/h) exp(m²(D₀(α)+o(1))).

Summing squares on the grid proves the stated upper bounds.

For μ or consecutive pairing let y>0 maximize K(y) of F73. By F71 (or F66 for μ) select σ=1/2+α/h+O(h^(−2)) at t=y/h with |F K_k|=exp(m²(D₀(α)+o(1))). The Mellin integral of W there is absolutely convergent by the preceding estimate with α/2. At the **same real part** the real Mellin integral has exponentially smaller magnitude: the diagonal gives −E₁(4α)/2 and the mixed term is nonpositive. Hence the Mellin integrals of both nonnegative parts at this real σ are ≥exp(m²(D₀(α)−o(1))) by triangle inequality and subtraction.

Put λ'=−D₀'(α), choosing 0<λ'<λ. Restrict both integrals to (λ'−η)m²h≤log x≤(λ'+η)m²h for small fixed η>0. The omitted terms are exponentially smaller by using the pointwise bounds at α+u below and α−u above with small fixed u>0. Their upper exponents divided by m² are D₀(α+u)+u(λ'−η)+o(1) and D₀(α−u)−u(λ'+η)+o(1), both strictly below D₀(α). Cauchy–Schwarz there gives each signed square integral with dx/x² at least

    exp(2m²(D₀(α)+α(λ'−η)−o(1))).

Indeed the remaining factor squared integrates x^(1−2σ) against d log x. Grid transfer now costs o(1) by the variation estimate of F87 with Y=exp((λ'+η)m²h), taking λ'+η<λ. Let η decrease to zero and λ' approach min(λ,−D₀'(0+)) from below, as in F66. This proves Φ(λ) and 2Φ(λ/2) respectively.

## F89 | Threshold separation at λ=1, with exact margin check

For the uniform upper bound take α=1/4. Since 1/(1+t)≤1−min(t,1)/2 for t≥0,

    E₁(1)≤(1+1/e)/(2e),    2(E₁(1)+1/4)< log 3.

For instance e>8/3 and log 3≥1+1/12 by the atanh series. For μ the plateau bound Φ(1)≤Ci(π/2)≤2/π<log 2 suffices.

For consecutive pairing use the lower localization in F88 with α=7/40, u=4α=0.7. The optimizer v of Run 107 F40a is in (1.91,1.93), by opposite signs of u sin v+v cos v there and uniqueness in (π/2,π). Thus 2.03<|u+iv|<2.06 and

    0.48<−D'(α)=2 exp(−u)/|u+iv|<0.5.

This gives admissible λ'=−2D'(α)<1. To bound 2D from below evaluate at w=0.7+1.92i,

    2D(α) ≥ γ_E + log |w| + Re Σ_{j≥1} (−w)^j/(j j!).

This is the usual E₁ expansion, obtained by integrating its derivative and taking the real-axis constant at zero. Use γ_E≥H_1000−log 1001>0.576, log |w|>0.712, and truncate after j=16 with error at most 2(2.1)^17/17!. The resulting lower bound on

    2D(α)+2α·0.48−0.35

is positive (approximately 0.0009293438). Consequently the **full log rate exceeds 0.70**, larger than log 2. This proves the failure for consecutive pairing at the original base 2 even for either sign by itself.

Checks: the installed menu lacks a complex E₁ extremum operation. diag85.py and diag85.log are independent floating diagnostics to locate a convenient rational trial point. The initial attempt to use mpmath found it unavailable, so the diagnostic used the defining series. In margin85_initial.py a preliminary assertion on the unshifted series used −0.105 in place of a bound near −1.105 and failed (partial sum retained in margin85_initial.log). margin85.py corrects the assertion and sharpens the two elementary constant bounds. Its rational operands use positive exponential sums with twice the next term as tail when needed, and the sine and cosine sums through orders 17 and 16 (combined omitted error <0.001). margin85.log records the values. Native GEN5_SIGNED_LOG_COMBINE task FOUR_PAIR_MARGIN compared the indicated rational margin to zero, returned COMPLETED with EXACT_SIGNED_LOG sign 1. Ordinary comparison, no control_outcome. Input and receipt in FOUR_PAIR_MARGIN.json and evidence/FOUR_PAIR_MARGIN.json.

## F90 | Nearly raw integer prefixes

The large Riesz power k=m³ in F85 is unnecessary for the dichotomy. One can keep coefficient weight **exactly one through a fraction 1−2^(−m) of each prefix**. Take b=bitlength(m), l=ceil(m/√b) and D=l·2^m. Write

    B_j=Σ_{n≤X/j} d(n) Σ_{v=0}^l (−1)^v binom(l,v) (D(X−jn)−vX)_+^l,
    Z'=X(l! X^l)²,       N'_±=Z'+Σ_{j=1}^X max(0,±B_j)².

For log X/(m²h)→λ>0 the off-line sign exponents are again 2Θ−1 in units log X. The uniform critical upper bound in F85 still holds, and for μ the exact critical rate is still Φ(λ). In particular at X=m^(m²) this preserves the original base 2 inequality for μ and the uniform base 3 inequality for pairs. The proof below allows any integer l with l/(m/h)→∞ and l≤m, and 2^m can be replaced by any positive integer ≥2 with logarithm O(m). For smaller l the formula still defines an integer sum, but the high-frequency estimate below uses the stated lower growth.

Let U be the sum of l independent uniforms on [0,1/D]. By simplex volume and inclusion-exclusion, B_j/(l!X^l) equals W₀(X/j), where

    W₀(x)=E Σ_{n≤x(1−U)} d(n),    K₀(s)=E(1−U)^s / s.

Thus sites with n≤x(1−l/D) have their original weight and only the last interval is averaged. This probability notation represents exact rational weights. The Mellin multiplier K₀ on Re s>0 satisfies

    |K₀(s)| ≤ |s|^(−1) min(1,(2D/|s|)^l).

Indeed integrate each uniform once to obtain a finite difference of powers with denominator (s+1)⋯(s+l) D^(−l). For the displayed 2^m choice the expectation tends locally uniformly to one. More generally for a bounded replacement ≥2, U concentrates at l/(2D) by its variance O(1/l), so on compact sets the expectation differs by o(1) from (1−l/(2D))^s. In particular the multiplier is regular and bounded away from zero near each fixed off-line ρ and at the critical lower evaluations.

## F91 | Reciprocal estimates needed for the short average

For fixed δ>0 on σ≥Θ+δ the upper log of the reciprocal is O_δ(1+(log(3+|t|))^(1−c_δ)) for some c_δ>0. To see it take the analytic log of (s−1)ζ(s)/(s+1) on Re s>Θ chosen from the right. On Θ+δ/2 it is O_δ(log(3+|t|)) in modulus by the real-part disk estimate with center 2+it, using the integral formula and the bounded center log. On 2 it is bounded. Apply three-lines to this log times exp((s−it)²) with t the target height. This proves the assertion in the strip, and absolute convergence handles the right. For Θ+δ≥2 use absolute convergence directly.

On RH we also need the following bound for each fixed α>0, h=log m, σ≥1/2+α/h. Put R=log(3+|t|), H=log R. For large |t|,

    log⁺ |1/ζ(σ+it)| ≪ (R/H)(1+log⁺(4h/(αH))).              (91.1)

Here are details using the smoothed logarithmic derivative, following the scale suggested by THREE's peer notes at 4654 and 4955 seconds (the two Selberg and integration steps). At large |t| let a₀=4/H, s=1/2+d+it and

    F(d)=Σ_ρ d/(d²+(γ−t)²)

over nontrivial zeros counted with multiplicity. The local disk estimates of F78 give F(d)=Re(ζ'/ζ)(s)+O(R) for 0<d≤3/2. Use local divisor radius 1.8 instead of 1.6, with outer radii 1.85 and 1.95 and derivative bound inside 1.77. Zeros beyond this local disk cost O(R) by the O(log(3+|t|)) count per unit interval, obtained by covering with the same disks. For d≥a₀ we claim

    |ζ'/ζ(s)| ≤ C R exp(−(d−a₀)H)
               + (exp(−dH)+exp(−2dH)) F(d)/(d H) + O(R exp(−(d+1/4)H)/H + (1+H)√R + 1).

To see this integrate −ζ'/ζ(s+w) against (R^(2w)−R^w)/(H w²) on Re w=2 and shift to Re(s+w)=1/4. The initial integral is the Λ sum through R² with weights one through R and then log(R²/n)/H, by the elementary positive-part Perron kernel. At d=a₀ its absolute sum is O(R) by Chebyshev. For d>a₀ the terms below R need a separate bound: through R they are O((1+H)√R) uniformly, and above R they gain exp(−(d−a₀)H). The resulting lower-range term integrates to o(R/H). The pole at 1 costs O(1) since |t| is large, the residue at w=0 gives the desired derivative, and the zero residues give the displayed F term. On Re(s+w)=1/4 the derivative is O(log(3+|Im(s+w)|)) by the same local disks and fixed separation on RH, giving the indicated vertical bound. For the horizontal limits choose heights at distance ≫1/log(height) from nearby zero ordinates using the unit count, so the O(log²(height)) derivative there is absorbed by w^(−2).

The coefficient of F is <1/10 for d≥a₀. Hence F(d)=O(R) there, and integration of the derivative bound including the lower terms from a₀ to 3/2 costs O(R/H). For d<a₀ use F(d)≤(a₀/d)F(a₀) termwise and integrate the real derivative down from a₀. This proves (91.1). At bounded heights the reciprocal costs O_α(1+log h) in upper log by local factorization.

## F92 | High frequencies and proof of F90

Take T=exp(Cm) with fixed C large enough that log T≥2 log(2D) eventually. For |t|≥T the reciprocal upper log multiplied by m is O_α((m/h)log |t|) on the critical shift by (91.1), or o_δ((m/h)log |t|) on the fixed off-line shift by F91. Thus the kernel contributes net damping at least |t|^(−l/3) there, after including the reciprocal and one log derivative of W₀ (factor s). The remaining H has the same absolute upper bounds as before. Through T the reciprocal costs o(m²) in log on the critical shift. Indeed for R≥√m use H≥h/2 in (91.1) (here H means log R), and for smaller R use the crude local disk bound. The off-line shift costs o(log X). Even integrating the derivative absolutely through T costs only O(m) additional log. These estimates justify the shifts, (86.1) and the uniform upper bound on RH, as well as the positive smoothing argument F87. All lower-jet arguments transfer by F90.

For the sharp μ upper bound use the following enlargement of Run 107 F40b. For Y≥m² h^12, |t|≤T, on RH,

    Σ_{p≤Y} p^(−2it)=∫₂^Y u^(−2it) du/log u
                       + O(√Y (log Y)^3 (m+log Y)).

For the Λ sum use truncated Perron with height between Y² and 2Y² at distance ≥1 from |2t|, initial line 1+1/log Y and half-integer cutoff. Shift to 1/2+1/log Y. On the new line the local disks give O((m+log Y) log Y) for the logarithmic derivative, since the argument height is at most 2T+2Y² and its distance from zeros is ≥1/log Y. Horizontal edges have the same bound, and the kernel costs another O(log Y) on integration. If the pole is outside, its omitted main term is O(1/Y). Truncation follows by the F78 harmonic estimate uniformly in twist. The same proof works for every lower cutoff 2≤v≤Y with that height, the real shift unchanged and initial line 1+1/log v, giving error O(√v (log Y)^3 (m+log Y)). When the initial line exceeds 2 use the absolutely convergent bound there. Prime powers and division by log use partial summation as in Run 107 F40b.

Consequently partial summation against p^(−1−2α/h) gives o(1) error above m² h^12, since (log(m² h^12))³(m+log(m² h^12))/(m h⁶)→0. The strip of primes between m² and m² h^12 costs O(log h/h). Hence the sharp D(α) diagonal bound holds through T. Above T use the absolute tail bound for H and the damping just proved only when its integrated exponent suffices. At log T=Cm that damping alone is of size l m, which can be o(m²). To cover the full transition, apply the same twisted argument through **T₁=exp(m h)**, replacing m by m h in the error term (still o(1) after partial summation). On T<|t|≤T₁ retain the |t|^(−l/3) net damping. Beyond T₁ it absorbs exp(O_α(m²)) since l h/m→∞. This proves the sharp upper estimate. F88's two sign lower argument transfers unchanged, completing F90.

## F93 | Exactly what a fully raw uniform estimate asks for

Here is a reciprocal characterization with a **finite** cutoff and no transition weights at all. Write b=bitlength(m), Y=2^(m² b²), and let

    S_m(j)=Σ_{n≤j} d(n),    d(n)=μ(n)m^ω(n) or f_P(n)m^ω(n),
    E_m(A)=1+Σ_{j=1}^Y max(0,±S_m(j))² / (j(j+1) 2^floor(A floor(log₂ j)/b)).

A and C below are fixed positive integers. Either one sign can be used. The following assertions are equivalent.

1. For some A,C at every sufficiently large m one can choose a matching and a sign with E_m(A)≤2^(C m²). The unpaired case may also be chosen.
2. For some A,C at every sufficiently large m the same estimate holds simultaneously for all pairings, the unpaired case and both signs.
3. RH holds and for some c>0 at all sufficiently large |t|,

       log⁺ |1/ζ(σ+it)| ≪ √log |t|     uniformly for σ≥1/2+c/log log |t|.    (93.1)

This is a characterization of this particular stronger raw estimate. In F90 each cutoff admits a short final average and needs only RH. No claim that (93.1) follows from RH is made. The additional factor b in the logarithm of Y compared with the original square grid pays for iteration in F97.

Put σ₀=1/2+A/(2b) and extend S_m(x) constantly on integer steps. The displayed finite sum minus one is comparable with the integral of the squared part against x^(−2σ₀) dx/x from 1 to Y+1, by integration over unit cells, with constants bounded for fixed A. Indeed j(j+1) is the exact inverse integral of x^(−2) over that cell, and the dyadic weight compares to x^(−A/b). All operations in the finite test can be cleared to integers.

## F94 | Sufficiency of the reciprocal estimate

On RH, at σ≥σ₀ one has log|H|≤O_A(m²) by F71's absolute estimate, uniformly over pairings and heights. Take A sufficiently large in terms of c so that σ₀≥1/2+c/log log |t| for |t|≥exp(m). Then on these heights the reciprocal contributes at most C₁ m √log |t| to the upper log of F. Below them it contributes o(m²) by F91. Hence uniformly on the vertical lines from σ₀ to 2,

    |F(s)/s| ≤ exp(O_A(m²))(1+|t|)^(−3/4)

by completing the square. The inverse on 2 is exp(−2u)S_m(exp u) in the Fourier variable u. Moving to σ₀ gives exp(−σ₀u)S_m(exp u) in L², for instance first against smooth compactly supported test functions whose transforms decay rapidly across the strip. Plancherel now bounds even the full integral through infinity by exp(O_A(m²)). This proves assertion 2.

## F95 | Recovering the unsigned first moment from a single sign

Suppose assertion 1 holds and take the chosen inputs. With Y₀=√Y,

    ∫₁^{Y₀} |S_m(x)| x^(−σ₀) dx/x ≤ exp(C₂ m²).                (95.1)

No RH is needed for this step. The chosen sign satisfies the estimate even through Y by Cauchy–Schwarz. Convolve the full signed prefix with the positive kernel f_m of F87. Its transform is H(s)((s−1)/s²)^m/s. On σ₀ it has L¹ norm ≤exp(O_A(m²)) for large m by the absolute H upper estimate in F78 and decay at infinity. The same estimate holds across the shift from 2. Therefore |(f_m*S_m)(x)|≤exp(O_A(m²))x^σ₀ by inversion. The convolution is continuous on the log axis. Integrate against x^(−σ₀) dx/x through Y. The chosen nonnegative part after convolution costs at most the original bound times (∫ f(x)x^(−σ₀) dx/x)^m≤exp(O(m)), as a multiplicative factor. The opposite part therefore has an integrated bound exp(O(m²)) as well. Each nonnegative input through Y₀ contributes at least exp(−O(m)) times its weighted integral, restricting all m kernel variables to [1,3/2] whose products are ≤√Y for large m. This proves (95.1), even with sign varying in m.

## F96 | The finite raw hypothesis excludes off-line zeros

Apply the strip argument of F86 with Y₀ in place of Y, the raw multiplier 1/s instead of K, and left boundary σ₀. The integral in the residual now uses S_m. It is bounded on that boundary by (95.1). The H upper bound is exp(O_A(m²)), the Gaussian absorbs g^m, and both log losses are o(log Y₀). The right boundary at any fixed b'>2 still gives Y₀^(1+o(1)) by absolute summation. At a fixed off-line zero the F70 jet evaluation applies with 1/s, so

    β ≤ [(b'−β)/2 + (β−1/2)]/(b'−1/2).

Letting b' tend to infinity contradicts β>1/2. This recovers RH from assertion 1 without using (93.1).

## F97 | From finite prefixes to the square-root reciprocal bound

We now know RH. Fix large T>0, put R=log T, H₀=log R and work on heights near T. In this section H(s) still denotes the compensated product. From F91 and the local disks,

    log⁺|1/ζ|≤C₃ R,     |ζ'/ζ|≤C₃ R H₀

for σ≥1/2+1/H₀, |t−T|≤T/2. The derivative estimate uses O(R) local zeros at separation ≥1/H₀ and absolute convergence on σ≥2. Constants below are independent of T and of the chosen arithmetic inputs.

Start with B=C₃ R (enlarge C₃ to ≥1) and a=1/2+C₄/H₀ with C₄ sufficiently large depending on A. Maintain an upper bound B for log⁺|1/ζ| on σ≥a and a height interval centered at T. Each step, while B≥K√R, will halve B, reduce the interval on each side by R² and increase a by D₀/H₀², where K,D₀ are fixed sufficiently large. At most 2H₀ steps suffice, so the total increase is O(1/H₀) and the remaining interval contains T. To prove a step choose m=floor(κ B) for a fixed small κ>0. Then eventually H₀/3≤log m≤2H₀ and σ₀≤a by choice of C₄. Assertion 1 provides the sign and support for this m. Assume a+D₀/H₀²≤σ≤2 and |t−T| is inside the reduced interval.

**Smoothed Perron at the target.** For s=σ+it put V=Y^(1/4) and integrate

    (F(s+w)/(s+w)) V^w exp(w²)/w

up the line Re w=2 with factor 1/(2πi). By absolute convergence this is the integral of S_m(x)x^(−s) dx/x times the smoothed step Ψ(log(V/x)), where Ψ' is exp(−u²/4)/(2√π), Ψ(−∞)=0. This follows by differentiating the Gaussian integral and moving to the right for negative arguments. Through Y₀ its modulus is ≤exp(C₂m²) by (95.1). Beyond Y₀ the Gaussian dominates the absolute bound |S_m(x)|≤x² exp(O(m)), since log(x/V)≥(log x)/2 there. This costs o(1).

Shift to Re w=a−σ and take the residue F(s)/s. There are no other poles, by RH. On |Im w|≤R² the new integral costs at most

    O(H₀²) exp(C₅ m² + mB − (D₀/H₀²) log V)

by the absolute H bound at σ≥σ₀. Beyond R² the Gaussian absorbs the cost O(m log(3+|t+Im w|) log(2+H₀)) in upper log from the reciprocal by local disks, as m=O(R). The same bound permits the horizontal limits. Since log V≥c₅ m² H₀² for an absolute c₅>0 and mB≤2m²/κ, choosing D₀ large in terms of κ makes the new integral o(1). We obtain

    log |F(s)| ≤ C₆ m² + 2R,                              (97.1)

where C₆ depends on the assumed arithmetic bounds and A, independently of κ,K,D₀. The argument works also through σ=2+1/10.

**Avoiding local zeros at high ordinates.** Within [σ,σ+m^(−6)] choose σ' with log |H(σ'+it)|≥−C₇m². For the small pairs p≤64m² apply the three-point argument F71 on this shorter interval. The mean negative loss per pair is O(log m), so their total is O(m²) by prime counting. A single-arm numerator satisfies the same shift estimate (take any second shift factor). The denominator terms are bounded in absolute log by O(m²), and the grouped larger pairs cost O(m²) by absolute quadratic summation. Thus (97.1) at σ' and the derivative bound back to σ imply

    log⁺ |1/ζ(σ+it)| ≤ (C₆+C₇)m + 2R/m + o(1).

Choose κ so small that the first term is ≤B/8, then K large so the second is ≤B/8 whenever B≥K√R. Finally choose D₀ as above. The case σ>2 follows from absolute convergence. This proves the halving step and therefore (93.1), including negative heights by conjugation. There is no bound on the reciprocal at large heights built into assertion 1. The finite length log Y of order m²(log m)² permits a cost O(1/(log R)²) in real part per step even when the initial reciprocal bound is much larger than √R.

## F98 | A positive kernel for reducing the reciprocal constant

The following one-sided observation is useful for the sharp order of smoothing. Put R=log t, H₀=log R at large positive t. Suppose RH and

    −log |ζ(σ+it)| ≤ C G(R)    for σ≥1/2+c/H₀,

where √R≤G(R)≤R and G(2R)≤2G(R), with G increasing. For any ε>0 we may replace C by ε on making c a larger fixed constant. This does not require the opposite sign bound for log |ζ| at the stated scale.

Take σ₁=1/2+(c+1)/H₀, λ=H₀/10, d≥D/H₀ with σ₁+d≤3/2. Use the kernel

    K(u)= d (1+cos(λu)) / (π (u²+d²)(1+cosh(λd))).

It is nonnegative on the real axis and its integral is exp(−λd) by the Poisson transform (or at most 4 exp(−λd) by inspection). Integrate K(u) times −log ζ(σ₁+i(t+u)) over −t/2≤u≤t/2 and move the contour down to Im u=σ₁−2. Choose the branch from Re s=2, analytic throughout the rectangle on RH. The kernel pole at −id has residue −1/(2πi), so the original integral equals −log ζ(σ₁+d+it) plus the moved integral and endpoint errors. The moved integral costs O(R^.2) by the bounded Euler log and distance ≥1/2 from the pole. The end segments cost o(1) by the disk bound O(R H₀) for the analytic log there (also obtained by integrating the local derivative bound). On the original segment the real part of the integrand is ≤2C G(R) K(u). This gives the claim on choosing D large, with the remaining σ≥3/2 handled by absolute convergence. The same estimate holds at negative heights.

## F99 | A continuum of exact smoothing requirements

Let U be continuous strictly increasing on [1,∞), with U(1)=1, U(x)/x nondecreasing and U(x)/x² nonincreasing. Thus x≤U(x)≤x². Write G for its inverse. Use the same integer Y,A,C and weighted sign sum as F93, replacing S_m(j) in it by either of these readings:

* Riesz: Σ_{n≤j} d(n)(1−n/j)^k, with k=ceil(m²/U(m)).
* Short final average: the F90 prefix W₀(j) with l=m and D=m·2^floor(U(m)).

Then both assertions 1 and 2 in F93, for either reading, are equivalent to RH together with

    log⁺ |1/ζ(σ+it)| = O(G(log |t|))    for σ≥1/2+c/log log |t|              (99.1)

for some c>0. Only the rounded parameters are needed for a finite test. No integral over unidentified sign changes is an input.

Examples, with harmless bounded initial adjustments to U, are

| U(m) | Riesz order, up to rounding | final fraction averaged in the other test | required scale at R=log t |
|---|---:|---:|---:|
| m | m | 2^(−m) | R |
| m (log m)^d, d>0 | m/(log m)^d | 2^(−floor(U(m))) | R/(log R)^d |
| m^a, 1<a<2 | m^(2−a) | 2^(−floor(U(m))) | R^(1/a) |
| m² | 1 | 2^(−m²) | √R |

In particular a single integral of the raw prefix (Riesz order one) has exactly the F93 requirement. At d=1 the reciprocal scale is available on RH by F91. This identifies an order m/log m giving the RH equivalence, with no divergent extra multiplier on that order for the weighted test. For d>1 equation (99.1) states the additional estimate to be derived. The table gives equivalences and does not assert a lower bound excluding any of those estimates.

### Passing between real x and samples

Let V be either reading. On j≤x≤j+1 the weight for each n changes by at most (k+D)/j, interpreting the unused parameter as zero, because the short average has density ≤D by convolution and the Riesz weight is Lipschitz with constant k. At an entering endpoint the weight is zero. The absolute coefficient sum to j+1 is ≤(j+1)^(5/4) ζ(5/4)^m. Hence |V(x)−V(j)|≤exp(O(m²)) j^(1/4). Squaring and integrating the difference against x^(−2σ₀) dx/x costs exp(O(m²)) even through infinity. The same applies after taking either part by the Lipschitz property. Thus upper bounds exp(O(m²)) transfer in both directions between the integer test and the real integral, allowing the unspecified constant C to increase. The raw case already has exact constant steps.

### Sufficiency

On σ≥σ₀=1/2+A/(2b) choose A large, so the reciprocal log through log |t|≤m contributes O(m²) after multiplication by m as in F94. For R=log |t|≥m use F98 with ε=1/16 and A large enough. For m≤R≤U(m) we have G(R)≤m. Beyond U(m), G(R)/R is nonincreasing, giving

    m ε G(R) ≤ ε m² R/U(m) ≤ ε k R.

The Riesz factor apart from 1/s costs at most (k/|t|)^k, giving damping exp(−kR/2) in this region. For the short average the same bound on the reciprocal through 4U(m) costs O(m²), and beyond that the factor apart from 1/s costs at most (2D/|t|)^m≤exp(−mR/2). In either case the product transform has modulus ≤exp(O(m²))/(1+|t|) throughout the strip, by the absolute H estimate. Apply Plancherel as in F94. This proves the simultaneous upper bound.

### Necessity

F95 applies with the multiplier K_k or K₀ in place of 1/s, since on all the lines used there its magnitude is ≤1/|s|. F96 still applies: the Riesz multiplier has a log loss O_ρ(log m) on the fixed circle and its logarithmic derivative is O_ρ(log m), while the short multiplier converges locally to 1/s. Thus RH follows.

In F97 start the same iteration, stopping at B<K G(R). Since G(R)≥√R, all the choices of real parts and the Gaussian Perron argument still work, with F(s)/s replaced by the appropriate transform F(s)K(s). Take K in the stopping condition sufficiently large depending on κ so that m≥4G(R) when a step is needed. Then U(m)≥4R. On the target heights, log |t|=R+O(1), and likewise after the F97 real displacement. The Riesz multiplier loses at most

    −log |K_k(s)| ≤ (k+1)(R+O(1)) ≤ O(m²),

since k≤m²/U(m)+1. For the short multiplier |E(1−U_random)^s−1| is o(1) by |s|·2^(−floor(U(m)))=o(1), using U_random for the sum of uniforms. The loss on division is thus O(m²) in both cases with absolute constants. F97's last step now bounds the reciprocal log by C₈ m+o(1), with C₈ independent of κ. Choose κ small, then the stopping constant large, then the shift constant as in F97. At most 2H₀ steps suffice. This proves (99.1).

## F100 | Finite readings of the extremal reciprocal constant

For this result use μ. Define on RH

    Λ(α)=limsup_{t→∞} (log log t)/(log t) · log⁺ |1/ζ(1/2+α/(log log t)+it)|,   α>0.

It is finite by F91. Keep h=log m, b=bitlength(m), Y=2^(m² b²). Use

    E_±(V)=1+Σ_{j=1}^Y max(0,±V(j))² j^(−2−2α/h).

The results below are unchanged with rational dyadic weights as specified in F105. All cutoffs may be rounded as indicated. Put λ>0, D₁=m ceil(exp(λ m h)), D₂=ceil(exp(m√h)). For independent uniforms U_i on [0,1/D₁] and V_i on [0,1/D₂], put U=Σ_{i=1}^m U_i and use the two finite readings

    A(x)=E S_m(x(1−U)),
    B(x)=Σ_{j=0}^m (−1)^j binom(m,j) E S_m(x(1−U−Σ_{i=1}^j V_i)).

All arguments are positive for sufficiently large m. B is a difference of averages of the same prefix. Simplex inclusion-exclusion as in F90, with the appropriate side lengths, makes their weights rational at every integer input.

On RH, for **either sign**,

    limsup log E_±(A)/(2m²) = max(D(α),λΛ(α)),
    limsup log E_±(B)/(2m²) = λΛ(α).                                  (100.1)

Here D(α) is the prime saddle from F66, unrelated to the width parameters D₁,D₂. Thus the latter reading separates the extremal reciprocal constant from the low-frequency peak. No positive lower bound for Λ is assumed. Off RH both readings instead satisfy

    lim log E_±(V)/log Y = 2Θ−1.                                     (100.2)

A third reading is the F85 Riesz prefix with k=ceil(κ m/h), κ>0. On RH its log E_±/(2m²) tends to D(α) if κ>Λ(α), and has infinite limsup if κ<Λ(α). Off RH it satisfies (100.2). These alternatives locate the infimum order constant separating the two behaviors. They need no assertion at equality.

## F101 | Uniform use of the moving-height constant

On RH, for R=log t large, H₀=log R, one has

    sup_{σ≥1/2+α/H₀} log⁺ |1/ζ(σ+it)| ≤ (Λ(α)+o(1)) R/H₀.              (101.1)

Indeed in F98 take σ₁=1/2+α/H₀. On the base segment at heights t' within t/2 of t the varying line differs by O_α(1/(R H₀²)), which costs O_α(1/H₀) in log by the local derivative bound. Also (log t')/log log t'=(1+o(1))R/H₀ uniformly. The exact kernel mass exp(−λd) is at most one even at arbitrarily small positive displacement. The other errors there are o(R/H₀). This proves (101.1). In particular Λ(α+v)≤exp(−v/10)Λ(α) for fixed v>0. It is locally Lipschitz as well: F91 gives F(d)=O_α(R) for d≥α/H₀ through 3/2, with F there the sum over zeros. Therefore the real log derivative is O_α(R), and changing the parameter in a compact positive interval costs at most its difference times a fixed constant after normalization.

At σ=1/2+α/h and R≥m one may apply (101.1) since H₀≥h. At R≤m the reciprocal contributes only o(m²) after multiplication by m by F91. Conversely if Λ(α)>0 take any sequence of heights approaching its limsup and choose integers m with R∼v m h for any prescribed fixed v>0 (adjacent m log m ratios tend to one). Then H₀=h+O_v(log h), so the derivative bound just proved gives at σ=1/2+α/h

    m log |1/ζ(σ+it)| /m² → v Λ(α).                                 (101.2)

This still holds throughout real displacements of height ≤m^(−6) by the complex local derivative bound O_α(R H₀).

## F102 | The diagonal and the three multipliers

At σ=1/2+α/h and |t|≤exp(m h²) the upper log of H_m divided by m² is at most

    −½ Re E₁(4α+4ith)+o(1).

F92's proof still applies with m h² in the twist error, since h³·m h²/(m h⁶)→0. At any prescribed such height, changing t by at most m^(−6) if necessary gives equality up to o(1). In fact for p≤64m² only p within a fixed factor of P=m^(1/σ) need care in lower bounds on |1−mp^(−s)|. Except for one closest prime, the j-th closest in this range has radial separation ≫j/m² (index j from one after the exception), by integer spacing. Summing log(Cm²/j) to O(m²/h) costs O(m² log h/h). At the one exception move the height if needed so the phase distance from 2πℤ is at least c m^(−6) log p, possible on that interval. The remaining factors below the split cost O(m²/h) in negative log by the linear prime estimates. This proves the lower statement. For larger heights the absolute log upper bound O_α(m²) suffices.

Write K_V(s) for the Mellin multiplier, so the transform is F_m(s)K_V(s). For A, sK_A=E(1−U)^s. For B, sK_B is the same signed combination of expected powers as in F100, with prefix S_m(xw) replaced by w^s. In all cases bounds below apply in 1/2≤σ≤2. Repeated integrations give

    |sK_A|, |sK_B| ≤ 2^m min(1,(2D₁/|s|)^m).

For B there are two additional estimates:

* For |t|≤exp(m√h/2), |sK_B|≤exp(−(1/2+o(1))m²√h). Indeed for fixed U the binomial expansion represents the iterated difference with m independent shifts V_i. Integrating the m-th derivative gives a bound (|s|+m)^m D₂^(−m) (1−m/D₁−m/D₂)^(−m).
* When log |t|∼v m h for fixed 0<v<λ, both sK_A and sK_B tend to one. For A use |s|m/D₁=o(1). For B the extra terms have sum of moduli ≤(1+2D₂/|s|)^m−1 by integrating each added uniform once.

For the Riesz prefix, with log |t|∼v m h, v>0,

    log|sK_k(s)|/m² → −κv

by its product formula. On compact sets in Re s>0 it costs only O(log m) in log, and |sK_k|≤1 everywhere in the strip.

## F103 | Critical upper and lower estimates for the extremal test

Use σ=1/2+α/h. In all finite norms the replacement of samples by integrals through Y+1 as in F99 has squared difference exp(o(m²)) here, because binomial cost is ≤2^m and log D_i=O(mh). Such errors do not affect any strictly positive rate, and the added one handles zero rates.

**Upper bounds.** Use the full Plancherel integral of |F_m K_V|², justified as in F94 by the estimates below uniformly to the right with the absolute H bound. For log |t|≤m the D(α) upper bound applies, with o(m²) reciprocal cost, and B is negligible by its difference estimate. For m≤R=log |t|≤(λ+ε)m h the diagonal is o(m²) in upper log and the reciprocal costs at most (λ+ε)(Λ(α)+o(1))m² by F101. The 2^m factor costs o(m²), and the 1/|s|² in the integral is integrable. For R>(λ+ε)m h the D₁ damping is at least exp(−c_ε m R), absorbing the reciprocal O_α(mR/h) and the absolute H upper log O_α(m²). Send ε down to zero.

For Riesz with κ>Λ, on R≥m the net log cost from reciprocal and sK_k is at most −c m R/h for some c>0, since k log k=o(m²/h). Through R=m h² the diagonal is o(m²) in upper log. Beyond that, net damping absorbs the absolute H estimate. This proves the upper bounds.

**Lower transfer without assuming a tail estimate for the tested norm.** Use the Gaussian step Ψ of F97 with V there replaced by Y^(1/2). At each height |t| with log(3+|t|)≤C m h, C fixed,

    ∫₁^Y V(x) x^(−s) Ψ(log(√Y/x)) dx/x = F_m(s) K_V(s) + o(1).       (103.1)

Indeed use F97's shift to Re(s+w)=1/2+α/(2h). On |Im w|≤m⁴ the product costs exp(O_α,C(m²)) by F91 and the absolute H and multiplier bounds, while the shift saves exp(−Ω_α(m²h)). The Gaussian absorbs the rest by local disks. Truncating the x integral at Y costs o(1) from the absolute prefix bound 2^m x² exp(O(m)). This proves (103.1) even for κ below the transition.

At t=0 the right-hand product has upper log ≤−m² E₁(4α)/2+o(m²) by F102. At the F66 maximizing low height, A and the Riesz reading attain positive log rate D(α). At the high heights of (101.2) use F102's slight adjustment, obtaining rate vΛ(α) for A and B when v<λ, or v(Λ(α)−κ) for Riesz. In these statements log |s|=O(mh)=o(m²). Whenever the rate is positive, (103.1) at this height gives an absolute first moment of at least that exponential size. The same identity at zero gives a negligible signed first moment. Both signs therefore have that lower rate separately because Ψ is nonnegative. Cauchy–Schwarz costs only √log Y in passing to each weighted norm. Take v up to λ for A,B, or arbitrarily large for κ<Λ. This proves (100.1) and the Riesz assertions, including the zero case of Λ by the additive one.

## F104 | Off-line proof for the extremal test

On the F86 fixed shift σ=Θ+δ, the upper bound (86.1) holds for each reading with X replaced by Y. For A,B use F90–92 with log D₁=O(mh), log cutoff Cm h in height and the binomial cost 2^m. F91 gives m(mh)^(1−c_δ)=o(m²) there, and at higher frequencies the short average damping dominates. For Riesz use the same cutoff with damping k log(|t|/k) and k∼κm/h. This proves the upper limit 2Θ−1 after summation and δ down to zero.

For the reverse let E denote either signed norm with additive one through Y, or its integral version. The proof of F95 gives

    ∫₁^{Y'} |V(x)| x^(−σ) dx/x ≤ exp(O_α(m²)) √E,

where σ=1/2+α/h and Y'=Y^(1−ε) for any fixed 0<ε<1. Indeed (3/2)^m<Y^ε and σ stays in a bounded interval with positive lower endpoint. The positive convolution argument applies to signed B itself since it uses only the transform bound for the total convolution and positivity of f_m. Now apply F86's three-lines argument with Y', using this first moment on the left. The log loss O(m²) is o(log Y).

For the fixed-zero jet at ρ the only new issue is that B greatly suppresses low frequencies. In a fixed small neighborhood of ρ its multiplier satisfies

    sK_B(s)=s(s−1)⋯(s−m+1)(2D₂)^(−m)(1+o(1)).

Indeed the iterated derivative integral in F102 has factor (1−U−Σ v_i)^(s−m)=1+o(1) uniformly over 0≤v_i≤V_i. Integrating leaves E∏V_i=(2D₂)^(−m). The relative estimate is analytic after factoring, so it also controls the derivative on a smaller disk. The falling product has no zero there as Im ρ≠0. Thus the loss in log magnitude is O(m²√h)=o(log Y) and logarithmic derivative is polynomially bounded, enough for F70. A and K_k satisfy the same requirements by the earlier compact estimates. Sending the right boundary to infinity, β to Θ and ε down to zero gives the lower exponent 2Θ−1, proving (100.2).

## F105 | Entirely rational weights for F100

For each cell j take e=floor(log₂ j) and weight j^(−2) 2^(−floor(2αe/h')). Here h' is the F19 approximation with parameter m, and α may be any fixed positive rational. The log discrepancy from j^(−2−2α/h) is bounded independently of j≤Y because log Y=O(m²h²) and |h−h'|≤2·2^(−8m). The resulting constant factors disappear in every limit. For rational λ choose D₁=m·2^floor(λm h'/l₂) with l₂ the F19 log of 2 at the same precision and D₂=2^floor(m√b). The second replacement changes the constant of m√h, which is immaterial: its log is still asymptotically √(log 2) m√h, greater than (3/4)m√h. In F102 use 1/4 instead of 1/2 in the decay exponent for the difference bound. In F104 it still costs o(log Y). The Riesz order may likewise use h' and any fixed rational κ. The readings require neither the maximizing heights nor values of the analytic functions as supplied operands.

## F106 | Scale limits of the reciprocal logarithm

Assume RH through F110. Let T→∞, R=log T, H₀=log R, and use the physical ordinates of all nontrivial zeros with multiplicity. For Re z>0 define

    s_T(z)=1/2+iT+z/H₀,
    L_T(z)=−(H₀/R) log ζ(s_T(z)),   P_T(z)=1−2L_T'(z),
    μ_T=(H₀/R) Σ_γ δ_{H₀(γ−T)}.

Use the analytic log continued from the right in the upper half-plane. Every sequence has a subsequence with locally uniform analytic limits L,P and a vague measure limit μ. They satisfy

    P=1−2L',   Re P(x+iy)=2∫ x/(x²+(y−v)²) dμ(v),
    L(x+iy)→0 uniformly in y as x→∞.                              (106.1)

The measure μ determines both analytic limits. A fixed shift T↦T+y/H₀ translates the limiting functions by iy and the measures by −y.

**Compactness.** The completed logarithmic derivative as in F39 and Stirling give

    Re ζ'/ζ(1/2+d+it)=Σ_γ d/(d²+(t−γ)²) − (log(t/(2π)))/2 + O(1)

uniformly at large heights for 0<d≤3/2. By F91 on d=1/H₀ each unit μ_T interval in |v|≤T H₀/2 has bounded mass. For more remote v the unit count in unscaled ordinates is O(log(3+|γ|)) by F78. Thus the tails against (1+v²)^(−1) are uniformly negligible as T→∞ then the tail cutoff grows. This proves compactness of the measures and the formula for Re P in any joint limit.

At d≥4/H₀ on compact scaled ranges the complex derivative is O(R) by F91. Down to d≥a/H₀ for fixed a>0, subtract the local disk derivative at 4/H₀ at the same height. Each nearby zero costs at most C_a H₀/(1+v²) in this difference, with v measured from that height. The sum costs O_a(R), including the regular derivative errors, by the measure bound. The integral estimate in F91 gives the **complex** log O(R/H₀) at 4/H₀ by integration from 2. Hence L_T and P_T are locally bounded and admit analytic subsequential limits. These estimates are independent of each fixed scaled height y in the limit. To see uniform decay of L at infinity integrate the F91 estimate starting at d=x/H₀ with fixed x≥4. The prime term above R gains exp(−(x−4)), the lower prime contribution is o(R/H₀) after integration, and the zero and vertical terms give O(exp(−x)R/H₀). Thus |L(x+iy)|≤C exp(−x) for x≥4, uniformly in y. The same holds for P−1. This fixes the imaginary constant of P from Re P and the integration constant of L. The translation statement follows by direct rescaling since R and H₀ have ratios tending to one after each fixed scaled shift.

## F107 | The factor two in the limiting strip

In every limit of F106,

    w(z)=(P(z)−1)/(P(z)+1),     |w(z)|≤exp(−2 Re z).                (107.1)

First Re P≥0, so |w|≤1. In F91's smoothed derivative formula replace the kernel by

    (R^(2u)−R^((2−η)u))/(η H₀ u²),     0<η<1,

with u the contour variable. At d=x/H₀, fixed x≥4, the prime sum is o(R). Indeed below R^(2−η) it is O(R^(1−η/2)) by Chebyshev. The whole remaining weighted sum is O(R/(η H₀)) by partial summation of Λ(n)n^(−1/2) log(R²/n), or by integrating its cumulative bound O(√n) against dn/n. The pole and vertical errors are o(R). The zero term divided by R is at most

    (exp(−(2−η)x)+exp(−2x))/(η x) · O(1)

by F91. Consequently |P(x+iy)−1|≤C_η exp(−(2−η)x) uniformly in y for x≥4. For |w| apply three-lines between ε and X, taking X large. The bound at x is at most (C_η exp(−(2−η)X))^((x−ε)/(X−ε)). Let X grow, then ε and η decrease to zero. This proves (107.1). In particular w(z)=exp(−2z)q(z) with q analytic of modulus at most one throughout the half-plane.

## F108 | A sharp analytic envelope and its equality condition

The limit equations imply

    −½ log(1+exp(−2α)) ≤ Re L(α+iy) ≤ −½ log(1−exp(−2α)),
    |L(α+iy)| ≤ −½ log(1−exp(−2α)).                              (108.1)

Indeed L(z)=∫₀^∞ w(z+u)/(1−w(z+u)) du. On the disk of radius r<1 this integrand has real extremes −r/(1+r) and r/(1−r). Integrate with r=exp(−2(Re z+u)). By compactness Λ(α) is the largest nonnegative part of Re L(α) in this family, giving the same upper bound. This extremal argument describes equality as well. For any single α>0,

    Λ(α)=−½ log(1−exp(−2α))

if and only if some sequence of heights has

    μ_T → (1/2) Σ_{j∈ℤ} δ_{πj}      vaguely.                        (108.2)

In that case equality holds at all α>0. In fact equality at the positive upper extreme requires w(α+u)=exp(−2(α+u)) along the integration ray by continuity, hence w(z)=exp(−2z) and P(z)=coth z. Its real part is Σ_j x/(x²+(y−πj)²), by partial fractions or periodizing the Poisson kernel. The measure in (106.1) is unique by testing with compactly supported continuous functions as x decreases to zero, proving necessity. Conversely the displayed measure fixes P and L by F106. This is an equality condition on rescaled limits, allowing clusters of distinct zeros to supply an atom. No assumption of such a limit is made.

Consequently the explicit Riesz constant κ>−½ log(1−exp(−2α)) suffices for F100's low-frequency rate on RH. For example α=1 allows κ=1/10, since exp(2)>7 and log(7/6)<1/6. The difference stencil B in F100 has normalized upper limsup bounded by −(λ/2) log(1−exp(−2α)), with equality characterized by (108.2).

## F109 | A complex disk bound

There is a joint magnitude and phase refinement of (108.1). For all the limits,

    |1−exp(−2L(z))| ≤ exp(−2 Re z),
    |Im L(z)| ≤ ½ arcsin(exp(−2 Re z)).                           (109.1)

Write Q=1−exp(−2L). The integral bound of F108 gives |Q| exp(2x)≤1+o(1) as x→∞ uniformly. Suppose the ratio exceeds one somewhere with x≥α>0. Its supremum over all such points and all limits is achieved. Indeed translate the heights to zero by F106, restrict x to a compact interval by the strict excess, and use a convergent subsequence of limits (a diagonal choice of the original heights realizes its limit). At that maximum Q'/Q=−2a is real, with a≥1 by stationarity in y and the right derivative in x. Since Q'=−2w(1−Q)/(1−w), this gives

    w=aQ/(1+(a−1)Q).

If |Q|≥1 the right side has modulus ≥1. Otherwise its modulus is ≥|Q|. Either contradicts (107.1). This proves the disk assertion. The argument branch is fixed by L→0 at infinity, giving the second bound by the tangent angle of the disk about 1. If equality holds in the disk bound at an interior point then Q exp(2z) is constant of unit modulus by maximum modulus. The resulting P is a vertical translate of coth z. In particular equality in the phase bound at any positive distance requires the F108 comb up to translation.

## F110 | From the analytic limits to the actual boundary counts

Write S(t)=π^(−1) Im log ζ(1/2+it), using the continuation in F106 and midpoint values at zeros. This S is distinct from the finite colored prefix S_m. On any subsequence of F106 let

    A_T(y)=(πH₀/R) S(T+y/H₀),   A(y)=lim_{x↓0} −Im L(x+iy)

where the last limit can initially be taken in L¹ on bounded y intervals. Then A_T→A locally in L¹ and

    dA=π dμ−dy/2,       |A(y±)|≤π/4.                            (110.1)

To justify the boundary passage put U_T(x,y)=−Im L_T(x+iy). On each fixed interval |y|≤B one has

    ∫ |∂_x U_T(x,y)|dy ≤ C_B (1+|log x|),   0<x≤1.

Indeed subtract the local logarithmic derivative at x=1, which is bounded after scaling by F106. Zeros at scaled distance >1 cost a constant times the integral of (1+(v−y)²)^(−1) against μ_T. For nearer zeros integrate 1/|x+i(y−v)| in y, costing O(1+|log x|) times bounded local mass. This is the same disk subtraction as in F106 with the singular term kept. Integration in x yields a uniform L¹ boundary error O_B(x(1+|log x|)). At fixed T the boundary exists off the isolated zeros by continuation. Thus locally uniform convergence inside passes to local L¹ convergence on the boundary. The formula ∂_y(−Im L)=(Re P−1)/2 and the Poisson approximation of μ give (110.1), using (109.1) for the bound. At finite T the same boundary derivative is π dμ_T−(1/2+o(1))dy on compact intervals by the completed derivative in F106 or by taking a right limit there. The singular part is positive because the argument increases by π per zero. The midpoint convention at a zero follows by factoring the local power of s−ρ.

Take the representative of A with midpoint values at jumps. Adding a linear function of slope 1 (for large T) to A_T makes it nondecreasing on any fixed compact interval. Consequently the cluster values of A_T(0) lie between A(0−) and A(0+), by comparison with the adjacent interval averages. At every continuity point there is convergence to A. Both one-sided extrema can be approached by shifts to continuity points and diagonal selection. In particular

    limsup_{t→∞} |S(t)| log log t / log t ≤ 1/4.

## F111 | Equivalent vanishing of five readings

On RH the following statements are equivalent:

* Λ(α)=0 at any one fixed α>0.
* Every limit μ is dv/(2π). Equivalently for every bounded interval I the number of ordinates in T+I/(log log T), with multiplicity, is (|I|/(2π)+o(1)) log T/log log T.
* S(t)=o(log t/log log t).
* The F100 difference reading B has log E_±(B)=o(m²) for one fixed α,λ>0 and one sign.
* For one fixed α>0 every κ>0 in the F100 Riesz reading gives the same normalized limit D(α).

Indeed if Λ(α)=0 then Re L is nonpositive on x=α for every limit by translation. It stays so to the right by (101.1). A nonzero nonnegative harmonic function −Re L there could not decay uniformly exponentially. Harnack along the ray x>α gives at least a constant times 1/(x−α) from a positive value at α+1, by the half-plane to disk map. Hence L=0 by decay and analytic continuation. Thus P=1, equivalent by F106 to the uniform measure. Conversely that measure fixes L=0. Compactness gives the interval formulation since the uniform limit has no atoms. By F110, uniformity implies A=0 and S of the indicated order, while the bound on S forces A=0 and hence uniformity. The last two statements follow from F100. In particular the first vanishing holds simultaneously at every α if it holds at one. Without assuming RH, either finite-reading statement is equivalent to **RH together with** this small-argument estimate by (100.2).

## F112 | Equality at the boundary also requires the same zero clusters

On RH, equality in the 1/4 limsup bound of F110 is equivalent to (108.2), hence to equality in the upper Λ bound of F108 at any one α>0. The following details give the boundary argument, where passing an interior equality condition straight to x=0 would be insufficient.

First A annihilates suitable functions of exponential type 2. In particular put

    K(z)=(sin πz/(πz))²,
    B(z)=(sin πz/π)² ( Σ_{j∈ℤ} sgn(j)/(z−j)² + 2/z + 1/z² ),

with sgn(0)=0 and removable values. Here B is the Beurling majorant, separate from F100's difference reading. We need

    ∫ A(y) (d/dy) B(y/π) dy = 0,
    ∫ K(y/π−j) dμ(y) = 1/2     for each integer j.                    (112.1)

For the first identity shrink the frequency by replacing y by by with 0<b<1. Integrate L(x+iy) times the entire derivative test for fixed x>0. Move y down by iV. The shifted integral tends to zero by (108.1), since the test costs at most O_b((1+V)^C exp(2bV)) in L¹. The same contour works for derivatives of K(by/π−j). Take imaginary parts, let x decrease to zero by F110 and the uniform phase bound, then b increase to one by integrable domination. The K derivative identity and (110.1) give the second formula since ∫ K(y/π−j)dy=π.

For the test estimates and sign, in Re z>0 partial fractions give

    B(z)−1=2(sin πz/π)² (1/z−Σ_{n≥1} (z+n)^(−2)),
    B(−z)=2K(z)−B(z).

The parentheses are O(1/|z|²) for |z|≥1 by comparing the sum with its integral and bounding the integral of the absolute derivative. Thus on the right B−1, and on the left B+1, are O(exp(2π|Im z|)/|z|²) there. Corresponding derivative bounds follow on unit disks by Cauchy away from the imaginary axis, and near that axis at large height by applying Cauchy directly to B with the same exponential bound plus a constant. These suffice for the contour and dominated limits above. For real z>0 the parentheses lie strictly between 0 and 1/z² by upper and lower integral sums. Hence B−sgn is positive off the integers, zero at every nonzero integer, and integrates to 1 by the symmetry and ∫ K=1.

Integrate the first identity in (112.1) by parts on the two open half-lines after subtracting the constant sign there. Since B(0)=1, one obtains

    A(0−)=−π/4 + (π/2)∫_{y≠0} (B(y/π)−sgn y) dμ(y).

Reflecting y and negating A gives the corresponding opposite bound for A(0+). Thus reaching either extreme forces μ to be supported on πℤ. The second identity of (112.1) fixes every atom at 1/2. Conversely the comb gives A(0−)=−π/4 and A(0+)=π/4. F110 transfers the one-sided values to actual sequences of ordinates, establishing the equivalence. The bound and equality conditions use the same microscopic scale for counts, complex logarithms and the two signed tests.

## F113 | Complex colors measure the argument as well as the magnitude

Keep F100's difference stencil and initial Y, with λ>0 fixed. Let c be a fixed nonreal complex number and z=mc. Use unpaired squarefree coefficients μ(n) z^ω(n). Replace the raw prefix in that stencil by

    S_z(x)=Σ_{n≤x} μ(n) z^ω(n) R_z(log(x/n)),
    R_z(u)=Σ_{l≥0} (z)_l u^l/(l!)²,    (z)_l=z(z+1)⋯(z+l−1),   (z)_0=1.

Call the resulting reading V_c. Use the total complex square

    E(c,α)=1+Σ_{j≤Y} |V_c(j)|² j^(−2−2α/h).

Then off RH, for every such c,

    log E(c,α)/log Y → 2Θ−1.                                       (113.1)

On RH, with the limit family of F106 enlarged by conjugate reflection to include negative heights,

    limsup log E(c,α)/(2λm²) = max_L Re(c L(α)).                    (113.2)

In particular changing the color direction measures the support function of the closed convex hull of the local log values. The support function is continuous in c by F108, so even nonreal Gaussian rational directions suffice to determine it. For c=i the arithmetic input before the R_z correction has precisely a quarter-turn at each occupied prime, times the real factor m. F119 below gives a rational realization.

### Why the extra column is needed

For Re s>1 the Mellin transform of the modified prefix is

    (1/s) (s/(s−1))^z ∏_p(1−z p^(−s)) = (1/s) H_z(s) h₀(s)^(−z),
    H_z=∏_p(1−z p^(−s))(1−p^(−s))^(−z),     h₀(s)=(s−1)ζ(s)/s.

This follows by integrating each u^l against exp(−su) and using the binomial expansion. The analytic log branch is real on the positive real axis for h₀ at s>1. The regularization removes the branch at the pole of ζ; h₀ is nonzero at 1. Denote by K(s) the multiplier K_B of F102. The transform of V_c is

    F(s)=J(s) h₀(s)^(−z),     J(s)=K(s) H_z(s).

Both J and h₀ are single-valued analytic on Re s>1/2 by linear cancellation in H_z. The fractional power in F is taken only in a zero-free domain or by specified continuation.

On each fixed σ>1, the absolute-series cost of R_z in its log Laplace transform is at most σ^(−1)(1−1/σ)^(−|z|), by coefficientwise comparison. Pointwise R_z(u) is at most exp(σu+O_σ,c(m)) for u≥0 by the same comparison or (σu)^l/l!≤exp(σu). Together with the absolutely converging prime factors this bounds S_z(x) by x^σ exp(O_σ,c(m)). The same estimate holds for the total variation of its log-coordinate derivative as a measure on [0,log x], including jumps: integrate the majorant series derivative and add the initial jumps. Applying one uniform in U to shifts of this prefix gives a log-coordinate derivative bounded by C D₁ x^σ exp(O_σ,c(m)), since the shift density after the log substitution is ≤D₁. The stencil costs at most another 2^m. Using σ=5/4 shows that cell-to-sample differences cost exp(o(m²)) in squared norm as in F103.

## F114 | Critical branch of (113.2)

In Re s≥1/2+α/h, H_z has upper log O_α,c(m²) by the absolute expansion F71 with the split enlarged to 64(1+|c|)²m². At heights with exp(m√h/2)≤|t|≤exp(m h²), the upper log is o(m²). Indeed the complex diagonal term is now

    −½ Re(z² Σ_{p>64(1+|c|)²m²} p^(−2s)),

and the complex twisted prime estimate F102 gives o(m²) on the line at α. At the required lower heights equality up to o(m²) follows as in F102 using radial center |z|^(1/σ) and shifting the height by ≤m^(−6) for one possible exception.

The complex log of h₀ has the same scaled limits as log ζ at high ordinates, since the extra analytic log is O(1/|t|) there. On heights with R=log |t| between m and C m h, H₀=log R=h+O_C(log h), so the F106 compact bounds and continuity apply at the parameter αH₀/h→α. Negative heights give the reflected family. To avoid any symmetry assumption on the family, in (113.2) and henceforth for that formula take the family over **both signs of height**, that is, include L as well as z'↦conjugate(L(conjugate(z'))). For the real-part results F106–112 this convention changes no extrema or criteria. For c=i it takes the larger absolute phase. The height normalization at either sign uses |t|.

The support maximum is nonnegative, since Re(cL(x+iy)) tends uniformly to zero at infinity in x and its values on x=α cannot be bounded strictly below zero by the bounded harmonic maximum principle on the half-plane. Equivalently average that real part over the Poisson kernel at any x>α. Consequently on the line σ=1/2+α/h through log |t|≤(λ+ε)m h the upper logarithmic cost from h₀^(−z) is at most

    m² ((λ+ε) max_L Re(c L(α)) + o(1)).

At log |t|≤m use F106's integrated complex derivative bounds for R≥√m and the local disk log bound for smaller heights. Near s=1 use h₀ directly. For R>(λ+ε)m h the complex log is O_α(R/log R) uniformly to the right by the integrated F91 bounds, since α/h≥α/log R. Thus F102's multiplier damping works on the whole strip and gives the upper bound by Plancherel as in F103.

For any positive support maximum take a realizing sequence of signed heights in the stated family, choose m with log |t|∼v m h, 0<v<λ, and shift as above for at most one prime. The complex derivative bound of F106 preserves the normalized limit. The Gaussian step argument (103.1) works with V_c and F, since the same complex bounds hold on the shifted line and the absolute prefix estimate controls the far tail. Thus Cauchy–Schwarz furnishes the lower rate v max_L Re(c L(α)) in units 2m². Now take v up to λ. A zero maximum is covered by the additive one.

## F115 | Off-line upper bound and an analytic differential residual

On every fixed line σ≥Θ+δ the F91 log estimate for h₀ holds in complex modulus by its proof (changing s+1 to s costs a bounded analytic term). Here the branch is from the right. The absolute grouped product H_z costs exp(o(log Y)) in this half-plane by the F67 split. The short average estimates of F104 therefore give the analogue of (86.1) for V_c. This proves the upper exponent in (113.1).

Suppose along a sequence the exponent is strictly smaller than 2Θ−1. Write N=log Y in F115–116 only. Then for some fixed 1/2<θ<Θ,

    ∫₁^Y |V_c(x)|² x^(−2σ_m) dx/x ≤ exp((2θ−1)N),   σ_m=1/2+α/h,

by the sample transfer, enlarging θ slightly within the gap. Put

    P(s)=∫₁^Y V_c(x)x^(−s) dx/x,
    D(s)=h₀(JP'−J'P)+z h₀' JP.

The letter P here denotes the finite transform. The exact transform satisfies the homogeneous differential equation D[F]=0 on Re s>1. The displayed D is single-valued on Re s>1/2 regardless of the zeros of h₀.

Fix a zero ρ with β=Re ρ>θ and take σ_l=1/2+δ<θ. On this left line, P and P' cost exp((θ−1/2+o(1))N) by Cauchy–Schwarz. On any fixed right line b'>3 they differ from F,F' by at most exp((1+ε−b'+o(1))N) for each fixed ε>0 by the absolute prefix estimate. The functions J,J' on the strip are bounded by exp(o(N)), uniformly in height, by the absolute product bounds for Re s≥1/2+δ/2, |sK|≤2^m and Cauchy. The functions h₀,h₀' have polynomial growth there. Apply three-lines to exp(s²)Y^s D(s). Its boundary upper log rates per N are ≤θ+δ and ≤1+ε, respectively. The right estimate uses D[F]=0. The interior boundedness condition follows from the same estimates with the finite integral for P.

Choose σ_* strictly between θ and β and δ small with θ+δ<σ_*. Then take b' sufficiently large. On any specified compact rectangle inside σ_*≤Re s≤3 the conclusion is

    |D(s)| ≤ exp(−c₀N)                                             (115.1)

for a positive c₀. This is a small residual even across the zeros where the original fractional power has no single-valued branch.

## F116 | A fixed loop detects nonreal color

We detail how to integrate (115.1) when J has many moving local zeros. On every fixed compact subset of Re s>1/2 we have log |J|≤o(N). At the fixed center s₀=5/2 on the real axis, log |J(s₀)|≥−o(N). Indeed K has the F104 falling-product estimate there (noninteger center). Each numerator |1−c m p^(−s₀)| is bounded below by a positive constant depending on c since c is nonreal. Split at (2|c|m)^(1/s₀) and use linear denominator and quadratic tail estimates to obtain the product bound.

For clarity a disk argument gives a useful uniform version. Take a disk centered at a sufficiently large fixed real r, with left edge >1/2 and containing a chosen compact rectangle strictly inside, along with 5/2. At its center choose r noninteger so the same lower bound holds. Enlarge the disk slightly twice within the half-plane. Jensen gives o(N/log N) zeros in the intermediate disk because the preceding log estimates are in fact O(m²√h + O_δ(m^(2−δ'))) there for some δ'>0 determined by the margin. Here N is of order m² h² and log N=O(h). The K upper log is O(m), its center loss O(m²√h). Remove those zeros by disk Blaschke factors on the intermediate circle, choosing a radius free of zeros between two fixed admissible radii. The remaining log is harmonic with upper bound o(N) and center value ≥−o(N), hence lower bound −o(N) on the original compact by Harnack. Outside disks of radius N^(−2) around the removed zeros, each Blaschke factor costs O(log N). Thus |J|≥exp(−o(N)) on that compact except on disks with total diameter o(1).

Take a rectangular loop with left edge between σ_* and β, right edge between 2.4 and 2.6, and top and bottom on either side of the ordinate of ρ. Choose all four coordinate parameters in fixed short intervals such that the loop surrounds ρ and stays uniformly away from the finitely many zeros of h₀ in the compact. Arrange that the right edge contains a real base point by taking bottom negative and top positive (choose γ>0). Within these intervals avoid the projections of the exceptional disks. The loop then has bounded length, |J|≥exp(−o(N)) on it, and contains ν≥1 zeros of h₀ counted with multiplicity, with ν bounded independently of m. The analytic continuation of log h₀ from the base has bounded modulus along this path since h₀'/h₀ is bounded on the edges.

Along the loop differentiate:

    (P h₀^z/J)' = h₀^(z−1) D/J².

The integral is exp(−c₀N+o(N)) in absolute upper bound. At the base, P h₀^z/J=1+o(1) by the omitted tail estimate for P−F and the lower bound on J. After one traversal this reading is multiplied by exp(2πiνz), whose modulus is exp(−2πνm Im c). Its distance from one cannot tend to zero. This contradiction proves (113.1), including when the supremum Θ is unattained. The argument uses only the analytic residual on the strip and continuation along one loop, so a branch extending across the target zero is never assumed.

## F117 | Reading the argument constant by a quarter-turn

Define

    S_* = limsup_{t→∞} |S(t)| log log t / log t,

with S(t) as in F110. On RH,

    π S_* = lim_{α↓0} limsup_m log E(i,α)/(2λm²).                    (117.1)

Indeed the right side at fixed α is the largest absolute value of Im L(α) among the limits by (113.2). At every continuity point of A, −Im L(x+iy) tends to A(y) as x↓0. To see this, the bounded harmonic function on each x≥ε is the Poisson integral from that line by half-plane uniqueness for bounded harmonic functions. Pass ε to zero by the L¹ convergence of F110 and the uniform bound π/4. The resulting Poisson integral is bounded by the largest absolute one-sided boundary value, and recovers A at continuity points. These bounds together with the translation property and F110 prove (117.1). The inner limsup is nondecreasing as α decreases, by the same Poisson argument. Thus one may restrict the outer limit to α=1/j. For example, **the base comparison**

    E(i,1/j) < 2^(3m²)

at λ=1 holds eventually in m for every fixed positive integer j on RH, since π/2<3 log 2 by F110. Off RH it fails eventually already at j=1 by (113.1). The limiting constant in (117.1), rather than this looser threshold, distinguishes the 1/4 equality case of F112.

## F118 | Reading the largest possible atom

Define the normalized local concentration

    a_* = lim_{δ↓0} limsup_{T→∞} (H₀/R) #{γ : |γ−T|≤δ/H₀}.

This counts multiplicities and unresolved clusters in the stated order of limits. On RH,

    a_* = max_μ μ({0}) = lim_{α↓0} Λ(α)/log(1/α) ≤ 2 S_* ≤ 1/2.       (118.1)

The first equality follows by vague subsequence selection on shrinking intervals, using closed fixed neighborhoods for the upper limit and open ones for the lower. For the second, integrate the real part of (106.1) from α to 1:

    Re L(α)= Re L(1)−(1−α)/2
                + ½∫ log((1+v²)/(α²+v²)) dμ(v).

The atom contributes μ({0}) log(1/α). For an upper bound first exclude |v|≤δ. The remaining integral is uniformly bounded in μ at fixed δ by the unit mass bound and quadratic tail. Inside this interval the kernel after the factor 1/2 is ≤log(1/α). Take the maximum and then δ down to zero, using compactness. The inequality comes from the jump formula in (110.1). Thus the real-color difference stencil of F100 and imaginary-color stencil of F113 measure the two quantities directly by iterated limits. Equality a_*=1/2 is equivalent to S_*=1/4 and to the comb in (108.2), by F112.

## F119 | Finite rational assembly of the complex reading

Use c with rational real and imaginary coordinates, and F105's integer side denominators. The following explicit finite approximation suffices, without evaluating a complex power. It is a size bound for the extra column, not a proposed fast implementation. Let L₀=bitlength(Y) and p=L₀³. For each grid site x≤Y and j≤m integrate the prefix over the m+j uniform coordinates by the midpoint rule with 2^p subdivisions per coordinate. At each midpoint set y=x(1−Σ shifts), use the exact rational comparison n≤y and replace R_z(log(y/n)) by its sum through p with the logarithm evaluated to absolute error 2^(−p). The latter is obtained by binary scaling and the atanh sum of F19 with index p, also valid for rational mantissas in [1,2). Sum exactly with the binomial signs and clear the Gaussian rational denominators.

Here is error control, including discontinuities. All arguments of the logarithm that enter are between 1 and Y; z is O_c(m). The coefficientwise absolute majorant satisfies |(z)_l|/l!≤2^(ceil|z|+l) by binomial counting. Thus on 0≤u≤L₀+1 the series and first derivative have size ≤exp(O_c(L₀)), and the omitted tail after p costs ≤2^(−2p) eventually by the factorial bound. There are at most Y terms of coefficient magnitude ≤exp(O_c(L₀)), by absolute summation. On each cell, y≥x/2 for large m and the log variation is O(m 2^(−p)). For a jump at any n the event that the midpoint and actual y fall on opposite sides has probability ≤O(m D₁ 2^(−p)), using the conditional density of a single U coordinate and |Δy|≤2mx 2^(−p). Summation over n and over all binomial terms thus gives uniform error ≤2^(−p/2) eventually. This precision leaves (113.1), (113.2), (117.1) unchanged. The square can be computed as the sum of the two rational component squares. F105's power-weight approximation changes the energy by at most constant factors. No prime ordinate, zeta value or zero location is needed to form these integer comparisons.

## F120 | A single prime cosine grid with explicit threshold

There is a shorter way to read the vanishing and equality cases of F111–112. Take integer n→∞ and set

    b=bitlength(n),    X=2^(b²),   T=2^n,   σ=1/2+1/b,   Δ=b^(−3).
    P_X(s)=Σ_{p≤X} (log p) p^(−s) − ∫₁^X u^(−s) du,
    C_±(n)=max(1,max_{0≤j≤T/Δ} ±Re P_X(σ+i jΔ)).

Only primes enter. The continuous subtraction is the elementary (X^(1−s)−1)/(1−s), with the limiting convention at s=1. For either sign separately,

    lim log C_±(n)/log X = Θ−1/2.                                   (120.1)

On RH we have moreover

    limsup C_±(n)/n = (log 2) max_L (±Re L'(log 2)),
    limsup C_+(n)/n ≤ (log 2)/5,   limsup C_−(n)/n ≤ (log 2)/3.        (120.2)

In particular **4 C_±(n)<n eventually** on RH and the reverse strict inequality eventually holds otherwise. One sign suffices at any unbounded selection of indices. Vanishing of either limsup in (120.2) is equivalent to RH together with S_*=0. Under RH equality at either upper bound is equivalent to S_*=1/4. These statements survive the rational approximation F124. The grid length is exponential in n. Its interest is the small support relative to the heights and the use of one real prime sum.

## F121 | Uniform twisted prime estimates for F120

Write g=(s−1)ζ. Include prime powers temporarily to get

    Q_X(s)=Σ_{l≤X} Λ_vM(l) l^(−s)−∫₁^X u^(−s)du,

where Λ_vM(p^j)=log p and it is zero otherwise. On Re s≥σ the difference Q_X−P_X costs O(b) by Chebyshev applied to the squares and absolute summation of powers ≥3.

On RH, uniformly through |t|≤T and at σ=1/2+1/b,

    P_X(σ+it)=−g'/g(σ+it)+o(n).                                   (121.1)

For details, for each v≥X apply the F92 Perron estimate to Σ_{l≤v}Λ_vM(l)l^(−it), shifting to 1/2+1/log v. Its error relative to ∫₁^v u^(−it)du is O(√v (log v)^3 (n+log v)). The moving pole if missed has negligible main term as before. The half-integer convention changes the endpoints by O(log v). Integrating against v^(−σ) by parts beyond X costs

    O(X^(−1/b) poly(b)(n+b²))=o(n).

The limiting transform is −ζ'/ζ−1/(s−1)=−g'/g by continuation from Re s>1. The limiting relation remains valid if b grows as stated through its jumps.

For Θ>1/2 the analogous bound on the partial twisted Chebyshev sum minus its integral, for 2≤v≤X, is O_ε(v^(Θ+ε)(1+log v)^3(n+log v)) by shifting instead to Θ+ε<1, the disks then having fixed separation. For Θ+ε≥1 use the absolute bound. Partial summation gives

    sup_{|t|≤T}|P_X(σ+it)| ≤ X^(Θ−1/2+o(1)),

since log n=o(log X). This proves the upper exponent in (120.1), including RH by (121.1) and F106.

## F122 | Recovering a missing sign and all intermediate heights

Here is the finite converse needed to avoid assuming that a peak is hit by a grid point. P_X is the Fourier transform on the σ-line of a real signed measure supported in [0,log X] with total variation O(√X poly(b)), by Chebyshev. By conjugation the observed one-sign bound holds at both positive and negative grid heights.

For a>0 use the Poisson kernel p_a(u)=a/(π(a²+u²)). For a in any fixed compact positive interval and |t|≤T/2,

    Re P_X(σ+a+it)
      = Δ Σ_{|j|≤T/Δ} p_a(t−jΔ) Re P_X(σ+i jΔ) + o(1).             (122.1)

Indeed on each frequency v in the support the infinite sum differs from its convolution by at most Σ_{l≠0} exp(−a|v+2πl/Δ|) by periodization and the Fourier transform of p_a. The sum is exp(−Ω(b³)) uniformly, beating the variation. The omitted grid tail costs O(√X poly(b)/T)=o(1). At frequency zero this also bounds the positive weights' sum by 1+o(1). Thus either sign on the grid gives the same real-part upper bound up to a factor 2 in this interior strip.

Fix 1/2<σ_l<β with β the real part of any off-line zero ρ. On disks centered at 2+it with radius 2−σ_l enlarged by (σ_l−1/2)/3, apply (122.1) for |t|≤T/3. At their centers |P_X|=O(1) by absolute summation. Borel–Carathéodory on ±P_X yields |P_X(σ_l+it)|≤C_l C_±(n). Thus |Q_X|≤C_l(C_±(n)+b) on this line through the same heights.

Consider the analytic residual

    exp(s²) X^s ( g(s) Q_X(s) + g'(s) ).

On the left boundary σ_l it is bounded by O_l(X^σ_l(C_±+b)) using the preceding estimate and the Gaussian to cover |t|>T/3 by absolute summation. On a fixed right boundary B>2 use the omitted tail of the absolutely convergent logarithmic derivative: the bound is O_B(X log X). At a zero ρ of multiplicity k the derivative of order k−1 of the residual equals exp(ρ²) X^ρ g^(k)(ρ), of modulus a fixed positive multiple of X^β. Apply three-lines and Cauchy on radius 1/log X about ρ. This gives

    β ≤ ((B−β)/(B−σ_l))(σ_l+liminf log C_±/log X) + (β−σ_l)/(B−σ_l).

Let B grow, σ_l decrease to 1/2 and β approach Θ. This proves (120.1). The proof does not require the unobserved sign at any sampled height, or a spacing bound between the zeros.

## F123 | Sharp constants and equality for the cosine grid

Assume RH. For a sequence of grid heights t≥0 pass to a subsequence with log(3+t)/n→r∈[0,log 2]. If r>0 then (log log t)/b→log 2. Equations (121.1) and F106 give the limit along a further subsequence

    P_X(σ+it)/n → r L'(log 2).

If r=0 this limit is zero. Indeed at log(3+t)≥√n use the uniform complex derivative bound of F106 at a scaled distance bounded below, and at smaller heights use the local disks with O(b) loss per zero. Conversely any realizing sequence t of positive heights for L can be put within Δ of the grid at n=ceil(log₂ t)+1. The shift in scaled coordinates is O(Δ log log t)=o(1), preserving the derivative limit. The real part is unchanged by reflection. Thus the upper limits are as in (120.2); the two support maxima are nonnegative by harmonic continuation as for F114.

Since L'=−w/(1−w) and |w|≤1/4 at x=log 2, the signed real bounds are 1/5 and 1/3. If either maximum is zero, the real derivative of every limit has a fixed sign on that vertical line by translation. The Harnack and decay argument of F111 makes it identically zero, hence every L vanishes. Conversely S_*=0 makes every L zero. Equality at either positive extreme requires |w exp(2z)|=1 at one point. By maximum modulus P is a vertical translate of coth, giving the comb by F108 after shifting heights. Conversely the comb and its translations give both extremes. This proves all claims of F120 since (log 2)/3<1/4.

## F124 | Rational implementation and a shorter list of sampled frequencies

At any fixed n one can use only the primes through X, integer arithmetic and rational powers approximated by bisection. For example take precision parameter p=16(n+b²+1) in F19 for each log. Approximate l^(−σ) for each prime l and X^(1−σ) by bisection with exponent denominator 2b to absolute error 2^(−p). For each phase jΔ log l or jΔ log X take the F19 log, reduce the argument by 2^(n+b²+4) by division, and use the complex exponential Taylor sum through p on the resulting imaginary argument of modulus <1. Power back by exact squaring. The truncation error before powering is ≤2/(p+1)!≤2^(−p) for large n, and multiplication of this error by at most twice the powering exponent bounds the final perturbation by telescoping. Initial log errors after phase multiplication are O(2^n 2^(−8p)). Summing over X terms, including the log factors and the integral endpoint with |1−s| bounded below, gives o(1) uniformly. One may round after each squaring to the 2^(−p) grid: as long as errors stay below one the propagation factor per step is ≤3, so even 3^(n+b²+4) times the grid unit summed over all inputs is negligible. The threshold comparisons now clear to integers.

The time grid can also be thinned to step Δ=1/(C b²) for any sufficiently large fixed C if the desired off-line exponent loss is specified in advance. In fact no loss is needed with any slowly diverging integer C: the alias estimate in F122 becomes O(exp(−c C b²)) for each fixed left line, still beating the variation. The RH scaled-height error remains o(1). This version can use C=bitlength(b).

## F125 | A short grid at heights tending to zero

Here is a simplification for recovering Θ itself. It uses no large heights, short final average or search for an exposed zero. Let X tend to infinity through integers, L=log X, d=ceil(4L/log L), and use j=1,…,16d. Define

    t_j=πj/L,
    M_j=Σ_{n≤X} μ(n) cos(t_j log n),
    P_j=Σ_{p≤X} (log p)( sin(t_j log p) + t_j cos(t_j log p) ).

For **each** of the four choices U=M,P and sign +,−,

    log max(1,max_j ±U_j) / log X → Θ.                            (125.1)

There is no normalization by powers of the input sites and no subtraction of a main term. The samples all use the full prefix. At least d of the 16d samples attain either prescribed sign at size ≥X^(Θ−ε) eventually for every fixed ε>0. Indeed the argument below allows at least 3d such samples. Thus the d-th largest signed reading has the same exponent even in the presence of up to d−1 arbitrary changed samples for each X. The two choices use the same frequencies. The phase coefficient t_j in P_j cancels the pole by making its contribution real after demodulation. F120 is retained because its much larger height range measures the additional boundary constants.

## F126 | Entire residual on increasing disks

Write g(s)=(s−1)ζ(s) and put

    F_X(s)=Σ_{n≤X} μ(n)n^(−s),       G_X(s)=Σ_{n≤X} Λ_vM(n)n^(−s),
    A(s)=X^s (g(s)F_X(s)−(s−1)),
    C(s)=X^s ((s−1)(g(s)G_X(s)+g'(s))−g(s)).

Both A,C are entire. The second expression uses −ζ'/ζ=1/(s−1)−g'/g. On Re s≥2 their magnitudes are at most X times polynomial factors in L,1+|s|, |g(s)| by the absolute tails beyond X. On Re s≤1 the initial sums after multiplication by X^s cost O(X(1+L)²), since (X/n)^σ≤X/n. For 1<σ<2 we need the tail estimate uniformly near 1. When 1<σ≤1+1/L use the same initial sum at cost an extra e, and X^σ≤eX on the remaining explicit terms. Above that use the tails at cost O(X(1+L)²), by integral comparison for ∑_{n>X}(X/n)^σ log n. Thus uniformly on |s|≤√L,

    |A(s)|+|C(s)| ≤ X^(1+o(1)),

since |g|+|g'| there is exp(O(√L log L)) by the F20 order estimate and Cauchy (the explicit Gamma growth there suffices).

Define two entire functions of t by writing s=it:

    B_M(t)=(A(s)g(−s)+A(−s)g(s))/2,
    B_P(t)=(C(s)g(−s)−C(−s)g(s))/(2i).

They are real for real t by conjugation and bounded by X^(1+o(1)) on |t|≤√L. Their Taylor polynomials of degree d at zero therefore have **real** coefficients and approximate them to X^(−1+o(1)) on every fixed compact set, by the geometric tail of Cauchy's bound. The exponent comes from d log √L≥2L. No arithmetic computation of those polynomials enters the test.

On the sampled real points,

    B_M(t_j)=(−1)^j |g(it_j)|² M_j + O(1),
    B_P(t_j)=(−1)^j |g(it_j)|² P_j + O(√X (1+L)²).

Indeed X^(it_j)=(−1)^j. The imaginary part of (it−1)n^(−it) is sin(t log n)+t cos(t log n). The explicit terms at bounded heights cost O(1), and deletion of higher prime powers costs O(√X (1+L)²) by counting bases. At the samples g is bounded and bounded away from zero for large X since t_j→0 and g(0)=1/2.

At any fixed zero ρ=β+iγ with β>1/2 and order k, g(−ρ)≠0 by the functional equation and absence of nonreal zeros left of zero. Thus

    |B_M(−iρ)|=|X^ρ (ρ−1)g(−ρ)|/2,
    |B_P^(k−1)(−iρ)|=|X^ρ (ρ−1)g^(k)(ρ)g(−ρ)|/2.                 (126.1)

The same identities hold for any fixed nontrivial zero on the line. For the prime reading on the line the higher-power deletion error in the displayed sample formula is too large to use (126.1) directly. F128 below handles that case.

## F127 | Sign alternation and robust interpolation

Let P be the real degree-d polynomial approximating the relevant B. Suppose at most 3d of the 16d prescribed signed readings are larger than H≥1. At all remaining sites the alternating signed polynomial satisfies

    ±(−1)^j P(t_j) ≤ C(H+E),

where E=1 in the Möbius case and E=√X (1+L)² in the prime case, with the same choice of sign as the observations. Partition the sites into the 8d successive disjoint adjacent pairs. At least 5d pairs have both estimates. In any such pair either one value has modulus ≤C(H+E), or the polynomial has opposite signs at the endpoints, forcing a zero between them. Unless the polynomial vanishes identically at most d pairs can use distinct zeros. Thus at least 4d sample points have the absolute bound.

Interpolate at any d+1 of these points in increasing order. On every fixed complex disk the Lagrange coefficient sum is bounded by

    Σ_{j=0}^d (C' L)^d/(j!(d−j)!) ≤ (2e C' L/d)^d = exp(o(L)).

Here spacing is at least π/L and d log(L/d)=o(L). The same bound up to a fixed factor holds for each fixed derivative on a smaller disk by Cauchy. The Taylor error also transfers to derivatives. Applying (126.1) gives H+E≥X^(β−o(1)). This proves the desired lower rate whenever β>1/2 by choosing H=X^(β−ε) and taking β toward Θ. For μ it applies also at β=1/2. In particular the number of successful samples exceeds 3d for large X as claimed.

## F128 | Keeping the square correction inside the interpolation

To reach the critical lower rate also for the prime reading, use X'=√X as a real cutoff, including all integers ≤X'. In place of C(s) use

    C₁(s)= (2s−1) g(2s) C_X(s) − (s−1) g(s) C_{X'}(2s),
    D₁(s)=g(s)(2s−1)g(2s).

Here C_X is C from F126. The new B_P is (C₁(s)D₁(−s)−C₁(−s)D₁(s))/(2i). The same disk upper bound holds on |s|≤√L: the estimates for C_{X'}(2s) on this disk cost X^(1/2+o(1)) since the Gamma growth still costs only exp(O(√L log L)). At the sample sites X'^(2s)=X^s, and the coefficient of G_X(s)−G_{X'}(2s) inside C₁ is X^s (s−1)D₁(s). This removes every prime square and leaves, besides primes, only higher powers with exponent ≥3. Their contribution is O(X^(1/3)(1+L)²). All explicit remaining terms are bounded. Thus the signs in F127 use |D₁(it_j)|² in place of |g(it_j)|² and E=X^(1/3)(1+L)². At every nontrivial zero ρ with β≥1/2 the order k−1 derivative of the new B_P at −iρ has modulus

    |X^ρ (ρ−1)(2ρ−1)g(2ρ) g^(k)(ρ) D₁(−ρ)|/2.

It is nonzero because 2ρ is on or to the right of 1 with nonzero imaginary part and −ρ,−2ρ are nonreal points in the left half-plane. This completes the lower argument on RH as well.

For the upper bound on M_j use ∑_{n≤x}μ(n)=O_ε(x^(Θ+ε)). For completeness when Θ+ε<1 this follows from truncated Perron at a half-integer to height x², moving from 1+1/log x to Θ+ε/2, where F91 gives |1/ζ|≤exp(o(log x)) throughout the intervening strip. Endpoints and tails are covered by the F78 harmonic error estimate. For Θ+ε≥1 use the absolute bound. Partial summation with bounded t gives the same upper exponent. For P_j use the F121 fixed-margin estimate with bounded t and the omitted higher powers. The integral main term (X^(1−it)−1)/(1−it) multiplied by it−1 has zero imaginary part at every sampled t. This proves (125.1) and the claimed ranks and error tolerance.

## F129 | Rational raw implementation

The simple choice X=2^N, d'=ceil(16N/bitlength(N)), j=1,…,16d' also suffices. Indeed d'≥d eventually and has the same O(L/log L) order, so the interpolation and count proof works with d' throughout. Use F19 at parameter N for log n and log X. Approximate π by 16 arctan(1/5)−4 arctan(1/239) with 4N terms each (the tangent addition identity and quadrant fix the value). Approximate exp(it_j log n) by its Taylor sum through 16N with these rational parameters. The phases have size O(N/log N), so the remainder is at most (C/log N)^(16N) by factorial growth, and the propagated parameter errors are O(poly(N)2^(−8N)). Thus the summed absolute errors tend to zero. The integer test for either direction is obtained by comparing the resulting signed rank to 2^(N/2+εN) with a rational ε>0, rounding the exponent up. A single vanishing schedule for the margin is given next.

## F130 | One prescribed margin for the short grid

For X=2^N put B=bitlength(N). Use threshold

    2^ceil(N/2+N/floor(√B)).

For the maximum or robust rank in F129 it holds eventually as a strict upper bound on RH and fails eventually otherwise. Indeed on RH the ψ bound with log powers follows from F121 at bounded t. For μ move Perron in F128 to 1/2+8/log log x at large x. Up to height x², F91 bounds the reciprocal upper log by O(log x/log log x), using H≥(log log x)/2 when log(3+|t|)≥√log x and local disks below that. This gives M(x)≤√x exp(O(log x/log log x)) in absolute value, and partial summation preserves that bound for the bounded twists. The displayed margin dominates it. F127–128 handle the other direction.

## F131 | Almost every sampled sign alternates and carries the full exponent

One can take any fixed positive constant multiple of L/log L readings, and the following stronger description holds in **every** run of that many consecutive indices in |j|≤C L, for each fixed C. Apart from a fraction tending to zero, the absolute readings of either family have log magnitude divided by L within ε of Θ for every fixed ε>0. The fraction of adjacent steps at which the sign fails to alternate tends to zero. At indices where (it−1) multiplies the prime sum, its integral main term is still real. All upper bounds and all lower estimates on |g| and |D₁| on the bounded imaginary intervals remain uniform by zero-freeness on the imaginary axis, including 0.

To prove this sharpen the F126 disk bound to X^(Θ+o(1)). For A use the Mertens estimate in F128. On Re s≤Θ+η apply summation by parts with |M(x)|≤C_η x^(Θ+η) to F_X, costing O_η((1+|s|)(1+L)X^(Θ+η)) after multiplication by X^s. On Re s>Θ+η use the omitted tail with exponent Θ+η/2; the Dirichlet series converges there by the same estimate. The g factors cost exp(o(L)) on the disk. For C use the identical split on the cumulative discrepancy ψ(x)−(x−1), with Dirichlet differential Λ_vM−dx. The explicitly removed main term leaves only a bounded multiple of g(s) after multiplication by s−1: algebraically

    C_X(s)=(s−1) X^s (g(s)Q_X(s)+g'(s)) − g(s).

The same bound holds for C₁ at the smaller cutoff. Taking η down to zero proves the sharper assertion.

For any fixed a>0 one can thus use degree d_a=ceil(aL/log L), with uniform error X^(Θ−a/2+o(1)) on fixed disks and their fixed derivatives. Suppose a positive fraction of a block of length J comparable to L/log L has |U_j|≤X^(Θ−ε). Take a sufficiently small fixed a so at least d_a+1 of these points are available. Interpolation as in F127, now using the corrected prime polynomial F128, gives derivative upper exponent at most max(Θ−ε,Θ−a/2,1/3), strictly below Θ. Choose a fixed zero with β larger than that maximum. This contradicts (126.1) or F128, proving the first claim.

For the signs fix a small a and discard the negligible set with |U_j|≤X^(Θ−min(a/4,1/12)). Elsewhere the real polynomial has sign (−1)^j times the sign of U_j. Thus apart from steps touching the discarded set at most d_a steps fail alternation. Send a to zero. Hence each sign has density 1/2 at the full rate. An absolute median tolerates any fixed fraction <1/2 arbitrary changes, and the signed upper quartile tolerates any fixed fraction <1/4. Indeed after changes there are still enough true large values to cover the rank and fewer corrupted values than the rank. For the margin comparison on RH the same ranks work by the uniform upper bound. All statements apply to F129's rational approximations for blocks with j=O(L/log L); for arbitrary bounded-height blocks increase the Taylor length there to a sufficiently large constant times N depending on C.

## F132 | A one-bit integer test with no prime logs, no cosine and no threshold on magnitudes

This is a direct consequence of the increasing-disk argument and a sign of the limiting real series. It replaces the prime-only test if a Möbius input is preferred. Take

    X=2^N,   B=bitlength(N),   J=floor(N/B),
    a=floor(√B),   σ=1/2+1/a,   s_j=σ+3ij/N,   j=1,…,J.
    Z_X(s)=Σ_{n≤X} μ(n) ∏_{r=1}^n (1−s/r).

Read the bit 1 if Re Z_X(s_j)>0 and 0 otherwise. Then

* On RH **every bit is zero** for sufficiently large N.
* Off RH **almost every consecutive triple contains both bits**: the fraction of triples failing this tends to zero. The same is true of disjoint successive triples.

Thus one may use a majority of nonconstant triples or simply the presence of a one on any unbounded subsequence as an eventual discriminator, with the directions as stated. Even a single uniformly sampled triple succeeds with probability tending to one. The triple criterion tolerates any fixed fraction less than 1/6 of adversarial bit changes when using disjoint triples. A changed bit affects only one such triple.

All denominators may be avoided. Put q=2aN, w_j=(a+2)N+6iaj. Start H=1,U=0 at each j. For n from 1 to X perform

    H ← (qn−w_j) H,      U ← qn U + μ(n) H

using the new H in the second assignment. The bit is the sign test Re U>0, since U=q^X X! Z_X(w_j/q). There is no comparison of an estimated exponent with a tolerance in this rule. The factorial scaling is optional; F136 gives an implementation with short registers. The proof uses no assumption about simplicity, spacing or attainment of Θ.

## F133 | The limiting real series is strictly negative

Let c(s)=1/Γ(1−s) and A_n(s)=∏_{r=1}^n(1−s/r). On fixed compact sets the Gamma quotient expansion gives

    A_n(s)=c(s)n^(−s)+O(n^(−Re s−1)).

For example apply Stirling with bounded shift to Γ(n+1−s)/Γ(n+1). Hence in Re s>Θ the series Z_X tends locally uniformly to

    Z(s)=c(s)/ζ(s)+Σ_{n≥1} μ(n)(A_n(s)−c(s)n^(−s)).

The formula on the right continues meromorphically to Re s>0. At every real 0<σ<1,

    Z(σ)<0.                                                       (133.1)

Indeed the Gamma ratio is between (n+1−σ)^(−σ) and n^(−σ). For the lower bound apply concavity of x^σ to a unit-rate Gamma variable of shape n+1−σ. For the upper bound apply concavity of x^(1−σ) at shape n and divide by n. Consequently

    0≤c(σ)n^(−σ)−A_n(σ)≤c(σ) σ(1−σ)n^(−1−σ).

The n=1 correction has nonpositive sign because μ(1)=1. The absolute sum over n≥2 is strictly less than c(σ)(1−σ) by integral comparison. Finally −1/(1−σ)<ζ(σ)<0 by the fractional-part integral (or the alternating series and the integral). Thus the negative main term c(σ)/ζ(σ) has magnitude larger than that error. This proves (133.1) throughout the interval, including the limiting center 1/2.

On RH the estimate in F130 and partial summation show uniformly on the F132 sites that the omitted tail of ∑ μ(n)n^(−s_j) tends to zero. Above X, the effective exponent excess C/log log x in that estimate is <1/(2a) eventually, so the bound is O(a X^(−1/(2a))). The Gamma corrections have uniformly negligible tail. All sites tend to 1/2, which is regular for Z. The strict negative sign in (133.1) therefore proves the first assertion of F132.

## F134 | Demodulation of the rational product

The following uniform version yields a sign-only estimate of Θ as well. Replace σ in F132 by any real σ∈[1/2,Θ−δ] with fixed δ>0, when this interval is nonempty. Set

    R_X(s)=c(s) A(s),       A(s) from F126.

For |s|≤√L this entire function is bounded by X^(Θ+o(1)) by F131 and the standard reciprocal Gamma bound exp(O(√L log L)) (also immediate from its canonical product). At a fixed zero ρ with real part β>1/2, |R_X(ρ)|=|c(ρ)(ρ−1)| X^β. At the grid points,

    X^s g(s) Z_X(s) = R_X(s) + O(X^σ),

uniformly by absolute convergence of the correction series on this compact strip. Here g(s) stays bounded away from zero by compactness and its real nonvanishing.

Fix any small η>0 and take the Taylor polynomial P of R_X through degree d=ceil(ηL/log L). Its uniform error on compact disks is ≤X^(Θ−η/2+o(1)). For any fixed ε>0, outside a fraction tending to zero of the sites,

    |R_X(s_j)| ≥ X^(Θ−ε).

Indeed if a positive fraction failed along some sequence of σ and N, choose a still smaller degree parameter so that the failing sites outnumber the new degree plus one. The F127 interpolation bound is unchanged for spacing 3/N and for a translated vertical segment in a fixed compact set. Applying it at a fixed ρ with β sufficiently near Θ contradicts the value just given, exactly as in F131. The exception bound is uniform in σ. Use this result with ε<min(δ/2,η/4). At all remaining sites

    Z_X(s_j)= X^(−σ) exp(−3ij log 2) P(s_j)/g(s_j) · (1+o(1)),

with relative complex error uniform there.

Along the segment of s_j the total absolute change of a continuous argument of P/g, excluding any crossing roots and allowing a jump of π at each, is at most πd+O(1). Each linear factor turns by at most π along a straight line; g has bounded logarithmic derivative there. For any fixed small τ>0 all but O((d+1)/τ) of the consecutive triples therefore have argument variation less than τ (discard triples meeting roots, and use overlap at most two on open steps). On such a triple with no exceptional site the phases are within τ+o(1) of three equally stepped phases with step −3 log 2. The difference from −2π/3 is <0.02 in modulus. Among three exactly equally spaced directions one real component is at least 1/2 and one at most −1/2. The signs persist, for example with τ=1/10. The failing fraction has limsup O(η) since J is comparable to L/log L. Send η to zero. This proves the uniform assertion and hence F132 off RH by choosing δ<(Θ−1/2)/2.

## F135 | Recovering Θ with signs alone, and using one input bit per integer

Use the F132 rotation and triples at rational real parts

    σ_v=1/2+v/(2B),    v=1,…,B−1.

Call a row active if more than half its disjoint triples are nonconstant. Then

    1/2 + #{active rows}/(2B) → Θ.

For σ≤Θ−δ every row is active eventually by F134. On Θ+δ≤σ≤1−δ every row is inactive eventually by compact convergence and (133.1). The remaining rows have proportion O(δ)+o(1). This also handles Θ=1. No search or tie resolution between leading zeros enters the estimate. Adding any fixed constant to a in F132 leaves its asymptotic proof unchanged.

One can replace μ by Liouville λ_L(n)=(−1)^Ω(n) in F132, so the input itself has just one bit at each integer, with no skipped multiples of squares. In this case the Dirichlet series is ζ(2s)/ζ(s). Its summatory bound x^(Θ+o(1)) follows by summing the Mertens bounds over n=d²k. On RH it is ≤√x exp(O(log x/log log x)) in absolute value by the same calculation (use the increasing majorant of the exponential factor and the harmonic sum). The real series now has leading term c(s) ζ(2s)/ζ(s). At the F132 sites its real part tends uniformly to −∞, because 3J/N=O(1/B)=o(1/a) and ζ(1/2)<0. The correction series is bounded. Off RH replace R_X by

    c(s) X^s ((2s−1)g(s) Σ_{n≤X} λ_L(n)n^(−s) − (s−1)(2s−1)ζ(2s)).

This is entire and has the F131 bounds by the same split using the Liouville summatory estimate. At ρ with β>1/2 its magnitude is a fixed positive multiple of X^β. For the F134 phase calculation the extra denominator 2s−1 has modulus at least 2/a and argument variation O(1), so the relative-error argument transfers. This proves the triple rule. For fixed real 1/2<σ<1 in the convergence region the main term is even more negative than the Möbius main term since ζ(2σ)>1, and the correction bound in F133 applies unchanged. Hence the sign-only estimator also transfers (for rows very near 1/2 restrict first to σ≥1/2+δ and discard the negligible remainder).

## F136 | Short registers and finite checks of the integer rotation

At scale Q=2^(3N), start H=Q and U=0. Update H by multiplying by 1−s_j/n and flooring both real components of the Gaussian number in grid units (real and imaginary parts separately). Then add μ(n)H, or λ_L(n)H, to U. For large N all factors have modulus ≤1, since |s_j|²≤2σ. Thus the error in H/Q is ≤√2 n/Q and that in U/Q is ≤X(X+1)/Q. These vanish uniformly in the final reading, and F133 and F134 use nonvanishing margins at all the sites they need. Only O(N) bits per integer are needed including the intermediate products. This gives a linear-pass implementation if the input signs are streamed and the J register pairs retained.

The installed menu has no indexed Möbius and Liouville product rotation. The independent integer implementation rotation.cc uses scale 2^80 and signed 128-bit arithmetic for N=8,10,…,24 and 25. It computes both input versions and the comparisons with all ones and with μ². The modulus condition is asserted, and absolute values after scaling are ≤Q+2X per product and ≤X(Q+2X) per sum. In the all-ones check use

    Σ_{n=0}^X A_n(s)=(X+1−s) A_X(s)/(1−s).

The identity follows by telescoping. The code compares after clearing the small rational denominator and allowing the explicit rounding bound for both quantities. For size control in that check |1−s|≥3/N, so the sum also has bound (1+NX/3)(1+2X/Q)+1+X(X+1)/Q in real units. With q≤300, |w_j|≤q√2, X≤2^25, the individual products used in the cleared check fit signed 128 bits (in particular |q−w_j|²=(q−(a+2)N)²+(6aj)²≤206² for these sites, with maximum 42400 at N=25, a=6, j=5). The earlier scratch bound 200² omitted that last site. A repeat build with -fsanitize=undefined -fno-sanitize-recover=undefined completed and cmp found rotation_ubsan.log identical to rotation.log. The small rows N≤12 are independently recomputed for μ by rotation_check.py using the retained samcalc_v3_0.py sieve and Python floor division.

Build and run with g++ -O3 -std=c++17 rotation.cc -o rotation, ./rotation > rotation.log, python3 rotation_check.py. There are 66 sites and four real signs at each. Examples from rotation_check.log, in increasing j:

| N | a | μ | Liouville | all ones | μ² |
|---:|---:|---|---|---|---|
| 12 | 2 | 111 | 111 | 001 | 001 |
| 12 | 6 | 011 | 111 | 001 | 001 |
| 20 | 6 | 0111 | 0111 | 0010 | 0010 |
| 24 | 6 | 0011 | 0111 | 0010 | 0010 |
| 25 | 2 | 11111 | 11111 | 00100 | 00100 |
| 25 | 6 | 00111 | 01111 | 00100 | 00100 |

All these N have floor(√B)=2, so the literal short rule places σ at 1 here, outside the eventual interior regime in its proof. The second choice adds four to a. Even then these initial rows have nonzero bits. Treating the eventual criterion as a test from the first row would give a different statement. All 264 real signs clear their full rounding errors. The least absolute separation after error subtraction is 4593673323459147857679/2^80 at (N,a,j)=(20,6,2) for μ. Native GEN5_SIGNED_LOG_COMBINE task FOUR_ROTATION, COMPLETED, EXACT_SIGNED_LOG sign 1, compared the two rational operands at that site. Ordinary comparison with no control_outcome. See FOUR_ROTATION.json and evidence/FOUR_ROTATION.json.

## F137 | A stronger critical energy bound using the frequency of zero clusters

Return to the actual energy in reading 04, with L=log X. On RH, uniformly for every pairing and ordinary μ,

    log P_X(1) ≪ L^(2/5) / log L.                                  (137.1)

Here P_X(1)=1+∫₁^X M_P(x)² dx/x² as in F50. This narrows the working width of F61. The input from THREE's notes on the Fejér kernel and optimizing the vertical L² integral (including the message at 6091 seconds) led to the following refinement. Even if zeros are locally as clustered as allowed by F108, these heights have a small measure. A family of Fejér bandwidths quantifies that saving directly at the displacement needed for Plancherel. The proof uses no conjecture on simplicity or spacing.

For clarity the steps F138–142 assume RH throughout except where a different case is stated. On a height block T≤t≤2T write R=log T, H=log R. All constants below are uniform for sufficiently large T. Ordinates γ count multiplicity.

## F138 | Fejér counts at several bandwidths

Use j=0,…,J=floor(2H), λ_j=2H+j. Write

    D_j(t)=Σ_{p≤exp(λ_j)} (log p) p^(−1/2−it) (1−log p/λ_j),
    m_j=H/λ_j.

For λ=λ_j one has

    Σ_γ λ sinc²(λ(γ−t)/2) = R − 2 Re D_j(t) + O(H+1),            (138.1)

with sinc u=sin(u)/u. To see it integrate ζ'/ζ(1/2+it+w) times

    K(w)=(exp(λw)+exp(−λw)−2)/(λ w²)

up the line Re w=1 with factor 1/(2πi). Shift to −1. The horizontal limits vanish along heights separated from zero ordinates as in F91 (on the left use the functional equation). The residues are the zero sum minus K(1/2−it), with the latter o(1) since exp(λ)≤R⁴. On the original line the absolutely converging series gives the negative weighted prime-power sum by the triangular Perron kernel. On the left use ζ'/ζ(s)=χ'/χ(s)−ζ'/ζ(1−s), where χ is the usual functional equation factor. Reflection gives the conjugate prime-power term with sign yielding −2 Re after subtraction of the left integral. The χ term on Re s=−1/2 equals −log(|Im s|/(2π))+O(1/|Im s|) at large heights and is bounded at small heights on this line. Replacing it by −log(t/(2π)) in the integral costs O(exp(λ)(1+log T)²/T)=o(1): use distance |Im w|≤t/2 for the log difference O((1+|Im w|)/T), and integrability of the quadratic tail elsewhere. The constant integrates with weight one since ∫ K(w)dw/(2πi)=1 on the line. Squares cost O(λ) by Chebyshev, higher powers O(1). This proves (138.1), with its leading coefficient as stated.

Declare a height good at j when |D_j(t)|≤C₀ R/H for a sufficiently large absolute C₀. Every height is good at zero, since for y=R²,

    Σ_{p≤y} (log p)p^(−1/2) log(y/p) ≪ √y

by integrating the cumulative Chebyshev bound with du/u. At a good height (138.1) gives for 0≤u≤1/4

    #{|γ−t|≤u/H} ≤ (R/H) (m_j+C/H+C u²).                        (138.2)

Indeed the sinc squared is ≥1−C u² and bounded away from zero there, since λ≤4H. The additive constants are independent of j. No assertion that the good indices form an interval will be needed.

## F139 | Large-value measure of the next bad bandwidth

Partition [T,2T] by the **largest** good index j, and denote the resulting sets by E_j. For j<J,

    |E_j|/T ≤ exp(−m_j R + C (R/H)(1+log(j+2))).                  (139.1)

For the proof write l=j+1, λ=λ_l and y=R²/(l+1)². In D_l discard p≤y. This portion costs at most

    C √y (1+λ−log y)/λ ≪ R/H,

using F138's cumulative estimate and λ−log y=l+2log(l+1). Choose C₀ initially large enough to cover this uniform constant twice. On E_j the remaining polynomial has modulus at least cR/H. Its coefficient square sum is

    V ≤ C(l+1)³/H.

Indeed λ−log p=O(l+1) on the band, log p=O(H), and Σ_{y<p≤exp λ} (log p)/p ≪1+λ−log y by Chebyshev.

Take k=floor((R−3H)/λ), so the k-th power has length ≤T/R³. Its coefficient square sum is at most k! V^k by unique prime factorization and the multinomial bound. Its mean square over the block is at most twice that sum: on expanding, each off-diagonal integral after division by T is bounded by 2/(T|log(n/m)|). Use 2|a_n a_m|≤|a_n|²+|a_m|² and sum the harmonic majorant O((T/R³) log T/T) per row. Thus by the moment bound,

    |E_j|/T ≤ 2 k! V^k (H/(cR))^(2k)
              ≤ 2 (C(l+1)³/R)^k.

Since k=R/λ+O(1), the claimed exponent follows using H/λ=m_{j+1}=m_j+O(1/H). The lower cut at R²/(l+1)² is important. Including the small primes in the moment estimate would lose extra powers of H.

## F140 | Integrating from the local counts

Let d>0 be small and D=log(1/d). At t∈E_j one has

    log⁺ |1/ζ(1/2+d+it)|
       ≤ (R/H)[(m_j+C/H)(D−log H)_+ + C].                       (140.1)

At d=1/H this holds by F91, and the same bound without the first term holds for larger d. For smaller d integrate the real derivative in F106 between d and 1/H. The regular part costs O(R/H), and the zero contribution is

    ½ Σ_γ log((1+(H(t−γ))²)/((Hd)²+(H(t−γ))²)).

Zeros with |H(t−γ)|≥1/4 cost O(R/H) in total by the F106 unit mass estimate and the quadratic tail. For the remaining terms the kernel is at most an absolute constant plus log(1/max(Hd,|H(t−γ)|)). The cumulative bound (138.2) integrated against du/u from Hd to 1/4 gives (140.1), since u² integrates to a constant. The estimate remains valid if Hd>1/4 by enlarging that constant.

## F141 | Optimizing the weighted square norm

The resulting global bound is

    log(1+∫_{−∞}^∞ |ζ(1/2+d+it)|^(−2) dt/(1+t²))
        ≪ d^(−2/3) D^(−5/3).                                      (141.1)

Here D=log(1/d) tends to infinity. Use dyadic blocks T≤t≤2T, and reflection. Bounded heights cost O(D) in the log by compact factorization. At H≤D/2, (140.1) even with the trivial measure gives upper log O((D+1)exp(D/2)), negligible. For H≥D, (140.1) and (139.1) give a block bound exp(−cR) for large D. For j<J subtract (1+m_j)R from 2m_j R D/H and absorb O(R log H/H), leaving at most −R/3 since m_j≤1/2. For j=J subtract R alone, using m_J=1/4+O(1/H). The tail is summable.

For D/2<H<D and j<J the log contribution of E_j, including t^(−2), is at most

    (R/H) [2m_j(D−log H)−(1+m_j)H+C(1+log(j+2))]
       ≤ (m_j R/H) [2D−2log H−3H+C'].

Indeed H/m_j=2H+j, m_j≥1/4, and the negative −j absorbs any fixed multiple of log(j+2) up to an absolute constant. For j=J use the trivial measure and H/m_J=4H+O(1), giving the same last bound. Put H_c=(2D−2log D)/3. Since H>D/2, the positive part of the last expression is at most

    C exp(H_c)/D · exp(H−H_c) (C'+3(H_c−H))_+
       ≪ exp(2D/3)/D^(5/3).

There are at most O(D exp D) terms with H≤D in the dyadic sum, which costs only O(D) in log. This proves (141.1).

On RH the Mellin transform of M_P is F_P(s)/s, with F_P given in F43. Plancherel at 1/2+d is justified by the fixed-margin summatory estimate (Perron as in F128 and the fixed-margin J_P bound). The pairing costs O(D) in the log by F43. Therefore

    log P_X(1) ≤ 2dL + O(d^(−2/3) D^(−5/3) + 1).

Taking d=L^(−3/5)/log L proves (137.1).

## F142 | Narrower terminal widths, and the consequence of a smaller atom bound

In F61–62 one can now use

    b=bitlength(X),    l=bitlength(b),
    δ_X=2^(−max(2,floor(b/2)−ceil(b^(2/5)/√l))).

On RH, log(δ_X√X) dominates L^(2/5)/log L. Thus δ_X/r→∞ uniformly by F137 and B(X)∼c_P² X/L⁴ as used in F61. Off RH the ratio tends to zero by its power exponent. The two dichotomies of F61 and F62 follow unchanged. In particular for the actual J_X of reading 04 eq. (23), at this narrower dyadic displacement

    δ_X J_X(1−δ_X) → 1 on RH,   → 0 otherwise.

The dyadic interior energy ratio tends respectively to 16 or 1. The rounded power is obtained by comparing tenth powers of integers after clearing denominators.

If a_* from F118 is smaller than 1/2, the same argument gives, for each fixed ε>0 on RH,

    log P_X(1) ≪_ε 1+L^(2a_*/(1+3a_*)+ε).                          (142.1)

Here is the adjustment including a_*=0. Choose a small fixed η>0 and an interval radius u₀>0 with local counts at u₀/H bounded by (a_*+η)R/H eventually. In F138–140 extend the final bandwidth to b₀ H with b₀ arbitrarily large but fixed, taking u₀ smaller if necessary. The same proof works with constants depending on b₀; the Fejér upper count at zero index still supplies a uniform local estimate. Integration up to u₀ now gives leading coefficient min(a_*+η,m_j+O(1/H)) in (140.1), with O_{u₀,b₀}(R/H) error. For j<J the ratio of twice this coefficient to 1+m_j is ≤2(a_*+η)/(1+a_*+η)+o(1). The trivial-measure last class gives 2/b₀+o(1). Thus for any q>2a_* /(1+a_*) choose η,b₀ to make all contributions exponentially small in R for H≥qD. Below this use the crude O((1+D)exp(qD)) log bound. Taking d=L^(−1/(1+q)) and then q sufficiently close to the infimum gives (142.1). A nonzero power in the growth of log energy on RH would consequently require concentrated local zero mass, measurable by F118.

## F143 | An exact law at the improved scale

Continue on RH. Put p=2/5, and use the upper-limit constant

    A=limsup_{L→∞} (log L) L^(−p) log P_{exp L}(1).

It has the **same value for every fixed pairing, ordinary μ, and either the supremum or the infimum over pairings taken anew at each L** in the sense explained in F146. For the infimum we give the direct comparison there. Here is a formula that uses only local zero positions and how often each local configuration occurs.

Take T through dyadic blocks, R=log T, H=log R. For a fixed real l>0 put

    d_l=l/(H R^(3/2)),
    U_l(t)=½ Σ_{|γ−t|≤R} log((9/4+(t−γ)²)/(d_l²+(t−γ)²)) − 3R/4,
    G_l=limsup_{T→∞} (H/R) log⁺ [ T^(−2) ∫_T^{2T} exp(2 U_l(t)) dt ].

Then the constant is determined by

    (9/25) A (3A/25)^(2/3) = (3/2)^(5/3) sup_{l>0} l^(2/3) G_l.     (143.1)

A zero right side means that the F137 majorant is little-oh at that scale. The limit is a limsup on each side. No regular variability of the observed energy itself is assumed. We next prove the formula and a necessary and sufficient count condition for A>0.

## F144 | Localizing the weighted transform

Let W(d)=1+∫ |1/ζ(1/2+d+it)|² dt/(1+t²), and set D=log(1/d). On T≤t≤2T,

    −log |ζ(1/2+d_l+it)|=U_l(t)+O(1).

Indeed integrate F106's completed log derivative to σ=2. At that endpoint log |ζ| is bounded; the regular part contributes −(3/2−d_l)R/2+O(1), with d_l R=o(1). Terms at distance >R in the log sum cost O(1) by summing the unit count O(log(3+|γ|)) against inverse square distance. The constants are uniform for l in compact positive intervals. In particular replacing a block of W by the integral in F143 changes its positive log by O(1).

The proof of F141 gives

    limsup_{d↓0} d^(2/3) D^(5/3) log W(d)
       = (3/2)^(5/3) sup_{l>0} l^(2/3) G_l.                         (144.1)

To verify both directions, take d=d_l for any fixed l. Then D=(3/2)H+log H−log l, so the contribution of that block alone gives the lower inequality. Conversely if the left side is positive, take a subsequence attaining it and the largest block in H≤D, at cost O(D) in log by F141. Necessarily H=(2D−2log D)/3+O(1), since exp(H−H_c)(C+3(H_c−H))_+ tends to zero outside bounded distance of H_c in F141. Thus d H R^(3/2) stays in a compact positive interval. Take a further subsequence with that product tending to l>0. Replacing d by d_l here costs o(R/H) in log: the derivative of log |ζ| with respect to log d is bounded by C R/H at these displacements from the local counts at 1/H and the summable more distant tail in F106. Equivalently use d times the completed real logarithmic derivative. This proves the upper inequality without interchanging a limsup with a noncompact optimization.

## F145 | Laplace conversion at the exact constant

For a nondecreasing E(L)≥1 with log E(L)=O(L^p/log L) at infinity, define

    V(d)=2d∫₀^∞ E(L) exp(−2dL)dL,      A_E=limsup (log L)L^(−p) log E(L).

Then

    limsup d^(p/(1−p)) D^(1/(1−p)) log V(d)
      =(1−p)² A_E [p(1−p) A_E/2]^(p/(1−p)).                      (145.1)

For the upper bound replace A_E by A_E+ε after a fixed starting point. Scale L=y(dD)^(−1/(1−p)). The normalized exponent converges on compact positive y intervals to

    (1−p)(A_E+ε) y^p − 2y.

At larger y the linear negative term dominates uniformly, giving an integrable exponential tail after rescaling. For y below a small constant use eventual monotonicity of L^p/log L to bound the positive term by its value at that constant plus the bounded initial portion. The measure factor costs O(D) in log. Optimizing over y gives (145.1) as ε decreases. For the reverse take a sequence approaching A_E and use V(d)≥E(L) exp(−2dL), choosing d=p A_E L^(p−1)/(2 log L) when A_E>0. The case A_E=0 follows by nonnegativity.

With E(L)=P_{exp L}(1) the transform V equals one plus the squared Mellin norm of F_P(s)/s divided by 2π on 1/2+d. By F43 and Plancherel its log differs from log W(d) by O(1+D) in either direction. This proves (143.1) for fixed pairings and μ. The upper estimate in (145.1) applies to each of these, and the simple inequality E(L)≤exp(2dL)V(d) with the common bound (144.1) gives the same optimal upper constant uniformly over the pairings. In detail, if a varying choice of E(L) exceeded the fixed constant along a subsequence, the lower argument of (145.1) would force a larger transformed limsup there. This proves the supremum case.

## F146 | Uniform pointwise transfer between supports

In fact the remaining infimum case follows from a direct unconditional comparison. Let P_X^μ denote the ordinary energy. Then for all X≥3,

    |log P_X(1)−log P_X^μ(1)| ≤ C log(2+log X)

uniformly in the pairing. This also supplies a different proof of the uniformity of (143.1). To see it write J_P and 1/J_P of F43 as Dirichlet series. Both have absolute coefficient mass at 1/2+1/log X bounded by a fixed power of 1+log X. Indeed the paired factors have nonconstant absolute masses ≤1/((p^σ−1)(q^σ−1)), uniformly bounded away from 1. The geometric series for the inverses therefore costs a comparable amount in the log, and the sum is O(log(2+log X)) as in F43. The two unpaired factors cost a constant. On n≤X changing the exponent to 1/2 costs at most e.

Each summatory history is obtained from the other by Dirichlet convolution with its corresponding correction. In log coordinates after undoing the square root of x, the causal shifts have coefficients divided by √n. Thus the norm through log X in either direction grows at most by the stated absolute mass, by triangle inequality on the restricted interval. The additive one is harmless. This proves the claim also for arbitrary X-dependent choices and consequently for both pointwise extrema.

## F147 | How many near-maximal clusters would positive A require?

On RH, A>0 in (143.1) if and only if there exist fixed l>0, real b₀, ε>0 and an unbounded sequence of dyadic T with

    meas{T≤t≤2T : U_l(t) ≥ 3R/4 + b₀ R/H}
          ≥ exp(R/2 + (ε−2b₀) R/H).                              (147.1)

Moreover on a sequence as in (147.1) these heights necessarily have

    #{γ : |γ−t|≤ R^(−3/2+η)} ≥ (1/2−o(1)) R/H

for every fixed 0<η<3/2, uniformly there. Thus positive A requires at least T^(1/2−o(1)) separated neighborhoods with clusters of nearly maximal normalized size at that much finer scale. Taking separation one already permits that count, by a greedy disjoint selection from a set of the displayed measure. The smaller neighborhoods around the selected heights are then disjoint.

For sufficiency integrate just the set in (147.1). Conversely A>0 gives l with G_l>0. At d_l the bound in F141 for j<J is

    log block contribution ≤ (R/H)(−c j + C_l + C log(j+2)),

and the typical j=J gives a negative constant times R. Hence some fixed bounded range of j supplies the positive limsup. There (139.1) bounds the measure by exp(R/2+O_l(R/H)) and (140.1) bounds U_l by 3R/4+O_l(R/H). Values below 3R/4−C'R/H for a large enough constant cannot supply the positive limsup. Partition the remaining bounded range of (U_l−3R/4)H/R into finitely many intervals of width less than G_l/8. Some fixed interval must supply at least half the limsup rate on a subsequence. Using its lower endpoint as b₀ proves (147.1), with a smaller ε.

Finally for every height use the j=0 bound in (138.2) and the integration in F140. If the count through R^(−3/2+η) were ≤(1/2−δ) R/H, then the cumulative bound for all smaller windows up to that radius would lose δ R/H on a log interval of length at least ηH+O_l(1) starting at d_l. The resulting log reciprocal is ≤3R/4−δηR+O_l(R/H), contradicting (147.1)'s local threshold. The upper count at that radius follows from (138.2) as well. Thus even a comb limit at the coarser 1/H scale alone does not constitute the frequency and concentration condition used here.

## F148 | An unconditional upper bound above the leading power

The critical calculation extends to the actual horizontal supremum, even when it is not attained. Let θ=Θ and L=log X. For every ordinary or paired history,

    log P_X(1) ≤ (2θ−1)L + O_θ(1+L^(2(1−θ)/(3−θ))/log L).           (148.1)

This is unconditional, with the displayed θ dependence. At θ=1 use |M_P(x)|≤x. At θ=1/2 this is F137. For the proof it is useful to retain all zeros, including those strictly left of θ, in a positive measure on a single line.

Set r=1−θ>0 and write p_a(v)=a/(π(a²+v²)) for a>0, with p₀ the unit point mass. Form the projected measure

    ν(dv)=Σ_{ρ=β+iγ} p_{θ−β}(dv−γ).

This notation denotes translation of a measure, so zeros on the edge are retained as atoms. Unit masses of ν on intervals at height t are O(log(3+|t|)) by the ordinary local count and the inverse square tail, since 0≤θ−β≤1. By convolution of Poisson kernels and the completed logarithmic derivative,

    Re ζ'/ζ(θ+x+it)
      = ∫ x/(x²+(v−t)²) dν(v) − ½ log(|t|/(2π)) + O(1)             (148.2)

for 0<x≤1, |t|≥3. The sum here is positive before subtraction of the smooth term. The identity uses the same genus-one real-part formula as F39 and holds without RH.

## F149 | Fejér kernel for the projected measure

Continue with R,H,T as in F138, and now put λ_j=H/r+j, 0≤j≤J=floor((2+θ/r)H). Then

    ∫ λ_j sinc²(λ_j(v−t)/2) dν(v)
     = R−2 Re Σ_{p≤exp λ_j} (log p) p^(−θ−it)(1−log p/λ_j)+O_θ(H+1).   (149.1)

For a direct justification integrate the real part in (148.2) at x>0 against K(iu) du/π with t replaced by t+u and K of F138. The log term integrates to −R+O(1) since ∫K(iu)du=2π. On bounded ordinates use the completed formula including the pole at 1: its Poisson term has uniformly bounded integral on compact intervals for x<r/2, and the remaining regular terms are bounded there. The convolution tends to the left side by weak approximation as x↓0; for fixed T the tails are dominated by a constant times (1+u²)^(−1) against ν, using the corresponding convolution bound for 0<x≤1. For the complex logarithmic derivative before taking real parts, move the contour from Re w=0 to Re w=2−θ−x in ζ'/ζ(θ+x+it+w)K(w). The only crossed pole is at s=1 and costs O_θ(exp(rλ_j)/T²)=o(1). For fixed x the horizontal limits vanish by the local disks and separation from zeros. On the right the Euler expansion gives the triangular prime powers exactly as in F138, now at θ+x. Sending x down to zero and bounding the powers as before proves (149.1).

We also have log⁺|1/ζ(θ+d+it)|≪_θ R/H for 1/H≤d≤1 on this high block. The proof in F91 applies with s=θ+d+it. In that contour the left line 1/4 could meet zeros. Instead shift to Re(s+w)=−1/2, where the functional equation gives the required logarithmic derivative bound. No trivial zero is crossed. Horizontal limits can use heights separated from all nontrivial zero ordinates by the unit count. In the zero term replace d/(d²+(γ−t)²) by (d+θ−β)/((d+θ−β)²+(γ−t)²). Each squared denominator inverse is bounded by this positive summand divided by d and R^(Re ρ−θ−d)≤R^(−d). Therefore the same absorption at d≥4/H works, with prime upper estimates only smaller. For smaller d the ratio bound in F91 follows also from (148.2) by the Poisson kernels or termwise comparison. This proves the stated log estimate and supplies the local weighted tail control at 1/H.

## F150 | Moment cost and the new exponent

Declare goodness as in F138 for the prime term at θ. The zero index is good because

    Σ_{p≤y} (log p) p^(−θ) (1+log(y/p)) ≪_θ y^r

by Chebyshev, taking y=exp(H/r). The cumulative projected count bound in (138.2) follows with m_j=H/λ_j≤r. The integrated estimate (140.1) follows for ζ(θ+d+it) using (148.2), now integrating against ν instead of summing over ordinates.

For the next bad index l=j+1 use y=exp(H/r)/(l+1)^(1/r). The discarded part is O_θ(R/H) by the same weighted Chebyshev bound since λ_l−log y≪_θ l+1. On the remaining band insert p^(1−2θ)≤y^(1−2θ) in F139's variance calculation. Thus

    V ≪_θ R^(−(2θ−1)/r) (l+1)^C / H.

The same moment now gives for j<J

    |E_j|/T ≤ exp(−(θ/r) m_j R + O_θ((R/H)(1+log(j+2)))),

because 1+(2θ−1)/r=θ/r. In F141 the bracket after extracting m_j R/H is consequently

    2D−2log H−((1+θ)/r)H−j + O_θ(1+log(j+2)).

At j=J use the trivial bound, with H/m_J=H/r+2H+O(1)≥((1+θ)/r)H when θ≤2/3. For larger θ this particular terminal bandwidth needs to be increased: **for all θ take J=floor((2+θ/r)H)** in F149–150. The same proof of (149.1) holds since λ_J=O_θ(H). In (138.2) use u≤c_θ sufficiently small to keep λ_J u/H≤1/2; the remaining tail still costs O_θ(R/H). With this choice the last bracket is no larger than the asserted bound after absorbing −j in the earlier bands.

Put q=2r/(1+θ). The transition height is H_c=q(D−log D). Below H=qD/2 the crude estimate is negligible, and above H=D the saving is exponential in R. In between, the bound is O_θ(exp(H_c)/D) in positive log by the same optimization as F141. This proves

    log(1+∫ |1/ζ(θ+d+it)|² dt/(1+t²)) ≪_θ d^(−q) D^(−1−q).

For bounded heights use the compact local factors as before. Take d=L^(−1/(1+q))/log L, apply Plancherel to the summatory history and multiply by X^(2θ−1+2d). The extra pairing loss from F43 is at most logarithmic in 1/d in the log estimate. This proves (148.1) since q/(1+q)=2(1−θ)/(3−θ). In particular an edge strictly beyond one half allows a smaller upper error power after removing the actual leading power.

## F151 | Reflection halves the singular part at a strict edge

A further improvement to F148 applies whenever 1/2<θ<1:

    log P_X(1) ≤ (2θ−1)L + O_θ(L^((1−θ)/2)/log L).                  (151.1)

This uses symmetry in addition to the one-sided projection. The distance b=2θ−1 is fixed and positive in this proof. When b=0 the regular component below is no longer broad and F137 applies instead.

For 0≤a≤b let q_a be a probability measure with Fourier transform

    cosh((b/2−a)ξ)/cosh(bξ/2).

For clarity this is the distribution of the vertical displacement at first exit from the strip 0<x<b, starting at x=a. Equivalently it has density for 0<a<b given by the sum

    sin(πa/b)/(2b) · [1/(cosh(πy/b)−cos(πa/b))
                         +1/(cosh(πy/b)+cos(πa/b))].

This formula follows by mapping the strip to the upper half-plane by exp(iπz/b) and pulling back the Poisson kernel on the two rays. For boundary data exp(iξy) on both sides, the bounded harmonic extension is exp(iξy) times the stated cosh quotient by direct differentiation and uniqueness. At a=0,b use the unit atom at zero. This proves positivity, normalization and the Fourier formula. For |y|≥1 the densities have uniform exponential tails with b fixed.

By multiplication of transforms,

    p_a+p_{b−a}=(δ₀+p_b)*q_a.

Use the reflected pair β+iγ and 1−β+iγ with a=θ−β. Counting all zeros, including the fixed points of reflection, set

    μ=½ Σ_ρ q_{θ−β}(dv−γ),      ν=μ+p_b*μ.

These are locally finite with O_θ(log(3+|t|)) unit counts. Moreover

    p_b*μ = ½ q_{b/2} * p_{b/2} * ν.                              (151.2)

This identity follows for each reflected pair by the Fourier formula (use exp(−b|ξ|)/(1+exp(−b|ξ|))=exp(−b|ξ|/2)/(2cosh(bξ/2))), then by positive summation. No division of a distribution-valued Fourier transform is necessary.

By (148.2), uniformly on T/2≤t≤3T,

    (p_{b/2}*ν)(t) = R/(2π) + O_θ(R^(1−c_θ)+1)

with c_θ>0. Indeed on the fixed line θ+b/2 the complex log estimate F91 and Cauchy bound ζ'/ζ by a sublinear power of R. Convolution with q_{b/2} preserves this estimate in the inner block by exponential decay and the unit count. Thus the second part of ν has a **continuous density** R/(4π)+O_θ(R^(1−c_θ)+1) even throughout |v−t|≤1 at T≤t≤2T. This is the part which cannot participate in fine concentrations.

## F152 | New bandwidth optimization

Use J=floor((2+θ/r)H) and λ_j=H/r+j as in F149–150. The broad density in F151 contributes at least R/2−O_θ(R/H) to the left side of (149.1), by integration over |v−t|≤1, since the kernel has integral 2π and outside mass O(1/λ_j). At a good j, in the small window of scaled radius u≤c_θ this leaves

    μ{|v−t|≤u/H} ≤ (R/H)(m_j/2+C_θ/H+C_θ u²).

Restoring the broad part adds O_θ(u R/H). The linear term, like the quadratic term, integrates to O_θ(R/H) against du/u. Therefore (140.1) now uses m_j/2 in the leading coefficient, with the same measure saving (139.1) as modified by F150, namely (θ/r)m_j R. The new bracket in F150 after extracting m_j R/H becomes

    D−log H−((1+θ)/r)H−j+O_θ(1+log(j+2)).

The last class satisfies the corresponding upper bound without the −j by the length chosen. Set q=r/(1+θ) and optimize as in F150. The weighted log norm is O_θ(d^(−q) D^(−1−q)), giving the asserted exponent q/(1+q)=(1−θ)/2. This proof also shows that at the strict edge the limiting projected mass on the scale 1/log log T has normalized atoms no larger than r/2, whereas the one-sided calculation alone gave r.

## F153 | Which edge zeros can actually contribute to a terminal direction?

Return to F57–60 and write u=log X, a=Θ−1/2. Suppose a>0. If the edge is attained let k be the supremum of the orders at points ρ=Θ+iγ on it. Define the set S to be empty for an unattained edge or k infinite, and otherwise

    S={ρ : Re ρ=Θ, ord_ρ ζ=k}.

Use each point of S only **once**. With the empty convention also on RH, the weak limit space K_* in F58 can be replaced by the smaller space for the simple Blaschke product B_S over S. In particular the angle bound (59.1) holds with just this set in the product. Even an attained edge makes no contribution to limiting angles if edge multiplicities are unbounded.

For finite k and nonempty S define

    l(P,u)=exp(a u) u^(k−1)/√P_X(1).

This is uniformly bounded. Along any sequence of cutoffs and supports the normalized reversed histories converge weakly to zero **if and only if** l(P,u)→0. When S is empty they always converge weakly to zero. The next sections give the proof and a window version for the actual overlap angle.

## F154 | Fixed edge functionals and a lower bound without an exponent loss

Let H_P be the Hardy multiplier of F57, write b_ρ(s)=(s−ρ)/(s+conjugate(ρ)−1), and put

    R(s)=(s−1/2)(s−1)/(s(s+1)^12).

Use complex test kernels by bilinear integration in the time coordinate, equivalently ordinary weak convergence with the conjugated test. For any fixed edge zero of order j the multiplier H_P/b_ρ^j is in H², with norm bounded independently of the support, and depends strongly continuously along the compact subsequences of F57. Convolving with the unreversed history in F58 gives exactly R/b_ρ^j. Its inverse at u is

    exp((ρ−1/2)u) [c_ρ u^(j−1)+lower terms] + O_ρ((1+u)^12 exp(−u/2)),
    c_ρ=R(ρ)(2a)^j/(j−1)! ≠0.

This follows from the ordinary principal parts of a proper rational function. Cauchy–Schwarz therefore gives

    √P_X(1) ≫_ρ exp(a u) u^(j−1)

at every sufficiently large X, uniformly in the support. The absence of a conjugate oscillation in this particular test is useful.

When k is finite, repeat F58 with any finite subproduct that removes arbitrary factors strictly below the edge, all edge factors of order below k, and at most k−1 copies at each point in S. Each inverse contribution divided by the norm tends to zero by the bound just proved. If k is infinite, every finite subproduct works by choosing a point of larger order than every order in that finite list. The density argument of F58 gives precisely the smaller model space asserted in F153. If l→0 all finite subproducts work even at finite k, so every weak limit is zero. In the other direction take a subsequence on which l tends to a strictly positive number and H_P converges strongly. For any fixed ρ∈S the bilinear test above then has modulus tending to |c_ρ| lim l>0, so weak convergence to zero is impossible. This proves F153.

More precisely, extract a subsequence on which exp(iγu) tends to a phase e_ρ for each ρ∈S and l tends to l₀. Call the limiting correction J in F43. In the simple exponential system exp(−(ρ−1/2)v), the coefficient of each frequency in any weak limit is

    l₀ e_ρ · k J(ρ)/(ρ ζ^(k)(ρ)).                                (154.1)

Here coefficient means the continuous coordinate given by the test H_P/b_ρ^k in the limit, divided by its value at ρ. It annihilates every other simple edge exponential and has nonzero value at its own point. Substitution of H_P and c_ρ gives the formula. The closed span of those exponentials is the time representation of K_{B_S}, by the reproducing kernel property and conjugate symmetry of S. The formula does not presume convergence of arbitrary partial sums in that system. For finite S it is the ordinary finite sum expansion.

## F155 | A fixed window of the actual angle detects survival

For any fixed w>0 let q_X be the actual cosine of F59 and use the same support through each window. Define

    A_w(P,u)=max_{0≤v≤w} √(P_{exp(u−v)}(1)/P_{exp u}(1)) |q_{exp(u−v)}|.

For every sequence in the nonempty S case,

    A_w(P,u)→0   iff   l(P,u)→0.

For empty S it always tends to zero. The same conclusions hold if the maximum is replaced by the L² norm over v∈[0,w].

Indeed take any subsequential weak limit f of F58. The weighted window profile before absolute value converges uniformly to

    Q(v)=∫₀^∞ f(v+t) exp(−t/2) dt.

The normalized D histories converge strongly to the displayed kernel uniformly by F59, and its right shifts over [0,w] form a compact family of tests. If l→0 this proves the forward vanishing result. If l₀>0, Q cannot vanish identically on any open subinterval: the distributional identity Q'=Q/2−f would give f=0 there, contrary to (154.1) by the following local extraction argument.

Fix ρ∈S and an open interval I inside (0,w). There is a smooth complex test supported in I whose bilinear integral against exp(−(ρ'−1/2)v) is zero for every ρ'∈S other than ρ and nonzero for ρ itself. For a finite list use a small smooth bump with nonzero transform at ρ, acted on by the constant-coefficient differential polynomial with the required zeros. For the remaining high conjugate pairs put h_γ=π/|γ|. The two-point probability on 0,h_γ with weights proportional to 1,exp(a h_γ) annihilates both signs at that γ. By Run 107 THREE REPORT.md T8a (in the run directory of F1, sibling THREE), the sum of 1/|γ| at any fixed real part >1/2 is finite. Thus the high tail can have total length less than any specified fraction of |I|. Its infinite convolution exists as the law of the sum of bounded shifts with summable lengths. At the fixed target the product is nonzero by the strict height ordering in the tail and summable deviations from one. Convolve the finite test with that probability, translating within I as necessary. This produces the stated test and, by continuity on the closed span, its normalized coordinate is exactly the one in (154.1). This proves the window assertions even for edge sets with arbitrarily close pairs of ordinates.

For nonempty S the unweighted maximum of |q| has the same vanishing criterion when the normalized energy ratio over that window is bounded below. The weighted version above needs no such condition. The window can equivalently use the slope readout at the half-height crossing of F60 by the uniform error there.

## F156 | Extending the finite interval from 104 to 4096

Starting from F39–40, a second method using the real Hardy sign finds 3542 additional disjoint sign changes between heights 104 and 4096. A horizontal count at 4096 gives **3573 nontrivial zeros of positive height through 4096, all simple and on the critical line**. There is no ordinate table in the input. The first 31 are the F39 enclosures. The new intervals have integer endpoints in units of 1/32 and are specified reproducibly below. This also improves the unconditional terminal angle bound.

The installed menu has no Hardy sign scanner or Euler–Maclaurin zero-count operation. Use the supplied arithmetic calculator for the logarithms, sine, cosine and integer square roots of the initial factors, explicit fixed-point recurrences to propagate the grid, and the native signed comparisons below. The first run is reproduced by the following commands in FOUR:

    python3 scan_input.py 4096 32 > scan4096.in
    g++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined scan.cc -o scan
    ./scan 4096 3328 131072 < scan4096.in > scan4096.dat
    python3 scan.py 4096 32 > scan4096.log
    ./scan 4096 131072 131168 h < scan4096.in > horiz4096.dat
    python3 certify4096.py
    python3 angle4096_refine.py

The bracket file scan4096.brackets has SHA-256 3ad81168ddae9f5aaec6244ee04d2ee5c41303791ed3ddbe59f73c5ac6cdabc7. Each row is the new positive index and its two bracketing numerators. The following details allow reproduction without the local scripts.

## F157 | Integer grid recurrence and certified error

Use grid unit 1/Q with Q=2^56. Use M=4096, h=32, heights t=k/h from 104 to 4096. The following bounds also cover M=8192, h=64, heights from 4096 to 16384. On each grid compute

    ζ(s) = Σ_{n<M} n^(−s) + M^(−s) C(s) + remainder,
    C(s) = M/(s−1)+1/2 + Σ_{j=1}^8 (B_{2j}/(2j)!) (s)_{2j−1}/M^(2j−1),

where (s)_r is rising and the Bernoulli numbers through B₁₆ are

    1/6, −1/30, 1/42, −1/30, 5/66, −691/2730, 7/6, −3617/510.

Euler–Maclaurin with the periodic Bernoulli remainder bounds the error for 1/2≤σ≤2 by

    2ζ(16) M^(1−σ) (max_{0≤j<16}|s+j|/(2πM))^16 /(σ+15).

This follows by taking absolute values in the Fourier series of the periodic B₁₆. It is below 3·10^(−10) for the first grid and 3·10^(−7) for the second. The formula uses the initial sum through M−1.

For each n through M start with floor(Q/√n) by integer square root, and a complex grid approximation to exp(−i log n/h) within two units in each component. scan_input.py uses the 76-trit intervals of samcalc_v3_0.py and asserts this width after flooring the lower endpoint. Complex multiplication always floors both components after computing the exact Gaussian product. Raise the phase to the initial index k by binary powering, multiply by the initial amplitude and advance with one complex multiplication per site. The sum through M−1 is exact in grid units. Save the M-th term separately. For horizontal samples instead raise to the fixed top index and multiply at each step by n^(−1/64) (second grid 1/128), obtained by six (seven) successive square roots starting at 1/n with downward rounding; after the first, the derivative of the root map may exceed one but the relative errors are bounded by summing at most 2√n/Q per stage. Each grid multiplication of phases costs <2/Q before propagation. The input phase modulus error is <3/Q. A phase power of degree k has total absolute error ≤(1+6/Q)^k−1 by the product tree bound (including repeated multiplications even when reused). Including amplitude rounding and its initial product, each final term error is ≤(7k+10)/Q on the vertical grid for the present k, using k≤2^20. Even allowing 128 further horizontal steps, the term error is bounded by (7k+10+128·3000)/Q by the relative root bounds and triangle inequality. Summed over the terms these bounds are below 10^(−7) and 10^(−6) respectively.

All parts of C are computed in grid units. Use exact division with downward rounding in each component of M/(s−1). Build rising products successively with (s+j)/M, j=0,…,14, multiply the odd ones by the floored Bernoulli coefficients above and sum. The modulus of each small factor is ≤2.01; the factor errors are ≤2/Q, and products of length at most 15 cost at most 60·2.02^15/Q in error by telescoping. Thus the total error of C is <10^(−8), even bounding each Bernoulli coefficient by one for rounding propagation. Also |C|≤42 on these grids by the explicit sum and M/|t|≤4096/104. Combining the errors including the separate M-th term gives safe complex error 10^(−6) for the first grid and 4·10^(−6) for the second. The fixed-point scan uses 128-bit signed products and sums with the undefined behavior sanitizer enabled. All unscaled components of the propagated phase and terms have magnitude below 2; the final additions are performed before any narrowing. The Euler corrections use arbitrary-precision integers.

## F158 | Hardy signs and independent total count

For each t in F157 use the continuous theta function

    θ(t)=Im log Γ(1/4+it/2)−(t/2)log π,   θ(0)=0.

On t≥104 it differs from t(log(t/(2π))−1)/2−π/8 by <0.02. Indeed the log Gamma main expression at z=1/4+it/2 differs in imaginary part from the simplified expression before subtracting (t/2)log π by at most 1/(16t)+1/(8t), using log(1+x)≤x and the arctangent bound. The 1/(12z) correction costs ≤1/(6t), and the integral remainder after it costs ≤∫₀^∞ du/(12|z+u|²)≤π/(12t). This fixes the branch by Stirling on the right half-plane. Evaluate the simplified formula at scale Q by binary reduction to [1,2] and 24 terms of the atanh series, flooring products and divisions. The π numerator on that grid is 226375608064910088 (also obtained from the F129 Machin formula). In the atanh series the argument is ≤1/3, so propagation of the initial argument error costs <3 grid units, each subsequent odd power costs <5 units including the squared-argument error by summing the geometric recurrence, and division and doubling cost altogether <400 grid units. The series tail 3·3^(−49) is smaller than one unit. At most 13 copies of log 2 and the initial scaling and division by 2π cost <10⁴ units in log, so the total angle approximation error including arithmetic is <0.021.

Take the nearest multiple j of π/2 to this approximate theta. Since exp(iθ)ζ(1/2+it) is real by the functional equation, its sign is the sign of component number j modulo 4 in

    (Re ζ, −Im ζ, −Re ζ, Im ζ).

The direction error is at most π/4+0.021, strictly less than π/2. Discard a grid point when the computed component magnitude is ≤10^(−6) (second scan 4·10^(−6)). Each consecutive change among retained signs forces a distinct zero in the open interval. The recurrence prints indices beginning at 32. In the first scan the first bracket has numerators 3374,3375. There are 3542 changes through 4096.

To rule out missed zeros, compute ζ on 1/2≤Re s≤2 at height 4096. The 97 samples of step 1/64 have least computed real part 87670285939992330/Q. On every disk of radius 1/4 about that horizontal segment Euler–Maclaurin bounds |ζ|≤700. Indeed the initial absolute sum at 1/4 is ≤1+4M^(3/4)/3, the correction factors have |C|≤3 at the top height and the remainder is <1 by the same estimate with σ≥1/4 and t changed by ≤1/4. Thus |ζ''|≤22400 by Cauchy, and linear interpolation of the real part costs at most 22400/(8·64²). Including the fixed grid error leaves strictly positive real part. To the right of 2 use absolute summation of ζ−1, with sum less than 1. Thus the argument from the right lies between −π/2 and π/2. The simplified theta at the endpoint has numerator 808660597334823750559 and differs from 3572π by less than π/4 even with the stated error. The argument principle in the form N(T)=1+θ(T)/π+arg ζ(1/2+iT)/π now forces N(4096)=3573 by integrality. This matches the full list with multiplicity and proves simplicity and completeness. Ordinary native comparison FOUR_TOP4096 returned COMPLETED, EXACT_SIGNED_LOG sign 1 for the interpolated lower margin.

## F159 | Further extension to 16384

Repeat with the second parameters of F157. The inputs and reproduction commands are

    python3 scan_input128.py 8192 64 > scan8192.in
    ./scan 8192 262144 1048576 < scan8192.in > scan8192.dat
    python3 scanlarge.py 8192 64 > scan8192.log
    ./scan 8192 1048576 1048768 h < scan8192.in > horiz8192.dat
    python3 horizontal1024.py > scan8192_1024.in
    ./scan 8192 1048576 1050112 h < scan8192_1024.in > horiz8192_1024.dat
    python3 certify16384.py

The second bracket file scan8192.brackets (sha256 bccec8d05189ad6984def204f3eda180af8d2e5278c33499e2b09ac12ca3719a) has 14332 additional changes. It uses denominator 64, starts after 4096, and ends at index 17905 with bracket (1048547,1048548)/64. The second top height has computed theta numerator 4053051033485289016223, within π/4 of 17904π including the error.

The first horizontal attempt at 16384, step 1/128, had minimum real part only 0.03075289 near the left endpoint. The Cauchy interpolation allowance 38400/(8·128²) was too large to certify positivity. Use three further integer square roots to obtain the 1/1024 phase-independent amplitude shift. In the horizontal error estimate F157 allow 1536 steps and 3000 relative grid units for the ten roots (each stage adds at most 2√n units before contraction of the previous relative error). The per-term absolute bound becomes (7·2^20+10+1536·3000)/Q, the sum <1.4·10^(−6), and the separate last term times C still leaves error below 4·10^(−6). With M=8192 the disk bound is 1200, giving |ζ''|≤38400. All 1537 grid values are at least 2215979522366101/Q in computed real part. Subtracting 4·10^(−6)+38400/(8·1024²) leaves a positive margin. Native task FOUR_TOP16384 returned COMPLETED, EXACT_SIGNED_LOG sign 1 for this comparison. The total count is therefore 17905 by the same argument, proving the extended claim.

## F160 | Refined uniform terminal angle bound

For every bracket with upper endpoint b/h add floor(10^18/(1/4+(b/h)²)) in units 10^(−18) to the critical contribution. For the first 31 use the endpoints in F59. The resulting lower totals in these units are 22804288505763104 at 4096 and 23008813454849020 at 16384. The first attempt FOUR_ANGLE4096 used F59's upper total 23156741639/10^12 and gave a remaining 0.000352453133236896, **above** the target 1/3000. Native sign 1 confirmed the missed comparison. One can recover the elementary remainder in the harmonic upper bound at n=4096:

    H_n−log n−γ_E=Σ_{j≥n}(log(1+1/j)−1/(j+1)) ≥ 1/(2(n+1)),

by integrating 1/t−1/(j+1) from j to j+1 and summing the lower rectangles for the resulting inverse squares. The F59 budget therefore decreases by 1/16388. FOUR_ANGLE4096B confirmed sign −1 against 0.000292. After the second grid the remaining upper bound is

    17803088523328253/204850000000000000000 < 0.000087.

FOUR_ANGLE16384 compared it to 1/10000 with sign −1. All five native tasks F158–160 completed using GEN5_SIGNED_LOG_COMBINE, status EXACT_SIGNED_LOG, with no declared control or control_outcome. The ordinary first comparison was retained with its actual positive sign. The inputs use the keys with suffix .json in FOUR and returns are retained under evidence/.

Thus in (59.1) the squared cosine has uniform limsup <0.000087, and the limiting lower fraction in (63.1) can use (1−0.000087)^m. These statements transfer finite critical enclosures to the terminal geometry regardless of the location of any higher zeros.

## F161 | A fixed real weight at every dyadic cutoff

The disk bound F131 also gives a fixed-parameter result for the fully raw prefix. For u∈[0,1] let

    V_X(u)=Σ_{n≤X} μ(n) (n/X)^u.

For X=2^N the following holds simultaneously for all u outside a set of Hausdorff dimension zero:

    log(1+|V_X(u)|)/log X → Θ.

This is a single real sum with no frequency grid, and the parameter stays fixed for the whole sequence. At any bounded u interval in [0,∞) the same proof applies. The conclusion holds also if the n-th weight is replaced by

    ∏_{r=n}^X (1−u/r),

with an additive O(1+log X) change on [0,1], by the log product expansion for n≥2 and the bounded remaining n=1 term. Thus one can read it to additive O(1) further error by rational rounding of u to 3N binary places for each N: the product changes by at most |Δu| times the harmonic sum. F130's margin applies uniformly in this interval under RH. In particular the arithmetic comparison then passes eventually at every u on RH, and fails eventually outside the dimension-zero exceptional set off RH.

### Sublevel covering

Use A(s) from F126, with s=−u here. On the disk of radius √L it has modulus ≤exp((Θ+o(1))L) by F131. Given a fixed ε>0 and a freely chosen large K, take a fixed zero ρ with β>Θ−δ, δ sufficiently small in terms of ε,K. Then |A(ρ)|=|ρ−1|X^β. On a fixed disk of radius M about ρ containing [−1,0], use Jensen at radius √L/2 about ρ. There are at most (2δ+o(1))L/log L zeros in radius 4M. Remove the zeros in a disk of radius between 3M and 4M without boundary zeros by the corresponding Blaschke factors. The remaining log modulus is harmonic and bounded above by (Θ+o(1))L; at the center it is ≥(Θ−δ+o(1))L. Harnack bounds it below by (Θ−2δ−o(1))L on radius M. Outside disks of radius L^(−K) about the removed zeros each factor costs at most K log L+O_M(1) in negative log. Choose δ with (2+2K)δ<ε/2. This proves the lower bound |A|≥X^(Θ−ε/2) there for large X. The explicit correction X^s(s−1) on the negative segment is bounded and g is bounded, so the claimed sublevel set |V_X|<X^(Θ−ε) is covered by O(L) intervals of length 2L^(−K) (it suffices to take ε<1/4). The limsup set on dyadic X has dimension at most 2/K by direct summation. Let K grow and take a countable sequence of ε decreasing to zero. The uniform upper estimate is partial summation as in F131.

The same covering proof with a fixed disk containing any prescribed compact imaginary segment gives the analogous assertion for the modulus of the complex sum Σ μ(n)n^(−it) with fixed real t. The use of a near-edge zero chosen after K matters: interpolation with only one fixed Taylor order proportional to L/log L would by itself give a fixed-power sublevel width.

## F162 | Extension through height 65536 and a precision-change correction

Use F157–158 at Q=2^60, t=k/64, with three bands:

| M | starting height | ending height | new sign changes | accumulated positive count |
|---:|---:|---:|---:|---:|
|16384|16384|32768|21519|39424|
|24576|32768|49152|22883|62307|
|32768|49152|65536|23771|86078|

The accumulated column counts brackets and the initial F159 zeros. The independent count at the final height establishes completeness in all three bands. The signed components at the two common endpoints agree in sign across the two EM choices. Each band is processed with both endpoints included. The bracket denominators are 64 throughout.

    g++ -O3 -std=c++17 scan60.cc -o scan60
    python3 scan_input60.py 32768 64 > high.in
    for M in 16384 24576 32768; do
      A=$((2*M-16384))
      B=$((2*M))
      ./scan60 "$M" "$((64*A))" "$((64*B))" < high.in > "high$M.dat"
      python3 cert60.py "$M" "$A" "$B" > "cert$M.log"
    done
    ./scan60 32768 4194304 4195072 h < high.in > top65536.dat
    python3 verify60.py

The three vertical raw data files use the same initial phase arrays truncated at the indicated M. Their creation was batched in three parallel workers. The initial phase analysis in high60.py changed the working unit to 2^60 but retained the binary range shift bitlength−57 suited to 2^56. In a portion of the first band the argument to atanh was too large for its specified remainder bound. It produced 32519 changes there, incompatible with the count scale. The high*.brackets and high*.log from this first analysis are excluded. The error is in the theta approximation only. The raw data contain the sums and endpoint phases from scan60.cc with no theta operation. cert60.py applies bitlength−61, giving a mantissa in [1,2), and recomputes all three analyses on those raw data. The corrected files and their SHA-256 identifiers are

    cert16384.brackets  7518981969e1184eaeea6eb8812e52984b527a623cb57e361948b38cbdfaf37d
    cert24576.brackets  9e359019757333a17649fade3ace0085ed832dd39b77a25d250446cd36b3754f
    cert32768.brackets  490bdb6431bfa65cff0ddea7c0d69be0c3e133ef66c20389375a8457397f13ef

The F157 rounding bounds at this scale give a per-term error at most (7·2^22+10+768·4000)/2^60, including the 768 horizontal steps when used. The nine amplitude root extractions have relative errors totaling at most 4000 grid units in this normalization. Even multiplied by 32768 this bound costs less than 10^(−6). The 16th-order EM remainder at |t|≤2M, M≤32768 is below 6·10^(−7) by F157. The correction and final rounding fit in the total 4·10^(−6) allowance. Here 128-bit signed multiplication is safe since the amplitudes and phases stay below 2 in modulus and 8Q²<2^127. The terms before division are thus bounded, and the accumulated sums use 128 bits. The corrected angles use 28 atanh terms and the same binary arithmetic proof as F158. At most 15 copies of log 2 are needed. The preliminary high60.py analysis has no role in these bounds.

## F163 | A rotated horizontal test and the new terminal bound

At 65536 the critical value itself has negative real part. A positive half-plane can still be used **without** moving the requested height. The functional Re ζ+Im ζ at the top endpoint is positive. In fact the least computed value over the 769 samples of spacing 1/512 across [1/2,2] is

    433555536880480821/2^60.

On disks of radius 1/4 the absolute EM bound is ≤3300 by the same computation as F158 with M=32768. Cauchy yields a second derivative bound 105600 for ζ, hence <150000 for the real linear functional. The interpolation cost 150000/(8·512²) plus 8·10^(−6) leaves strict positivity. For σ≥2 use √2(ζ(2)−1)<1. Consequently the argument from the right lies in (−π/4,3π/4). With the corrected scale the simplified theta and π numerators are respectively

    311769344607457064172015,     3622009729038561421.

Thus θ/π is between 86076.30 and 86076.40 even after the 0.021 angular allowance. In the count formula this gives a unique integer 86078. The bracket sum agrees, proving **all 86078 positive nontrivial zeros through 65536 are simple and critical**, and likewise for their conjugates.

The F160 lower sum through these ordinates is 23070042195568044/10^18, giving the remaining upper bound

    26301904935180933/1024250000000000000000 < 0.00002568.

Native GEN5_SIGNED_LOG_COMBINE tasks FOUR_TOP65536 and FOUR_ANGLE65536 returned COMPLETED, EXACT_SIGNED_LOG signs 1 and −1 respectively for the horizontal margin and the comparison against 3/100000. These are ordinary comparisons without control_outcome, with input files named by key and copies of the returned receipts under evidence/. verify60.log contains the exact values for the tighter inequality above. In F59 and F63 use 0.00002568 instead of the earlier squared cosine allowance. In particular the unconditional liminf of y/r in F59 exceeds 0.999987, and for every fixed m≤1000 the lower fraction in (63.1) exceeds 0.974.

## F164 | A single deterministic real parameter for the raw products

One can remove the exceptional choice from F161. The following algorithm constructs one computable u_*∈[1/4,1/2] such that

    log(1+|Σ_{n≤2^N} μ(n) ∏_{r=n}^{2^N}(1−u_*/r)|)/(N log 2) → Θ.

At each N a rational finite-stage value is equally good. No zeta zeros enter the construction. Its aim is a common parameter; it uses more work than the F132 bit test.

Start with a closed dyadic interval length H^(−6) in [1/4,1/2], for example the leftmost one, H=64. For every integer H≤N<H² form the polynomial

    P_N(u)= [Σ_{n≤X} μ(n) ∏_{r=n}^X (1−u/r)] through degree 100N,  X=2^N.

The notation “through degree” means Taylor truncation at zero, and all the coefficients are rational. Split the parent into H^6 equal closed intervals (sharing endpoints). Take the leftmost child whose distance from the real part of every root of every nonzero P_N in the stage is ≥H^(−12). Skip identically zero polynomials in the rule. Each of fewer than 100H⁴ roots excludes at most four children. Since H^6>400H⁴ there is a permitted child. Comparisons and ties use exact real algebraic arithmetic, for example real root isolation of the real and imaginary polynomial equations and algebraic comparison with the dyadic endpoints. Replace H by H² and repeat on that child. The lengths match for the next stage. The nested intervals determine u_* uniquely. One need not solve any polynomial of degree comparable to X; for example the products are formed backwards truncated after 100N terms.

### Why avoiding these algebraic roots suffices

On the complex region Re u≥1/8, |u|≤1 the truncation error is ≤X Σ_{j>100N}(1+log X)^j/j!=o(1) since the elementary symmetric terms are bounded by the harmonic power divided by j!. The whole product sum differs from V_X(u) by O(1) there: each error after the first site is O((n/X)^(Re u)/n) by the log expansion, including the difference between the harmonic sum from n to X and log(X/n). The first site costs a bounded amount. Thus with A from F126,

    A(−u) = g(−u) P_N(u) + O(1)                                 (164.1)

uniformly in this region. Here g(−u) is analytic and nonzero throughout the smaller disks used below.

The Jensen proof of F161 gives the following more quantitative statement. Given ε∈(0,1/4), all points of any fixed compact segment thickened by a fixed small width satisfy |A(−u)|≥X^(Θ−ε/2) except within N^(−20) of at most O_ε(N) zeros of A(−u). Apply it with a fixed disk containing the region of (164.1), K=20 and sufficiently small δ. In particular P_N cannot vanish identically for large N, by choosing a point outside those disks in the region where (164.1) holds.

For any point u in the chosen child choose a circle centered at u with radius between H^(−12)/4 and H^(−12)/2 missing all the exceptional disks. This is possible since their total radial length is O_ε(N^(−19))=o(H^(−12)). The whole circle and interior lie in the region of (164.1). On the boundary the large lower bound allows Rouché in (164.1). The polynomial has no root in the disk by construction and g(−u) has none there. Thus A(−u) has none. Minimum modulus gives the same lower bound at the center. F161's upper estimate is uniform there for real parameters. This proves the assertion for the fixed u_* as well as for every choice of stage midpoint. For the actual finite comparison one may use the full product at the rational midpoint, clearing denominators, or simply P_N at that midpoint. Both obey the single F130 margin on RH and eventually exceed it in absolute value otherwise.

## F165 | A quantitative single scalar at an attained edge

Apply the F164 parameter construction to the polynomial with the simple extra rational weight 1−n/X. One may make the same u_* serve both F164 and the present assertion by avoiding both lists of polynomial roots. Indeed 800H⁴<H^6 from H=64 onwards. Define

    W_X(u)=Σ_{n≤X} μ(n) (1−n/X) ∏_{r=n}^X (1−u/r).

At dyadic X, whenever Θ is attained, including RH,

    log |W_X(u_*)| = Θ L + O(L^p/log L),
    p=2/5 on RH,     p=(1−Θ)/2 for Θ>1/2.                         (165.1)

For an unattained supremum log(1+|W_X(u_*)|)/L→Θ. As before the assertions hold for the finite rational stage midpoint as well. In particular at X=2^N the single absolute comparison against

    2^(ceil(N/2)+ceil(N^(2/5)/√bitlength(N)))

passes eventually on RH and fails eventually otherwise. This sharper prescribed margin is the benefit of tapering by a single linear factor. The zero avoidance construction itself uses only truncated rational polynomials, with neither Θ nor p in the rule.

### Entire residual with the cutoff value canceled

Set

    D_X(s)=g(s) X^s s ∫₁^X M(x)x^(−s) dx/x − X^s(s−1),
    R_X(s)=D_X(s) g(s−1) − D_X(s−1) g(s),

where M is the ordinary Mertens prefix. The two boundary terms M(X) cancel exactly on partial summation. Thus on a fixed neighborhood of the F164 parameter segment,

    R_X(−u)=g(−u)g(−u−1) P_N^taper(u)+O(1),

with P_N^taper the truncated product polynomial of the new reading. The explicit corrections X^s and X^(s−1) are bounded there and both g factors are nonzero. At a fixed zero ρ with β≥1/2,

    R_X(ρ)=−X^ρ (ρ−1) g(ρ−1) ≠ 0.

Here ρ−1 has strictly negative real part and nonzero imaginary part.

On |s|≤√L the crude bound exp((Θ+o(1))L) follows as in F131 by splitting at Θ+η and using the complementary integral to infinity on the right. This already gives the unattained claim by the same Jensen and Rouché argument. For the sharper bound write E=L^p/log L, d=E/L and use the full transformed norm of F141 or F152. At either displacement d or d/2 above Θ one has

    ∫₁^∞ |M(x)|² x^(−2(Θ+d)) dx/x ≤ exp(O(E)),

and similarly at d/2, by the displayed optimization in those sections. If σ≤Θ+d use Cauchy–Schwarz on the finite integral defining D_X with the norm at d. The other factor after multiplication by X^σ costs ≤√L X^(Θ+d). For σ>Θ+d use

    D_X(s)=−g(s) X^s s ∫_X^∞ M(x)x^(−s)dx/x

and the norm at d/2. The other factor now costs at most X^(Θ+d/2)/√d. Consequently on the disk |s|≤E/log L the two entire functions D_X and R_X have upper log ≤ΘL+O(E), since the Gamma growth on that disk enlarged by one is exp(O(E)). This argument uses only the integrated energy estimate; the untapered M(X) boundary term would prevent this particular deduction.

### The lower estimate

At any fixed attained point ρ the log magnitude is ΘL+O_ρ(1). Jensen at radius E/(2 log L) about ρ gives O(E/log L) zeros in any fixed compact disk there since p is fixed positive. Remove the local zeros by the F161 Blaschke argument. The remaining log is ≥ΘL−O(E) in the compact inner disk by Harnack. Off disks of radius N^(−20), the loss on restoring all the factors is O(E), retaining the same lower estimate. Repeat the F164 circle choice and minimum modulus argument with P_N^taper. This proves (165.1). The same counting of small disks as in F161, now with any fixed power N^(−K) and constants allowed to depend on K, proves (165.1) also for almost every fixed u in [1/4,1/2], with a dimension-zero exceptional set.

## F166 | The horizontal frontier at a power of the logarithm in colors

F93 addresses a width shrinking at the scale 1/log m. A complementary formulation works on every fixed vertical line and identifies a potential extra cost from large reciprocal values to the right of all zeros. For Θ<σ<1 put

    τ(σ)=limsup_{t→∞} log(1+log⁺ |1/ζ(σ+it)|)/log log t.

Extend by zero for σ≥1. For 0<a<1/2 define

    σ_a=sup({Θ} ∪ {σ∈(Θ,1) : τ(σ)>1−a}).

Use integer colors m→∞, n=ceil(m^(1/a)), X=2^n, B=bitlength(n). For b₀≥1/2 consider the rational test for rational b₀

    1+Σ_{j=1}^X max(0,±S_m(j))² /
         (j(j+1) 2^floor((2b₀−1)floor(log₂ j))) ≤ 2^ceil(n/B²),     (166.1)

with S_m the actual raw prefix of F93. Then

* For b₀>σ_a, (166.1) holds for every sufficiently large m uniformly for both signs and all supports.
* For b₀<σ_a, there are arbitrarily large m at which it fails for both signs and all supports simultaneously. If b₀<Θ it fails at every sufficiently large m.
* Always Θ≤σ_a≤Θ+(1−Θ)a. In particular Θ is the infimum of these frontiers as a decreases to zero. The entire interval 0<a<1/2 gives the same frontier Θ exactly when τ(σ)≤1/2 at every σ>Θ.

Here all supports means μ and all the matched choices of F69. There is no smoothing at the upper end in (166.1). At a rational exponent a the prescribed n also uses only integer comparisons. The frontier statement leaves equality at b₀=σ_a unspecified.

## F167 | The reciprocal order and the upper implication

For Θ<1 the function τ is convex and nonincreasing in (Θ,1), bounded above by (1−σ)/(1−Θ), and strictly decreasing wherever positive. To verify these claims use the analytic branch f=−log((s−1)ζ(s)/s) on Re s>Θ. Define the corresponding order for log(1+|f|) in place of log(1+log⁺|1/ζ|). Three-lines on f(s)exp((s−it)²) gives convexity for this modulus order: for any larger endpoint exponents the bounds on the two vertical lines cost powers of log(3+|t|) with those exponents. The modulus order is at most 1 by local disks and zero for σ>1 by absolute convergence. Nonnegativity, monotonicity, the upper chord and strict decrease when positive follow. The real-part order is at most the modulus order. For the reverse, (the following uses no RH) on a fixed line σ₀>Θ the bound Re f≤C(log(3+|t|))^u for u>τ(σ₀) extends uniformly to the right up to 2 by the strip maximum principle. For example apply the harmonic maximum principle on a rectangle of height 2√t centered at t, majorizing the horizontal sides by a constant times log t times a positive harmonic barrier decaying exponentially away from those sides. One such barrier on σ₀≤x≤2 is

    cos((x−1)/2) cosh((y−t)/2)/cosh(√t/2),

bounded below by an absolute positive constant on the horizontal sides. The 2-line is bounded and the horizontal growth bound follows from F91. Apply Borel–Carathéodory centered at 2+it on any strictly smaller disk reaching σ>σ₀. This gives modulus order at σ at most τ(σ₀). Let σ decrease to σ₀ and use continuity of the convex modulus order. This proves the asserted identity and properties. The case Θ=1 has empty interior to analyze.

Take max(Θ,σ_a)<σ<b₀. The strict decrease implies τ(σ)<1−a when σ<1, and otherwise use an intermediate line >1 if available. On the line chosen and throughout the strip to its right the upper log of the reciprocal costs O((log(3+|t|))^u) for some u<1−a. Thus up to height X^5 the upper log of the colored transform is O(m² + m n^u) by absolute estimates for H at fixed margin. This is O(n^(1−η)) for some η>0. Perron from 2 at half-integers through X+1 and displacement to σ give

    |S_m(x)| ≤ C x^σ exp(O(n^(1−η))),       1≤x≤X+1.

For σ≥2 use absolute summation directly. Otherwise the truncation error on 2 is O((X+2)^3 exp(Cm)/X^5) by the half-step distance and total absolute series there. The new vertical costs an additional log-height factor and the horizontal edges are negligible. Squaring and summing the weights in (166.1) now proves the first assertion.

## F168 | The reverse implication with moving m

Suppose at each sufficiently large m some support and sign pass. The positive convolution argument F95 gives, for L=log X,

    ∫₁^{√X} |S_m(x)| x^(−b₀) dx/x ≤ exp(O(L/log² L)).

Indeed on b₀≥1/2 one can use the kernel inversion at b₀+1/L, losing at most a constant in x through X. The absolute H bound there costs O(m² log L) in upper log by splitting at 64m² and bounding the quadratic tail by Σ p^(−1−2/L)≤log ζ(1+2/L). This is o(L/log² L) because a<1/2. The finite cells compare as in F93. If b₀<Θ use F96 at any fixed left line just above b₀ but below an off-line zero. It yields a contradiction already on any unbounded sequence of passes. In particular this part does not assume Θ<1.

Now b₀≥Θ. Fix b₁>b₀ with b₁<1, and let R=log T, H₀=log R. Start on the line b₂=(b₀+b₁)/2 where log⁺|1/ζ|≤C R throughout T/2≤t≤3T/2. Suppose the current upper bound is B₀, with B₀≥R^(1−a). Choose m nearest to (B₀ H₀)^(a/(1−a)). Then L is comparable to (B₀ H₀)^(1/(1−a)), log L is comparable to H₀, and m B₀ is comparable to L/H₀. Use the chosen passing support at this m. As in F97 evaluate Gaussian Perron with V=X^(1/4), shifting to the current line from the right. At every target at least D₀/H₀ farther right, shrinking the height interval by R² at each edge, the shifted integral costs

    exp(O(m²)+m B₀−D₀ L/(4H₀)+O(log H₀))+o(1).

Choose fixed D₀ large. Here m²=o(L/H₀), and the Gaussian tails absorb the remaining growth since m is a fixed power of R up to logs (the bound B₀≤CR and a<1/2 suffice). Thus (97.1) now reads log |F(s)|≤O(L/H₀²)+2R. Avoiding the local factors on a real displacement ≤m^(−6) as in F97 costs O(m²). For very small a use displacement m^(−K) with fixed K>3/a instead; its sublevel integral still costs O_a(m²) and the derivative loss O(R m^(−K)) tends to zero. The bound at the next line and throughout the reduced region becomes

    log⁺|1/ζ| ≤ O(L/(m H₀²)+R/m+m)+o(1) = o(B₀).

Indeed R/(m B₀)≪H₀^(−a/(1−a)) when B₀≥R^(1−a). One can choose the shrink factor **any fixed integer** K₀>1 for large T, independently of the height. The displacement constant D₀ does not depend on K₀. Iterate dividing B₀ by K₀ until below R^(1−a). At most (a H₀+O(1))/log K₀+1 steps are needed. Choosing log K₀ sufficiently large puts the final line to the left of b₁, while the height still includes T. This proves τ(b₁)≤1−a for every such b₁. It rules out b₀<σ_a and completes F166.

## F169 | A shorter sign grid at an attained edge

The same linear taper permits a faster approach to the real center in F132. Take

    X=2^N, L=log X, h=ceil(N^(3/5)), σ=1/2+1/h, s_j=σ+3ij/N,
    V_X(s)=Σ_{n≤X} μ(n)(1−n/X) ∏_{r=1}^n (1−s/r),   j=1,…,J.

Read 1 exactly when Re V_X(s_j)>0. Use the F132 recurrence with a=h and replace μ(n) in the U update by (X−n)μ(n).

1. With J=floor(N/bitlength(N)) the same two alternatives as in F132 hold unconditionally.
2. When Θ is attained it suffices to use **J=ceil(N^(1/4))**. More generally any J=o(L) tending to infinity works on RH. For Θ>1/2 attained one needs only J=o(L) and J≫L^((1−Θ)/2)/(log L)² with the ratio tending to infinity.

In particular, if the ordinary grid shows eventual mixing but the quarter-power grid fails to mix on an unbounded sequence, then the supremum is unattained. Here mixing means the proportion of nonconstant triples tends to one. No converse about unattained suprema is required.

### Removing the boundary term on RH

Take δ=1/h. Compare the tapered Dirichlet sum with 1/ζ(s) at each site. Their difference up to sign is the integral of x^(−s) min(x/X,1) against dM(x), with lower endpoint just below 1. Integrate by parts. The weight is continuous at X. Its derivative in log x costs at most a constant times its absolute value. Cauchy–Schwarz with the F165 norm at d=L^(−3/5)/log L bounds the difference by

    exp(O(L^(2/5)/log L)) · O(δ^(−1/2)) X^(−δ+d) = o(1).

Indeed above X the squared second factor integrates to X^(−2δ+2d)/(2δ−2d), and below X it is at most X^(−2δ+2d)/(2−2δ+2d). The endpoint at infinity vanishes by the ordinary Mertens exponent with N held fixed. The F133 Gamma corrections converge uniformly by summable domination. Hence V_X(s_j) tends uniformly to Z(1/2)<0.

### Recovering the rotation off RH

With R_X from F165 and c from F133, write Q=cR_X and G(s)=g(s)g(s−1). Throughout a fixed neighborhood of 1/2, G is nonvanishing and

    X^s G(s) V_X(s) = Q(s)+O(X^σ)                              (169.1)

on the indicated vertical line. This follows from the canceled boundary terms in F165 and the summable Gamma corrections. At any fixed nontrivial zero ρ the modulus of Q(ρ) is a fixed positive multiple of X^β. The growing disk upper bound of F165 remains true with c by its reciprocal Gamma growth. Thus the argument of F134 applies unchanged to the ordinary grid for every Θ>1/2, with G replacing g.

For the shorter grid fix an attained ρ and write E=L^((1−Θ)/2)/log L. Use a disk centered at ρ of fixed radius larger than four times 1+|ρ|. As in F165 it contains O(E/log L) zeros of Q. Adjust the radius slightly to avoid boundary zeros and divide out the disk Blaschke factors. The remaining analytic logarithm has real part at most ΘL+O(E) there and at least ΘL−O(1) at the center. Harnack gives a lower bound ΘL−O(E) on the concentric three-quarter disk. The interior harmonic gradient estimate there gives a bound O(E) on the derivative of the analytic logarithm on the half disk. It follows that the remaining phase varies by O(EJ/N) on the grid segment. Each removed factor contributes at most 2π variation by its two linear terms, allowing a crossing jump. Discard sites within L^(−3) of a zero. There are O(E/log L) such sites by spacing. Restoring all factors loses only O(E) in log magnitude on the rest, so the error in (169.1) is relatively negligible. After division by G the total phase variation before the explicit rotation is

    O(EJ/N + E/log L + J/N) = o(J).

Now apply the last triple argument of F134. The number of failed triples is O(E/log L + EJ/N + 1), for disjoint or overlapping triples. The quarter power works since (1−Θ)/2<1/4. This saves grid sites. The sum at each site still runs to X.

## F170 | Two opposite signs with one fixed real parameter

There is a way to avoid the search of F164 and use only two bits at each cutoff. The price is a measure statement and a prescribed subsequence. Use **untapered** Z_X of F132, a real u∈[1,2], and

    B=bitlength(N), b=ceil(√B), σ=1/2+u/b, X=2^N.
    Read Re Z_X(σ)>0 and Re Z_X(σ+3i/N)>0.

On RH the bits are both zero for every sufficiently large N uniformly in u. Off RH they are **opposite** except on a set of parameters of Lebesgue measure o(1/√B) at each N. Consequently, for almost every single fixed u they are eventually opposite off RH along

    N=2^(k³), k=1,2,….

The statement remains true if u is first rounded at each N to the closest multiple of N^(−4). This uses O(log N) bits from one common uniformly chosen parameter. There is no fresh random choice at each cutoff. This also gives a density statement using all cutoffs, as detailed below.

### A bound for vertical phase movement

Keep Q=cA, with A from F126, so the relation of F134 holds on the whole short vertical step at every real center in question. Q is real on the real axis. Take a fixed large disk centered at 1/2 of radius 4, and a slightly larger radius between 4 and 5 avoiding boundary zeros. In the latter disk Q has n=o(L/log L) zeros, L=log X. Indeed Jensen on a disk of radius √L/2 around any fixed zero with β>Θ−ε gives limsup n log L/L≤2ε. The disk of fixed radius being counted lies within a fixed distance of that zero. Send ε to zero. After dividing by all these Blaschke factors the zero-free logarithm has derivative O(L) in the unit disk, and in fact **o(L)** there. To see the latter, the F161 sublevel argument at any fixed precision ε gives a point in the unit disk with log modulus ≥(Θ−ε)L for all large L. Division can only raise that value. The upper log on the larger disk is ΘL+o(L). Harnack followed by the gradient estimate on the unit disk gives limsup of the derivative divided by L at most Cε, with C absolute. Denominator terms of the Blaschke factors cost O(n) in derivative. Thus only the linear factors need attention on a vertical step h=3/N.

For roots z_r=a_r+i b_r, their total signed argument change along x→x+ih is

    F(x)=Σ_r ∫₀^h (x−a_r)/((x−a_r)²+(y−b_r)²) dy.

At x=a_r one may discard the point. For every fixed λ>0,

    length{x : |F(x)|>λ} ≤ C n h/λ.                              (170.1)

Indeed F is π times the Hilbert transform (kernel 1/(πx)) of the sum over r of the integrals in y of the Poisson probability density centered at a_r of width |y−b_r|. This follows from the conjugate Poisson kernel identity or its Fourier transform. A zero width at a single y is immaterial. The identity also holds by L² integration since the L² norm of the density is O(|y−b_r|^(−1/2)). Apply the weak (1,1) inequality. For completeness, split the nonnegative density at level λ by maximal dyadic intervals of average >λ. Their total length is ≤nh/λ. Replace by interval means there, obtaining a function bounded by 2λ with squared L² norm ≤2λnh. The Hilbert multiplier has modulus one almost everywhere, so this part costs O(nh/λ) in exceptional length. Outside triples of the intervals the remainder has transformed L¹ norm O(nh), by subtracting the kernel at each interval center and integrating the resulting bound C|I|/distance² against the mass of the absolute remainder. This gives (170.1). Absolute integration of each separate phase change would lose a logarithm here.

### The two readings

Discard horizontal centers within N^(−3) of any a_r. The total discarded length is O(n N^(−3)). On the rest Q has modulus ≥X^(Θ−o(1)) throughout the step. Indeed restoring the factors costs O(n log N)=o(L) and the harmonic estimate above holds uniformly. One may first work at the exact x and then move it by at most N^(−4), since the extra argument change at the two endpoints is O(n/N)+o(1) by the distance bound. Take λ=1/10. Off the exceptional set the total residual phase change modulo 2π is at most 1/10+o(1). Division by g costs O(h). The correction in F134 is relatively negligible off RH. Since the first reading is real and the explicit phase step is −3 log 2, whose cosine is less than −0.48, the second real sign is opposite. Rescaling x to u multiplies exceptional length by b, giving o(1/√B) as asserted. On RH the F133 argument applies uniformly. Summability on the prescribed subsequence gives the simultaneous almost-everywhere conclusion.

In fact for almost every fixed u the fraction of failures off RH tends to zero in **logarithmic density** over integer N. The expected sum of failure indicators weighted by 1/(N log N) from N=3 onwards is finite by the bound just obtained. Almost sure finiteness and partial summation give Σ_{N≤Y, failure}1/N=o(log Y). These conclusions do not pick out a particular rational u.

## F171 | A real integer recurrence with two signs and no rotation

Use Z_X as in F132. Set B=bitlength(N), J=floor(N/B), b=ceil(√B), X=2^N. At each j=1,…,J put

    u_j=1+j/J,       x_j=1/2+u_j/b.

Compare the two real signs

    Z_X(x_j),        N Z_X(x_j) + 2 Z'_X(x_j).                   (171.1)

On RH they are both strictly negative at every site eventually. Off RH they are strictly opposite at a fraction tending to one of the sites. In particular RH is equivalent to having at least half the products of these two integers (after clearing denominators) nonnegative along **some unbounded sequence of N**. Each pair is an independent local comparison. There is no grouping of neighboring sites or use of imaginary arguments. More precisely off RH at almost all sites

    Z'_X(x_j)/(N Z_X(x_j)) → −log 2.

Convergence here is in proportion, for each fixed tolerance. On RH the corresponding ratios tend uniformly to zero.

For an exact integer realization put q=2Jb, w=Jb+2(J+j), start H=1, D=U=V=0. At n from 1 to X update simultaneously in the first line and then use the new values in the second:

    (H,D) ← ((qn−w)H, (qn−w)D−qH)
    (U,V) ← (qnU+μ(n)H, qnV+μ(n)D).

Induction gives (U,V)=q^X X! (Z_X,Z'_X) at x=w/q. One can use U and NU+2V. Alternatively use the F136 scale 2^(3N), multiplying H by 1−x/n and updating D by (1−x/n)D−H/n with the old H, flooring both and accumulating directly. In grid units the H error is ≤n and the D error ≤2n by induction. Both accumulated errors are O(X²) in grid units. The computed D is O(2^(3N)(1+log X)+X), by summing the absolute H/n source. Thus O(N)-bit registers suffice and the conclusions are unchanged.

### Why a derivative detects the branch

On RH use F133 on complex disks of radius 1/(4b) about x_j. The Dirichlet tail is O(b X^(−1/(3b))) for large N by F130. Cauchy gives a negligible derivative error as well. The limiting Z is analytic near 1/2 and strictly negative there on the real line. This gives the uniform claim.

Off RH, retain Q and the disk factorization of F170 with r=o(L/log L) roots z_k=a_k+i b_k. On the real line near 1/2 away from the roots,

    Q'(x)/Q(x)=Σ_k (x−a_k)/((x−a_k)²+b_k²)+o(N).

Indeed Q is real there, and the zero-free logarithm and Blaschke denominators have the derivative bounds of F170. The sum is a rational function T of degree at most 2r in numerator and denominator. By the same Hilbert bound, length{|T|>εN}≤C r/(εN). For b_k=0 first give the atoms a positive width and pass to the pointwise limit off their locations. This exceptional set has O(r+1) interval components by clearing denominators separately at ±εN and counting poles. The number of grid hits is at most

    O(r+1)+O(bJr/(εN))=o(J).

Also discard sites within N^(−3) of any a_k, at most O(r) sites. On the rest |Q|≥X^(Θ−o(1)). The identity of F134 on a complex circle of radius 1/N about x_j gives

    g(x) X^x Z_X(x)=Q(x)+O(X^x),
    (g(x) X^x Z_X(x))'=Q'(x)+O(N X^x).

Use x=x_j and divide. Since x_j→1/2<Θ and g is regular nonzero, the ratio in question differs from −log 2 by at most ε+o(1) on the retained sites. Send ε to zero. The strict margin 2 log 2−1 gives the opposite signs with room for rounding. The same two-sign rule also works at the single rounded parameter of F170 with the same almost-everywhere schedules: use the length bound and O(r+1) components enlarged by the rounding width, and a fixed ε small enough to preserve the strict margin.

## F172 | A single row of real integers recovers Θ by comparing neighbors

This is the simplest full-range version. Use either μ(n) or the one-bit Liouville signs of F135, denoted by a_n. Take X=2^N. At each integer N/2<j<N start H=1, U=0 and for 1≤n≤X set

    H ← (Nn−j)H,     U ← NnU + a_n H.

Write U_j for the final U. Count a hit at j if

    2|U_j| > 3|U_{j+1}|,        j+1<N.                           (172.1)

Then

    1/2 + number of hits / N → Θ.

More precisely the hit set differs in o(N) indices from the initial segment j<NΘ within this row. Almost everywhere in proportion in that segment the absolute ratio tends to **2**. In the complementary segment it tends to **1**. At a zero denominator declare the ratio exceptional. This gives either input a purely integer readout using no division or test of a large number against a prescribed growth threshold.

For a version with **no hits at all eventually on RH**, keep only pairs with

    1/2+1/ceil(√bitlength(N)) ≤ j/N < (j+1)/N ≤ 1−1/ceil(√bitlength(N)).

The limit is unchanged. Thus eventual emptiness, or even emptiness for unbounded N, is equivalent to RH. End trimming affects early rows substantially. The untrimmed version is for the limit.

### Direct variation estimate

Divide each U by N^X X! to obtain the real Z_X of F132 or F135. Fix δ>0 and first restrict to [1/2+δ,Θ−δ]. Let Q be the F170 entire residual or its F135 Liouville replacement. In either case at real x in this interval

    X^x G(x) Z_X(x)=Q(x)+O(X^x),

where G is respectively g or (2x−1)g, regular and bounded away from zero. The Liouville residual has precisely the two properties used in F170 to count roots and control the logarithmic derivative of the zero-free factor. These are the growing disk bound and the fixed lower value at each ρ with β>1/2. Hence there are r=o(N/log N) roots to put back, and off their horizontal N^(−3) neighborhoods the lower log bound is ΘL−o(L). Discard pairs meeting any such neighborhood including their intervening segment, at most O(r) pairs. On the rest the additive error is uniformly relatively negligible.

For one root z the function log|x−z| is monotone on either side of Re z. On the retained portions its range is bounded by 3 log N+O(1). Thus the sum of absolute increments over retained disjoint steps is O(log N) for each root, by telescoping on each side. Blaschke denominators add only O(1) per root in total. The zero-free logarithm contributes o(N) in total by F170. Consequently

    Σ_retained |log|Q(x+1/N)|−log|Q(x)|| = o(N).

For all but o(N) pairs at any fixed tolerance the log ratio of absolute Z_X values therefore differs from log 2 by less than that tolerance. This argument needs no singular integral estimate. On [Θ+δ,1−δ] the limit is strictly negative and analytic by F133 and F135 and convergence uniform, so the ratios tend to 1. Sending δ to zero gives all the untrimmed assertions, including Θ=1 or Θ=1/2 by omitting empty intervals.

For the trimmed row on RH the F130 absolute tail estimate with F135 for Liouville gives exponentially small error in N/ceil(√bitlength(N)) uniformly. The limiting real function has no zero inside (1/2,1), is meromorphic near both endpoints, and is not identically zero. Thus at distance ≥1/b from those endpoints its absolute value is bounded below by c b^(−C) and its logarithmic derivative is O(b), b=ceil(√bitlength(N)). This follows by removing the finite orders at the endpoints. Every ratio tends uniformly to one. The same estimates justify the short-register implementation updating H initially 2^(3N) by floor((Nn−j)H/(Nn)) and summing a_n H directly. F136 gives absolute error O(2^(−N)) in normalized units, harmless on all pairs used above.

### Fewer sites

Let B=bitlength(N). Sample instead every B-th integer j and compare successive sampled U with the very same factors 2 and 3 in (172.1). Use B times the count divided by N in the estimator. The expected left ratio is now 2^B on the log scale, in the precise sense that its log divided by B tends to log 2 in proportion. Indeed O(r)=o(N/B) discarded pairs remain negligible, and the sum of the absolute log increments is still o(N), so only o(N/B) pairs can deviate by any fixed positive multiple of B. On the right the ratio still tends to one. This gives the shorter row without changing either integer multiplier.

## F173 | The last four hits in the integer experiment

The menu has no indexed integer product sum for (172.1). The independent implementation adjacent.cc uses the short registers at scale 2^80 for N=6 through 25 with μ, Liouville and all ones. Reproduce with

    g++ -O3 -fsanitize=undefined -fno-sanitize-recover=undefined adjacent.cc -o adjacent
    ./adjacent > adjacent.log
    python3 adjacent_check.py > adjacent_check.log

The sieve initialization and all-ones identity are as in F136. Every H lies between zero and 2^80, Nn≤25·2^25 and every sum is bounded by X·2^80. For the cleared all-ones check U itself is bounded using the identity by (N(X+1)+1)2^80+X(X+1)/2, and one may more simply bound U(N−j) by 25X·2^80 directly. No sanitizer or assertion failure occurred. At each site the absolute sum error in grid units is ≤X(X+1)/2. All 360 neighbor comparisons across 140 sites and three inputs exceed five times this error in absolute margin. The smallest residual gap is at μ, N=13, j=8:

    (2275745218720502683489−167792640)/2^80.

FOUR_ADJACENT, GEN5_SIGNED_LOG_COMBINE, returned COMPLETED, EXACT_SIGNED_LOG sign 1 on the two scaled terms, an ordinary comparison without control_outcome. Input FOUR_ADJACENT.json and full receipt evidence/FOUR_ADJACENT.json.

Both Liouville and all ones hit on every tested pair. The μ results were more structured. At N=13 the hit pattern is --+++, at N=14 it is +++++, and for **each N from 15 through 25 precisely the final four pairs hit**. These are untrimmed measurements. The endpoint explanation below applies to both arithmetic inputs asymptotically.

## F174 | A double zero predicts the exact terminal count

Write y=1−x and let Z denote the corresponding continuation of F133 or F135. At either input,

    Z(1−y)=−C y² + O(y³),      C>0.

Indeed A_n(1−y)=(y/n)∏_{r<n}(1+y/r). The main term c(1−y)/ζ(1−y) with optional ζ(2−2y) contributes −D y², D=1 or ζ(2). The absolutely convergent correction in F133 contributes

    y² Σ a_n (H_{n−1}−log n−γ)/n

to second order, with H₀=0 and γ Euler's constant. Termwise expansion follows by normal convergence around 1. The parenthesis lies in [−1/n,0] by the integral comparison for harmonic sums, and the first term is −γ. Thus the coefficient is at most −D−γ+ζ(2)−1<0.

When Θ<1, compact convergence with exponential accuracy in N holds on any closed real interval [Θ+δ,1] by partial summation. At x=1−k/N and k≥2, provided both sites are there,

    |Z_X(x)/Z_X(x+1/N)| = (k/(k−1))² (1+O_δ(1/N)).

Indeed Z(x)/(1−x)² is analytic and nonzero on the interval by F133, F135 and the expansion, and the finite error is negligible even relative to N^(−2). Since (5/4)²>3/2>(6/5)² the only hits there eventually are k=2,3,4,5. On RH this is true over the whole row **with just the left trim** in F172, by the same logarithmic derivative argument there applied to the quotient. Hence exactly four hits on this left-trimmed row at unbounded N is itself equivalent to RH, with the exact locations predicted. Alternatively use the untrimmed right endpoint and compare

    2(N−j−1)² |U_j| > 3(N−j)² |U_{j+1}|.

This removes all four endpoint hits eventually on RH with the left trim. The limiting estimator is unaffected since the extra ratio tends to one on every compact interior interval.

## F175 | Unconditional terminal block, including Θ=1

In fact for **both inputs**, for every sufficiently large N, among the final pairs 2≤k=N−j≤N^(1/14) exactly k=2,3,4,5 hit. This holds even if Θ=1. Thus those four positions do not carry information about the branch. Here are details to avoid assuming analytic continuation gives a convergent series left of 1 when Θ=1.

First an elementary Mertens estimate sufficient here is

    |Σ_{n≤x} a_n| ≤ C x exp(−c (log x)^(1/13)).

To derive it let T=|t| large and R=log T. Uniformly for |σ−1|≤1/R, ζ(σ+it)=O(R) and ζ'(σ+it)=O(R²) by cutting the fractional-part integral at floor(T), bounding the first terms absolutely and differentiating the tail (the tail costs O(1) and O(R) respectively, including the explicit pole term). Put h=R^(−12). The Euler product and 3+4 cos v+cos(2v)≥0 give

    |ζ(1+h+it)| ≥ ζ(1+h)^(−3/4) |ζ(1+h+2it)|^(−1/4) ≫ R^(−37/4).

The derivative bound costs O(R^(−10)) down to 1−h. Farther right up to 2 use the same Euler inequality with σ in place of 1+h, and |ζ(σ+2it)|≪R by the same cutoff. This gives a polynomial in R bound for 1/ζ throughout the region. At any fixed nonzero height a zero at 1+it is impossible by the same Euler inequality as h decreases to zero, since O(h) contradicts the lower bound ≫_t h^(3/4). Compactness covers the remaining heights with a fixed width, including the removable reciprocal at 1.

Now use truncated Perron at half-integer x on 1+1/log x to height exp((log x)^(1/13)), for 1/ζ or ζ(2s)/ζ(s). With coefficients bounded by one the truncation error is O(x log² x /height) by summing the usual min(1,1/(height·|log(x/n)|)) error, splitting near x at distance x/height. Shift to 1−c₀/(log height)^12 for a small constant c₀. The vertical integral costs x exp(−c₀(log x)^(1/13)) times a polynomial in log x, the horizontals cost O(x/height) times such a polynomial. This gives the claimed estimate, extending to arbitrary real x by rounding.

For 0≤y≤N^(1/14−1) Taylor expand the finite Dirichlet sum Σ_{n≤X} a_n n^(−1+y) at y=0 to first order. The second derivative stays bounded independently of N. Indeed in summation by parts, y log v≤(c/2)(log v)^(1/13) throughout 1≤v≤X for large N. Thus even with log² v the integrated majorant is finite. At zero the constant and linear terms are respectively 0 and −D up to O(exp(−c' N^(1/13))) by the same tail bound, evaluating from the right by continuity. The Gamma correction has exponentially small truncation error on this interval. Therefore uniformly here

    Z_X(1−y)=−C y²+O(y³+exp(−c' N^(1/13))),

with the F174 constants. For 2≤k≤N^(1/14) this yields the same strict split between k=5 and k=6. In particular Liouville's all-hit behavior in the finite experiment must eventually change even just within this unconditional terminal block.

## F176 | What is left and how to resume

The most direct remaining question uses the untrimmed F172 row. With X=2^N, H starting at 1, U starting at zero, iterate H←(Nn−j)H and then U←NnU+a_n H through n=X independently at each N/2<j<N. Denote the final value by U_j. Show directly from either a_n=μ(n) or a_n=(−1)^Ω(n) that for every positive integer d there is some N≥d with

    d · #{j : N/2<j<N−1, 2|U_j|>3|U_{j+1}|} < N.

By F172 this is necessary and sufficient for Θ=1/2. The derivation of this inequality independently of the location of the zeros is open. F175 identifies a contribution of exactly four hits in the last floor(N^(1/14)) positions for all sufficiently large N. Removing them makes no difference to this question. F173 shows why a fixed finite row with the raw endpoint present should not be required to have zero hits.

A useful feature for continuing the arithmetic investigation is the exact adjacent-site identity. Put P_n(j)=∏_{r≤n}(Nr−j)/(Nr), and T_n=P_n(j+1)/P_n(j), decreasing positively. With S_m=Σ_{n≤m}a_n P_n(j),

    U_{j+1}/(N^X X!) = T_X S_X + Σ_{m<X} (T_m−T_{m+1}) S_m,
    T_m−T_{m+1}=T_m/(N(m+1)−j).

Thus the neighbor is a positive average of earlier signed values with the terminal included (missing mass 1−T_1 at S_0=0). A hit requires a weighted deficit of earlier values in the direction of S_X. In fact if S_X≠0 and D=(1−T_1)+Σ_{m<X}(T_m−T_{m+1})(1−S_m/S_X), a hit is exactly 1/3<D<5/3. A useful next step is to count these deficit intervals across j using the common divisor structure of a_n. Bounds on total variation of absolute input alone discard the signed history in this identity.

### Evidence inventory

The receipt set under evidence/ contains 34 ordinary GEN5_SIGNED_LOG_COMBINE tasks in Duck 2.3.5 core 0.11.3, campaign 20261226T080141Z. There are 33 COMPLETED and one FAILED (FOUR_SCALAR_6_3_S, overflow, replaced by the completed bound in F3). None has a declared control_outcome. The arithmetic contrasts and implementation checks in the sections above have their outcomes reported there. The local evidence_manifest.sha256 records 209 files including inputs, full receipts, independent check programs, logs and bracket data. All listed digests were checked. The independent interval and integer computations above supply the indexed operations absent from the native menu. The native comparisons use their specific rational operands, with each scope given in the corresponding section.

### Complementary same-run checks

For the limiting exponent, compare the F172 estimate with THREE T86–87's log(n+W)/log n divided by two, using that section's bit stream and contiguous subword count W. Both limits are Θ, so their difference tends to zero on arbitrary jointly diverging schedules. For a finite upper constraint on rightward displacement use TWO T110 with its own radius parameters. The F172 estimate itself is asymptotic and the initial discrepancies in F173 make the distinction relevant. These cross-references use the same-run handoffs. The derivations F172–175 do not require those other results.
