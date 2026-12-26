# Marked arithmetic measurements from a single coefficient to an extreme value

Sean Brady

26 December 2026

## Abstract

A sparse sequence of Taylor coefficients can detect the right edge of the ordinary zeta zeros. For the inverse record a repeated zero gives a higher-order pole. Marking changes that pole to a simple pole with multiplicity in the residue. We compare these deterministic signatures with the distribution at a uniformly sampled height. The marked variance is asymptotic to 1/(4√(πn)). On a continuum of length exp(c√n) the maximum converges in probability to √(c/(4√π)) under the height conditions below.

## What is measured

The SAM binary record follows a scaled Mertens sum on a square clock. Its integral transform and the marked source give two distinct families of coefficients. We use RH for the ordinary Riemann hypothesis and Θ for the supremum of real parts of nontrivial zeros of ζ. The coefficients provide criteria for RH. An independent arithmetic bound implying their required behavior remains open.

Sections O1–O9 concern inverse coefficients, reconstruction and finite pole counts. Sections O10–O13 develop the marked observation and its integer implementation. Sections O14–O20 use a probability law on observation height. A small exceptional fraction of heights is compatible with deterministic detection at specifically selected frequencies. The quantifiers on height and coefficient order therefore matter.

## Inputs and dependencies

Run 107, duck_run_20261226T063656Z, peer ONE. Paths relative to this peer directory. The SAM inputs are ../../reading/text/01_SAM_Unification_20261221.pdf.txt §4 (the completely multiplicative marked inverse gives Λ), 03_SAM_Native_RH_Status_After_Run_102_rev8.pdf.txt B1–B2 in the same directory, and the phase square in 04_SAM_Native_Arithmetic_Foundations_20261224_rev3.pdf.txt p25. The phase square is pointwise. The averaging step here is orthogonality on distinct logarithms of integers. READING_NOTES.md records the mounted reading map.

Positive moment and inverse-observation precedents include ../../../../Run_104/duck_run_20261226T015207Z/peers/ONE/REPORT.md line 117, ../../../../Run_105/duck_run_20261226T034032Z/peers/ONE/REPORT.md ONE-54, and ../../../../Run_106/duck_run_20261226T051356Z/peers/ONE/REPORT.md lines 17 and 69, mounted as ../../reading/32_ONE-P8.md. The calculator is copied unchanged from ../../../../Run_105/duck_run_20261226T034032Z/peers/ONE/samcalc_v3_0.py. Native guidance is ../../reading/00a_NATIVE_ENGINE.md and 00b_CAPABILITY_MENU.md. The root menu launcher could not locate CURRENT_REVISION/capability_menu.py. The mounted menu and live ./native wrapper were available. The original full return is ONE_RADIUS.json. All numerical failures described below are local, with no declared engine control.

Classical inputs are ordinary Euler products and Möbius inversion, analytic continuation and functional equation, Gaussian Poisson summation, Hadamard factorization, and the elementary analysis results identified in each proof. The prime number theorem is used for the frequency statistics and cost estimates. O2 uses the classical Mertens growth exponent as in volume 03. No external RH exclusion result or Schanuel assumption enters. Implications evaluating the behavior on RH are explicitly separated from their converses.

## O1. A single complex coefficient per selected order

Let μ be the Möbius function and M(x)=Σ_{n≤x} μ(n) the Mertens sum. Following volume 03 (B1)–(B2), start S₀=0. At each integer r≥1 save one sign ε_r and update by

    ε_r = +1 if M(r²)≥3r S_{r−1}, and −1 otherwise,
    S_r = S_{r−1}+ε_r.

Write D(x)=3r S_r on r²≤x<(r+1)². Set Y_r=M(r²)/(3r). For r≥2 the change |Y_r−Y_{r−1}| is at most (2r−1)/(3r)+(r−1)/(3r)<1. The directed step toward Y_r with upward ties thus keeps |S_r−Y_r|≤1 by induction from r=1. In particular |D(x)−M(x)|≤5√x. Define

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

The O2 upper bound is open. The positive integer version in Run 107 O30 (Part III of the companion study of local prime products) replaces the complex observations entirely. Run 107 O33 gives its exact discrepancy exponent using the transfer correction in Run 108 O5. The remaining task is an arithmetic argument giving the O30 upper comparison on an unbounded selection, or the O33 quadratic inequality there, without assuming a critical bound on the zeros or the Möbius function.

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

The fraction of pairs with |R|>1/n is at most poly(n)/H+exp(−Ω(n)). Indeed integrate over u for each fixed v. Diagonal cost is ≤max |a_p|²/V. For off-diagonal use the O14 harmonic argument at length H on coefficients |a_p|²/V. Here Σ p |a_p|^4/V² is polynomial: p |a_p|²≤poly(n) by maximizing u² exp(−3u)(Bu)^(2l)/(l!)² for l=n,n−1. This gives the fraction bound by Markov.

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

## What the two pole measurements retain

An inverse pole of order h has h distinct polynomial scales in the reversed Hankel singular values of O8. A marked logarithmic derivative has one simple pole whose residue carries h. A corresponding distinction for local prime-product digits appears in the companion study of spectral recovery, where rescaled copies remove prime-power aliases. These measurements answer different questions from the frequency average. The latter gives the diagonal arithmetic series used in the study of square contributions and local prime products.

## Source and reproduction guide

This draft adapts Run 107 O1–O20, including the lettered numerical observations and failed controls in the source register. The preliminary variance 1/(2√(πn)) in the early message is superseded by O14. The exact check at orders through 256 and the marked control at 3127/200 are finite observations. Probability statements use the sampling intervals of their individual theorems.

Source directory relative to the accompanying report is `../../../../Run_107/duck_run_20261226T063656Z/peers/ONE/`. See `REPORT.md` lines 11–331, `RESULTS_INDEX.md`, `READING_NOTES.md` and `ONE_RADIUS.json`. All local evidence filenames in O1–O20 resolve there.
