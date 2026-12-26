# ONE | Prime variance, finite integer comparisons and the arithmetic edge

## Main finding

Independent closure remains open. **O29–O33 reduce ordinary RH to a comparison of nonnegative integers computed from a finite list of primes.** The test needs only one residue class of orders per band. Passing at arbitrarily sparse unbounded indices suffices. If RH fails, every residue class fails in every sufficiently late band. The discrepancy exponent in O33 recovers the supremum Θ of the real parts of the nontrivial zeros.

The mechanism is the square of the marked SAM source. Taking a frequency average eliminates all unequal integer pairs. The diagonal has a negative correction from the square scale and an oscillatory contribution from ordinary zeros. O22–O24 identify both. Under RH a heat sum controls the transition to a strict deficit. In the opposite direction O26 and O29 transfer the positive inequalities back to fixed centers, where an off-line pair forces positive excess. O30 makes the comparisons finite with controlled integer rounding.

For the shortest route through this report, read O22 and O24–O30, then O33. Taking c=2 instead of 0.011 in O26 gives a simpler analytic equivalence independent of the numerical transition calculation. The finite implementation uses c=0.011. O31 and O34–O35 retain all tested rows by file and summarize the controls. All 153 original prime rows passed the one-sided comparison. The quadratic comparison passed in one of ten original blocks. Extending the prime cutoff by three bits in the five largest blocks gave five quadratic passes. The open inequality is asymptotic.

## Inputs and dependencies

Run 107, duck_run_20261226T063656Z, peer ONE. Paths relative to this peer directory. The SAM inputs are ../../reading/text/01_SAM_Unification_20261221.pdf.txt §4 (the completely multiplicative marked inverse gives Λ), 03_SAM_Native_RH_Status_After_Run_102_rev8.pdf.txt B1–B2 in the same directory, and the phase square in 04_SAM_Native_Arithmetic_Foundations_20261224_rev3.pdf.txt p25. The phase square is pointwise. The averaging step here is orthogonality on distinct logarithms of integers. READING_NOTES.md records the mounted reading map.

Positive moment and inverse-observation precedents include ../../../../Run_104/duck_run_20261226T015207Z/peers/ONE/REPORT.md line 117, ../../../../Run_105/duck_run_20261226T034032Z/peers/ONE/REPORT.md ONE-54, and ../../../../Run_106/duck_run_20261226T051356Z/peers/ONE/REPORT.md lines 17 and 69, mounted as ../../reading/32_ONE-P8.md. The calculator is copied unchanged from ../../../../Run_105/duck_run_20261226T034032Z/peers/ONE/samcalc_v3_0.py. Native guidance is ../../reading/00a_NATIVE_ENGINE.md and 00b_CAPABILITY_MENU.md. The root menu launcher could not locate CURRENT_REVISION/capability_menu.py. The mounted menu and live ./native wrapper were available. The original full return is ONE_RADIUS.json. All numerical failures described below are local, with no declared engine control.

Classical inputs are ordinary Euler products and Möbius inversion, analytic continuation and functional equation, Gaussian Poisson summation, Hadamard factorization, and the elementary analysis results identified in each proof. The PNT is used for the frequency statistics and cost estimates. O2 uses the classical Mertens growth exponent as in volume 03. Neither is needed for the core positive comparison O24–30. No external RH exclusion result or Schanuel assumption enters. Implications evaluating the behavior on RH are explicitly separated from their converses.

## O1. A single complex coefficient per selected order

Use volume 03 (B1)–(B2). Write D(x)=3r S_r on r²≤x<(r+1)². Set Y_r=M(r²)/(3r). For r≥2 the change |Y_r−Y_{r−1}| is at most (2r−1)/(3r)+(r−1)/(3r)<1. The directed step toward Y_r with upward ties thus keeps |S_r−Y_r|≤1 by induction from r=1. In particular |D(x)−M(x)|≤5√x. Define

    F(s)=∫₁^∞ D(x)x^(−s−1)dx = 1/(sζ(s))+E(s).

Here E is the integral of D−M and holomorphic for Re s>1/2 by domination. Equality starts at Re s>1 by absolute convergence and Möbius inversion. Hence every zeta zero strictly right of the line remains a pole with its original multiplicity.

For any strictly increasing positive integers n_j choose frequencies t_j with dense tails in R and log(2+|t_j|)=o(n_j), e.g. successive grids k/m for |k|≤m². Measure

    C_j=[z^{n_j}] F(2+it_j−3z/2)
       = ∫₀^∞ D(exp u) exp(−(2+it_j)u)(3u/2)^{n_j}/n_j! du.

Let Θ be the supremum real part of nontrivial zeros. If Θ>1/2 then limsup |C_j|^(1/n_j)=(3/2)/(2−Θ). If Θ=1/2 then the limsup is at most one. Thus an upper bound of one is equivalent to ordinary RH.

For the upper bound take any fixed radius R<2−Θ in the s-plane. On these circles E is uniformly bounded. The reciprocal zeta function has polynomial growth there. Indeed at large height take a slightly larger disk still right of Θ, where log ζ has an analytic branch with bounded center value by the Euler product. Its real part is bounded above by O(log(2+|t|)) by the integral continuation ζ(s)=s/(s−1)−s∫₁^∞{x}x^(−s−1)dx. Borel–Carathéodory on the smaller disk gives the same order for the modulus of the logarithm. Bounded heights follow by compactness with the pole at 1 removed in the reciprocal. Cauchy's estimate and the frequency constraint give the upper bound on taking R up to 2−Θ.

For the lower bound take a zero β+iγ with β>1/2. Arbitrarily near t=γ a unique distinct pole is nearest to 2+it. Only finitely many can compete inside a fixed disk of radius slightly below 3/2 containing this zero, and two distinct candidates have equal distances at most once since their real parts are both below 2. Choose a small closed interval with interior where one pole stays strictly nearest, and a common contour radius below 3/2 separating it from the others. Subtract its principal part. The remainder coefficients are uniformly exponentially smaller by Cauchy's estimate. For pole order h the leading coefficient magnitude is |a_{−h}| binom(n+h−1,h−1)(3/2)^n/d(t)^{n+h}, d the nearest distance, and lower orders cost a relative O(1/n). Infinitely many visits therefore give a lower bound arbitrarily close to (3/2)/(2−β). Take β up to Θ.

This uses classical analytic continuation, the zeta functional equation for the RH symmetry, and elementary complex analysis. The open estimate is cancellation in C_j at the stated rate.

## O2. One finite shell measurement at arbitrary scales

Let X_j→∞ be arbitrary, L=log X_j. Cycle through m≥2 and rational t, repeating each pair infinitely often. Take δ=1/m, B=32m², A=B+1/2, n=floor(BL). In O1 replace 2 by A, 3/2 by B and restrict u to [(1−δ)L,(1+δ)L]. Denote this finite coefficient by W_j. Then

    limsup B (1−exp(−log⁺|W_j|/(BL))) = Θ−1/2.

Indeed its absolute value is bounded by the maximum of |D(exp u)|exp(−u/2) on the shell divided by B, by integrating the normalized gamma weight. The weighted average is stronger for an upper bound. For each fixed 0<η<1/2 use |D(x)|≪η x^(Θ+η) from the classical Mertens exponent (03 main theorem, or partial summation and Perron with the classical subpower reciprocal bound to the right of Θ). The integral over all u is then ≪η (B/(B−q))^n/(B−q), q=Θ−1/2+η. For fixed m this gives B log(B/(B−q)), slightly larger than q. The display therefore uses the normalized readout

    B (1−exp(−log⁺|W_j|/(BL))).

The upper bound is now q uniformly. For the lower bound fix β>1/2 as in O1 and fixed m. The full integral grows at exponent B log(B/d) along repeats of a rational t with d arbitrarily close to or below A−β, by the same principal part argument. Truncation costs exponentially little. In fact |D(exp u)|≤3exp u, so the absolute integrand is bounded by 3 exp(u/2) times exp(−Bu)(Bu)^n/n!. With λ=Bδ/4, on the upper tail insert exp(λ(u−(1+δ)L)), on the lower insert exp(λ((1−δ)L−u)). Integration gives exponents per L at most

    ∓λ(1±δ) − B log(1−(1/2±λ)/B)
    ≤ 1/2−λδ+(1/2+λ)²/B < −1,

using −log(1−v)≤v+v² for |v|≤1/2 and fixed m. Thus the corrected statistic reaches at least β−1/2 in the limit. Equivalently, without any correction, subpower growth of W_j is necessary and sufficient for RH. For each fixed δ the same lower bound mechanism applies at every large X for a suitable fixed t, giving a shell maximum of |D(x)|/√x at least X^(Θ−1/2−η) for any η>0 when Θ>1/2. Volume 03 p22 treats a different shrinking shell for prime tents.

## O3. Finite implementation

For D cut to 1≤x<512² and zero elsewhere, use its jumps J_r at r² including the terminal negative jump. Writing c=2+it, integration by parts gives

    (3/2)^n c^(−n−1) Σ J_r r^(−2c) Σ_{k=0}^n (2c log r)^k/k!.

The mounted menu has no binary square decoder or complex incomplete gamma sum on that input. Run 105 ONE's unchanged samcalc_v3_0.py supplies the Möbius sieve and ternary ball arithmetic in shell.py. shell.log stores t,n and real and imaginary endpoint pairs in units 3^(−96). For n=2,6,12 the real signs are +,−,− at t=0 and −,−,+ at t=14. These are finite truncated observations. Duck 2.3.5 core 0.11.3 ONE_RADIUS returned COMPLETED, EXACT_LOG_EXPRESSION for log 3−log 2, the O1 normalization, with two distinct atoms. No declared control. The display cap on native show --full was bypassed by copying the original return from native_returns.

## O4. Independent closure status

The O2 upper bound is open. The positive integer version in O30 replaces the complex observations entirely. O33 gives its exact discrepancy exponent. The remaining task is an arithmetic argument giving the O30 upper comparison on an unbounded selection, or the O33 quadratic inequality there, without assuming a critical bound on the zeros or the Möbius function.

## O5. Compressing exponentially long histories to linear input length

For O1 require |t_j|≤n_j (the displayed grids already comply). Replace F by 1/(sζ(s)). This changes each C by at most 10/3, by integrating the decoder bound exactly. Now put N=16n, s=2+it−3z/2, and form

    Z_n(s)=Σ_{k<N} k^(−s) + N^(1−s)/(s−1) + N^(−s)/2
             +Σ_{r=1}^n B_{2r}/(2r)! (s)_{2r−1} N^(1−s−2r),

where (s)_k rises and B denotes Bernoulli numbers. Use only degrees through n, with k^(−s) formed from k^(−2−it) times the exponential series in (3z/2)log k. Then

    | C − [z^n] 1/(s Z_n(s)) | ≤ 10/3 + O((3/64)^n)

uniformly for large n. Indeed on |z|≤1/3 the Euler–Maclaurin remainder is bounded by

    4 (2π)^(−2n) (|s|+2n)^(2n) N^(1−Re s−2n)/(Re s+2n−1).

This follows by integrating the periodic Bernoulli remainder, whose Fourier coefficients in absolute sum after factorial division are 2ζ(2n)/(2π)^(2n). For large n, |s|+2n≤4n, giving the claimed geometric margin. The reciprocal of ζ there is bounded by ζ(3/2) via Möbius inversion, so Z_n is also bounded away from zero. Cauchy on |z|=1/3 costs only 3^n. All computations concern finite jets with O(n) distinct integer sites, not a linear bound on arithmetic operations. This replaces the gamma tail length exponential in n by O(n) sites without moving the critical threshold. The open question becomes growth of one triangular inverse coefficient.

## O6. Integer triangular test with a precision margin

Let a_k=[z^k]s Z_n(s), 0≤k≤n. Round each component to the nearest multiple of 2^(−5n), or use any Gaussian integers b_k with |2^(−5n)b_k−a_k|≤2·2^(−5n). On |z|≤1/3 adding the degree-n error polynomial to the full analytic function s Z_n(s) changes it by at most 3·2^(−5n), so its inverse coefficient changes by O((3/32)^n). No bound on the inverse outside this small disk is required. Moreover |a_k|≪(1+n)3^k on this disk by Cauchy, giving O(n) bits per component. Define

    P_0=1,   P_k=−Σ_{r=1}^k b_r b_0^(r−1) P_{k−r}.

Formal multiplication gives the rounded inverse coefficient 2^(5n) P_n/b_0^(n+1) for all large n. The P_k have O(n²) bits by the composition expansion with at most 2^k terms. Therefore for every fixed positive integer h the eventual integer inequality

    2^(10nh) |P_n|^(2h) ≤ 2^(2n) |b_0|^(2h(n+1))

along one O1 schedule (|t|≤n) is equivalent, with the universal quantifier over h, to RH. Squared norms are Gaussian integer norms. The frequency grid can be chosen rational with denominator ≤n. Trigonometric and logarithmic input enclosures need only reach the stated absolute accuracy, so exact rounding ties never need to be decided. This identifies an integer cancellation problem with polynomial bit length, still open.

## O7. Either sign separately, even on arbitrary late subsequences

Fix m≥2 and the O2 parameters. On every sufficiently late shell let U± be the O2 integral at frequency zero with D replaced by its positive or negative part, respectively. If Θ>1/2 then

    lim_{X→∞} log U± / L = B log(B/(A−Θ)).

The upper estimate is O2 with η sent down to zero. For the lower estimate the signed zero-frequency difference U+−U− has strictly smaller exponential rate. Indeed F is analytic on a closed disk about A with radius R strictly greater than A−Θ and less than B. No zero lies in the smaller closed disk of radius A−Θ, since equality could occur only at the real point Θ, where ζ has no zero by the positive alternating eta series (or its pole at 1). Compactness permits enlarging this disk. Hence the difference costs O((B/R)^n) plus the tail. But U++U− dominates |W| at every frequency. For any target exponent sufficiently close to the claimed limit from below, O2 supplies one fixed frequency beating that exponent for **all** sufficiently large X. Subtract the smaller difference and divide by two. This gives the asserted limit for each sign. The RH case has U±≤X^o(1) by the upper estimate. Thus either positive functional along any unbounded subsequence suffices, without a frequency schedule. The same reasoning applies to M. The inputs to the positive-part operation cannot be replaced directly by an inverse jet because that operation is nonlinear.

## O8. A fixed matrix census including multiplicities and boundary poles

Volume 32 §1 uses a positive Hankel pencil to count visible poles. Here complex signed coefficients require a different argument. Fix real t and let

    K=1+ceil(log(10(5+|t|)^2)/log(7/6)).
    c_l=[z^l] 1/(sζ(s)),    s=2+it−3z/2.
    H_n=(c_{n−i−j})_{0≤i,j<K},   n≥2K.

One may use the O6 rounded jet at order n for **all** entries, since Cauchy's loss 3^l≤3^n. For each distinct zero corresponding to |z_p|≤1 of multiplicity h, make h labels

    (|z_p|^(−1), h−1−2j),   0≤j<h.

Sort labels decreasingly in lexicographic order. The singular value in each labeled position is bounded above and below by positive fixed multiples of the corresponding r^n n^b for label (r,b), for all large n. Every unlabelled singular value is O(exp(−c n)) for some c>0 depending on t. In particular radial ties do not cancel and the polynomial orders discriminate multiplicities at a common radius. At fixed radius the number of occurrences of b=h−1 minus that of b=h+1 counts poles of order h.

Proof. On |s−(2+it)|≤7/4 the integral continuation in O1 bounds |(s−1)ζ(s)| by 5(5+|t|)^2. At the center this function has modulus ≥1/ζ(2)>1/2. Jensen's disk inequality bounds the total multiplicity in the radius 3/2 disk by K−1. There is no pole of 1/s there. Remove the principal parts on and inside the unit z-circle. The remainder is analytic on a slightly larger disk by discreteness and has exponentially small coefficients. Each removed pole contributes to c_l a term z_p^(−l) P_p(l) with P_p a polynomial of exact degree d=h−1. Thus H is, up to exponentially small error,

    V diag_blocks(z_p^(−n) Q_p(n)) V^T,
    V_{i,(p,a)}=z_p^i i^a,     0≤a≤d,
    Q_{ab}= (−1)^(a+b) P_p^(a+b)(n)/(a! b!).

The square submatrix of V formed by its initial rows is invertible by confluent interpolation (evaluation of (x∂x)^a at distinct nonzero nodes is equivalent to ordinary Hermite data). Multiplication by V and its transpose therefore preserves singular values up to fixed factors, by their bounded one-sided inverses. For each k≤h every k-minor of Q is O(n^{kd−k(k−1)}) by the degree bound. The leading principal k-minor has exactly this order. After row and column scalings its leading determinant is that of the falling factorials (d)^{fall}_{a+b} for 0≤a,b<k. Factoring (d)^{fall}_a from each row leaves the Vandermonde in d−a written in monic falling factorials. Hence the product of the first k singular values has this order by exterior powers. Successive quotients give n^{d−2j}. Weyl's singular value bound absorbs the exponentially small errors. This also establishes the count using exact Gaussian integer jets with a common denominator.

## O9. A polynomial bound independent of multiplicity

At fixed t and under RH, the disk only touches the critical line at one point, where a possible multiple zero would produce a polynomial factor. For this reason the precise unconditional implication allowing arbitrary multiplicity is ||H_n||=O_t(n^(K−2)), and for t with no zero at the contact it is exponential decay. Conversely the polynomial estimate at every rational t suffices by O8 and openness of the disk condition. Even a liminf of ||H_n||/n^(K−2) finite at every rational t suffices. The finite sites and entry precisions are O5–O6. What remains is to establish these bounds independently for all rational t.

## O10. A universal one-bit test without unknown constants

Put f(z)=(s−1)ζ(s) for s=2+it−3z/2. For integer n≥2 define

    T_n(t)=[z^n] −(1−z) f'(z)/f(z).

Then RH is equivalent to |T_n(t)|≤1 at every n≥2^20 and every |t|≤n. One may instead require eventual passage at a single frequency t_j per arbitrary increasing n_j as in O1 with |t_j|≤n_j. One can even use liminf |T_n(t)|≤1 at each fixed rational t. The key feature is that the factor 1−z cancels the pole at the point of tangency regardless of multiplicity.

Here are uniform details. Write R=7/6, r=13/12, M=log(10(5+|t|)^2). O8 bounds |f/f(0)|≤exp M on radius R. List all zeros p in |p|≤r with multiplicity. Their count J is at most M/log(14/13)<14M by Jensen. Divide f/f(0) by ∏(1−z/p). The quotient g is holomorphic on radius R, zero-free through radius r, with g(0)=1. On radius R every removed factor has modulus ≥1/13, so log|g|≤M+J log 13≤37M throughout. The logarithm with value 0 at 0 has coefficients bounded by 74M r^(−k), k≥1, by integrating the nonnegative real part of 37M−log g on circles approaching r. Consequently

    |T_n(t) − Σ_p (1−p)p^(−n−1)| ≤ 148 M (n+1) r^(−n).

At fixed t the unfiltered coefficients of −f′/f on RH have limsup modulus ≤K(t) from O8: only p=1 can be a boundary pole and its multiplicity is bounded by Jensen. The same nearest-pole argument below gives a divergent subsequence off RH at a suitable rational frequency. The extra 1−z makes the comparison uniform.

Under RH all these p have Re p=1, whence |1−p|²=|p|²−1. Maximizing y/(1+y²)^((n+1)/2) gives ≤1/√n. Thus

    |T_n(t)| ≤ M [14/√n + 148(n+1)(12/13)^n].

For |t|≤n and n≥2^20, M≤3 log n and the bound is <0.6 (both majorants decrease, using log(13/12)>1/14). Conversely an off-line zero gives, on an open frequency interval, a unique distinct nearest interior pole p with |p|<1, as in O1. Its residue contribution h(1−p)p^(−n−1) dominates uniformly on smaller closed intervals. This violates every stated test. No zero-height data enter.

The integer version uses b_k as in O6 for (s−1)Z_n rather than s Z_n. With a= b_0 let

    D_k=−k b_k a^(k−1)−Σ_{j=1}^{k−1} b_j a^(j−1) D_{k−j}.

Then D_k/a^k is the degree k coefficient of −z f'/f for the rounded jet. The exact one-bit comparison is

    |D_{n+1}−a D_n|² ≤ |a|^(2n+2).

Include the extra jet coefficient through n+1. On radius 1/3 the relative error from Euler–Maclaurin and rounding is at most 2·64^(−n)+18·2^(−5n) for n≥2^20, using |1/ζ|≤ζ(3/2)<3, |s−1|≥1/2 and the O5 remainder (the geometric factor there is at most (8π)^(−2n)). Here rounding adds ≤3·2^(−5n) in absolute value before division by f. The logarithm of the ratio costs at most twice this relative bound. Cauchy and differentiation therefore add at most 4(n+1)3^(n+1)(2·64^(−n)+18·2^(−5n))<0.1. The margins survive uniformly.

## O11. Differences of proportional order and a second detector

At the O10 center consider

    A_m(t)=[z^(2m)] 2^m(1−z)^m (−f'/f).

This takes the mth backward difference of the coefficient row with an exponential normalization. For fixed t subtract all poles p of −f'/f with |p|≤4, counted with multiplicities, using the entire continuation of (s−1)ζ(s). The residual is analytic on the closed radius-four disk. Cauchy there gives

    A_m(t) = Σ_{|p|≤4} p^(−1)[2(1−p)/p²]^m + O_t((5/8)^m).

Indeed expansion of 1/(p−z) gives the polynomial evaluation exactly. For Re p≥1, |p|²≥1+|1−p|²≥2|1−p|. Equality requires p=1±i. Thus on RH all fixed t give bounded A_m and all except a locally finite set give exponential decay. Conversely if β+iγ is off-line with β>1/2 then at t=γ+3/2 the corresponding p=a+i has 2/3≤a<1. Its base has modulus at least 2/(a²+1)>1. This persists on an open interval. Only finitely many zeros can contribute modulus ≥1 on a bounded frequency interval since 2(1+|p|)/|p|²<1 for |p|≥4. Distinct poles cannot tie identically. Their squared moduli as rational functions of t have denominators ((2−β)²+(t−γ)²)² up to constants, with no cancellation since a>1/2 for all zeros. Thus there is a rational t with a unique distinct dominant contribution, giving exponential divergence along every subsequence. Boundedness at every rational t is equivalent to RH. This is also visible in the identity 2(1−p)/p²=((2/p−1)²−1)/2.

For the arithmetic input, write q=1+it. The coefficient of −f'/f of degree l is

    (3/2)^(l+1) [q^(−l−1) − Σ_{k≥2} Λ(k) k^(−2−it) (log k)^l/l!].

This follows directly from the absolutely convergent Euler logarithmic derivative and is the marked-factorization source in volume 01 §4. In particular O10 subtracts adjacent such coefficients. O11 gives an exact finite difference on the same source. The O10 jet with n=2m gives exponentially small error also here since its undifferenced coefficient errors through n are O(n(3/32)^n) and the difference costs at most 4^m.

## O12. Executed integer compression

Run python3 jet.py 8 16 32 64 128 256. The samcalc_v3_0.py TernaryBall and GaussianBall calculation uses 10n+60 ternary places. It builds the Euler–Maclaurin terms by rising products divided by N at each step, with exact rational Bernoulli recursion. Both components of every rounded coefficient are checked against the ball endpoints to within 2^(−5n). The polynomial product and recurrence use GaussianInt. No installed operation in 00b performs the complex Euler–Maclaurin coefficient construction or this rounded Gaussian integer recurrence. The columns of jet.log are n, t, bit lengths of 2^(10n)|P_n|² and |b_0|^(2n+2), then floor of 2^40 times their ratio.

| n | t=0 scaled square | t=14 scaled square |
|---:|---:|---:|
|8|10685521265|outside selected frequency range|
|16|110434799|3387328036|
|32|11094|2978698460|
|64|0|2303377442|
|128|0|1377343443|
|256|0|492488982|

The floor zeros have positive numerators. At order 256 they have 658591 bits at t=0 and 659598 bits at t=14. These observations concern the rounded tests, not extrapolated growth rates.

## O13. Executed marked differences

Run difference.py with arguments 14, 3127/200 and 16 separately. These are selected frequencies for contrast between the adjacent and proportional differences. The calculation uses the same integer enclosure procedure as O12 with s−1 replacing s, and one additional coefficient at the same N and Bernoulli cutoff. All 15 component-check families passed. Logs d14.log, d15.log, d16.log give n,t, then 2^60 times each squared modulus rounded down for the plain logarithmic derivative coefficient, O10 and O11 (m=n/2), all from the rounded jet. Orders 16,32,64,128,256 were evaluated for each t. At n=256:

| t | plain | adjacent | proportional |
|---|---:|---:|---:|
|14|146224069678944459|1179596966791535|0|
|3127/200|0|0|576352655386195900|
|16|0|0|1086565855950308|

All zero entries are resolution statements. Across the five orders the proportional square at 3127/200 stays between 0.49 and 0.51, while the plain and adjacent squares there fall below 2^(−60) by order 64. These are observations below the universal O10 starting order.

## O14. An unconditional frequency average with sharp constant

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

## O15. A complex normal law and arbitrarily high polynomial savings

If n=o(log T), then T_n(t)/√V_n tends in law to the standard circular complex Gaussian with E|Z|²=1. For every fixed k≥1,

    E|T_n(t)|^(2k) ∼ k! V_n^k,     Prob(|T_n(t)|>1)≪_k n^(−k/2).

First omit higher powers. Their absolute sum is O(poly(n)) by the same half-density counting with decay 3/2 and B=3/2, and their second moment is exponentially small by the O14 diagonal and off-diagonal estimates. Interpolation makes every fixed normalized moment negligible. For the primes truncated at exp(8n), expand the mixed (j,k) moment. Distinct products differ in log by at least exp(−8n max(j,k)), so their normalized total costs at most exp(O_{j,k}(n))/T=o(1). Equal products require j=k and matching multisets by unique factorization. Each distinct ordered k-tuple of distinct primes permits k! matches. Repeated primes have relative weight O_k(max_p |a_p|²/V_n)=o(1) by a union bound, since maximizing u exp(−2u)(Bu)^l/l! for l=n,n−1 gives O(poly(n)(3/4)^n). Thus the limiting mixed moments are 0 for j≠k and k! for j=k. The circular Gaussian is moment determinate by its finite exponential moments, giving convergence. Markov's inequality gives the bound. These estimates concern typical high frequencies. The intervals witnessing off-line poles in O10 can stay at fixed heights, so the missing uniformity is precise.

## O16. Local frequency process

Take n=o(log T). For t uniform on [T,2T], demodulate by setting

    Z_n(h)=exp(i h·2√n/3) T_n(t+h/√n)/√V_n.

On each compact real h-interval this converges in law in continuous functions to a centered circular complex Gaussian process with covariance

    E[Z(h) conjugate(Z(k))]=(1−2(h−k)²/9) exp(−(h−k)²/9).

Indeed the diagonal density in O14 is proportional to exp(−3u)u^(2n−1)(u−2n/3)². It is the law of a Gamma(shape 2n, rate 3) variable U biased by v² with v=(3U−2n)/√(2n). The ordinary gamma is a sum of 2n exponentials. Thus v converges to the standard real normal with bounded moments of every fixed order (expand centered independent moments, where singletons vanish). Under the bias, the limiting characteristic function is (1−x²)exp(−x²/2), by two derivatives. Substitution x=√2(h−k)/3 gives the claim. The diagonal replacement by the PNT still works after insertion of exp(−ixv) since differentiation costs O_x(1/√n) times the density. It also works with any fixed even additional power v^(2j). Indeed the variation argument now uses |u−2n/3|^(2j+2) with stationary distances ≍_j√n, and the integral has order O_j(V_n) by the gamma moments. Higher powers and off-diagonal estimates in O14–15 tolerate these fixed polynomial weights. The mixed moment argument applied to any fixed linear combination gives finite-dimensional convergence, since coincident prime contributions are weighted by the squared modulus of the corresponding linear combination of phases and repeated indices still cost exponentially little. This also covers zero limiting variance by the second moment.

Finally the derivative in h inserts −i√2 v/3 in the arithmetic row and costs only a polynomial factor on the negligible polar term. Its mean squared modulus is bounded uniformly on bounded intervals, by the preceding weighted diagonal computation. Cauchy–Schwarz gives E|Z_n(h)−Z_n(k)|²≪|h−k|², which yields tightness by the continuous-process moment criterion. In particular the natural scale of the measurement after removing carrier phase is n^(−1/2).

## O17. Simultaneous passage over moving intervals

Fix k≥1. For n large and T≥exp(12kn), uniformly for 0≤H≤T/2,

    Prob(sup_{|u|≤H}|T_n(t+u)|>1) ≪_k (1+H√n)n^(−k/2).

For clarity on uniformity, in the 2k moment of degree-8n-log-cutoff prime products the off-diagonal separation costs exp(8kn). Absolute coefficient sums with or without the normalized derivative weight are ≪poly(n) B^n. Thus the total cost after normalization is bounded by poly_k(n) exp((8+2 log B)kn)/T. The higher powers have polynomial absolute sum and exponentially small second moment, with or without the derivative, as in O15. The additional derivative weight on log intervals is bounded by a polynomial in n+l and the discarded tails retain exponential decay. All estimates are invariant under translating the center interval up to T/2 since the main arithmetic phases change by unit factors and the polar term stays negligible. The diagonal derivative 2k moment is bounded by k! times the kth power of its weighted second-moment sum. Consequently both Z_n and its derivative have bounded 2k moments on each translated unit h-interval (demodulate about its own center). The fundamental theorem of calculus gives sup |Z_n|≤∫(|Z_n|+|Z_n'|) there. Jensen and Markov, followed by a cover of length 2H√n, establish the assertion.

For example, with k=8 and N→∞, except on a fraction O(N^(−3/2)) of centers in [T,2T], **every** integer order N≤n≤log T/96 passes throughout |u|≤n. Sum n^(−5/2) over n≥N. This controls growing windows of heights and orders without assuming RH. It does not cover arbitrarily high orders near a prescribed fixed t.

## O18. Sharp exceptional fraction at the one-bit threshold

For n→∞ and log T/n^(3/2)→∞, every fixed a>0 satisfies

    log Prob(|T_n(t)|>a) = −(4√π a²+o(1))√n.

This gives both failure and passage information independently. It also shows why uniformity over **all** frequencies without a height restriction would be a different target.

Use the truncated prime row P with diagonal sum V=Σ_p |a_p|²∼V_n. For 1≤k≤C√n with fixed C, the O15 expansion yields

    E|P|^(2k)=(1+o(1)) k! V^k

uniformly, including translating the interval by up to T/2. Indeed repeated matches cost at most binom(k,2)max |a_p|²/V relative to the unrestricted diagonal. The off-diagonal absolute cost is at most 2 exp(8nk)(O(n)B^n)^(2k)/T, negligible even relative to V^k. The aggregate discarded term has second moment exp(−Ω(n)) by O14 and hence outside probability exp(−Ω(n)) it has size ≤1/n. This permits fixed thresholds a±ε.

Markov with k=floor(a²/V) and Stirling give the upper bound. For b>a take k=floor(b²/V) and weight probability by |P|^(2k)/E|P|^(2k). Ratios at k+1 and k+2 show that under this law |P|² has mean tending to b² and variance tending to zero. Thus the ordinary probability of a<|P|<b+ε is at least (1−o(1))k! V^k/(b+ε)^(2k). Take ε down to zero then b down to a. This gives the matching lower bound.

## O19. Sharp maximum on exponentially long observation intervals

Assume log T/n^(3/2)→∞, H=exp(c√n) with c≥0 fixed. Write L_a=4√π a². With t uniform on [T,2T],

    max_{0≤u≤H}|T_n(t+u)| → √(c/(4√π)) in probability,
    lim log Prob(max_{0≤u≤H}|T_n(t+u)|>a)/√n = min(0,c−L_a)     (a>0).

This gives an explicit limit for a continuum of observations, not just separate pointwise tail bounds.

**Reduction to prime rows.** For the discarded term in O18 the derivative in t also has exponentially small second moment: an extra log k costs a polynomial in all O14 gamma estimates, and the polar derivative is smaller still. On each unit interval the sup is bounded by the integral of the modulus plus that of its derivative. Summing the squared bound over O(H+1) intervals shows that the discarded sup exceeds 1/n with probability exp(−Ω(n)). We may use the truncated prime sum P throughout and then let the threshold vary by an arbitrarily small constant.

**Continuum upper bound.** Take k=floor(√n). For P' and P'' on any translated center interval, the absolute diagonal bound is k!((8n)^(2j)V)^k for derivative order j=1,2. Off-diagonal cost remains negligible since the coefficient absolute sum grows by at most (8n)^j. The same unit integral inequality and the 2k moment give Prob(sup|P'|>n^4)≤exp(−Ω(√n log n)) even after summing over O(H+1) intervals. Use mesh n^(−6) and O18 on the grid. The upper exponent is at most min(0,c−L_a).

**Pairs.** For shifts u,v in [0,H] define

    R(u−v)=Σ_p |a_p|² p^(−i(u−v))/V.

The fraction of pairs with |R|>1/n is at most poly(n)/H+exp(−Ω(n)). Indeed integrate over u for each fixed v. Diagonal cost is ≤max |a_p|²/V. For off-diagonal use the O14 harmonic argument at length H on coefficients |a_p|²/V. Here Σ p |a_p|^4/V² is polynomial: p |a_p|²≤poly(n) by maximizing u² exp(−3u)(Bu)^(2l)/(l!)² for l=n,n−1. This proves the fraction bound by Markov.

On all other pairs, uniformly for k=O(√n),

    E[|P(t+u) P(t+v)|^(2k)] ≤ (1+o(1))(k! V^k)².

To see this, pair the 2k positive slots with the 2k negative slots in the diagonal expansion. Allowing repeated primes in the permutation sum gives the normalized expression Σ_{l=0}^k binom(k,l)² |R|^(2l) by counting l crossings each way. It is bounded by exp(k²/n²)=1+o(1). Although repeated labels can change complex cancellations, their total absolute correction after normalization is at most binom(2k,k) binom(2k,2) max |a_p|²/V=o(1): every repeated assignment is counted at least once in the unrestricted permutation sum and its overcount is bounded by the total repeated absolute weight. Off-diagonal products with 2k slots cost exp(O(kn))/T before normalization, still negligible.

**Lower bound and concentration.** Fix b>a and ε>0. Let k=floor(b²/V). Use the weight

    W(u)= |P(t+u)|^(2k) 1_{a<|P(t+u)|<b+ε}/(k! V^k).

Its expectation is 1+o(1) uniformly by the O18 tilt. Its supremum is bounded by exp((L_b(1+2log(1+ε/b))+o(1))√n) by Stirling. For the spatial average Y=H^(−1)∫ W, the good pairs contribute at most 1+o(1) to E Y². On bad pairs bound one weight by this supremum and integrate the expectation of the other. Thus

    E Y² ≤ 1+o(1)+exp((L_b(1+2log(1+ε/b))−c+o(1))√n).

The second moment lower bound Prob(Y>0)≥(E Y)²/E Y² now gives the asserted lower exponent on letting ε decrease to zero and b decrease to a. If c>L_a choose b,ε with negative exponent in the last term. Then probability tends to one. Together with the upper bound this gives the maximum limit. In particular an unbounded-height requirement for every n would fail unconditionally, while O10 uses a controlled height range.

## O20. Explicit upper heights sufficient for failure

The divergent ratio in O18 can be replaced, at fixed a, by

    liminf log T/n^(3/2) > (2/3) L_a,     L_a=4√π a².

For the two-sided probability exponent in O19 it suffices to exceed (4/3)L_a. For convergence of the maximum to √(c/(4√π)) it suffices to exceed (4/3)c. In particular, at each sufficiently large order n there is a threshold-one failure between exp(C n^(3/2)) and twice that height for any C>8√π/3. This gives a concrete height boundary to the unrestricted version of O10, separate from the open polynomial-height question.

To see this choose λ>2/3 just above 2/3 and truncate the prime row further at exp(λn). The discarded second moment, also after one t derivative, is exponentially small. Indeed the O14 diagonal tail is bounded by polynomial factors times the tail with decay 3 beyond λn, which is exponentially small by the gamma Chernoff inequality (insert exp(δ(u−λn)), where 2 log(3/(3−δ))−δλ<0). The off-diagonal argument already applies at these heights. This removal works on all the O19 intervals.

For moments of order 2k write P^k as a polynomial in the Dirichlet frequencies with coefficients b_j, j≤D=exp(λnk). Its mean square differs from Σ|b_j|² by at most

    O(D log(2D)/T) Σ |b_j|²,

since |log(i/j)|≥|i−j|/D and the harmonic sum argument applies directly. Thus for k∼L_b√n it suffices to have liminf log T/n^(3/2)>λL_b, replacing the earlier absolute-sum estimate. For the product of two k-th powers use D=exp(2λnk); its diagonal is the good-pair expression in O19. The derivative estimate for the grid can separately take k=floor(δ√n) for any sufficiently small fixed δ>0, retaining exp(−Ω(√n log n)). Let b approach a from above and λ decrease to 2/3. For the convergence statement use thresholds arbitrarily close to the proposed maximum and monotonicity. These are sufficient heights; no claim of minimality is required.

## O21. Truncated diagonal observations and implementation correction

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

## O22. Ten terms of the arithmetic variance bias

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

## O23. Arbitrary fixed prime-power row

Use u=a log p. The PNT applied to Σ_p log p times (u/a)h(u) gives the integral a^(−2)∫u exp(u/a)h(u)du=J_a. For clarity the direct PNT argument is used for all fixed a; no growing zero-free disk is assumed. The integration by parts error reduces as in O14 to bounded variation relative to mass for exp(−D_a u)u^(2n−1)(u−2n/3)². The global maximum lies at u/n→2/D_a: outside any neighborhood of that point the factor exp(−D_a u)u^(2n−1) loses exponentially compared with its value there, dominating the quadratic weight (for a=1 use O14). For a≥2 this maximum is separated by order n from the interior zero, so on a unit neighborhood its logarithmic derivative stays bounded. There are at most two humps. This gives the required relative variation bound, and the same concentration argument gives weighted mean (B log k−n)/n→3/D_a−1, in particular −1/7 for squares.

## O24. A variance inequality equivalent to RH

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

## O25. Uniform quadratic onset under RH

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

This follows from the exact quadratic bracket in O24 by the triangle inequality, using 1−(A−ρ)/(2B)=(ρ−1)/(2B). For the plain row relative to (m+1)/(4r^(m+2)) the same bound holds without the factor 1+4γ². For n≥A² and r²≥12 the final power is ≤(1+γ²/12)^−12 by monotonicity. For x≥25, 4(1+4x)(x+1/4)(1+x/12)^−12<0.02 by evaluation at 25 and monotonicity. O22 and the reciprocal-square sum therefore bound the entire absolute contribution by 0.02. The negative square correction has relative size one or two. This proves the asserted uniform inequalities.

## O26. A narrow band of positive comparisons suffices

For any fixed c,w>0 define the integer band

    |n−c A²| ≤ w A^(3/2),      A a positive integer tending to infinity.

If H_{2n}(A)≤0 throughout this band for all sufficiently large A, then RH. This also holds for the prime-only version. Together with O25 (take c=2, w=1), this gives a two-sided criterion using no complex phases, no control over small A, and a vanishing relative width.

**Proof of transfer.** Write H(s)=Σ Λ(k)² k^(−s)−1/(s−1)² so H_j(A)=[z^j]H(A−z). Uniformly for A≥4 and every j≥0,

    |H_j(A)| ≪ (j+1)^3 (A−1)^(−j).

Indeed on radius (A−1)(1−1/(j+1)) use Σ log²(k) k^(−1−δ)≪1+δ^(−3) by integral comparison for δ=(A−1)/(j+1), and include the polar term. For j=0 use the center. Fix a large integer a>4, let m tend to infinity through even integers, and take A nearest to (m+1)/(2c(a−1)), h=A−a. The even part of the Taylor expansion about A gives exactly

    H_m(a)+H_m(2A−a)
      =2 Σ_{j≥m, j even} binom(j,m) h^(j−m) H_j(A).

The reflected term is negligible by the preceding uniform bound. The band terms are nonpositive. To bound the remainder, after factoring out (A−1)/(a−1)^(m+1) from the absolute majorant, the weights without (j+1)^3 are the distribution of J=m+F, F failures before m+1 successes with probability p=(a−1)/(A−1). Thus J+1 is a sum of m+1 independent geometric waiting times. Its mean (m+1)/p differs from 2cA² by O_{a,c}(A). For large m, leaving the band implies deviation from the mean by ≥w A^(3/2).

For explicit concentration, if G is geometric on 1,2,… then the second derivative of log E exp(t pG) is p²(1−p)exp(tp)/(1−(1−p)exp(tp))²≤16 for |t|≤1/2, using (1−p)exp(p/2)≤exp(−p/2). Chernoff optimization thus gives tail ≤2 exp(−w² p² A³/(32(m+1))) for large m. Cauchy–Schwarz absorbs the polynomial weight at half this exponent since E(J+1)^6≪((m+1)/p)^6 by the geometric tail and Minkowski. As p² A³/(m+1)²→1/(4c²), we obtain

    H_m(a) ≤ O_{a,c,w}(poly(m) (a−1)^(−m) exp(−κm))

with κ=w²/(512c²), independent of a. The bound on H_m(2A−a) is superexponentially small.

If RH fails, choose a so large that the nearest nonreal poles after removal of 1 are at distance r_a<a−1/2 and log((a−1/2)/(a−1))<κ. The same finite trigonometric argument as O24, now with ordinary double-pole coefficients (m+1)(a−ρ)^(−m−2), gives positive H_m(a)≫_a m r_a^(−m) on a positive lower density of even orders, contradicting the transfer. This completes the converse.

## O27. A sharp transition for the plain row

Under RH define the absolutely convergent real series (with both signs of γ)

    F_c(y)=−4 Σ_ρ exp(−cγ²) exp(iγ y),    M(c)=sup_{y∈R} F_c(y),    c>0.

There is a unique c_*∈(0,1) with M(c_*)=1. For every fixed w>0,

    lim_{A→∞} max_{|n−cA²|≤wA^(3/2)}
      H_{2n}(A) · 4r^(2n+2)/(2n+1) = M(c)−1,        r=A−1/2.

Thus below c_* each sufficiently late band has a positive witness **even on RH**. Above c_* each sufficiently late band passes. At equality this determines the normalized limit only. For the prime-only comparison the right side is M(c)−2 and the transition is instead M(c)=2.

By O25 the normalized zero contribution is exactly −4 Σ(1−iγ/r)^(−2n−2). At each fixed γ this equals the corresponding term of F_c((2n+2)/r) up to o(1) uniformly throughout the band. Summation is justified for large A by a summable majorant: for r²≥12 and n≥c r²/2, bound by (1+γ²/12)^(−6c), or replace 12 by any fixed larger number D with cD/2>2. The remaining scaled terms tend uniformly to zero. The y grid has spacing 2/r and length tending to infinity. A uniformly convergent trigonometric series takes values arbitrarily close to its supremum on every sufficiently long interval. Indeed truncate to finitely many frequencies and cover the compact closure of their phase orbit by finitely many translates of a neighborhood of a maximizing phase, using density of the orbit. Uniform continuity handles the grid. This establishes the limit.

For the transition, M is continuous by uniform convergence locally in c. It decreases strictly. For d>0, F_{c+d} is the Gaussian convolution of F_c with variance 2d. On every interval of some fixed length there is a point of F_c separated below its supremum by a fixed amount, since it is nonconstant and the same recurrence applies near a lower value. Uniform continuity gives a whole interval of fixed width. The Gaussian assigns a uniformly positive mass there when the interval is chosen at bounded distance from the evaluation point. This gives strict decrease of the supremum. O25 gives M(1)<1. For any nontrivial zero the Fourier coefficient of the nonnegative function M(c)−F_c has modulus 4 mult(ρ)exp(−cγ²), bounded by its mean M(c) by integration on long intervals. This exceeds two for small c. Existence of at least one zero also follows from the even order-one product and nonconstancy of ξ. This completes the transition analysis.

## O28. Enclosing the transition without external zero tables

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

## O29. Arbitrarily sparse integer bands with one residue class

Fix c=11/1000 and w=1/50. Put A=j², j a positive integer. Choose any residue b modulo j, separately for each j if desired. Test only

    |n−c A²|≤w A^(3/2),       n≡b mod j,      m=2n.

For the plain prime-only row define

    Q_m(A) = (A−1)^(m+2) Σ_p (log p)^(m+2) p^(−A)/(m+1)!.

This is one plus the normalized H_m(A) for primes. Under RH it is <1 on every sufficiently late band by O27–28. If RH fails, **every** sufficiently late band and **each** residue class has some

    Q_m(A) > 1+exp(−cA).

Indeed let a be a fixed large integer and h=A−a. Use the O26 proof with all even lower orders l satisfying

    |l+1−2c(a−1)A| ≤ (w/2)(a−1)√A.

Their number tends to infinity. The transfer distribution has mean (l+1)/p−1 within (w/2)A^(3/2)+O_a(A) of 2cA². The same tail estimate therefore holds uniformly with a positive κ independent of a. To retain only the specified residue use q=2j, ω=exp(2πi/q), and ordinary coefficient extraction to get

    Σ_{v=0}^{q−1} ω^{v(l−2b)} H_l(A−ω^v h)
       = q Σ_{k≥l, k≡2b mod q} binom(k,l) h^(k−l) H_k(A).

Here H_l(s) denotes [z^l]H(s−z) also at complex centers. The v=0 term is H_l(a). Every other center has real part at least a+h(1−cos(π/j))≥a+1 for large j since 1−cos(π/j)≥2/j². Their contributions cost O(q poly(l) a^(−l)) by the same absolute majorant as O26, negligible compared with l r_a^(−l) for a nearest zero distance r_a<a−1/2.

If all sampled Q are ≤1+exp(−cA), then in-band H_k(A)≤exp(−cA)(k+1)/(A−1)^(k+2). Their contribution after transfer is bounded by poly_a(A) exp(−cA)(a−1)^(−l) by the negative-binomial first moment. The outside-band cost is at most poly_a(A) exp(−κl)(a−1)^(−l). Choose a so large that log(r_a/(a−1))<κ and 2c(a−1)log(r_a/(a−1))<c. The second strict inequality follows already from r_a<a−1/2 and log(1+x)<x. Both bounds are negligible compared with l r_a^(−l). But O24's bounded-gap positive witnesses as in O26 give H_l(a)≫_a l r_a^(−l) at some even l in the displayed interval, a contradiction. All costs were uniform in b. Thus a single passing class at arbitrarily large j suffices.

## O30. Finite integer form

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

## O31. Executed finite comparisons and all-integer control

Run python3 band.py 8 12 16 18 20. The mounted menu does not enumerate primes with logarithmic atanh floors and this factorial ratio. The unchanged samcalc library supplies prime enumeration and integer ceiling and floor routines. All rational powers use exact integers. band.log columns are j,n,K,D,prime total and all-integer total. This uses b=0. The control inserts every integer from 2 to K with the same weight.

|j|rows|K|D|maximum prime total (n)|maximum all-integer total (n)|control exceedances|
|---:|---:|---:|---:|---:|---:|---:|
|8|2|8|16|0 (40,48)|0 (40,48)|0|
|12|5|32|256|60 (204)|202 (216)|0|
|16|11|512|8192|298 (640)|1607 (640)|0|
|18|13|2048|131072|85613 (1044)|591738 (1170)|12|
|20|17|8192|1048576|985474 (1640)|8474162 (1720)|12|

All 48 prime rows passed. The control passed 24 and exceeded D on 24. In particular the first three blocks did not distinguish the sources by this threshold. The last row at j=20 has both totals zero, illustrating finite cutoff loss. No native control was submitted.

## O32. Sharp exponential cost of separate floors

The precision exponent needed to match the O29 safety margin can be quantified unconditionally. Write M=2c, m=M A+b_A√A with |b_A|≤2w. Replace D by an integer with log D=d A+O(1), d>0. Keep O30's K,R. For the actual O30 value d=log(2)/20 the **full downward error** satisfies uniformly in the band

    log(Q_m−I_m/D)/A → −(d−M).

More generally the loss from clipping exact individual terms to multiples of 1/D, including discarding primes beyond K, has log rate −max(d−M,0). For 0<d−M<log(9)/128 the same holds with the O30 inner atanh floors. For d≤M the lower bound survives all downward approximations. Thus separate floors preserving error o(exp(−cA)) require d≥3c, and every d>3c suffices with O30's inner precision. This is an approximation threshold, not a necessity claim for all RH criteria.

For a prime with u=log p=M A+(b_A+s)√A+O(1), s fixed, Stirling expansion gives for its exact term W

    log W=−[M+s²/(2M)]A+O_s(√A+log A).

Indeed the gamma density in u has log exponent m log((A−1)u/m)−(A−1)u+m, and the remaining factor includes exp(−u) and powers of A,u,m of fixed degree. An interval of unit log length here contains exp(M A+O_s(√A+log A)) primes by the ordinary prime number theorem. If s²/(2M)>max(d−M,0), each such term rounds to zero, costing exp(−s² A/(2M)+o(A)) in aggregate. Let s decrease to the boundary. For the upper bound cut at log p=M A+(b_A+s)√A for any s>0. Below this point flooring costs at most exp((M−d)A+O_s(√A)). Above it the all-integer integral argument in O30 with shift δ=s/(M√A) gives exp(−s² A/(2M)+o(A)), by the quadratic log expansion. Take s large enough, and use the polynomial total bound for d≤M. O30's inner log error is exponentially smaller in the stated range. This also proves that for any fixed s>0 the exact discarded mass above that moving cutoff has log rate −s²/(2M).

Consequently the prime cutoff can be reduced to log K=M A+λ√A+O(1) for any λ>2w+2c. At the top band edge b_A→2w the threshold is sharp for the exponential precision target: if λ<2w+2c, some unit log interval above the cutoff has s²/(2M)<c. At equality the log rate alone does not settle the little-oh estimate. These bounds are uniform in the choice of residue because the top available order differs from the unrestricted top by O(j).

## O33. Exact exponent of the finite integer discrepancy

Let 𝓑 denote any one residue class in the O29 band and define

    Δ_j = max_{n∈𝓑} |I_{2n}(A)/D−1|,
    S_j = Σ_{n∈𝓑} (I_{2n}(A)−D)².

Then, uniformly in the chosen residue,

    lim (log Δ_j)/A = −2c(1−Θ),
    lim log(S_j/D²)/A = −4c(1−Θ).

In particular the arithmetic side recovers the right edge itself. For the upper estimate first use Q. On Re s≥Θ+ε the pole-subtracted prime square source H(s) is O_ε((1+|s|)²) by O22 and the partial fraction argument of O25: the ordinary zeros have distance at least ε and the d≥2 terms are absolutely convergent there. For the ordinary zeros the count and inverse-square tail needed here follow from the entire order-one Hadamard product (Σ |ρ|^(−2)<∞). On the circle of radius A−Θ−ε this is polynomial in A. Cauchy and normalization by the main pole give

    |Q_m(A)−1| ≤ poly_ε(A) ((A−1)/(A−Θ−ε))^m.

Take logs divided by A and then ε down to zero. The rounding error in O30 is exponentially smaller with a fixed rate gap.

For the reverse estimate when Θ>1/2, let d>2c(1−Θ) with d<c. Take a zero of real part β so near Θ that 2c(1−β)<d. As a→∞ the nearest pole distance r_a is at most |a−β−iγ|, so 2c(a−1)log(r_a/(a−1))<d for all sufficiently large a. Run O29 with exp(−dA) in place of exp(−cA). The same contradiction gives a positive excess larger than exp(−dA) in every late class, before rounding. Let d decrease to 2c(1−Θ). For Θ=1/2, O27–28 give a fixed strictly negative upper bound for the normalized H across the entire band. Returning to Q costs the factor ((A−1)/r)^(m+2)/4 = exp(−cA+O(√A)). Thus the lower estimate survives the O30 rounding also in this case. There are O(A) terms in the band class, proving the second limit.

**Single integer comparison.** Set h=max(0,floor(2c A²−A^(7/4))) using integer fourth roots to decide the floor. RH is equivalent to

    (A+1)^h S_j ≤ A^h D²

on any unbounded sequence of passing j, with a single chosen residue at each. Under RH the argument above gives S_j/D²≤exp(−2cA+O(√A+log A)) by the absolute O25 zero sum with the summable bound in O27. The comparison allows exp(−2cA+A^(3/4)+O(1)). Otherwise the second limit violates it for every sufficiently large j. This reduces the question to a positive integer sum of squares over a thin set of orders.

## O34. Larger finite blocks and exact acceleration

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

## O35. Resolving finite cutoff loss

The cutoff K=2^ceil(A/31) is asymptotically sufficient, but the upper end of a finite band can lie close to or above log K in the gamma weight. For j=21,…,25, extend.py evaluates **only** primes K<p≤8K at the same D,R and orders, using O34's outward integer arithmetic. Invocations were grouped as for fastband.py and wrote ext1.log, ext2.log and ext3.log. The two sum columns now coincide, both representing just the prime increment. sensitivity.py combines the original and incremental rows after checking the keys. All three error streams were empty and there were zero exact-fallback calls.

|j|extended cutoff|max increment in one row|extended S|
|---:|---:|---:|---:|
|21|262144|5840555|6969180223305|
|22|524288|30254004|168536543359105|
|23|2097152|90337521|50039078498734|
|24|4194304|528948694|1053928232845267|
|25|16777216|3777101319|94139966705235489|

All five extended quadratic comparisons pass, versus one originally. The maxima and maximizing n of the one-sided prime sums stay exactly as in O34. For j=25, for example, S drops from 35656463745536945920 to 94139966705235489. Thus the cutoff effect was sufficient to change the four failed outcomes without changing the rounding law. The same O30 and O33 statements apply to the extended sums: all approximations stay downward, and their error is bounded by the original error. For future finite checks use 8K in this size range to cover more of the upper rows at the cost of enumerating primes up to eight times the original endpoint. Both original and extended observations remain on record.

## Closing statement

The exact remaining step is to establish the O30 bound independently for arbitrarily large integers j. With A=j², choose a residue b modulo j. For every n in that class satisfying |n−0.011 A²|≤0.02 A^(3/2), the required inequality is I_{2n}(A)≤2^ceil(A/20). The residue may depend on j. O29 supplies the converse uniformly over those choices. O33 gives the alternative single sum-of-squares inequality.

The finite cutoff change in O35 resolves four discrepancies in the sampled quadratic comparisons. It leaves the unbounded-index step open. RESULTS_INDEX.md contains 54 entries covering the arguments, computations, controls and implementation corrections. The sole native task ONE_RADIUS returned COMPLETED and its full return is retained.
