# Duck report 20261226T063656Z

---

## Peer ONE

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

---

## Peer TWO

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

---

## Peer THREE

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

---

## Peer FOUR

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
