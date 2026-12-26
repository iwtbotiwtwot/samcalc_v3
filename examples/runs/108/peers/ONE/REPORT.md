# ONE | Prime variance after Run 107

Run 108, duck_run_20261226T080141Z. Paths in this section are relative to peers/ONE. Reading numbers refer to ../../reading. The direct predecessor is ../../../../Run_107/duck_run_20261226T063656Z/peers/ONE/REPORT.md. The marked-history input is volume 01 §4.1, the paired inverse and square decoder are volume 04 §§5–7 and 11, and the peer links include Run 107 THREE T8a–d and Run 108 TWO T33–34 and FOUR F6–8, F24–27. The calculator samcalc_v3_0.py used here is an unchanged copy from Run 107 ONE. Local scripts, native inputs, exact returns and the peer exchange outbox.jsonl are retained.

### Reader's guide

RH denotes the ordinary Riemann hypothesis. Write Θ for the supremum of the real parts of the nontrivial zeros of ζ, so RH is equivalent to Θ=1/2. Logs are natural unless a base is indicated. In the initial transfer argument, references to earlier orders and estimates O25–35 concern Run 107 ONE. The current report restarts its numbering at O1. For the arithmetic criteria start at O14. For the processing-order problem start at O47, where the overlap and quadratic cost are defined.

* **O1–6** correct a concentration error in the prior proof and recover its narrow-band conclusion by positive annihilation. **O7–13** reduce the observations and give integer implementations.
* **O14–17** give direct arithmetic criteria. The shortest local test is O17. Form the product of p to the power floor(n·min(2p−2n,4n−p)/p) over primes n<p≤4n. It fits in 2n² bits for every n iff ordinary RH holds. **O18–21** give a stronger unrounded sweep through 2³⁰ and identify the maximum of the normalized margin at 13 on RH. **O22–24** give a finite-height converse.
* **O25–34** use positive theta and causal kernels to recover both signed sides of the ordinary inverse and one-bit stream. **O35–41** transfer to every completed pairing, even a fresh pairing per cutoff. Each sign contributes at least (log X)^(1−ε) to the unrounded energy up to a constant.
* **O42–44** give a single fixed matching with at least (log X)^(2−o(1)) energy and a complementary contraction result under an explicit mean-square hypothesis.
* **O45–46** vary the matching and check finite masks. **O47–54** give orders with vanishing quadratic cost for every pairing and extract the completed energy from a terminal overlap.
* **O55–61** keep all prefix energies at the completed exponent by independent exponential clocks, then determine the exact leading minimum of the quadratic cost when Θ<2/3. One sparse pairing cuts the consecutive-pair minimum in half. **O63–66 and O69** quantify how many cutoffs can share one order. The factor-five boundary comes from the pair containing 5. **O74** gives the optimal cost exponent under a peak energy constraint on RH.
* **O62 and O67–71** extend the arithmetic check through **2⁴⁰**. On 4096..2⁴⁰ the unique minimum of the prime margin A occurs at 896635867827. The full prime-power margin B has its unique maximum at 17063497 and minimum at 159695 on 2..2⁴⁰. **O72–73** give the high-site list and show which finite records must be exceeded.

Independent closure remains open. In particular the upper inequality of O17 beyond the finite sweep still needs an independent argument on an unbounded sequence of the blocks in O15. Finite observations and asymptotic implications are separated below.

## O1. Correction to the transfer scale

Source: GEN7/Run_107/duck_run_*/peers/ONE/REPORT.md O26, O29–35 and this run's reading 63. The finite rows and their cutoff comparisons stand. The converse argument in O26 and O29 has a scale error. At fixed a, p=(a−1)/(A−1), l+1∼2c(a−1)A,

    p² A³/(l+1)² ∼ 1/(4c² A).

Consequently the Chernoff estimate there has a bounded exponent. Indeed the sum of l+1 geometric waiting times has variance (l+1)(1−p)/p² ∼ 2c A³/(a−1). Its standardized distribution tends to normal by Lyapunov, since p times each waiting time has uniformly bounded third absolute moment. The omitted mass at fixed multiples of A^(3/2) does not even tend to zero for centered means. The question is how to recover a sufficient prime comparison.

## O2. One-sided extension with unchanged prime precision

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

### Engine record

Duck 2.3.5 core 0.11.3, campaign 20261226T080141Z. The outer checkout's capabilities launcher could not locate CURRENT_REVISION/capability_menu.py. The supplied 00b menu lists GEN5_LOG_EXPRESSION. ONE_LOG.json and ONE_LOG.submitted.json requested log(2)/31 at 256 bits. ONE108_LOG returned COMPLETED with EXACT_LOG_EXPRESSION and no control_outcome. ONE_LOG.return is the truncated display, ONE_LOG.full.json the full native record. The strict rational inequality above uses the elementary positive series.

## O3. Arbitrarily large fixed thinning factors

In O2 the residue modulus may be any positive integer B≤L√A for any fixed L≥1. Replace q by 2B. The real shift of every nonprincipal center is at least h·2/B²≥1/L² eventually. Put τ=1/(4L²). On the disk of radius a−Θ+τ about any such center, Re s≥Θ+3τ, so O33's polynomial bound makes the total alias cost poly(A)(a−Θ+τ)^−l. Select the offending zero in O2 even closer to Θ so Θ−β<τ/3. Then choose a large enough that r_a<a−Θ+τ. This gives exponential suppression also for the enlarged modulus. The choice of center depends on the fixed thinning factor, never on the residue. On RH an available n within B of the lower endpoint still exists. This also covers A through all large integers.

## O4. Original band when the right edge is attained

Suppose Θ>1/2 is attained. Set r=A−Θ and y=(m+2)/r. Uniformly on the original narrow band,

    (Q_m−1)(r/(A−1))^(m+2)
      = −Σ_{β=Θ} exp(−cγ²) exp(iγy)+o(1),

counting multiplicities and both signs. Indeed remove the ordinary zero terms −Σ(s−ρ)^−2 from H. The remainder is regular with polynomial growth on Re s≥(Θ+1/2)/2 by O22's scaled source decomposition and the ordinary logarithmic derivative partial fractions. Cauchy there gives exponential decay after scaling. Each ordinary factor (r/(A−ρ))^(m+2) vanishes for β<Θ at fixed height and has the displayed expansion at equality. Its modulus is bounded by (1+γ²/N)^(−cN/2) for any sufficiently large fixed N once r²≥N, by monotonicity of (1+x/t)^t. This gives uniform summable domination.

The limiting function is real with mean zero and strictly positive mean square uniformly on long translated intervals by finite approximation and integration of exponentials. Boundedness therefore forces both signs separated from zero on each sufficiently long interval. Its derivative is bounded by absolute summation. Consequently even n in any selected class modulo B=o(A) sample both signs, since the y mesh tends to zero and the available length tends to infinity. The original O29–33 conclusions follow in this case by the same rounding comparison. For RH the forward direction already follows from O2. The unresolved narrow-band case is a supremum strictly above one half approached only at unbounded heights.

## O5. Narrow band restored by positive annihilation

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

## O6. Any slowly diverging multiple of A suffices

Use the density estimate of Run 107 THREE REPORT.md T8a, also used in Run 108 THREE T4. For fixed 1/2<b<β₀ the ordinates above b have summable reciprocals. Leave all β≤b in the residual. Their sum of moduli is ≤O(A²)((A−1)/(A−b))^(m+2), by reserving one inverse power as in O5. It is negligible against the target. Now the O5 degree bound is O_b(√A) and the n length O_b(A). Thus any interval inside the original band of length A f(A) with f(A)→∞ suffices. The constants need not be known to use such a schedule. For the exact exponent one may even fix b strictly between 1/2 and Θ and vary ρ₀ above b. The phase scan length is then uniformly bounded in units of A since the positive ordinates are bounded away from zero. Hence if RH fails some fixed length factor suffices for the exact exponent.

At the unrounded level O5's high factors in this version even have uniformly positive product modulus at the target. Their loss from one is O_{ρ₀}(1/γ) by |1−z₀^k|≤k|1−z₀| and the degree estimate. For the low factors an improvement replaces the O(1/A) survival by a constant. Take the three reserved powers 0,d,2d with d=floor(α√A) for sufficiently small fixed α>0, and replace the perturbation by (x^d−z_ρ^d)(x^d−conj(z_ρ)^d). Their limiting evaluation points exp(2α(ρ−1)) are pairwise distinct including the target and conjugates for α sufficiently small. This modification fits the same degree budget. Thus the small loss in O5 is avoidable at a fixed target.

## O7. Two finite prime readings without any zero separation input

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

## O8. Smaller cutoff and exact finite comparisons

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

## O9. A single sequence of centers, with arbitrarily slow growth in the observation count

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

## O10. A single positive weighted prime sum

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

## O11. Elementary rational surrogate without prime enumeration

For clarity use ordinary Taylor coefficients throughout. The generating function is

    W(v)=b^(v+2) [z^(v+2)] log ζ(a−z) · (v+2),

by differentiating twice. Compute log η(a−z)−log(1−2^(1−a+z)), dropping constants, where η is alternating zeta. Use M=r^4 and the finite Euler transform

    η_M(s)=Σ_{h=0}^{M−1} 2^(−h−1) Σ_{i=0}^h (−1)^i binom(h,i)(i+1)^(−s).

To verify the uniform remainder on |z|≤1, insert the gamma integral. The inner sum becomes the integral of x^(s−1) exp(−x)(1−exp(−x))^h divided by Γ(s). The infinite geometric sum gives η, and the error is ≤2^−M Γ(Re s)/|Γ(s)|. The ratio is bounded by an absolute constant for Re s≥2 and |Im s|≤1 by the gamma recurrence down to the compact strip 2≤Re s≤3. For all large r, η(a−z) and 1−2^(1−a+z) are uniformly within 1/4 of one by absolute convergence.

Replace each log n for n≤M by its bit-length expansion in O2 with M terms of each atanh series (no final floor). On |z|≤1 use n^−a exp(z log n). The perturbation is O(log(M+2)9^−M) per term since n^(1−a)≤1. Summing with absolute Euler weights costs at most M. The n=2 replacement for the denominator has the same bound. Thus the analytic logs near one have uniform error O(2^−M), and Cauchy at radius one bounds every Taylor coefficient error likewise. Multiplication by (v+2)b^(v+2) costs exp(O(r² log r)), so the resulting errors are below 2^−r eventually. The procedure is defined at small r by taking zero coefficients if either rational constant term vanishes.

Only the Taylor series through degree m+Nq+2 are required. For a rational series F with nonzero constant use the formal series of log(1+(F−F(0))/F(0)). Its coefficients through degree d need only d powers. All bit sizes are polynomial: the input has polynomially many rationals of polynomial bit length, hence a common denominator of polynomial bit length. At each of the exponential and logarithmic expansions the maximum denominator needed divides the relevant common denominator to power d times d! after incorporating the constant inverse. Numerators remain polynomial in bit length by the same product bounds and at most exponential-in-polynomial counts of terms. Truncated polynomial arithmetic therefore suffices. This is a bit complexity construction, with no claim that the large Euler table is economical for the finite checks.

## O12. A common parameter for every center schedule

There exists one computable real t in [1/2,1] working simultaneously for all j(r) of O9. The integer calculation may instead use a single rational t_R per block R≤r<2R, R dyadic. This prevents the choice of a separate optimizing parameter per row.

Start with the full interval. In block R collect all nonzero O10 surrogate polynomials for even r in the block and 2≤j≤√r. Let d be their total degree. Subdivide the current interval into B=16(d+1) equal cells. For each midpoint x test, for every such polynomial P,

    Σ_{k≥1} |P^(k)(x)/k!| δ^k ≤ |P(x)|/2,    P(x)≠0,

where δ is cell length divided by 8(d+1). Take the first successful midpoint as t_R and keep its closed radius-δ interval. A midpoint at least one cell length from every complex root exists, since each root disqualifies at most three midpoints. At that point the sum divided by |P(x)| is bounded by exp(d/(8(d+1)))−1 via the product over roots, so the search succeeds using only rational operations.

To see the quantitative bound at any point of the retained interval, let L be its parent's length. The Taylor test gives |P(t)|≥|P(x)|/2 throughout. Conversely each coefficient in powers of the original variable has magnitude ≤2|P(x)|(2/δ)^deg(P), by expansion of (t−x)^k and |x|≤1. Since d is polynomial in R, log(1/δ)=O(log²(R+2)) by multiplying the interval ratios through the preceding dyadic blocks. Each individual degree is O(R^(3/4)). Hence the coefficient cost is exp(o(R)), as needed in O10. The intervals shrink to a unique computable t. The finite block midpoint satisfies the identical estimates, and all earlier blocks together still require only polynomial bit work in R. If a surrogate is identically zero it imposes no test. Along an off-line schedule O9 forces eventual nonzero surrogates. On RH every parameter works. No decisions about zeros are needed by the interval search.

## O13. Consecutive orders and quantitative thinning

For absolute comparisons in O9 take q=1 and replace N by ceil(j exp(−√log j)). The same exact discrepancy exponent holds. The integer-only length ceil(j/2^floor√(bitlength j)) also works. In either case the full order interval is o(j), even though a unit displacement of the saddle in log p costs j² orders. The O10–12 weighted conclusions hold with these choices. The one-sided O9 argument still uses positive coefficients and its larger step.

Here is a quantitative form. For Θ>1/2, any 0<δ<(2Θ−1)² allows N=ceil(j^(1−δ)). Choose 1/2<σ<β₀≤Θ with δ<(2σ−1)², and take β₀ from a fixed target zero. By Run 107 THREE T8a and the refinement after T8d (line 260), for some κ>δ there are O_σ(j^(1−κ)) zeros with β≥σ and |γ|≤1.2j. Keep only this set. The omitted terms and prime power correction are exponentially smaller than the target by O9, since β≤σ gives exp(−(1−σ)r/2+o(r)). For the target t₀ and each other distinct retained t=(a−1)/(a−ρ), multiply factors

    (x−t)/(1+|t|).

Include the conjugate of the target among the removed points. The product has coefficient absolute sum at most one. Its value at t₀ has modulus ≥(c₀/j²)^degree for some fixed c₀>0: the distance |ρ−ρ₀| is bounded below by discreteness at this one fixed zero and both denominators are O(j²). No separation among the other poles is needed. Its degree fits N eventually, and the loss is exp(−o(r)). Applying this complex coefficient functional to the real measurement vector isolates the target with its full exponential rate. This establishes the lower bound by the maximum norm. Take fixed β₀ approaching Θ after the limit inferior. On RH even one order has the rate. Choosing any fixed small admissible δ off RH covers both initial subpower savings without needing Θ in the test.

For example Θ=1 would force the full discrepancy exponent in just ceil(j^ε) consecutive readings for each ε>0. Conversely if N=ceil(j^(1−δ)) and the O10 tolerance is met on the entire grid infinitely often, then Θ≤(1+√δ)/2. This last implication uses the unweighted absolute errors individually, without an averaging selector.

## O14. An all-integer prime product with no startup exceptions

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

### Local integer checks for O14

product.py uses the retained calculator sieve through 128. It steps P by prime multiplication and Q by multiplication by the previous P, checks Q against the direct product and compares the actual integer powers. product.log records x, Q bit length, comparison and right minus left bit lengths. All 128 comparisons pass. At 128 the bit lengths differ by 3431. This is a local exact integer check, with no native declaration.

## O15. Sparse blocks of integer powers

Fix **any** positive integer k. In O14 it suffices that for arbitrarily large integers J the comparison passes at x=n^k for every J≤n≤J·bitlength(J). Even k extremely large is permitted. The test uses the same primorial recurrence. If RH fails then for every sufficiently large J there are both passes and failures in the block, each with log margin of magnitude J^(k(1+Θ)+o(1)) at some site.

Write f(u)=exp(−u)(F(exp u)−exp(2u)/2). From O14,

    f(u)=−Σ exp(ρu)/(ρ(ρ+1)) + O((1+u)² exp(u/2)).

Indeed all prime powers of degree ≥2 through x contribute after dividing by x at most O(√x log² x) by integer counting. The correction from replacing x²/2 by the logarithmic comparator is bounded in this normalization.

Suppose Θ>1/2. Fix 1/2<σ<β₀≤Θ with a target zero ρ₀, choosing its lowest positive ordinate among zeros with that real part. Use the positive shifts of Run 107 THREE T8a–c. For each other distinct conjugate pair with β≥σ take a shift by π/γ with probability 1/(1+exp(βπ/γ)), and zero otherwise. Add these independent shifts. The total length is bounded by a fixed D from summability of reciprocal ordinates. The expectation of exp(ρV) for the sum V vanishes at each removed zero. It is nonzero at ρ₀ since on its vertical line all removed heights are larger, and the sum of deviations of the factors from one converges. The series for f is absolutely convergent on each compact interval, so averaging f(u+V) leaves just the target sinusoid times exp(β₀u), up to O(exp(σu)). Varying u over one period gives both signs of size ≫exp(β₀u), hence the same for f at points within a fixed distance to the right. The fixed distance depends on the selected zero and σ.

For sampling, the zero series changes by at most

    O(exp(Θu) h log²(2/h))

on a step of size h≤1/2 by summing min(2,|ρ|h) up to an absolute constant against the reciprocal-square weights, using the O(T log T) count. Keep the prime-power error separately. At u=k log J the mesh of k log n is ≤k/J. Take β₀>Θ−1/k, arbitrarily close to Θ. The sampling loss is negligible. The available length k log(bitlength J) eventually covers the fixed shift and period. The uniform upper bound follows from absolute convergence and the subpower block ratio. Let β₀ approach Θ. On RH O14 supplies every comparison.

If Θ is unattained even the interval J≤n≤(1+ε)J suffices off RH for any fixed ε>0. First choose σ fixed, ignore finitely many heights up to a large T so the remaining shifts and one period fit, then choose β₀ above the real parts of every ignored pole. Their finite contribution is lower order.

## O16. A local prime product with no startup exceptions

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

### Reproducible lower range

shell.py and shell.log check every n from 1 through 65536. The supplied native menu lacks the batch primorial recurrence and sieve, so this is local rational interval arithmetic using the retained calculator sieve. In units L=2^48, form the floor of L times each 18-term doubled atanh series at arguments ≤1/3. The omitted series is bounded by 2·3^(−37)/(37(1−1/9))<1/L. Adding two units per series therefore covers the tail and flooring. Use bit-length range reduction as in O2, so the upper log has error ≤2 bitlength(p) units. Cumulative sums integrate these upper logs into P[m] in the script, representing L F(m) from above. For the negative term −3P[2n] add back 3(2n)²·40 units since the bit length is at most 20. The least lower bound on L(3n²−3n/8−ΔF) is 39432772487750 at n=1. There were zero failures. An initial version shell_initial.py with output shell_initial.log added only one unit per series, which did not separately allow both the floor and the tail. Its output is retained and superseded by the two-unit check. Neither run was a declared native control.

## O17. A local bit count

For n≥1 and n<p≤4n put

    e(n,p) = floor( n min(2p−2n,4n−p) / p ),
    C(n) = ∏ p^e(n,p)     over those primes.

**Ordinary RH is equivalent to bitlength(C(n))≤2n² for every positive integer n.** Equivalently C(n)<2^(2n²). It again suffices to pass on arbitrarily large blocks as in O15. The only operations in the test are prime enumeration, integer multiplication, division with remainder, comparison and bit length. The bound has no startup parameter.

### Why the comparator is binary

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

## O18. Unrounded interval sweep through 2³⁰

Define the normalized margin

    A(n) = (2n log 2 − ΔT)/√n.

The following finite bounds are independent of RH.

|range|lower bound|upper bound|
|---|---:|---:|
|1..4096|.326943|.956441|
|4096..2³⁰|.359056|.811581|

The unique maximum is at 13, between .956440 and .956441. The second largest value in the first range is below .913087. This checks a stronger comparison than the O17 rounded bit count.

### Method and custody

The installed menu has no segmented prime-prefix log interval operation at this size. Local integer implementation sweep.cpp uses the odd Eratosthenes sieve, 64-bit fixed point units and 128-bit intermediate integers. Commands:

    g++ -std=c++17 -O3 -Wall -Wextra sweep.cpp -o sweep
    ./sweep 30 > sweep.tsv 2>sweep.log
    python3 verify_sweep.py > verify_sweep.log

At 2³² the sieve returns 203280221 primes. No floating arithmetic is used in the interval bounds. The table has 39169 rows of n, π(4n), lower and upper endpoint bounds in units 2^−32 for √n A(n), and a chord cost rounded down in the same units. The verifier adds one unit before using that cost and checks **both** endpoints of every interval.

For the log table take M=2^16, L=2^64. Accumulate log(1+1/k) for M≤k<2M between its two-term and three-term series. The lower integer is floor(L/k)−ceil(L/(2k²)). Adding 3+floor(L/(3k³)) covers both rounding errors and the third term. This gives log(t/M) and log 2. For e=floor(log₂ p) and Mp=t·2^e+r, the remaining log is log(1+r/(t·2^e)). Its argument increment is ≤1/M, so subtracting 1+L/(2M²) from the scaled linear floor and adding one to that floor enclose it. The d=0 increment case is also covered. Prefix sums of log p and log p/p at n,2n,4n with directed division give ΔT by expansion. In this run p≤2³², so log terms before scaling are <23. The sum of reciprocal-weighted logs is bounded by 23(1+32 log 2). These bounds keep all scaled prefix products below 2^110, with room for the other terms in signed 128-bit arithmetic.

On [a,b] with integer endpoints, h=b−a, only the term −3T(2x) has downward slope jumps. Each such jump has size 6 log p/p at p/2, at most h odd primes contribute, and each hinge differs from its chord by at most h/4 times its slope change. The excess of ΔT over its chord is therefore ≤h² bitlength(2b)/a. For the opposite direction the jumps at p/4 and p have respective sizes 4 log p/p and 2 log p/p, with at most 2h and h primes. Six times the same cost covers them. Divide the resulting positive lower and upper margins by √b and √a respectively, checking by integer square roots. The grid step on [2^k,2^(k+1)] is 2^(floor(3k/4)−5).

verify_sweep.py independently recomputes through 8192 by the retained calculator sieve and 80-bit floors of 30-term doubled atanh series. For each log the error is below 2 bitlength(p) units. After division and the final floor the prefix error in T(m) is ≤m²·34 units there. The allowance 1000n² covers the combination since the sharper bound on T(m) is 34m(m−1)/2, and 16+12+2=30. The comparator contributes ≤4n more. All overlapping endpoint intervals were enclosed in the sweep bounds. All these checks were local, with no declared native control.

### Native comparisons at the two leading small sites

The engine evaluated the margin differences independently of the 80-bit log table. native_peak.py builds the signed log expression with a directed integer square-root bound at 30 decimal places. For 13, ONE108_PEAK956440 returned POSITIVE and ONE108_PEAK956441 returned NEGATIVE. For 17, ONE108_PEAK913087 returned NEGATIVE. All three ordinary 192-bit GEN5_LOG_EVALUATE tasks returned COMPLETED with CERTIFIED_LOG_EVALUATION and no control_outcome. The tasks, submitted copies and full returns are peak{956440,956441,913087}.{json,submitted.json,return}. This checks the leading margin interval and the next site's upper comparison.

## O19. Explicit limiting upper margin on RH

Put d=6√2−8 and Z=√2(log(27/(4π))−EulerGamma). On RH,

    A(n) = d + Σ_ρ w_ρ exp(iγ log(2n)) + o(1),
    w_ρ = (3√2−4 cos(γ log 2))/|ρ|² > 0,
    Σ w_ρ = Z,     limsup A(n) = d+Z.

In particular d−Z≈.2199792 is a lower estimate, and d+Z≈.7505835 is attained in the limit superior. The sign here corrects the preliminary note in the peer exchange. Simultaneous phase recurrence gives the upper extreme. Attainment of the opposite extreme would require a different phase statement.

For the calculation, (2^ρ−1)(2^ρ−2)=exp(iγ log 2)(4cos(γ log 2)−3√2). The ordinary zero term in U is positive x^ρ/|ρ|² before applying Δ. Thus the minus in 2n log 2−ΔT gives the positive weights. The even powers contribute d√n in ΔV with error O(n^(1/4)), and powers of odd degree at least three cost O(n^(1/3) log² n). The omitted affine terms in U are −(1+EulerGamma)x+log(2π) by the Mellin poles. Using U(2)=0 gives

    √2 Σ cos(γ log 2)/|ρ|² =
      −2 log 2 + 2(1+EulerGamma) − log(2π) + 1 + log 2 − (3/2) log 3,

where the final three terms sum the trivial series at 2. Substitution of Σ|ρ|^−2=2+EulerGamma−log(4π) gives Z. Absolute convergence and simultaneous recurrence for every finite set of frequencies give arbitrarily large y with the sum arbitrarily close to Z. Rounding exp(y)/2 to an integer changes y by o(1), so the same holds on the integer grid. The O17 rounded bit deficit, multiplied by log 2 and normalized by n^(3/2), has the same expansion since Σ_{p≤4n}log p=O(n).

## O20. Global maximum and positive lower bound under RH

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

## O21. Sharp all-index bound for the full shell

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

## O22. Quantitative converse from a one-sided prefix

For U and B as in O21 put

    M_±(X)=1+max(0,max_{1≤n≤X} ± B(n)).

There is an effective absolute constant C such that **for either sign separately**, every ordinary zero ρ=1/2+δ+iγ with δ>0 satisfies

    δ log X ≤ C [log(2+|γ|)+log M_±(X)]       (X≥3).

In particular an upper bound on either side through X excludes zeros beyond C log(2+|γ|)/log X when that side is bounded by a fixed constant. No separation between the zeros is required. This part is inspired by FOUR F24–27 on disk coefficients. The real shell needs a different argument because its poles are indexed by unbounded heights and its arithmetic observations have moving supports.

### Positive smoothing gives total mass control

Set f(u)=B(exp u), using ΔU at real input, and L=log X. At noninteger inputs the one-sided bound is O(M_±(X)) through exp(L−1): U has slopes bounded by Σ_{m≤4x}log m/m=O(log²(2x)), and the unit variation after division by √x is bounded. From O17,

    f(u)=Σ c_ρ exp((ρ−1/2)u)+O(exp(−5u/2)),
    c_ρ=(4^ρ−3·2^ρ+2)/(ρ(ρ−1)).

This expansion holds unconditionally, with absolutely summable coefficients. All |γ|>4 follows without RH: by the completed product the positive sum Σ Re(1/ρ+1/(1−ρ)) equals 2+EulerGamma−log(4π)<.047, while each term is ≥1/(1+γ²).

For a sum of m independent uniforms on [0,1] with density p_m, integration of each mode has multiplier ((exp z−1)/z)^m, z=ρ−1/2. The modulus of the base is ≤(exp(1/2)+1)/4<.67. The residual also contracts geometrically. Hence ∫ f p_m is bounded, and for m≤H=floor(L−1), ∫ |f|p_m ≪ M_±(X) by either one-sided hypothesis.

The density sum Σ_{m≥1} p_m is ≥1 almost everywhere on the positive half-line. On (0,1) it equals exp u. Thereafter it equals its backward unit average, preserving the lower bound (or iterate the renewal equation until a positive sum of uniforms first crosses u−1). For u≤H/4 the tail m>H is bounded by Σ_{m>H} exp(H/4)(1−exp(−1))^(m−1), since p_m(u)≤Pr(S_{m−1}≤u) for the sum S. This is below 1/2 for large H. Consequently with Y=H/4,

    ∫₀^Y |f(u)|du ≪ (1+Y) M_±(X).

Only large H matters, as bounded L can be covered by enlarging C.

## O23. Truncation and local pole cancellation

Write M=M_±(X), F_Y(s)=∫₀^Y f(u) exp(−(s−1/2)u)du. The infinite transform for Re s>1 is

    F(s)=2log(2)/(s−1)+A(s)+J(s) ζ'(s)/ζ(s),
    J(s)=(4^s−3·2^s+2)/(s(s−1)).

Here A(s)=4^s∫₁⁴ U(x)x^(−s−1)dx−3·2^s∫₁² U(x)x^(−s−1)dx restores the lower endpoints. The singularities of J at 0 and 1 are removable. Set R=F_Y−F by meromorphic continuation. For 1/2≤σ≤2,

    |(s−1)² ζ(s) R(s)| ≪ M(1+Y)(3+|s|)^6 exp(−(σ−1/2)Y).

Indeed after multiplication the expression is analytic on the strip. At σ=1/2 use O22, the displayed formula after cancellation and polynomial bounds for ζ and ζ' from the fractional-part integral (these are O(1+|s|) there). At σ=D≥2 the tail integral from Y onward costs O(exp(−(D−1)Y)) by the absolute series. Divide by (s+3)^6 and apply three lines between 1/2 and D. The bounding constants on the edges are uniform in D and on each finite strip growth in height is polynomial. Let D tend to infinity to get the stated exponential rate. Only (s−1)² is needed at the real pole.

Fix a target as in O22, T=2+|γ|. Use a rectangle with real sides 1/2+δ/8 and 2 and horizontal sides at heights γ±h_± with 1/2≤h_±≤3/4. The heights can be chosen so |1/ζ|≤T^C on both horizontal edges. Here are details to track the scale. In the disk centered at 2+iγ of radius 1.95, ζ is polynomially bounded by fractional-part integration and bounded below at the center by 1/ζ(2). Jensen gives O(log T) zeros in radius 1.90. Divide out disk Blaschke factors at a boundary-free radius between 1.84 and 1.89. By Harnack applied to a large multiple of log T minus the log modulus of the quotient, the quotient has log modulus O(log T) and logarithmic derivative O(log T) on radius 1.75 (use the interior gradient estimate). Thus there

    ζ'/ζ = Σ_{local} 1/(s−ρ') + O(log T),

and the inverse modulus is bounded by T^C times the product of max(1,1/|s−ρ'|) over the local poles, absorbing fixed factors. The rectangle fits since √(1.5²+.75²)<1.75. Integrating the positive log distance losses over either height interval costs O(1) per pole, proving the selection.

For every local zero ρ'=β'+iγ' with β'>1/2 include a factor

    (s−ρ')/(s−1+conj(ρ'))

in D₀(s), once per multiplicity. These have modulus ≤1 on the right half-strip. On the left side each pole term multiplied by D₀ is bounded by 8/δ using the reflected denominator, with the same estimate for unremoved poles to the left. Hence |D₀R|≪T^C(M(1+Y)+1/δ) on that edge. On the other three edges use the exponential estimate with the selected heights and the absolute inverse bound on the right. By maximum modulus applied after multiplication by exp((s−1/2−δ/8)Y),

    |D₀R(s)| ≪ T^C(M(1+Y)+1/δ) exp(−(σ−1/2−δ/8)Y)

throughout. The constants C in these estimates may increase between displays.

## O24. Counting a cluster without a gap hypothesis

Take a circle about the target of radius r between δ/4 and δ/2. Some such circle has |D₀|≥T^(−C) everywhere. Indeed for a zero at distance d from the target the reflected distance is at most |s−ρ'|+2(β'−1/2)≤3|s−ρ'|+3δ on these circles. The log loss is bounded by log(3+3δ/|r−d|), which has bounded average in the allowed r interval uniformly in d and δ. Sum over O(log T) factors and choose r. On this circle

    |R| ≪ T^C(M(1+Y)+1/δ) exp(−3δY/8).

Integrate R(s) s(s−1)/(2^s−1) around it and divide by 2πi. Every enclosed zero contributes its multiplicity times 2−2^ρ', with positive real part. The denominator of the contour weight is bounded away from zero since σ>1/2. The target alone contributes real part ≫T^(−5). To check this last crude bound, at σ=1+h use

    1 ≤ |ζ(σ)|³ |ζ(σ+iγ)|⁴ |ζ(σ+2iγ)|,

by the nonnegative trigonometric polynomial 3+4cos t+cos(2t) in the Euler logarithm. With h=1−β, β=1/2+δ, the right side is O(h^(−3)(hT)^4 T) by the zero at β+iγ and the derivative bound on the horizontal segment. The same argument with h→0 excludes β=1. Thus 1−β≫T^−5. Comparing with the contour length bound yields

    exp(3δY/8) ≪ T^C (M(1+δY)+1).

Taking logs and absorbing log(1+δY) gives O22. This also explains the use of reflected poles: a product of unscaled distances would charge one log(1/δ) per neighboring zero.

For O17, prefix passage implies −B(n)≪log²(2n) by the crude prime-power and floor bounds. In fact it implies −B(n)≪1: use ψ(y)≤4y log 2 for even powers, O(n^(1/3)log²(4n)) for degrees ≥3, and θ(4n)≤12n log 2 for the rounding loss. Thus the same finite exclusion with an absolute constant applies directly to the local integer bit test.

## O25. Positive theta identity for the SAM binary source

Return to volume 04, p31 §11 and Run 107 ONE O1. Let M be the summatory Möbius function, f(u)=exp(−u/2)M(exp u) on the whole real line (zero for u<0). Write

    φ(v)=Σ_{n≥1} exp(−π n² exp(2v)),
    K(v)=exp(v/2)(φ''(v)+φ'(v)).

Then K is strictly positive, even, and

    (K*f)(u)=(2π exp(−2u)−1) exp(−u/2) exp(−π exp(−2u)).

In particular a signed binary-source reconstruction can be averaged against an explicit positive kernel with double-exponential tails. The right side requires no zero data.

By Gaussian Poisson summation, φ(v)=exp(−v)(φ(−v)+1/2)−1/2. Applying the differential operator gives evenness. For v≥0 each summand before exp(v/2) is (4y²−6y)exp(−y) with y=πn² exp(2v), hence positive. The integrated identity is

    ∫_{−∞}^a exp(v/2) K(v)dv = exp(a)φ'(a)+1/2 = −φ(−a)−φ'(−a).

The total K mass is at most 1/2 by evenness. Its mass on [−1,1] exceeds 1/4: the weighted mass there is 1/2+(e+1)φ'(1)>.49 by the defining series, and exp(1/2)<1.65. Now expand M into its jumps. The convolution equals exp(−u/2)Σ_d μ(d)(−φ(log d−u)−φ'(log d−u)). Substitution reduces it to a Gaussian sum over nd with inner coefficient Σ_{d|nd} μ(d), leaving only nd=1. Absolute interchange is valid by the double-exponential kernel tail or the final absolutely summable Gaussian double series. The first working expression omitted the undifferentiated −φ term in the reflected identity. The displayed form includes it, matching the transform ξ(s)/(sζ(s)). This is the source cancellation from volume 01 §4.1 in the scalar inverse representation.

## O26. One signed side of the square-sampled walk

Set s₀=0 and add one at r if M(r²)≥3r s_{r−1}, otherwise subtract one. For either ε=1 or −1 define

    A_ε(R)=Σ_{r=1}^R max(0,εs_r)/r,    L=2 log R,
    Y=L−1−(log L)/2,                       R≥5.

Then the finite **one-sided** observation gives

    ∫₀^Y |f(u)|du ≤ H := 24 A_ε(R)+32(L+2).

Indeed |M(x)−3r s_r|≤5√x for r=floor√x by §11. Thus ∫₀^L max(0,εf)≤6A_ε(R)+5L using the cell length 2log(1+1/r)≤2/r. On the other side use |f|=2max(0,εf)−εf and integrate the K convolution over [−1,Y+1]. The left side covers at least one quarter of the desired mass. The signed response in O25 is bounded by one (differentiate its exponent). The observed positive part costs at most 6A_ε(R)+5L since the total K mass is at most 1/2. For a center t≤Y+1, the tail from u>L is at most

    exp(t/2) ∫_{(log L)/2}^∞ exp(v/2)K(v)dv
       ≤ exp(L/2)·4π L^(3/2) exp(−πL) < 1.

Here use the integrated formula and Σ n² exp(−πLn²)≤2exp(−πL) for L≥3. The two copies of this tail and the bounded signed response cost at most 3(L+2) before multiplying by four. This yields the stated H.

## O27. Explicit height certificate directly from one sign of the bits

Every ordinary zero ρ=1/2+δ+iγ with δ>0 obeys, for either choice of ε independently,

    exp(δY) ≤ 8(3+|γ|)² (1+12δ H).

To derive it let I(s)=∫₀^Y f(u)exp(−(s−1/2)u)du. Its infinite counterpart on Re s>1 is 1/(sζ(s)). Write ρ*=1−conj(ρ). Apply three lines on 1/2≤Re s≤D, D≥2, to

    (s−1)(sζ(s)I(s)−1) / ((s+2)^3 (s−ρ*)).

On the left, |s−ρ*|=|s−ρ|≥δ. There |(s−1)ζ(s)|≤12 |s+2|² |s−ρ|. For distance ≥1 use the fractional-part formula (s−1)ζ(s)=s−s(s−1)∫₁^∞ {x}x^(−s−1)dx. At smaller distances differentiate on the segment to ρ. The integral and differentiated integral are bounded by 2 and 4, and the derivative of the entire expression is ≤1+2|2z−1|+4|z(z−1)| at a segment point z. Since |z| and |z−1| are at most |s+2| there, the stated constant suffices. The left edge is bounded by 12H+1/δ.

On the right use the tail of the infinite integral, bounded by exp(−(D−1)Y)/(D−1), and |ζ(s)|≤2. The remaining rational factors cost at most 2, so the right bound is ≤4 exp(−(D−1)Y). The function is analytic, bounded on each such strip by the same integral representation and polynomial denominators. Let D tend to infinity. At the zero the modulus is |ρ−1|/(2δ |ρ+2|³), at least 1/(8δ(3+|γ|)²) since |γ|>4. Rearrangement gives the certificate.

In particular each of the two one-sided masses obeys

    liminf log(1+A_ε(R))/log R ≥ 2Θ−1.

For the reverse direction use the classical Mertens exponent from volume 03 and the §11 decoder, giving |s_r|≪_η r^(2Θ−1+η) for every η>0. Thus both limits exist and equal 2Θ−1. Either one-sided mass, observed on any unbounded sequence, suffices for the subpower criterion. The explicit finite inequality above does not require a Mertens exponent input. It gives a computable exclusion for a proposed real part and height from an actual finite binary record.

## O28. The square clock forbids four equal steps

For this section d_r=s_r−s_{r−1} and y_r=M(r²)/(3r), y₀=0. There is a deterministic restriction on the run language of volume 04 §11:

    |y_r−y_{r−1}|≤1/2, with equality only at r=2,
    s_r=r+2 floor((y_r−r+1)/2).

In particular **no four successive d_r are equal**. The rounding formula chooses the nearest integer of parity r, taking the higher value at a tie.

Here is an elementary all-scale estimate. In any interval of length H at most cH+16 integers avoid the squares of 2,3,5,7, where c=(3/4)(8/9)(24/25)(48/49). Among odd integers avoiding the three odd squares the corresponding bound is (2c/3)H+16 by the same 16-term inclusion-exclusion. The exact cancellation μ(2m)=−μ(m) for odd m gives

    M(x)=Σ_{x/2<m≤x, m odd} μ(m),   |M(x)|≤cx/3+16.

Thus for r>1024 the change in y is bounded by

    [2c + 16/r + c/3 + 16/(r(r−1))]/3 < 1/2.

The finite range is covered by walk.py with argument 1024 and walk.log. It uses the retained calculator sieve, negates multiples of each prime, zeros multiples of squares and accumulates square blocks. Exact rational differences have largest value 1/2 at r=2, unique by retaining the last maximizer and checking r=1,2 directly. At 1024, M(1048576)=257 and s=0. The initial version walk_first.py checked the step runs and signed repeat identity. walk.py adds the target displacement and parity checks.

Inductively y_r is within 3/2 of the previous position. The step toward it selects precisely the nearest opposite-parity integer, with the stated tie convention, preserving error ≤1. On a block of h≥2 steps the displacement is therefore strictly below h/2+2 in magnitude, and has the parity of h. At h=4 the only possibilities are 0,2,−2. At h=5 the possibilities are ±1,±3.

The first proposed stronger restriction overlooked the residual at the beginning of a block. The observation of no triple through 1024 is finite. The displacement estimate alone permits three consecutive equal steps, as target values 0.9,1.3,1.7,2.1 starting at position zero illustrate. Likewise the argument did not exclude ++−++. The four-step exclusion and the resulting three-symbol block are valid at every index.

## O29. Change-only readout and compression

Recording the set of repeats (positions where the step does not change) gives the exact identity

    s_R=(d₁+d_R)/2 + Σ_{2≤r≤R, d_r=d_{r−1}} d_r.

The orientation at r is (−1)^(r−1−number of repeats through r) since d₁=1. The 1024-site check had 86 repeats with signed sum zero. Even if the initial orientation were unavailable, the two one-sided O27 limits coincide and swapping them makes no difference. Alternatively retain one trit per four steps, (s_{4j}−s_{4j−4})/2. It is the half-sum of the four steps, and recovers every fourth endpoint exactly. On intervening sites the endpoint error is at most three.

More generally take fixed block length h for a record through R. For each complete block store the displacement in its allowed parity alphabet of size at most floor(h/2)+3. The decoded prefix position S_r at the last completed endpoint through r satisfies |S_r−s_r|≤h. Thus O26 and O27 apply with A_ε replaced by

    Σ_{r≤R} max(0,εS_r)/r + h(1+log R).

This costs O((R/h)log(2h)) stored bits and preserves the exact exponent for h=R^o(1). A terminal partial block can be discarded. All these are deterministic readout claims.

## O30. Extracting any one pole with a positive majorant

The theta identity gives a local version independent of the pole-count argument. Fix an ordinary zero ρ=1/2+δ+iγ with δ≥0 and put z=ρ−1/2, g=K*f. Define

    K_ρ(v)= exp(zv) ∫_v^∞ exp(−zw) K(w) dw.

The transform of K at z is ξ(1/2+z): for Re s>1 integrate the two derivatives against exp(sv) and use the Gaussian integral, then continue by the double-exponential decay. Evenness removes the sign choice. Thus the integral may also be taken as minus the integral from −∞ to v. This holds for multiple zeros as well. For v≥0 and h≥0,

    K(v+h)/K(v) ≤ (1−3/(2π))^−1 exp((9/2)h−π(exp(2h)−1)).

This follows termwise from O25. Using the integral on the nearer tail and evenness gives |K_ρ|≤2K, since integrating the displayed bound times exp(h/2) costs at most (1−3/(2π))^−1/(2π−5)<2.

Differentiate the convolution to obtain

    (f*K_ρ)(t) = −exp(zt) ∫_{−∞}^t exp(−zu)g(u)du
               = −C_ρ exp(zt)+O(exp(−t/2)),  t≥0,
    C_ρ=(ρ−1)π^(−ρ/2)Γ(ρ/2)/2.

The condition at −∞ follows from the rapid left kernel tail and f=0 on negative arguments. The constant follows by inserting O25 or the gamma integral. There is no inverse derivative of ζ or gap to another zero in this formula. It implies

    ∫ max(0,±f(u)) K(t−u) du ≥ |C_ρ| exp(δt)/4 − O(exp(−t/2))

for each sign. In particular this is nontrivial even for a fixed critical zero. Restricting to |u−t|≤(log t)/2 for large t loses only O(exp(−t)) by the tail calculation of O26 on the two sides. The unsmoothed summatory function therefore has signed excursions of order x^(Re ρ) in the normalized sense on each such log window. More precisely some u in it satisfies ±M(exp u)/exp(u/2)≫_ρ exp(δt).

## O31. Removing the exponential height penalty

The local result can have polynomial rather than exponential dependence on the zero height. Put T=3+|γ|, α=−sgn(γ)(π/4−1/T), a=cos(2α), D=log(1/a)/2. Then 1/T≤a≤2/T. For either sign and t≥2,

    ∫_{|u−t|≤D+1+(log t)/2} max(0,±f(u)) du
      ≫ exp(δt) T^(−7/4+δ/2)/log T − O(log T).

Here the notation means the integral is bounded below by a positive absolute multiple of the first term minus an absolute multiple of log T.

Both Gaussian kernels extend analytically to |Im v|<π/4 by locally uniform convergence, reflection and use of the primitive in O30 along horizontal lines. Moving the line at infinity is allowed since the tails remain double exponential on closed substrips. The convolution at t+iα equals the continued right side in O30. Writing the remainder as an integral from t+iα horizontally to infinity bounds it by O(exp(−t/2)) uniformly because g is explicit and |exp(−π exp(−2w))|≤1 in this strip. Stirling's formula on the fixed real strip gives

    |C_ρ exp(izα)| ≍ T^((1+Re ρ)/2) = T^(3/4+δ/2).

For the majorant take v≥0 first and use reflection for v≤0. In the series for |K(v+iα)| replace y by y'=ay=πn² exp(2(v−D)). This gives an upper bound

    a^(−9/4) exp((v−D)/2) Σ (4y'²+6y') exp(−y').

For v≥D this is O(T^(9/4) K(v−D)). For 0≤v≤D it is O(T^(9/4) exp((D−v)/2)), by comparison with a Gaussian sum at spacing exp(v−D). In the horizontal primitive use the nearer tail and the multiplier exp(h/2) for distance h. Outside [−D,D] the O30 ratio estimate applies. Inside, integrating the last bound over |v| to D and adding the outer tail costs O(T^(9/4)(1+D) exp((D−|v|)/2)). Altogether

    |K_ρ(v+iα)| ≪ T^(5/2) log T · P_D(v),
    P_D(v)=∫_{−D−1}^{D+1} K(v−w)dw.

Indeed P_D dominates a positive constant on the central interval, and outside it dominates a fixed multiple of K(|v|−D). For the latter integrate over shifts from D to D+1 on the positive side, using compact positivity for distances ≤2 and monotonicity beyond one from the Gaussian series. Reflection covers the other side.

Thus the absolute mass against P_D has the lower bound indicated. Its signed mass is bounded by O(1+D) by O25, giving the same order separately for each positive part up to the additive loss. Finally P_D≤1/2 and the discarded tails after the stated restriction cost O(1+D) for t≥2 when D≤t. To see this on the right one must include the center shift in the O26 tail bound: exp((t+D+1)/2) times O(t^(3/2)exp(−πt)) is bounded. The left tail is smaller. If D>t the right side of the claimed inequality is already nonpositive after adjusting its absolute constants.

The same localized bound holds up to fixed factors and additive O(log(Tt)) for the harmonic sum of max(0,±s_r)/r over the square cells intersecting this window, by O26. This combines polynomial height cost, arbitrary multiplicities and localization at a prescribed scale. It uses only the real SAM binary decoder and the theta identity in addition to the specified zero in the implication.

## O32. A positive causal weight comparable to one after normalization

The local theta kernel has a causal counterpart. See TWO T33–34 for arbitrary adaptive counts. For the ordinary inverse alone the following elementary specialization gives explicit constants and works at the endpoint weight 1/2. For v≥0 let x=exp v, N=floor x, and define

    k₀(v)=N−Σ_{m≤x}log(x/m),
    k₁(v)=2N−√x Σ_{m≤x}m^(−1/2).

Both vanish before zero. We have

    1−log 2 ≤ k₀(v) ≤ 1+v,
    3−2√2 ≤ exp(−v/2)k₁(v) ≤ 2.

For k₀ each prejump minimum increases by 1−N log(1+1/N)>0 and the upper bound follows by integrating log(x/u) from 1 to x. For k₁ bound the reciprocal square-root sum between 2(√(N+1)−1) and 2√N−1. Then √N−N/√x≤1−1/√2 for N≥1 (or use N/(√N√(N+1)(√(N+1)+√N))≤1−1/√2). This gives the stated lower bound.

Let m(t)=M(exp t), zero on negative t. Direct divisor cancellation gives the identities

    k₀*m=t−t²/2,       k₁*m=2(1+t−exp(t/2))    for t≥0.

Indeed k₀,k₁ sum respectively 1−u and 2−exp(u/2) on u=v−log n≥0. Convolution with m reduces the counting measure on log integers to the unit step. Hence, with I_±(t)=∫₀^t max(0,±f(v))dv,

    (3−2√2)(I₊+I₋) ≤ 4 min(I₊,I₋)+2.

The signed convolution against exp(−v/2)k₁ has modulus at most two. This compares both signs through the exact endpoint, with no lost observations. In O27 one may now take Y=L and H=(4(6A_ε(R)+5L)+2)/(3−2√2). The theta version additionally localizes on both sides of an arbitrary center.

## O33. Improving the height exponent by a partial-sum estimate

For every zero ρ=β+iγ with β≥1/2, T=3+|γ|, and either sign,

    1+I_±(log X) ≫ X^(β−1/2)/(T^(7/6) log T),     X≥1.

This uses no local inverse near the zero. The key is to take the signed response from k₀ but compare signs using k₁. Define

    L_ρ(v)=exp(ρv)∫_v^∞ exp(−ρw) k₀(w)dw,     v≥0.

Its value at zero vanishes since the Laplace transform of k₀ is (s−1)ζ(s)/s², initially on Re s>1 and then by convergence on Re s>0. Thus the negative initial integral gives the same formula. Integrating the terms of k₀ directly with x=exp v gives

    L_ρ(v)=k₀(v)/ρ + {x}/ρ² − x^ρ(ρ−1) R(x)/ρ²,
    R(x)=Σ_{m≤x} m^−ρ − x^(1−ρ)/(1−ρ).

The needed elementary uniform estimate is

    sup_{x≥1} x^(β−1/2)|R(x)| ≪ T^(1/6) log T.

Here are details. For x≥T the Euler tail gives R(x)=O(x^−β) at a zero. In the fractional-part remainder subtract 1/2 and expand in Fourier modes of coefficients O(1/|k|). Against u^(−β−1) the phases 2πku−γ log u have monotone derivative of magnitude ≫|k|. Integration by parts costs O(x^(−β−1)/|k|), summable with those coefficients even after multiplication by ρ since x≥T. One can use Abel damping before taking the Fourier limit. Boundary terms cost O(x^−β).

For x<T subtract the formula at T. The difference of the integral main terms costs O(T^−β). Split the intervening sum dyadically. On every subinterval of [N,2N], N≤T, the sum of exp(−iγ log n) is O(√N T^(1/6)). Below T^(1/3) count terms. Above T^(2/3) use the second derivative bound O(√T+N/√T). For clarity the second derivative test for |φ''| comparable to λ costs O(N√λ+1/√λ): for λ<1 split the derivative at distances √λ from multiples of 2π, count the near intervals by monotonicity and use summation by parts on the others via (exp(i(φ(n+1)−φ(n)))−1)^−1, whose variation there is O(1/√λ). At λ bounded away from zero counting suffices. In the middle range use H=floor(N/T^(1/3)) shifts. Squaring the sum of shifts by Cauchy with zero extension bounds the original square by

    O(N²/H + (N/H)Σ_{h≤H} [N√(hT/N³)+√(N³/(hT))]).

The differenced phase has second derivative comparable to hT/N³. This bound is O(N T^(1/3)+N² T^(−1/3))=O(N T^(1/3)). Partial summation for n^−β gives the claim since x^(β−1/2)N^(1/2−β)≤1 for blocks starting at N≥x.

Consequently sup exp(−v/2)|L_ρ(v)|≪T^(−5/6)log T. On the other hand the differential identity L_ρ′=ρL_ρ−k₀ with zero initial value gives

    (L_ρ*m)(t)=−exp(ρt)∫₀^t exp(−ρu)(u−u²/2)du.

The full integral is (ρ−1)/ρ³ of modulus ≫T^−2. The tail times exp(βt) is O((1+t²)/T) by integration by parts. Divide by exp(t/2). Comparing the supremum estimate to this response yields

    X^(β−1/2) ≪ T^(7/6)log T · (I₊+I₋) + T

at t=log X. Apply O32. In binary terms the same lower estimate applies to 1+log R+A_ε(R) with X=R². This improves the height power in the elementary finite detector, at the cost of implicit constants from the exponential sums.

## O34. The height cost follows the observed edge

A complementary bound improves O33 for zeros near the line. For either sign, every ε>0, X≥2, and any ordinary zero with real part 1/2+δ≥1/2, T=3+|γ|,

    X^δ ≪_ε (1+I_±(log X)) T^(1+δ/2+ε).

The smaller of this and O33 applies. No assumption on zeros beyond the supplied height is used. The recursion below permits a fixed number of auxiliary doublings, depending only on ε.

Let d(R) denote the maximum of zero and β−1/2 through absolute height R, L=log X and H=1+I₊(L)+I₋(L). We first show uniformly for R≥10,

    d(R)L ≤ log H + (1+d(2R)/2+η)log R + C_η.             (34)

For details on the local growth input write b=1/2+d(2R). For small fixed η>0 one has

    |ζ(1/2+it)| ≪_η R^((b−1/2)/2+η)    for |t|≤3R/2.

To see this take h=η/2, consider first t≥10 and use a disk about 2+it of radius 2−b−h/4. For t≤1.8R and R sufficiently large it avoids poles and zeros. On the disk the real part of an analytic logarithm of ζ is bounded above by O(log R) by the fractional-part integral, and the center branch is bounded by the Euler product. Borel–Carathéodory gives an O_h(log R) bound on the log modulus of the branch in the sense |log ζ| on radius 2−b−h/2. Three circles with inner radius 1/2 and intermediate radius 2−b−h gives |log ζ|≪_h(log R)^(1−c_h), c_h>0 independent of b. Hence |ζ|≪_h R^(h/2) on σ=b+h. The functional equation gives O_h(R^(b+h−1/2+h/2)) on σ=1−b−h. Interpolate at 1/2 using the analytic function (s−1)ζ(s)/(s+2) multiplied by exp((s−it)²) on the rectangle with heights ±1.7R. Bounded low heights on the sides present no pole after this multiplication, and the horizontal bounds are exponentially small by polynomial growth. Dividing by the exponential of the linear interpolation of the logarithmic side bounds gives the stated estimate. The negative heights follow by conjugation.

For a zero with |γ|≤R maximizing d(R)>0, repeat the O27 residual with Y=L and instead use the multiplier

    (s−1)/(s+1) · (2/(2+s−iγ))^8

on sζ(s)I(s)−1, where I(s) denotes the truncated transform. The multiplier is bounded below in modulus at the chosen zero. On the critical boundary |I(s)|≤H, and the local bound gives O_η(H R^(1+d(2R)/2+η)). Above absolute height 3R/2 the eighth power absorbs the elementary polynomial bound, since |t−γ|≥|t|/3. At the right edge D≥2 the tail estimate gives O(R exp(−(D−1)L)), uniformly in D by the eighth power. Let D grow as before. This establishes (34), trivially true also for d(R)=0.

Set r=log T. If L≤2r the assertion follows from δ≤1/2. Otherwise iterate (34) at R=T,2T,…,2^(k−1)T for a fixed k. Writing B=log H+(1+η)r, each step is

    d(2^i T)L ≤ B + (r/2)d(2^(i+1) T) + O_{η,k}(1).

The ratio r/(2L) is below 1/4. After k steps the final remainder is at most (r/4)4^(1−k). Multiply by 1−r/(2L), choose k large and η small in terms of ε, and use d(T)≥δ. Bounded T are included by taking the starting height max(T,10), changing constants only. Finally H≪1+I_± by O32. This gives the claim. Equivalently one may use (X/√T)^δ on the left at height cost T^(1+ε).

## O35. A positive transfer for the completed pair history

In volume 04 pp25–26 §§5–6 take **any complete pairing** of primes ≥5. It may be chosen anew at each observation X. Write M₆ for M restricted to integers coprime to six, M_P for the paired summatory function and

    D(s)=∏_{(p,q)} (1−R_{pq}(s))^−1,
    R_{pq}(s)=1/[(p^s−1)(q^s−1)].

All coefficients D(n) are nonnegative. Equation (10) gives M₆(x)=Σ D(n) M_P(x/n), while M=(1−D₂)(1−D₃)M₆ in dilation notation. Separating the two unpaired primes permits transfer of positive or negative parts without subtracting a potentially large contribution of the other sign.

For a≥0 define the mass through log scale a,

    V(a)=Σ_{log n≤a} D(n)/√n,    S(a)=Σ_{pq≤exp a} 1/√(pq).

Uniformly over every such pairing,

    V(a) ≍ exp S(a) ≪ √(1+a),
    Σ_{a≤log n≤a+1} D(n)/√n ≪ (1+a)^−1/2.

Indeed the product restricted to pairs through exp a has log mass S(a)+O(1) since R_{pq}(1/2)−1/√(pq)≪p^−3/2 for p<q, and the squares are summable. Use 1/√(pq)≤(1/p+1/q)/2 and volume 04 §6's harmonic bound. For the reverse comparison, the leading-packet mass on a unit log interval [v,v+1] is O(1/(1+v)), as every pair there uses a distinct smaller prime ≤exp((v+1)/2), and π(y)≪y/log y by the O20 Chebyshev estimate. The log moment of all nonleading packets in log D at weight 1/2 is finite uniformly. For instance the total contribution per p<q is O((log p)p^−3/2) by expanding R and its powers, with geometric tails bounded away from one. Here (log q)/√q≪(log p)/√p for q>p. In the product restricted to pq≤exp b, the mean log index after normalizing the weights equals the log moment of its log series, hence ≤C(1+b). Choose b a sufficiently small fixed fraction of large a. By Markov at least half the mass is through exp a, and S(a)−S(b)=O(1) by the unit-interval bound. Bounded a use D(1)=1.

For the second assertion, write ℓ for the coefficients of −D'/D. The same estimates bound their absolute mass at weight 1/2 by a constant per unit log interval. Since (log n)D(n)=(D*ℓ)(n), the local mass for a≥1 is O(V(a+1)/a), as claimed. In particular for 0<η≤1,

    sup_{w≥0} Σ_{log n≤w} D(n)n^(−1/2) exp(−η(w−log n)) ≪ η^−1/2.

Group backwards into intervals of length 1/η. Each has mass O(η^−1/2) by summing the decreasing envelope. This bound controls the one-sided transfer at a chosen time, with no X factor.

## O36. A short correction at the missing primes

Put A₆(x)=#{m≤x:(m,6)=1} and for 0<b<1 set

    W_b(x)=[x^−b A₆(x)−(1−b)Σ_{m≤x,(m,6)=1}m^−b]/b,

zero for x<1. For all b sufficiently close to 1/2 the function W_b(x)+W_b(x/2)/2 is bounded above and below by fixed positive constants on x≥1.

At b=1/2 use W=2A₆(x)/√x−Σ m^−1/2. Between integer points W(x)+W(x/2)/2 decreases, with only upward jumps. The local rational check coprime.py, coprime.log lower-bounds every left limit at 2..2049 by scaled integer square roots. The least lower bound in millionths is 19402 at 10 from the left, next 26882 at 5 from the left. A preliminary interactive rough check passed a float to range and stopped before computing the minima. The retained check uses only integer operations.

For x≥1 write A₆(x)=x/3+E(x), |E|≤2/3 by the period. Then

    W_b(x)=1/3+E(x)x^−b−(1−b)∫₁ˣ E(y)y^(−b−1)dy.

Thus W_{1/2}(x) differs from its limit by ≤4/(3√x). Its limit is −(1−2^−1/2)(1−3^−1/2)ζ(1/2), by partial summation and continuation. The alternating series gives −ζ(1/2)≥(1−1/√2)/(√2−1), giving the required positive lower bound at and beyond 1024 for W alone. This covers x≥2048 in the shifted sum. Uniform continuity in b follows from the integral expression by differentiating it on [1/3,2/3], where x^−b log x and the differentiated integral are uniformly bounded.

For m₆(t)=M₆(exp t) put k_b(t)=exp(bt) W_b(exp t) on t≥0. Then

    k_b*m₆ = t/b − (1−b)(exp(bt)−1)/b².

This is the O32 cancellation restricted to integers coprime to six, with each term in k_b equal to [1−(1−b)exp(bu)]/b after its log delay. Add 2^(b−1) times the translate by log 2 to k_b and normalize by exp(−t/2). The kernel becomes comparable to exp(−ηt), η=1/2−b≥0 small. Its signed response against f₆(t)=exp(−t/2)m₆(t) is bounded by an absolute constant by the displayed identity. Therefore at every t,

    ∫₀^t exp(−η(t−u)) |f₆(u)|du
       ≪ 1+∫₀^t exp(−η(t−u)) max(0,±f₆(u))du

for either choice. At η=0 this already transfers O34 to either paired sign with loss V(t).

## O37. Paired one-sign detector with no record-length penalty

Write I_{P,±}(t)=∫₀^t max(0,±exp(−u/2)M_P(exp u))du. For every pair history of O35, every ordinary zero with β≥1/2 and T=3+|γ|,

    X^(β−1/2) ≪ T^(7/6)(log T)^(3/2) (1+I_{P,±}(log X)).

In O33 take η=c/log T with a sufficiently small absolute c>0 for O36. Then

    sup_{v≥0} exp((η−1/2)v)|L_ρ(v)| ≪ T^−(5/6) log T.

For v≤log T the extra factor is bounded. For larger v use R(x)=O(x^−β) and k₀(v)≤1+v in O33. The lower response in O33 therefore holds with the mass replaced by the exponentially weighted absolute mass of f at time log X. Removing primes 2 and 3 bounds this by a constant times the corresponding mass of |f₆| by the four dilations. Use O36 to keep only the selected sign. Since D(n)≥0,

    max(0,±f₆(u)) ≤ Σ D(n)/√n · max(0,±f_P(u−log n)).

Here f_P is the normalized paired history, zero on negative times. Interchange integral and sum and apply the last bound of O35. This costs O(√log T), giving the claim. All constants are independent of the pairing, including any dependence of the pairing on X.

With the paired s_r from volume 04 §11 and X=R² this replaces 1+I_{P,±} on the right by 1+log R+Σ max(0,±s_r)/r. In particular each paired one-sided harmonic mass plus one has exact exponent 2Θ−1, uniformly even with fresh pairing. For the upper bound apply (10) at exponent Θ+ε to the Mertens estimate, using the uniform absolute convergence there of both correction series. For the lower bound choose one fixed off-line zero at a time and take β up to Θ. At Θ=1/2 the added unit suffices. The unpaired-prime convention in §5 is material to this derivation.

## O38. Nearly logarithmic mass for both signs at the critical edge

For any ε>0, all sufficiently large X, either sign and **every complete pairing** of the primes from five onward,

    I_{P,±}(log X) ≫_ε (log X)^(1−ε).

In fact an off-line zero gives the stronger power law lower bound O37. The remaining case is RH, assumed in O39–41. The principle is that a pairing can align many products at a single ordinate but cannot align them all along a large finite set of distinct ordinates. The argument works even if the pairing depends on X. No separation estimate uniform in height is used.

First transfer absolute to signed mass. The signed convolution of f_P with the positive kernel

    B_P(v)=Σ_{log d≤v} D(d)d^(−1/2)
           [W(exp(v−log d)) + W(exp(v−log d)/2)/2]

is bounded by an absolute constant by O35–36. Its weights lie between cV(v) and CV(v) on v≥0. For any fixed 0<λ<1, V(λt)≍_λ V(t) by the unit shell estimate of O35. Thus

    ∫₀^(λt) |f_P(u)|du ≪_λ 1+min(I_{P,+}(t), I_{P,−}(t)).

Indeed integrate the positive and negative parts at the single endpoint t against B_P(t−u). Either part determines the total up to a bounded additive error in the weighted integral. The earlier interval retains a fixed proportion of the maximum weight. It suffices to lower-bound the absolute integral at half-length.

## O39. Simultaneous resistance to phase cancellation

Let L be a large log length. For each ε>0 there exists a finite list of distinct positive critical ordinates, independent of L and the pairing, such that for at least one of them

    |D(1/2+1/L+iγ)| ≤ L^ε.

The D here is the positive inverse correction of O35. First, arbitrarily large finite lists of N distinct ordinates through T can be taken with N/T as large as desired. Under RH, the multiplicity at height t is o(log t): center a disk at 1/2+h+it for fixed small h. The center log modulus is o_h(log t) in absolute value by the log argument in O34 with b=1/2. On radius 2h it is bounded above by O(h log t)+o_h(log t) from the functional equation and interpolation from 1/2±3h. Jensen on the two radii h and 2h bounds the multiplicity by O(h log t)+o_h(log t). Then let h decrease. If the distinct count were O(T), the total count would be o(T log T). This contradicts the completed product at real 1/2+a, where

    Σ_ρ a/(a²+γ²) = ξ'(1/2+a)/ξ(1/2+a) ∼ (log a)/2.

The identity uses the even centered product, and dyadic summation gives o(log a) under that putative count.

Now use the expansion, uniform in the chosen pairing,

    log|D(1/2+1/L+iγ)| =
        Re Σ_{p<q paired} (pq)^(−1/2−1/L−iγ)+O(1).

For one ordinate there is already a strict saving compared with the coefficient 1/2 of log L: for a=p^(−1/2−1/L−iγ), b=q^(−1/2−1/L−iγ),

    2 Re(ab)=|a|²+|b|²−|a−conj b|².

The curve r↦r^(1+iγ/(1/2+1/L)) is Lipschitz with constant ≤√(1+4γ²), so 2|Im a|≤(1+√(1+4γ²))|a−conj b| and likewise for b. Summed squared imaginary parts over all primes from five onward are (log L)/2+O_γ(1) by the Euler logarithm at 1+2/L and 1+2/L+2iγ. Thus a fixed positive saving is forced. The following averaging improves the coefficient to arbitrarily small ε.

Write P(u)=Σ_{j=1}^N exp(−iγ_j u). Fix a spacing cutoff H≥1. The pairs with log(q/p)>H contribute in absolute value to the average at most exp(−H/2)(log L+O(1)). The remaining contribution is bounded above by

    N^−1 Σ_p p^(−1−2/L) sup_{0≤v≤H}|P(2log p+v)|.

For fixed v the weighted sum of the squares is N log L+O_T(1), uniformly in v. Indeed each cross frequency is nonzero and its prime sum is bounded by the Euler logarithm at 1+2/L+iτ, since ζ has no zero on that boundary and the higher powers converge absolutely. Likewise the derivative costs ≤T² N log L+O_T(1). For each p bound the supremum squared by the initial square plus twice the integral of |P P'|. Cauchy in the harmonic prime weights and then in the outer sum gives the displayed expression at most

    [√((1+2HT)/N)+o_T(1)] log L.

First take H large, then a fixed list with sufficiently large N/T. The average of the log moduli is ≤ε log L for large L. This gives the desired choice without assuming any independence of zero ordinates.

## O40. A smooth pulse on the actual prefix

The selection in O39 controls a full smooth convolution, without an assumption about truncating a conditionally convergent series. Uniformly in real τ,

    |D(1/2+1/L+iγ+iτ)| ≪ |D(1/2+1/L+iγ)| (1+L|τ|)^C

for an absolute C. In the log expansion the nonleading terms cost O(1). Each unit interval [v,v+1] of leading terms costs O(exp(−v/L) min(2,(v+1)|τ|)/(1+v)) in the difference, by O35. Summing gives O(1+log(1+L|τ|)). Exponentiate.

Choose any fixed nonnegative smooth function w compactly supported in (1/4,3/4) with integral one, extended by zero. Then uniformly over 0≤u≤L,

    |Σ D(d)d^(−1/2−iγ) w((u+log d)/L)| ≪_w L^ε.

To verify this, Fourier invert exp(v)w(v) at v=(u+log d)/L. The extra factor exp(−u/L)d^(−1/L) supplies absolute convergence, and the transform decays faster than the fixed polynomial in the preceding bound. Fubini is justified for each L. This avoids a loss of V(L) in the selected frequency.

## O41. Extracting the linear response

For a selected zero ρ=1/2+iγ let h_ρ(v)=exp(−v/2)L_ρ(v) for v≥0, zero otherwise. This is integrable by O33, or directly by the linear bound on k₀. The exact response from O33 gives

    ∫₀^L w(t/L)exp(−iγt)(h_ρ*f)(t)dt
        = −L (ρ−1)/ρ³ + O_ρ(1).

The modulus is ≫L uniformly over the fixed finite list. Now f=(I−2^−1/2 shift_{log 2})(I−3^−1/2 shift_{log 3})f₆, where a shift replaces the argument by that argument minus its delay. Substitute f₆=Σ D(d)d^−1/2 shift_{log d} f_P. After interchanging the causal convolutions, O40 bounds the inner pulse by O(L^ε) for each nonnegative total of the other delays (it vanishes past L). The two finite differences cost a constant and h_ρ costs its finite integral norm. Thus

    L ≪ L^ε ∫₀^L |f_P(u)|du.

Taking L=(log X)/2 in O38 gives the asserted signed result. By Cauchy each signed part separately contributes ≫_ε(log X)^(1−ε) to the paired energy of volume 04 §7, after replacing ε by ε/2 in the first-moment bound. This is a lower bound at the critical exponent even with fresh choices of the matching. The additive unit-size error of the binary decoder alone would mask this nearly logarithmic scale, so this last bound concerns the unrounded paired history.

## O42. One fixed pairing that amplifies both signs

There exists a **single complete matching** of the primes from five onward such that as L=log X tends to infinity,

    I_{P,±}(L) ≥ L^(3/2−o(1)),
    ∫₁ˣ max(0,±M_P(y))² dy/y² ≥ L^(2−o(1)).

Both signs hold simultaneously at every sufficiently late scale. No RH hypothesis is needed for the existence theorem. If RH fails, any pairing works by O37 and Cauchy. The construction below handles RH, where the effect is at the critical exponent. The lower bounds there would be sharp in log powers under the additional ordinary bound E_X(M)≤L^(1+o(1)), by (12) of volume 04. That additional estimate is used only for this upper comparison.

### Design in log-prime coordinates

Under RH select positive ordinates γ_j→∞ with γ_{j+1}/γ_j→∞. They need no arithmetic independence or spacing condition other than the selected ratios. Select increasing stage boundaries v_j with v_{j+1}/v_j→∞, chosen after the ordinates, satisfying log γ_{j+1}=o(v_j). Enlarge each boundary as needed for the fixed-resolution prime counts below. Stage j consists of v_j≤log log p<v_{j+1}. At that stage pair almost all primes harmonically so that for both γ=γ_j and γ_{j+1},

    log(q/p)=o(1),    γ log(pq)=π mod 2π + o(1).

Here the latter notation means distance to π+2πℤ tends to zero, and the small errors are uniform on the matched portion of each stage.

In detail write A=γ_j, B=γ_{j+1}, and use t=log p. Take complete cells [kπ/A,(k+1)π/A) in the stage. Their endpoint sum is an odd multiple of π/A. Trim each cell on one end by at most 2π/B so that the new endpoint sum is exactly an odd multiple of π/B. Split the trimmed cell into an even number of equal bins by taking twice the ceiling of jB times its length. Pair the first bin with the last, the second with the penultimate and so forth, matching arbitrarily up to the smaller count. Every matched sum of t values differs from the new endpoint sum by at most one bin width. Thus the two errors in angle are O(A/B+1/j) and O(1/j).

Here are details ensuring uniform coverage. At each fixed stage resolution, the bin widths are bounded below by a positive constant times 1/(jB). For any fixed positive lower width the prime number theorem gives counts (1+o(1))∫ e^t dt/t uniformly on such intervals of bounded length as their left endpoint tends to infinity. Choose the threshold exp(v_j) so that relative error is ≤1/j. The trimmed piece can be bounded by a full width 2π/B even when shorter. Matched bins have equal length and their t values differ by ≤π/A. Thus the relative count and harmonic mass lost per full cell are O(1/j+A/B+1/A). Partial cells at a stage boundary or a terminal truncation lose O(1) harmonic mass in total per boundary. Use all ordinary primes left over in any disjoint pairing of the unused set. To ensure an infinite even supply one may leave a complete cell unused at the beginning of every stage. This adds only the same boundary cost. These prescriptions define one fixed pairing, including across partial observation cutoffs.

### Using two overlapping stages

At any large L with v_j≤log L<v_{j+1}, use γ=γ_j. All good pairs in stages j−1 and j are aligned at that frequency. Primes from earlier stages have total harmonic mass O(v_{j−1}+1)=o(log L). The bad portions through log p≤L, including boundary cells, have harmonic mass o(log L) by the preceding estimates. In particular the good matched primes, counting both members, have mass (1+o(1))log L. This uses Σ_{p≤x}1/p∼log log x from the prime number theorem. Cutting at the last complete cell avoids any unmatched member at the cutoff.

It follows that

    log |D(1/2+1/L+iγ_j)| = −(1/2+o(1))log L.

Indeed the good pairs contribute −(1+o(1))(1/p+1/q)/2 before the real tilt. Inserting the tilt costs O(1) through that cutoff by Σ_{p≤exp L} log p/p≪L. All other contributions are o(log L) by the arithmetic-geometric mean bound on each pair, since the weighted prime tail Σ_{log p>L} p^(−1−2/L) is bounded uniformly. The nonleading terms of log D cost O(1) as before.

The O40 pulse estimate therefore has upper bound L^(−1/2+o(1)). Its constants are uniform in the center frequency by the absolute log difference estimate there. In O41 the response is ≫ L/(3+γ_j)² with a bounded additive error by O33. The integral norm of h_ρ is bounded uniformly from its tail definition and k₀≤1+v. Since γ_j=L^o(1), the absolute integral through L is ≥L^(3/2−o(1)). O38 at observation length 2L transfers this to both signs. The construction covers every sufficiently large L and Cauchy gives the squared estimate. No single finite-height choice would justify the limiting coefficient 1/2 here. The two-stage overlap makes the frequency change possible while retaining the harmonic mass accumulated before the change.

## O43. Consequence for the original one-bit stream

For the pairing in O42 use the square clock with M_P in §11. Its additive O(1) error on the normalized scale integrates to O(log R), now smaller than the signal. Therefore

    Σ_{r≤R} max(0,±s_r)/r ≥ (log R)^(3/2−o(1)),
    Σ_{r≤R} max(0,±s_r)²/r ≥ (log R)^(2−o(1)).

In particular the decoded walk has excursions of both signs at least (log R)^(1/2−o(1)) through R. These are unconditional existence statements for a completed pairing under the supplied sign rule. They do not assert this lower rate for the predetermined consecutive pairing.

## O44. Conditional complementary construction by contraction

Suppose the ordinary normalized history f on t≥0 is approximable by finite trigonometric sums in the seminorm

    ||u||_B = limsup_{L→∞} (L^−1 ∫₀^L |u(t)|²dt)^(1/2).

This is an additional mean-square almost-periodicity hypothesis. Under it there exists one fixed complete pairing with E_X(M_P)=o(log X). In combination with O38 the energy then has log power one while its ratio to log X tends to zero. Under the same hypothesis the O42 pairing has exact log power two, since the hypothesis implies E_X(M)=O(log X). The little-oh construction below uses the approximation hypothesis and is not inferred from RH alone.

For causal translations with absolutely summable coefficients, both the seminorm and each prefix root mean square are enlarged by at most the absolute sum. A finite exponential of frequency γ is multiplied in the seminorm by the corresponding frequency multiplier: restricting a causal shift to its actual starting time changes only a finite initial interval for a fixed shift, and the translation series can be approximated in norm by a finite sum. Thus the normalized f₆, obtained from f by two absolutely summable geometric series of delays, also has the stated approximation property.

For any finite frequency list, find arbitrarily large primes that can be matched in disjoint pairs with both members satisfying |exp(−iγ log p)−1|<.01 for every listed γ, and with total available mass Σ1/√(pq) divergent. Indeed simultaneous recurrences of the finite phase vector have bounded gaps in log scale by compactness of its orbit closure. By continuity use disjoint intervals of a fixed small length within these returns, at positive lower density along the log axis. Each such interval near t has ≫exp(t)/t primes by the prime number theorem. Pair arbitrarily inside each interval, discarding at most one. The divergent harmonic total persists if one first reserves an infinite sequence of primes with convergent reciprocal sum.

Start with f₆. At stage j approximate the current normalized function u by a trigonometric sum P with ||u−P||_B≤2^(−j−10). Choose a finite fresh block of the preceding pairs so that

    2≤Σ R_{pq}(1/2)≤2.1.

All primes can be arbitrarily large. The corresponding product of (1−R_{pq}) has absolute coefficient norm at weight 1/2 at most exp(2.1), and its modulus at each selected frequency is less than 1/4. Indeed the leading terms have real parts ≥.97 times their critical magnitudes, and the higher terms and squared errors can be made arbitrarily small on the entire block by starting sufficiently late. Orthogonality of distinct exponentials in the seminorm now gives ||u_new||_B≤||u||_B/4+2^−j. Thus the successive seminorms tend to zero.

Before choosing the next block, place its first possible delay beyond the point where every later prefix root mean square for the current function is at most its seminorm plus 2^−j. Between that activation and the next one, at most exp(2.1) multiplies this upper bound. This establishes convergence of the actual prefix root mean squares to zero for the infinite selected set. Finally pair every remaining prime by repeatedly taking the least unused and a partner so far away that the corresponding R_{pq}(1/2)≤2^−j at the jth added pair. The reserved supply makes this possible. The additional convolution has bounded absolute sum and preserves convergence to zero.

Thus under the stated hypothesis a uniform lower bound by a fixed positive multiple of log X over **all** complete matchings would fail. A prescribed pairing can still have such a bound.

## O45. Continuous range of log powers

Choose 0≤a≤1. In O42 keep a fraction a of each matched bin pair, rounded down in count. In each cell reserve the rest for the distant-partner rule of O44. If necessary leave one entire cell unused per stage to guarantee an infinite reservoir. The omitted rounding cost is negligible since v_j can ensure at least j² primes in every bin. The new matching has

    S(log X)=(a/2+o(1))log log X.

Indeed bin harmonic weights differ within a cell by a factor 1+o(1), and the relevant cutoff pq≤X changes the near-prime endpoint from X to approximately √X, costing only O(1) harmonic mass. Distant partners have bounded total mass. Thus the O42 selected log modulus is now (−a/2+o(1))log L, and

    I_{P,±}(L) ≥ L^(1+a/2−o(1)),   E_{P,±}(X) ≥ L^(1+a−o(1)),

where E_{P,±} denotes just the corresponding sign's integral. Off RH use O37. Under E_X(M)≤L^(1+o(1)), the coefficient cost for the forward paired convolution is ≤C exp S(L) by expanding (10) and the O35 estimates. Hence the bounds are sharp in exponent for every a under this additional assumption. For a>0 the one-bit signed harmonic bounds also carry over at the same exponents by the argument of O43. At a=0 these conclusions about the bits would require control of the decoder error at its own scale.

## O46. Finite pair design at two frequencies

Test the phase mechanism separately from accumulated energy. The input heights are the two rational centers in FOUR F35–37, 14.13472514173469379047 and 21.02203963877155499264. The following numbers concern the rational centers themselves. Partition primes from either 5 or 101 upward by the integer part of

    slope · log p + phase/4,

with slopes 9/2 and 669/100 and phases 0,1,2,3. The log used to define the cells is exactly the 20-term doubled atanh range reduction of O2. In each cell pair in reverse rank order, leaving any central singleton unused. Phase 0 aims at an odd multiple of π in the sum angle, phase 2 at an even multiple. The two slopes approximate the respective heights divided by π. The cutoff is X=2²⁶. Include primes through 2√X when forming the cells, keeping pairs with pq≤X. The unused primes through X may be matched with distinct larger partners beyond X, so the inputs are restrictions of completed histories. The single and consecutive rows are controls with no active pairs and with consecutive pairing from five respectively. These are local comparisons, not declared engine controls.

The frequency readout is the modulus of ∏(1−R_{pq}(1/2+it)) over the active pairs, relative to the singleton signal. Entries below are rounded downward at eight decimal places. The other columns are the two energy integrals through X, omitting the additive one, rounded to six places.

|start, slope, phase|first modulus|second modulus|positive energy|negative energy|
|---|---:|---:|---:|---:|
|single|1.00000000|1.00000000|0.801892|14.418631|
|consecutive|0.84680841|1.01395381|5.394610|12.665302|
|5, 9/2, 0|1.47151417|0.99596037|1.277268|14.307619|
|5, 9/2, 2|0.66863819|0.99306014|1.416798|14.106473|
|5, 669/100, 0|1.00685951|1.41709169|1.239845|14.287521|
|5, 669/100, 2|0.97911430|0.70518244|1.205116|14.299569|

For start 101 the same four target moduli in order are 1.34369856, .73425926, 1.30536470 and .75072616. The two frequency responses retain the planned direction on both lower cutoffs. The raw energies do not have the same ordering. In particular the consecutive comparison has larger positive energy than either targeted phase-zero example. Across all 18 rows through square index 8191 every bit walk stayed between −1 and 1, so the sum of the two observed bit-square masses is just the harmonic weight of odd indices. At this scale the separate signs retain variation while the combined bit square loses the distinction.

### Execution

Run python3 masks.py, g++ -O3 -std=c++17 -Wall masks.cpp -o masks, ./masks > masks.tsv, python3 transfer.py > transfer.log. The retained calculator supplies the sieve, exact trit-phase enumeration and square-walk checks through coefficient 1024, and 72-trit complex interval evaluation. masks.dat retains the active pairs, first 1024 coefficients and first 32 walk values for each input. The larger local integer implementation is needed for the 2²⁶ array and 18 masks. It sieves μ, removes multiples of 2,3 and every active pq, and checks agreement with the independent trit enumeration and bit decoder. No assertion failed. For each n<X each sign's energy is accumulated as floor(2^64 M_P(n)²/(n(n+1))) on that sign. At squares the bit-square mass uses floor(2^64 s_r²/r). masks.tsv lists name, full active pair count, endpoint, two energy integers, two bit mass integers and the walk minimum and maximum before the endpoint. Each reported integer is the accumulator shifted down by 32 bits, giving error below two units of 2^−32. transfer.log retains every directed modulus calculation. The finite pair test uses single-frequency cells, separate from the two-frequency overlapping stages used in the existence argument.

## O47. An order with vanishing quadratic cost in the SAM overlap law

This concerns volume 04 pp27–28 §8, equations (14)–(17). Fix any complete pairing and a real cutoff X. Let a_j be the normalized signed overlap of V_j with W_j=D_p V_j+D_q V_j and b_j the squared norm of W_j divided by E_j=1+||V_j||² in the volume's measure dx/x². Put L=log X, U=√(L log L). There is an order, allowed to depend on X, for which

    Σ_j b_j ≤ exp(−(1−o(1))U),
    log E_X(M_P) = log(2−1/X) − 2 Σ_j a_j + O(exp(−(1−o(1))U)).

The same bound on the quadratic cost holds in expectation for a simple random split below. The constants are uniform in the matching. In particular the logarithmic error in (16) can be made to vanish while retaining the exact signed terms, even for paths whose energy temporarily grows almost linearly in X.

### The split

Reserve the R pairs with a prime in (X/2,3X/4] and both primes greater than X/5. At most π(X/5) candidates are excluded by the smaller partner and a pair uses at most two candidates. The prime number theorem gives R≫X/L since 1/4>1/5. Also R≪X/L. A reserved pair contributes the step function

    w_j(x)=1_{p≤x}+1_{q≤x}

on the full cutoff regardless of when it is processed. No other selected prime can multiply one of those primes through X, because every prime here is at least five. In particular the reserved functions vanish through X/5 and are at least one on [3X/4,X].

Fix any order on the reserved list. Choose K uniformly in {0,…,R}. Process K reserved pairs, then all nonreserved pairs with smaller member through X in ascending order of that member, then finish the reserved list. At a stage of the middle part the current function is V−T_K, where V is the corresponding history without any reserved pairs and T_k=Σ_{i≤k} w_i. Thus W_j in the middle is independent of K.

Use the mean projection on [3X/4,X] for dx/x². The projected values of T_k have successive gaps at least one, and the measure of the interval is 1/(3X). For any V and any real B≥1,

    E(V−T_k) ≥ 1+(mean(V)−mean(T_k))²/(3X),
    Σ_{k=0}^R min(1,B/E(V−T_k)) ≪ √(XB).

This follows by counting points within √(3XB) and summing the reciprocal-square tail. In the initial and final batches ||w_j||²≤20/X. Applying the same projection with B=1 and fixed base V on each batch gives a total O(X^−1/2) for their b_j, deterministically for every split.

### Middle estimate

For smaller prime p put B_p=1+∫₁^(X/p) V(x)² dx/x². Since the reserved terms vanish there, the dilation bound gives

    b_j ≤ (4/p) min(1,B_p/E(V−T_K)),
    E_K b_j ≪ L √(B_p/X)/p.

Always B_p≤X/p because |V(x)|≤x. Moreover fewer than 2π(p) primes are active in V. Absolute counting and replacement by the smallest primes give for 3/4≤σ<1

    |V(x)| ≤ x^σ ∏_{r prime ≤ C p}(1+r^−σ).

Here C is absolute from π(Cp)≥2π(p), covering bounded p by enlargement. Even partners beyond X are harmless in this upper bound. If a=1−σ and y=log p then the log product is O(exp(ay)+log(2+y)) by partial summation of the prime counting bound. For example split the integral of exp(au)/u at u=1/a, and above that point use 1/u≤a.

For y≤U/2 take a=log L/U. Then ay≤(log L)/2 and the log product is o(U) uniformly. Hence B_p≪exp(o(U))(X/p)^(1−2a) by integration, and the sum of the expected costs in this range is ≤exp(−U+o(U)) using Σ p^(−3/2+a)≪1. For U/2≤y≤2U take a=log L/(2y). Again the log product is o(U), and summing over each unit y interval costs at most

    exp(−y/2−L log L/(2y)+o(U)) ≤ exp(−U+o(U)).

Here the cost of a y and the outer L factor are absorbed in o(U). The number of intervals is O(U). Above 2U the trivial bound gives O(L exp(−U)) after summing p^−3/2. This establishes the expectation estimate. By (15), a_j²≤b_j and the uniform expansion error is O(b_j), giving the displayed signed formula.

## O48. Localizing the remaining overlap in a terminal batch

The split can simultaneously have K≥R/4 and |mean(V_final)−mean(T_K)|≥R/8 where V_final is the complete nonreserved history. A positive fraction of K satisfy both by separation, so the conditional expected quadratic cost has the same bound. Both ends of the middle part then have energies between cX/L² and X. Consequently for a split with O47's cost,

    A_initial = −L/2+O(log L),
    A_middle  = O(log L),
    A_final   = (1/2)log(X/E_X(M_P))+O(log L),

where A denotes the sum of a_j over the indicated part. Thus A_final/L→1−Θ by volume 04. Only noninteracting pairs occur in this last sum.

The terminal identity can also be read directly backwards from M_P. The intermediate functions there are M_P plus suffix sums of the reserved step functions. Pairing changes on smaller primes affect this formula only through M_P itself. The obstruction to the lower bound in (17) has an equivalent terminal form: obtain A_final≥(1/2−ε)L for arbitrarily large cutoffs for every ε>0 along these splits. The small quadratic cost alone does not supply the signed lower bound.

## O49. The terminal overlap profile

Write V=M_P and E=E_X(V). Number the final unprocessed pairs backwards, r remaining including the next pair, and write T_r for their sum of positive step functions. The current history before this step is exactly V+T_r. For any sufficiently late split with terminal length R'≍X/log X (in O48 also restrict K≤7R/8), put

    a(r)=⟨V+T_r,w_r⟩ / E_X(V+T_r).

Uniformly in the terminal order,

    Σ_{r≤min(R',floor X^α)} a(r) / log X → (α−Θ)₊    (0≤α≤1),
    Σ_{r≤R'} max(0,−a(r)) = o(log X).

Indeed ||T_r||≍r/√X by the common final interval and support. The energy before insertion is at least E_{X/5}(V)=X^(2Θ−1+o(1)) since all reserved terms vanish there. The endpoint E has the same exponent, uniformly even when the matching varies with X. The upper bound by triangle inequality and the reverse bound when T_r dominates therefore give exponent max(2Θ−1,2α−1). Telescoping with the O47 terminal error establishes the first statement.

For negative contributions the numerator is at least cr/X−C√(E/X), hence one need sum only through r≪√(XE). There |a(r)|≤C/√(X E_X(V+T_r)). Use the lower bound E_{X/5}(V) plus the disjoint mean projection on [3X/4,X]. The projection moves by at least one per step. Summation of the resulting inverse square root gives O(1+log(E/E_{X/5}(V)))=o(log X). Thus the positive overlap distribution in the coordinate log r/log X has Lebesgue limit on [Θ,1] after division by log X. The lower-order negative mass cannot change that limit.

## O50. A single terminal signed overlap

For any complete pairing, the single overlap can itself read the edge, without summing a path. Use the O47 reservoir. Divide [1/5,1] into intervals of width at most 1/log X and add a separate class for a partner above X. Sort pair coordinates increasingly and bin both ratios to X. Choose a most populated box among reserved pairs, resolving ties lexicographically. Its size is ≫X/log³ X. For the height readout place r pairs of that box last (in any fixed order within the box), processing all others first. Write a(r) for the first overlap in the final block. No split randomization is needed for this readout.

For r=floor X^α and 0<α<1, uniformly in the pairing,

    r a(r) → 0  if α<Θ,      r a(r) → 1  if α>Θ.

In the first case r||w_r||/√E→0 so Cauchy applies to V+T_r. In the second case ||V||+1=o(r/√X). The L² distance of any two w in the box is O(1/√(X log X)) from their breakpoints, whereas each norm is ≫1/√X. Thus T_r=r w_r+o(r/√X) and both the cross term and the additive unit are negligible at this scale. This establishes the limits without any assumption on the behavior at α=Θ.

In fact there is a moving choice giving the deterministic limits **one on RH and zero off RH**. For sufficiently large X set

    η=(log log X)^−1/2,     r=floor X^(1/2+4η).

The selected box has sufficient capacity eventually. At startup one may cap r by the box size and skip cutoffs with empty reservoir. Off RH the previous first case holds with a fixed gap. Under RH the following elementary growth estimate suffices.

On σ≥1/2+η and |t|≤X³ one has |1/ζ(σ+it)|≤X^o(η) under RH. At heights ≥4 in modulus use O34's logarithm argument with inner radius 1/2, intermediate radius 1.5−η and outer radius 1.5−η/2. The outer log bound is O(η^−1 log X) by Borel–Carathéodory from radius 1.5−η/4. Three circles gives at most C(η^−1 log X)^(1−cη) for the intermediate log, which is o(η log X). Points right of the disk are covered by the absolutely convergent region. For bounded heights use compactness and the zero-free low strip from O22. Truncated Perron at height X³, applied at a half-integer y between 1 and X+1 with initial line 1+1/log X, gives

    |M(y)| ≤ y^(1/2+η) X^o(η).

Indeed the horizontal segments cost O(X^(1+o(1))/X³), the vertical integral adds O(log X), and truncation costs O(X log X/X³) from |μ|≤1 and the half-integer distance (sum the reciprocal distances for n near y and the absolute series elsewhere). Half-integer evaluation covers every prefix. The O35 coefficient bound multiplies this by at most O(√log X) for M_P. Hence √E≤X^(η+o(η)), so the second case applies.

Therefore r a(r)>1/2 at arbitrarily large cutoffs is equivalent to RH. The operation is exactly (15) at one insertion. It compares a signed overlap with the full current energy, so bounding the denominator independently is still the arithmetic issue.

## O51. Sharp two-term quadratic cost for the split order

The first O47 estimate can be sharpened. Keep the notation L=log X, U=√(L log L), and put u₀=L/U. Choose K uniformly among R/4≤K≤3R/4. For **every** complete pairing, writing C_K=Σ b_j,

    log E_K C_K = −2U − u₀(log log L−2log 2−2) + o(u₀).

The same formula holds for the minimum over these splits and in probability. The lower bound holds for every split having the stated ascending middle. This is sharpness for that order family. The question of the minimum over arbitrary orders is separate.

### Upper estimate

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

### Lower estimate and the critical range of primes

Stop the ascending middle after all smaller members through Y=exp U. Ignoring the reserved prefix, the resulting function V* contains all primes from five through Y with at most π(Y) additional larger partners. It satisfies

    log E_X(V*) = L − 2u₀(log u₀+log log u₀−1+o(1)).

This is the saddle estimate of Run 107 THREE T5a–c with H=U instead of H=L^a. Here are the checks permitting that substitution and arbitrary outside partners. The input linear prime sum on the upper half has relative error O(1/log u₀) as just computed, also after up to four scaled log derivatives. The lower part costs O(exp(ξ/2) log H). Outside primes have total absolute weight at σ=1−(ξ+O(1))/H at most π(Y)Y^−σ=O(exp(ξ)/H)=O(1); the same holds with factors (log p/H)^k for fixed k≤4 by monotonicity beyond Y. Equal or larger partners beyond X may be kept in the analytic product since they cannot enter the measured interval. All terms beyond linear in the log cost O(1) by summable squares. Consequently the stationary expansion, first-pair gap ≫u₀/(log u₀)² and the absolute bound away from low frequencies in T5 are unchanged to the required precision. In its compact test take m=ceil(u₀/(log u₀)^(3/2)). Then m≫u₀/(log u₀)² with diverging ratio, m=o(u₀), m/(H²u₀)→0 and log L=o(u₀). These are the estimates used for the translated compact test, tail control and Cauchy lower bound in T5c. The test still lies below the cutoff. The upper bound is the same Rankin estimate.

Now the sum of W_j over just these middle insertions is 1−V*, independently of K. There are at most exp U insertions, and every E_j≤X since |V_j(x)|≤x. By Cauchy

    C_K ≥ ||1−V*||² / (X exp U).

This supplies the matching two terms. The expectation upper bound and Markov give the in-probability statement. The same estimates show concentration of the b_j cost: for each fixed ε>0 the fraction outside |log p/U−1|≤ε tends to zero in probability, because the quadratic minimum above separates this complement by a fixed multiple of U. Here p is the smaller member. Thus the quadratic cost is localized at a very different part of the path from the macroscopic signed recovery of O49.

## O52. Finite order comparison

Local run: python3 order.py 12 16 20 22, with order.log and empty order.err. It uses consecutive pairs and compares ascending insertion with the O47 split at floor(R/4), floor(R/2) and floor(3R/4). No native control was declared. The table gives Σ b in that order, then the common endpoint energy. Values are truncated to seven decimal places.

|X|ascending|quarter|half|three quarters|E|
|---:|---:|---:|---:|---:|---:|
|4096|.9669682|.9158426|.7929617|.6889134|14.2510246|
|65536|1.1450594|.7223699|.4311552|.3045036|14.6017242|
|1048576|1.3000390|.3570789|.1733564|.1125584|16.3727644|
|4194304|1.3650548|.2428889|.1122695|.0704346|17.5322087|

At X=4194304, the three-quarter split has initial, middle and final signed sums −2.6661956, 1.0661966 and .5332189. The total is −1.0667800. The logarithmic residual log(E/E₀)+2Σ a falls from .7856188 in ascending order to .0373325. At 4096 the terminal signed sums were negative in all three splits, so the late positive pattern is not a startup rule.

The menu does not supply the batch overlap path. The local implementation uses the calculator's sieve, TernaryBall and native_log. To avoid resumming the full interval at every insertion it stores the jump coefficients c_j(n) and their weighted prefix sums in two Fenwick trees. In units 3^64 put b_m=floor(3^64/m)−floor(3^64/X). A step at m has inner product with the current history given by b_m times the prefix coefficient sum through m plus Σ_{n>m} c_j(n)b_n. For a jump of W by d=±1 after cumulative value w, its squared integral increments by (2wd+1)b_m. Insert all new coefficients only after reading the old arrays. Unique factorization ensures distinct jumps, checked in the script. The allowance 4X² units per integral covers the inverse endpoint truncations by summation over pairs of jumps. The resulting energy recurrence uses a single common rounded measure so errors do not accumulate per stage. All four endpoint integers agreed at every cutoff. The smallest cutoff additionally agreed with direct calculator trit enumeration and full inner-product intervals. Columns of order.log are X, split numerator (−1 for ascending), reservoir count, initial, middle, final and total a sums, total b, logarithmic residual, final energy, peak energy. All fields after count are scaled by 10⁷.

## O53. Uniform angle bound for every terminal suffix

This uses the same-run FOUR F57–59 endpoint theorem. It locates weak limits of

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

## O54. Bounded total negative overlap and the half-height location

O53 improves the negative mass in O49 to O(1). It is confined to r≪√(XE), and each term there is O(1/√(XE)) by Cauchy and the new denominator bound. Moreover for every h up to the final batch length,

    Σ_{1≤r≤h} a(r) = (1/2)log(1+h²/(XE)) + O(1)

with uniform absolute error, by O47's terminal telescoping and ||T_h||≍h/√X.

For a finer test choose the O50 box with width (log X)^−2k for any fixed k≥1 and sort that box last. Its size is ≫X/(log X)^(4k+1). Choose any one step w of it as the reference, and put

    r₀=√E/||w||,    v=r/r₀,    q=⟨V,w⟩/(√E ||w||).

By the rapid upper estimate of FOUR F50 (using THREE T20b), E≪_A X/(log X)^A for every fixed A. Thus r₀ fits inside the box with ample room even when Θ=1. The common shape approximation in O50 has relative error O((log X)^−k). With the O53 denominator bound it gives throughout the box

    r a(r)=v(v+q)/(1+2qv+v²)+O((log X)^−k).

Indeed the numerator r⟨V+T_r,w_r⟩ has error O((log X)^−k E(v+v²)) upon replacing both shapes, and the denominator has the same error order. Subtracting 1/2 in the main expression leaves (v²−1)/(2(1+2qv+v²)). Thus the least r with r a(r)>1/2 is r₀(1+O((log X)^−k)), without imposing monotonicity on the finite overlaps. Integer rounding costs O(1/r₀) since r₀≫√X. The location recovers E to arbitrary fixed inverse-log relative accuracy. For RH or an unattained right edge the main profile tends uniformly to v²/(1+v²). This is the discrete terminal analogue of FOUR's common-weight crossover.

## O55. An order that avoids the macroscopic intermediate peak

Fix consecutive pairs starting from five. Give (p,q), p<q, an independent exponential time τ_p of rate log p. At each finite cutoff process in **decreasing** time, so that at parameter a the active pairs have τ_p>a. The inclusion probability is p^−a. This couples the orders at every cutoff. It differs from inserting in increasing prime order, whose peak exponent was one in Run 107 THREE T3.

Almost surely, simultaneously over the entire path,

    max_j E_X(V_j)=X^(2Θ−1+o(1)).

More precisely for any σ>Θ the expected squared supremum of the norm in dx/x^(1+2σ) is bounded independently of cutoff, as is the expected sum of squared jumps in that norm. This keeps the full intermediate energy at the exponent of the completed history. The rate log p is chosen to translate the inverse Dirichlet series horizontally in its mean.

### Mean path

Work in the weighted Hilbert space on [1,X], where D_n has norm ≤n^−σ. Only pairs with p≤X are needed. Write A_i=D_p+D_q, u_i=p^−a, λ_i=log p, r_i=p^−σ+q^−σ. Then r_i≤r<1 and Σ λ_i² r_i²<∞. The mean vector G_a=∏(I−u_i A_i)1 has uniformly bounded norm and uniformly bounded total variation in a.

Indeed start with Σ_{n≤x} μ(n)n^−a. This vector is uniformly bounded by partial summation from |M(x)|≪x^σ' with Θ<σ'<σ. Its derivative has integrable norm: on bounded a intervals use partial summation with log n costing O((1+log x)x^σ'), and for a≥3 sum log n/n^a absolutely from 2 for exponential decay. Remove the factors at 2 and 3 by their geometric inverses, bounded with bounded variation. The remaining correction per pair is

    I − [(p^−a−q^−a)D_q+(pq)^−a D_{pq}]
               (I−p^−a D_p)^−1 (I−q^−a D_q)^−1.

The two inverse factors have uniformly bounded norms and variations by geometric summation. The difference p^−a−q^−a is unimodal, with total variation at most twice log(q/p)/log p by the mean value bound. Now Σ q^−σ log(q/p)<∞ by integration of t^(−1−σ) over disjoint partner gaps. Higher products cost a summable Σ(pq)^−σ. This establishes the two uniform bounds on G_a, also for any matching with that finite weighted gap sum.

### Maximal estimate

Read the random process in increasing a for this argument only. Let B_i=1_{τ_i>a}, Z_i=B_i−u_i, L_i=A_i(I−u_i A_i)^−1. Then

    V(a)=∏(I−Z_i L_i) G_a,
    dZ_i=−λ_i Z_i da+dN_i,

where N_i is the compensated death martingale by the exponential waiting law. The N_i are mutually orthogonal with expected quadratic variation λ_i u_i da. All calculations here are finite products. The martingale term in dV at i has coefficient −L_i ∏_{j≠i}(I−Z_j L_j)G_a with left limits. The expected square norm is O(r_i²), since expansion over subsets of centered independent indicators gives orthogonal terms and ∏(1+C r_j²) is bounded. Thus the integrated expected quadratic variation is O(Σ r_i²), bounding also the expected sum of squared jumps. The Hilbert martingale maximal inequality bounds its expected squared supremum by four times this integral.

For the drift, expand over subsets S. Each derivative of a deterministic factor costs ||L_i'||≤Cλ_i r_i, while the drift of the centered indicator costs λ_i times that indicator. Orthogonality at fixed a bounds the root mean square of the drift by

    C ||G'_a|| + C ||G_a|| [Σ_{S≠∅} (Σ_{i∈S}λ_i)² ∏_{i∈S}(C r_i² u_i)]^(1/2).

The bracket is O(exp(−a log(5)/2)) by expanding the square and using the summable second moments of the r_i. Minkowski therefore bounds the drift's integrated root mean square uniformly. Together with the initial norm this gives the claimed maximal estimate.

Use the same clocks for all X. The supremum over rational a equals that over the finite path and increases in the cutoff for the weighted norms because the histories restrict consistently. Monotone convergence gives a finite random supremum on the full half-line. Return to dx/x² at cost X^(2σ−1) for squared norms, and intersect a countable set of σ decreasing to Θ. The last history has the matching lower exponent by volume 04. This establishes the assertion.

## O56. A universal lower bound on quadratic cost

For any completed pairing and any order through X,

    Σ b_j ≫ X^(−2/3)(log X)^(1/3).

Put H=X^(2/3)(log X)^(2/3). An interval of length H near X contains O(H/log X) primes. For completeness use z=H^(1/8), G=Σ_{r≤z} μ²(r)/φ(r)≫log z by harmonic summation over squarefree integers (the union bound on multiples of squares gives a fixed positive density). Choose weights λ_d by

    Σ_{d≤z:r|d} λ_d/d = μ(r)/(φ(r)G).

Möbius inversion gives λ₁=1 and |λ_d|≤d. Majorize the prime count by the sum over the interval of (Σ_{d|n,d≤z}λ_d)². The main term is H/G by expanding gcd(d,e)=Σ_{r|d,e}φ(r), and the rounding error is O(z⁴). This gives the asserted bound.

Take m=ceil(C H/log X) first insertions with C sufficiently large. At least m/2 have smaller prime p≤X−H. For such a step W is at least one from p to min(2p,X), because all earlier selected factors are ≥5. Thus ||W||²≫H/X². If all these first energies stay ≤4 the result follows by summation. If an energy first exceeds four, the augmented norm has moved by at least 2−√2 from its starting value. By the triangle inequality and Cauchy, Σ b_j≫1/m through that step. Both bounds have the displayed order.

## O57. Attaining the lower scale with consecutive partners

Assume Θ<2/3. Put L=log X, H=X^(2/3)L^(2/3), N=H/(2L). Then the minimum over orders of Σ b_j is ≍1/N. O58–60 sharpen this to an equivalent. The orders here may depend on X.

For intervals of length h in [X/2,X] the prime count is the integral of 1/log t with error O(X^Θ L²). Indeed take a unit forward difference of the integrated explicit formula in O14. The zeros up to height X cost O(X^Θ L²) by the mean value integral and zero counting. Above X sum the original terms absolutely for O(X^Θ L). Monotonicity with both forward and backward differences, removal of higher powers and partial summation give the assertion. In particular the error is o(N).

Reserve bands h≤X−p<2h, h=2^j H, j≥0, h≤X/8. Take consecutive pairs according to the smaller prime p. Include the strip 0≤X−p<H with the first band, allowing q>X. Mark the bands alternately early and late from the smallest, starting early. Process early pairs by increasing distance, then all unreserved pairs in O55 order, then late pairs by decreasing distance. Each reserved pair acts by subtracting the fixed function

    w_p=1_[p,X]+1_[q,X]

because x/p<5. Its square norm is O(h/X²). A band has ≍h/L pairs.

During the middle phase compare to the ordinary O55 prefix at the same clock value a. Choose clocks giving O55 with exponent σ strictly between Θ and 2/3 and a fixed norm constant, and with at least a quarter each active and inactive in the central half of each of the two largest bands at a₀=log 2/L. This is possible by the uniform expected bound and independence, since each probability there is 1/2+o(1). The difference from the ordinary prefix subtracts missing early steps and adds active late steps. For a≥a₀ there are ≫X/L missing early steps in the largest early band. For a≤a₀ there are ≫X/L active late steps in the largest late band. Within the corresponding band the difference is monotone apart from at most one boundary partner. Its values on the outer quarters are separated by ≫X/L. Hence its norm is ≫√X/L. The ordinary prefix norm O(X^(σ−1/2)) is negligible. Middle jumps agree exactly with ordinary jumps since all arguments x/p are ≤X/5. By dilation their squared norms sum to O(X^(2σ−1) Σ_{p≤X}1/p). Thus the middle cost is o(1/N).

In either end phase, if the band h/4 of the same type exists, it is already inserted for early processing or still missing for late processing. On X−x in [h/16,h/8] this supplies ≫h/L steps of like sign. The background is 1 for early processing and the completed history for late, whose absolute size is O(X^σ) by volume 04's absolutely convergent correction to the ordinary inverse and partial summation. Both are o(h/L). Thus E_j≫h³/(X²L²). The cost in the band is O(L/h), summable geometrically. For the first band of each type use E_j≥1, giving O(h²/(LX²))=O(1/N). This and O56 give the stated scale.

## O58. Reducing the sharp lower bound to sorted distances

Continue under Θ<2/3 for consecutive pairs. Consider any sequence of orders with N Σ b_j bounded. For fixed T>0 keep the first floor(TN) positions. All augmented norms there are bounded by a constant depending on T and the cost bound, since each multiplication factor is ≤1+√b_j and Σ√b_j≤√(TN Σ b_j). Hence Σ||W_j||²=O_T(1/N).

Discard positions with p≤X/2. Each costs squared norm ≫1/X by O56, so only O_T(X/N)=o(N) are discarded. Their summed norm is O_T(√X/N)=o(1). All remaining steps are fixed w_p. Deleting the discarded vectors from the history therefore changes every retained denominator by o_T(1).

Set z_i=4(1/p_i−1/X) for the retained sequence. Replacing w_p by twice the first indicator enlarges its pairwise inner products to min(z_i,z_j). The sum of the diagonal errors is at most 3/X because the intervals [p,min(q,X)] have disjoint interiors. Dropping negative cross terms with the initial constant gives the following lower bound up to o_T(1) on N Σ b_j,

    N Σ_i z_i / (2+Σ_{r,s<i} min(z_r,z_s)).

This expression is minimized in increasing order of z. For adjacent x≤y let E be the preceding denominator and g(v)=v+2Σ_prior min(z_r,v). The difference of costs for (x,y) minus (y,x), divided by N, is

    [x g(y)/(E+g(y)) − y g(x)/(E+g(x))]/E ≤ 0

since g increases and g(v)/v decreases. Later terms agree.

On successive intervals of length 1/N let u(t)=N²z_i in this sorted order, ending at T'=T+o(1). Then

    E(t)=2+2∫₀ᵗ(t−s)u(s)ds

equals the displayed denominator at each left endpoint, by summing the triangular weights. Monotonicity gives a lower bound ∫₀^T' u/E. Furthermore u(t)−t is nondecreasing up to a uniform o_T(1), including comparison to zero at the origin. Indeed for j<i, i−j≤(p_j−p_i)/(2 log(X/2))+o(N) by the prime estimate, and N²(z_i−z_j)≥(p_j−p_i)/H. Use i−j≤TN and the same estimate from X for the initial comparison. Replace u by t+g(t), with g the running supremum of the positive part of u(s)−s. This changes u uniformly by o_T(1) and the integral by o_T(1), since ∫u=O_T(1) and E≥2.

## O59. The continuum minimum

Write E₀=2+t³/3, A=E₀'/E₀ and Z=log(E/E₀) for the modified function from O58. Then

    ∫₀^T' u/E = ½(log E)'(T') + ½∫₀^T' (A+Z')² ≥ ½∫₀^T' A².

For the last inequality the endpoint term is nonnegative and the mixed integral is nonnegative as follows. Write Z=log(1+A w) where

    w(t)=2∫₀¹(1−v)g(tv)dv

is nondecreasing. Freeze w at its value at the maximum of A on [0,T'], namely min(T',12^(1/3)), obtaining Z₀. Then A'(Z−Z₀)≤0 on both sides and Z(T')≥Z₀(T'). Integration by parts gives

    ∫ A Z' ≥ ∫ A Z₀' = ∫₀^{A(T')} a w_frozen/(1+a w_frozen) da ≥0.

All functions being differentiated are absolutely continuous on this finite interval. Let T tend to infinity after taking the lower limit in X. Since A vanishes at infinity, the resulting lower constant is

    C = ½∫₀^∞ A² = ∫₀^∞ t/(2+t³/3) dt = 6^(2/3) π/(3√3).

## O60. The exact minimum for consecutive pairs

Under Θ<2/3,

    min_order Σ b_j ∼ C/N = 2C (log X)^(1/3) X^(−2/3).

For the upper bound modify O57. Choose a dyadic D between L^(1/10) and 2L^(1/10). Make every band below DH early. Starting at DH alternate late and early. The middle estimate is unchanged. For the smallest late band all denominators are at least the completed E at X/2, since the missing steps vanish there. O38 gives ≫L^0.9, hence its cost is O(D²/(N L^0.9))=o(1/N). Larger late bands cost O(1/(DN)) in total by the h/4 argument. Early bands above TH for fixed dyadic T≥4 cost O(1/(TN)) in total, since a band at h/2 or h/4 is present.

Below TH the early pairs occur in sorted order. There are TN+o_T(N) of them and N²z_i=i/N+o_T(1) uniformly by the prime estimate and TH=o(X). Their true energies at left endpoints are 2+(i/N)³/3+o_T(1). Indeed the doubled indicators yield this by O58's triangular sum. Their summed difference from the true steps has squared norm at most 1/X by disjointness, and the initial constant cross term costs O_T(NH/X²). The numerator errors sum to O(1/X). Thus N times the early cost through TH converges to ∫₀ᵀ t/(2+t³/3)dt. Send T to infinity and combine with O59.

The leading expense comes entirely from the approach out of the initial state. The divergent terminal energy from O38 allows the return to be made cheaper by reserving its first distance band farther from the cutoff.

## O61. Optimal constant over all pairings, attained with one fixed pairing

Still with Θ<2/3, the joint minimum over pairings and orders satisfies

    min_{P,order} Σ b_j ∼ C/(2N).

For the lower bound repeat O58's initial truncation with 2N in place of N. After deleting positions with p≤X/2 split every retained step into its individual prime indicators, omitting q>X. The numerator of the pair dominates the sum of the two single squared norms. For a lower bound use for each single the ideal denominator 2 plus the squared norm of all preceding single indicators summed together. This is at least the corresponding original pair denominator up to o_T(1) because the extra within-pair cross terms are nonnegative and the original constant cross term was negative. Take the first min(floor(2NT), number retained after splitting) singles. There are 2NT+o_T(N). Now z_i=1/p_i−1/X, the min kernel is exact, and the prime density uses all primes. The same sorting and spacing argument works since (2N)²/X²=1/H. Apply O59.

For attainment pair the least unused prime p≥5 at stage k=1,2,… with an unused prime q>max(p,exp(exp k)). This exhausts every prime from five on, with O(log log X) larger members through X. The O55 weighted gap sum converges for every σ>0, so its upper estimate applies. Use O60 with scale 2N, counting pairs by p as before. Only O(log log X) single primes are lost to larger members. Every reserved p>X/2 has q>X for sufficiently large X, since p is at most the 2k-th prime starting at five. All band arguments are unchanged. The initial profile now has unit steps of density 2N per unit scaled distance, giving C/(2N). The same pairing works for every X with the order adjusted at the cutoff.

Thus the cost ratio of consecutive pairing to the best pairing tends to two. The factor arises from the number of distinct insertions available close to the cutoff.

## O62. Larger local prime sweep

The segmented O18 calculation now runs through **2³⁷**, with 129281 nodes, π(2³⁹)=21151907950 and zero failed lower comparisons. For [4096,2³⁷] it gives .347008≤A(n)≤.811581, preserving the maximum at 13. The least grid upper bound in millionths is 359636 at 25822232576. The new chord lower bound includes the interpolation payment, which explains the different numbers.

    g++ -Wall -Wextra -std=c++17 -O3 -fopenmp extend.cpp -o extend
    ./extend 30 > check.tsv
    cmp check.tsv sweep.tsv
    ./extend 37 > big.tsv 2> big.log
    python3 verify_big.py > verify_big.log

Odd sieving uses segments of length 2²² and three workers, with local prefixes corrected in order by the sums of earlier segments. The comparison through 2³⁰ was byte-identical. The O18 arithmetic bounds now use log p<28 and reciprocal-weighted sums <28·29, so 64+37+10+4 bits suffice for the margin expressions. The independent small interval check is repeated in verify_big.py. The engine menu limitation is as in O18.

## O63. A sharp restriction on reusing an order

A total order on the pairs gives a finite order at every cutoff by restriction. For the pair containing 5 let F(X) denote the augmented energy just before that step. Its history through any smaller argument agrees with the corresponding restricted history, so F is nondecreasing and F(X)≤X by the unit coefficient bound. For X≥10,

    b₅(X) ≥ c F(X/5)/F(X)

with an absolute c>0. Indeed the reverse triangle inequality gives ||W||≥(1/√5−1/√7)√(F(X/5)−1) and F(X/5)−1≥1/2. The notation b₅ here indexes the prime, independent of its rank.

Consequently no one order can have Σ b_j=O(1/N) simultaneously at X and 5X for arbitrarily large X, even allowing the order and pairing to be chosen anew for each *pair* of cutoffs with uniform implied constant. Their costs multiply to at least c²/(5X). More generally if both costs are ≤C'/N at X and Z≥5X then

    Z log Z ≫_{C'} X²/log X.

For a single fixed order the logarithmic mean of b₅ is bounded below by a positive absolute constant. Indeed put t=log X and integrate log F(exp(t−log 5))−log F(exp t) from log 10 through T. The only negative boundary term costs at most T log 5. Exponentiate the average and use Jensen. Thus even vanishing total cost at every large cutoff requires changing the order.

## O64. One order for a whole interval of ratio below five

For consecutive pairs and Θ<2/3, fix 1<R<5. For each large Y a **single** order achieves

    Σ b_j(X) = (C+o(1))/N(X)     uniformly on Y≤X≤RY.

Here and in O60 C=6^(2/3)π/(3√3). Choose fixed R/5<d₁<d₂<d₃<1. Reserve pairs by smaller prime p in [d₁Y,RY]. Those below d₂Y are early, those in [d₂Y,d₃Y) late, and above that take every k-th pair late in prime order, the rest early, with k=ceil((log Y)^.1). Process early by decreasing p, then unreserved pairs by O55, then late by increasing p. Extend arbitrarily beyond RY. All reserved steps are fixed on all the cutoffs, because p>RY/5. They vanish at every argument used by a middle jump.

The middle estimate of O57 applies with the two fixed pure intervals in place of the largest bands. Choose clocks once at RY, testing the counts at log 2/log Y. Each central half interval has ≫Y/log Y of both types of clock outcome, so the same denominator lower bound works throughout, regardless of any additional steps above d₃Y. All ordinary prefix norms are bounded by restriction from RY. Thus the middle costs are uniformly o(1/N).

In the mixed interval near X, for any fixed T the early pairs through distance TH have the O60 asymptotic unchanged since the missing fraction is o(1). The h/4 argument for early pairs works for h≥TH with T≥4. To include distances reaching beyond the mixed interval, choose fixed 0<η<(1−d₃)/(8R). For distances ≥ηX the previously processed mixed early steps in [ηX/4,ηX/2] alone give energy ≫X/L² by the same strip argument. The total cost there is O(L/X) since each squared jump is O_R,d₁(1/X) and there are O(X/L) pairs. This leaves O(1/(TN)) for the remaining early tail.

For late pairs put h₀=H L^.2. For distances ≤h₀ there are O(h₀/(kL)) steps with squared norm O(h₀/X²). The whole restriction below d₁Y is completed, giving energy ≫L^.9 by O38. Their total cost is O(L^.4/(kNL^.9)). At dyadic distances [h,2h] starting with h=h₀ up to ηX there are O(h/(kL)) late pairs. Those still missing at distances [h/4,h/2] supply ≫h/(kL) steps, dominating the completed history O(X^σ) on the strip of O57. Thus the cost is O(kL/h) per band, totaling O(kL^−.2/N). Beyond ηX the same fixed strip as for early pairs supplies ≫X/(kL) steps and the cost is O(k²L/X). All constants can depend on R and the fixed d's. The upper assertion follows by taking T arbitrarily large. The uniform lower follows directly from O58–59 since any violating subsequence would furnish a sequence of individual counterexamples.

## O65. How many orders suffice on a power interval?

Fix 1<a<2 and a tolerance ε>0. For consecutive partners and Θ<2/3 the minimum number of total orders needed so that each X in [Y,Y^a] has at least one order with cost ≤(C+ε)/N(X) is

    ((a−1)/log 5 + o(1)) log Y.

A geometric grid of ratio five gives the lower bound by O63, since no two grid points in this interval can share a successful order for large Y. Cover with O64 intervals of fixed ratio R<5, take the upper limit, then send R to five. The lower argument is unconditional for any pairing and any fixed positive tolerance constant multiplying 1/N.

## O66. The boundary of the factor-five interval

Suppose both Y and Z∈[4Y,5Y] have cost ≤A/N at their respective cutoffs, with the same order and pairing and fixed A. Put h=Y−Z/5. Then unconditionally

    h ≫_A Y^(8/9) (log Y)^(−1/9).

Indeed O63 gives F(Y)≫N(Y) and F(Y−h)≪Y/N(Y). If h≥Y/4 the bound follows immediately. Otherwise take the predecessor sum V in O63 and compare every value on [Y−h,Y] with its translate by −h. The absolute change is ≤h+1 from its unit jumps. Thus F(Y)≤3F(Y−h)+O(h(h+1)²/Y²). This yields the assertion.

For consecutive partners on RH and any fixed δ∈(0,1/9), one order attains the O60 equivalent simultaneously on

    [Y,5(Y−Y^(8/9+δ))].

More generally take h=Y^b with (2Θ+5/3)/3<b<1 and Θ<2/3. Use O64 with d₁Y=Y−3h/4, d₂Y=Y−h/2 and d₃Y=Y−h/4. The pure intervals have central counts ≫h/L. Their comparison now gives a middle denominator ≫h³/(Y²L²), since each outer quarter has length ≍h. Choose Θ<σ<2/3 with 2σ+5/3<3b. The ordinary prefix norm O(Y^(σ−1/2)) is still negligible, and the entire middle cost is O(Y^(2σ+1)L³/h³)=o(1/N).

In the early and late estimates keep the local dyadic strips through distance h/16. For larger distances the already processed early or still missing late steps in [h/128,h/64] measured from X give denominator ≫h³/(k²Y²L²) on a narrower strip. Their count ≫h/(kL) dominates the O(Y^σ) terminal background. The sum of squared norms of all reserved steps is O(1/L), so this remaining cost is O(k²Y²L/h³)=o(1/N). This establishes the claimed upper construction and the exponent 8/9 on RH.

## O67. Both arithmetic shells through 2⁴⁰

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

### Reproduction

    python3 prepare.py
    g++ -Wall -Wextra -O3 -fopenmp -std=c++17 joint.cpp -o joint
    ./joint 30 > joint30.tsv
    python3 verify_joint.py joint30.tsv 30
    ./joint 40 > joint40.tsv 2> joint40.log
    python3 verify_joint.py joint40.tsv 40 > joint40.verify

This extends the O62 segmented sieve to 68 fractional bits and half the previous grid spacing. Pass zero uses primes. Pass one adds all powers p^k with k≥2 in sorted order, counting each once and using log p for the numerator. Cumulative counts at 2⁴² are 156661034233 primes and 156661192181 prime powers including primes. Each pass has 455169 nodes through n=2⁴⁰. The coarse enclosures for n≥4096 are [.343255,.699912] for A and [−.159238,.232598] for B. The second pass doubles the O18 chord costs to allow even powers of two as well as odd jumps. For negative endpoints the side of the square-root denominator is reversed. The verifier checks intersection with every old prime interval below the former last node. The O18 table method here has log p<30 and total reciprocal-weighted log ≤30(1+42 log 2), so 68+40+10+4 bits suffice for the expressions. The largest interpolation numerator uses ≤68+46+6 bits. The largest scaled mantissa numerator needs ≤110 bits.

## O68. Locating the integer extremes by counting the slope jumps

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

## O69. One permanent order with recurrent sharp intervals

Although O63 excludes a uniformly cheap total order, for consecutive pairs when Θ<2/3 there is one total order satisfying

    liminf N(X) Σ b_j(X)=C.

Indeed for any fixed 1<R<5 it can attain the equivalent uniformly on an infinite sequence of intervals [Y_i,RY_i], where Y_{i+1}=exp(K Y_i^(1/3)) with K a sufficiently large constant. One can also let R tend to five by allowing the starts to grow as needed.

To retain the previously ordered pairs through P=RY_i in the next order at Y=Y_{i+1}, process them in their original relative order right after the new clock middle and before the late reserved batch. This only changes ordinary clock prefixes by insertion or deletion of factors with p≤P. In the O55 norm with σ=2/3−1/log P each multiplier or inverse costs at most exp(C₀ p^−σ), since 2·5^−σ is bounded below one for large P. Hence the total factor costs at most

    exp(C₁ P^(1/3)/log P),

by dyadic summation of the prime count. The O55 bound for ordinary clocks can use a fixed exponent strictly between Θ and 2/3 and so has a uniform constant. After converting the modified prefixes to dx/x² their squared norms are at most

    O_R(Y^(1/3) exp((2C₁ P^(1/3)−2 log Y)/log P)).

Choose K>C₁R^(1/3)+1. This is smaller than Y^(1/3) by any fixed log power. During processing of the old pairs use the completed ordinary clock prefix with the same small-factor changes. The O64 middle denominator bound still holds, using clock value zero there, and all squared jumps together are at most the last displayed estimate times O(log Y) by dilation. The rest of the construction is unchanged. Each finite restriction agrees with its predecessor, giving a total order on their union. The O60 lower estimate holds on the entire half-line, giving the stated lower limit.

For comparison, any fixed order can have cost ≤A/N on a set of log cutoffs t=log X of length at most O_A(log T) in 1≤t≤T. Partition t into dyadic intervals. In each sufficiently late [D,2D] two successful points separated by at least log 5 must have the second ≥2 times the first minus O_A(log D), by O63. Three points mutually so separated cannot fit, hence two intervals of length log 5 suffice to cover the successes there (up to arbitrarily small endpoint enlargement). This leaves open the densest recurrence possible for one order.

## O70. Minimum above the startup range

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

## O71. Method for resolving neighboring prime-only sites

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

### O71 result and independent check

**The unique minimum of A on the integers 4096..2⁴⁰ occurs at 896635867827.** The certified interval for its value is

    [.3574012697496546357, .3574012697499679433].

fine.log records 94845237560 primes in the restricted sieve and 1252097 nodes. The O18 chord screen left 326 intervals of length 128 from 896635860736 through 896635902464. locate.log records a strictly positive least comparison after all errors, 8808253728906263666212 in units 2^−110 for the unnormalized difference at 896635867826. No other site survived. The second run locate_short.py reduced the outer padding from 2²² to 2¹⁸ and returned the same site with least comparison 7539009053694065238144 units. The change in the error bound reflects the shorter slope baseline.

As a separate local check, check_local.py and check_local.log use the retained calculator's sieve for base primes, a Python segmented sieve of **all** integers in the three short intervals and 55-digit Decimal logs for each prime separately. They reuse the fine grid endpoint midpoints, so only the local slope calculation is independent. Prime counts were 20642, 40179 and 77880. Direct hinge summation placed the minimum between its two neighbors, lower by about 7.24·10^−18 than its left neighbor and 4.26·10^−17 than its right. These midpoint differences explain why independent absolute error intervals would have left this location unresolved. The integer cancellation comparisons above supply the strict inequalities.

## O72. Exact finite set of high sites and its infinite converse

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

## O73. Which finite records must be exceeded?

Unconditionally, infinitely many integers simultaneously satisfy

    A(n)>.744,    B(n)>.259.

Thus both upper records on 4096..2⁴⁰ in O67 must eventually be exceeded. Off RH this follows from the positive excursions of O17 since A−B is nonnegative and bounded by summing θ((4n)^(1/k))/√n for degrees k≥2. On RH one can even take n=2^(64j−1) on a relatively dense set of j by the recurrence of the absolutely convergent series in O19. Here are explicit margins for that assertion.

Set T=100000. On RH the completed product at real T gives

    Σ (T−1/2)/((T−1/2)²+γ²) = ξ'(T)/ξ(T) ≤ log T.

The upper estimate follows directly from the gamma factor with digamma at T/2 bounded by log(T/2) by concavity of log in the gamma integral, and ζ'/ζ(T)<0. Hence the reciprocal-square sum above height T in modulus is ≤2 log T/(T−1/2). Align all phases through T within 2π/64 of zero at log(2n)=64j log 2. The loss from Z is at most

    (1−cos(2π/64))·.266 + 2(3√2+4)·2 log T/(T−1/2) < .0052.

Thus W₂>.2598. The O21 trivial term is nonnegative and O20 gives ΔV₂+ΔV₃−ΔV₆≥d√n for these n. Consequently B>.259 and A>.744. Such j have bounded gaps since the compact closure of the cyclic phase group is covered by finitely many translates of the open tolerance box by orbit points. For one positive j, the pigeonhole bound j≤64^471000000 suffices by the O16 reciprocal-square sum. This distinction between the finite maximum and the recurrent upper values follows from the arithmetic signal itself.

## O74. Peak versus cost on RH

How quickly can the quadratic cost decay when every intermediate energy is capped? Assume RH. For consecutive pairs and any fixed 0<κ<1 one can have simultaneously

    max E_j ≤ X^(κ+o(1)),     Σ b_j = X^(−min(κ,2/3)+o(1)).

O56 rules out a decay exponent above 2/3. The step containing 5 rules out an exponent above κ because its squared numerator is bounded below by an absolute constant.

Truncate the O60 reserved dyadic bands at h≤X^((2+κ)/3), keeping the two largest opposite types as anchors. All their steps together have square norm O(h_max³/X²) by counting and support. The ordinary clock prefix has energy X^o(1) uniformly by O55 on RH. Thus every modified prefix has the required upper bound, including the terminal batch by the same estimate for the completed history. The middle lower bound from separation of the two outer quarters is now ≫h_max³/(X²L²), which dominates the ordinary energy. The entire middle numerator sum is X^o(1) by dilation. These clock and count bounds hold simultaneously by choosing fixed exponents decreasing to 1/2 sufficiently slowly in O55. The end estimates of O60 remain valid, since h_max/H grows by a fixed power. For κ>2/3 the middle cost is even o(1/N), preserving the sharp constant. The constrained constants at and below the transition remain to be determined.

### Continuation

For independent arithmetic closure the most economical remaining comparison here is O17 on the O15 blocks. The sweep and O72 isolate the finite behavior and O73 identifies a recurrence that any proposed uniform estimate must allow. For the paired overlap law, O55 controls intermediate energy while O60 optimizes quadratic cost by deliberately allowing a larger intermediate energy. O74 connects them under a prescribed maximum intermediate energy on RH. The exact leading constant outside Θ<2/3 and the densest recurrence in O69 also remain open.
