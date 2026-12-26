# From square contributions to local prime products

Sean Brady

26 December 2026

## Abstract

The diagonal of a marked frequency average separates a square contribution from oscillations indexed by ordinary zeros. We derive transition constants under RH, recover narrow bands by positive averaging and reduce the measurement to local integer products. The binary criterion uses primes up to 4n with budget 2n² bits. A dilation by 54 uses primes up to 2916n with budget 2862n² base-54 digits. An independent verification of either bound at all required scales remains open.

## Reading the two criteria

RH denotes the ordinary Riemann hypothesis. Write Θ for the supremum of real parts of the nontrivial zeros of ζ. The shortest route to the integer criteria is Part IV, O15–O17 and M1. Parts I–III explain how the prime-only measurement arises from the marked source. Part V reports finite sweeps. O numbers are local to the run named in each part. References within a part retain the source numbering.

## Part I. The diagonal and its transition, Run 107

Let Λ denote the von Mangoldt function. With s=2+it−3z/2 put f(z)=(s−1)ζ(s). The marked coefficient is

    T_n(t)=[z^n] −(1−z) f′(z)/f(z).

The one-bit test asks whether |T_n(t)|≤1. Run 107 O10–O11, developed in the companion study of marked arithmetic measurements, supply this definition and its difference formulas. The logarithmic derivative of the Euler product gives a sum over prime powers, and the derivative of s−1 gives a deterministic polar term. The average in O14 retains the diagonal, turning Λ into Λ². This is the input to the transition analysis.

### O14. An unconditional frequency average with sharp constant

Let t be uniform on [T,2T], B=3/2, and n→∞. Then

    E |T_n(t)|² ∼ V_n = 4^(−n) binom(2n,n)/4 ∼ 1/(4√(π n))

whenever T≥(9/4)^n n^5. Thus the one-bit test passes except on a fraction O(n^−1/2) there. O10's definition of T_n makes sense for all t. Its small-site numerical compression was only asserted for |t|≤n.

Proof. By O11 the deterministic polar term is O((B/T)^n) and the signed prime-power row (up to an overall minus sign) has coefficients

    a_k=Λ(k) k^(−2) B (Bu)^n/n! (1−n/(Bu)),   u=log k.

We detail the diagonal. Write h(u)=B² exp(−4u)(Bu)^(2n)(1−n/(Bu))²/(n!)². The prime number theorem θ(x)=Σ_{p≤x} log p ∼ x gives

    Σ_p (log p)² h(log p) ∼ ∫₀^∞ u h(u) exp(u) du.

To justify this for moving weights, put w=u h. Integration by parts against θ(exp u)−exp u costs o(1) times ∫ exp(u)|w'|du beyond any sufficiently large fixed cutoff, with factorially small cost below the cutoff. The integral of exp(u)|w'| is O(∫exp(u)w). Indeed write exp(u)w as a constant times exp(−3u)u^(2n−1)(u−n/B)². Its variation is at most four times its maximum (one maximum on each side of the interior zero). This maximum is O(the integral): the stationary points satisfy (2n−1−3u)(u−2n/3)+2u=0, hence are 2n/3±O(√n), at distance ≍√n from the zero. On a unit interval about either stationary point its logarithmic derivative is bounded uniformly. Finally exp(u)|w'|≤|(exp(u)w)'|+exp(u)w. This uses only the ordinary PNT. Expanding the square and integrating the three gamma terms gives

    B² B^(2n) (2n)! / ((n!)² 3^(2n+2)) · [(2n+1)−4n+2n] = V_n.

The expression above corrects the preliminary variance constant 1/(2√(πn)) in outbox.jsonl line 10, superseded in line 11.

Higher prime powers cost exponentially little. In each log interval [l,l+1] their number is O((l+1)exp((l+1)/2)), by summing exponent choices, and Λ≤l+1. Bound the square by twice the sum of the two separate degree n and n−1 squares. Summing gives at most a polynomial in n times (3/3.5)^(2n), using the gamma integral with decay 7/2. Here and below integer sums of exp(−a l)(l+1)^b are bounded by e^(2a) times the integral of exp(−a u)u^b by integrating on [l+1,l+2].

For completeness truncate at k≤exp(8n). The omitted absolute sum is exponentially small by inserting k^(1/2)exp(−4n) and using Λ≤log k, obtaining O(poly(n)(3/e^4)^n) by the same integral estimate. For k<l≤2k, the off-diagonal frequency integral costs ≤4l/(T(l−k)). Using 2|a_k a_l|≤|a_k|²+|a_l|² and harmonic summation gives O(n Σ k|a_k|²/T). For l>2k the cost is O((Σ|a_k|)²/T). The same integer interval bounds with all integers give Σ|a_k|≪n B^n and Σ k|a_k|²≪n² B^(2n) by gamma integration with decays 1 and 2 respectively. These errors are o(V_n) in the claimed range. Cauchy–Schwarz restores the omitted terms and the polar term.

### O21. Truncated diagonal observations and implementation correction

The menu does not have a weighted von Mangoldt square-row decomposition. diagonal.py 22 uses samcalc_v3_0.py prime enumeration, logarithms and 80-trit outward balls. The first attempt diagonal_first.py binned exact powers of two one bit too high, giving KeyError (24,8,1,0) at the last bin. No row was output. The corrected bin uses (k−1).bit_length() to assign k to the least even c≥12 with k≤2^c. Both attempts are retained. No Duck control was declared.

For orders 8,12,16,20,24 and even c from 12 to 22, diagonal.log records n, flag 0 for primes or 1 for higher powers, c, and three outward endpoint pairs in units 10^(−9). The three statistics are mass Σ|a_k|²/V_n, weighted mean of x=B log k−n and weighted mean of 2x²/n under these same row weights normalized by their own sum. Here k≤2^c and a_k is O14's coefficient. At c=22 the lower mass endpoints are

| n | primes | higher powers |
|---:|---:|---:|
|8|0.936571951|0.024898098|
|12|0.976300238|0.008107878|
|16|0.877373570|0.002620668|
|20|0.528302861|0.000828830|
|24|0.456578390|0.000263580|

Each upper endpoint is one unit in the last place higher. By n=24 the cutoff is below the continuum center log k=16. These are truncated observations.

### O22. Ten terms of the arithmetic variance bias

Define D_d=4−1/d and

    J_d=V_n · 9/(d² D_d²) · (3/D_d)^(2n) · [1+2n(1−D_d/3)²].

For the **infinite** diagonal, write U for all prime powers, P for primes alone and Q=U−P. With R=3.905, the following hold without RH:

    U=Σ_{d≤10} c_d J_d + O((3/R)^(2n)),      c_d=∏_{p|d}(1−p),
    P=Σ_{d≤10} d μ(d) J_d + O((3/R)^(2n)).

In particular J_1=V_n and

    (V_n−U)/J_2 → 1,    (V_n−P)/J_2 → 2,    Q/J_2 → 1.

Thus adding the prime powers restores asymptotically half the deficit of the prime row. The variance is eventually strictly below the continuum approximation even with all higher powers included.

**Source algebra.** Put L(s)=(log ζ)''(s) using the meromorphic derivative of ζ'/ζ. Its coefficient at p^a is a log² p. For Re s>1,

    Σ Λ(k)² k^(−s) = Σ_{d≥1} c_d L(ds),
    Σ_p log² p p^(−s) = Σ_{d≥1} d μ(d) L(ds).

At p^a the multipliers are respectively Σ_{d|a} c_d a/d=1 by c=1*(id·μ) under Dirichlet convolution, and a Σ_{d|a} μ(d). Both tails converge normally on compact subsets of Re s>0 once d is sufficiently large, by exponential decay. Restricting to a single exponent a instead gives Σ_d d μ(d)L(ads).

**Disk geometry.** On |s−4|≤R, if Re(ds)≤1 then

    |Im(ds)|² ≤ d²R²−(4d−1)² ≤16/(16−R²)−1<25.

An elementary theta estimate suffices here. For w in 0≤Re w≤1 the usual Mellin split of the Gaussian sum ψ(x)=Σ_{k≥1} exp(−πk²x) gives

    2ξ(w)=1+w(w−1)∫₁^∞ (x^(w/2)+x^((1−w)/2)) ψ(x) dx/x.

This follows by splitting the integral for π^(−w/2)Γ(w/2)ζ(w) at one and using 1+2ψ(x)=x^(−1/2)(1+2ψ(1/x)) from Gaussian Poisson summation, then multiplying by w(w−1). For |Im w|≤5 the correction has modulus ≤26·2 exp(−π)/(π(1−exp(−3π)))<1, using k²≥1+3(k−1). Hence no zeta zero in the relevant disk sections. The Euler product handles Re w>1. Thus only the d≤10 poles at 1/d enter, each with principal part 1/[d²(s−1/d)²] before multiplying by the source coefficient. No simple term occurs because L differentiates a logarithmic derivative.

**Extraction.** Apply the functional

    B^(2n+2)/(n!)² · [∂^(2n) + (2n/B)∂^(2n−1) + (n/B)²∂^(2n−2)] at s=4.

The odd derivative supplies the minus sign in the squared row. The principal part for d contributes exactly J_d. The analytic remainder on radius R contributes O((3/R)^(2n)) by Cauchy and binom(2n,n)≤4^n. For a fixed exponent a one similarly gets Σ_{ad≤10} d μ(d)J_{ad} with the same error (constant may depend on a). For any fixed a, including a>10, the single exponent mass is asymptotic to J_a: use the direct PNT argument below.

### O23. Arbitrary fixed prime-power row

Use u=a log p. The PNT applied to Σ_p log p times (u/a)h(u) gives the integral a^(−2)∫u exp(u/a)h(u)du=J_a. For clarity the direct PNT argument is used for all fixed a; no growing zero-free disk is assumed. The integration by parts error reduces as in O14 to bounded variation relative to mass for exp(−D_a u)u^(2n−1)(u−2n/3)². The global maximum lies at u/n→2/D_a: outside any neighborhood of that point the factor exp(−D_a u)u^(2n−1) loses exponentially compared with its value there, dominating the quadratic weight (for a=1 use O14). For a≥2 this maximum is separated by order n from the interior zero, so on a unit neighborhood its logarithmic derivative stays bounded. There are at most two humps. This gives the required relative variation bound, and the same concentration argument gives weighted mean (B log k−n)/n→3/D_a−1, in particular −1/7 for squares.

### O24. A variance inequality equivalent to RH

This is the main reduction. There is no frequency scan in it. For each integer A≥4 let B=(A−1)/2, u=log k. Form the nonnegative sum

    U_n(A) = Σ_{k≥2} Λ(k)² k^(−A) B² (Bu)^(2n) (1−n/(Bu))² / (n!)²,
    V_n = 4^(−n) binom(2n,n)/4.

Ordinary RH is equivalent to **U_n(A)<V_n eventually for each fixed integer A≥4**. The same is true for primes only, using (log p)². Either strict inequality can be replaced by a weak one. At a fixed order the arithmetic side is the infinite-height mean squared modulus of an adjacent difference of marked Euler rows centered at A/2+it with radius B. Indeed the polar term tends to zero at large height, and for the remaining absolutely convergent series orthogonality follows by integrating each cross term and dominated convergence. Thus a variance deficit, an averaged positive measurement, detects the same obstruction as a coherent binary history.

Proof. Use O22 about A, replacing D_d by A−1/d and J_d by

    J_d(A)=V_n (2B/(d D_d))² (2B/D_d)^(2n) [1+2n(1−D_d/(2B))²].

Here J_1=V_n. Under RH every nonreal pole in the source is strictly farther from A than A−1/2. The two nearest poles are 1 and 1/2. The latter coefficient is −1 for the full row and −2 for primes. By discreteness there is a slightly larger disk still excluding all other poles, so the respective deficits are asymptotic to J_2(A) and 2J_2(A).

Conversely if β+iγ is a zero with β>1/2 then for all sufficiently large A,

    |A−β−iγ|² < (A−1/2)².

After the term at 1 is removed, all nearest poles are nonreal ordinary zeros of ζ, since every scaled singularity with d≥2 has real part ≤1/2. Each contributes minus its multiplicity times the double-pole functional, with D=A−ρ and d=1 in the expression for J. Retain all ties.

If r is the nearest distance, divide U_n(A)−V_n by n V_n (2B/r)^(2n). The result is a real trigonometric sequence Σ b_ρ exp(−2in arg(A−ρ))+o(1), with b_ρ=−2 mult(ρ)(2B/D)²(1−D/(2B))² nonzero. The phases are distinct modulo 2π since Re D>0 and distances tie, and none is zero. The leading sum has Cesàro mean zero and mean square Σ |b_ρ|²>0 by geometric summation. Boundedness then forces both signs separated from zero on sets of positive lower density (use |x|≥x²/max |x|, then split the positive and negative parts). Remainders from a slightly larger circle are exponentially small. Thus both inequalities fail infinitely often for **every** sufficiently large integer A. In fact the successful and unsuccessful orders both have bounded gaps for fixed such A: the geometric sum estimates hold uniformly on every translated long block.

### O25. Uniform quadratic onset under RH

Write r=A−1/2. For A sufficiently large and **all** n≥A², RH implies both strict O24 deficits. The same assertion holds for the simpler plain row

    H_m(A) = Σ Λ(k)² k^(−A) (log k)^m/m! − (m+1)/(A−1)^(m+2),   m=2n,

where the assertion is H_m(A)<0, and for its prime-only version. In this section the only conditional input is RH for the forward implications. The equivalences below use neither RH nor other unproved assumptions as premises.

Here are details with uniform control over A. The classical Hadamard product for the order-one completed ξ, differentiated twice together with the gamma product, gives

    L(s)=1/(s−1)² − Σ_ρ 1/(s−ρ)² − Σ_{k≥1} 1/(s+2k)².

Indeed the s=0 term of the gamma series cancels the 1/s² term. For the order bound one may use the theta integral of O22: on |s|≤R its growth is at most exp(O(R log(R+2))) by the gamma integral. The paired product for the even function ξ(1/2+z) under RH then gives

    Σ_ρ 1/(1/4+γ²) = 2 ξ'(1)/ξ(1) < 1,

where γ=Im ρ. The last inequality follows by differentiating the same theta integral at 1 and using its displayed bound. Multiplicities are included.

In the full or prime-only expansion, leave L(s) explicit. For d=2 remove the pole at 1/2, for d≥3 remove nothing. The remaining scaled terms together are O((1+|s|)²) for Re s≥0.4. For d≥3 sum absolutely using Re(ds)≥1.2 and geometric decay in d. For d=2 use the displayed partial fractions and the gap Re(2s)−1/2≥0.3: the number of zeros up to twice |2s|+2 is O((1+|s|)²) by the reciprocal-square sum, and the rest have bounded tail. The trivial-zero sum for d=1 also satisfies this bound. Thus Cauchy on radius A−0.4 about A makes these errors negligible relative to the d=2 principal part, uniformly for n≥c A² for any fixed c>0. Indeed the ratios cost at most a polynomial in A,n times (r/(A−0.4))^(2n), tending to zero uniformly.

For the adjacent row each ordinary zero contributes relative to J_2(A) at most

    4(1+4γ²)(1+γ²/r²)^(−n−1).

This follows from the exact quadratic bracket in O24 by the triangle inequality, using 1−(A−ρ)/(2B)=(ρ−1)/(2B). For the plain row relative to (m+1)/(4r^(m+2)) the same bound holds without the factor 1+4γ². For n≥A² and r²≥12 the final power is ≤(1+γ²/12)^−12 by monotonicity. For x≥25, 4(1+4x)(x+1/4)(1+x/12)^−12<0.02 by evaluation at 25 and monotonicity. O22 and the reciprocal-square sum therefore bound the entire absolute contribution by 0.02. The negative square correction has relative size one or two. This gives the asserted uniform inequalities.

### O26. Narrow-band question

For fixed c,w>0 consider integer orders |n−cA²|≤wA^(3/2). The question is whether nonpositivity of H_{2n}(A) on these bands forces RH. The original tail estimate in O26 and the corresponding residue-class argument in O29 are superseded. The transfer distribution has standard deviation of order A^(3/2) for fixed lower center. The calculation in Part II explains the resulting bounded exponent and supplies the replacement. The transition calculation below concerns the forward implication on RH.

### O27. A sharp transition for the plain row

Under RH define the absolutely convergent real series (with both signs of γ)

    F_c(y)=−4 Σ_ρ exp(−cγ²) exp(iγ y),    M(c)=sup_{y∈R} F_c(y),    c>0.

There is a unique c_*∈(0,1) with M(c_*)=1. For every fixed w>0,

    lim_{A→∞} max_{|n−cA²|≤wA^(3/2)}
      H_{2n}(A) · 4r^(2n+2)/(2n+1) = M(c)−1,        r=A−1/2.

Thus below c_* each sufficiently late band has a positive witness **even on RH**. Above c_* each sufficiently late band passes. At equality this determines the normalized limit only. For the prime-only comparison the right side is M(c)−2 and the transition is instead M(c)=2.

By O25 the normalized zero contribution is exactly −4 Σ(1−iγ/r)^(−2n−2). At each fixed γ this equals the corresponding term of F_c((2n+2)/r) up to o(1) uniformly throughout the band. Summation is justified for large A by a summable majorant: for r²≥12 and n≥c r²/2, bound by (1+γ²/12)^(−6c), or replace 12 by any fixed larger number D with cD/2>2. The remaining scaled terms tend uniformly to zero. The y grid has spacing 2/r and length tending to infinity. A uniformly convergent trigonometric series takes values arbitrarily close to its supremum on every sufficiently long interval. Indeed truncate to finitely many frequencies and cover the compact closure of their phase orbit by finitely many translates of a neighborhood of a maximizing phase, using density of the orbit. Uniform continuity handles the grid. This establishes the limit.

For the transition, M is continuous by uniform convergence locally in c. It decreases strictly. For d>0, F_{c+d} is the Gaussian convolution of F_c with variance 2d. On every interval of some fixed length there is a point of F_c separated below its supremum by a fixed amount, since it is nonconstant and the same recurrence applies near a lower value. Uniform continuity gives a whole interval of fixed width. The Gaussian assigns a uniformly positive mass there when the interval is chosen at bounded distance from the evaluation point. This gives strict decrease of the supremum. O25 gives M(1)<1. For any nontrivial zero the Fourier coefficient of the nonnegative function M(c)−F_c has modulus 4 mult(ρ)exp(−cγ²), bounded by its mean M(c) by integration on long intervals. This exceeds two for small c. Existence of at least one zero also follows from the even order-one product and nonconstancy of ξ. This completes the transition analysis.

### O28. Enclosing the transition without external zero tables

The following are implications on the RH side of O27:

| source | strict lower c | strict upper c |
|---|---:|---:|
|all prime powers|0.0108094413|0.0108094657|
|primes only|0.0078137158|0.0078143621|

Thus **c=11/1000 works in O26**, for either row. This equivalence is unconditional. The computation below evaluates the constants in the forward implication, without assuming the sought inequality to obtain its converse.

**Moment construction.** Put p_k=Σ_{γ>0} γ^(−2k) under RH. Compute instead the unconditional Taylor data (−1)^(k+1) k [z^(2k)] log ξ(1/2+z). The product in O25 identifies these with p_k on RH. For k=1,…,48, if D_j=[z^j] z∂_z log ζ(1/2+z), the unconditional data are

    (−1)^(k+1) [D_{2k}/2 + ζ(2k,1/4)/(2·4^k) − 4^k].

This uses the gamma Weierstrass product at 1/4 and log(1/4−z²). Formal division only needs ζ(1/2) nonzero. xirows.py and xiwide.py use O5 Euler–Maclaurin with respectively (N,q,ternary places)=(384,192,600),(512,256,800), retaining degrees through 96. Their logs contain k and the lower and upper integers in units 3^(−places). With 2q=N on |z|=1/4 the rising product is bounded by N^N. Hence the coefficient error through 96 is at most 4·N·4^96·6^(−N) by the Bernoulli bound, below 10^(−200), 10^(−300) respectively. For the Hurwitz term at m=2k replace N by N+1/4 at the start of the tail, and use the bound 4N((N+96)/(6N))^N, also within these margins. The routines add these errors before the formal division or gamma combination. No installed operation in 00b supplies the high-order Hurwitz and ξ coefficient rows. All transcendental enclosures use the unchanged samcalc library.

**Recovering positive nodes from the moments.** Volume 32 §1 motivates the positive moment treatment. Set x_j=200/γ_j² in decreasing order with multiplicity. spectrum.py scales the moments by 200^k, then Newton identities give e_j(k), the elementary symmetric sum of order j on the x_i^k. For k=floor(48/j), the largest j-fold product Y_j lies between e_j(k)/e_j(k−1) and e_j(k)^(1/k), by a weighted average and a sum of positive powers. The root upper bound uses interval bisection from 2, valid since 200²p_2<2 by xiwide.log and e_j(k)^(1/k)≤√e_j(2)≤√(2^j/j!)<2. Ratios Y_j/Y_{j−1} give the initial node brackets. The initial 600-place calculation failed in spectrum_first.py during refinement when the denominator ball straddled zero. This did not certify a node there. The 800-place calculation uses xiwide.log and skips trial polynomials whose denominator lower bound is nonpositive.

For any proposed real polynomial P, k≥1, deg(P²)+k+2≤48, define a,d,f as the sums of P(x_i)² x_i^(k+r) for r=0,1,2 from the moments. If a>0 then some node lies within sqrt((f−2vd+v²a)/a) of v, taken as the midpoint of d/a. Indeed this is a weighted mean square distance. Only intervals separated from the brackets of both neighboring nodes (one for the largest) are intersected with the target. spectrum.py uses products of linear factors at other midpoints. sharpen.py uses exact fraction-free elimination on rounded Gram entries to propose polynomials minimizing distance-weighted cost at a trial point. Every inclusion uses the original interval moments independently of the quality of the proposal. sharp.log gives the following positive ordinates as endpoint pairs in units 10^(−13):

    141347251417346 141347251417347
    210220396387715 210220396387716
    250108575801456 250108575801457
    304248761258585 304248761258605
    329350615876734 329350615878050

**Bounding the heat maximum.** Let R_k be the residual kth moment of x after these first five nodes. heat.py bounds all remaining x by X=min_{1≤k≤30} upper(R_k^(1/k))≤0.1416008427031. For h=floor(200c/X), monotonicity of exp(−200c/x)/x^h on 0<x≤X gives a positive-ordinate tail bound R_h exp(−200c/X)/X^h. The sum of the first five absolute contributions plus this bound, times eight, bounds M(c) above. For a lower bound take y=273348529 π/γ_1. phase.cpp surveyed odd multiples using approximate squared phase losses solely to propose this value. The subsequent samcalc interval calculation uses −cos near odd multiples of π via 1−2sin² of half the residual and subtracts the entire possible tail. The four edge rows of heat.log bound the lower estimates at the two lower endpoints above 1.000000019 and 2.000000009 respectively, and the upper estimates at the upper endpoints below 0.999999991 and 1.999999959 respectively. No assertion of rational independence is needed.

Reproduction order for the successful run is python3 xiwide.py > xiwide.log, python3 spectrum.py > spectrum.log, python3 sharpen.py > sharp.log and python3 heat.py > heat.log. Proposal search used g++ -O3 phase.cpp -o phase followed by ./phase > phase.log. Intermediate proposals are replayed on import.

### O29. Arbitrarily sparse integer bands with one residue class

Fix c=11/1000 and w=1/50. Put A=j², j a positive integer. Choose any residue b modulo j, separately for each j if desired. Test only

    |n−c A²|≤w A^(3/2),       n≡b mod j,      m=2n.

For the plain prime-only row define

    Q_m(A) = (A−1)^(m+2) Σ_p (log p)^(m+2) p^(−A)/(m+1)!.

This is one plus the normalized H_m(A) for primes. Under RH it is <1 on every sufficiently late band by O27–28. If RH fails, **every** sufficiently late band and **each** residue class has some

    Q_m(A) > 1+exp(−cA).

The converse in the preceding statement uses Part II, O5. In particular, the tail estimate in the original Run 107 O29 is excluded from the derivation.

## Part II. Repairing the transfer, Run 108

### O1. Correction to the transfer scale

The original argument is in Run 107 O26 and O29–35, reproduced as Run 108 reading 63. The finite rows and their cutoff comparisons stand. The converse argument in O26 and O29 has a scale error. At fixed a, p=(a−1)/(A−1), l+1∼2c(a−1)A,

    p² A³/(l+1)² ∼ 1/(4c² A).

Consequently the Chernoff estimate there has a bounded exponent. Indeed the sum of l+1 geometric waiting times has variance (l+1)(1−p)/p² ∼ 2c A³/(a−1). Its standardized distribution tends to normal by Lyapunov, since p times each waiting time has uniformly bounded third absolute moment. The omitted mass at fixed multiples of A^(3/2) does not even tend to zero for centered means. The question is how to recover a sufficient prime comparison.

### O2. One-sided extension with unchanged prime precision

Use A=j², c=.011, w=.02, C=.0111. Choose any b modulo j and take n congruent to b in

    c A²−w A^(3/2) ≤ n ≤ C A²+w A^(3/2).

With m=2n, define Q_m=(A−1)^(m+2) Σ_p (log p)^(m+2) p^(−A)/(m+1)!.
Use the Run 107 O30 integers K=2^ceil(A/31), D=2^ceil(A/20), R=ceil(A/128), h(z)=2 Σ_{0≤i<R} z^(2i+1)/(2i+1). For e=floor(log₂ p) set

    d_p=floor(D[e h(1/3)+h((p−2^e)/(p+2^e))]),
    I_m=Σ_{p≤K} floor(((A−1)d_p)^(m+2)/(D^(m+1)(m+1)! p^A)).

Ordinary RH is equivalent to max I_m≤D for one chosen class at arbitrarily large j. The same holds with 8K. More precisely, with Θ the supremum of real parts of ordinary nontrivial zeros, uniformly over classes,

    lim A^(−1) log max |I_m/D−1| = −2c(1−Θ).

Here and below the maximum uses the displayed band. The proof uses the analytic expansion and RH transition bounds of Run 107 O22–25 and O27–28 independently of O26.

First, O30's all-integer gamma tail argument applies because 2C<log(2)/31. The strict inequality follows already from log 2>2(1/3+1/81+1/1215). The omitted tail is exp(−Ω(A²)). Outer floors cost ≤8K/D and the inner logarithms cost at most a polynomial times D^−1+A·9^−R, both with exponential rate strictly below −c. Under RH the O27 expansion is uniform on this compact range of n/A² by its summable majorant. The heat supremum decreases with time by Gaussian averaging and O28 places the prime transition below c. Hence Q_m−1 is strictly negative with magnitude comparable to ((A−1)/(A−1/2))^(m+2), giving the asserted limit by taking the first available n. For Θ<1 the O33 upper bound follows directly by Cauchy on radius A−Θ−ε for the pole-subtracted prime square-log series H, with polynomial growth on this disk as in O33. For Θ=1 use the all-integer polynomial bound.

For the lower bound when Θ>1/2 take 2c(1−Θ)<d<c. Choose a zero β+iγ and an interior u in (c,C) with 2u(1−β)<d. Let δ=min(u−c,C−u). Choose a sufficiently large fixed integer a and all even l with |l+1−2u(a−1)A|≤√A. Write H_l(s)=[z^l]H(s−z), where H(s)=Σ_p log²(p)p^(−s)−1/(s−1)². Set q=2j, ω=exp(2πi/q), h=A−a. Taylor expansion gives

    Σ_{v<q, v≥0} ω^(v(l−2b)) H_l(A−ω^v h)
      = q Σ_{k≥l, k≡2b mod q} binom(k,l) h^(k−l) H_k(A).

For v≠0 the real part of the center is ≥a+1 eventually, so the total is O(q poly(l) a^−l) by absolute comparison including the pole. The absolute coefficient bound at A is O((k+1)^3 (A−1)^−k) by the O26 Cauchy estimate. Removing (A−1)/(a−1)^(l+1) from the summand majorant leaves the geometric sum law of O1 times (k+1)^3. Its mean for k+1 is 2u A²+o(A²). Outside the band the deviation is ≥δ A². For a geometric G on 1,2,... the log mgf of pG has second derivative ≤16 on |t|≤1/2. Thus with η=δ/(3u), Chernoff at ±η/16 gives probability ≤2 exp(−η²(l+1)/32). Cauchy–Schwarz absorbs the polynomial at half that exponent. This supplies κ=η²/64 independent of a.

If all Q_k≤1+exp(−dA) on the selected class, the in-band upper estimate uses H_k(A)≤(k+1)(A−1)^(−k−2) exp(−dA). Together the bounds give

    H_l(a) ≤ poly_a(A) (a−1)^−l (exp(−dA)+exp(−κl)) + O(q poly(l) a^−l).

The nearest pole distance r_a≤|a−β−iγ| satisfies r_a<a−1/2, log(r_a/(a−1))<κ and 2u(a−1) log(r_a/(a−1))<d for sufficiently large fixed a. The nearest poles are ordinary zeros, each contributing a negative double-pole coefficient proportional to multiplicity. Their normalized even-order sum is a nonzero finite real trigonometric sum of mean zero (the arguments are strictly between −π/2 and π/2 and nonzero). It exceeds a fixed positive constant with bounded gaps by compact orbit recurrence. More distant poles contribute exponentially less by Cauchy after subtracting the nearest principal parts. Thus some l in the interval has H_l(a)≫_a l r_a^−l, contradicting the upper bound. This works in every late class. Rounding preserves the excess above one and letting d decrease gives the claimed rate.

The independent arithmetic step remains to obtain the upper comparison on an unbounded selection. The wider band costs more rows at fixed j. The narrower O29 converse remains a separate question.

#### Engine record

Duck 2.3.5 core 0.11.3, campaign 20261226T080141Z. The outer checkout's capabilities launcher could not locate CURRENT_REVISION/capability_menu.py. The supplied 00b menu lists GEN5_LOG_EXPRESSION. ONE_LOG.json and ONE_LOG.submitted.json requested log(2)/31 at 256 bits. ONE108_LOG returned COMPLETED with EXACT_LOG_EXPRESSION and no control_outcome. ONE_LOG.return is the truncated display, ONE_LOG.full.json the full native record. The strict rational inequality above uses the elementary positive series.

### O3. Arbitrarily large fixed thinning factors

In O2 the residue modulus may be any positive integer B≤L√A for any fixed L≥1. Replace q by 2B. The real shift of every nonprincipal center is at least h·2/B²≥1/L² eventually. Put τ=1/(4L²). On the disk of radius a−Θ+τ about any such center, Re s≥Θ+3τ, so O33's polynomial bound makes the total alias cost poly(A)(a−Θ+τ)^−l. Select the offending zero in O2 even closer to Θ so Θ−β<τ/3. Then choose a large enough that r_a<a−Θ+τ. This gives exponential suppression also for the enlarged modulus. The choice of center depends on the fixed thinning factor, never on the residue. On RH an available n within B of the lower endpoint still exists. This also covers A through all large integers.

### O4. Original band when the right edge is attained

Suppose Θ>1/2 is attained. Set r=A−Θ and y=(m+2)/r. Uniformly on the original narrow band,

    (Q_m−1)(r/(A−1))^(m+2)
      = −Σ_{β=Θ} exp(−cγ²) exp(iγy)+o(1),

counting multiplicities and both signs. Indeed remove the ordinary zero terms −Σ(s−ρ)^−2 from H. The remainder is regular with polynomial growth on Re s≥(Θ+1/2)/2 by O22's scaled source decomposition and the ordinary logarithmic derivative partial fractions. Cauchy there gives exponential decay after scaling. Each ordinary factor (r/(A−ρ))^(m+2) vanishes for β<Θ at fixed height and has the displayed expansion at equality. Its modulus is bounded by (1+γ²/N)^(−cN/2) for any sufficiently large fixed N once r²≥N, by monotonicity of (1+x/t)^t. This gives uniform summable domination.

The limiting function is real with mean zero and strictly positive mean square uniformly on long translated intervals by finite approximation and integration of exponentials. Boundedness therefore forces both signs separated from zero on each sufficiently long interval. Its derivative is bounded by absolute summation. Consequently even n in any selected class modulo B=o(A) sample both signs, since the y mesh tends to zero and the available length tends to infinity. The original O29–33 conclusions follow in this case by the same rounding comparison. For RH the forward direction already follows from O2. The unresolved narrow-band case is a supremum strictly above one half approached only at unbounded heights.

### O5. Narrow band restored by positive annihilation

This resolves the remaining case of O4. The original O29–35 statements about prime comparisons survive O1 by a different argument. In fact every class modulo j has a witness on **each** subinterval of the original band of length at least M A log² A in n, for an absolute sufficiently large M and all sufficiently large j, if RH fails. One can use a central interval of this length in place of the full band. The following argument also applies to the full Mangoldt square row before integer rounding.

Fix any ordinary zero ρ₀=β₀+iγ₀ with β₀>1/2 and γ₀>0. Take q=2j. In the selected class start with the first available m=2n. Write

    t_ρ=(A−1)/(A−ρ),    z_ρ=t_ρ^q,    E_k=Q_{m+qk}−1.

For the unrounded sequence the ordinary zero terms are exactly −Σ t_ρ^(m+2) z_ρ^k. The residual is O_ε(exp((−c+ε)A)) uniformly within the band. Indeed Run 107 O25 gives the ordinary partial fractions unconditionally. For the residual use Re s≥1/2+ε' where the scaled terms d≥2 converge absolutely and the trivial zeros are bounded. Cauchy at radius A−1/2−ε' suffices by choosing ε' small. This avoids using RH to move a scaled contour.

Discard ordinates |γ|>T=1.2√A. Their total is ≤exp(−1.44c A+o(A)), since |t|≤(1+γ²/(A−1)²)^−1/2. Reserve one inverse power of the parenthesis for summation at cost O(A²) by Σ|ρ|^−2<∞, and evaluate the rest at T. All remaining positive ordinates have angles

    θ_ρ=q arctan(γ/(A−β)) in (0,2.5)

eventually. Distinct zeros here give distinct z by modulus and angle. Multiplicities will be combined.

For each distinct positive ordinate zero except the chosen one, construct a real polynomial P_ρ with nonnegative coefficients totaling one and P_ρ(z_ρ)=0. It then cancels the conjugate. For γ larger than a fixed large constant G depending on γ₀, take degree N=ceil(π/θ_ρ). The powers from zero through N have maximum angular gap ≤π and so contain zero in their convex hull, regardless of radii. A convex combination gives the coefficients. At the target, Nθ₀≤π/3 for sufficiently large G and A since θ₀/θ_ρ≪γ₀/γ and θ₀→0. Also |z₀|^N≥exp(−O_{ρ₀}(1)) since N=O(√A/γ+1) and log|z₀|=O_{ρ₀}(1/√A). Projection onto the initial ray therefore gives |P_ρ(z₀)| bounded below by a positive constant.

For the finite remaining zeros take N=ceil(2π/θ_ρ). The convex hull contains a disk of fixed positive radius about zero for each such zero: angular gaps up to the last power before 2π are ≤θ_ρ and minimum modulus is bounded below as above. Assign each of powers 0,1,2 an initial small fixed weight λ>0. The remaining weight 1−3λ can cancel their vector sum by the disk property. To avoid an accidental target zero add either sign of

    (λ/4)(x−z_ρ)(x−conj(z_ρ))

to that polynomial. Both choices keep the coefficients nonnegative. At least one has target modulus ≥(λ/4)|z₀−z_ρ||z₀−conj(z_ρ)|. Normalize again at 1, at bounded cost. For fixed distinct zeros z₀−z_ρ=(2/√A)(ρ₀−ρ)+O(1/A), so this lower bound after normalization is ≫1/A.

Multiply these factors to obtain P. By the zero count O(T log(T+2)) (also immediate by Jensen from the O25 theta growth), partial summation gives

    deg P ≪ √A Σ_{0<γ≤T} 1/γ + T log(T+2) ≪ √A log² A,
    |P(z₀)| ≥ exp(−O_{ρ₀}(√A log A)).

The degree constant can be absolute since both choices have degree ≤ceil(2π/θ). The product retains nonnegative coefficients summing to one. Thus P applied to the forward shift of E is a convex average and does not amplify either discarded error. At shift k it leaves

    −2 mult(ρ₀) Re[t₀^(m+2) P(z₀) z₀^k] + O_ε(exp((−c+ε) A)).

Within 0≤k≤ceil(2π/θ₀) there are shifts giving both signs with cosine magnitude ≥1/2. This adds O_{ρ₀}(√A) shifts, absorbed by the degree budget. The surviving amplitude is exp(−2c(1−β₀)A+o(A)). Choose ε<c−2c(1−β₀). Some original sample exceeds one by at least exp(−2c(1−β₀)A+o(A)), and another falls below one by at least that amount. Conversion back to n costs j per shift. All estimates are uniform in starting location and residue. Rounding and cutoff errors from O2 are smaller.

Let β₀ approach Θ through fixed choices after taking the limit inferior in A. Together with the O2 upper bound this gives the original O33 discrepancy exponent and, off RH, the same exponent separately for each sign. On RH use O2's strict deficit argument. Since the number of rows is polynomial, the quadratic exponent doubles. On RH the deficit is O(exp(−cA+O(√A))), so the O33b comparison with h=max(0,floor(2cA²−A^(7/4))) follows by taking logs. Off RH the exponent excludes this comparison eventually. These statements hold on the shortened intervals too.

The construction uses zeros only in the implication from a hypothetical off-line zero to failure of the prime inequality. The integer test needs no zero inputs. The independent bound on the arithmetic side remains open.

### O6. Any slowly diverging multiple of A suffices

Use the density estimate of Run 107 THREE REPORT.md T8a, also used in Run 108 THREE T4. For fixed 1/2<b<β₀ the ordinates above b have summable reciprocals. Leave all β≤b in the residual. Their sum of moduli is ≤O(A²)((A−1)/(A−b))^(m+2), by reserving one inverse power as in O5. It is negligible against the target. Now the O5 degree bound is O_b(√A) and the n length O_b(A). Thus any interval inside the original band of length A f(A) with f(A)→∞ suffices. The constants need not be known to use such a schedule. For the exact exponent one may even fix b strictly between 1/2 and Θ and vary ρ₀ above b. The phase scan length is then uniformly bounded in units of A since the positive ordinates are bounded away from zero. Hence if RH fails some fixed length factor suffices for the exact exponent.

At the unrounded level O5's high factors in this version even have uniformly positive product modulus at the target. Their loss from one is O_{ρ₀}(1/γ) by |1−z₀^k|≤k|1−z₀| and the degree estimate. For the low factors an improvement replaces the O(1/A) survival by a constant. Take the three reserved powers 0,d,2d with d=floor(α√A) for sufficiently small fixed α>0, and replace the perturbation by (x^d−z_ρ^d)(x^d−conj(z_ρ)^d). Their limiting evaluation points exp(2α(ρ−1)) are pairwise distinct including the target and conjugates for α sufficiently small. This modification fits the same degree budget. Thus the small loss in O5 is avoidable at a fixed target.

## Part III. Finite integer comparisons, Run 107

Here O29 means the band and normalization of Part I with the transfer from Part II. In particular the lower estimate in O33 uses the surviving target zero in Part II, O5.

### O30. Finite integer form

Use O29 with

    K=2^ceil(A/31),    D=2^ceil(A/20),    R=ceil(A/128),
    h_R(z)=2 Σ_{i=0}^{R−1} z^(2i+1)/(2i+1),
    d_p=floor(D [e h_R(1/3)+h_R((p−2^e)/(p+2^e))]),  e=floor(log₂ p).

The integer bit length gives e. Define

    I_m(A)= Σ_{p≤K} floor( ((A−1)d_p)^(m+2) / (D^(m+1) (m+1)! p^A) ).

**Ordinary RH is equivalent to max I_{2n}(j²)≤D for one residue class in O29 at arbitrarily large j.** On RH every class passes eventually. This finite test requires only rational arithmetic, prime enumeration and integer comparison.

All approximations are downward. The omitted tail is exp(−Ω(A²)): for log p≥A log(2)/31 insert exp(δ A(log p−A log(2)/31)) and bound the remaining sum over integers by a gamma integral. Explicitly the sum of the unimodal function (log x)^(m+2)x^(−A(1−δ)) is bounded by its integral plus twice its maximum. The integral is (m+2)!/(A(1−δ)−1)^(m+3), and the maximum is ≤the integral times a polynomial in A by Stirling. After normalization the leading log cost divided by A² is at most −δ log(2)/31−2c log(1−δ)+o(1), negative for some small fixed δ since log(2)/31>2c.

Before the outer floors the error in log p is bounded by D^(−1)+O(A·9^(−R)) via the positive atanh series. Relative to log p≥log 2 this costs at most O(A²) times that error on raising to m+2. For the absolute sum use Q_m(A)≪poly(A) by the preceding all-integer integral at δ=0. The outer floors cost ≤K/D. Both log(9)/128 and log(2)(1/20−1/31) exceed c=0.011. Therefore uniformly on the band

    0 ≤ Q_m(A)−I_m(A)/D = o(exp(−c A)).

O29 supplies the dichotomy with room for the rounding. The open task is now an eventual upper bound on these positive integers along even one unbounded selection of bands and residues.

### O31. Executed finite comparisons and all-integer control

Run python3 band.py 8 12 16 18 20. The mounted menu does not enumerate primes with logarithmic atanh floors and this factorial ratio. The unchanged samcalc library supplies prime enumeration and integer ceiling and floor routines. All rational powers use exact integers. band.log columns are j,n,K,D,prime total and all-integer total. This uses b=0. The control inserts every integer from 2 to K with the same weight.

|j|rows|K|D|maximum prime total (n)|maximum all-integer total (n)|control exceedances|
|---:|---:|---:|---:|---:|---:|---:|
|8|2|8|16|0 (40,48)|0 (40,48)|0|
|12|5|32|256|60 (204)|202 (216)|0|
|16|11|512|8192|298 (640)|1607 (640)|0|
|18|13|2048|131072|85613 (1044)|591738 (1170)|12|
|20|17|8192|1048576|985474 (1640)|8474162 (1720)|12|

All 48 prime rows passed. The control passed 24 and exceeded D on 24. In particular the first three blocks did not distinguish the sources by this threshold. The last row at j=20 has both totals zero, illustrating finite cutoff loss. No native control was submitted.

### O32. Sharp exponential cost of separate floors

The precision exponent needed to match the O29 safety margin can be quantified unconditionally. Write M=2c, m=M A+b_A√A with |b_A|≤2w. Replace D by an integer with log D=d A+O(1), d>0. Keep O30's K,R. For the actual O30 value d=log(2)/20 the **full downward error** satisfies uniformly in the band

    log(Q_m−I_m/D)/A → −(d−M).

More generally the loss from clipping exact individual terms to multiples of 1/D, including discarding primes beyond K, has log rate −max(d−M,0). For 0<d−M<log(9)/128 the same holds with the O30 inner atanh floors. For d≤M the lower bound survives all downward approximations. Thus separate floors preserving error o(exp(−cA)) require d≥3c, and every d>3c suffices with O30's inner precision. This is an approximation threshold, not a necessity claim for all RH criteria.

For a prime with u=log p=M A+(b_A+s)√A+O(1), s fixed, Stirling expansion gives for its exact term W

    log W=−[M+s²/(2M)]A+O_s(√A+log A).

Indeed the gamma density in u has log exponent m log((A−1)u/m)−(A−1)u+m, and the remaining factor includes exp(−u) and powers of A,u,m of fixed degree. An interval of unit log length here contains exp(M A+O_s(√A+log A)) primes by the ordinary prime number theorem. If s²/(2M)>max(d−M,0), each such term rounds to zero, costing exp(−s² A/(2M)+o(A)) in aggregate. Let s decrease to the boundary. For the upper bound cut at log p=M A+(b_A+s)√A for any s>0. Below this point flooring costs at most exp((M−d)A+O_s(√A)). Above it the all-integer integral argument in O30 with shift δ=s/(M√A) gives exp(−s² A/(2M)+o(A)), by the quadratic log expansion. Take s large enough, and use the polynomial total bound for d≤M. O30's inner log error is exponentially smaller in the stated range. It follows that for any fixed s>0 the exact discarded mass above that moving cutoff has log rate −s²/(2M).

Consequently the prime cutoff can be reduced to log K=M A+λ√A+O(1) for any λ>2w+2c. At the top band edge b_A→2w the threshold is sharp for the exponential precision target: if λ<2w+2c, some unit log interval above the cutoff has s²/(2M)<c. At equality the log rate alone does not settle the little-oh estimate. These bounds are uniform in the choice of residue because the top available order differs from the unrestricted top by O(j).

### O33. Exact exponent of the finite integer discrepancy

Let 𝓑 denote any one residue class in the O29 band and define

    Δ_j = max_{n∈𝓑} |I_{2n}(A)/D−1|,
    S_j = Σ_{n∈𝓑} (I_{2n}(A)−D)².

Then, uniformly in the chosen residue,

    lim (log Δ_j)/A = −2c(1−Θ),
    lim log(S_j/D²)/A = −4c(1−Θ).

In particular the arithmetic side recovers the right edge itself. For the upper estimate first use Q. On Re s≥Θ+ε the pole-subtracted prime square source H(s) is O_ε((1+|s|)²) by O22 and the partial fraction argument of O25: the ordinary zeros have distance at least ε and the d≥2 terms are absolutely convergent there. For the ordinary zeros the count and inverse-square tail needed here follow from the entire order-one Hadamard product (Σ |ρ|^(−2)<∞). On the circle of radius A−Θ−ε this is polynomial in A. Cauchy and normalization by the main pole give

    |Q_m(A)−1| ≤ poly_ε(A) ((A−1)/(A−Θ−ε))^m.

Take logs divided by A and then ε down to zero. The rounding error in O30 is exponentially smaller with a fixed rate gap.

For the reverse estimate when Θ>1/2, let d>2c(1−Θ) with d<c. Take a zero of real part β so near Θ that 2c(1−β)<d. Apply Part II, O5 to this fixed target. Its surviving contribution has scale exp((−2c(1−β)+o(1))A), exceeding exp(−dA) in every late class before rounding. Let d decrease to 2c(1−Θ). For Θ=1/2, O27–28 give a fixed strictly negative upper bound for the normalized H across the entire band. Returning to Q costs the factor ((A−1)/r)^(m+2)/4 = exp(−cA+O(√A)). Thus the lower estimate survives the O30 rounding also in this case. There are O(A) terms in the band class, giving the second limit.

**Single integer comparison.** Set h=max(0,floor(2c A²−A^(7/4))) using integer fourth roots to decide the floor. RH is equivalent to

    (A+1)^h S_j ≤ A^h D²

on any unbounded sequence of passing j, with a single chosen residue at each. Under RH the argument above gives S_j/D²≤exp(−2cA+O(√A+log A)) by the absolute O25 zero sum with the summable bound in O27. The comparison allows exp(−2cA+A^(3/4)+O(1)). Otherwise the second limit violates it for every sufficiently large j. This reduces the question to a positive integer sum of squares over a thin set of orders.

### O34. Larger finite blocks and exact acceleration

The first accelerated attempt fastband_first.py reused the names l,h for denominator endpoints in the enclosing function, masking the logarithm constant and atanh helper on the next site. Each of the three invocations stopped with TypeError before a row was emitted. The corrected fastband.py separates these identifiers. For each nonnegative operand retain [l,h] times 2^s by downward and upward shifts to about 120 leading bits. Multiply lower by lower and upper by upper and round outward again. Adjacent n differ by j, so the numerator power advances by multiplication by x^(2j), x=(A−1)d_p. If lower numerator divided by upper denominator and upper numerator divided by lower denominator have the same floor, this is the exact integer. Otherwise compute the term with unshortened powers. No fallback was needed.

Commands were python3 fastband.py 21 22 23, then separate invocations at 24 and 25 (parallel runs). fast1.log, fast2.log and fast3.log use the O31 columns plus the block fallback count. totals.py band.log fast1.log fast2.log fast3.log produces totals.log, including all exact S values and maxima of both sources, using integer fourth roots for h.

|j|rows|K|D|max prime (n)|max all (n)|control exceedances|
|---:|---:|---:|---:|---:|---:|---:|
|21|17|32768|8388608|7796379 (1995)|77273385 (2205)|17|
|22|19|65536|33554432|30782671 (2420)|326199903 (2574)|16|
|23|21|262144|134217728|132834393 (2875)|1595119311 (3174)|21|
|24|23|524288|536870912|530645385 (3384)|6747976024 (3672)|20|
|25|25|2097152|4294967296|4237184133 (4075)|59640256897 (4400)|25|

Across O31 and O34, all 153 prime rows pass the one-sided comparison and 123 all-integer rows exceed D. The O33 quadratic comparison is different at finite size. Here h=0 in all ten blocks. Only j=23 passes for primes (S=13970509106649864). Only j=12 passes for all integers (S=61744). This motivated the cutoff sensitivity calculation below.

### O35. Resolving finite cutoff loss

The cutoff K=2^ceil(A/31) is asymptotically sufficient, but the upper end of a finite band can lie close to or above log K in the gamma weight. For j=21,…,25, extend.py evaluates **only** primes K<p≤8K at the same D,R and orders, using O34's outward integer arithmetic. Invocations were grouped as for fastband.py and wrote ext1.log, ext2.log and ext3.log. The two sum columns now coincide, both representing just the prime increment. sensitivity.py combines the original and incremental rows after checking the keys. All three error streams were empty and there were zero exact-fallback calls.

|j|extended cutoff|max increment in one row|extended S|
|---:|---:|---:|---:|
|21|262144|5840555|6969180223305|
|22|524288|30254004|168536543359105|
|23|2097152|90337521|50039078498734|
|24|4194304|528948694|1053928232845267|
|25|16777216|3777101319|94139966705235489|

All five extended quadratic comparisons pass, versus one originally. The maxima and maximizing n of the one-sided prime sums stay exactly as in O34. For j=25, for example, S drops from 35656463745536945920 to 94139966705235489. Thus the cutoff effect was sufficient to change the four failed outcomes without changing the rounding law. The same O30 and O33 statements apply to the extended sums: all approximations stay downward, and their error is bounded by the original error. For future finite checks use 8K in this size range to cover more of the upper rows at the cost of enumerating primes up to eight times the original endpoint. Both original and extended observations remain on record.

## Part IV. Fewer observations and local products, Run 108

### O7. Two finite prime readings without any zero separation input

Here the observation length is fixed at two. The price is an iterated quantifier over centers and the use of both sides of a tolerance. Use integer a≥4, r≥1, m=ar, h=floor√r, K=2^(4r), D=2^(6r). For p≤K define d_p as in O2 with R=r. Let

    B_v(x)=Σ_{i=0}^h binom(h,i) x^(v+i+2)/(v+i+1)!,
    J_v=Σ_{p≤K} floor(D B_v((a−1)d_p/D)/(2^h p^a)),
    λ_a=(2a−2)/(2a−1).

The two readings are J_m and J_{m+1}. Use the single rational comparison

    (J_m−D)²+(J_{m+1}−D)² ≤ D² λ_a^(2m).

Then RH holds iff for arbitrarily large a this passes for arbitrarily large r at each such a. On RH each fixed a has eventual passage. Off RH every sufficiently large fixed a has eventual failure. No selection of nonresonant centers is needed.

To verify the precision, the exact unrounded normalized measurement is the binomial average of Q_{v+i}(a). Outer errors are ≤K/D=4^−r and the inner log errors cost O_a(poly(r)(9^−r+D^−1)) by the integral plus maximum for the all-integer sum. For the tail put b=a−1 and insert (p/K)^(b/2) above K. The all-integer integral gives at most poly_a(r) times

    2^(−2br) 2^(ar+O(√r)) = 2^((2−a)r+O(√r)).

The maximum has the same bound up to polynomial factors by Stirling. These errors are o(λ_a^m), since λ_a^a≥1−a/(2a−1)≥3/7>1/4.

On RH, after subtracting one, the nearest singularity is the prime correction at 1/2 with coefficient −1/2 (Run 107 O25 and O27). Its averaged contribution is −λ_a^(v+2)((1+λ_a)/2)^h/2. The remaining terms are exponentially smaller by a larger Cauchy circle at fixed a. Thus both deviations are o(λ_a^m).

Off RH choose any sufficiently large fixed a so the nearest poles after subtracting one are ordinary zeros at distance less than a−1/2. Set t=(a−1)/(a−ρ) for each such pole. Its contribution is

    −mult(ρ) t^(v+2) ((1+t)/2)^h.

On this finite set |t| is common and exceeds λ_a. The factor |1+t| strictly orders the pairs by Re t, which at fixed modulus separates all except conjugates. The unique leading pair dominates all other ties by exp(Ω_a(h)), and the contribution of the analytic remainder is smaller by exp(Ω_a(m)) after allowing exp(O_a(h)) factors. For the leading term Z at v=m the two real outputs are proportional to (Re Z, Re(t Z)). This real map has determinant −Im t≠0. Its norm is bounded below by a positive a-dependent constant times |Z|. The deviation therefore has m-th root tending to the leading |t| and exceeds λ_a^m eventually. This also explains why a scalar at a single order could be susceptible to phase cancellation.

The initial zeros are used only in this analysis. The arithmetic input consists of primes, bit lengths and positive rational operations followed by floors. The cutoff 2^(4r) trades additional prime enumeration for the simple uniform tail estimate.

### O8. Smaller cutoff and exact finite comparisons

Take odd a≥13, b=a−1, m=br/2, K=2^r, D=2^ceil(3r/2), retaining R=r and h=floor√r. The O7 statement is unchanged with these parameters. Indeed λ_a^m>exp(−r/4) from log(1+1/(2b))<1/(2b). Outer floors cost ≤2^(−r/2). Insert (p/K)^(b/4) for the tail. The integral and maximum cost at most

    poly_a(r) exp(−br(log(2)/4−log(4/3)/2)+O_a(√r)).

The coefficient of r in the decay rate exceeds 1/4 for b≥12. All other estimates are as in O7.

The menu provides exact logs but no prime sieve or batch operation for the binomial factorial floor sum. Local exact check pair.py uses the unchanged Run 107 ONE samcalc_v3_0.py prime sieve and floor_div with Python integer Horner evaluation. Run python3 pair.py 4 6 8 10 12 14 16 18 20. At r≤8 every individual floor was also compared to the direct Fraction formula. No mismatch occurred. In pair.log the columns are a, r, count, D, J_m, J_{m+1}, floor of one million times the squared comparison ratio. Each prime row is followed by a local control deleting primes 3 modulo 4, to check sensitivity to a missing residue class. No native control was declared.

|r|a=13|a=25|a=49|
|---|---:|---:|---:|
|4|3015918|2774626|4631335|
|6|1924547|1501122|1825659|
|8|1326061|836818|817093|
|10|1193451|996072|1180720|
|12|924249|762834|849585|
|14|753470|633138|646233|
|16|710067|668121|725669|
|18|613879|580282|621217|
|20|545584|543127|591667|

Of 27 prime comparisons 18 pass, including all from r=12 onward in this table. No deletion control passes. Passage at r=8 then failure at r=10 for a=49 illustrates the finite variation. At r=20, a=25 the 82025 primes give (1069731490,1069814731) against D=1073741824. The control keeps 40953 primes and gives (533207440,533278578). The comparisons concern these finite centers and orders.

### O9. A single sequence of centers, with arbitrarily slow growth in the observation count

For even integers r→∞ let j=j(r) be any integer tending to infinity with j²≤r. Set b=j², a=b+1, m=br/2, q=j, N=ceil(j^(3/2)). Use K=2^r, D=2^ceil(3r/2), R=r, and d_p as in O8. Define

    Q(v)=b^(v+2) Σ_p (log p)^(v+2) p^(−a)/(v+1)!,
    I(v)=Σ_{p≤K} floor((b d_p)^(v+2)/(D^(v+1)(v+1)! p^a)).

Use v=m+kq, 0≤k≤N. Then

    lim (1/r) log max_k |I(v)/D−1| = −(1−Θ)/2.

Moreover RH is equivalent to every I(v)≤D on any unbounded selection of successful r, meaning that infinitely many r must pass the whole test. On RH all sufficiently large r pass. If RH fails the positive and negative deviations separately have the displayed rate. Thus the number of readings can increase more slowly than any prescribed diverging budget by choosing j accordingly. This uses one sequence, without the iterated quantifier of O7.

Details. The O8 tail bound remains uniform, since the extra order is O(j^(5/2))=o(br), and all polynomial factors from the integral and maximum are polynomial in r. The floor and logarithm errors are O(poly(r) exp(−r log(2)/2)). Under RH, writing λ=b/(b+1/2), the prime correction is −λ^(v+2)/2. Relative to λ^(v+2), ordinary zeros contribute at most

    Σ_ρ (1+γ²/(b+1/2)²)^(-(v+2)/2).

This is bounded, and eventually strictly less than 1/2: along any subsequence with r/b→L in [1,∞] the limit is Σ exp(−Lγ²/4) by summable domination as in O4. For an elementary bound, Run 107 O25 gives Σ(1/4+γ²)^−1<1, and the stronger bound <1/10 follows from 2ξ'(1)/ξ(1)=2+EulerGamma−log(4π)<1/10. Thus the sum is at most (1/10) sup_{x≥0}(1/4+x)exp(−x/4)<1/2. The remaining scaled terms are exponentially smaller by O25 on the 0.4 line. Since (v+2)log λ=−r/4+o(r), this gives the asserted uniform deficit.

Off RH take any fixed β₀>1/2 as in O5. In that argument replace A by a and the step by q=j. Now t=b/(a−ρ) and z=t^q. Truncating at 1.2j costs exp(−.36r+o(r)) or less by the same two-power reservation, since (v+2)/2≥br/4. The angles are asymptotic to γ/j uniformly in relative error through this cutoff, hence below 1.3. For fixed poles z=1+(ρ−1)/j+O(j^−2). The O5 polynomial construction and target scan need O(j log² j) shifts, which fit N eventually. The chosen term has magnitude exp(−(1−β₀)r/2+o(r)), including the survival factor. Other residuals cost at most exp(−r/4+εr) for any fixed ε>0. The matching upper bound follows by reserving two powers in the ordinary zero sum and using |t|≤b/(a−Θ), at polynomial cost. This establishes both sign rates and the equivalence.

### O10. A single positive weighted prime sum

The O9 grid is also a coefficient array. Following the polynomial avoidance idea in FOUR F6–8, let t∈[1/2,1], S(t)=Σ_{k=0}^N t^k. Compute only

    J(t)= Σ_{p≤K} floor( D p^(−a) Σ_{k=0}^N
           t^k (b d_p/D)^(m+kq+2) / ((m+kq+1)! S(t)) ).

There is a deterministic rational choice t=t_r, using polynomial bit work in r before the prime enumeration, for which

    lim (1/r) log |J(t_r)/D−1| = −(1−Θ)/2.

Consequently the single rational comparison |J(t_r)−D|≤r D λ^m on arbitrarily large even r is equivalent to RH. On RH each exact constituent has a negative error of magnitude O(λ^m), uniformly by O9. For the lower bound on RH use λ^(m+Nq+2)=exp(−r/4+o(r)). The integer floors act after summation and have the same error bound as in O9.

Here is the selector. Put L(s)=(log ζ(s))'' and let

    W(v)= b^(v+2) [z^v] L(a−z)/(v+1)! · v!.

In this display [z^v] means the ordinary Taylor coefficient, so the multiplier is b^(v+2)/(v+1). This is the full prime-power measurement, with Λ(n)log n in place of the prime weight. The difference W(v)−Q(v) has size O_ε(exp((−1/4+ε)r)) uniformly: the prime powers of degree at least two converge absolutely on Re s≥1/2+ε and the same Cauchy circle applies. Obtain rational approximations to each W(v) within 2^−r by O11 below. Form the polynomial with coefficients these approximations minus one. Among t_i=(N+i)/(2N), 0≤i≤N, choose the first maximizing its absolute value.

If RH fails the maximum absolute coefficient has O9's off-line rate because the replacement error is strictly smaller in exponential order. Interpolation on the grid bounds every coefficient by (N+1)(4N)^N times the largest sampled value: each numerator product has coefficient norm at most 2^N and each denominator is at least (2N)^−N. Since N log N=o(r), maximization preserves the rate. Replacing W by Q, dividing by S between 1 and N+1 and applying the final rounding preserves it as well. The selector uses an analytic surrogate. It is independent of the enumerated primes, but does extract information about the deviation. O12 below gives a common parameter variant.

### O11. Elementary rational surrogate without prime enumeration

For clarity use ordinary Taylor coefficients throughout. The generating function is

    W(v)=b^(v+2) [z^(v+2)] log ζ(a−z) · (v+2),

by differentiating twice. Compute log η(a−z)−log(1−2^(1−a+z)), dropping constants, where η is alternating zeta. Use M=r^4 and the finite Euler transform

    η_M(s)=Σ_{h=0}^{M−1} 2^(−h−1) Σ_{i=0}^h (−1)^i binom(h,i)(i+1)^(−s).

To verify the uniform remainder on |z|≤1, insert the gamma integral. The inner sum becomes the integral of x^(s−1) exp(−x)(1−exp(−x))^h divided by Γ(s). The infinite geometric sum gives η, and the error is ≤2^−M Γ(Re s)/|Γ(s)|. The ratio is bounded by an absolute constant for Re s≥2 and |Im s|≤1 by the gamma recurrence down to the compact strip 2≤Re s≤3. For all large r, η(a−z) and 1−2^(1−a+z) are uniformly within 1/4 of one by absolute convergence.

Replace each log n for n≤M by its bit-length expansion in O2 with M terms of each atanh series (no final floor). On |z|≤1 use n^−a exp(z log n). The perturbation is O(log(M+2)9^−M) per term since n^(1−a)≤1. Summing with absolute Euler weights costs at most M. The n=2 replacement for the denominator has the same bound. Thus the analytic logs near one have uniform error O(2^−M), and Cauchy at radius one bounds every Taylor coefficient error likewise. Multiplication by (v+2)b^(v+2) costs exp(O(r² log r)), so the resulting errors are below 2^−r eventually. The procedure is defined at small r by taking zero coefficients if either rational constant term vanishes.

Only the Taylor series through degree m+Nq+2 are required. For a rational series F with nonzero constant use the formal series of log(1+(F−F(0))/F(0)). Its coefficients through degree d need only d powers. All bit sizes are polynomial: the input has polynomially many rationals of polynomial bit length, hence a common denominator of polynomial bit length. At each of the exponential and logarithmic expansions the maximum denominator needed divides the relevant common denominator to power d times d! after incorporating the constant inverse. Numerators remain polynomial in bit length by the same product bounds and at most exponential-in-polynomial counts of terms. Truncated polynomial arithmetic therefore suffices. This is a bit complexity construction, with no claim that the large Euler table is economical for the finite checks.

### O12. A common parameter for every center schedule

There exists one computable real t in [1/2,1] working simultaneously for all j(r) of O9. The integer calculation may instead use a single rational t_R per block R≤r<2R, R dyadic. This prevents the choice of a separate optimizing parameter per row.

Start with the full interval. In block R collect all nonzero O10 surrogate polynomials for even r in the block and 2≤j≤√r. Let d be their total degree. Subdivide the current interval into B=16(d+1) equal cells. For each midpoint x test, for every such polynomial P,

    Σ_{k≥1} |P^(k)(x)/k!| δ^k ≤ |P(x)|/2,    P(x)≠0,

where δ is cell length divided by 8(d+1). Take the first successful midpoint as t_R and keep its closed radius-δ interval. A midpoint at least one cell length from every complex root exists, since each root disqualifies at most three midpoints. At that point the sum divided by |P(x)| is bounded by exp(d/(8(d+1)))−1 via the product over roots, so the search succeeds using only rational operations.

To see the quantitative bound at any point of the retained interval, let L be its parent's length. The Taylor test gives |P(t)|≥|P(x)|/2 throughout. Conversely each coefficient in powers of the original variable has magnitude ≤2|P(x)|(2/δ)^deg(P), by expansion of (t−x)^k and |x|≤1. Since d is polynomial in R, log(1/δ)=O(log²(R+2)) by multiplying the interval ratios through the preceding dyadic blocks. Each individual degree is O(R^(3/4)). Hence the coefficient cost is exp(o(R)), as needed in O10. The intervals shrink to a unique computable t. The finite block midpoint satisfies the identical estimates, and all earlier blocks together still require only polynomial bit work in R. If a surrogate is identically zero it imposes no test. Along an off-line schedule O9 forces eventual nonzero surrogates. On RH every parameter works. No decisions about zeros are needed by the interval search.

### O13. Consecutive orders and quantitative thinning

For absolute comparisons in O9 take q=1 and replace N by ceil(j exp(−√log j)). The same exact discrepancy exponent holds. The integer-only length ceil(j/2^floor√(bitlength j)) also works. In either case the full order interval is o(j), even though a unit displacement of the saddle in log p costs j² orders. The O10–12 weighted conclusions hold with these choices. The one-sided O9 argument still uses positive coefficients and its larger step.

Here is a quantitative form. For Θ>1/2, any 0<δ<(2Θ−1)² allows N=ceil(j^(1−δ)). Choose 1/2<σ<β₀≤Θ with δ<(2σ−1)², and take β₀ from a fixed target zero. By Run 107 THREE T8a and the refinement after T8d (line 260), for some κ>δ there are O_σ(j^(1−κ)) zeros with β≥σ and |γ|≤1.2j. Keep only this set. The omitted terms and prime power correction are exponentially smaller than the target by O9, since β≤σ gives exp(−(1−σ)r/2+o(r)). For the target t₀ and each other distinct retained t=(a−1)/(a−ρ), multiply factors

    (x−t)/(1+|t|).

Include the conjugate of the target among the removed points. The product has coefficient absolute sum at most one. Its value at t₀ has modulus ≥(c₀/j²)^degree for some fixed c₀>0: the distance |ρ−ρ₀| is bounded below by discreteness at this one fixed zero and both denominators are O(j²). No separation among the other poles is needed. Its degree fits N eventually, and the loss is exp(−o(r)). Applying this complex coefficient functional to the real measurement vector isolates the target with its full exponential rate. This establishes the lower bound by the maximum norm. Take fixed β₀ approaching Θ after the limit inferior. On RH even one order has the rate. Choosing any fixed small admissible δ off RH covers both initial subpower savings without needing Θ in the test.

For example Θ=1 would force the full discrepancy exponent in just ceil(j^ε) consecutive readings for each ε>0. Conversely if N=ceil(j^(1−δ)) and the O10 tolerance is met on the entire grid infinitely often, then Θ≤(1+√δ)/2. This last implication uses the unweighted absolute errors individually, without an averaging selector.

### O14. An all-integer prime product with no startup exceptions

The diagonal prime source in Run 107 carries (log p)². Remove one mark and integrate once in the endpoint instead of taking high Taylor orders. This gives the following particularly short criterion.

**Ordinary RH is equivalent to**

    x^(x³) ∏_{p≤x} p^(2(x−p)) < (x+1)^(x³)

**for every positive integer x.** Eventual passage gives the same equivalence. Only integer powers and the primes through x occur. The product inside the square can also be generated by multiplying successive primorials. The next section gives a sparse version.

Write F(x)=Σ_{p≤x}(x−p)log p and G(x)=Σ_{n≤x}(x−n)Λ(n). For x>1 use

    G(x)=x²/2 − Σ_ρ x^(ρ+1)/(ρ(ρ+1)) − x log(2π)
          + ζ'(−1)/ζ(−1) − Σ_{k≥1} x^(1−2k)/(2k(2k−1)).

Here and throughout, ρ counts ordinary zeros with multiplicities. To see the identity without a limiting endpoint convention take Mellin transforms against x^(−s−2) on [1,∞), Re s>1. The left side gives (−ζ'/ζ)(s)/(s(s+1)). For each pole u=1,ρ,−2k of −ζ'/ζ with residue c_u=1,−1,−1 respectively, partial fractions of c_u/((s−u)s(s+1)) give the displayed pole terms and corrections at 0 and −1. More explicitly, subtract the linear interpolation of −ζ'/ζ at 0 and −1, then divide by s(s+1). The constant and linear terms vanish and each reciprocal pole becomes c_u/[u(u+1)(s−u)]. This follows termwise from the genus-one Hadamard and gamma partial fractions as in Run 107 O25. Restore the interpolation using ζ'(0)/ζ(0)=log(2π). Absolute convergence and Mellin uniqueness give equality of the continuous functions.

Assume RH. The absolute ordinary zero contribution is <x^(3/2)/10 by Σ|ρ|^−2=2+EulerGamma−log(4π)<1/10 and |ρ+1|>|ρ|. For explicit slack, EulerGamma<0.58 by harmonic summation with the integral correction 1/(2(n+1))≤H_n−log n−EulerGamma at n=20 (sum the trapezoid lower bounds for 1/t, or use log(1+1/k)−1/(k+1)≥1/(2(k+1)²)). Also log(4π)>2.5. By the functional equation ζ'(−1)/ζ(−1)=log(2π)−1+EulerGamma−ζ'(2)/ζ(2)<3, since Σ_{n≥2} log n/n²≤log(2)/4+∫₂^∞ log t/t² dt<1.1 and 1.8<log(2π)<1.9.

Even prime powers alone give G(x)−F(x)≥(x/2)ψ(√(x/2)), with ψ(y)=Σ_{n≤y}Λ(n). For h=floor(y/2) the central binomial coefficient divides lcm(1,…,2h) since each valuation summand is zero or one, and is ≥2^h by its product formula. Thus ψ(y)≥(y/2−1)log 2, also for h=0. Consequently

    F(x) ≤ x²/2 − (log(2)/(4√2)−1/10)x^(3/2)
                  − (log(2π)−log(2)/2)x + 3.

The first parenthesis is positive and the second exceeds 1.45. For x≥4 this gives F(x)<x²/2−x/4≤(x³/2)log(1+1/x). For x=1,2,3 the products before squaring are 1,1,2, and direct substitution passes.

Conversely let the integer inequalities hold eventually. Then F(n)<n²/2. Between consecutive integers F is linear, so H(x)=x²/2+1−F(x) is eventually positive by the chord error ≤1/8. Its Mellin transform is

    1/(2(s−1)) + 1/(s+1) − (Σ_p log p p^−s)/(s(s+1)).

The prime series equals −ζ'/ζ minus the degree ≥2 powers analytic for Re s>1/2. The pole at one cancels. There is no real singularity for s>1/2 by the alternating series on (0,1). For an eventually nonnegative function the real abscissa of convergence is singular if finite: discard the initial compact piece, expand at a real point to the right and use monotone convergence for the series in the leftward displacement. Analyticity across the abscissa would make the integral finite to its left. Hence the transform is analytic throughout Re s>1/2. Any off-line zero to the right gives a nonremovable pole there. Symmetry completes the converse.

#### Local integer checks for O14

product.py uses the retained calculator sieve through 128. It steps P by prime multiplication and Q by multiplication by the previous P, checks Q against the direct product and compares the actual integer powers. product.log records x, Q bit length, comparison and right minus left bit lengths. All 128 comparisons pass. At 128 the bit lengths differ by 3431. This is a local exact integer check, with no native declaration.

### O15. Sparse blocks of integer powers

Fix **any** positive integer k. In O14 it suffices that for arbitrarily large integers J the comparison passes at x=n^k for every J≤n≤J·bitlength(J). Even k extremely large is permitted. The test uses the same primorial recurrence. If RH fails then for every sufficiently large J there are both passes and failures in the block, each with log margin of magnitude J^(k(1+Θ)+o(1)) at some site.

Write f(u)=exp(−u)(F(exp u)−exp(2u)/2). From O14,

    f(u)=−Σ exp(ρu)/(ρ(ρ+1)) + O((1+u)² exp(u/2)).

Indeed all prime powers of degree ≥2 through x contribute after dividing by x at most O(√x log² x) by integer counting. The correction from replacing x²/2 by the logarithmic comparator is bounded in this normalization.

Suppose Θ>1/2. Fix 1/2<σ<β₀≤Θ with a target zero ρ₀, choosing its lowest positive ordinate among zeros with that real part. Use the positive shifts of Run 107 THREE T8a–c. For each other distinct conjugate pair with β≥σ take a shift by π/γ with probability 1/(1+exp(βπ/γ)), and zero otherwise. Add these independent shifts. The total length is bounded by a fixed D from summability of reciprocal ordinates. The expectation of exp(ρV) for the sum V vanishes at each removed zero. It is nonzero at ρ₀ since on its vertical line all removed heights are larger, and the sum of deviations of the factors from one converges. The series for f is absolutely convergent on each compact interval, so averaging f(u+V) leaves just the target sinusoid times exp(β₀u), up to O(exp(σu)). Varying u over one period gives both signs of size ≫exp(β₀u), hence the same for f at points within a fixed distance to the right. The fixed distance depends on the selected zero and σ.

For sampling, the zero series changes by at most

    O(exp(Θu) h log²(2/h))

on a step of size h≤1/2 by summing min(2,|ρ|h) up to an absolute constant against the reciprocal-square weights, using the O(T log T) count. Keep the prime-power error separately. At u=k log J the mesh of k log n is ≤k/J. Take β₀>Θ−1/k, arbitrarily close to Θ. The sampling loss is negligible. The available length k log(bitlength J) eventually covers the fixed shift and period. The uniform upper bound follows from absolute convergence and the subpower block ratio. Let β₀ approach Θ. On RH O14 supplies every comparison.

If Θ is unattained even the interval J≤n≤(1+ε)J suffices off RH for any fixed ε>0. First choose σ fixed, ignore finitely many heights up to a large T so the remaining shifts and one period fit, then choose β₀ above the real parts of every ignored pole. Their finite contribution is lower order.

### O16. A local prime product with no startup exceptions

For n≥1 form

    P(n) = ∏_{n<p≤2n} p^(2(p−n)) · ∏_{2n<p≤4n} p^(4n−p).

**RH holds iff for every positive integer n**

    (4n)^(12n³) P(n) < (4n+1)^(12n³).

Only the primes in (n,4n) enter. Omitting any initial segment of tests gives the same equivalence. The sparse sampling statement O15 also holds for P(n) in place of its original product.

Write ΔU=U(4n)−3U(2n)+2U(n). Then ΔF=log P(n) by direct cancellation, and Δ annihilates constants and linear functions. Its Mellin multiplier is 4^(s+1)−3·2^(s+1)+2=(2^(s+1)−1)(2^(s+1)−2), nonzero for Re s>0. The shifted lower integration endpoints change the Mellin transform only by entire functions. For the O14 converse extend log P(x) by ΔF at real x. The chord loss of the quadratic is at most 3/4. Also account for downward slope jumps at half-integers from −3F(2x). On an interval [n,n+1] the excess over chord interpolation from −3F(2x) is ≤(3/2)log(2n+1), since at most one prime can contribute an interior kink there. Positive terms lie below their chords. Use 3x²+2+2log(2x+2)−ΔF. This has the same poles in Re s>1/2 and is eventually positive if the integer test passes eventually. Alternatively O15 applies directly: the normalized zero coefficients are multiplied by the nonvanishing bounded multiplier above, and the same positive shifts and continuity estimates give both signs of size n^(1+Θ+o(1)) in every late block off RH.

For the forward implication put Z=Σ|ρ|^−2 on RH. Then Z<.047. An exact rational verification in constants.py and constants.log uses Machin's formula with alternating bounds, the harmonic upper bound for EulerGamma at n=100 from O14 and positive atanh partial sums for log 100 and log(4π). The upper bounds rounded up to millionths are 577257 for EulerGamma and 46233 for Z.

Even powers in G contribute B(x)=Σ_{m≤√x} Λ(m)(x−m²). All shell weights are nonnegative, hence ΔF≤ΔG−ΔB. With z=√x,

    B(x)=2zG(z)−2∫₀^z G(t)dt
        = 2x^(3/2)/3 − Σ_ρ 2x^(1+ρ/2)/(ρ(ρ+2))
          − x log(2π) + E(x),    |E(x)|≤14+log x    (x≥1).

Indeed the constant term cancels. The trivial-zero remainder for t≥1 is bounded by 1/t since Σ 1/(2k(2k−1))=log 2. Below one extend the other terms and use G=0. The integral of their absolute values times two is bounded by 2(1/2+.047+1.9+3)<11, using 0<ζ'(−1)/ζ(−1)<3. The contribution for t≥1 is at most 2+log x.

Thus with n≥1,

    log P(n) ≤ 3n² − c₁ n^(3/2) + c₂ n^(5/4) + 90+6log(4n),
    c₁ = (2/3)(10−3·2^(3/2))−.047(10+3·2^(3/2)) > .14,
    c₂ = .094(4^(5/4)+3·2^(5/4)+2) < 1.4.

For n≥65536, n^(1/4)≥16, so this is strictly less than 3n²−3n/8, which is below 12n³ log(1+1/(4n)) by the first two terms. The remaining finite inequality is unconditional and follows by the integer computation below.

#### Reproducible lower range

shell.py and shell.log check every n from 1 through 65536. The supplied native menu lacks the batch primorial recurrence and sieve, so this is local rational interval arithmetic using the retained calculator sieve. In units L=2^48, form the floor of L times each 18-term doubled atanh series at arguments ≤1/3. The omitted series is bounded by 2·3^(−37)/(37(1−1/9))<1/L. Adding two units per series therefore covers the tail and flooring. Use bit-length range reduction as in O2, so the upper log has error ≤2 bitlength(p) units. Cumulative sums integrate these upper logs into P[m] in the script, representing L F(m) from above. For the negative term −3P[2n] add back 3(2n)²·40 units since the bit length is at most 20. The least lower bound on L(3n²−3n/8−ΔF) is 39432772487750 at n=1. There were zero failures. An initial version shell_initial.py with output shell_initial.log added only one unit per series, which did not separately allow both the floor and the tail. Its output is retained and superseded by the two-unit check. Neither run was a declared native control.

### O17. A local bit count

For n≥1 and n<p≤4n put

    e(n,p) = floor( n min(2p−2n,4n−p) / p ),
    C(n) = ∏ p^e(n,p)     over those primes.

**Ordinary RH is equivalent to bitlength(C(n))≤2n² for every positive integer n.** Equivalently C(n)<2^(2n²). It again suffices to pass on arbitrarily large blocks as in O15. The only operations in the test are prime enumeration, integer multiplication, division with remainder, comparison and bit length. The bound has no startup parameter.

#### Why the comparator is binary

Let U(x)=Σ_{m≤x}(x−m)Λ(m)/m, V(x)=Σ_{m²≤x}(x−m²)Λ(m)/m² and T(x)=Σ_{p≤x}(x−p)log p/p. With Δ as in O16,

    log C(n) ≤ n ΔT ≤ n(ΔU−ΔV).

The first loss is at most Σ_{p≤4n}log p≤4n log(4n). Every prime power remaining after removing even degrees has a nonnegative shell weight. The main integral of the shell is

    ∫₁² 2(t−1)/t dt + ∫₂⁴ (4−t)/t dt = 2 log 2.

For x>1 the exact expansions modulo affine functions of x are

    U(x) ≡ x log x − Σ x^ρ/[ρ(ρ−1)] − Σ_{k≥1} x^(−2k)/[2k(2k+1)],
    V(x) ≡ −2√x − Σ 2x^(ρ/2)/[ρ(ρ−2)] − Σ_{k≥1} x^(−k)/[2k(k+1)].

Indeed the Mellin transforms against x^(−s−2) use −(ζ'/ζ)(s+1) and −(ζ'/ζ)(2s+2) divided by s(s+1). As in O14, partial fractions give the expansions. In U remove the principal 1/s before interpolating at 0 and −1. Its quotient 1/(s²(s+1)) contributes x log x modulo affine functions. In V the residue 1/2 at −1/2 gives −2√x. All affine terms cancel in Δ.

On RH, |ρ−1|=|ρ| and |ρ−2|≥|ρ|. Put

    d₁=2(3√2−4)−.047(4+3√2) > .097,
    d₂=.094(√2+3·2^(1/4)+2) < .657.

It follows that

    ΔT ≤ 2n log 2 − d₁√n + d₂ n^(1/4) + 6/n,

since each trivial sum is at most 1/(2x) for x≥1. For n≥4096 this is strictly below 2n log 2. For smaller n, binary.py uses the same 48-bit rational enclosure as the corrected O16 computation. It rounds log p upward and log 2 downward and uses the exact exponent floors. binary.log gives zero failures in 1..4096 and least certified margin 195103586505163 units of 2^−48 at n=1. This local check used samcalc_v3_0.py with no native declaration.

For the converse off RH, ΔT−2n log 2 equals

    −Σ [(4^ρ−3·2^ρ+2)/(ρ(ρ−1))] n^ρ + O(√n log²(4n)).

This follows by estimating the removed higher powers directly, as their shell weights after division by m are bounded. The numerator factors as (2^ρ−1)(2^ρ−2) and never vanishes in the open strip. The O15 averaging and sampling argument therefore applies to this series with no change in the exponents for the normalized signal. The extra floor cost divided by n is O(log(4n)). On each sufficiently late O15 block both signs occur for log C(n)−2n² log 2 with magnitude J^(k(1+Θ)+o(1)) when n runs through the kth powers of the block indices. In particular the bit bound fails somewhere. This completes both directions.

The mathematical work still needed for an independent closure is a direct bound on the bit length for these explicit local products, or enough unbounded successful blocks.

### O18. Unrounded interval sweep through 2³⁰

Define the normalized margin

    A(n) = (2n log 2 − ΔT)/√n.

The following finite bounds are independent of RH.

|range|lower bound|upper bound|
|---|---:|---:|
|1..4096|.326943|.956441|
|4096..2³⁰|.359056|.811581|

The unique maximum is at 13, between .956440 and .956441. The second largest value in the first range is below .913087. This checks a stronger comparison than the O17 rounded bit count.

#### Method and custody

The installed menu has no segmented prime-prefix log interval operation at this size. Local integer implementation sweep.cpp uses the odd Eratosthenes sieve, 64-bit fixed point units and 128-bit intermediate integers. Commands:

    g++ -std=c++17 -O3 -Wall -Wextra sweep.cpp -o sweep
    ./sweep 30 > sweep.tsv 2>sweep.log
    python3 verify_sweep.py > verify_sweep.log

At 2³² the sieve returns 203280221 primes. No floating arithmetic is used in the interval bounds. The table has 39169 rows of n, π(4n), lower and upper endpoint bounds in units 2^−32 for √n A(n), and a chord cost rounded down in the same units. The verifier adds one unit before using that cost and checks **both** endpoints of every interval.

For the log table take M=2^16, L=2^64. Accumulate log(1+1/k) for M≤k<2M between its two-term and three-term series. The lower integer is floor(L/k)−ceil(L/(2k²)). Adding 3+floor(L/(3k³)) covers both rounding errors and the third term. This gives log(t/M) and log 2. For e=floor(log₂ p) and Mp=t·2^e+r, the remaining log is log(1+r/(t·2^e)). Its argument increment is ≤1/M, so subtracting 1+L/(2M²) from the scaled linear floor and adding one to that floor enclose it. The d=0 increment case is also covered. Prefix sums of log p and log p/p at n,2n,4n with directed division give ΔT by expansion. In this run p≤2³², so log terms before scaling are <23. The sum of reciprocal-weighted logs is bounded by 23(1+32 log 2). These bounds keep all scaled prefix products below 2^110, with room for the other terms in signed 128-bit arithmetic.

On [a,b] with integer endpoints, h=b−a, only the term −3T(2x) has downward slope jumps. Each such jump has size 6 log p/p at p/2, at most h odd primes contribute, and each hinge differs from its chord by at most h/4 times its slope change. The excess of ΔT over its chord is therefore ≤h² bitlength(2b)/a. For the opposite direction the jumps at p/4 and p have respective sizes 4 log p/p and 2 log p/p, with at most 2h and h primes. Six times the same cost covers them. Divide the resulting positive lower and upper margins by √b and √a respectively, checking by integer square roots. The grid step on [2^k,2^(k+1)] is 2^(floor(3k/4)−5).

verify_sweep.py independently recomputes through 8192 by the retained calculator sieve and 80-bit floors of 30-term doubled atanh series. For each log the error is below 2 bitlength(p) units. After division and the final floor the prefix error in T(m) is ≤m²·34 units there. The allowance 1000n² covers the combination since the sharper bound on T(m) is 34m(m−1)/2, and 16+12+2=30. The comparator contributes ≤4n more. All overlapping endpoint intervals were enclosed in the sweep bounds. All these checks were local, with no declared native control.

#### Native comparisons at the two leading small sites

The engine evaluated the margin differences independently of the 80-bit log table. native_peak.py builds the signed log expression with a directed integer square-root bound at 30 decimal places. For 13, ONE108_PEAK956440 returned POSITIVE and ONE108_PEAK956441 returned NEGATIVE. For 17, ONE108_PEAK913087 returned NEGATIVE. All three ordinary 192-bit GEN5_LOG_EVALUATE tasks returned COMPLETED with CERTIFIED_LOG_EVALUATION and no control_outcome. The requests, submissions and returns are `peak956440.json`, `peak956440.submitted.json`, `peak956440.return`, `peak956441.json`, `peak956441.submitted.json`, `peak956441.return`, `peak913087.json`, `peak913087.submitted.json`, `peak913087.return`. This checks the leading margin interval and the next site's upper comparison.

### O19. Explicit limiting upper margin on RH

Put d=6√2−8 and Z=√2(log(27/(4π))−EulerGamma). On RH,

    A(n) = d + Σ_ρ w_ρ exp(iγ log(2n)) + o(1),
    w_ρ = (3√2−4 cos(γ log 2))/|ρ|² > 0,
    Σ w_ρ = Z,     limsup A(n) = d+Z.

In particular d−Z≈.2199792 is a lower estimate, and d+Z≈.7505835 is attained in the limit superior. This sign supersedes the preliminary sign recorded in the Run 108 exchange. Simultaneous phase recurrence gives the upper extreme. Attainment of the opposite extreme would require a different phase statement.

For the calculation, (2^ρ−1)(2^ρ−2)=exp(iγ log 2)(4cos(γ log 2)−3√2). The ordinary zero term in U is positive x^ρ/|ρ|² before applying Δ. Thus the minus in 2n log 2−ΔT gives the positive weights. The even powers contribute d√n in ΔV with error O(n^(1/4)), and powers of odd degree at least three cost O(n^(1/3) log² n). The omitted affine terms in U are −(1+EulerGamma)x+log(2π) by the Mellin poles. Using U(2)=0 gives

    √2 Σ cos(γ log 2)/|ρ|² =
      −2 log 2 + 2(1+EulerGamma) − log(2π) + 1 + log 2 − (3/2) log 3,

where the final three terms sum the trivial series at 2. Substitution of Σ|ρ|^−2=2+EulerGamma−log(4π) gives Z. Absolute convergence and simultaneous recurrence for every finite set of frequencies give arbitrarily large y with the sum arbitrarily close to Z. Rounding exp(y)/2 to an integer changes y by o(1), so the same holds on the integer grid. The O17 rounded bit deficit, multiplied by log 2 and normalized by n^(3/2), has the same expansion since Σ_{p≤4n}log p=O(n).

### O20. Global maximum and positive lower bound under RH

Under RH, for every integer n≥1,

    d−Z < A(n) ≤ A(13),

with equality on the right only at 13. Conversely either this positive lower bound alone or the finite upper bound alone for all sufficiently large n implies RH by the two signs in O17. Thus the location of the global maximum is itself an equivalent formulation.

For n≥2³⁰ use the following details. For j≥2 put V_j(x)=Σ_{m^j≤x}(x−m^j)Λ(m)/m^j. Then V₂=V. We have

    ΔV₂ + ΔV₃ − ΔV₆ ≤ ΔU−ΔT ≤ ΔV₂ + Σ_{3≤k≤log₂(4n)} θ((4n)^(1/k)),

with θ(y)=Σ_{p≤y}log p. This is inclusion-exclusion of degree multiples on the left, and the bound min(2p−2n,4n−p)/p≤1 applied at each prime power on the right. By the O17 partial fractions, modulo affine terms V₃ has main term −(3/2)x^(1/3), ordinary coefficients −3/[ρ(ρ−3)] at x^(ρ/3), and trivial coefficients −3/[2k(2k+3)] at x^(−2k/3). Consequently

    ΔV₃ ≥ .288 n^(1/3) − .96 n^(1/6) − 8.

Here (3/2)(3·2^(1/3)−2−4^(1/3))>.288 and 3·.047(4^(1/6)+3·2^(1/6)+2)<.96. The central binomial upper bound gives ψ(2m)−ψ(m)≤2m log 2. Summing through the next power of two gives ψ(y)≤4y log 2. Hence ΔV₆≤4 log(2)(4n)^(1/6). Together the cube gain exceeds .657 n^(1/4)+6/n, already by substitution at 2³⁰ and then by division by n^(1/3). This absorbs all potentially unfavorable square oscillation and trivial terms of O17, yielding the strict lower estimate.

For the upper bound θ(y)≤3 log(2)y by induction on integers using θ(m)−θ(ceil(m/2))≤m log 2 from the central binomial and 3ceil(m/2)+m≤3m for m≥3. Put Y=4n. The extra prime-power sum divided by √n is at most

    3 log(2) [Σ_{k=3}^6 Y^(1/k) + (log₂ Y−6)Y^(1/7)] / √n < .167

at 2³⁰ and decreases thereafter. This gives A(n)≤d+Z+.657 n^(−1/4)+6 n^(−3/2)+.167<.923. Here the coarse bounds .265<Z<.266 follow from the same elementary harmonic and log estimates as in O16. The finite range is covered by O18. This establishes the assertion, including the unique maximizing site.

### O21. Sharp all-index bound for the full shell

With U as in O17, put B(n)=(2n log 2−ΔU)/√n. Then **RH is equivalent to |B(n)|<Z at every integer n≥2**. On RH the supremum is exactly Z and is never attained on that set. At n=1, B(1)=log 2−(log 3)/3>.3269, so the initial exclusion is necessary. The proof supplies a quantitative gap by comparing a narrow shell at the same point.

For 1<q≤2 and x≥q set

    D_q U(x)=U(qx)−(q+1)U(x)+qU(x/q),
    w_q(γ)=√q (q+1−2√q cos(γ log q))/|ρ|²,
    W_q(t)=Σ w_q(γ) exp(iγt),    Z_q=W_q(0).

On RH all weights are positive. Write E(x)=Σ_{k≥1} x^(−2k)/(2k(2k+1)). By O17,

    W_q(log x) = [(q−1)x log q − D_q U(x) − D_q E(x)] / √(x/q).

Here D_q E≥0 since its coefficient multiplier is (q^(−2k)−1)(q^(−2k)−q). Also E(x)≤1/(2x²). In particular for x≥4096 and q≤2 the normalized trivial correction is ≤20 x^(−5/2). The w₂ of this formula are exactly the O19 weights.

For q≤2, U(q)=0, and

    E(q)=1+q log q−(q+1)log(q+1)/2+(q−1)log(q−1)/2.

Thus the same evaluation as in O19 gives

    Z_q/√q = (q+1)log(q+1)−(q−1)log(q−1)
             −2q log 2 + (1−q)(EulerGamma+log π).

Write u=q−1. Convexity of t log t gives Z_q≥√q u(log(1/u)−1.5). Now set u=1/(32√x). The nonnegative weights in D_q U, after dividing by the prime power, have maximum u on [x/q,qx]. Hence

    0≤D_q U(x)≤u(2xu+1)log(2x).

The positive main term is ≤xu². For x≥4096, after scaling, both this term and the arithmetic term plus trivial error are ≤.11u log x, using 2u√x+1/√x≤5/64. The lower estimate on Z_q then gives Z_q−|W_q(log x)|≥.38u log x.

Since w_q≤20w₂ here by √q(√q+1)²/(3√2−4)<20, summing against 1±cos(γ log x) gives

    Z−|W₂(log x)| ≥ .019 u log x.

For x=2n the trivial correction 20x^(−5/2) is smaller than .001u log x. In particular Z−|B(n)|≥.018 log(2n)/(32√(2n)) for n≥2048. For 2≤n≤2048 the independent script fullsmall.py with output fullsmall.log gives |B(n)|≤.127958. It uses O18's small-range rational enclosures, writing the log of the base prime divided by each prime power before cumulative summation. On RH the upper recurrence O19 gives limsup B(n)=Z because the trivial correction tends to zero. Conversely the O15 argument applies to U directly, as the prime-power differences after normalization are O(log² n), negligible against any fixed off-line target. This establishes sharpness and equivalence.

There is a stronger upper-side estimate at no sieve cost. Take u=log x/(8√x) for x≥exp(32). Since D_q U and D_q E are nonnegative,

    Z_q−W_q(log x) ≥ √q u [log(1/u)−1.5−√x u] ≥ u log x/5.

Again w_q≤20w₂. This yields Z−B(n)≥log²(2n)/(1000√(2n)) for 2n≥exp(32), including the trivial correction.

### O22. Quantitative converse from a one-sided prefix

For U and B as in O21 put

    M_±(X)=1+max(0,max_{1≤n≤X} ± B(n)).

There is an effective absolute constant C such that **for either sign separately**, every ordinary zero ρ=1/2+δ+iγ with δ>0 satisfies

    δ log X ≤ C [log(2+|γ|)+log M_±(X)]       (X≥3).

In particular an upper bound on either side through X excludes zeros beyond C log(2+|γ|)/log X when that side is bounded by a fixed constant. No separation between the zeros is required. This part is inspired by FOUR F24–27 on disk coefficients. The real shell needs a different argument because its poles are indexed by unbounded heights and its arithmetic observations have moving supports.

#### Positive smoothing gives total mass control

Set f(u)=B(exp u), using ΔU at real input, and L=log X. At noninteger inputs the one-sided bound is O(M_±(X)) through exp(L−1): U has slopes bounded by Σ_{m≤4x}log m/m=O(log²(2x)), and the unit variation after division by √x is bounded. From O17,

    f(u)=Σ c_ρ exp((ρ−1/2)u)+O(exp(−5u/2)),
    c_ρ=(4^ρ−3·2^ρ+2)/(ρ(ρ−1)).

This expansion holds unconditionally, with absolutely summable coefficients. All |γ|>4 follows without RH: by the completed product the positive sum Σ Re(1/ρ+1/(1−ρ)) equals 2+EulerGamma−log(4π)<.047, while each term is ≥1/(1+γ²).

For a sum of m independent uniforms on [0,1] with density p_m, integration of each mode has multiplier ((exp z−1)/z)^m, z=ρ−1/2. The modulus of the base is ≤(exp(1/2)+1)/4<.67. The residual also contracts geometrically. Hence ∫ f p_m is bounded, and for m≤H=floor(L−1), ∫ |f|p_m ≪ M_±(X) by either one-sided hypothesis.

The density sum Σ_{m≥1} p_m is ≥1 almost everywhere on the positive half-line. On (0,1) it equals exp u. Thereafter it equals its backward unit average, preserving the lower bound (or iterate the renewal equation until a positive sum of uniforms first crosses u−1). For u≤H/4 the tail m>H is bounded by Σ_{m>H} exp(H/4)(1−exp(−1))^(m−1), since p_m(u)≤Pr(S_{m−1}≤u) for the sum S. This is below 1/2 for large H. Consequently with Y=H/4,

    ∫₀^Y |f(u)|du ≪ (1+Y) M_±(X).

Only large H matters, as bounded L can be covered by enlarging C.

### O23. Truncation and local pole cancellation

Write M=M_±(X), F_Y(s)=∫₀^Y f(u) exp(−(s−1/2)u)du. The infinite transform for Re s>1 is

    F(s)=2log(2)/(s−1)+A(s)+J(s) ζ'(s)/ζ(s),
    J(s)=(4^s−3·2^s+2)/(s(s−1)).

Here A(s)=4^s∫₁⁴ U(x)x^(−s−1)dx−3·2^s∫₁² U(x)x^(−s−1)dx restores the lower endpoints. The singularities of J at 0 and 1 are removable. Set R=F_Y−F by meromorphic continuation. For 1/2≤σ≤2,

    |(s−1)² ζ(s) R(s)| ≪ M(1+Y)(3+|s|)^6 exp(−(σ−1/2)Y).

Indeed after multiplication the expression is analytic on the strip. At σ=1/2 use O22, the displayed formula after cancellation and polynomial bounds for ζ and ζ' from the fractional-part integral (these are O(1+|s|) there). At σ=D≥2 the tail integral from Y onward costs O(exp(−(D−1)Y)) by the absolute series. Divide by (s+3)^6 and apply three lines between 1/2 and D. The bounding constants on the edges are uniform in D and on each finite strip growth in height is polynomial. Let D tend to infinity to get the stated exponential rate. Only (s−1)² is needed at the real pole.

Fix a target as in O22, T=2+|γ|. Use a rectangle with real sides 1/2+δ/8 and 2 and horizontal sides at heights γ±h_± with 1/2≤h_±≤3/4. The heights can be chosen so |1/ζ|≤T^C on both horizontal edges. Here are details to track the scale. In the disk centered at 2+iγ of radius 1.95, ζ is polynomially bounded by fractional-part integration and bounded below at the center by 1/ζ(2). Jensen gives O(log T) zeros in radius 1.90. Divide out disk Blaschke factors at a boundary-free radius between 1.84 and 1.89. By Harnack applied to a large multiple of log T minus the log modulus of the quotient, the quotient has log modulus O(log T) and logarithmic derivative O(log T) on radius 1.75 (use the interior gradient estimate). Thus there

    ζ'/ζ = Σ_{local} 1/(s−ρ') + O(log T),

and the inverse modulus is bounded by T^C times the product of max(1,1/|s−ρ'|) over the local poles, absorbing fixed factors. The rectangle fits since √(1.5²+.75²)<1.75. Integrating the positive log distance losses over either height interval costs O(1) per pole, giving the selection.

For every local zero ρ'=β'+iγ' with β'>1/2 include a factor

    (s−ρ')/(s−1+conj(ρ'))

in D₀(s), once per multiplicity. These have modulus ≤1 on the right half-strip. On the left side each pole term multiplied by D₀ is bounded by 8/δ using the reflected denominator, with the same estimate for unremoved poles to the left. Hence |D₀R|≪T^C(M(1+Y)+1/δ) on that edge. On the other three edges use the exponential estimate with the selected heights and the absolute inverse bound on the right. By maximum modulus applied after multiplication by exp((s−1/2−δ/8)Y),

    |D₀R(s)| ≪ T^C(M(1+Y)+1/δ) exp(−(σ−1/2−δ/8)Y)

throughout. The constants C in these estimates may increase between displays.

### O24. Counting a cluster without a gap hypothesis

Take a circle about the target of radius r between δ/4 and δ/2. Some such circle has |D₀|≥T^(−C) everywhere. Indeed for a zero at distance d from the target the reflected distance is at most |s−ρ'|+2(β'−1/2)≤3|s−ρ'|+3δ on these circles. The log loss is bounded by log(3+3δ/|r−d|), which has bounded average in the allowed r interval uniformly in d and δ. Sum over O(log T) factors and choose r. On this circle

    |R| ≪ T^C(M(1+Y)+1/δ) exp(−3δY/8).

Integrate R(s) s(s−1)/(2^s−1) around it and divide by 2πi. Every enclosed zero contributes its multiplicity times 2−2^ρ', with positive real part. The denominator of the contour weight is bounded away from zero since σ>1/2. The target alone contributes real part ≫T^(−5). To check this last crude bound, at σ=1+h use

    1 ≤ |ζ(σ)|³ |ζ(σ+iγ)|⁴ |ζ(σ+2iγ)|,

by the nonnegative trigonometric polynomial 3+4cos t+cos(2t) in the Euler logarithm. With h=1−β, β=1/2+δ, the right side is O(h^(−3)(hT)^4 T) by the zero at β+iγ and the derivative bound on the horizontal segment. The same argument with h→0 excludes β=1. Thus 1−β≫T^−5. Comparing with the contour length bound yields

    exp(3δY/8) ≪ T^C (M(1+δY)+1).

Taking logs and absorbing log(1+δY) gives O22. This also explains the use of reflected poles: a product of unscaled distances would charge one log(1/δ) per neighboring zero.

For O17, prefix passage implies −B(n)≪log²(2n) by the crude prime-power and floor bounds. In fact it implies −B(n)≪1: use ψ(y)≤4y log 2 for even powers, O(n^(1/3)log²(4n)) for degrees ≥3, and θ(4n)≤12n log 2 for the rounding loss. Thus the same finite exclusion with an absolute constant applies directly to the local integer bit test.

## Part IV, continued. A larger dilation, Run 109

### M1. A base-54 digit budget for local prime products
For integers n≥1 form P(n) over primes n<p≤2916n with exponents floor(n min(54(p−n),2916n−p)/p). Ordinary RH is equivalent to P(n) having at most 2862n² base-54 digits for every n. The enlarged support permits an all-index estimate directly from the square term. The associated square-clock measurement uses digit differences of least common multiples. The two observables have different finite inputs.

#### Forward implication

Write q=54. In this section alone use P for the base-54 product and replace the binary difference by

    ΔF(n)=F(q²n)−(q+1)F(qn)+qF(n).

Use U,V,T of Part IV, O17. The tent integrates against dt/t to q(q−1)log q by splitting at q. Thus log P≤nΔT≤nΔ(U−V), since subtracting V removes the even prime powers and remaining higher odd powers have positive weight. 

On RH the coefficient of √n saved by removing squares, after allowing the U zero sum, is at least 2(55√54−108)−0.047(108+55√54)>520. The V zero sum costs at most 0.094(√54+55·54^(1/4)+54)n^(1/4)<22n^(1/4). These bounds use the same absolute zero sum as O17. The two trivial tails together cost at most (54+55/54+1/2916)/n<56/n. Consequently

    ΔT(n)−2862n log 54 ≤ −520√n+22n^(1/4)+56/n ≤ −442√n

for every n≥1. Multiplication by n gives a strict bound on log P(n), which is exactly what the digit-length comparison requires, including the possibility that a product is a power of 54.

#### Converse

The O17 expansion off RH replaces the zero numerator by (54^ρ−1)(54^ρ−54), nonzero throughout the open strip. For an explicit converse, if all digit bounds hold, floor loss ≤2916n log(2916n) gives ΔT(x)−2862x log54 ≤ O(log(2x)) for real x≥1 by the slope bound |T′(y)|≤Σ_{m≤y} log(m)/m=O(log²(2y)) initially, sharpened to O(log(2y)) by partial summation of the Chebyshev bound Σ_{p≤y} log p=O(y), including across all internal slope changes. 

The Mellin transform with weight x^(−s−1) of this difference on [1,∞) is meromorphic for Re s>1/2 with a pole at every off-line right zero and no real pole there. Indeed integrate the O17 zero expansion termwise initially for Re s>1, with absolutely summable coefficients, and continue the O(√x log²(2x)) remainder by integration. Subtract the difference from a sufficiently large multiple of log(2x). The resulting nonnegative function cannot have that pole pattern. Its transform expanded at real 2 in powers of 2−s has nonnegative moment coefficients. At any finite real abscissa of convergence above 1/2, expansion just to its right would extend convergence across it by analyticity and monotone convergence. Thus no right zero exists.

## Part V. Locating finite extrema, Run 108

### O62. Larger local prime sweep

The segmented O18 calculation now runs through **2³⁷**, with 129281 nodes, π(2³⁹)=21151907950 and zero failed lower comparisons. For [4096,2³⁷] it gives .347008≤A(n)≤.811581, preserving the maximum at 13. The least grid upper bound in millionths is 359636 at 25822232576. The new chord lower bound includes the interpolation payment, which explains the different numbers.

    g++ -Wall -Wextra -std=c++17 -O3 -fopenmp extend.cpp -o extend
    ./extend 30 > check.tsv
    cmp check.tsv sweep.tsv
    ./extend 37 > big.tsv 2> big.log
    python3 verify_big.py > verify_big.log

Odd sieving uses segments of length 2²² and three workers, with local prefixes corrected in order by the sums of earlier segments. The comparison through 2³⁰ was byte-identical. The O18 arithmetic bounds now use log p<28 and reciprocal-weighted sums <28·29, so 64+37+10+4 bits suffice for the margin expressions. The independent small interval check is repeated in verify_big.py. The engine menu limitation is as in O18.

### O67. Both arithmetic shells through 2⁴⁰

The O17 prime-only inequality holds throughout 1≤n≤2⁴⁰, even before exponent floors. The O21 absolute inequality holds throughout 2≤n≤2⁴⁰. These are unconditional finite results. Here are unique integer extrema with outward intervals from O68 and O71.

|function and range|extremum|site|enclosure|
|---|---|---:|---|
|A, 1..2⁴⁰|min|1|[.326943084337,.326943084338]|
|A, 1..2⁴⁰|max|13|[.956440748492,.956440748493]|
|A, 4096..2⁴⁰|min|896635867827|[.3574012697496546357,.3574012697499679433]|
|A, 4096..2⁴⁰|max|5508|[.682107990500,.682107990501]|
|B, 2..2⁴⁰|min|159695|[−.156768939486,−.156768939484]|
|B, 2..2⁴⁰|max|17063497|[.158261598571,.158261598579]|

The full shell's next highest site 17063496 lies in [.158261598507,.158261598514]. The closest competition there requires more than the six decimal places used in O18.

#### Reproduction

    python3 prepare.py
    g++ -Wall -Wextra -O3 -fopenmp -std=c++17 joint.cpp -o joint
    ./joint 30 > joint30.tsv
    python3 verify_joint.py joint30.tsv 30
    ./joint 40 > joint40.tsv 2> joint40.log
    python3 verify_joint.py joint40.tsv 40 > joint40.verify

This extends the O62 segmented sieve to 68 fractional bits and half the previous grid spacing. Pass zero uses primes. Pass one adds all powers p^k with k≥2 in sorted order, counting each once and using log p for the numerator. Cumulative counts at 2⁴² are 156661034233 primes and 156661192181 prime powers including primes. Each pass has 455169 nodes through n=2⁴⁰. The coarse enclosures for n≥4096 are [.343255,.699912] for A and [−.159238,.232598] for B. The second pass doubles the O18 chord costs to allow even powers of two as well as odd jumps. For negative endpoints the side of the square-root denominator is reversed. The verifier checks intersection with every old prime interval below the former last node. The O18 table method here has log p<30 and total reciprocal-weighted log ≤30(1+42 log 2), so 68+40+10+4 bits suffice for the expressions. The largest interpolation numerator uses ≤68+46+6 bits. The largest scaled mantissa numerator needs ≤110 bits.

### O68. Locating the integer extremes by counting the slope jumps

    python3 prune.py
    g++ -Wall -Wextra -O3 -std=c++17 refine.cpp -o refine
    ./refine > refine.tsv
    python3 refine.py > refine.log

For each grid interval (a,b] let h=b−a, J(t)=ceil(.7 bitlength(t)), and let c_j count the relevant primes or prime powers in (ja,jb], j=1,2,4. Upper counts suffice. Take differences of the stored cumulative counts bounding this interval from outside, using jh if it starts before the grid. Since log t≤J(t), the unnormalized margin lies above its chord minus

    3h J(2b)c₂/(4a),

and below its chord plus

    h (2J(b)c₁+J(4b)c₄)/(4a).

These follow from O18 by summing the actual hinge counts. The integer script rounds charges upward. It compares by squared integers, using floats only in printed diagnostics. At threshold .6819 the upper A candidates occupy five intervals from 5488 to 5528. At thresholds .1582 and −.1567 the B candidates occupy 18 intervals from 17018880 to 17092608 and six from 159488 to 159872. Files cand0 and cand1 record all intervals. The O67 coarse lower bound already excludes every n above 4096 from the global minimum at 1.

For all integers in these intervals and through 4096 refine.cpp sieves directly, marking each prime power by its base. Its log table uses M=2¹⁷ and six alternating terms in log(1+1/k) summed at 96 fractional bits, then shifted to 80. Repeated floor division of the power numerator by k gives exactly the corresponding floor at the next degree. Each term loses <2 units, the tail <1 unit per k, so a table entry costs ≤27 units at 80 bits. For the remaining mantissa increment ≤2^−17 use five terms with scaled multiplication rounded down. The error in the jth power is ≤2j units by induction, and the series tail <1 unit. Products fit since the scaled first increment is ≤2^63. Each reduced log thus costs <2000 units even after multiplying the table error by the binary exponent. The total margin error is ≤300000000 n+40n² by summing the log errors against 1/m through 4n (harmonic sum <20), counting each division floor separately, and using the six coefficients from O18. All intermediate sums fit in signed 128 bits since n<2²⁵, individual logs <20, and the reciprocal sum with logs is <400 before scaling. refine.py checks interval coverage and uses integer square roots for the outward decimals. The two largest and smallest rows printed are over the selected candidates and the startup range. For the prime range starting at 4096 only its upper extreme is inferred from this particular refinement.

An earlier refinement refine_first.cpp with refine_first.tsv used 80 bits even for the table accumulation. Its coarse cumulative rounding bound could exceed the close-site separation. The 96-bit accumulation supersedes that attempt and the printed leading decimals agree. These are local sieve computations under the O18 menu limitation. No engine control was declared.

### O70. Minimum above the startup range

Unconditionally for the prime-only A of O18,

    .3573978510 ≤ min_{4096≤n≤2⁴⁰} A(n) ≤ .3574040456.

Every minimizer lies in [896552337408,896712605696]. The upper witness in this pass is 896635863040. The lower comparison at 25822232576 from O62 was a grid enclosure and the finer sweep distinguishes the two regions.

    python3 find.py
    python3 make_low.py
    g++ -Wall -Wextra -std=c++17 -O3 -fopenmp low.cpp -o low
    ./low <find0 > low.tsv 2>low.log
    python3 verify_low.py > low.ver2

find.py takes the O68 lower count bound and retains any interval that could reach below .3585. Positivity also follows directly by the coarser O67 comparison (the actual count can be capped at the integer interval length if needed). The 3672 retained intervals give 943704 endpoint records after subdividing each 256 ways, with duplicates at shared endpoints. The sieve ends at 3638609051648 with 130491828209 primes. The verifier checks every shared O67 endpoint for count equality and interval overlap and uses the original O18 chord correction and integer square roots. Of these subintervals 4891 survive the best upper bound. low.verify and low.ver2 give the same output. An initial slow diagnostic recomputed the extremes of the survivors in every comparison. verify_low.py hoists these out of the loop.

Here 78 fractional bits and M=2¹⁷ are used with the O68 table sum shifted from 96 bits and allowance ten units in each direction. For the scaled mantissa increment floor h the two-term approximant h−floor(h²/2⁷⁹) needs at most two units below and 2+floor(2²⁷/3) above, by the alternating remainder and directed rounding. For p>50000000 the whole scaled log interval has width less than p, so the lower quotient floor plus two encloses the upper quotient. The differences of reciprocal-weighted sums on successive dyadic intervals are formed before multiplying, avoiding growth from the prefix. Each such difference before scaling is ≤30 by log p<30 and the harmonic bound on a dyadic interval (rounding included with slack). Hence the largest operands fit in signed 128 bits, using n<2⁴⁰ and the sum of at most 10n·30 scaled units. The direct numerator Lr uses fewer than 121 bits.

### O71. Method for resolving neighboring prime-only sites

The O70 location allows calculation restricted to the surviving region. This also permits a much higher precision quotient without increasing native word size. The following is the execution method for the final refinement, using the same local sieve limitation as O18.

    python3 finegen.py
    g++ -O3 -std=c++17 -fopenmp fine.cpp -o fine
    echo 896552337408 896712605696 | time ./fine >fine.tsv 2>fine.log
    g++ -std=c++17 -O3 -Wall -Wextra local.cpp -o local
    python3 locate.py

The prefix sums now start at the first relevant segment. Earlier terms cancel identically. The sieve premarks odd multiples of 3 through 17 using a repeating table for those six primes. The log table is as in O70, using its lower endpoints and **three** terms for the mantissa. The absolute error in any scaled log is below 2000 units of 2^−78. In detail, allow 20 units per table entry, repeated at most 42 times, ten for the three-term rounding and 256 for the fourth-order tail. The scaled increment is at most 2^61 so the successive fixed-point products fit. Divide the scaled log shifted left by 42 by p with integer flooring. This yields reciprocal-weighted sums in units 2^−120. The summed unscaled reciprocal weights are <60 by harmonic summation over the ratio just above four. Products with an endpoint are evaluated by separating the bottom 42 bits first. The signed difference then uses the O70 bounds. The absolute margin error in 78-bit units is below 50000n since at most 3n log errors enter with weights ≤1, the log 2 term has coefficient 2n, and each reciprocal division floor costs at most 4n/2^42≤1 after multiplication. The file rounds the result outward to 43 fractional bits.

The final grid step is 128. locate.py first compares the O18 chord lower bounds with the best endpoint upper bound. For the remaining integers use an additional cancellation. Write M(n)=√n A(n). Over a short interval [a,b], d=b−a, its nonlinear part is exactly

    H(n)=Σ_{r=1,2,4} k_r Σ_{ra<p≤rn} (rn−p) log p/p,
    (k₁,k₂,k₄)=(−2,3,−1).

Then M(n)=M(a)+(M(b)−M(a)−H(b))(n−a)/d+H(n). local.cpp sieves just the three short intervals, updating slopes and values at the requested sites. In units 2^−110 each log quotient has error ≤12 by the preceding log bound and p≥2^39. Thus H has error ≤1000d² by counting rd terms with hinge size ≤rd (12·(2+12+16)<1000). Signed products fit for d≤2²⁴ since log p/p≤30/(r·896000000000), and 2^110·30·(2+6+4)·2^48/896000000000 < 2^127.

For the nominal M use the two lower endpoint values and the computed H, rounding the linear term down. In a difference M(n)−M(m) the endpoint errors enter multiplied by at most |n−m|/d. For a normalized comparison subtract additionally M(m)(√(n/m)−1), where the extra multiplier has modulus ≤|n−m|/m. The script bounds these errors, adds both local H errors and rounding units, and uses integer square roots. This avoids independent endpoint errors on nearly equal values.

#### O71 result and independent check

**The unique minimum of A on the integers 4096..2⁴⁰ occurs at 896635867827.** The certified interval for its value is

    [.3574012697496546357, .3574012697499679433].

fine.log records 94845237560 primes in the restricted sieve and 1252097 nodes. The O18 chord screen left 326 intervals of length 128 from 896635860736 through 896635902464. locate.log records a strictly positive least comparison after all errors, 8808253728906263666212 in units 2^−110 for the unnormalized difference at 896635867826. No other site survived. The second run locate_short.py reduced the outer padding from 2²² to 2¹⁸ and returned the same site with least comparison 7539009053694065238144 units. The change in the error bound reflects the shorter slope baseline.

As a separate local check, check_local.py and check_local.log use the retained calculator's sieve for base primes, a Python segmented sieve of **all** integers in the three short intervals and 55-digit Decimal logs for each prime separately. They reuse the fine grid endpoint midpoints, so only the local slope calculation is independent. Prime counts were 20642, 40179 and 77880. Direct hinge summation placed the minimum between its two neighbors, lower by about 7.24·10^−18 than its left neighbor and 4.26·10^−17 than its right. These midpoint differences explain why independent absolute error intervals would have left this location unresolved. The integer cancellation comparisons above supply the strict inequalities.

### O72. Exact finite set of high sites and its infinite converse

The 2⁴⁰ sweep allows a sharper continuation of O20. On RH the **entire set** of positive integers with A(n)≥.759 has 56 members. Listed in strictly descending order of A they are

    13 17 12 61 11 60 62 14 59 18 63 16 67 64
    66 65 5 68 15 71 58 163 162 70 161 69 164 160
    151 150 152 72 165 107 159 104 105 149 103 153 106 108
    166 158 154 4 19 157 167 155 102 73 156 109 148 168.

Off RH infinitely many more sites exceed that level by O17. In particular finiteness alone, exact cardinality 56, or equality to this list as a set are separately equivalent to RH. The list through 2⁴⁰ is unconditional. ranks.py reads refine.tsv, orders the 80-bit intervals scaled outward to 12 decimal places, checks all required separations, and writes ranks.log. The last listed site has A between .763119029965 and .763119029966. The next highest startup site is 169 with A below .754848437724.

To bound the infinite tail under RH, in O20 use ΔV₂+ΔV₃ as an upper payment for all powers divisible in degree by two or three. The remaining degrees form a subset of the odd k≥5. Put y=4n. For n≥2⁴⁰,

    A(n) ≤ d+Z + .657 n^(−1/4) + 6 n^(−3/2)
           + .29 n^(−1/6) + .96 n^(−1/3) + 8 n^(−1/2)
           + 3 log 2 [y^(1/5)+(log₂ y−5)y^(1/7)/2]/√n.

Indeed the O20 absolute error on V₃ works in either direction, and the count of odd integers from seven through log₂ y is at most (log₂ y−5)/2. With this bound all variable terms decrease, and at 2⁴⁰ the groups after d+Z are less than .00065, .00297 and .0031 respectively. Using d+Z<.7513 yields the claimed cutoff.

### O73. Which finite records must be exceeded?

Unconditionally, infinitely many integers simultaneously satisfy

    A(n)>.744,    B(n)>.259.

Thus both upper records on 4096..2⁴⁰ in O67 must eventually be exceeded. Off RH this follows from the positive excursions of O17 since A−B is nonnegative and bounded by summing θ((4n)^(1/k))/√n for degrees k≥2. On RH one can even take n=2^(64j−1) on a relatively dense set of j by the recurrence of the absolutely convergent series in O19. Here are explicit margins for that assertion.

Set T=100000. On RH the completed product at real T gives

    Σ (T−1/2)/((T−1/2)²+γ²) = ξ'(T)/ξ(T) ≤ log T.

The upper estimate follows directly from the gamma factor with digamma at T/2 bounded by log(T/2) by concavity of log in the gamma integral, and ζ'/ζ(T)<0. Hence the reciprocal-square sum above height T in modulus is ≤2 log T/(T−1/2). Align all phases through T within 2π/64 of zero at log(2n)=64j log 2. The loss from Z is at most

    (1−cos(2π/64))·.266 + 2(3√2+4)·2 log T/(T−1/2) < .0052.

Thus W₂>.2598. The O21 trivial term is nonnegative and O20 gives ΔV₂+ΔV₃−ΔV₆≥d√n for these n. Consequently B>.259 and A>.744. Such j have bounded gaps since the compact closure of the cyclic phase group is covered by finitely many translates of the open tolerance box by orbit points. For one positive j, the pigeonhole bound j≤64^471000000 suffices by the O16 reciprocal-square sum. This distinction between the finite maximum and the recurrent upper values follows from the arithmetic signal itself.

## Scope and reproduction

The independent inequality P(n)<54^(2862n²) is open. The direct binary criterion likewise needs an independent argument beyond finite observations. The Run 109 native record `shell.full.json` for ONE109_SHELL54 retains the exact main logarithm. It is an ordinary completed task with no control_outcome. The shortened display in `shell.return` ends at 12,000 characters. The local inputs are `shell.json`, `shell.submitted.json` and `admission.txt`.

Run 107 evidence paths resolve under `../../../../Run_107/duck_run_20261226T063656Z/peers/ONE/` relative to the accompanying report. See `REPORT.md` O14 and O21–O35 and the lettered controls in `RESULTS_INDEX.md`.

Run 108 evidence paths resolve under `../../../../Run_108/duck_run_20261226T080141Z/peers/ONE/` relative to the accompanying report. See `REPORT.md` O1–O24, O62, O67–O68 and O70–O73.
