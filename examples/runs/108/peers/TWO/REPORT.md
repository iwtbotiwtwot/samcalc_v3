# Run 108 TWO • Adaptive multiplicative counts and finite zero measurements

## Main findings

The cap-eight problem leads to simultaneous prime-sum constraints at any extremal excess (T79–87). Two finite reconstructions recover the same 29 critical zeros through height 100 (T88–89, T99). The rational floor data lead to a real integer comparison by root squaring (T102–104) and a faster concentric-circle comparison after input generation (T109–110). For the latter, one failure at the central setting would imply a right-hand zero below height √A. Proving passage for unbounded A remains open. The six small root-squaring checks and their inserted-root controls are in T105.

Section references T1–T110 without a run or peer qualifier are local to this report.

## Starting question

Run 107 TWO §T49 (GEN7/Run_107/duck_run_20261226T063656Z/peers/TWO/REPORT.md and reading/64_RESULTS_INDEX.md) gives, for multiplicative integer counts 0≤f≤C through X, f(1)=1 and fixed partial sum discrepancy B from one, inverse energy exponent between 2b−1 and 2 max(b,1−1/r)−1 along coefficientwise convergent sequences. Here r=floor(log₂ C), b=max(Θ, limiting local zero edge). At C=8 the first gap is the cubic term in §T49b when b<2/3. The question is whether multiplicativity constrains that term beyond the bounded partial sum estimate.

## Reading guide and notation

A history is a nonnegative integer multiplicative function f through X with f(1)=1, values ≤C, and |Σ_{n≤y}(f(n)−1)|≤B at every integer y≤X. Unless stated otherwise B and C are fixed. M_f(x) sums the Dirichlet inverse of f through x. Ordinary energy is 1+∫₁^X |M_f(x)|² dx/x². Shifted energy E_a uses dx/x^(1+2a). Write Θ for the supremum of the real parts of the nontrivial zeta zeros, β for the largest local multiplier zero real part in the coefficientwise limit (−∞ if absent), b=max(Θ,β), and L=log X. Each limiting analysis can pass to a coefficientwise convergent subsequence by the bounded alphabet. Any reference to a Run 107 theorem below uses the TWO report identified above unless another peer is named. S_H sums the coefficients of a Dirichlet series H.

* T39 gives a periodic infinite extension of a power-length prefix, retaining B and C exactly. T33–38 give causal positive convolution, separate signed lower bounds including multiplicity, and finite height exclusions. These results apply without selecting a limiting subsequence.
* T14–20 reduce the first unresolved caps 8 through 15 to the prime signal V(x)=Σ_{p≤x}(f(p)−1)(2p/x−1). T17 is the prefix comparison for arbitrary b. T16 is the same-endpoint ordinary comparison using M(x/p) instead. T20b gives an integer score requiring only the changed primes.
* T21–24 identify the three necessary resonances for attaining the maximal exponent 1/3 when b<2/3. T25–28 extend the upper-edge criterion to every fixed cap with b<1−1/r. T29–32 give finite readouts and sampling complexity. The query lower bounds use arbitrary bounded prime weights.
* T75–87 return to cap eight. In particular T79–81 force joint resonances at **every extremal excess**, T82–85 locate the contributing factors, and T86–87 reduce a sufficient upper bound to a signed reciprocal prime sum on X^(1/4)<p≤X^(1/2). The individual-query sampling power 1/6 is sharp for arbitrary arrays. If D>2b−1 is the extremal energy exponent, the full unweighted prime peak must reach exponent 3(1+D)/4 and the lower reciprocal peak must reach (3D−1)/12 at nearby frequencies of exponent between (1+D)/4 and (1−D)/2.
* T40–50 treat periodic structure, classification and approximation at discrepancy one. T51–60 use explicit dominant profiles, delayed pulses and Gram determinants to expose the ordinary zero edge beneath a larger local signal.
* T61–64 compress that observation to independent bits at exact squares, including a local decoder with adversarial errors. T65–67 use smoothed readings instead. T67 works with any diverging number of positive Gaussian averages of the signed signal and a fixed error fraction below half.
* T68–74 recover individual zeros and multiplicities. T69 is the fixed-band matrix argument. T73–74 are the grouped decoder for subpower heights without a separation hypothesis. T88–89 give an actual finite measurement through 2²³, native matrix checks and independent integer verification of all 29 extracted critical zeros through height 100.
* T90–94 return to the rational floor test of Run 107 T32–33. T95–98 extract the edge and its attainment from real Taylor coefficients. T99 independently recovers the same 29 ordinates as T88–89 by a rational polynomial route. T100–101 give explicit finite exclusions and an all-scale terminal test.
* **For a single real integer comparison, start at T102.** T103 supplies original floor and polynomial inputs, T104 gives controlled rounding, T105 reports the small integer runs and T106 reduces the required precision by counting near roots. One passing A≥2²⁰ forces β−1/2≤((β−1/2)²+γ²)/(2A)+2/A⁴ for each right zero β+iγ (β here denotes the zero real part). The comparison at unbounded A remains to be proved.
* **For the fast test, see T109–110.** T107–108 prove the positive-product and fixed-point sampling estimates. T109 uses concentric circles to obtain quasilinear work after input generation. T110 gives the two-sided finite measurement, a height bound following any failure, and a two-scale attainment test. The closing map lists dependencies and open bounds.
* The general existence or exclusion of adaptive excess at cap eight remains open. The reductions and necessary conditions distinguish it from reaching the maximum, which requires full-size resonance.

## T1. Effective cap after a fixed multiplier

Along the convergent subsequence put H=max f_∞ and choose a fixed m with f_∞(m)=H. If **4H>C**, the exact exponent is 2b−1, for any C. Thus at cap eight every limiting history attaining three has exact rigidity. More generally put h=max(2,1+floor(log₂(C/H))). The upper exponent improves to 2 max(b,1−1/h)−1 whenever h<r.

Proof. Put Z=(X/m)^(1/h). Outside the bases dividing m, at most h−1 distinct bases admit an enhanced prime power ≤Z. Otherwise multiplying h witnesses together and by m gives a legal argument of value at least H2^h>C. Retain these bases, those dividing m and the bounded list through W=X^δ of T44 with δ sufficiently small. All omitted local changes through Z are losses.

For clarity the endpoint Z requires some care. Apply Run 107 T44 on any fixed exponent interval ending at d<1/h, with the enlargement smaller than (1/h−d)/2. Above that interval T44 requires signs in the enlargement only. Copy the retained bases through X. The Gaussian argument works for any fixed C by the absolute line adjustment in T49a. Thus omitted changed powers through X^d number X^o(1). At the endpoint itself use the following extension of the argument.

Write g for the retained multiplicative function with all other local values one, ζJ for its series. Then 0≤f≤g through Z. At x=X^d, every changed site is divisible by an omitted changed power q>W, hence the crude estimate costs x/W times a subpower factor. To avoid that loss, additionally copy **all** changed powers through x into g, leaving the rest at one on these extra bases. Call the result g*. Its multiplier J* has absolutely bounded coefficient norm at every fixed positive real argument by T49b, since the extra powers number X^o(1) and exceed W. Thus g* has summatory function J*(1)t+O_ε(t^ε). It equals f through x, giving |J*(1)−1|≪x^(−1+ε). It still dominates f through Z, so the number of differing sites through Z is O_ε(Z x^(−1+ε)+Z^ε+B). Taking d arbitrarily close to 1/h proves subpower count for all omitted changed powers through Z, including the ones already copied.

Now T49b works with Y=Z and degree h because Z^(h+1)>X eventually. The continued count stays bounded by a fixed constant since all enhanced bases belong to the retained list. The lower bound is unchanged. This proves T1. In particular the constant m in Z prevents dropping degree h to h−1 by this argument.

## T2. Moving multipliers and the strict cutoff

Let m=m_X have at most K distinct prime factors and f(m)2^h>C for a fixed integer h≥1. If m<X^(1/(h+1)) then degree h suffices, giving upper exponent 2 max(b,1−1/h)−1. This includes m arbitrarily close to the threshold from below. Indeed retain the K bases as above and take Z=(X/m)^(1/h)>X^(1/(h+1)). Passing to a further subsequence gives a limiting log scale a≥1/(h+1). To avoid the large-a regime simply stop copying at min(Z,2X^(1/(h+1))). T1's endpoint proof applies there with a=1/(h+1). The strict inequality makes the inverse truncation exact. Even equality suffices since the first omitted argument is strictly larger than the cutoff.

Consequently a cap-eight history escaping rigidity must have f(m)≤2 through X^(1/3), eventually along any subsequence displaying a fixed positive excess above 2b−1. The bound on distinct factors is automatic by discarding all local factors of value one and using 2^K≤C for the remaining factors of any positive m. In particular two enhanced powers of different bases cannot have product ≤X^(1/3) there.

## T3. Finite enumeration of the T2 split

At B=4, C=8, the numbers of admissible histories by maximum on n³≤X, in columns 1 to 5 (higher columns empty), are

    X=16    1565554    128824    58239   28977  15018
    X=24  120307787   4246027  1387856  542648 236017

Independent exact enumeration via cap.py (no multiplicative discrepancy enumeration in the menu). Start n=2, discrepancy zero, peak one, empty dictionary. At a prime power branch on 0 through C, elsewhere use the product at the exact prime power factors. Discard values above C and updates outside [−B,B]. Update the peak only through the cube root. Forget each prime power after its last appearance as an exact factor through X. Add the resulting count vectors, returning a unit vector at the peak upon reaching X+1. This counts every assignment once by uniqueness of factorization. Native TWO108_RATIO, ratio.json and ratio.return, GEN5_LOG_EXPRESSION, COMPLETED with EXACT_LOG_EXPRESSION, ordinary task, records the log odds change for peak >2 as log(2166521·1694378/(124553814·102234)). Both prefixes here end at 2. These counts describe finite populations only.

## T4. Only enhanced primes matter at the cubic cutoff

This removes the cap restriction for a class defined by a single one-sided count. Fix any integer cap C, discrepancy B, and a coefficientwise convergent sequence as before. Let Y=X^(1/3). Suppose for some 1/2≤u<1, uniformly for 2≤t≤Y,

    #{p≤t prime : f(p)≥2} ≤ X^o(1) t^u.

Then

    2b−1 ≤ liminf log E_X(M_f)/log X
      ≤ limsup log E_X(M_f)/log X ≤ 2 max(b,u)−1.

In particular u=1/2 gives the exact exponent. No sparsity condition on missing primes or higher powers is needed. Neither m nor H is needed. The mechanism is smooth division on a zero-free half-plane followed by a separate endpoint count.

### Interior count

Take b<1 (for b≥1 the T49 bound suffices), max(b,u)<σ<1. Fix δ>0 small enough for Run 107 T44's consecutive-zero CRT bound and δ(floor(log₂ C)+1)<1. Put W=X^δ. Retain every base with a changed power through W. There are O_{B,C}(1) such bases by CRT for zeros and multiplication for enhancements. Copy the retained local sequences through X and use one thereafter. Let G=ζJ be the resulting series. On Re s≥σ the factors J and 1/J are uniformly bounded for large X by T42's disk argument. Write F_X for f continued by ones. Thus R=F_X/G−1 is analytic there, including at 1, and has uniformly polynomial growth on fixed strips by bounded discrepancy and T11 on 1/ζ.

Take a fixed nonnegative smooth function supported inside (1/2,4) and ≥1 on [1,2]. Writing r(n) for R's coefficients, Mellin inversion and a shift from a sufficiently far absolute line to σ give

    |Σ r(n) φ(n/N)| ≪ N^σ.

The transform decays faster than every fixed inverse power by integration by parts. Through X the coefficients at omitted bases are local differences f(p^j)−f(p^(j−1)); at retained bases the nonconstant local coefficients vanish. Products across different bases multiply. All nonconstant supports exceed W.

For W/2≤N≤Y/4, the enhanced prime contributions to this smooth sum cost O(N^σ) by the fixed margin over u. Higher powers cost O_C(√N log N). To bound composites, induct on ranges 4N≤W^(1+j/2) for j=0,1,... up to a fixed number depending only on δ. In the initial range nothing contributes. At each step every component prime power of a composite is ≤4N/W, so the previous step bounds the absolute coefficient mass in every dyadic component interval [P,2P] by P^σ times a fixed power of log X (choose P dyadic with P≤4N/W, hence 4P≤W^(1+(j−1)/2) for large X). There are at most 1/δ components and their dyadic lower endpoints multiply to ≤4N. Summing over the logarithmically many choices per component gives N^σ times a new fixed power of log X. Since the remaining prime coefficients are all nonpositive, the smooth sum bounds their absolute mass on [N,2N] by this same order. This closes the induction, with the bound applying to all coefficients there. In particular omitted changed prime powers through x=Y/4 number O(t^σ log^K X) up to each t≤x (higher powers included even when the difference vanishes).

### Endpoint

For σ<τ<1 copy additionally all omitted local values through x into g*, setting later values at those bases to one. The resulting multiplier has bounded absolute coefficient norm at τ, since the sum of q^(−τ) over added changed powers is O(W^(σ−τ) log^K X)=o(1) by dyadic summation. Hence its summatory count is J*(1)t+O(t^τ), and agreement through x gives J*(1)=1+O(x^(τ−1)). Thus the signed discrepancy between g* and f through Y is O(Y^τ). On (x,Y] an excess of f over g* requires at least one new enhanced power q>x. Each has at most four multiples, and their count is O(Y^τ) by the hypothesis and the higher-power bound. Since f≤C, total positive excess is O(Y^τ). The opposite excess therefore has the same bound. Every new missing omitted prime contributes one to that opposite excess. This proves the requisite endpoint count.

### Quadratic truncation

Copy all local values through Y instead, using one thereafter on every base. Write G_Y=ζJ_Y. For τ<ρ<1 both J_Y and its reciprocal are uniformly bounded on Re s≥ρ, by the same disk argument on retained bases and the o(1) weighted sum at ρ on the others. Through X the exact inverse is

    3/G_Y − 3 F_X/G_Y² + F_X²/G_Y³,

by the geometric identity since three indices strictly above Y multiply past X. Substitute F_X=ζ+D, where D is the Dirichlet series of f−1 through X. Each term becomes a constant times D^j/(ζ^(j+1) J_Y^k), 0≤j≤2, 1≤k≤3. Run 107 T46's block estimates on Re s=ρ apply directly to D with fixed discrepancy B, requiring only ρ>1/2 for the quadratic and ρ>Θ for reciprocal zeta. The bounded multipliers preserve the squared integral bound after division by s. Mellin inversion gives E_X≤X^(2ρ−1+o(1)). Send ρ,τ,σ down to max(b,u). The lower bound is Run 107 T41a. Unlike an expansion in F_X−G_Y, this argument never needs subpower partial sums for the continued model.

## T5. A one-sided cosine test in place of absolute counts

Let b<σ<1. Fix an integer c≥3 with C/(2^c−1)<1/2 and A=2c+6. For Y=X^(1/3) define

    P_X(t)=Σ_{p≤Y} (f(p)−1) p^(−σ) cos(t log p),
    K_X=max(0, max_{|t|≤X^A} −P_X(t)).

Then

    log E_X(M_f) ≤ (2σ−1)log X + 6K_X + o(log X).

Thus even one-sided sublogarithmic control at each fixed σ above b yields rigidity. No requirement on the positive maximum is needed.

Proof. Use G_Y from T4 with no sparsity hypothesis. For Re s≥σ, each local multiplier is (1−z)Σ f_Y(p^j)z^j with z=p^(−s). At sufficiently large primes it equals 1+(f(p)−1)z+O_C(|z|²) for p≤Y. For the finitely many smaller primes, convergence on the closed disk gives uniform upper and positive lower modulus bounds by the limiting edge. The quadratic errors sum absolutely. Thus log|J_Y(σ+it)|=P_X(t)+O(1) and on the whole strip σ≤Re s≤c the crude reciprocal bound is exp(O_C,σ(Y^(1−σ))) with the implied constant depending also on the limiting data. For clarity in the contour step we use a polynomial taper below.

Write Q=3/G_Y−3F_X/G_Y²+F_X²/G_Y³. On c, Σ |[n]Q| n^(−c) is bounded uniformly, using geometric majorants at each prime and convergence of Σ p^(−c). Hence through X the absolute coefficient sum is O(X^c). To truncate the Perron integral at T=X^A and move it left without any horizontal bound on P_X, insert the entire factor exp((s−c)²/H²), H=T/X. The integral on c over the full line with this factor represents a smoothed step. In detail the inverse Fourier transform of exp(−t²/H²) is the probability density k(v)=H exp(−H²v²/4)/(2√π). Thus the step at y=log(x/n) is averaged as ∫ k(v) exp(cv) 1_{v≤y} dv, with total mass exp(c²/H²). For x a half integer in [1,X+1], |y|≥1/(4X) for all integers n. Uniformly the difference from the original step after the total mass correction costs O(x^c exp(−Ω(H²/X²))) after summation: on the wrong side for y<0 use exp(cv)≤exp(cy), and for y>0 bound the Gaussian tail with exp(cv) absorbed into half its decay and exp(cy)≥1. The tails on c beyond T cost O(x^c exp(−Ω(X²))). Horizontal segments at ±T cost o(X^(−10)) by the taper, the crude multiplier bound, and polynomial growth of the remaining terms. There are no poles in the rectangle by the expansion in D in T4.

On the left vertical line the squared L² norm of the tapered Q/s on |t|≤T is at most exp(6K_X+O(1)) X^o(1) by the three block estimates of T4. To use this integral for the continuous energy, avoid sampling it at half integers. For real 1≤x≤X outside intervals of radius X^(−2c−2) around the integers the preceding error still decays faster than every power: |y|≥X^(−2c−2)/(2X) near the nearest integer and H=X^(2c+5). The exceptional intervals have total length O(X^(−2c−1)), so O(X^c) for the summatory function costs O(1) in squared energy.

Off these intervals the integral equals the summatory function times exp(c²/H²) up to a negligible error. By Fourier Plancherel in log x its squared integral against dx/x^(1+2σ) is bounded by the stated norm times 1/(2π). Passing to dx/x² costs X^(2σ−1), proving T5.

In particular any subsequence of energy exponent d>2b−1 forces a height |t|≤X^A with negative cosine sum of size at least ((d+1−2σ)/6−o(1)) log X for each b<σ<(d+1)/2. This tests precisely the sign harmful for the inverse.

## T6. Height X^(1−σ) up to logarithms

In T5 one may replace X^A in K_X by

    T=X^(1−σ) (log X)^2.

This matches the scale where smoothing errors of size x/T first fall below x^σ at the endpoint, up to logarithms. Use H=X^(1−σ), L=log X. Keep Q and c as before.

**Horizontal control.** Let U(s)=log|1/J_Y(s)|. This is harmonic throughout the T5 rectangle. On its vertical sides U≤K_X+O(1), and everywhere U≪X. For s=v+it, set a=1/(c−σ). The positive harmonic majorant

    K_X+C₁+C₂ X cos(a(v−σ)) cosh(at)/cosh(aT)

dominates U on the boundary for fixed sufficiently large constants. Hence U≤K_X+O(1) up to height T/2 throughout the strip. This removes the need to absorb the crude exponential multiplier bound at the integration height.

**Short smoothing.** Use k=ceil(L) independent uniform shifts on [−1/H,1/H]. Their Mellin factor is (sinh(s/H)/(s/H))^k, of modulus at most exp(ck/H) throughout the strip and at most (3H/|t|)^k at large height. On c the smoothed Perron integral is exactly the average of Σ_{n≤x exp(v)} [n]Q over their sum v. This follows by Fourier inversion of the continuous averaged step with integrable transform. Truncate at T/2 with error smaller than any inverse power by absolute convergence. Shift to σ. The horizontal errors are exp(3K_X+O(L)−(2+o(1))L log L), by the preceding majorant and the polynomial bounds on D and reciprocal zeta. Plancherel on the left now gives the T5 squared energy estimate for the smoothed sum. It remains to compare it to the sharp sum; above X the coefficients used here are those of Q itself.

**Short intervals of coefficients.** For each of the three terms of Q write its coefficients as a convolution u*v where u is supported on integers formed from a fixed finite set of small primes and

    Σ |u(d)| d^(−σ) ≪ 1,      |v(l)| ≪_ε l^ε.

Indeed split the Euler product J_Y^(−j) at a sufficiently large fixed prime. For each small prime the reciprocal local series has bounded absolute coefficient norm on the σ disk by Cauchy on a slightly larger zero-free disk (choose intermediate real part between b and σ). For all large primes the coefficients of the reciprocal local series to power j are bounded by D₀^e at exponent e≥1 for a constant D₀(C), by a fixed small disk around zero. A fixed split here may depend on ε: take primes large enough for D₀≤p^(ε/2). The other factors ζ^(−j) and F_X^(j−1) have coefficients bounded by constants times fixed divisor functions. Their convolution with this large-prime part satisfies the displayed estimate by the elementary divisor bound with the remaining ε allowance.

Write h=k/H. For a fixed d≤2X, the difference at x costs at most

    O_ε(X^ε) times #{l≥1 : |log(dl/x)|≤h}.

The squared norm of this count for dx/x² on [1,X] is

    ≪ h log(2X)/d + h² X/d².

Indeed on x≤d/h there are boundedly many simultaneous terms, each integrating to O(h/(dl)); above d/h use the pointwise O(hx/d). Taking square roots, multiplying by |u(d)| and summing gives error norm

    ≪_ε X^ε (√(h log(2X)) (2X)^(σ−1/2) + h √X)
    ≤ X^(σ−1/2+ε+o(1)).

This uses σ<1 on the second sum. Since ε is arbitrary the sharp sum obeys T5 with the reduced height. All comparisons hold for arbitrary fixed C and B.

### Removing the logarithms and allowing a shorter search

For any fixed ν>0 take T=X^ν and H=T/L² throughout T6. All taper bounds are unchanged, and h=X^(−ν+o(1)). Thus with K_X(σ,ν) defined on this shorter or longer range,

    E_X ≤ X^o(1) ( X^(2σ−1) exp(6K_X(σ,ν)) + X^(1−2ν) ).

In particular ν=1−σ removes the logarithms completely. For an observed exponent d>2b−1, any ν>(1−d)/2 suffices to force a negative excursion for each σ between b and (1+d)/2. This separates the search height from the choice of σ.

## T7. Polynomial average of the adverse cosine part for every fixed cap

Here is a replacement for the exponential penalty in T5. It uses finite coefficient support, so rare peaks have polynomial cost. Put W=X^(1/(r+1)), Y=X^(1/3), r=floor(log₂ C)≥3. For b<σ<1 put

    A(t) = max(0, −Σ_{W<p≤Y} (f(p)−1) p^(−σ) cos(t log p)).

Fix ν>0, T=X^ν. Write [A]_q(t) for the local average

    ∫_{|v|≤T} L (1+L|v|)^(−N) A(t+v)^q dv,   L=log X,

where N is a sufficiently large fixed integer depending on r and ν. Let D(s)=F_X(s)−ζ(s) as in T4. Then

    E_X ≤ X^o(1) { X^(1−2ν) + X^(2σ−1)
         [1 + ∫_{−T}^T (1+|D(σ+it)|⁴) [A]_(2r)(t) dt/(1+t²)] }.

In particular a power excess over both exponents forces a polynomial moment of negative values on the indicated prime interval. One can replace 1+|D|⁴ by (1+|t|)^(4−4σ) times a constant using discrepancy below and above 1+|t| by absolute values and partial summation respectively.

### Finite logarithm

Copy f locally through W and then use ones. Write G_W=ζJ_W. By Run 107 T49a the changed powers through W outside a bounded list number X^o(1) and exceed X^δ for fixed small δ>0. Consequently J_W and its inverse are uniformly bounded on Re s≥σ, with bounded absolute coefficient norms there for the inverse by the small-prime disk argument of T6 and geometric estimates elsewhere.

Take the formal Dirichlet logarithm of J_Y/J_W and truncate its coefficients through X, obtaining H. All supports are prime powers strictly above W. On Re s=σ,

    H(s)=Σ_{W<p≤Y} (f(p)−1)p^(−s) + O(1).

Indeed at each sufficiently large prime the absolute sum of the local log terms of degree ≥2 on the σ disk is O_C(p^(−2σ)) by the uniform Taylor disk at zero. For each remaining fixed prime both multipliers are zero free on a slightly larger disk eventually, and their analytic logs normalized at zero have uniformly bounded absolute coefficient norm on the smaller disk by convergence there. This also holds for the truncation. On σ≤Re s≤c the crude bound |H|≪X suffices.

In Q of T5 replace each J_Y^(−j) by

    J_W^(−j) Σ_{a=0}^r (−jH)^a/a!.

Call the result Q*. It has exactly the same coefficients through X since W^(r+1)=X. Its growth in the rectangle of T6 is polynomial, so the same taper gives negligible horizontal errors without a harmonic majorant. On c absolute convergence is uniformly bounded. For the short smoothing estimate, below X use the same coefficients as Q. For the short extension past X use the following coefficient argument for Q*.

Each local log coefficient of degree e is bounded by D₀^e at large primes, while at the finitely many small primes the absolute norm at σ is bounded. Split H additively into these parts before taking each fixed power. The small part joins u of T6 and the large part joins v, using an arbitrarily small divisor loss since r is fixed. Hence T6 applies directly through 2X. Plancherel on σ now costs the weighted integral of

    (1+|D|⁴)(1+|H|^(2r))/(1+t²)

times X^o(1), by the T4 expansion and the subpower reciprocal zeta bound. The term without H is bounded by the quadratic block estimate of T46.

### Recovery from one sign

Let Z(t) be the complex prime sum in H and U=Re Z. Its frequencies in absolute value lie in [L/(r+1),L/3]. Choose a smooth compactly supported Fourier multiplier equal to two on the corresponding negative interval after division by L and zero on the positive interval, in the convention exp(iωt). Its scaled inverse kernel K_L satisfies Z=K_L*U and |K_L(v)|≤C_N L(1+L|v|)^(−N). To handle the positive part choose a nonnegative Schwartz kernel B with integral one, positive near zero, Fourier support strictly inside (−1/(r+1),1/(r+1)). Such a kernel is the normalized squared modulus of the inverse transform of a small smooth bump. Then B_L*U=0 for B_L(v)=L B(Lv). In particular B_L*|U|=2 B_L*A.

For a pointwise majorant take w_L(v)=L(1+L|v|)^(−N). Then w_L*B_L≥c_N w_L by integrating on |v−u|<1/L in the convolution. Consequently

    |Z| ≤ C w_L*B_L*|U| = 2C w_L*B_L*A ≤ C' w_L*A,

using rapid decay in the last step. Jensen gives |Z|^(2r)≪w_L*A^(2r). The omitted tails |v|>T are negligible since |A|≪X and N can be chosen arbitrarily large. This proves T7.

## T8. At caps 8 through 15 a weighted second moment suffices

Let W=X^(1/4), Y=X^(1/3). Fix a real smooth ψ supported on [1/5,2/5], identically one on [1/4,1/3], between zero and one. Put

    Z(t)=Σ_{p>W} ψ(log p/L) (f(p)−1) p^(−σ−it),   A(t)=max(0,−Re Z(t)).
    R(s)=F_X(s)/G_W(s)−1.
    P(s)=Σ_n ψ(log n/L) [n]R n^(−s).

Then with [A]_2 as in T7 and T=X^ν,

    E_X ≤ X^o(1) { X^(1−2ν) + X^(2σ−1)
       [ 1 + ∫_{−T}^T [A]_2(t) dμ_X(t) ] },
    dμ_X(t)=(1+|R(σ+it)|⁴+|P(σ+it)|⁴) dt/(1+t²).

The total mass of μ_X on the entire real line is uniformly bounded. More precisely the mass above height U≥1 is O_η(U^(1−2σ+η)) for every η>0. In particular a bound A(t)≤X^o(1)(1+|t|)^α up to 2T with α<σ−1/2 suffices for upper exponent 2σ−1 at ν=1−σ. Equality of the growth exponent α=σ−1/2 also suffices by a dyadic sum with an arbitrarily small η.

Proof. The coefficients of R start above W. Since ψ has upper endpoint strictly below 1/2, products of two changed prime powers do not occur in P. The local quotient at a prime has linear coefficient f(p)−1 for p>W and zero otherwise. Higher powers contribute O(1) on σ: for large primes use the second-order absolute Taylor bound as in T7 for the local quotient, and for each fixed small prime use convergence of the denominator on a larger disk. Therefore P(σ+it)=Z(t)+O(1). As R−P starts above Y, through X

    R³ = 3R²P − 3RP² + P³.

Consequently the sharp inverse has the same coefficients through X as

    (1−R+R²−3R²P+3RP²−P³)/G_W.

The cubic expression in the numerator has squared modulus bounded by a constant times |P|²(|R|⁴+|P|⁴). Apply the recovery argument of T7 with the band [1/4,2/5] and q=2. The finite contour and smoothing estimates of T6 apply: R is built from F_X and G_W^(−1), P has polynomial growth on the rectangle by absolute convergence at c and finite length. For the coefficient split of T6, coefficients of P are majorized by the convolution majorant for R since |ψ|≤1. Products of a fixed number of such majorants preserve the split by convolution and the divisor bound. This proves the formula once we bound μ_X.

On dyadic height U the bound for R follows from R=(1+D/ζ)/J_W−1. The T46 blocks give ∫_{U≤|t|≤2U}|D|²dt≪U by Minkowski since Σ_{dyadic N} N^(1/2−σ) √log(2N) converges. Also |D|≪U^(1−σ) by summing below U absolutely and the rest by parts. Thus the fourth power integral of R is O_η(U^(3−2σ+η)). Bounded heights cost O(1).

For P use its exact convolution with R in height, with kernel the scaled Fourier transform of ψ and the sign chosen to multiply n^(−it) by ψ(log n/L). This identity follows first on c by absolute convergence, then by analyticity down to σ using uniform polynomial growth and rapid kernel decay. The kernel is bounded by C_N L(1+L|v|)^(−N). Jensen and the preceding fourth moment bound on |t|≤3U cover |v|≤U; outside use polynomial pointwise growth and rapid decay. This gives the same fourth moment estimate for P. Division by U² and dyadic summation prove the asserted tail. The growth corollary follows since convolution with w_L preserves the indicated polynomial majorant up to a fixed factor.

## T9. A test on primes alone for every cap

Let r=floor(log₂ C)≥3, W=X^(1/(r+1)), Z=X/W². For b<σ<1 put

    A(t)=max(0,−Σ_{W<p≤Z} (f(p)−1)p^(−σ) cos(t log p)).

For every fixed ν>0,

    E_X ≤ X^o(1) { X^(1−2ν) + X^(2σ−1)
                      (1 + ∫_{|t|≤X^ν} A(t)^(2r) dt/(1+t²)) }.

Thus at cap eight a sixth moment using just X^(1/4)<p≤√X suffices, without the auxiliary weight in T8. The tradeoff is the enlarged prime range. At all caps the height exponent ν=1−σ suffices. In particular the condition A(t)≤X^o(1)(1+|t|)^(1/(2r)) suffices for the corresponding upper exponent 2σ−1.

Proof. Keep R=F_X/G_W−1. In the formal series algebra the inverse through X equals

    G_W^(−1) Σ_{j=0}^r (−R)^j.

Keep j≤2 intact. For j≥3 every index in the product is ≤Z since the others exceed W. Write H for the formal log of J_Z/J_W restricted through Z, where J_Z uses the same local continuation rule. Then R and exp(H)−1 agree through Z by multiplicativity and have no support through W. Hence in every such product one can replace R by exp(H)−1. Truncating the resulting polynomial in H after degree r is exact through X. In particular r=3 gives just −H³ as the entire correction to the quadratic. There is no contribution from F_X in any of these higher terms.

On σ the difference between H and the complex prime sum is O(1) as in T7. Apply T6 with T=X^ν/2, H there denoting the unrelated smoothing parameter T/L². The same coefficient and growth estimates apply by T7. The j≤2 terms cost X^o(1) in squared transform norm by T8. The remaining terms cost at most X^o(1) times 1 plus the integral of |H|^(2r) against dt/(1+t²) through T. Use T7 recovery with frequency band [1/(r+1),1−2/(r+1)] and truncate the convolution at T. Interchange integrations; (1+(t+v)²)/(1+t²)≤2(1+v²) and the kernel has bounded second moment. This proves T9.

For the comparison with T8, both tests apply to the same sharp unsmoothed history. T8 trades two factors of the cubic against an unconditional fourth moment with a decaying tail. T9 puts all three factors into the prime observation, allowing a fixed weight independent of every count.

## T10. Exact isolation of a prime triple statistic, caps 8 through 15

For 1/2≤a define the shifted energy

    E_a(V)=1+∫₁^X |V(x)|² dx/x^(1+2a).

Write B₀=2b−1. The ordinary energy of this report is E_(1/2). In this section P denotes the **sharp** prime polynomial on W=X^(1/4)<p≤√X with coefficients c(p)=f(p)−1. Define

    S(x)=Σ_{p,q,r in this interval, pqr≤x} c(p)c(q)c(r) M(x/(pqr)),

with ordered triples including repetitions and M the ordinary summatory Möbius function. Write S_J for the same sum replacing M by the summatory coefficients of 1/(ζJ_W). Then

    log E_(1/2)(M_f) = max(B₀ log X, log E_(1/2)(S_J)) + o(log X),
    log E_a(M_f) = log E_a(S) + o(log X)      for a≥b.

In particular for b=1/2 the first energy exponent is exactly the exponent of the bare statistic S, with an o(1) difference even if neither converges. For arbitrary b the shifted conclusion also holds with a≥1/2 exceeding or equalling the limiting local edge β when the baseline term max(0,2b−2a) log X is included on the right.

Proof. Through √X the coefficients of R=F_X/G_W−1 are precisely P plus a polynomial V supported on higher prime powers above W. Indeed two nonconstant different local factors would exceed √X. For any σ>b the absolute coefficient norm of V at σ is uniformly bounded by the same local Taylor argument as T8. Through X,

    R³ = P³ + 3R²V−3RV²+V³.

This follows by cubing R−V: any difference from P lies above √X and each other factor exceeds W. Therefore M_f+S_J is the summatory function through X of

    (1−R+R²−3R²V+3RV²−V³)/G_W.

Its transform divided by s has uniformly bounded squared integral on each fixed σ>b, σ<1, by T8 and the bounded norm of V. When b≥1 the ordinary assertion is immediate by the T49 bound and the absolute bound at σ>b; the same absolute-line argument works for any σ>1 above b. Mellin inversion gives E_a(M_f+S_J)≤X^(max(0,2b−2a)+o(1)) by taking σ down to b, avoiding 1. For a≥1/2 the T41a lower bound and E_(1/2)≤X^(2a−1) E_a give the matching lower exponent max(0,2b−2a) for M_f as a lower bound. The triangle inequality in both directions now proves the maximum formula with S_J at every such a.

To remove J_W note that dilation x↦x/d on functions zero below 1 has norm ≤d^(−a) in the square-root integral. The multiplier J_W has bounded absolute coefficient norm at every fixed positive argument by T49a. Its reciprocal has bounded norm at each σ>max(0,β) by the small-prime disk and the same sparsity. For a≥β the norm truncated through X at a is ≤X^ε times the norm at a+ε for every ε>0. Thus S and S_J have identical log energies up to o(log X) at a≥max(1/2,β). This proves all stated comparisons. In particular β≤1/2 suffices to remove J_W in the ordinary maximum formula even when Θ>1/2.

### Consequence for excess above the baseline

If along a subsequence the ordinary exponent tends to d>B₀, then E_(1/2)(S_J)=X^(d+o(1)) and the squared norm of M_f+S_J is smaller by a power. The signs of the cubic correction are therefore fixed in the L² approximation: the dominant summatory signal is −S_J. Triples whose product exceeds X never enter. This is a sharper localization than an unrestricted sixth moment.

## T11. Rational prime triples alone

The Möbius function can also be removed. For W<p,q,r≤√X as in T10 set

    U(x)=Σ_{pqr≤x} c(p)c(q)c(r) (2pqr/x−1).

For a≥b,

    log E_a(M_f) = log E_a(U) + o(log X).

In particular when b=1/2 this is the ordinary energy at the actual cutoff X. The statistic needs only the enhanced or missing primes in the band, no other values of f or of an auxiliary arithmetic function. The weight compensates the pole at one. The correction matters because unrestricted convolution with the constant-one sequence can introduce linear growth.

### Causal transfer proof

In v=log x use the Laplace transform with kernel exp(−sv) and functions vanishing at v<0. Extend the definitions of S and U to all x using the same fixed prime interval. Their transforms on a sufficiently far right line are

    Ŝ=P³/(sζ(s)),       Û=P³ (s−1)/(s(s+1)).

Indeed the single step 2 exp(−v)−1 on v≥0 has the latter rational transform. The ratio B(s)=ζ(s)(s−1)/(s+1) and its reciprocal are analytic on Re s>Θ, removable at 1, and satisfy O_{σ,η}((1+|s|)^η) on Re s≥σ>Θ for every η>0. For completeness, log B is analytic there using the real branch at large real s. On each fixed interior strip it is O(log(2+|t|)) by Borel–Carathéodory on disks centered at a fixed large real part plus it, using polynomial growth of ζ, bounded log on the center line, and a slightly larger disk still right of Θ. On a right boundary >1 it is bounded. Three-lines applied to log B(s) exp((s−it₀)²) between a line strictly between Θ and σ and this right boundary yields O((log(2+|t₀|))^κ) at σ+it₀ for κ<1. To the right of a fixed line >1 use absolute convergence directly. This proves the subpower bounds in both directions.

Let h=X^(−8) and K_h(s)=((1−exp(−hs))/(hs))², the transform of a sum of two independent uniform delays in [0,h]. For fixed σ>Θ the factors K_h B and K_h/B have supremum O_{σ,η}(h^(−η)) on Re s≥σ for small η>0 by the preceding bounds. Their inverse kernels are causal: on the vertical line the transforms are absolutely integrable, and for v<0 shifting the inversion line arbitrarily far right gives zero by the bound O(h^(−2)|s|^(−2+η)) there. The kernels computed on the absolute line and on σ coincide by the same shift. Applying either transfer to the input restricted to 0≤v≤L gives the delayed average of the other function on that same interval. Indeed the full identity holds on the absolute line by multiplication and the removed future input cannot affect the interval. Plancherel therefore bounds the weighted norm of the averaged output by O(h^(−η)) times that of the restricted input with weight exp(−2σv).

Removing the delay costs o(1) in norm. Both functions on the interval are O(X log³(2X)) by counting ordered factorizations up to X (bound each free harmonic sum by 1+log X). All jumps occur at logs of integers. The affected intervals have total length ≤2hX. Elsewhere S is constant over the delay and the v derivative of U is O(X log³(2X)). Thus the weighted squared error is O((hX+h²)X² log⁶(2X)). Choose σ=a+ε and return to weight a at cost ≤X^ε in norm. Sending ε and η to zero in both directions proves the log-energy equality via T10.

### Integer evaluation

At a=1/2 and integer X put D_n=Σ_{pqr≤n} c(p)c(q)c(r), F_n=Σ_{pqr≤n} pqr c(p)c(q)c(r). The energy increment on [n,n+1] is exactly

    D_n² Δ₁ − 2 D_n F_n Δ₂ + (4/3) F_n² Δ₃,
    Δ_j=n^(−j)−(n+1)^(−j).

This follows by integrating (2F_n/x−D_n)²/x². It is rational and summation can skip every run of unchanged D,F by telescoping.

## T12. Rational prime statistic at every fixed cap

Fix C≥2, r=floor(log₂ C), W=X^(1/(r+1)), and c(p)=f(p)−1. Define

    λ_k=(2^k−3−(−1)^k)/k!,
    U_C(x)=Σ_{k=3}^r λ_k Σ_{p₁,…,p_k>W, n=p₁⋯p_k≤x}
                          c(p₁)⋯c(p_k) (2n/x−1).

These are ordered tuples with repetitions. Every prime used is ≤X/W². The initial weights λ₃,λ₄,λ₅ are 1,1/2,1/4. For each fixed a≥b,

    log E_a(M_f)=log E_a(U_C)+o(log X).

In particular this gives a single rational statistic for ordinary energy when b=1/2. The empty sum for r≤2 recovers rigidity. For r≥4 the different degrees are combined **before squaring**.

### Removing all higher powers at once

Let P=Σ_{W<p≤X} c(p)p^(−s). Through X write the formal coefficient identity

    F_X = ζ J_W exp(V) exp(P) = ζ K exp(P),

where V is the log of the local multiplier quotient J_X/J_W through X with its linear terms removed. Here J_X copies all prime powers through X and uses local value one thereafter. For fixed σ>b, V has uniformly bounded absolute coefficient norm at σ by the higher-order Taylor estimates in T7. The same holds for exp(±V) by submultiplicativity. Thus K and its reciprocal have bounded absolute coefficient norms at σ by T49a and the limiting disks. This step absorbs higher prime powers even in products with three or more other factors.

Write S_H for the summatory coefficients of a formal series H. The dilation estimate of T10 gives log E_a(S_{K/F_X})=log E_a(M_f)+o(log X) for a≥b, since the truncated absolute norms of K and its reciprocal at a are subpower. But K/F_X agrees through X with exp(−P)/ζ. Now

    exp(−P) = 3−3exp(P)+exp(2P) − Σ_{k=3}^r λ_k P^k

through X by Taylor expansion and W^(r+1)=X. The first three terms after division by ζ can be represented through X as

    3/ζ − 3F_X/(ζ²K) + F_X²/(ζ³K²).

This has subpower E_a by the quadratic bound of T4 on each line σ>b followed by σ down to b. Here F_X means the continuation by ones, so substitution F_X=ζ+D removes the pole at one. The bounds for K apply throughout the half-plane. For σ>1 one can instead use absolute convergence. The triangle inequality with the unit term in E_a now gives equality up to o(log X) of log energies for M_f and S_{(Σ λ_k P^k)/ζ}. Finally use T11's two causal transfers for this one combined polynomial. The counting estimate there becomes O_C(X log^r(2X)) for the sum and away-from-jump derivative, still sufficient with h=X^(−8). This proves T12.

## T13. Squarefree integers and either parity suffice

Use only primes p>C² with f(p)≠1. Let d(1)=1. Give each squarefree product n of these primes the signed integer weight d(n)=∏_{p|n}(f(p)−1); give every other n weight zero. For n≤X,

    |d(n)|≤C.

Indeed factors at missing primes have absolute value one. The remaining product is at most f evaluated at the product of the enhanced primes alone, hence at most C. Let ω count distinct prime factors. For either e=0 or e=1 define

    V_e(x)=Σ_{n≤x, ω(n)≡e mod 2} d(n)(2n/x−1).

Then for every fixed a≥b and each e separately,

    log E_a(M_f)=log E_a(V_e)+o(log X).

The rational increment formula of T11 uses integer registers D_n=Σd and F_n=Σnd restricted to that parity. Both are bounded respectively by CX and CX². One may also impose p>max(C²,W) throughout if preferred, in which case every nonzero term has at most r prime factors.

Proof. Write B_±=∏_{C²<p≤X}(1±c(p)p^(−s)). Through X put J_X=F_X/ζ in coefficient identities as in T12. Both K₁=J_X/B_+ and K₂=J_X B_−, and their reciprocals, have bounded absolute coefficient norm for σ>b. In fact the large-prime factors have no linear deviation and their remaining norms are O_C(p^(−2σ)) after removing the constant. For the finitely many smaller primes use the limiting disk and |c(p)|/√p<1 whenever included. Imposing the W cutoff costs the additional omitted local multipliers through W, controlled by T49a. The same argument holds for σ>max(1/2,β) even if σ≤Θ.

Now B_−/ζ=K₂/F_X through X, so its summatory energy agrees on the log scale with that of M_f by dilation in both directions. In contrast B_+/ζ=F_X/(ζ²K₁) has subpower E_a by T4's linear estimate. Each parity polynomial is (B_+ + (−1)^e B_−)/2. The triangle inequality in both directions after division by ζ proves that either parity suffices. Apply T11 to remove ζ with the rational weight. The bounds for the transfer now follow directly from |d|≤C, with the extra convolution by μ costing at most a harmonic sum. This proves T13.

A useful signed form is that V₀+V₁ has subpower E_a. If either has positive energy exponent, cancellation between the two parities is therefore forced in the weighted norm.

### T13a. Distinct pairs at caps eight through fifteen

Eventually W>C², and four primes above W multiply past X. The even statistic reduces to a unit term and

    Σ_{W<p<q, pq≤x} (f(p)−1)(f(q)−1)(2pq/x−1).

The unit term has bounded energy and can be dropped. Thus distinct pairs alone recover the shifted log energy. Compared to T11 this uses primes up to X^(3/4) instead of √X. It eliminates multiplicities and the third loop. The two statistics have equal log energies up to o(log X) for every fixed a≥b.

### T13b. Exact finite integration

At X=1600 take c(7)=1,c(11)=−1,c(13)=c(17)=1, zero elsewhere, local values one at all powers of exponent ≥2. The finite discrepancy maximum is 264 and the attained cap is eight. For this check use all four primes above W; the sufficient small-prime exclusion C² is unnecessary for these unit deviations since |c(p)|/√p<1. Independent enumeration squarecheck.py, squarecheck.out uses combinations for squarefree products and ordered triples for T11. No native operation enumerates these tuple histories. The critical-weight energies including the initial one are

    T11 triples   324813124475514310497291 / 320997357292900288000000
    T13 even      634212338587749 / 474445068697600
    T13 odd       322841167869959653 / 296528167936000000.

Each was checked separately by changing variable y=1/x on every interval: the exact integral is interval length in y times (l²+lr+r²)/3 for endpoint values l,r of the affine response. All three matched T11's increment formula. Native task TWO108_PARITY (parity.json, parity.return) returned COMPLETED, EXACT_LOG_EXPRESSION for the log ratio even/odd, result_ref de1d4dfb2a1fda538ddf120d75a18d3a98f5496569c5ed866e7e266fa53082d6. This was an ordinary task. The finite energies differ as expected for an asymptotic log comparison.

## T14. One prime sum at caps eight through fifteen

For a≥b put

    V(x)=Σ_{p≤x} (f(p)−1)(2p/x−1).

Then at caps 8 through 15,

    log E_a(M_f)=log E_a(V)+o(log X).

This is the shortest statistic so far. It uses all primes through X, with no tuple enumeration or memory of local powers. For integer x the only registers required are Σ c(p) and Σ p c(p). The weighted integral increments telescope between changed primes as in T11.

Proof. Use P and K of T12. Through X the following identity holds for r=3:

    exp(−P) − 3 exp(P) + exp(2P)/2 = −3/2 − 3P.

The coefficients at degrees two and three vanish, and every higher product exceeds X. Divide by ζ. The positive exponential terms have subpower E_a by T12, and so does the constant divided by ζ by T11 of Run 107. The left side therefore has the log energy of M_f up to o(log X); the right has that of the summatory coefficients of P/ζ. Apply T11 of this report. Adding the primes through W costs subpower norm since only X^o(1) of them are changed by T49a and the weight is bounded by one. This proves T14.

### T14a. Saving two degrees in general

For r≥3 write e=(−1)^r. The combination

    exp(−P) + 3e exp(P) − e 2^(2−r) exp(2P)

has coefficients zero at degrees r−1 and r, by direct substitution. Thus in T12 one may instead sum k=1,…,r−2 with coefficients

    ((−1)^k + 3e − e 2^(k+2−r))/k!.

Discard the constant as above. This permits prime pairs and singles at caps 16 through 31. The shorter degree comes with a larger prime range. In this general formula keep the lower cutoff W because adding small primes to a nonlinear polynomial introduces mixed terms.

## T15. Ordinary energy when the limiting count is nonconstant

At caps 8 through 15 suppose f_∞ differs from one. Then for the all-prime statistic V of T14,

    log E_(1/2)(M_f)
      = max((2b−1)log X, log E_(1/2)(V)) + o(log X).

This covers limiting local edges above one half and arbitrary Θ. A moving version requires just one enhancement at m=X^o(1). This includes histories with constant limit and such a moving enhancement.

Proof. First, a nonconstant limiting function must have some value ≥2: otherwise any missing local power forces losses at positive density by exact valuation, contradicting bounded discrepancy. Choose such a fixed m, or the stated moving witness. In the moving case discard its local factors with value one, leaving boundedly many bases. Put Z=(X/m)^(1/3). At most two bases outside m have an enhanced prime power through Z since 2·2³>C. The proof of T1 with h=3, including its endpoint step with a=1/3, yields subpower omitted changes through Z. In particular J_Z and its reciprocal have uniformly bounded absolute norms at σ>b. The number of changed primes through Z is X^o(1).

Define R=F_X/(ζJ_Z)−1, so R³ starts above Z³=X/m. At all x≤X/m the summatory inverse therefore agrees with that of (1−R+R²)/(ζJ_Z), of subpower E_b by T4. The all-prime statistic V has subpower E_b there as well. Indeed the formal log through X/m of 1+R equals R−R²/2, and its coefficients are exactly c(p) on primes above Z, zero on primes below or equal to Z, with the rest supported on higher powers of bounded absolute norm at σ>b by T7. Apply the step kernel 2 exp(−v)−1 on v≥0 to these coefficients. For the polynomial in R the transform is (R−R²/2)(s−1)/(s(s+1)), of bounded squared integral at each σ>b by T8 or absolute convergence. The higher powers cost bounded norm there by dilation. Add back changed primes through Z at subpower cost. Sending σ down to b proves the early bound for V.

For either history A, the early contribution to ordinary energy is consequently ≤X^(2b−1+o(1)). On [X/m,X], the ordinary and shifted integrands have ratio x^(2b−1)=X^(2b−1+o(1)) uniformly. Thus

    max(X^(2b−1), E_(1/2)(A)) = X^(2b−1+o(1)) E_b(A).

Use T14 and the T41a lower bound for M_f to obtain the formula. In the constant limit case with b=1/2 the same formula already follows from T14 without any witness.

## T16. Unconditional ordinary formula with a fixed arithmetic kernel

At caps 8 through 15, with **no restriction** on the limiting function or edge, put

    V_M(x)=Σ_{p≤x} (f(p)−1) M(x/p).

Then

    log E_(1/2)(M_f)=max((2b−1)log X, log E_(1/2)(V_M))+o(log X).

Proof for β≤1/2. Use the identity of T14 divided by ζ. The positive exponential terms and the constant term have ordinary energy ≤X^(2b−1+o(1)) by shifting their bounded E_σ estimates from σ>b. The term exp(−P)/ζ has the ordinary log energy of M_f up to o(log X) by the two-sided dilation bound for K=J_W exp(V) of T12 at 1/2+ε, valid since the local edge suffices for absolute norms. Adding the primes ≤W to P/ζ costs at most X^o(1) dilates of M, itself of ordinary energy ≤X^(2Θ−1+o(1)). The result follows by the triangle inequality and T41a.

Proof for β>1/2. Here the limit is nonconstant. Through X/m of T15 use the same log polynomial, now divided by sζ(s), to bound the early shifted energy of V_M by X^o(1). This uses the quadratic estimate on σ>b, with higher powers bounded by dilation against M. The full shifted equality for V_M follows directly from T14 before applying the rational transfer. The late conversion of T15 proves T16.

Thus the rational V and the Möbius-weighted V_M give the same maximum formula whenever T15 applies. The remaining distinction for the rational version is the joint case Θ>1/2, constant limit and no subpower enhancement, when b<2/3. At b≥2/3 ordinary inverse rigidity already follows from T49; the corresponding rational observation still requires its own upper estimate if one claims equality.

### T16a. Completing the rational comparison at b≥2/3

Use R=F_X/G_W−1. The formal log through X is R−R²/2+R³/3. On σ>max(b,2/3) below one, T8 gives dyadic ∫|R|²≪_η T^(1+η) and sup |R|≪_η T^(1−σ+η). Consequently ∫|R|⁶/(1+t²) on the dyadic block costs O_η(T^(3−4σ+η)) by this crude estimate, which alone only reaches σ>3/4. Refine it at the block level: for D on N≤n<2N the squared integral is ≪T N^(1−2σ) log(2N) and supremum ≪N^(−σ) min(T,N). Thus the squared norm of the cube divided by s on the block of heights is

    ≪ T^(−1) N^(1−6σ) min(T,N)^4 log(2N).

For N≤T this is ≪T^(−1) N^(5−6σ) log(2N); for N>T it decays geometrically in N/T from O(T^(4−6σ) log(2T)). Taking sixth roots before summing the dyadic N by Minkowski gives a power saving for σ>2/3. Reciprocal zeta costs an arbitrarily small power of T and the remaining constant terms give convergent tails. Hence the rational step transfer of the log polynomial has bounded E_σ. Higher powers and copied primes are harmless as in T15. Thus

    log E_(1/2)(V) ≤ max(2b−1,1/3) log X + o(log X).

For b≥1 use the trivial |V|≪X bound locally as |V(x)|≪x. The rational maximum formula follows for b≥2/3 as well.

### T16b. Improved tail in T8

The same block refinement with fourth powers gives T^(−1) N^(1−4σ) min(T,N)² log(2N). Taking fourth roots before summing yields μ_X(|t|≥U)≪_η U^(max(−1,2−4σ)+η), with P treated by the T8 convolution. Thus the T8 growth allowance improves to α≤min(1/2,2σ−1). At bounded heights smooth convolution still costs O(1).

## T17. Exact comparison over prefixes, including the constant limit case

The remaining issue in T15 concerns the ordinary exponent at the **same final endpoint**. For the question whether adaptive counts can exhibit any excess, one may use arbitrary prefixes since discrepancy, multiplicativity and the cap are inherited by restriction. This gives an exact answer in terms of the rational statistic even at 1/2<Θ<2/3 with no early enhancement.

Write E(A;y)=1+∫₁^y |A(x)|² dx/x². For d≥0 set

    H_A(d;X)=max_{1≤y≤X} y^(−d) E(A;y).

For the two histories A=M_f and A=V of T14, for every fixed d≥d₀=2b−1,

    log H_M(d;X)=log H_V(d;X)+o(log X).

Here H_M denotes the envelope for M_f. The error is uniform for all d≥d₀. Indeed

    H_A(d;X) ≤ E_((1+d)/2)(A) ≤ (1+d log X) H_A(d;X)

by monotonicity of the weight and integration by parts. Now use T14. After division by log X both envelope functions are 1-Lipschitz in d since each affine piece has slope in [−1,0]. Pointwise convergence of their difference implies uniform convergence on compact intervals via a finite mesh. For d above a fixed constant both envelopes are bounded since the inverse has uniformly bounded absolute norm on a sufficiently far right line and |V(x)|≪x. This proves uniformity.

### T17a. Matching at a possibly earlier scale

If E(M_f;X)≥X^(d₀+δ) with fixed δ>0 along a subsequence, there exists y≤X with

    E(V;y) ≥ y^d₀ X^(δ−o(1)).

The same implication holds from V to M_f. The selected y is ≥X^κ for some fixed κ>0 by the uniform polynomial bound. Therefore the prefix is unbounded and preserves the coefficientwise limit, and its ordinary exponent is at least d₀+δ−o(1). An integer endpoint can be used by rounding up for integer X. Both expressions are prefix consistent: Dirichlet inversion through y uses only coefficients through y, and T14 uses only primes through y. Thus over all sequences with the same limit the supremum of limsup ordinary inverse exponents equals the maximum of d₀ and the supremum of limsup ordinary rational prime exponents. The lower bound d₀ for the inverse is T41a. This statement also holds for any nonempty class of such sequences closed under subsequences and restriction to unbounded prefixes.

In particular at fixed discrepancy and cap eight the universal assertion that no adaptive history has excess above its own baseline is equivalent to the universal rational prime bound. This equivalence requires no hypothesis on the location of Θ. To apply it without presupposing convergence, extract a coefficientwise convergent subsequence by the finite alphabet diagonal argument, and retain its limit when restricting. The unresolved estimate is now a single count of changed primes with the weight 2p/x−1.

## T18. Variance of a single signed prime counter

Let D(x)=Σ_{p≤x}(f(p)−1), g(x)=D(x)/x for x>0, zero at zero. Define

    J(X)=min_m ∫₀^X |g(x)−m|² dx.

Then for every X≥1, without multiplicativity or discrepancy assumptions on the prime weights,

    E(V;X)−1 ≤ J(X) ≤ 9 (E(V;X)−1).

Proof. Let Q(x)=∫₀^x t g(t) dt. Partial summation gives h=V/x=g−2Q/x². This operator kills constants. Apply it to g−m instead and write Q_m=Q−mx²/2. Expanding the square and integrating the cross term gives

    ∫ h² = ∫(g−m)² − 2Q_m(X)²/X³ − 2∫ Q_m²/x⁴,

with integrals over (0,X). This proves the first bound. Conversely (Q/x²)'=h/x. Choose m=2Q(X)/X²; then g−m=h−2w with w(x)=∫_x^X h(t)dt/t. Since w vanishes at X and is bounded near zero, ∫w²=2∫wh, hence ∫w²≤4∫h² by Cauchy. Expanding yields ∫(h−2w)²=∫h²+2∫w²≤9∫h². This proves the second bound.

### T18a. Integer register version

For integer X define g₀=0 and g_n=D(n)/n for 1≤n<X. Put

    J_d=Σ_{0≤n<X} g_n² − (Σ_{0≤n<X} g_n)²/X.

The piecewise constant density differs from g in L² by O_C(1), since the difference on [n,n+1) is ≤C/n for n≥1. Distance to constants is 1-Lipschitz in L². Therefore 1+J_d and E(V;X) are comparable by fixed factors. An entirely integer observation results on rounding X g_n to the nearest integer z_n (either tie convention): the added L² distance is ≤1/(2√X), and

    1+(X Σ z_n² − (Σ z_n)²)/X³

is comparable as well. Only the running signed count D, the running sum of z and the running sum of z² are needed, with O_C(log X) bits at a known endpoint. The prime list or an indicator of primality is the input. T17 applies unchanged to 1+J_d, as the comparisons are uniform in the endpoint; the unrounded statistic is prefix consistent. This converts the universal question to fluctuations around the empirical mean density of enhancements minus deletions.

## T19. Positive online score with unknown endpoint

At caps 8 through 15 the universal excess test can be implemented without a known final X, fractions, or subtraction of large accumulated squares. Feed c(n)=f(n)−1 at primes and zero elsewhere. The following runs from n=1 through X−1 with initial density sample zero at n=0. Keep registers D,A,S initially zero. Use q=the largest power of two ≤n. On doubling q, double A. Then perform

    D ← D+c(n)
    z ← floor(q D/n)
    j ← n z − A
    S ← S + floor(j²/(n q))
    A ← A + z

Here S counts approximately q times the squared density innovation at each step. For the final score maintain another register R and a block subtotal S. On doubling q, first add floor(S/(q/2)) to R using the new q and reset S to zero. Report

    H(X)=1+R+floor(S/q)

with R initially zero and H(1)=1. All registers have O_C(log(2X)) bits, including temporary products. The score is nondecreasing.

Proof. Let y_n=floor(q g_n)/q with the q belonging to that index, y₀=0. At step n, A=q Σ_{i<n} y_i before its last update because the denominators divide q. Thus j/(nq)=y_n−mean_{i<n} y_i. Let I_n denote this difference. The completed block contributes Σ I_n² with rounding error less than 2, since each step loses less than 1/q after rescaling and there are at most q steps. The same holds for the current block. The variance update formula gives

    min_m Σ_{0≤n<X}(y_n−m)² = Σ_{1≤n<X} n I_n²/(n+1).

This follows by expanding around the previous mean, whose new displacement is I_n/(n+1). The right side lies between half and all of Σ I_n². Moreover Σ |g_n−y_n|²≤Σ_{q dyadic} 1/q≤2. Combining T18 with these estimates gives

    H(X) ≪_C E(V;X),      E(V;X) ≪_C H(X)+log(2X).

Consequently |log H(X)−log E(V;X)|=O_C(log log(3X)). This holds simultaneously at every integer cutoff and makes T17 an online test.

### T19a. Constant-factor version

The same bit bound allows exact carry of all dyadic fractions. Use the D,A,z,j updates above. Replace S,R by one nonnegative integer T initially zero. Multiply T by four on each doubling of q before the step, then add floor(j²/n²). Report 1+floor(T/q²). This stores Σ floor(q_n² I_n²)/q_n² on the current common denominator q². Total loss before the output floor is bounded by Σ_{q dyadic} q/q²=2 over all time. Thus the reported integer is comparable to E(V;X) by constant factors and is nondecreasing. This is the preferred version.

## T20. Three-register prime score and all shifted energies

When the first prime moment can be accumulated, this simpler implementation preserves sign symmetry exactly. Start D=F=T=0, n=1. At step n let q be the largest power of two ≤n, quadruple T first if q doubled, then

    D ← D+c(n)
    F ← F+n c(n)
    T ← T+floor(q² (2F−nD)²/n⁴).

Here c(n)=f(n)−1 at primes and zero otherwise. After X−1 steps read H(X)=1+floor(T/q²), with H(1)=1. Both T19a and T20 satisfy for |c|≤C, C≥1,

    E(V;X)/(64 C²) ≤ H(X) ≤ 64 C² E(V;X).

For T20 the unrounded density samples are V(n)/n=(2F−nD)/n². On [n,n+1) the derivative of V(x)/x has absolute value ≤4C/n for n≥2 by |D|≤Cn and |F|≤Cn(n+1)/2. The first interval contributes zero. Thus the L² distance between the sampled and continuous functions is at most 3C by integration of the squared linear error. The two rounding stages lose at most three units in the sum of squares by T19a. Applying (a+b)²≤2a²+2b² in both directions gives the stated bounds. For T19a, the piecewise y of T19 differs from the continuous g by L² distance ≤3C (each of the two approximations costs at most √2 C). Hence its variance J_y is ≤2J+18C² and J≤2J_y+18C². Use T18 and J_y≤Σ I_n²≤2J_y, with the same rounding budget, to obtain the bounds.

For any fixed a≥1/2 let d=2a−1. Replace H(X) by

    H_a(X)=1+Σ_{n=1}^{X−1} n^(−d) (H(n+1)−H(n)).

Summation by parts expresses it as a nonnegative combination of prefix values, using the initial unit with weight one. The same operation on E(V;n) is between E_a(V) and 2^d E_a(V) by comparison on each unit interval. Consequently H_a and E_a(V) are comparable and T14 applies at all a≥b. If d is rational one may replace n^(−d) by 2^(−floor(d floor(log₂ n))) at a cost ≤2^(1+d), and store the sum exactly on the current dyadic denominator with O_{C,d}(log X) bits. Thus one pass suffices at any fixed rational shift. The input stream supplies primality.

### T20a. Every-prefix test

Independent exact run in prefix.py and prefix.out, using rational interval integration as in T13b. No native operation evaluates these integer score recurrences. Tested 1,599 successive updates per row, both implementations, asserting monotonicity and both comparisons at C=1 as a weight bound. The four rows use T13b's four prime weights, all +1 on primes ≥7, +1 on those primes below 300 and −1 from 300 onward, and all −1 on primes ≥7, respectively. All other inputs are zero.

    X=1600            T19a  T20    E(V;X)         steps changing either score
    four primes          1    1    1.0871260115              0
    positive             1    1    1.3583861176              0
    sign switch         18    7    7.9238625367             23
    negative             2    1    1.3583861176              1

The T19a floor on signed densities explains the one-unit sign asymmetry; T20 squares before rounding. Native TWO108_SWITCH in switch.json, switch.return returned COMPLETED, EXACT_LOG_EXPRESSION for log(18/7), result_ref bb5d89258fc77e901f72b401058393697ca1309c3ab546a5b8f40d971eb385f1. This was an ordinary task. These rows check the observations and their arithmetic, with no assumption of a common asymptotic discrepancy bound on the inputs.

### T20b. Processing only the changed primes

When the input is a sorted list of changed primes, do not iterate over intervening integers. On a gap [p,m) starting at a changed prime p with the next change or final endpoint m, use D,F after the update at p and put

    L_p=2F/p−D,  R_m=2F/m−D,
    I=(1/p−1/m)(L_p²+L_p R_m+R_m²)/3.

This is exactly the energy increment by T13b. R_m is the left limit at m. Add floor(q² I) on the same dyadic denominator q², q the largest power of two ≤p. Raise the common denominator by the required power of four between changes. The total discarded amount before the output floor is at most two as each dyadic block contains at most q gap starts. Thus the returned integer 1+floor(accumulated value) lies between E(V;X)/4 and E(V;X). To answer intermediate queries, evaluate the open gap temporarily without committing a rounded increment until the next change. Each gap needs a fixed number of operations on O_C(log X)-bit integers and no list of unchanged primes. Monotonicity follows since the open-gap integral is nondecreasing and its denominator is unchanged until commitment.

Independent check gaps.py, gaps.out used the same four streams, querying every integer endpoint through 1600. All open-gap comparisons with direct interval integration and all monotonicity assertions passed. The respective final integers were 1,1,7,1 on 4,248,248,248 changed primes. The inspection queries are separate from the gap updates.

## T21. A second necessary band of changed primes

For caps 8–15, any fixed ε with 0<ε<1/8, take a nonnegative smooth ψ supported inside (1/2−ε,3/4+ε) and identically one on [1/2,3/4]. Put

    P_m(s)=Σ_p ψ(log p/L) c(p) p^(−s).

Then for each a≥b,

    log E_a(M_f)=log E_a(S_{R P_m/G_W}) + o(log X),

where R=F_X/G_W−1, W=X^(1/4) and S denotes summatory coefficients. Thus the higher prime band can replace the cube-root band in a two-factor observation.

Proof. Denote by B_ψ the coefficient projection multiplying coefficient n by ψ(log n/L). Every nonconstant support in R exceeds W. Through X, R² and B_ψ(R²) agree after multiplication by R since every contributing pair lies strictly between X^(1/2) and X^(3/4). Likewise R B_ψ(R³) vanishes. The formal log relation therefore gives through X

    R³ = 2 R B_ψ(R) − 2 R P_m − 2 R V_m,

where V_m is the higher prime power part of B_ψ(log(1+R)). It has bounded absolute norm on σ>b by the local Taylor argument. For B_ψ(R) use the smooth convolution of T8. Both R and B_ψ(R) have bounded fourth moments against dt/(1+t²) at fixed σ>b, so the product divided by sG_W has bounded squared integral by the power tail of T8 and subpower reciprocal zeta. The same holds for R V_m and the original quadratic terms. Consequently M_f−2S_{R P_m/G_W} has subpower E_a for a≥b by Mellin inversion. This proves the identity of exponents.

### T21a. One-sided sparsity suffices on the middle band alone

Fix u≥1/2. Suppose in the band X^(1/2−ε)<p<X^(3/4+ε) either the count of enhanced primes, or the count of missing primes, through each t is ≤X^o(1) t^u uniformly. The side can be chosen anew for each X. Then the ordinary upper exponent is ≤2 max(b,u)−1. No control of primes below or above this band is needed.

Indeed at every fixed σ>max(b,u) the specified side contributes o(1) in absolute norm to P_m. At real σ the signed value P_m(σ) is bounded independently of X: apply B_ψ to R−R²/2+R³/3, subtract V_m, and use rapid decay of the scaled Fourier kernel against polynomial vertical growth at σ. The identity here holds on the whole support since ψ ends below exponent one. The fixed sign on the other side and ψ≥0 imply bounded absolute norm for that side as well. Now T21's RP_m/G_W has bounded squared transform integral after division by s at σ, by T8. Sending σ down gives the assertion.

In particular a fixed positive excess requires both many enhanced and many missing primes in this second band, as well as enhancements at or below the cube root by T4. The obstruction has two separated scales.

## T22. Localization by the least factor

Suppose 1/2≤b<2/3, B₀=2b−1, and 1/4<a<1/3. The contribution to the cubic from a smooth factor supported through X^a costs ordinary exponent at most

    d(a)=B₀+(4−6b)a = 1/3−(4−6b)(1/3−a).

To state this precisely take a smooth cutoff χ on exponent space, one on [1/4,a′], supported inside (0,a) for fixed 1/4<a′<a. Put R_s=B_χ(R), R_l=R−R_s. Then

    E_(1/2)( S_{(R³−R_l³)/G_W} ) ≤ X^(d(a)+o(1)).

The same estimate holds with the numerator replaced by

    R B_ψ(R²) − R_l B_ψ(R_l²)

for any fixed smooth compactly supported ψ. This second version permits selection by pair size.

Proof. Fix b<σ<2/3. On dyadic heights U≥1 (including the bounded initial block), R_s has supremum

    ≪_η X^η min(U,X^a)^(1−σ) (1+U)^η.

The U estimate follows by convolution from T8. The X estimate follows from uniform absolute coefficient norm for R at 1+η by F_X/(ζ J_W) and from support. All three of R,R_s,R_l have fourth integrals on that block ≪_η U^(4−4σ+η) by T16b and convolution. Thus any product with one small factor and two others has squared integral divided by |sG_W|² at most

    ≪_η X^(2η) U^(2−4σ+O(η)) min(U,X^a)^(2−2σ).

The bound survives a projection B_ψ on two factors: write that projection as an integral of simultaneous height translations of both. In the fourth moment estimates a translation by v costs at most a fixed polynomial in 1+|v| by enclosing the shifted interval in |t|≤2U+|v| and summing dyadic estimates. The same holds for the small-factor supremum. Integrate the resulting norm by Minkowski using rapid kernel decay. Summation over heights peaks at U=X^a since 4−6σ>0 and 2−4σ<0. Taking η arbitrarily small, passing to ordinary energy at cost X^(2σ−1), then sending σ down to b proves the claim.

### T22a. Necessary balanced bands at maximal excess

If the inverse exponent tends to 1/3 and b<2/3, then for every fixed sufficiently small δ>0, and **in each** of the prime bands

    X^(1/3−δ) < p < X^(1/3+δ),
    X^(2/3−δ) < p < X^(2/3+δ),

neither sign of change can obey a fixed sparsity exponent u<2/3 (count up to t in that band ≤X^o(1)t^u), even along a further subsequence.

For the upper band choose a′ so close to 1/3 that [2a′,1−a′] lies strictly within the band in exponent space, and choose ψ supported inside the band and one on this interval. Since R_l starts above X^a′, R_l B_ψ(R_l²) agrees with R_l³ through X. By T22 replacing this by R B_ψ(R²) costs strictly smaller exponent. Now T21 applies with this ψ: after multiplication by R the projected R³ term still vanishes. If one sign has exponent u<2/3 the signed real-axis estimate at max(b,u)<σ<2/3 bounds the absolute prime norm, and all surviving terms cost at most 2σ−1 apart from the smaller T22 errors. This contradicts the assumed exponent.

For the lower band choose a′ with [a′,1−2a′] strictly inside, and choose ψ supported in that band, below 1/2, one on the indicated interval. Then R_l² B_ψ(R_l) agrees with R_l³ through X. Replacing the three factors by R costs at most d(a) by the same small-factor argument. Here B_ψ(R) is the prime projection plus higher-power terms because the band is below 1/2. Its real-axis value is bounded by smooth convolution, so one-sided sparsity again gives a bounded absolute norm at σ. The remaining R² costs the quadratic bound. This proves both assertions.

### T22b. Full prime counts and a resonant height

In fact the exponent 2/3 for sparsity in T22a improves to **one** in both bands. More precisely for each center z=1/3,2/3 and fixed δ>0 each sign has at least X^(z−o(1)) primes in the δ band, in the sense of liminf log count/log X ≥ z. The proof also forces large complex prime sums near height X^(1/3).

Write N=X^(1/3). Choose small positive h,κ and fixed σ in (b,2/3), for instance (b+2/3)/2. Use smooth exponent cutoffs φ,ψ supported within κ of 1/3,2/3 respectively and equal to one within κ/2. Choose a′ close enough to 1/3 so that every triple of exponents >a′ summing to ≤1 has all singles and pair sums in the respective plateaus. By the T22 proof we can replace R³ through X, with strictly smaller energy exponent error, by

    A B_ψ(R²),    A=B_φ(R),

and also by R² A. Indeed both agree on the large-factor triple, and each projected error contains a small factor. This comparison concerns coefficients through X. For the height estimates use these particular full analytic representatives.

Outside the height band N X^(−h)≤|t|≤N X^h their squared integrals divided by |sG_W|², converted to ordinary energy, cost strictly less than X^(1/3) in exponent provided κ is sufficiently small compared with h. Below the band the T22 product estimate with U^(1−σ) as supremum costs X^(2σ−1+o(1)) (N X^(−h))^(4−6σ). Above it take A as the small-length factor, giving cost

    X^(2σ−1+o(1)) (N X^κ)^(2−2σ) (N X^h)^(2−4σ).

The o(1) here and below means an arbitrarily small exponent allowance at fixed parameters. Both bounds save a fixed power. Within the band, B_ψ(R²)=2B_ψ(R)−2P_m−2V_m as an exact polynomial identity since the support ends below 3/4. Contributions from A times the first and last terms cost only the quadratic bound on the full line. For the remaining product,

    ∫_{band} |A|² dt ≤ N^(2−2σ) X^(O(h+κ)+o(1)).

Indeed A has bounded coefficients on its support apart from higher powers. The prime coefficients alone satisfy this estimate by dyadic mean square (length plus height times a logarithmic loss, multiplied by the squared coefficient sum). The higher powers have uniformly bounded absolute norm at σ, costing O(N X^h) in the integral, which is smaller. It follows by division by |s|² and the ordinary conversion factor X^(2σ−1) that

    sup_{band} |P_m| ≥ N^(2−2σ) X^(−O(h+κ)−o(1)).

For the other representation R² A the unconditional fourth integral on this height band is ≤N^(4−4σ) X^(O(h)+o(1)) by T16b. The same calculation forces

    sup_{band} |A| ≥ N^(1−σ) X^(−O(h)−o(1)).

The implicit exponent constants here may be taken independent of h,κ: they come from fixed powers of the endpoints, with cutoff-dependent multiplicative constants absorbed after fixing h,κ. In each case the absolute prime mass dominates the supremum up to O(1). Its signed value at zero height is O(1) by convolution as in T22a. Therefore each sign supplies at least half the indicated mass up to O(1). Converting by the smallest prime in the respective supports yields counts ≥X^(z−O(h+κ)−o(1)). Take h arbitrarily small and κ sufficiently smaller inside the requested δ. This proves the assertion. The heights for the two suprema need not be the same in this argument.

### T22c. Common height

Both peaks are forced at the **same** height. The mean square for the second prime polynomial on the band is ≤N^(4−4σ) X^(O(h+κ)+o(1)) by exactly the length-plus-height argument, its length now N² X^κ. The forced lower bound on ∫|A P_m|² there is N^(6−6σ) X^(−O(h)−o(1)). If throughout the band one of |A|/N^(1−σ), |P_m|/N^(2−2σ) is below X^(−D(h+κ)), split at that condition and integrate the other factor by its mean square. This contradicts the lower bound for a sufficiently large fixed D. The O(1) higher powers in A are negligible. Thus the two signed prime polynomials on scales N and N² must simultaneously approach their full absolute size in exponent at a frequency on scale N.

## T23. Three simultaneous prime resonances and their relative sign

Assume the hypotheses of T22b, in particular b<2/3 and ordinary exponent tending to 1/3. Keep N=X^(1/3) and fix b<σ<2/3. There are shrinking exponent bands about 1/3,2/3,1 and common heights t=X^(1/3+o(1)) at which the signed prime transforms P₁,P₂,P₃ in those bands satisfy

    |P_j(σ+it)| = N^(j(1−σ)+o(1)),   j=1,2,3,
    −Re(P₁ P₂ conjugate(P₃)) ≥ N^(6(1−σ)−o(1)).

Here the first two use the nonnegative smooth cutoffs φ,ψ from T22b. The third is the sharp sum over X^(1−κ)<p≤X. Shrinking bands mean one may take the widths to zero sufficiently slowly along the sequence. The sign inequality forces a negative real projection of the product on the third reading. It does not specify an exact phase angle.

### T23a. Pointwise bound for the prime counter

For D_c(y)=Σ_{p≤y}c(p) one has uniformly through X

    |D_c(y)| ≪_η y^(2/3+η) X^o(1).

Use the log polynomial R−R²/2+R³/3 through X. At any fixed σ′ between 2/3 and one, a block D_M of F_X−ζ satisfies on dyadic height U

    ∫ |D_M|³ dt/|s| ≪ M^(1−3σ′) min(M,U) log(2M),

by multiplying the second moment and supremum in T46. The right side is ≤M^(2−3σ′) log(2M), so cube roots sum uniformly over M by Minkowski. Hölder bounds the lower powers on the same dyadic block. Reciprocal zeta costs U^ε for arbitrary ε>0, hence the integral of the absolute log polynomial divided by |s| through any fixed polynomial height is X^o(1). Use the T6 taper with T=X^5 and H=T/L². Horizontal errors are negligible by polynomial growth. At half-integers through X+1/2 the full smoothed Perron integral on c is exact since the shifts are O(L³/X^5) and no integer boundary is crossed. Shifting to σ′ proves the stated bound for the summatory log polynomial. Higher powers cost O(y^σ′) by absolute norms and primes through W contribute X^o(1), proving T23a.

### T23b. Pairing on the actual prefix

Set Q=X^(2/3−σ)=N^(2−3σ), and use the norm with measure dx/x^(1+2σ). T14 and the assumed exponent imply that the norm of V on [1,X] is at least Q X^(−o(1)) since E_σ(M_f)≥X^(1−2σ) E_(1/2)(M_f). The norm of D_c is at least a constant times this: V is D_c minus its convolution in log x with 2exp(−v) on v≥0, a bounded causal operation in this norm. By T23a the norm is also ≤Q X^o(1).

Let D₃ be the summatory function of P₃ with its sharp lower cutoff, restricted to [1,X] and set to zero elsewhere. Replacing D_c on the prefix by D₃ costs at most Q X^(−κ(2/3−σ)+o(1)) by T23a applied up to the lower cutoff and then a constant continuation. On the same prefix D_c agrees to within a power saving relative to Q with

    −(2/3) S_{P₁ P₂}.

Indeed in the log polynomial the lower powers of R have bounded norm on σ and the higher prime powers have bounded absolute norm. The changed primes through W cost X^o(1). In R³/3 use the projected representative A B_ψ(R²)/3 of T22b. The discarded small-factor terms have squared norm ≤X^((4−6σ)a+o(1)) by T22 before conversion to ordinary energy, strictly below Q². All these estimates work without the factor 1/G_W since it entered only by a subpower bound. Replace B_ψ(R²) by −2P₂ plus the two bounded-cost terms from T22b. Replacing A by P₁ also costs bounded norm: the difference is absolutely bounded on σ and P₂/s has bounded squared integral by the identity expressing P₂ through projections of R and R² plus higher powers. This proves the approximation.

Take the real inner product with D₃, supported exactly on the prefix. By Cauchy and the two approximations,

    −Re ⟨S_{P₁ P₂}, D₃⟩ ≥ Q² X^(−o(1)).

In the transform of the second entry the sharp endpoint gives (P₃(s)−D₃(X)X^(−s))/s. Outside the T22b height band, the first entry has norm smaller by a power than Q by the same full-line estimates in T22b (the replacement terms just bounded have O(1) norm). Inside the band the boundary term of the second entry has norm ≪Q X^o(1) (N X^(−h))^(−1/2) by T23a. The first entry there has norm at most Q X^(O(h+κ)+o(1)) by prime lengths, using one supremum and one mean square. Hence for sufficiently small h,κ the boundary is negligible. Plancherel leaves

    ∫_{band} −Re(P₁ P₂ conjugate(P₃)) dt/|s|² ≥ Q² X^(−o(1)).

### T23c. Joint extraction

Normalize each P_j by N^(j(1−σ)). Each normalized polynomial has squared integral over the band ≤X^(O(h+κ)+o(1)) by length plus height, and the same bound for the supremum by absolute values. Since Q² N²=N^(6−6σ), the weighted real product integral just obtained, after normalization and replacing |s|^(−2) by N²/|s|² in the measure, is ≥X^(−o(1)). Where any normalized factor is below X^(−D(h+κ)), the absolute contribution is negligible for sufficiently large fixed D by Cauchy on the two others. The remaining set has measure ≤X^(O_D(h+κ)+o(1)) by the squared integral of the first factor. Somewhere there the negative real projection is ≥X^(−O_D(h+κ)−o(1)). Let h decrease and κ decrease sufficiently faster, choosing a diagonal sequence of fixed-parameter ranges as X grows. This proves T23.

The third band therefore also contains X^(1−o(1)) changes of **each** sign. Indeed the absolute weighted sum dominates the peak and the signed sum at height zero is smaller by a power by partial summation of T23a. This extends the two-band count of T22 to a third independent range.

## T24. Exact converse using one frequency and just the top band

Still at caps 8–15 and b<2/3, fix **any** b<σ<2/3. The following are equivalent along the chosen sequence:

1. The ordinary inverse exponent tends to 1/3.
2. For some real heights |t|≤X^(1/3+o(1)),

       |Σ_{p≤X} c(p) p^(−σ−it)| ≥ X^(1−σ−o(1)).

3. For some 1≤Y<X and such heights, the same inequality holds on Y<p≤X.

The second condition may impose |t|=X^(1/3+o(1)). Equivalently one can use the unweighted phase p^(−it) with threshold X^(1−o(1)) in the third condition.

Proof. T23 gives the third condition. For the second, the forced third-band peak in the diagonal formulation could lose more than the saving from a shrinking cutoff. To justify the full sum without this ambiguity, repeat T23b with D₃=D_c on [1,X]. Its transform has P₃ over the full range. In the mean-square bound split at N: above N dyadic summation costs ≪X^(2−2σ+o(1)) plus the contribution from heights, below N the latter is O(N X^(h+o(1))) since 2σ>1. This is smaller for sufficiently small h because σ<2/3. The rest of T23c is unchanged. The second condition implies the third by Y=1.

Conversely, between jumps V satisfies x V′=−V−D_c, and its jumps are c(p). Thus for s=σ+it,

    Σ_{Y<p≤X} c(p)p^(−s)
      = [V(x)x^(−s)]_Y^X + ∫_Y^X ((s+1)V(x)+D_c(x)) x^(−s) dx/x.

T23a applies independently of maximality, since its proof only used the cap and b<2/3. It also gives |V(x)|≤x^(2/3+η) X^o(1) up to a constant by partial summation. The endpoints and the D_c integral are O(X^(2/3−σ+o(1))) with an arbitrarily small exponent loss. Hence Cauchy forces E_σ(V)≥X^(4/3−2σ−o(1)). By T14 the same holds for M_f. Its E_(2/3+η) is subpower by T49b's proof for every small η>0. Thus the part of E_σ(M_f) through X^(1−δ) is ≤X^((1−δ)(4/3+2η−2σ)+o(1)), negligible for sufficiently small η depending on δ. The remaining part converts to ordinary energy at gain at least X^((1−δ)(2σ−1)). Let δ decrease to zero and use T49b's upper bound. The same calculation forces |t|≥X^(1/3−o(1)).

To remove the weight, use partial summation in either direction. For clarity, a full weighted sum ≥X^(1−σ−o(1)) must have a suffix starting at or above X^(1−δ) of comparable size for every fixed δ>0 by trivial absolute bounds. The maximum unweighted suffix there is ≥X^((1−δ)σ) times the weighted size up to a constant by Abel summation. Diagonalize in δ. An unweighted suffix of size X^(1−o(1)) conversely forces a weighted suffix of size ≥X^(1−σ−o(1)) by the reverse partial summation using the increasing weight x^σ. This proves T24.

## T25. All fixed caps, single prime signal near the upper edge

Set r=floor(log₂ C)≥3, τ=1−1/r, τ₋=1−1/(r−1), and assume b<τ. For **every** fixed σ with max(b,τ₋)<σ<τ,

    log E_σ(M_f)=log E_σ(V)+o(log X),

with the same all-prime V as in T14, independent of r. Thus T20's three-register score applies at those shifts even at higher caps.

Proof. Use W=X^(1/(r+1)), G_W=ζJ_W and R=F_X/G_W−1. For q≥2 and dyadic U≥1,

    ∫_{|t|∼U} |R(σ+it)|^q dt
        ≪_η U^(max(1,q(1−σ))+η).                                  (25.1)

Include bounded heights in the initial block. Indeed the qth integral of each D_M block costs at most

    U M^(1−qσ) min(M,U)^(q−2) log(2M)

by the second moment and supremum. For M≤U maximize the power M^(q(1−σ)−1) at an endpoint. For M>U sum geometrically. Minkowski, the bounded J_W reciprocal and T11 of Run 107 give (25.1). Thus powers R^k/s with k≤r−1 have uniformly bounded squared integral on σ, also after multiplication by 1/ζ or 1/G_W. The same holds on fixed lines to the right.

Through X the formal inverse is Σ_{k=0}^r (−R)^k/G_W. Multiply by J_W, which preserves the log energy up to o(log X) by the two-sided dilation argument. The prime polynomial P=Σ_{p≤X}c(p)p^(−s) agrees through X with Σ_{k=1}^r (−1)^(k+1)R^k/k up to higher prime powers and the changed small primes, both of bounded absolute norm on σ by T7 and T49a. Accordingly

    J_W/F_X + r P/ζ

agrees through X with a series of bounded shifted energy on σ: the degree r terms cancel exactly. The error in the prime polynomial divided by ζ is controlled by dilation against M. Apply T11's causal transfer to P/ζ, which is valid for all fixed σ>Θ. This proves T25.

## T26. Height criterion at every cap

Under T25's hypotheses the ordinary exponent tends to 2τ−1 **if and only if** there exist heights |t|=X^(1/r+o(1)) such that

    |Σ_{p≤X} c(p) p^(−σ−it)| ≥ X^(1−σ−o(1)).                          (26.1)

The same equivalence holds for a suffix Y<p≤X, with or without the weight p^(−σ) (threshold X^(1−o(1)) without it). One may use |t|≤X^(1/r+o(1)) instead. Here and below heights and suffixes may vary with X.

### Proof of necessity

T23a generalizes to |D_c(y)|≤y^τ X^o(1) uniformly through X. On any fixed σ′>τ the estimate (25.1) at q=r has exponent 1+η. For lower powers use Hölder. The same half-integer tapered inversion applied to the log polynomial gives the bound by taking σ′ down to τ. Thus, with Q=X^(τ−σ), the prefix norm of D_c on σ is at most Q X^o(1). It is at least Q X^(−o(1)) by the ordinary lower hypothesis, T25 and the bounded causal map D_c↦V.

Let D* be D_c restricted to [1,X] and zero elsewhere, and S_r the summatory coefficients of R^r. On this prefix D_c differs from (−1)^(r+1) S_r/r by a function of bounded shifted norm, by (25.1) and the absolute error in T25. Consequently

    |⟨S_r,D*⟩_σ| ≥ Q² X^(−o(1)).

The inner product equals the vertical pairing of R^r/s with the conjugate of

    (P(s)−D_c(X)X^(−s))/s

on Re s=σ with measure dt/(2π). To justify this even when R^r/s lacks a global squared integral on σ, first apply two uniform causal delays of length h to S_r as in T11. On a far absolute line the smoothed series inverts directly. Shift this inversion against the compact test D*(x)x^(−2σ)dx/x; the analytic test transform on the shifted contour is ∫₁^X D*(x)x^(s−2σ)dx/x. One may use any fixed larger number of delays first to dominate polynomial horizontal growth. For each fixed X the limit h down to zero on the prefix follows by bounded convergence away from the finitely many jumps. On the vertical line the product is absolutely integrable by (25.1) at q=r since r(1−σ)<2 and the test transform is O_X(1/|s|). Dominated convergence gives the stated pairing.

For fixed small δ>0 put N=X^(1/r). Below height N X^(−δ), (25.1) at q=2r gives a square-root integral norm for R^r/s of at most

    (N X^(−δ))^(r(1−σ)−1+o(1)),

a power smaller than Q. Pair with D* by Cauchy. Above N X^δ use the absolute polynomial bound O(X^(1−σ)) on the test numerator. By (25.1) at q=r this tail costs at most

    X^(1−σ) (N X^δ)^(r(1−σ)−2+o(1)),

a power smaller than Q². On the intervening band the same estimate with lower endpoint N X^(−δ) forces the maximum of the test numerator to be at least X^(1−σ−O(δ)−o(1)). The endpoint term is O(Q X^o(1)), smaller by a power. Diagonalizing δ gives (26.1).

### Sufficiency

The integration identity of T24 on [Y,X] and the generalized pointwise bound imply E_σ(V)≥Q² X^(−o(1)). The same holds for E_σ(M_f) by T25, while E_(τ+η)(M_f) is bounded for fixed η>0 by (25.1) applied to the full inverse polynomial there. Thus the part up to X^(1−δ) is negligible if η is small enough in terms of δ. On the remaining part the ordinary energy gains X^((1−δ)(2σ−1)), giving lower exponent 2τ−1 as δ decreases. The upper follows from the same bound at τ+η. These estimates also force the height exponent 1/r. The suffix conversion in T24 applies verbatim with the new σ and τ.

## T27. One-sided finite grid, full unweighted prime sum

Retain T25's assumptions. Put L=log X, N=X^(1/r), and select either fixed sign e=±1. Form

    C_k=Σ_{p≤X} c(p) cos(k log p/L),
    B_e(X)=1+max_{0≤k≤ceil(√X), k integer} max(0,e C_k)/(1+k/(NL)).

Then the inverse exponent tends to 1−2/r **if and only if**

    log B_e(X)/log X → 1.

Each sign alone works. All inputs are at the same X. No suffix maximization, fractional prime weights, phase parameter or unknown threshold exponent enters the score. The height penalty allows a fixed finite grid rather than setting an unknown subpower margin.

Proof. If the score has exponent one, a maximizing k satisfies k≤NL X^o(1) since |C_k|≤CX, and the full unweighted complex sum at t=k/L has magnitude ≥X^(1−o(1)). Apply T26 with the unweighted suffix starting at one.

Conversely take t from (26.1) and let j be the nearest integer to tL. Write u_p=log p/L and θ=tL−j. Fix 0<δ<1/8. Delete p<X^(1−δ) from the weighted sum at absolute cost O(X^((1−δ)(1−σ))). To recover the weighted reading smoothly choose χ supported inside (1−2δ,3/2), equal to one on [1−δ,1], between zero and one. The transition range below 1−δ costs the same bound. For the smooth periodic multiplier on [−π,π]

    m(u)=χ(u) exp(σL(1−u)) exp(−iθu)

the sum Σ c(p) exp(−iju_p)m(u_p) thus has magnitude ≥X^(1−o(1)). Replace the complex samples by twice the real ones: twice the cosine is the sum of the positive and negative exponentials, and m(−u_p)=0 for every p. In detail the convolution of 2C_{j+l} with the Fourier coefficients in m(u)=Σ m_l exp(−ilu) equals this complex sum exactly. Integration by parts gives for each fixed A

    |m_l| ≪_{A,δ} X^(2δσ) (1+L)^A (1+|l|)^(−A).

Truncating to |l|≤X^δ has negligible error by choosing A sufficiently large, using |C_k|≤CX. The coefficient sum is ≤X^(2δσ+o(1)). Thus some absolute cosine reading near j has size ≥X^(1−2δσ−o(1)).

To force either sign use a nonnegative rapidly decreasing sequence w_l with w₀>0 whose periodic Fourier sum vanishes on 1/2≤|u|≤π. For example square the absolute values of Fourier coefficients of a smooth nonnegative bump supported inside (−1/8,1/8); the periodic autocorrelation gives the support assertion. For every k,

    |Σ_l w_l C_{k+l}| ≪_C √X,

since only primes below √X remain. Terms beyond |l|>X^δ are negligible by rapid decay. A large reading therefore forces one of opposite sign within that distance of comparable size up to a fixed factor, by the bounded sum of weights. Take δ additionally smaller than 1/(2r). Both indices have magnitude X^(1/r+o(1)), and C is even. Both fit the grid for large X and the penalties are subpower. Sending δ down proves T27.

## T28. Integer quartic grid, one sign, no trigonometry

For integer X≥2 let M=ceil(X^(1/r)), K=floor(√X), and e either sign. At each k=0,…,K and each prime p≤X find the unique integer j≥0 with

    X^(4j) ≤ p^(kX) < X^(4j+4).

Set z=j mod X, d=z(X−z), and accumulate

    Y_k = Σ_{p≤X} c(p) (7X⁴ + 30X² d − 360 d²).
    I_e = 1 + max_{0≤k≤K} floor( M max(0,eY_k)^4 / ((M+k) X^16) ).

Then under T25's hypotheses

    inverse exponent → 1−2/r     iff     log I_e / log X → 4.

This score is entirely integer and either sign can be selected in advance. The large powers defining j specify exact comparisons; an efficient approximation preserving the exponent is given below.

### Proof and reason for the quartic

Use the T27 proof with u_p=(π/2) log p/L and grid t=kπ/(2L). The multiplier support in that proof is scaled by π/2, still inside (0,π), and primes above √X have u_p≥π/4. Change the penalty to w(k)=(1+k/M)^(1/4); the same equivalence holds as a power loss in k/M still costs a power of X, and logarithms in the old grid length are subpower. Write C_k=Σ c(p) cos(k u_p). We may maximize e C_k/w(k) over all nonnegative integers when the maximum is X^(1−o(1)): it is attained since the ratio tends to zero, and any maximizer has k≤X^(1/r+o(1))<K.

For fractional x in [0,1] write v=x(1−x) and define the periodic quartic W(x)=7+30v−360v². Its constant coefficient is zero. Integrating four times by parts gives

    W(x)=(1080/π⁴) Σ_{m≥1} (m^(−4)−λ m^(−2)) cos(2πm x),
    λ=π²/36.

The initial trial 1+2v−40v² would have λ=π²/60 and a positive second harmonic, so it was replaced by the displayed coefficients. Here 1/4<λ<5/18. All higher coefficients are negative. Their absolute sum after weighting by m^(1/4), with the common prefactor omitted, is ≤λ Σ_{m≥2} m^(−7/4)≤4λ/3<1−λ.

Take a maximizer k of e C_k/w(k) in the large-reading case. The weighted quartic sum Σ c(p) W(k u_p/(2π)) at k, multiplied by e/w(k), is at least the cosine maximum times (1080/π⁴)(1−λ−4λ/3)>0, since e C_{mk}≤w(mk) times that maximum and w(mk)/w(k)≤m^(1/4). Conversely the absolute weighted quartic maximum is at most a fixed multiple of the absolute weighted cosine maximum by summability with that same weight ratio. Thus an exponent-one quartic maximum of either sign suffices, and maximal inverse energy forces it for each sign separately.

The integer comparison rounds the argument down to a multiple of 1/X before taking its fractional part. Periodic W is Lipschitz, so the normalized sums Y_k/X⁴ have uniformly O_C(1) error. Raising the positive weighted reading to the fourth power and rounding gives exactly the stated score. No test requires evaluating the Fourier expansion.

### Smaller operands

One may instead use a dyadic approximation to log p/log X of absolute error X^(−2). Multiplication by k/4 and rounding down on the same 1/X grid gives a uniform O(1/X) circular error. For example reduce each log of n by its binary length to log y plus an integer multiple of log 2, 1≤y≤2. For t=(y−1)/(y+1) use the first 8 ceil(log₂(2X)) terms of 2 Σ_{j≥0} t^(2j+1)/(2j+1). The omitted sum is ≤3·3^(−16 ceil(log₂(2X))) before binary rescaling. Compute the ratio rationally then round to 4 ceil(log₂(2X)) binary places. The denominator log X≥log 2 and the length factor preserve the X^(−2) error bound. This uses only polynomially many bits in log X per arithmetic operand.

### T28a. Finite grid arithmetic

Independent check quartic.py, quartic.out at X=256, r=3, M=7, k from zero through 16. Use c(p)=1 for 7≤p<50 and −1 thereafter, zero below 7. All 867 integer comparisons (bit length of p^(256k) against powers of 2^32) agreed with the 72-term rational log series and 36-bit ratio route. The positive integer score was 3796831726 at k=2, the negative 3681077442 at k=4. Exact agreement of floors on this input is stronger than the uniform circular approximation used by the proof. Native TWO108_GRID (grid.json, grid.return) returned COMPLETED, EXACT_LOG_EXPRESSION for the positive/negative score ratio in logarithms, result_ref cb7b8bde352b44fa83d21818e9d8ac1e4050357b89d02672139a8bb26fe7f5e4. This ordinary submission used the independent enumeration as operands because no quartic prime-grid operation is listed.

## T29. A finite observation of either sign for every intermediate energy

The height criterion T26 addresses the largest possible exponent. The following finite sum measures the entire shifted energy, including smaller powers. It uses an endpoint-corrected prime reading and requires no dominance of a single frequency.

For fixed 1/2≤σ<1 and X≥3 let L=log X, K=ceil(L X^(1−σ)), t_k=kπ/(2L). Define

    C_k=∫₀^L e^(−σv) V(exp v) cos(t_k(v+L)) dv,
    Q_e=1+(1/L) Σ_{k=0}^K max(0,e C_k)²,     e=±1.

Then Q_e is comparable to E_σ(V) by positive constants depending only on σ and the bound C on the weights. In particular under T25's hypotheses,

    log E_σ(M_f)=log Q_e+o(log X)

for either sign separately when σ>max(b,τ₋). For r=3 use T14 at σ≥b as well. The following proof of comparability holds for any bounded signed prime weights.

### Exact prime readings

With s=σ−it_k, D_c(X)=Σ c(p), F(X)=Σ p c(p) over p≤X, the integral is the real part of

    i^k [ (s−1) P(s)/(s(s+1)) + X^(−s) (D_c(X)/s − 2F(X)/(X(s+1))) ].

Indeed each prime contributes 2p exp(−v)−1 above log p. The endpoint terms remove the future tail even at k=0. The quarter-turn factor is essential for the one-sided argument.

### Why either sign works

On [0,2L] put g(u)=0 before L and g(u)=exp(−σ(u−L))V(exp(u−L)) thereafter. Extend evenly with period 4L. Its normalized Fourier coefficients are C_k/(2L), with C_{−k}=C_k. Parseval gives Σ_{k∈ℤ} C_k²=2L(E_σ(V)−1). In angle θ=πu/(2L), multiply by the periodic triangle (1−2|θ|/π)_+ on [−π,π]. The product vanishes. The triangle has nonnegative Fourier coefficients w_j by its representation as a normalized interval self-convolution, w₀=1/4 and Σw_j=1. Thus w*C=0. For C=C⁺−C⁻ with nonnegative parts,

    (1/4) ||C⁺||₂ ≤ ||w*C⁺||₂ = ||w*C⁻||₂ ≤ ||C⁻||₂,

and conversely. Each sign supplies at least 1/17 of the total square. The shift by L gave a fixed fractional gap on the period, and reflection avoids a jump at the terminal endpoint.

### Finite cutoff

For 0<h≤X^(σ−1), translation of g by h changes its squared L² norm of the **difference** over one period by at most

    O_C,σ( h² X^(2−2σ) + h Σ_{n≤X} n^(−2σ) ).

Indeed on the smooth pieces the derivative is O_C(exp((1−σ)v)) in the original log coordinate. Cauchy on intervals of length h and integration give the first term. The jumps are bounded by C n^(−σ) at log n. On a log interval of length h above log n there are O(1+hn) possible integer sites. Squaring the jump sum by Cauchy and integrating costs O_C(h Σ n^(−2σ)(1+hn)), absorbed in the display. For intervals crossing a reflection split into the two pieces; there is no extra jump because the one-sided limits coincide. This bound is O_C,σ(1), including at σ=1/2.

Average the translation formula by Parseval for h from zero to L/K. Each |k|>K receives weight 2(1−sin z/z), z=π|k|/(2K)>π/2, bounded below by a positive constant. Thus Σ_{|k|>K} C_k²=O_C,σ(L). Removing this tail and keeping only nonnegative k changes the lower comparison by a fixed factor and additive constant, absorbed by the initial one. This proves T29.

## T30. Sparse integer samples, no transform needed

The prime observation itself needs only O_σ(X^(1−σ)) deterministic prefix queries for constant-factor energy, saving the logarithm in T29. A query at n returns D_c(n)=Σ_{p≤n}c(p), F(n)=Σ_{p≤n}p c(p). The complexity counts queries given access to those two prefixes.

Split [1,X) at dyadic boundaries. On [Y,min(2Y,X)), Y=2^j, put ε=(1−σ)/2 and choose

    h_Y=max(1, floor(Y^σ (Y/X)^ε)).

Use consecutive integer intervals of length h_Y, shortening the final one if needed. For [n,n+l) query the left endpoint. Then

    1 + Σ l (2F(n)−nD_c(n))² / (n² Y^(1+2σ))

is comparable to E_σ(V), uniformly in X for bounded weights. Indeed throughout each interval |V(x)−V(n)|≪_C l from the derivative bound and at most l jumps. The squared error in the weighted norm over each block is O_C(h_Y² Y^(−2σ)), summable since it is dominated by a constant times Y^(−2σ)+(Y/X)^(2ε). Replacing x by Y in the norm weight costs a fixed factor. The number of queries is

    O(Σ_Y (1+X^ε Y^(1−σ−ε)))=O_σ(X^(1−σ)).

For fixed rational σ the interval lengths can be obtained by integer powers and comparisons. Replace Y^(1+2σ) by 2^floor(j(1+2σ)) and floor each resulting summand after multiplication by X², dividing the accumulated total by X² and rounding down at the end. Loss before the last rounding is at most 1/X. Adding one retains comparability. The operands use O_{σ,C}(log X) bits. In particular at the critical weight only O(√X) two-register readings suffice, with no advance list of changed primes.

## T31. Sampling exponent is necessary for arbitrary prime streams

This result concerns deterministic exact prefix queries to (D_c,F), with arbitrary c(p)∈{−1,0,1}. The bounded discrepancy and multiplicativity hypotheses of the inverse problem are **not** imposed in this observation lower bound. For every fixed 1/2≤σ<1 and δ>0, at most X^(1−σ−δ) adaptive queries cannot guarantee even a subpower multiplicative approximation of E_σ(V) for all such streams.

Proof. Follow the algorithm's queries on the zero stream, rounding query positions down, and partition the integers into consecutive cells ending at these positions and at X. Put K=1+number of queries. We use primes between X/16 and X. There are ≫X/log X of these for large X. For an elementary verification write θₚ(t)=Σ_{p≤t}log p. The central binomial coefficient at 2m has log ≥2m log 2−log(2m+1) and each prime valuation at most floor(log(2m)/log p) by the factorial formula. The prime powers beyond the first contribute O(√X log X) at 2m≤X. Thus θₚ(X)≥(log 2−o(1))X. Conversely θₚ(2m)−θₚ(m)≤2m log 2 by divisibility into the central binomial coefficient. Summing on powers of two gives θₚ(t)≤4t log 2. These bounds prove the count.

Let P_i be the prime count in each cell after restricting to this band. Ignore cells with P_i<2J, J=ceil(16 log₂ X). Discarded primes number O(K log X)=o(X/log X). In each remaining cell partition its ordered primes into J consecutive groups of equal size m_i=floor(P_i/J), leaving the remainder unused. Among 2^J subsets of groups, two have identical total prime count and identical prime sum since the pair has at most (X+1)(X²+1) values. Subtract the subset indicators to obtain signs on groups, nonzero on at least one group. Each cell contributes zero to both registers at its endpoint. The assembled stream therefore gives exactly the zero transcript even for adaptive choices.

For the first nonzero group in a cell the preceding registers vanish. From its middle to its last prime all contributions have the same sign, and 2p/x−1≥1/2 when p≥3x/4. To ensure this for every such contribution, first subdivide all cells further at a fixed geometric mesh of ratio at most 4/3 in [X/16,X]. This adds only O(1) cells. The interval from the middle to the last prime has length ≫m_i when m_i≥4. For m_i<4 simply discard these cells as well, losing O(K log X) primes. Thus the total energy is at least

    1 + c X^(−1−2σ) Σ_i m_i³
      ≥ 1 + c′ X^(2−2σ)/(K² log⁶ X),

by the power mean inequality and Σ m_i≫X/log² X. This exceeds the energy of the zero stream by a positive power for the indicated K. Both streams have identical outputs, proving T31. Hence the sampling exponent in T30 is optimal in this query model.

## T32. Random queries reduce the exponent by one third

In the arbitrary prime-stream query model of T31, set α=2(1−σ)/3. For fixed relative error 0<η<1 and confidence 1−δ, a randomized approximation of E=E_σ(V) needs at most

    O_{C,σ}(η^(−2) X^α log(2/δ))

queries. Conversely already factor two with success probability 2/3 on every input requires Ω_σ(X^α/log² X) queries. Thus the exact power is α. At σ=1/2 this changes the deterministic square-root cost to cube-root cost. The upper bound applies to all the bounded streams in the preceding arithmetic theorems. The lower bound uses arbitrary prime weights.

### Upper bound

Between integers V has derivative bounded in absolute value by 2C, and each jump is ≤C. Thus |V(x)−V(y)|≤3C(|x−y|+1), and |V(x)|≤Cx. A value of magnitude H≥12C at x forces magnitude at least H/2 on the preceding interval of length H/(12C), which lies above 1. Integrating gives

    |V(x)|³ ≪_C E x^(1+2σ)

also for smaller values by E≥1. Draw x with density p(x)=α x^(α−1)/(X^α−1) on [1,X]. A single query at floor x computes V(x) exactly from the two registers. The nonnegative observation Z=V(x)² x^(−1−2σ)/p(x) has expectation E−1 and is bounded by O_{C,σ}(X^α E^(2/3)), since (1+2σ)/3+α=1. In particular its variance is O_{C,σ}(X^α E^(5/3)). Averaging a sufficiently large constant times η^(−2) X^α independent observations and adding one gives relative error ≤η with probability at least 3/4 by Chebyshev. The median of O(log(2/δ)) such independent averages gives the claim by the binomial tail. This counts prefix queries; sampling real x can equivalently use its integer cell with the integrated cell weight and conditional expectation, which only reduces variance.

### Lower bound

In the fixed geometric subdivision of [X/16,X] in T31, one interval contains ≫X/log X primes. Divide them into disjoint consecutive packets of J m primes where J=ceil(16 log₂ X) and m=ceil(A X^((1+2σ)/3)) with sufficiently large fixed A. The number of packets is ≫X^α/log² X. In any one packet use the T31 equal-count equal-sum collision on J groups of m primes. Outside its interval the two registers vanish, and the first nonzero group gives energy ≥1+c m³ X^(−1−2σ)>4. On a run with fixed random bits and the zero stream, at most K of the packets are visited by K queries. For a uniformly chosen single active packet, the probability of hitting it is at most K divided by the number of packets, since until the first hit the transcript is identical. On the zero input success requires an answer ≤2 with probability at least 2/3. On each active input success requires an answer >2 with probability at least 2/3. Coupling the random bits forces hit probability at least 1/3 on average. This proves the lower bound.

The advantage comes from measuring the squared signal directly: a large reading persists for a proportional interval because both jumps and continuous slope are bounded. The uncertainty in the upper bound concerns sampling only, not any assumed randomness of the prime weights.

## T33. A positive causal kernel for all bounded-discrepancy multiplicative counts

The motivation is ONE O25–27's positive kernel and zero cancellation. Here the kernel is supported on the past, works for the actual adaptive count, and uses only the count and two scalar parameters. Throughout T33–35 take an arbitrary fixed discrepancy B and cap C, f multiplicative through X, extended by ones. No coefficientwise limit needs to be chosen.

Let t be log time and set A(t)=Σ_{n≤exp t}f(n), E(t)=A(t)−exp(t) for t≥0. Extend both by zero for t<0. Then |E|≤B+1. For any fixed 0<ε<1 choose a sufficiently large integer m=m(B,C,ε)≥4. With causal convolution and ordinary log-time derivatives define

    g(t)=exp(εt) t_+^m,
    K=(g′−g)*dA = g′+(g″−g′)*E.

The identity follows by distributional differentiation of the causal exponential and E, including the jump at zero. For all sufficiently large X uniformly in the history,

    K(t) ≍ exp(εt) t^(m−1)(1+t)       (t>0).

In particular the weight is positive at every positive time. It has no dependence on future values of f.

### Uniform real lower bound

Fix small δ>0 with δ(floor(2B)+1)<1 and δ(floor(log₂ C)+1)<1. Set W₀=X^δ. By the consecutive-zero CRT and enhancement argument of Run 107 T44 and T49, only a bounded number of bases have changed powers through W₀. Copy their local values through W₀, using ones elsewhere, to obtain G=ζJ agreeing with F_X through W₀. For every fixed α>0 the absolute coefficient norm of J at α is bounded uniformly by geometric sums. Hence G has summatory function J(1)y+O_α(y^α) for 0<α<1 by floor convolution. Agreement gives J(1)−1=O_α(W₀^(α−1)).

Put Δ=1−J(1). The coefficients of F_X−G−Δζ have partial sums O_α(y^α) above W₀, and below W₀ their sums are −Δ floor y. Partial summation, or subtracting the pole directly on the upper tail, gives on each fixed compact in Re s>0

    (s−1)(F_X(s)−G(s))=O(W₀^(−c))

for some c>0. In detail, with D(y)=Σ_{n≤y}(f(n)−[n]G), the integral starts at W₀, D(y)=Δy+O_α(y^α) there, and the continuation is sΔ W₀^(1−s)/(s−1) plus the integral of the error. Choose α smaller than the minimum real part. For real s∈[ε,1], J(s) is uniformly positive from the constant term of each nonnegative local count series and the bounded number of factors. Also (s−1)ζ(s)>0 there by the alternating series and the pole residue. Thus (s−1)F_X(s) is uniformly bounded below by a positive constant on that interval, with the value at 1 interpreted by continuity.

### Positivity proof

For t≤m/(1−ε) all terms in (g′−g)*dA are nonnegative. For t≤m/(2(1−ε)) the n=1 term alone gives a fixed lower multiple of the required bound. For the rest put s=ε+m/t, so ε≤s≤2−ε. Uniformly in that range,

    K(t)/g(t)=s+(s²−s)∫₀^∞ E(u) exp(−su)du + o_{m→∞}(1)
             =(s−1)F_X(s)+o_{m→∞}(1).

Indeed g^(j)(t−u)/g(t) for j=1,2 approaches s^j exp(−su) uniformly on bounded u by the binomial limit with m/t bounded. Globally each term of the differentiated polynomial has a bounded prefactor times exp(−εu)(1−u/t)^(m−j) on 0≤u≤t and vanishes after t. Dominated integration is uniform in E. For s above 1 the lower bound follows on a fixed neighborhood of one by the compact comparison and farther right from F_X(s)≥1. Choose m once to make the error smaller than half the uniform lower bound. The upper estimate for t≥1 follows from g′ and the exponential integral against bounded E, and near zero directly from the n=1 term. This proves T33.

### Inverse identity

Let U(t)=M_f(exp t) for t≥0, zero otherwise. Up to time log X all convolutions use the given inverse coefficients. Since dA*U is the unit step,

    K*U = h,        h(t)=g(t)−∫₀^t g(v)dv.

In particular |h(t)|≪exp(εt)(1+t)^m. This identity does not require an asymptotic estimate for the inverse.

## T34. Both signs, no endpoint loss

For any fixed nontrivial zero ρ=β+iγ with β≥1/2, every sufficiently large X and every admissible history, and for both signs separately,

    ∫₁^Y max(0,±M_f(x)) dx/x^(3/2) ≫
        { log Y           if β=1/2,
          Y^(β−1/2)       if β>1/2 }

for all Y₀≤Y≤X. Constants depend only on B,C,ρ. In particular each sign contributes ≫log Y to squared energy at the critical edge and ≫Y^(2β−1) above it. The critical assertion can use the fixed critical pair certified in FOUR F35–37. No simplicity or zero gap estimate enters the theorem.

### Following a zero

T33 gives a zero z_X of F_X with |z_X−ρ|≤X^(−c₁) for a fixed c₁>0. Here are details for possible collisions with local zeros. On a disk about ρ strictly in Re s>0 and avoiding 1, the functions G form a precompact family on smaller disks by boundedly many local factors and geometric tails. Every subsequential limit has a ζ factor and analytic local factors not identically zero: pass to fixed or escaping bases, and take a diagonal subsequence of the bounded local alphabet. Escaping bases give one, fixed ones are nonzero functions by their constant terms. Thus each limit has finite positive vanishing order at ρ. The orders are uniformly bounded by compactness (unbounded order would give an identically zero limit). On a subsequence converging to one limit choose a fixed boundary circle free of limiting zeros enclosing only ρ. Divide G by the monic polynomial of its interior zeros counted with multiplicity. The quotient is uniformly bounded below inside by the boundary minimum principle. One of those zeros is exactly ρ. With r₀=X^(−c₁), choose a circle of radius in [r₀/2,r₀] about ρ separated from all these zeros by at least r₀/(8d+8), where d is the bounded degree. On this circle |G|≫r₀^d. Choose c₁ smaller than the T33 power saving in X divided by the uniform degree bound plus one. Rouché gives the claim. Any failing subsequence would admit the above further subsequence, proving uniformity.

### Positive comparison

Choose ε=1/4 and let z=z_X. Since the Laplace transform of K is (s−1)F_X(s) m!/(s−ε)^(m+1) by T33 and continuation, it vanishes at z. Define

    L_z(v)=∫_v^∞ K(w) exp(z(v−w))dw
          =−∫₀^v K(w) exp(z(v−w))dw       (v≥0),

zero before zero. Uniformly |L_z(v)|≪K(v): for v≥1 use the first integral and Re z−ε bounded below, and below one use the second and T33. Now L_z′=zL_z−K with L_z(0)=0, giving

    (L_z*U)(t)=−exp(zt)∫₀^t exp(−zv) h(v)dv.

The full integral to infinity equals (z−1)m!/[z(z−ε)^(m+1)], bounded away from zero near ρ. Its tail after multiplication by exp(zt) is O(exp(εt)(1+t)^m). Thus |L_z*U|≫exp(βt) uniformly from a fixed t₀ through log X by the polynomial accuracy of z. Hence K*|U|≫exp(βt). Since K*U=h is smaller by an exponential factor, each of K*U⁺ and K*U⁻ is ≫exp(βt).

Multiply by exp(−t/2) and integrate through log Y. The kernel K(v)exp(−v/2) has uniformly bounded integral, proving the displayed first-moment bounds. For the squared mass at β=1/2 use Cauchy on the full interval. For β>1/2 use pointwise Cauchy in the last weighted convolution at t=log Y, since K(v)exp(−v/2) also has bounded squared integral. All estimates use only the prefix through Y.

## T35. Exact endpoint sign comparison and a finite zero exclusion

Perturb T33's g at ε=1/4 by adding λ t_+ with λ>0 sufficiently small. The additional kernel divided by λ equals 1+E(t)−∫₀^t E(v)dv for t>0 (use the causal derivative). It is O_B(1+t) and equals 1−t until log 2. Therefore the modified K is uniformly comparable to exp(t/4)(1+t)^m on t≥0 including its right limit at zero. The new transform factor is

    G₀(s)=m!/(s−1/4)^(m+1) + λ/s².

Take λ avoiding its vanishing at any zeta zero of real part ≥1/2. This is possible since each fixed zero excludes at most one value. For large |s| in the strip 3/8≤Re s≤9/8 its modulus is uniformly comparable to |s|^(−2). The corresponding h still satisfies the T33 upper bound. Below, K,g,h mean this perturbation.

### T35a. Comparing the full masses

Write I_±(X)=∫₁^X M_f^±(x) x^(−3/2) dx. Then |I_+(X)−I_−(X)| need not be evaluated: the two positive quantities satisfy I_+ ≍ I_− uniformly as X grows. Indeed put k=K exp(−t/2), u_±=U^± exp(−t/2). Integrate k*u_± through L=log X and also add its value at L. The resulting weight on u_±(v) is

    k(L−v)+∫₀^(L−v) k(w)dw,

bounded above and below by fixed positive constants. The two resulting readings differ by O(1) by the h bound after normalization. Both diverge by T34, proving comparability. No padding of the endpoint is involved.

### T35b. Moving zeros

There exist constants a₀,c₀>0 depending on B,C such that every zeta zero ρ=β+iγ with β≥1/2 and T=3+|γ|≤X^a₀ satisfies

    1+I_±(X) ≥ c₀ X^(β−1/2) T^(−3).

Consequently for either sign

    (β−1/2) log X ≤ log(1+I_±(X)) + 3 log T + O_{B,C}(1).

By increasing the height coefficient to max(3,1/(2a₀)) the inequality extends to every T by the trivial β≤1. The same coefficient 3 applies in the polynomial height range just stated.

Proof. Put r₀=(log T)/L and take a₀ small enough that r₀<1/16. We claim F_X has a zero z within r₀ of ρ. For bounded heights this follows from T34. At larger heights use G=ζJ of T33 and a center c+iγ, where c≥3 is fixed with C/(2^c−1)<1/2. On radius c−1/8 with |γ|>2c+2 the function is analytic and polynomially bounded in T by the bounded local factors and continuation of ζ via the floor discrepancy. Its center modulus is bounded below by a positive constant by the Euler product and absolute dominance of each local constant term. Moving the center sufficiently far right matters when C is large.

Jensen bounds the number of zeros inside radius c−1/4 by O_{B,C}(log T). Choose an intermediate radius between c−1/3 and c−1/4 free of boundary zeros. Divide by its disk Blaschke factors for all interior zeros. The quotient is zero free, bounded by T^O(1) by the maximum principle, and bounded below at the center by a constant. Harnack applied to a positive constant times log T minus the log modulus gives a lower bound T^(−O(1)) on radius c−3/8. The disk of radius r₀ about ρ lies there. Each removed factor has modulus at least a fixed constant times distance to its zero there. Average the log of the product lower bound over circles about ρ with radii in [r₀/2,r₀]: for each zero w use ||ρ−w|−r| as the minimum distance, whose logarithm averages at least log r₀−O(1) by scaling and integrability of log. Hence on a whole such circle

    |G| ≥ exp(−C₁ log T (1+log(1/r₀))).

Meanwhile the T33 tail integral on Re s≥3/8, away from 1, costs O(T W₀^(−1/4)) taking α=1/8. Since y(1+log(1/y)) tends to zero at zero, choose a₀ so small that C₁ y(1+log(1/y))+y<δ/4 with fixed slack for 0<y≤a₀. Here y=log T/L and W₀=X^δ. Rouché now proves the claim without any separation hypothesis.

Apply T34 with z. The lower amplitude |(z−1)G₀(z)/z| is ≫T^(−2) uniformly at high zeros and bounded below for bounded heights by the choice of λ and T34's convergence there. The comparison |L_z|≪K is uniform since Re z≥3/8 and the two integral formulas need no bound on Im z. At time L this gives

    K*|U|(L) ≫ T^(−2) exp(βL−r₀L) − O(exp(L/4)(1+L)^m).

The second term is negligible by shrinking a₀ below 1/16. Split signs by K*U=h and divide by exp(L/2). Since k is bounded and exp(−r₀L)=1/T, the two resulting inequalities prove T35b.

## T36. Improved height cost without exponential sums for the adaptive count

For any fixed η>0 one may replace T³ by T^(3/2+η) in T35b on T≤X^a for sufficiently small a=a(B,C,η). On the shorter range log T≤a log X/log log X one may use T^(3/2) itself. ONE's ordinary-count extractor bounds motivated estimating the variation of the adaptive kernel.

Use a different perturbation of the T33 kernel: add λ(1−exp(−t)) for t≥0 to g. Its added K divided by λ is

    K₁(t)=exp(−t)+E(t)−2∫₀^t exp(−(t−v)) E(v)dv.

It is bounded uniformly and equals 2exp(−t)−1 before log 2, so the positivity argument applies. The new transform factor adds λ/[s(s+1)], and λ can again be chosen to avoid vanishing at bounded zeta zeros; the high amplitude remains ≫T^(−2).

The original smooth part K₀ of T33 has derivative O(exp(t/4)(1+t)^m) since m≥4 allows one more derivative under the convolution. Its tail integral in L_z is therefore O(T^(−1) exp(t/4)(1+t)^m) by integration by parts. For K₁ use that the total variation on [v,v+1] is O(exp v) by nonnegativity of the counts and the bound on E. Its oscillatory integral on that unit interval, with kernel exp(z(t−w)) and v≥t, is bounded by

    O( exp(−Re z (v−t)) min(1,exp(v)/T) ).

This follows by direct absolute integration and Stieltjes integration by parts. Summing the intervals starting at v=t+j, and using min(1,y)≤y^(1/2−θ) at any fixed small θ>0, gives |L_z(t)|≪_θ T^(−1/2+θ) exp(t/2) if Re z≥1/2−θ/2.

For the exact half power there is a refinement. If Re z≥1/2−d with 0≤d<1/8, split the unit sum at j=log T−t. The increasing part and the decreasing part are geometric (use the weaker exponent 1/2−d throughout). Thus

    |L_z(t)| ≪ T^(−1/2+d) exp(t/2).

To turn this into separate signs one must retain a positive comparison at that same weight. Use T33 again with ε=1/2 and the bounded perturbation K₁. Its normalized weight is ≥c and ≤C(1+t)^m, which would cost a power of log X when transferring from one sign to the other. Instead use the already proved **full mass comparison** T35a: at time log X the new L_z estimate directly gives I_++I_− ≫ X^(β−1/2−d) T^(−3/2−d) after absorbing the h tail, and T35a splits this bound without logarithmic loss. The extractor throughout uses ε=1/4; no change of its smoothing rate is required.

Choose the Rouché radius d=η′ log T/log X with sufficiently small η′≤η/2. The argument of T35b still applies by shrinking a; the loss X^d T^d is at most T^η. On the stated shorter range use d=1/log X instead: the radial lower bound costs exp(−O(log T log log X)) and the same tail estimate wins for sufficiently small a. Both X^d and T^d are then bounded. This proves T36.

## T37. Transferring ONE O33 to adaptive counts

For each η>0 there is a>0 such that for T≤X^a the T35 bound improves to

    1+I_±(X) ≫ X^(β−1/2) / T^(7/6+η).

For log T≤a log X/log log X the denominator can be T^(7/6) log T. We use the elementary exponential sum proof in Run 108 ONE O33 only for the ordinary integer count. No cancellation at the adaptive coefficients is assumed.

Take the extractor kernel k_f=(1−t)1_{t≥0}*dA with the first factor understood as a function of its own argument. Then k_f=1+E−∫E on positive times and k_f*U=t−t²/2. For z the perturbed zero of T36 let

    L_{f,z}(v)=∫_v^∞ exp(z(v−w)) k_f(w)dw,    v≥0.

It vanishes at zero. Write d for the Rouché radius in T36, so Re z≥1/2−d. We claim

    sup_{v≥0} exp(−v/2)|L_{f,z}(v)| ≪ T^(−5/6+d) log T

for sufficiently small a. At bounded heights use the trivial integral bound.

### Ordinary extractor away from its zeros

Let k₀ be the kernel for f≡1. Extend the tail formula to all real v using k₀=0 before zero. For x=exp v≥1, the calculation of ONE O33 at a general z gives

    L_{0,z}(v) = k₀(v)/z + {x}/z²
                   − x^z (z−1)(R_z(x)−ζ(z))/z²,
    R_z(x)=Σ_{n≤x}n^(−z)−x^(1−z)/(1−z).

The extra ζ term is essential since z need not be an ordinary zero. It is the nonzero initial value exp(zv)(z−1)ζ(z)/z² from the full kernel transform. For x≥T the Euler remainder after subtracting ζ is O(x^(−Re z)) by ONE O33's Fourier partial integration. For 1≤x<T subtract at T and use the same elementary dyadic exponential sum estimate there, O(√M T^(1/6)) on subintervals of [M,2M] up to T. The weight factor (x/M)^(Re z−1/2) is bounded by T^d up to a constant. Thus

    x^(Re z−1/2) |R_z(x)−ζ(z)| ≪ T^(1/6+d) log T.

This also bounds |ζ(z)| at x=1 since |Im z| is large. It follows that for v≥0 the ordinary extractor satisfies the claimed bound after multiplication by exp(−v/2), and for v<0 its modulus is ≪exp(Re z·v) T^(−5/6+d) log T.

### Replacement on the short initial interval

Use G=ζJ of T33, J=Σ j(n)n^(−s), agreeing through W₀=X^δ. Its kernel is

    k_G(v)=Σ j(n) k₀(v−log n).

Integrating the tail gives the same expansion with L_{0,z} on the whole real line. Absolute interchange follows from k₀(v)=O(1+v) on positive times and the bounded norm of J at 1/8. The terms n≤exp v after weighting by exp(−v/2) cost a sum of |j(n)|n^(−1/2); those with n>exp v cost at most Σ |j(n)|n^(−min(Re z,1/2)). Both are bounded. Hence the estimate holds for G. For the difference use k_G(w)≪(1+w)exp(w/8), k_f(w)≪1+w and equality below log W₀. For w≥v and Re z≥3/8,

    exp(−v/2+Re z(v−w)) ≤ exp(−3w/8).

Integrating from log W₀ gives O((1+log W₀) W₀^(−1/4)), negligible after reducing a. This proves the claim.

Finally L_{f,z}*U has leading magnitude exp(Re z·L) |(z−1)/z³| by the same differential equation as T34. The tail costs O((1+L)²) and is absorbed on the indicated ranges. Apply the claim and T35a. The loss X^d T^d is absorbed as in T36, reserving part of η for the logarithm. This proves T37.

## T38. Recovering multiplicity from clusters, both signs

Let ρ be a fixed nontrivial zero with real part β≥1/2 and multiplicity l. T34 strengthens uniformly to

    I_±(Y) ≫ (log Y)^l                     if β=1/2,
    I_±(Y) ≫ Y^(β−1/2) (log Y)^(l−1)       if β>1/2.

The corresponding lower bounds on the separate squared masses are (log Y)^(2l−1) and Y^(2β−1)(log Y)^(2l−2), respectively. The perturbation may split the zero into distinct simple zeros.

Proof. The Rouché circle of T34 contains at least l zeros z₁,…,z_l of F_X counted with multiplicities, all within X^(−c₁) of ρ. For the original smooth positive K of T33 let [z₁,…,z_l] denote the divided difference in z of order l−1, defined by the contour integral of the function divided by ∏(z−z_j), with measure dz/(2πi). Apply it to the analytic tail extractor L_z(v) of T34. On a fixed small circle about ρ, tails cost O(K(v)) for v≥1 by Re z>ε. At v near zero use

    L_z(v)=exp(zv) K̂(z)−∫₀^v exp(z(v−w))K(w)dw.

The first term has zero divided difference because the denominator divides K̂ with multiplicity. Hence the divided extractor is dominated by a constant times K everywhere. In its convolution with U the analogous initial term K̂(z)∫₀^t exp(z(t−w))U(w)dw disappears for the same reason. What remains is the negative divided difference of

    exp(zt) H(z),     H(z)=(z−1)m!/[z(z−ε)^(m+1)],

up to O(exp(εt)(1+t)^m) by bounding the divided tail on the fixed circle. For large fixed t₀≤t≤log X the main divided difference equals

    exp(ρt) t^(l−1) ( H(ρ)/(l−1)! + O(1/t + t X^(−c₁)) ).

Indeed on the circle |z−ρ|=1/t put w=t(z−ρ); the denominator after scaling is w^l(1+O(t X^(−c₁))) and H varies by O(1/t). Thus K*|U| dominates exp(βt)t^(l−1) and the signed response h is negligible. Apply the same integration and Cauchy arguments as T34. This proves T38.

### T38a. Local factors and converging histories

The very same estimate with β replaced by min_j Re z_j follows for any fixed-size cluster of zeros of F_X at imaginary distance bounded away from zero in a fixed compact in Re s≥1/2, provided their diameter is o(1/log X). Use one node as the center of the scaled circle. In particular, for any fixed nonreal zero of the limiting local multiplier in Re s≥1/2 the procedure applies whenever its approximating G zeros approach it with polynomial accuracy. Without a convergence rate one still gets a single-node bound with the actual moving real part. Positivity on the real interval in T33 excludes real zeros there.

## T39. A finite prefix has an exact periodic extension

For each fixed discrepancy B and integer cap C there is a constant α>0 such that every admissible multiplicative history through sufficiently large X agrees through X^α with an infinite **periodic** multiplicative history of the same discrepancy bound B and the same cap C. Its period is at most X^(1/2), all its local sequences are eventually constant, and the total number of transitions is bounded only in terms of B,C. This strengthens compactness by giving an actual power-length prefix with uniform bounds.

### Finite Fourier argument

Let N=floor(X^δ) with δ as in T33. Through N at most R=floor(2B)+floor(log₂ C) bases change by the CRT and enhancement counts (increase R to one if zero). At those bases continue each local sequence constantly from its final available valuation through N. At every other base use one. This defines g agreeing with f through N. Write g=1*c in Dirichlet convolution, so c(p^j)=g(p^j)−g(p^(j−1)). There are at most O_R((1+log N)^R) nonzero c(d), of modulus ≤C^R. Put H=Σ|c(d)|. For each prime power q=p^j≤√N at a retained base,

    N^(−1) Σ_{n≤N}(f(n)−1) exp(−2πin/q)
       = Σ_{q|d} c(d)/d + O(q H/N).

Indeed the multiples of d have complete phase cancellation over each complete block of q terms unless q divides d. In the latter case the floor error costs at most one. Let A_l=Σ_{k≥0} c(l^k)/l^k at each retained prime l; it lies in [1−1/l,C] by telescoping the nonnegative local count. Thus the main term is

    q^(−1) e_j ∏_{l≠p} A_l,      e_j=Σ_{k≥j} c(p^k) p^(j−k).

For an error uniform after multiplication by q we use q≤N^(1/3). Write D_n=Σ_{i≤n}(f(i)−1). Summation by parts replaces the left side by (1−exp(−2πi/q)) times the normalized Fourier coefficient of D, up to O(B/N). For each fixed p, frequencies 1/p^j through that cutoff are separated modulo one by at least N^(−1/3). Their normalized exponential vectors have unit norm and off-diagonal inner products O(N^(−2/3)) by geometric summation. Hence the squared Fourier coefficients of D sum to at most (1+o(1))B² by the Gram row-sum bound. Since q|1−exp(−2πi/q)|≤2π and the product of other A_l is at least 2^(−R), the squared e_j sum to O_{B,C}(1), absorbing O(log N) errors of size O(H N^(−1/3)+B N^(−2/3)).

Now c(p^j)=e_j−e_(j+1)/p. For p^j≤N^(1/6) both required frequencies were included since p^(j+1)≤(p^j)². The coefficients are integers, hence only O_{B,C}(1) transitions occur through N^(1/6), summed over the bounded list. Call a uniform integer bound J.

### Period and drift

Consider the J+1 disjoint intervals of prime-power arguments

    (N^(u/(2R)), N^u],   u=(2R)^(−i)/6,  i=0,…,J.

One has no transitions. Freeze every base at its last value through the lower endpoint, using one for primes not yet seen. The resulting infinite multiplicative function h agrees through N^u. Its period divides the product of the last transition powers on each base (use one if absent), hence is ≤N^(u/2). Indeed exact valuations below a terminal depth and divisibility by the terminal power determine every local value. Every residue occurs in the agreement interval, so 0≤h≤C. The discrepancy change over a full period is an integer. There are unboundedly many complete periods before N^u, so bounded discrepancy forces this integer to be zero for sufficiently large X. Thus |Σ_{n≤y}(h(n)−1)|≤B for every y. One may take α=δ(2R)^(−J)/12 to absorb rounding. All transitions were among the J counted above.

A stronger initial idea, that fixed small bases would necessarily stabilize through a power scale relative to a limiting history, fails. At prime two change the value to two at valuation j and to zero at every greater valuation, with all lower valuations one. The multiplier is 1+z^j−2z^(j+1), has value one at z=1/2, and the discrepancy is floor(x/2^j)−2floor(x/2^(j+1))∈{0,1}. Taking j growing arbitrarily slowly gives the constant limiting history. T39 retains the actual late transitions in the periodic extension.

## T40. Periodic zero patterns constrain later changes

Set b_D=floor(B), l=2b_D+1. No l consecutive sites can all vanish, since their discrepancy change would be −l. Let h be the limiting periodic count, or a T39 periodic extension with period P and all its transition depths already known. The following uses *exact* valuations, so later local changes cause no problem. Suppose a block of l residues contains k nonzero h sites. At each of the other l−k sites choose a base p and valuation j with h(p^j)=0 there. If a valuation exceeds the last transition depth take an actual lift with a finite such valuation. For a fixed h this means simply choosing a positive integer representative of the start and factoring that block. Let A be the lcm of the required p^(j+1). On that start class modulo A the l−k prescribed sites remain zero for f once those finitely many local values have stabilized. For moving h require explicitly that the selected powers are in its agreement range. Empty prescriptions give A=1.

For any k distinct additional prime bases outside A with zero powers q_i=p_i^j_i, one has

    A ∏ q_i ≫_k X

for sufficiently large X (the constant may also depend on l). Indeed assign the k sites bijectively to the powers, impose divisibility at the assigned offsets, and solve together with the fixed start class by CRT. In the resulting progression each assigned prime forbids just one residue of the progression index to keep its valuation exact. Inclusion-exclusion leaves at least N/2^k−2^k admissible indices among N consecutive indices, so a bounded number of progression shifts suffice. A smaller product would therefore realize l consecutive zeros. This proves the constraint without multiplying the modulus by the new base primes.

One can optimize the bound over periodic blocks. Put k(h)=min over l consecutive sites of the number of nonzero sites. If the limit has z bases admitting a zero, CRT can locate z consecutive zeros, so k(h)≤l−z. The block test also exploits repeated zeros of the same base, which need not use independent moduli. In particular if k(h)≤2 then all but at most one additional prime base are free of zero powers through X^(1/3+ε) for any sufficiently small fixed ε>0. The same works with moving patterns if A=X^o(1) and the number of prescribed bases is bounded. The condition is useful as a sufficient test whenever such a pattern is available; no assertion of attainability for each B is needed in the argument.

### T40a. Either sign through an enlarged cutoff

Suppose for fixed u≥1/2 the missing primes through X^(1/3+ε) number at most X^o(1)t^u up to every t in this range. Then the T4 upper exponent 2 max(b,u)−1 holds at every cap. This includes T40's k≤2 case with u=1/2. Only u<1 and b<1 need consideration.

Indeed project log(1+R) through X as in T25. On σ>max(b,u) a smooth nonnegative dyadic bump φ(n/N), supported on (1/2,4) and one on [1,2], has signed coefficient sum weighted by n^(−σ) bounded uniformly in N provided 4N≤X. Mellin inversion on σ gives this directly from the polynomial Σ_{j=1}^r (−1)^(j+1)R^j/j, which has polynomial growth there. The higher powers have bounded absolute norm as in T7. Choose W=X^(1/(r+1)) with r≥3, and consider dyadic N covering W<p≤X^(1/3). All contributing prime coefficients are c(p) above W and zero below. The specified side costs o(1) by the strict exponent margin and the enlarged cutoff. Hence the other side has bounded weighted mass per dyadic interval. Increasing σ by any fixed positive amount gives o(1) total mass above W by geometric summation. The quadratic truncation proof of T4 now gives the result. The same proof works with enhancements in place of losses.

## T41. Exact discrepancy variance and a logarithmic bound on changed bases

For any infinite admissible periodic history h as in T39 or Run 107 T38, write c(p^i)=h(p^i)−h(p^(i−1)) for i≥1, c(1)=1, extended multiplicatively. Let P be the product of the last transition powers. Put A_p=Σ_i c(p^i)p^(−i), and define

    T_p = Σ_{i,j≥0} c(p^i)c(p^j) p^(−|i−j|).

For uniform n modulo P the discrepancy D_h(n) satisfies

    mean D_h=(1−h(P))/2,        12 Var D_h+1=∏ T_p.

If z is the total number of changed bases, then

    2^z ≤ 1+12 B²−3(1−h(P))².

In particular z grows at most logarithmically in the discrepancy bound, independent of the multiplicity cap. The bound applies to T39's entire extended prefix.

Proof. By periodic mean one, ∏ A_p=Σ_{d|P} c(d)/d=1. Thus D_h(n)=−Σ c(d){n/d}. The mean identity follows from mean fractional part (d−1)/(2d). For d,e dividing P let g=gcd(d,e). Given n modulo g the remaining residues modulo d/g and e/g after subtracting the common residue and dividing by g are independent uniform by CRT. Hence the covariance of fractional parts is (g²−1)/(12de) by the variance of the common residue. This formula includes d=e since the residual quotient is trivial. Expand the variance and factor gcd(d,e)²/(de) over primes to obtain the product.

For every changed base separate the index zero:

    T_p=2 A_p−1+Σ_{i,j≥1} c(p^i)c(p^j) p^(−|i−j|).

The last quadratic form is at least one. Indeed its symbol (1−r²)/|1−r exp(it)|² at r=1/p is ≥(1−r)/(1+r)≥1/3 by the geometric series. This suffices if the integer vector has squared length ≥3. A single unit has form one, and two units give ≥2−2r≥1. Therefore T_p≥2A_p. Multiplication and the bound on the second moment of D_h prove the result.

The identity also quantifies transitions. With n_p=Σ_{i≥1} c(p^i)² one has T_p≥(1+n_p)/3, and multiplying the bounds for all other changed bases gives (1+n_p)2^(z−1)≤3 A_p (1+12B²). This limits large local jumps when several bases are present. Finally h(P−n)=h(n) for 1≤n<P by valuation symmetry, so D_h(P−1−n)=1−h(P)−D_h(n). If both discrepancy extremes ±floor B occur then h(P)=1.

## T42. Exact classification at discrepancy one, one-sided branches

Take an infinite periodic h as above with B=1. Let H₀=h(P) at the terminal residue. Then H₀∈{0,1,2}: the bound on h gives at most three, but H₀=3 would require mean D_h=−1 while D_h(0)=0. By reflection H₀=0 gives D_h∈{0,1} and H₀=2 gives D_h∈{−1,0}. The mean is ±1/2. Thus T41 gives ∏ T_p=4 and at most two changed bases.

With exactly two changed bases all possibilities are as follows. Use one enhancing and one deleting factor of respective mean 1+1/A and 1−1/B′, where B′=A+1. The two effective denominators are powers of distinct primes. At a base p of sign s=±1 use one of

    1+s z^j,             effective denominator p^j,    j≥1;
    1+s z^j(1−z),        effective denominator 2^(j+1), p=2, j≥1.

Here z=p^(−s′) denotes the local variable, and the displayed polynomials multiply the ordinary local count series. The second choice changes only valuation j, while the first changes all valuations from j onward. Their product gives every two-base history on these one-sided branches, and every such choice works.

Indeed equality T_p=2A_p forces tail quadratic form one in T41. Squared integer length ≥3 is impossible because the symbol is strictly larger than 1/3 almost everywhere, and two units attain one only at p=2 with opposite adjacent signs. Mean one then forces the displayed neighbor condition. Conversely each listed factor has nonnegative counts, with at most one enhancing base. Terminal value is zero or two because at most one factor uses the second choice. By T41 the variance is exactly 1/4 and mean ±1/2. An integer-valued variable with this mean and variance must lie on the two neighboring integers (take the mean of D(D∓1)). This proves sufficiency at all sites without enumerating a period.

### T42a. Every single-base history at discrepancy one

For a single changed base p with multiplier Σ c_j z^j write

    b_i=Σ_{j=1}^i c_j p^(i−j),    i≥1,    b₀=0.

The b_i are integers and eventually zero by mean one. For n=Σ n_i p^i,

    D_h(n)=Σ_{i≥1} b_i n_i,

by expanding Σ c_j floor(n/p^j) for j≥1. All digits are independent over a full period. Hence (p−1)Σ b_i^+≤1 and (p−1)Σ b_i^-≤1. Necessarily p=2. One nonzero digit gives multiplier 1±z^j(1−2z), as in Run 107 T37. For two digits there must be one of each sign, say at j<k. Since c_i=b_i−2b_(i−1), the local count at valuation k is 1−2b_j. Nonnegativity forces b_j=−1. Every such pair works:

    Q(z)=1+(z^k−z^j)(1−2z),   D_h(n)=n_k−n_j.

The local counts are one below j, zero at j, two strictly between j and k, three at k, and one above. In particular the two-digit branch requires cap at least three. The one-sided classification includes all infinite multiplicative histories of discrepancy at most one taking terminal value zero or two by Run 107 T38.

## T43. Completion of the discrepancy-one classification

At B=1 the list in T42 and T42a, together with the constant history, is exhaustive. The only remaining possibility was terminal value h(P)=1 with at least two changed bases. We exclude it using projections onto the individual prime digits.

First, every changed local sequence returns to one. A change at two is impossible in this branch. For each odd p the numerator of A_p over its power denominator is odd by telescoping the coefficients modulo two. Thus ∏ A_p=1 forces A₂ to be an integer. Since 0<A₂<2 (eventual local value one and cap three), it must be one. A nontrivial such sequence enhances somewhere. Two distinct enhancing bases are impossible since their product value would be at least four. The remaining bases could then only decrease the mean, a contradiction.

All bases are therefore odd. Each tail vector in T41 has at least two nonzero entries and squared length at least two. If the squared length is two its quadratic form is ≥2−2/p. At length squared ≥3 use the symbol bound 3(p−1)/(p+1)≥2−2/p for p≥3. Thus

    T_p/A_p ≥ 2+(1−2/p)/A_p ≥ 2+(p−2)/(p+2),

using A_p≤1+2/p. The product of the last bounds already exceeds 13 at 3,5,7, whereas ∏T_p≤13. Thus there are exactly two changed bases, one enhancing p and one loss-only q.

### Digit projection bound

At a changed base p of terminal depth k let c_j=c(p^j), e_j=Σ_{i≥j}c_i p^(j−i). Conditional on n mod p^k, the centered fractional part of n/(p^j d) for d coprime to p dividing the remaining period has conditional mean the centered fractional part of n/p^j divided by d. Indeed the other d lifts of the residue modulo p^j are uniform. Thus the centered conditional discrepancy equals

    −A_p^(−1) Σ_{j=1}^k c_j ({n/p^j}−(1−p^(−j))/2).

Its range, by independently choosing the base-p digits, is (p−1)Σ |e_j|/(p A_p), at most two. Since c_j=e_j−e_(j+1)/p and e₁=p(A_p−1), we obtain

    V_p := Σ |c_j| ≤ 2(p+1)A_p/(p−1) − |A_p−1|.

The variation V_p is even because the sequence starts and ends at one. For the loss base it is strictly below four. For an enhancing base p≥5 the right side is at most 3 A_p−(A_p−1)≤3.8. Therefore both have variation two unless p=3. At p=3 write Δ=A_p−1>0. Then V_p≤4+3Δ<6. If its first change is at u>1, the triangle inequality at j=u−1 counted an excess 2|e_u|/3=2·3^(u−1)Δ since c_(u−1)=0. At u≥2 this more than removes the allowance 3Δ. Hence variation four would force a change at 3 itself.

In that case q≥5. The value h(3) is two: zero cannot increase the local mean even with all later values three, and three would exceed the discrepancy bound at 3. At 6 the value is also two, so the only intervening possible loss is at 5. Thus q=5 and its single zero run starts at valuation one. If it returns to one at depth j≥2 then A₅=4/5+5^(−j). At the terminal depth k of 3 the last coefficient is ±1 or −2, hence the reduced denominator of A₃ is 3^k. That of A₅ is 5^j. Since the two factors are reciprocal we require

    3^k=4·5^(j−1)+1,

impossible modulo eight.

It remains to consider variation two at both bases. The enhancing run is +1 above baseline on valuations u through k−1, the loss run −1 on valuations v through j−1. The reduced denominators are p^k and q^j by the final unit transitions. Reciprocity forces

    q^j−p^k=p^(k−u)−1=q^(j−v)−1,

impossible for powers of distinct primes with positive exponents. This proves T43.

### T43a. Finite consequence

By T39 every sufficiently long finite multiplicative count of discrepancy one has a power-length prefix of one of these explicit forms. No compactness choice of the form in advance is needed. All formulas permit checking the cap directly. In the one-sided two-base branch the phrase consecutive prime powers refers to the numbers A and A+1, not consecutive elements of the ordered list of prime powers.

### T43b. Exhaustive finite check

The independent script periods.py enumerated each terminal period product P=2,…,1024. For every exact factor p^k of P, it tried all local lists of length k with entries 0,1,2,3, requiring a genuine final change and continuing constantly. Products of local mean numerators had to equal P. Direct summation over one period then checked every discrepancy, comparing the surviving sets against separately generated T42–43 lists for that P. All 1,023 set comparisons matched. Of 1,666,287 candidate tuples, 2,741 passed the mean condition and 67 the discrepancy test. There were 54 single-base and 13 two-base cases, excluding the constant period one. The native menu has no terminal-period enumeration operation.

## T44. Local zeros for the complete discrepancy-one alphabet

Count zeros of each local multiplier strictly inside |z|<1/√p, with multiplicity. Each root there gives a vertical progression strictly right of the critical line by z=p^(−s).

* In T42 the factors 1±z^j have none. For an isolated change 1±z^j(1−z) at two, only the plus sign at j=1 has one, z=(1−√5)/2. It occurs with effective denominators 4 and 5. At j≥2 use 2^(−j/2)(1+1/√2)<1 and for j=1 use the quadratic formula.
* The single-bit cases are Run 107 T37: the plus sign at j=1 gives −1/2 and the minus sign at j=2 gives the negative root of 1−z²+2z³. The others have none in the open disk.
* For the two-bit branch put Q_{j,k}=1+(z^k−z^j)(1−2z), 1≤j<k. At j≥5 the count is zero. At j=4 only k=5 contributes, with one. At j=3 only k=4 contributes, with two. At j=2 every k except 4 and 6 contributes one. At j=1 there are either zero or two and the two alternatives each have natural density 1/2 in k. No two-bit case has a boundary root.

### Proof for j≥2

Write r=1/√2 in this section. The elementary bound (r^j+r^k)(1+√2)<1 handles j≥5, j=4 with k≥6, and j=3 with k≥9. For j=2 the minimum squared modulus of 1−z²+2z³ on |z|=r is at least (3−2√2)/4. Indeed four times that square is

    11−4x²+8x³−14x,   x=√2 cos θ.

On [−√2,0] the only interior stationary point is a maximum. On [0,√2] put y=x−1 and use 1+2y+20y²+8y³≥1+2y+12y². Therefore k≥8 is covered by Rouché since r^8(1+√2)<(√2−1)/2. The cubic has one interior root as in Run 107 T37.

Here is a reproducible exact integer check of the small cases. For Q=Σ a_i z^i of degree n remove trailing zero coefficients and stop at constants. Compute d=2^n a₀²−a_n² and replace the array by

    b_i=2^n a₀ a_i − 2^i a_n a_(n−i),       0≤i<n.

Divide by any common positive integer factor. If the reduced count is m, return m for d>0 and n−m for d<0. This is reversal on the unit circle applied to Q(rz), cancelling the highest coefficient. A boundary zero would persist to the next polynomial, so reaching a nonzero constant without ties excludes boundary zeros. Rouché on the original versus its reversal proves the two counts. The exact independent script schur.py gives, with increasing k from j+1,

    j=2 to k=7       1 0 1 0 1
    j=3 to k=8       2 0 0 0 0
    j=4 to k=5       1
    j=1 to k=10      2 2 2 2 0 2 2 2 0

No equality d=0 occurred in these rows. The native menu does not list this polynomial disk-count operation. Preliminary floating exploration roots.py gave the same counts. A symbolic package probe failed because sympy was unavailable; the integer recurrence uses only built-in exact arithmetic.

### Proof for j=1

Put Q₀=1−z+2z² and α=(1+i√7)/4. Q₀ has roots α and its conjugate on the critical circle. On radius R=4/5, |Q₀|≥|1−2R²|√(7/8) by minimizing its squared modulus as a quadratic in cos θ. The perturbation costs ≤(1+2R)R^k, smaller from k=11 on. Thus exactly two roots lie inside that larger disk. For real |z|≤r the multiplier is positive: on [0,1/2] it is ≥1−z, on [1/2,r] it is ≥1, and on [−r,0] one has z^k−z≥0. Hence the critical disk contains either a conjugate pair or no roots.

To exclude a boundary root, its reciprocal w would be an algebraic integer of absolute value √2 with a monic polynomial of constant term −2. For a nonreal root its conjugate equals 2/w. Every conjugate w′ therefore has 2/w′ also among the conjugates. Pairing them under this involution shows the modulus of the minimal polynomial constant term is 2^(degree/2), dividing two. The degree is two, with integral trace b=w+2/w. Dividing Q_{1,k} by z at z=1/w gives

    b−1 + z^(k−1)(1−2z)=0.

The final term is nonzero and has modulus less than one for k≥4, impossible. Smaller cases are in the check above. For any individual k the same elimination determines the count; if an intermediate tie occurs one may use a symbolic radius squared variable in place of 1/2 and take signs just below 1/2. Indeed the elimination without scaling uses b_i=a₀a_i−(R²)^(n−i)a_n a_(n−i). At R²=0 the constant stays nonzero at every nonconstant step, so the comparisons are not identically tied. The limit gives the open disk count.

For large k the upper root satisfies

    α_k=α−α^k (1−2α)/(4α−1)+O(k r^(2k)).

A circle of radius C r^k about α contains one root by Rouché for large fixed C, and Taylor expansion there gives the error. Writing α=r exp(iθ), the real radial shift divided by r^k is a nonconstant sinusoid in (k−1)θ up to o(1). The angle θ/π is irrational: otherwise 2cos θ=1/√2 would be an algebraic integer. Uniform distribution follows by geometric sums on each nonconstant Fourier mode and continuous approximation. The two signs each occur with density 1/2 since the zero set of the sinusoid has measure zero. This proves the asserted density and produces infinitely many distinct local edges approaching 1/2 from above.

## T45. Sharp protection thresholds and optimal sparse sites

For discrepancy one the smallest integer cutoff A such that agreement with the ordinary count through A excludes **every additional local zero in Re s>1/2** is

    A=16 for the full alphabet,         A=4 under cap two.

Indeed T44's last possible first disagreement is valuation four at two in the (4,5) branch. That branch attains the obstruction. At cap two the two-bit cases are absent and the single-bit negative case j=2 first changes at 4. The two-base obstruction changes at 2. This sharpens the sufficient 64 and 32 of Run 107 T39. Even for the closed half-plane these cutoffs work: the single-bit boundary cases also start by 4.

One can replace the whole prefix by the following sparse conditions:

    f(16)=f(20)=1    at unrestricted cap,
    f(20)=1          at cap two.

For a local obstruction in the two-base branch the factors at 2 and 5 give f(20)=0. In every single-bit obstruction the valuation-two reading differs from one. For two bits j=1,2 the valuation-two reading is respectively 2 or 3, or zero. For j=3,k=4 and j=4,k=5 the valuation-four reading is three and zero respectively. This proves sufficiency. The conditions are designed to protect the ordinary count and may exclude harmless changes too.

Two observations are minimal for unrestricted protection: the obstructing two-bit histories (2,3) and (4,5) have disjoint supports of disagreement, even allowing composite sites. Among two-site tests the minimum possible largest index is 20. Below 20 one must use 16 for (4,5); the other site must meet both (1,2) and (2,3), hence have valuation two. But no such site below 20 hits the 4,5 effective-denominator obstruction, and 16 misses that obstruction as well. For cap two the j=2 negative single-bit history forces valuation ≥2, and the two-base obstruction then requires divisibility by five, proving 20 minimal for one site. These minimality statements apply to tests that accept the ordinary transcript, including adaptive choices along that transcript.

### Finite interpretation

For finite B=1 histories selected afresh, these protection conditions force every coefficientwise limit to have no additional local zeros in the open half-plane. Hence the ordinary inverse exponent tends uniformly to 2Θ−1 by Run 107 T42 and compactness. The infinite examples proving sharpness are restrictions of exact admissible histories. Sharpness concerns local zeros: if Θ is larger than an added local edge, the energy exponent alone need not detect that addition.

## T46. Query cost of resolving the local edge

For an infinite B=1 count define E_loc=max(1/2,β), where β is the local zero edge, and use point evaluations of f at arbitrary positive integers as queries. The following concerns query count rather than the bit size of the largest site.

1. No bounded number of queries decides whether E_loc>1/2 over the full alphabet.
2. The worst-case deterministic query count for approximating E_loc to absolute error η is Θ(log log(1/η)) as η decreases to zero.
3. Under cap two a constant number suffices even for exact identification from the finite list.

Proof. In the two-bit j=1 family a query at n depends only on its valuation at two. Above valuation one it returns two below k, three at k, one above k. Valuation one gives zero. The limit k→∞ has the single-bit negative pattern j=1, with critical edge. By T44 arbitrarily large k have strictly larger edge, indistinguishable on any finite transcript on the limiting history. In fact no always-terminating exact decision procedure can cover the limiting history.

For the upper approximation bound inspect valuations one through five. At the earliest changed valuation j≤4 the two-bit negative start has value zero, followed by a run of twos, a single three at k, then ones. The single-bit negative start has twos forever. A loss from the ordinary two-base polynomial either continues as zeros or is isolated and followed by ones. A positive first change gives a constant run of twos for the ordinary two-base factor, an isolated two then ones for the other two-base factor, or subsequent zeros for the positive single-bit case. If there is no change through valuation four, T44 excludes an edge above 1/2. For j=3,4 the one possible obstructing k is j+1. Thus only j=1,2 with a negative start and subsequent twos need an unbounded search.

Probe at valuation K=ceil(C₀ log(1/η)) with sufficiently large fixed C₀. If the answer is two, replace the history by its limiting single-bit case for estimating the edge. The error is exponentially small in K: T44 gives O(2^(−k/2)) for j=1, and for j=2 the limiting negative root is simple and separated from the other roots, so the same circle argument around that root gives O(R^k) for some fixed R<1. If the answer differs from two, binary search the first valuation after j with value different from two, identifying k. The finitely specified polynomial edge can be computed to any desired accuracy without additional queries. Under cap two the two-bit branches are absent.

For the lower bound take the j=1 family. The sinusoid in T44 has a positive-density set of indices on which E_loc−1/2 lies between c r^k and C r^k, with r=1/√2 and positive fixed c,C. Up to k≤log(1/η)/(2 log(1/r)) there are ≫log(1/η) such indices. Greedily thinning by a fixed spacing gives the same order of cardinality and pairwise edge separations greater than 2η, since the smallest gap scale is at least a constant times √η. A depth m decision tree with at most four answers per query has at most 4^m leaves. This proves the lower bound.

## T47. The periodic prefix predicts the full adaptive inverse to relative power accuracy

Let h=h_X be any T39 extension with agreement through W=X^α, boundedly many changed bases and the stated discrepancy and cap. We may decrease α to be below 1/(r+1). Along a coefficientwise convergent sequence, suppose

    b > 1−1/r,       r=floor(log₂ C)≥1.

Then for some κ>0,

    ∫₁^X |M_f(x)−M_h(x)|² dx/x² ≤ X^(2b−1−κ),
    E(M_f;X)/E(M_h;X)=1+O(X^(−κ′))

for some κ′>0. In particular this holds **even at b=1/2 for cap three**, so it covers every discrepancy-one history (the cap there is automatically at most three). At the critical edge the absolute squared error itself tends to zero with a power saving. For caps four through seven this proof requires b>1/2. For higher caps it gives the corresponding result above their respective thresholds.

### Agreement of the multipliers

Let H=ζK be the series of h, and G=ζJ the continuation copying f locally through Y=X^(1/(r+1)) and using ones thereafter. Let F be f continued by ones after X. By Run 107 T49a only X^o(1) prime powers through Y differ from one, including the O(log X) powers per retained base. On the shared interval through W the local values agree. At any fixed σ₀>0 the absolute coefficient norm of J−K is therefore

    ≤ X^(−ασ₀+o(1)).

Indeed for a local factor the differences in successive coefficients cost at most twice the weighted differences of the local values. Up to Y use the count just given, also counting h's bounded list, and above Y sum the geometric tails on h's list. Telescope the product difference; the partial products have bounded norms by the bounded list through W and the o(1) total deviation outside it. On each fixed σ>b both reciprocals have uniformly bounded absolute norms by disk convergence at small primes and the geometric bound at the remaining ones.

### Saving from the discrepancy tail

Write D=F−H. Its coefficients vanish through W, its partial sums are bounded by 2B, and for the infinite h used here D continues after X with coefficients 1−h(n). Use this infinite bounded-discrepancy series throughout. Choose

    max(0,1−1/r)<σ₀<b.

There are fixed c,λ>0 such that on every fixed σ≥b,

    ∫ |D(σ+it)|^(2j) (1+|t|)^λ dt/|σ+it|² ≪ X^(−c),     1≤j≤r.

For r≥2, use (25.1)'s block proof directly on D at σ₀. Each dyadic block starts at or above W/2. Passing to σ adds a saving M^(−(b−σ₀)) in each block norm by partial summation, or by substituting σ in the same block estimates. The dyadic height sum has a strict power margin because 2j(1−σ₀)<2. Thus one may reserve a fixed positive height weight and a fixed power of W. For r=1 and b=1/2 take σ₀=1/4. The second moment block proof alone would not sum on that line. Instead Plancherel applied to the summatory discrepancy gives the unweighted integral O(W^(−2σ)) on σ≥1/2. For a fractional height weight one can argue directly: on dyadic height U and integer block M the integral of the square after division by s is

    ≪ min( M^(−2σ), U^(−1) M^(1−2σ) log(2M) ).

The first bound is Plancherel with bounded block partial sums; the second is the mean square for M≤U, while for M>U the first is smaller. Interpolate by the geometric mean. This gives O(U^(−1/2) M^(1/2−2σ) √log(2M)) at every σ≥1/2, summable after square roots with fixed power savings in W and U. This argument works also for all r=1 cases.

### Inverse comparison

Through X use the exact polynomial G^(−1) Σ_{j=0}^r (1−F/G)^j, since F−G starts above Y. Subtract H^(−1), and substitute

    1−F/G = (J−K)/J − D/(ζJ).

Every term contains either the small multiplier difference or a positive power of D. The constant-in-D terms divide by sζ and have a power saving by the absolute norm estimate and Run 107 T11. The positive powers use the saved integrals above, absorbing the subpower reciprocal zeta factors into the fixed height margin. Thus the squared norm after division by s on σ=b+ε is O_ε(X^(−c′)) with c′>0 independent of sufficiently small fixed ε. Mellin inversion on this line is justified as in T41d, since the expanded functions are analytic to its right, including at 1, with polynomial growth. Ordinary conversion costs X^(2b−1+2ε); choose 2ε<c′. Both histories have lower exponent at least 2b−1 by Run 107 T41a. The triangle inequality proves the relative comparison.

For B=1 the relative assertion holds with some common positive power over the whole class. The saved exponent in the r=1 block argument can be chosen independently of b≥1/2, as can the multiplier saving using the T39 uniform α and σ₀=1/4. Fix an ε smaller than that common margin. Any sequence violating a slightly weaker relative power bound has a coefficientwise convergent subsequence, where the previous proof and lower bound apply, a contradiction.

## T48. Powers of two alone predict the adaptive waveform

For B=1 write ‖·‖_X for L²([1,X],dx/x²). Given point access to the finite multiplicative f, one can choose a periodic model h* by querying **only values at powers of two** such that

    ‖M_f−M_{h*}‖_X / √E(M_f;X) ≪ X^(−κ) + 2^(−J/2).

Here 6≤J≤floor(α log₂ X)−4, α the T39 power, κ>0 uniform, and the number of queries is ≤J+O(log log X). In particular O(log log X) queries give relative error smaller than any prescribed inverse power of log X, with the constant depending on that power. This is an information bound on observations of f. Evaluating the predicted waveform can still involve the ordinary Möbius sums. It does not claim a polylogarithmic evaluation algorithm for those sums.

### Reconstruction

Let H=floor(α log₂ X) and take X sufficiently large. T39 provides a periodic h agreeing at all these valuations through H. Query every valuation through J. If they are all one, take h*=1. Otherwise let j be the first changed valuation. At two every classified nonconstant history starts with a change, since two consecutive effective denominators have one even member, necessarily a power of two. The possibilities at j are 0 or 2.

If the next value is unknown query it. A return to one means the isolated T42 factor, and repetition means the persistent T42 factor. In either case the sign s is the first value minus one, its effective denominator is A=2^(j+1) or 2^j respectively, and the companion has denominator A+s, with opposite sign and persistent type at its unique odd prime base. Thus the entire h is known from the binary readings alone. If the sequence starts 2,0 then it is the positive single bit. If it starts 0,3 the second bit is j+1. If it starts 0,2 then it stays two until a possible three, after which it stays one. Query H and, if needed, locate the first departure from two by binary search as in T46. If no departure through H occurs use the limiting negative single bit. These cases exhaust T42–43. Choose h* to be the indicated model.

### Error

When the first change was found, h* agrees through 2^H. If h* differs from h, it is the single-bit replacement for a two-bit sequence with second change beyond H. Its period and transition count are bounded as in T39, so the proof of T47 applies directly to h* (reduce α slightly to absorb rounding). This gives the relative norm bound with a uniform power saving, by the same subsequence argument as for the energy.

If no change was found, h and h*=1 may differ, but every changed transition occurs at an argument ≥2^J. For the odd companion this follows from A+s≥2^(J+1)−1. Each formula in T42–43 gives

    Σ_{d>1} |[d]K|/√d ≪ 2^(−J/2),       H_h=ζK.

As M=K M_h in dilation notation, the weighted norm difference is at most that sum times ‖M_h‖_X. Combine with T47. In particular this step does not require an upper bound for 1/K near its zeros. The energy ratio has the same error order by the triangle inequality.

For relative power accuracy one can take J=H−4, so O(log X) binary samples suffice. The largest query location in these constructions is at most X^α.

## T49. Matching query lower bounds for relative waveform accuracy

For the full discrepancy-one alphabet, even arbitrary-site deterministic queries require Ω(log log X) on unbounded cutoffs to guarantee relative norm error O((log X)^(−A)) for any fixed A>1. For any fixed positive power accuracy O(X^(−a)), Ω(log X) are required on unbounded cutoffs. Randomized algorithms required to succeed with probability at least 2/3 on each input have the same lower bounds. Thus the query orders of T48 cannot be improved uniformly in X at these precisions. These bounds concern the whole waveform, not the scalar energy.

Put W_n=2^(−n) ‖M‖_(2^n)² for the ordinary Mertens function and R_n=max_{i≥n} W_i. We use W_n≪_A n^(−A) for every fixed A. For completeness this follows from Run 107 T21: at heights ≤H=exp(√log x) its zero-free strip contains Re s≥1−c/log H with sufficiently small c. On that strip the reciprocal zeta has at most polylogarithmic size after reducing c, by Borel–Carathéodory for log ζ in disks centered at 1+2c/log H+it of radius 5c/log H, using the Euler product at the center and T21's upper bound (bounded heights handled by compactness for 1/ζ). The positive line 1+1/log x lies inside the controlled region for large x. Truncated Perron for μ at half-integers gives error O(x log x/H) by summing min(1,1/(H|log(x/n)|)) with the absolute coefficient weight. Shifting to 1−c/log H costs at most x exp(−c√log x) times a fixed power of log x on the vertical, and O(x polylog(x)/H) on the horizontals. The resulting bound for M implies the assertion by splitting the energy integral at √x.

Infinitely many n satisfy R_(n+1)≤(1−1/n)R_n; otherwise iteration gives R_n≫1/n. At these n, W_n=R_n and all future W_i≤(1−1/n)W_n. Let D₂ denote dilation by two. By the reverse triangle inequality at Y=2^(n+1),

    ‖(I−2D₂)M‖_Y ≥ √(Y W_n) (1−√(1−1/n)) ≥ √(Y W_n)/(2n).

Take X=2^J Y and for j=1,…,J use T42a's two-bit pulse at j,j+1, multiplier K_j=1−z^j(1−z)(1−2z). The exact identity

    K_j(D₂)(M_j−M)=D₂^j (I−D₂)(I−2D₂)M

gives

    ‖M_j−M‖_X / √E(M;X) ≫ 2^(−(J+j)/2)/n ≥ 2^(−J)/n.

Indeed K_j has bounded operator norm, I−D₂ is bounded below by 1−1/√2, and after dilation the remaining interval contains [1,Y]. Also E(M;X)≤1+XW_n≪XW_n since the first unit interval contributes a fixed amount to ‖M‖². The normalization using E(M_j;X) in the success guarantee introduces no difficulty: its square root is at most √E(M;X)+‖M_j−M‖_X by the triangle inequality.

Choose J=floor(c log₂ n) with 0<c<A−1, or J=floor(c n) with 0<c<a. Then no waveform estimate can simultaneously satisfy the required relative error on the constant input and on any one pulse for large n. A query at any integer sees at most two of these pulses since they change precisely valuations j and j+1. Thus along the ordinary transcript at least J/2 queries are necessary deterministically. Coupling random bits to this transcript requires hit probability at least 1/3 for each pulse, hence at least J/6 queries in expectation on that input. This proves T49.

## T50. Topology of the attainable discrepancy-one exponents

Let λ₂=−log₂ u where u∈(1/2,1/√2) solves u²(1+2u)=1. In the full alphabet the set of attainable limiting ordinary exponents is obtained by applying t↦2max(Θ,t)−1 to the clipped local edges in T44 together with 1/2. Every listed value occurs by restriction of its periodic model, and every convergent exponent sequence has a coefficientwise convergent subsequence giving one of these by T43 and Run 107 T42. The largest exponent is one, attained at the positive single bit j=1. At cap two the complete input list reduces to

    1/2, λ₂, −log₂((√5−1)/2), 1.

In the full alphabet there are infinitely many distinct exponents exactly when Θ≤λ₂. The only possible accumulation values are 2λ₂−1 (present when Θ≤λ₂) and zero (present when Θ=1/2). To see this, the j=1 two-bit family has only the limiting clipped edge 1/2 by T44. For j=2 the open-disk negative root −u_k obeys

    (u_k²−(−1)^k u_k^k)(1+2u_k)=1.

For odd k the left side increases in the radius and decreases with k, so u_k increases strictly to u from below. For even k≥8 it increases in radius through 1/√2 since k·2^(−(k−2)/2)≤1; it increases with k, so u_k decreases strictly to u from above. All remaining families contribute only finitely many values. This proves the accumulation and finiteness criteria. In particular no claim about the unknown Θ is needed to specify the alternatives.

For clarity on the maximum, no two-bit root has modulus ≤1/2. For j≥2 use 2(2^(−j)+2^(−k))<1. At j=1 and k≥3 the unperturbed modulus on radius 1/2 is at least (1/2)√(7/8), larger than 2^(1−k). For (1,2) the T44 recurrence with 2 replaced by 4 returns zero without ties (half.py). The other T44 families have the claimed bound directly.

## T51. An explicit endpoint profile at the top local edge

A terminal angle was suggested by FOUR's paired-history geometry. Here the reference vector is x in L²([1,X],dx/x²). The discrepancy-one positive first bit gives a nonconstant profile and a strict bound on that angle's cosine, unconditionally even when Θ=1.

Let h have count two at valuation one of 2, zero at higher valuations and one at odd arguments. Write L₂=log 2, M_o(y)=Σ_{n≤y, n odd} μ(n). Since the local multiplier is (1−z)(1+2z),

    M_h(x)=Σ_{k≥0} (−2)^k M_o(x/2^k).

Let g(v)=exp(−v)M_o(exp v) on the whole line, zero before zero, and define

    P(v)=Σ_{j∈ℤ} (−1)^j g(v+jL₂).

The bound M_o(x)≪_A x/(1+log x)^A for every fixed A follows by summing M(x/2^k) and using T49's ordinary bound. Hence the series converges uniformly on each bounded interval and P(v+L₂)=−P(v). For v≥0 the omitted positive j terms give

    exp(−v) M_h(exp v)=P(v)+O_A((1+v)^(−A)).

The profile has right and left limits and is right continuous. Its jump at v=log(n/2^j) for n odd and j integral is exactly (−1)^j μ(n)/n: only that term in the uniformly convergent sum can jump. In particular it is nonzero, and P² is not constant even almost everywhere. Otherwise right continuity forces constant modulus everywhere and all nonzero jumps would have the same magnitude, contradicted by the odd primes. Equivalently for γ=(2k+1)π/L₂ the unnormalized integral over a single log period of P(v) exp(−iγv) is 1/[(1+iγ)ζ(1+iγ)(1−2^(−1−iγ))] by unfolding and the absolutely integrable bound on g, taking an Abel limit from the right.

### Energy and angle

Set

    A(v)=∫₀^∞ exp(−u) P(v−u)² du,       B(v)=∫₀^∞ exp(−u) P(v−u) du.

These are continuous, respectively periodic and antiperiodic under translation by L₂. A has a positive minimum by compactness and the jumps. Since A′=P²−A and B′=P−B almost everywhere, A is nonconstant and B is not identically zero. For v=log X one obtains

    E(M_h;X)/X = A(v)+O_D((1+v)^(−D)),
    cos_X(M_h,x) = B(v)/√A(v)+O_D((1+v)^(−D))

for every fixed D>0. Here cos_X is the normalized inner product without the initial unit in energy. Use the change of variable x=X exp(−u), the display above on u≤v/2, and exponential decay beyond. In particular the exponent one does not imply convergence of the scaled energy itself.

For an exact angle constraint let A₁,B₁ be the integrals over 0≤u≤L₂. Then A=2A₁ and B=(2/3)B₁. Cauchy gives B₁²≤A₁/2, hence

    max_v |B(v)|/√A(v) < 1/3.

Equality would force the profile constant almost everywhere in an entire log period. Every such interval has an interior jump: odd squarefree numerators occur in every sufficiently long proportional interval (the union bound over squares of integers ≥2 costs at most length times Σ_{d≥2}d^(−2)<length plus O(√endpoint)). Apply this in a scaled interior interval with denominator 2^j. Right continuity then excludes equality, and compactness makes the bound strict. The set of limiting cosines along integer X is exactly [−c,c] for c=max|B|/√A in (0,1/3), by continuity, antiperiodicity and approximation of any phase by integer rounding.

### Finite adaptive stability

Already f(2)=2 and f(4)=0 force the T39 extension to be this h by T42–43. Thus T47 transfers both asymptotics with the same arbitrary inverse-log precision to **every** discrepancy-one count with those two readings, uniformly in the remainder. In particular E(M_f;2X)/E(M_f;X) tends to two and the endpoint cosines sum to o(1) for histories at X and 2X satisfying those readings, even when selected independently. The readings here are for the positive first-bit history, not a protection test for the ordinary count.

## T52. General terminal profile for a locally dominant root

Let h be any fixed discrepancy-one history of T42–44 with β>Θ. Write its multiplier as Q(2^(−s))J(s), where J is either one or the odd companion. The set R of local roots of Q of smallest modulus 2^(−β) is either a negative real singleton or a conjugate pair. All are simple by the counts, conjugacy and the absence of real roots in the two-root cases. In the j=3,k=4 case one can check the latter directly: at negative z both z^4−z³ and 1−2z are positive, and on [0,1/2] the correction has magnitude less than one, reversing sign on [1/2,1]. Put

    a_r=−1/(r Q′(r)),    θ_r=arg r,    g(v)=exp(−βv) S_{1/(ζJ)}(exp v).

Then uniformly for large v and some c>0,

    exp(−βv) M_h(exp v)=P(v)+O(exp(−cv)),
    P(v)=Σ_{r∈R} a_r Σ_{k∈ℤ} exp(−ikθ_r) g(v−kL₂).

Indeed g is zero at negative arguments and decreases exponentially in absolute bound at positive infinity, since Θ<β and the odd companion inverse has bounded absolute norm on every positive line. Subtract Σ a_r/(1−z/r) from 1/Q(z); the analytic remainder extends to a strictly larger disk than 2^(−β). Its coefficient growth therefore has strictly smaller exponent. Convolution with the ordinary summatory bound and geometric summation prove the display, the added terms k<0 also costing an exponentially small tail. Each root component P_r satisfies P_r(v+L₂)=exp(−iθ_r)P_r(v).

### Phase limits

Along v=mL₂+w, 0≤w≤L₂, pass to limiting phases b_r of exp(−imθ_r). Define P_b=Σ b_r P_r and

    A_b(w)=∫₀^∞ exp(−(2β−1)u) P_b(w−u)² du,
    B_b(w)=∫₀^∞ exp(−βu) P_b(w−u) du.

Then the limits of X^(1−2β)E(M_h;X) and the cosine with x are A_b(w) and B_b(w)/√A_b(w), respectively, as the phase and remainder converge. Continuity in w follows by convolution, and continuity in phase by finite summation. The denominator is uniformly positive. Indeed the jump of P_b at log(n/2^j) for odd n prime to the companion base is

    n^(−β) μ(n) Σ_{r∈R} b_r a_r exp(ijθ_r) (1−r).

Only n and 2n contribute, since the ordinary Möbius coefficients vanish at 4n and above. For a singleton the jump factor never vanishes, and for two conjugate roots it cannot vanish at two successive j by the two-by-two Vandermonde determinant. There are odd squarefree n avoiding the possible companion base on every sufficiently large proportional interval by the same square sieve as T51 restricted to coprime residues. Hence a nonzero jump occurs in every open interval. Uniform convergence on compact intervals makes these genuine jumps. This proves positivity by compactness.

### Angle bound from geometric sequences

Let t=1/√2 and q_r=√2 r. The squared limiting cosine is at most

    1 − ∏_{r∈R} |(t−q_r)/(1−t q_r)|².

To see this split u into s+j L₂, 0≤s<L₂, j≥0. In L²(du) the signal exp(−(β−1/2)u)P_b(w−u) is, at fixed s, in the span of geometric sequences q_r^j. The unit reference is exp(−u/2), giving the sequence t^j. Project the reference onto that span separately for each s. The squared residual fraction is the displayed product: divide the Gram determinant for the nodes q_r and t by the Gram determinant for just the q_r times 1/(1−t²). The entries are 1/(1−z_i conjugate(z_j)); the Cauchy determinant gives precisely that quotient. Cauchy–Schwarz gives the bound. Equality would make the signal proportional to this projected reference, hence smooth in the interior of each shell. The jumps just proved exclude it. Compactness of the phases gives a strict gap for each fixed h.

For adaptive histories converging to h the same cosine limits hold, and the energy uses the current local edge as specified below. In T42–43 any distinct models converging to h are either eventually the same or have a receding second binary digit (the constant limit is excluded here). To apply the fixed-h formula in the latter case the rate of recession matters; the next paragraph specifies the correction.

## T53. A double logarithmic transition for the second digit

The only nonconstant limiting model with β>Θ admitting distinct approximants arbitrarily late is the negative single bit j=2, assuming λ₂>Θ. Indeed the j=1 negative limit has clipped edge 1/2, and the j≥3 negative limits have no right local roots. The two-base family has no nonconstant accumulation point since its denominators are consecutive and unbounded together. Use T39's periodic extension h_X and write k for its second bit when present, infinity otherwise. Put u=2^(−λ₂), F(v)=v²(1+2v). At finite k tending to infinity the dominant root is −u_k from T50. Let β_k=−log₂ u_k, β_∞=λ₂.

Uniformly along these histories,

    E(M_f;X)=X^(2β_k−1)(A(log X)+o(1)),

where A is the fixed single-bit profile from T52 (extended periodically), bounded above and away from zero. The cosine has the fixed model's antiperiodic profile up to o(1). To justify uniformity choose a radius strictly between u and 1/√2 excluding all other limiting roots. On that circle Q_{2,k} converges uniformly to Q₀=1−z²+2z³. After removing the simple pole the analytic remainders of 1/Q_{2,k} are uniformly bounded there by the minimum modulus bound on the circle. The local coefficients a_r converge and the phase is always π. The ordinary growth bound at a fixed exponent between Θ and λ₂ supplies uniform exponential tails in T52. Thus the profiles converge uniformly on a single shell and the integrated profiles converge as claimed. Finally T47 gives relative power accuracy for the finite histories.

Expanding the root equation F(u_k)−(−1)^k u_k^k(1+2u_k)=1 gives

    β_k−λ₂ = (−1)^(k+1) c u^k + O(k u^(2k)),
    c=(1+2u)/(u log(2) F′(u))>0.

Indeed the implicit displacement is O(u^k) by the circle argument at the simple root, so replacing u_k^k by u^k costs O(k u^(2k−1)). Hence, relative to the limiting inverse energy at the same X, the ratio tends to one when u^k log X→0. When u^k log X→s∈(0,∞) along fixed parity it tends to exp(2(−1)^(k+1)c s). When u^k log X diverges the ratio grows unboundedly on odd k and tends to zero on even k, with log ratio asymptotic to 2(−1)^(k+1)c u^k log X. Thus matching every fixed coefficient and every limiting exponent still permits opposite relative effects at a second digit near log₂ log X divided by λ₂. This transition is conditional on the indicated local edge dominating Θ. Without that inequality the root expansion still holds.

## T54. A delayed bit gives the exact ordinary edge without a dominance assumption

Write D₂V(x)=V(x/2), with functions zero below one. Let Q be a fixed nonzero polynomial with Q(2^(−ρ))≠0 at every nontrivial zeta zero ρ of real part ≥1/2. Then

    ‖Q(D₂)M‖_Y² = Y^(2Θ−1+o(1)).

For real Q each sign separately has the same exponent and the T38 lower bounds. Indeed T33's ordinary kernel convolved with this signal gives Q applied by the corresponding shifts to h. The response at ρ in T34 and T38 gains the nonzero factor Q(2^(−ρ)); the signed convolution is still O(exp(εt)(1+t)^m). Thus the same proof supplies both signs for real Q and absolute norm for complex Q. The upper bound follows by dilation from Run 107 T11. In particular this applies to 1−2z and (1−z)(1−2z), whose zeros have real parts one and zero in s.

Let Y=2^j=X^(a+o(1)), 0<a<1. Use either single-bit count from T42a, with multiplier 1±z^j(1−2z), or the adjacent two-bit pulse 1−z^j(1−z)(1−2z). In each case denote the corresponding summatory inverse by M_j. Then

    ‖M_j−M‖_X² = X^(−a+(1−a)(2Θ−1)+o(1)),
    ‖M_j−M‖_X² / E(M;X) = X^(−2aΘ+o(1)).

Indeed write the multiplier as I+D₂^j Q(D₂), absorbing the sign in Q. Its operator norm and inverse norm are at most 1+O(Y^(−1/2)) by the geometric series. Applying it to the waveform difference gives exactly −D₂^j Q(D₂) M. Squared norm after dilation is Y^(−1) times the squared norm through X/Y. This proves both assertions. The same proof applies for j→∞, X/Y→∞ without a fixed power relation, in the form

    ‖M_j−M‖_X² = Y^(−1) (X/Y)^(2Θ−1+o(1)).

In particular the difference can be small in absolute terms while the rescaled response still reads the zero edge. For fixed a the upper bound O(Y^(−1/2)) on the correction operator transfers the individual sign exponents from the main term as well, since positive and negative part maps are norm contractions and each sign has the full exponent.

### T54a. Stronger query consequence

For relative waveform error O(X^(−c)) the Ω(log X) lower bound in T49 holds at **every** sufficiently large X. Take all adjacent pulses with a₁ log₂ X≤j≤a₂ log₂ X for fixed 0<a₁<a₂<min(c,1). The preceding argument is uniform on this interval by compactness in a or by using the ordinary asymptotic at every X/Y. Each relative distance is ≥X^(−a₂−o(1)), and the transcript argument is unchanged. This also handles a target O((log X)^(−A)) along the T49 subsequence; a uniform polylogarithmic assertion would require control of ratios on the shorter scale.

## T55. Three scalar energies, exact polarization

Take X=Y² with Y=2^j. Let E_+,E_−,E₀ be the ordinary energies through X for the two opposite single-bit histories and the original count. Then

    C_j = (Y/2)(E_+ + E_− − 2E₀)
        = ∫₁^Y |M(x)−2M(x/2)|² dx/x².

Indeed the second term in the geometric expansion of the inverse perturbation starts at Y², affecting only the final point of the integral. The two linear terms have opposite signs and cancel in the scalar sum. In particular C_j>0 for j≥1 and log₂ C_j/j→2Θ−1. All three sensors use nonnegative integer multiplicities ≤2 and discrepancy at most one. No information about local edge dominance is needed.

More generally for any fixed discrepancy-one base h with ordinary inverse M_h, if both indicated multipliers give admissible histories at the chosen cap and discrepancy, the same polarization algebra reads the filtered energy of M_h. This is an algebraic conditional extension, separate from the explicit admissible pair above.

## T56. One integer threshold for the delayed pulse

Write Y=2^j, w(n)=M(n)−2M(floor(n/2)) and

    Z_j=1+floor( (Σ_{1≤n<Y} floor(Y w(n)²/[n(n+1)]))/Y ),
    b_j=bitlength(Z_j),    l_j=bitlength(j).

Then b_j/j→2Θ−1 and

    RH  ⇔  b_j³ l_j ≤ j³ for arbitrarily large j
        ⇔  b_j³ l_j ≤ j³ for every sufficiently large j.

Both floors together lose less than two, so |Z_j−C_j|≤1 and the bit-length limit follows by T55. Above the critical edge the threshold fails eventually. For the critical implication, here are details giving the needed rate independently of an assumed power law for the critical energy.

Assume RH. Put Y large and δ=(log log Y)^(−1/2). On Re s≥1/2+δ up to height Y³ the bound |1/ζ(s)|≤Y^o(δ) holds. To see this take B(s)=(s−1)ζ(s)/(s+1) with analytic log as in T11. On the left boundary 1/2+δ/2, Borel–Carathéodory on disks centered at 2+it reaching 1/2+δ/4 bounds |log B| by O(δ^(−1) log(3+|t|)), since B has polynomial growth there and the center log is bounded. On the right boundary 2 the log is bounded. Apply three-lines to log B(s) exp((s−it₀)²). At 1/2+δ and to the right through 2 this gives

    |log B| ≪ (δ^(−1) log(3+Y³))^(1−δ/3) = o(δ log Y).

The last relation follows since δ log log Y dominates log(1/δ). This proves the claim. Perron on 1+1/log Y with height Y³, at half-integers through Y+1/2, shifts to 1/2+δ. The truncation error is O(Y log Y/Y³) by the harmonic bound at half-integers, horizontal errors are O(Y^(1+o(1))/Y³) and the vertical integral costs O(x^(1/2+δ) Y^o(δ) log Y). Hence C_j≤Y^((2+o(1))δ), so b_j=O(j/√l_j). This implies eventual passage. The threshold is asymptotic and no startup index is claimed.

### T56a. Direct count inversion check

Independent delayed.py uses Run 107 TWO's unchanged samcalc_v3_0.py sieve_mobius_omega for the ordinary reference. For each sign it directly constructs the multiplicative counts and computes inverse coefficients starting with b(1)=1 and subtracting b(n)f(i) at ni for i≥2 in increasing n. Exact checks at every integer n<X verified both the cancellation of the linear sum and the pointwise squared polarization for j=1,…,9. At n=X the sum of the two perturbed summatory values minus twice the original was exactly 2 in each run. This verifies the importance of the endpoint convention.

    j           1       2       3       4       5       6       7       8       9
    X           4      16      64     256    1024    4096   16384   65536  262144
    Z_j         1       2       3       3       3       3       3       3       3

Exact rational C₆=3305454954454852911712799/1251076067833674357154880. Native task TWO108_DELAY, delay.json and delay.return, returned COMPLETED, EXACT_LOG_EXPRESSION for its log, result_ref cdd23e8492c99ac66667e7b9e6c941b2930796ffcf1ca96ed002eb3030400fe5. The independent enumeration was needed because the menu has no delayed multiplicative count inverse operation. delayed.out retains the numerical display.

## T57. Two fixed periodic counts with identical dominant signal

The following pair separates the ordinary zero edge even though both raw inverse energies have exponent **one**, their ratio tends to one, and their normalized profiles agree. No inequality between Θ and a local edge is assumed.

For d=+1 or −1 take f_d(n)=0 at multiples of three. Otherwise use the following table indexed by the valuation of two.

    valuation      0  1  2  3  4  5  6  7   8     9    10    11    ≥12
    multiplicity   1  2  1  3  2  2  5  5  9+d  9+2d  9−4d  9−8d   9

Write A_d for the summatory Dirichlet inverse. Both histories are nonnegative, multiplicative, periodic modulo 12288 and have discrepancy at most 13. Put z=2^(−s), w=3^(−s) and

    B(z)=1−z+z²−z⁴(1−2z)(1+z²),
    B_d(z)=B(z)+d z⁸(1−z)(1−4z²).

Their series are ζ(s)(1−w)(1+2z)B_d(z) by taking local differences. The mean equals one since B_d(1/2)=3/4. The pulse was chosen to vanish at both 1/2 and −1/2, preserving the mean and the dominant pole coefficient. Both B_d are zero free on |z|≤1/√2. To check this use T44's integer elimination: starting with each degree eleven array, the comparisons d there are strictly positive at all eleven steps, so there are no interior or boundary zeros. The degree seven B likewise has seven positive comparisons. The direct count check common.py and common.out found discrepancy range [−12,13], terminal discrepancy zero, and sum of squared discrepancies 157696 over one period for each sign. The unperturbed table d=0 had range [−5,6] and sum 51200. This independent check uses exact arithmetic; the native menu has no periodic multiplier disk counter.

### Common profile

Since B_d(−1/2)=B(−1/2)≠0, partial fractions give

    1/[(1+2z)B_d(z)] = b/(1+2z) + C_d(z),
    b=1/B(−1/2),

where both C_d have absolutely summable coefficient norms on a disk strictly larger than 1/√2. Let M₃(x)=Σ_{j≥0} M(x/3^j). As in T51, M₃(x)≪_D x/(1+log x)^D for every fixed D. Consequently both A_d(x)/x differ by O_D((1+log x)^(−D)) from the same function

    P(log x)=b Σ_{k∈ℤ} (−1)^k g(log x−k log 2),    g(v)=exp(−v)M₃(exp v).

Indeed the analytic C_d terms have exponentially summable weights at radius 1/2; split at half the available log length and use the bound on M₃. The negative k tail is treated as in T51. At the origin of log time the jump of P is b(1+1/2), from 1 and 2. Thus P is nonzero, right continuous and antiperiodic. In particular ‖A_d‖_X²≍X and ‖A_+−A_−‖_X=o(√X). The raw energies have a common scaled profile as in T51.

### Exact residual and the ordinary edge

Write D=D₂ and D₃ for dilation by three. In the causal coefficient algebra,

    A_+−A_− = −2 D^8 (I−D)(I−2D) [(I−D₃)B_+(D)B_−(D)]^(−1) M.

The common factor I+2D cancels exactly. The bracket and its inverse are bounded on every prefix in the weighted norm, by absolute convergence at radii 1/√2 and 1/√3. Hence by T54 the squared residual has exponent 2Θ−1. This identity is also valid for the squared unweighted Euclidean norms of integer samples as an algebraic identity of sequences; for their growth see T59.

## T58. Angle between the fixed inverse histories

The angle θ_X in L²([1,X],dx/x²) satisfies

    sin² θ_X = X^(2Θ−2+o(1)),     cos θ_X → 1.

Projection cannot remove the signal carrying the ordinary exponent. Let λ_X be the coefficient minimizing ‖A_+−λ A_−‖_X. By the common profile λ_X→1. Apply the bounded polynomial operator

    (I−D₃)(I+2D) B_+(D) B_−(D)

to the projection residual. The result is (B_−(D)−λ_X B_+(D))M. Its polynomial tends to −2z⁸(1−z)(1−4z²), nonzero at 2^(−ρ) for every nontrivial zero ρ. The lower proof of T54 is uniform for these varying polynomials: the coefficients stay bounded, and at each chosen fixed zero the amplitude stays separated from zero. Thus the minimized squared norm has lower exponent 2Θ−1. Taking λ=1 gives the matching upper bound from T57. Divide by ‖A_+‖_X² to obtain the formula. This includes Θ=1, where the angle tends to zero with exponent zero.

## T59. A single integer determinant of two raw histories

Use the same two fixed tables for every X. For n=1,…,X let u_n=A_+(n), v_n=A_−(n), and form

    G_X=(Σ u_n²)(Σ v_n²)−(Σ u_n v_n)²
       =Σ_{i<j}(u_i v_j−u_j v_i)².

There are no weights or division in this observation. Then

    log(1+G_X)/log X → 4+2Θ.

In particular for X=2^j put b_j=bitlength(1+G_X), l_j=bitlength(j), d_j=max(0,b_j−5j). Then

    RH ⇔ d_j³ l_j ≤ j³ for arbitrarily large j
       ⇔ d_j³ l_j ≤ j³ for every sufficiently large j.

The three running sums are integer registers of O(log X) bits each since the common profile gives u_n,v_n=O(n). The cost of producing the input values is separate.

### Proof

Summing squares over n≤X equals unweighted integration on [1,X+1) since the summatory functions are steps. Both unweighted squared norms are ≍X³, by T57 and the positive minimum of the periodic convolution of P² with exp(−3u) on u≥0. The unweighted optimal coefficient λ also tends to one by the common profile. The unweighted squared norm of the difference at λ=1 is ≤(X+1)² times the weighted squared norm, hence ≤X^(2Θ+1+o(1)). It remains to prove the corresponding lower bound on the minimizing residual.

Fix 0<δ<1. For Q_X=B_−−λ B_+ the weighted norm of Q_X(D)M on [X^(1−δ),X] has lower exponent Θ−1/2. For Θ>1/2 use the fixed-zero lower bound T54 through X and the ordinary upper bound through X^(1−δ), taking a zero arbitrarily close to Θ so that the latter is smaller by a power. For Θ=1/2 use T34's ordinary kernel at a fixed critical zero with this polynomial input, as in T54. At time log X the convolution of the absolute normalized input with k(v)=exp(−v/2)K(v) is bounded below by a positive constant. Its part with v≥δ log X is negligible by exponential kernel decay and the subpower weighted norm through X. Cauchy on the remaining interval gives the claimed lower norm, even bounded below by a fixed constant.

The polynomial operator of T58 is a fixed finite sum of dilations. On this late interval its weighted norm on the residual is bounded by a fixed multiple of the weighted norm of the residual on [X^(1−δ)/C₀,X] for some fixed C₀. Converting that lower bound to unweighted squared norm gains a factor ≥X^(2−2δ)/C₀². Send δ to zero. The minimizing squared norm therefore has exponent 2Θ+1. Multiplying by the unweighted squared norm of v gives the determinant law.

On RH the upper bound in T56 gives E(M;X)≤X^O(1/√log log X). The exact residual formula T57 bounds its weighted squared norm by a constant times E(M;X); the unweighted conversion and other squared norm together cost O(X⁵). Thus d_j=O(j/√l_j) on RH. Otherwise d_j/j→2Θ−1>0. This proves both equivalences.

### T59a. Finite controls and native receipt

Independent gram.py builds both inverse histories from the two raw tables by direct divisor recurrence. It checks the polynomial identity in T57 after clearing the stable denominator at all 65,536 integer sites against the unchanged Run 107 TWO samcalc_v3_0.py sieve. The two histories agree through 255, giving G_255=0. The first departure at 256 gives exactly four times the preceding squared norm, G_256=3241952. The following integer readings are retained in gram.out.

    X             G_X                         bitlength(1+G_X)
    1024          28643923712                         35
    4096          297408252174432                     49
    16384         439789533215219392                  59
    65536         71320580468866983964                 66

The first-site assertion was tightened to require the exact preceding-norm identity alone and the rerun matched the retained output. Native task TWO108_GRAM, gram.json and gram.return, returned COMPLETED, EXACT_LOG_EXPRESSION for log(G_X/X⁵) at 65536, result_ref 1a9ecd66ddbbec2ff6799e7ce4895a01fb84c3701cfd3cf9771459c87e9885d7. It was an ordinary submission. The menu has no multiplicative count inversion and prefix Gram scan; those operations were checked independently.

## T60. A single four-periodic history

The second table of T59 is unnecessary. Use the four-periodic count h=(1,2,1,0) repeated from n=1, i.e. T51. Write A(n)=M_h(n), A(0)=0, and D=D₂. Then

    (I+2D)A=M_o,      (I−D)(I+2D)A=M.

In the integer Gram determinant of T59 use u_n=A(n), v_n=A(floor(n/2)). The identical exponent 4+2Θ and bit-length criterion hold. In fact both unweighted squared norms are ≍X³ by T51, with ‖u+2v‖=o(X^(3/2)) by the bound on M_o. The optimal coefficient λ in u−λv therefore tends to −2. The operator (I−D)(I+2D) sends the residual to (I−λD)M. The limiting polynomial 1+2z is nonzero at 2^(−ρ) for every nontrivial zero since |2^(−ρ)|>1/2. Thus T59's late-interval lower bound applies without alteration. For the upper bound take λ=−2 and use the bounded weighted operator (I−D)^(−1) on M. These identities give a one-stream version even before bit reduction.

## T61. Square-site phase cancellation using three bits

Write

    W(x)=M_o(x)−2M_o(x/2),
    T_n=A(4n²)−4A(n²)=W(4n²),
    u_n=T_n/(256 n).

The identity uses 1−4D²=(1−2D)(1+2D). In particular |T_n|≤4n²+2, since M_o sums over odd integers only. The number of odd integers in the two difference intervals gives |T_(n+1)−T_n|≤8n+4. Thus |u_(n+1)−u_n|<1/8 for n≥1, even though the original A has large jumps.

At square index n form the residue modulo eight of the nearest integer to A(n²)/(128n), breaking ties upward. Subtract twice the residue at n from the residue at 2n. The resulting class contains an integer within 3/2 of u_n. Starting at a previous value of zero, choose at each n the representative closest to the preceding decoded integer, giving w_n. This recovers that integer uniquely: the consecutive intended representatives differ by at most 3+1/8<4 and the first is within four of zero. Thus |w_n−u_n|≤3/2 uniformly. Producing w through R needs the square residues through 2R.

### T61a. One independent bit per site, without any previous state at the sensor

For each n≥1 use only the sites n², n²+1, n²+2. At site n²+i, i=0,1,2, calculate

    b = floor(A(n²+i)/(128n)+1/2) mod 8,    0≤b<8,
    return bit i of b XOR floor(b/2),       bit zero least significant.

Assemble the three received bits into a word and invert this reflected Gray code. Although the three bits may have been read from different values, the decoded residue is valid for the same lifting argument.

Indeed inverse coefficient jumps at m are (−2)^v μ(m/2^v) with v the valuation of two. Squares are 0,1,4 modulo eight; neither of the two following sites is divisible by eight. Each added jump costs ≤4. All three unrounded readings lie within 8/(128n) of the original. Thus at most two consecutive rounded integers occur. The cyclic Gray code differs in exactly one bit across each consecutive pair, including 7 to 0, so the assembled word belongs to one of them. This works also for negative readings reduced modulo eight. The error at the original square is ≤1/2+1/16=9/16. Hence the representative approximating u_n has error ≤27/16; its distance from the preceding intended representative is at most 27/8+1/8<4. The same decoder works. This is one bit at each of three distinct sites per square, not a claim of one bit per square.

### T61b. Energy law

Define the integer U_R=R+Σ_{n≤R} w_n². Then

    log U_R/log R → 4Θ−1.

Indeed W=(I−2D)(I−D)^(−1) M, so its weighted energy has exponent 2Θ−1 by T54 and the bounded invertible dilation factor. On every terminal power interval [X^(1−δ),X] the weighted norm has lower exponent Θ−1/2 by the same T59 argument applied to (I−D)W=(I−2D)M. Therefore

    ∫₁^X |W(x)|² x^(−3/2)dx = X^(2Θ−1/2+o(1))

by converting weights there and letting δ decrease. Between 4n² and 4(n+1)², the change of W is O(n), and |W(4n²)−256 n w_n|=O(n). The squared approximation error integrated against x^(−3/2) costs O(1) per cell, and each constant reconstructed value has squared integral comparable to w_n². Adding R on both sides absorbs the errors in both directions. Set X=4(R+1)² to obtain the law.

For R=2^j, let d_j=max(0,bitlength(U_R)−j), l_j=bitlength(j). Then RH is equivalent to d_j³ l_j≤j³ infinitely often, equivalently eventually. The critical upper bound follows from T56, the bounded inverse of I−D, and the same weight conversion. Above the line d_j/j→4Θ−2>0. The initial R in U_R fixes the critical floor without requiring resolution of any individual small reading.

## T62. One independent bit at each exact square

The off-square sites in T61a can be eliminated. The following rule is independent of the final cutoff and uses the same period-four input. For n≥1 define

    j=floor(log₂ n),    q_n=512·2^j·2^ceil(log₂(j+1)),
    b_n=floor(A(n²)/q_n+1/2) mod 8.

At index n read **only bit n mod 3** of the three-bit Gray code b_n XOR floor(b_n/2). The bit sensor uses no earlier observations. From the first 2R+2 bits one recovers integers w₁,…,w_R satisfying

    |w_n − W(4n²)/q_(2n)| ≤ 27/16.

Consequently U_R=R+Σ_{n≤R} w_n² has log exponent 4Θ−1 and satisfies the same bit-length criterion as T61b.

### Recovering approximate residues

For n<64 take decoded residue zero: by absolute summation |A(n²)|≤n²(1+log₂(n²)), and the sharper grouping by valuation gives |A(n²)|≤n²(1+floor(log₂(n²))) directly. For 2^j≤n<2^(j+1), j≤5, the ratio to q_n is bounded by 2^(j+2)(2j+2)/(512(j+1))≤1/2, but we need the residue zero to be within 9/16 of the true value. At j=5 the displayed bound is 1/2, which suffices.

For n≥64 use either the three sites n−2,n−1,n or n,n+1,n+2. Choose a side on which the half-open interval between the outer squares (exclude the left endpoint, include the right) contains no multiple of H=64·2^j. Such a side exists since the combined length 8n is <H. It stays in the same dyadic block: the square of either dyadic boundary is itself a multiple of H for j≥6. Thus all three denominators equal q_n. On the chosen interval of length ≤4n+4≤8·2^j there are no jumps with valuation ≥j+6. The sum of the absolute inverse jumps is at most

    Σ_{v=0}^{j+5} 2^v (8·2^j/2^v+1)
       ≤ (8j+112) 2^j ≤ q_n/16,

where the final inequality uses j≥6. The three samples therefore lie within 1/16 of A(n²)/q_n after normalization. Since each bit position occurs once on that side, Gray decoding as in T61a gives a residue with a lift b′_n satisfying |b′_n−A(n²)/q_n|≤9/16. Only its residue is needed.

### Unwrapping through changes of scale

The multiplier m_n=4q_n/q_(2n) is always one or two. Form the residue of b′_(2n)−m_n b′_n modulo eight. Its intended lift differs from W(4n²)/q_(2n) by at most 27/16. Start at zero. At each n≥2 choose the lift closest to

    w_(n−1) q_(2n−2)/q_(2n).

The old error after rescaling is at most 27/16 by monotonicity of q. The new target differs from the rescaled old target by at most (8n−4)/q_(2n)<1/8. Thus the correct lift is uniquely closest. At n=1 use the closest lift to zero. The total bit count is 2R+2 because the child of R can use its two right neighbors.

Finally q_(2n)/n is bounded below by a positive constant and above by O(log(2n)). In the sampling proof of T61b this changes the energy comparisons by at most a factor O(log²(2R)) in either direction, absorbed by the exponent and by the bit-length threshold. In particular one has the one-sided bounds

    U_R ≪ R+∫₁^{4(R+1)²}|W(x)|² dx/x^(3/2)
        ≪ log²(2R) U_R.

This is a statement about information read from square sites. It counts neither the arithmetic operations producing A nor the divisibility computations used to select a side.

### T62a. Independent lifting checks

squarebits.py, squarebits.out implement the exact side selection, Gray code and scaled nearest lift. The ordinary arithmetic input through R=1024 used Run 107 TWO's retained samcalc_v3_0.py sieve and the dyadic sum for A. All site and child error assertions passed. There were 1798 left and 187 right selections for n≥64. Every lift was zero at this finite size, so U_R=1024 came entirely from the floor. Ordinary native task TWO108_SQUARE, square.json and square.return, returned COMPLETED, EXACT_LOG_EXPRESSION for log U_R, result_ref d9c575910d61e7d0271167168da2dc7ca392bbf1d85c4bffe99a3f04acab971b. The menu lacks a square-phase lifting operation.

Since those finite ordinary lifts did not exercise wraparound, a separate synthetic check at R=131072 replaced the odd Möbius coefficients by +1 through odd index 2R² and −1 afterwards (even coefficients zero), preserving the jump and variation bounds. It made 237510 left and 24571 right selections. In 968 instances the assembled residue differed from the rounded center residue. All errors remained within the proved bounds. There were 30075 decoded integers with absolute value ≥4, maximum 16, and score 3179834. This stress input checks the decoder only.

## T63. A locally decodable square stream with adversarial errors

The sequential lift in T62 couples each estimate to the whole prefix. A change of encoding removes this dependence at a cost of one more logarithm in precision. Still emit exactly one bit per square, with no final cutoff parameter.

For index n put j=floor(log₂ n), m=j+5, Q_n=256·2^j m². Take the nearest integer to A(n²)/Q_n (ties upward), reduce modulo 2^m and emit bit n mod m of its m-bit reflected Gray code, least significant bit numbered zero. For j<12 simply estimate A(n²) by zero. Otherwise set H to the smallest power of two ≥16m·2^j. Use m consecutive indices ending at n if the interval ((n−m+1)²,n²] contains no multiple of H, and m consecutive indices starting at n otherwise.

This rule always avoids multiples of H since the combined length is 4n(m−1)<H. Both dyadic boundary squares are multiples of H for j≥12, so the selected indices stay in the same block. With h=log₂ H≤2m the total variation on the selected interval is at most

    Σ_{v<h} 2^v(8m·2^j/2^v+1) < (8mh+32m)·2^j.

For clarity a sharper length bound on either individual side is 4m·2^j, since both ends lie in the block. Thus the variation is <(4mh+32m)·2^j≤Q_n/16. All rounded words come from at most two consecutive integers within 9/16 of the center value. Those integers differ in one Gray bit even across zero, so the m assembled bits decode to one of them. Take the signed representative in [−2^(m−1),2^(m−1)) and multiply by Q_n to obtain B_n. The crude bound |A(n²)|≤n²(1+2 log₂ n) ensures both candidates are inside the signed range. Thus |B_n−A(n²)|≤9Q_n/16 for j≥12.

Let v_n be the nearest integer to (B_(2n)−4B_n)/n. At every unaffected site,

    |v_n−W(4n²)/n| ≪ log²(2n),

absorbing the finite start in the constant. For n≤R use bits through 2R+floor(log₂(2R))+5. A single arbitrary bit change affects only O(log(2R)) of these v_n, as the changed bit must lie within that distance of n or 2n. Treat missing bits at known positions as zero.

### T63a. Rank law

Fix 0<δ<1. Allow O(R^(1−δ)) adversarial changes in that prefix, fresh at every R. Define P_R as one plus the ceil(R^(1−δ/2))-th largest |v_n| through R. Uniformly over these changes,

    log P_R/log R → α = 2Θ−1.

Indeed the clean magnitudes |W(4n²)/n| are uniformly ≤R^(α+o(1)) by the ordinary Mertens upper estimate and dyadic summation. When α>0 their squared sum is R^(1+2α+o(1)) by T61b. For every fixed 0<η<α at least R^(1−o(1)) indices have magnitude ≥R^(α−η), since the others contribute at most R^(1+2α−2η). These sites outnumber both the rank and the damaged estimates. The latter are fewer than the rank, proving the upper bound even with arbitrary damaged values. The floor one suffices for the critical lower bound.

At R=2^j use d_j=bitlength(P_R) and l_j=bitlength(j). The test d_j³ l_j≤j³ infinitely often, equivalently eventually, characterizes RH by T56 and dyadic summation. If the corruption exponent is unknown but positive, apply the rule with δ=1/k for each fixed integer k≥2. The equivalence holds for every sufficiently large fixed k. This avoids assuming any rate in the o(1) of the lower count.

## T64. Random sparse access with errors after sample selection

For R=2^j take K=ceil(R^a), 0<a<1 fixed. Sample K distinct centers uniformly without replacement from 1 through R. Read the T63 neighborhoods of each center and its double, using O(K log R) bits. Replace the rank by ceil(K^(1−δ/2)). Even allowing O(K^(1−δ)) corrupted bit positions selected after seeing the sample, the same exponent and bit-length criterion hold almost surely.

For each fixed rational 0<η<α the expected number of large centers is K R^(−o(1)) by T63a. Its variance is at most its mean by negative covariance of distinct selection indicators. Chebyshev bounds the probability of losing half the mean by R^(−a+o(1)), summable on dyadic scales. Borel–Cantelli simultaneously for these η gives the lower bound. Distinct centers keep the incidence bound deterministic, giving the upper bound and the critical implication for every sample. No independence across scales is needed. This measures query count on the encoded stream, with random access and known locations. Producing the stream from arithmetic is a separate cost.

### T64a. Independent decoder check

localbit.py and localbit.out use the T62a stress input with R=2^26, Python Random seed 108, 3200 centers sampled without replacement from [4096,2R), and every eligible center within 50 of 2^j for j=12,…,27. Of 4766 distinct centers, 933 used right neighborhoods and two decoded to a different integer from rounding the center. The decoded signed range was −546 through 363. Every selected interval passed both the block and divisibility checks and every estimate satisfied the 9/16 bound. This checks local decoding on synthetic amplitudes. The almost sure assertion uses the variance proof above.

## T65. A deterministic majority from O(log X / log log X) smoothed readings

A different observation rule permits a constant fraction of arbitrary errors. Keep the same period-four input and W(x)=A(x)−4A(x/4). Set L=log X, N=ceil(L/log L) and take N equally spaced t in

    I_L=[L−2 log L,L+2 log L].

Use the finite real reading

    S_L(t)= ∫₀^{L+4√L} W(exp v) exp(−(t−v)²/2) dv / √(2π).

Each is a linear functional of the single history through exp(L+4√L). For every fixed ε>0, all but o(N) of the readings satisfy

    Θ−ε ≤ log(1+|S_L(t)|)/L ≤ Θ+ε.

Consequently emit just one bit per reading for exceeding exp(L/2+L/(log L)^(1/3)) in absolute value. On RH all bits are eventually zero. Off RH the fraction of ones tends to one. Majority therefore distinguishes the two eventually, even with an arbitrary fraction ≤1/2−δ of bit changes for any fixed δ>0. The median of the real exponents likewise tends to Θ under that error budget. There is no assumption that the edge is attained. The compression concerns the number of smoothed readings, each of which can involve the full prefix.

### T65a. Local lower bound

Let S denote the integral with upper endpoint infinity, an entire function. The trivial |W(exp v)|≪exp v makes the omitted tail O(exp(−4L)) on I_L by completing the square. For every fixed b>Θ the ordinary Mertens estimate gives |W(exp v)|≪_b exp(bv). Thus

    |S(x+iy)| ≪_b exp(bx+b²/2+y²/2).

Use the bilateral Laplace transform with kernel exp(−st). On Re s>1,

    Ŝ(s)=exp(s²/2) (1−2·2^(−s)) / [s ζ(s)(1−2^(−s))].

Take a fixed nontrivial zero ρ with real part β≥1/2. Let ξ(s)=s(s−1)π^(−s/2)Γ(s/2)ζ(s)/2. Use the kernel with transform K̂(s)=ξ(s)(1−2^(−s)). For completeness put P(t)=Σ_{n≥1} exp(−πn² exp(2t)). Then (P″+P′)/2 has transform ξ by termwise integration for Re s>1. The theta identity P(t)=exp(−t)P(−t)+(exp(−t)−1)/2 follows by Poisson summation on the Gaussian. The last two elementary terms disappear under the differential operator. Thus K, obtained by subtracting a translate by log 2, satisfies |K(t)|≪exp(−c exp(2|t|)) for some c>0. This is the completed-zeta kernel mechanism also used in ONE's local lower bounds.

As K̂(ρ)=0 the function

    J(t)=exp(ρt)∫_t^∞ exp(−ρv)K(v)dv

has the same type of decay at both ends, using minus the integral from −∞ to t on the left. Its transform is K̂(s)/(ρ−s) by differentiation. Hence J*S at L is the inverse transform on Re s=2 of

    exp(s²/2) (s−1)π^(−s/2)Γ(s/2)(1−2·2^(−s)) / [2(ρ−s)].

Move to Re s=1/4. Gaussian decay makes the new integral O(exp(L/4)); the residue is a nonzero fixed multiple of exp(ρL), since 0<β<1. This isolates one zero even at a multiple zero. On |t|>2 log L the contribution of J(t)S(L−t) is o(1) by the double exponential tail and the trivial exponential bound. Therefore

    max_{u∈I_L}|S(u)| ≫_ρ exp(βL).

### T65b. Interpolation forces almost every reading

Fix 0<η<1 and any k=ceil(ηN) grid nodes. Interpolate S on these nodes by a polynomial of degree <k. Throughout I_L the sum of absolute Lagrange basis values is at most

    (N−1)^(k−1) 2^(k−1)/(k−1)! = exp(O_η(N)),

by ordering the nodes and bounding denominator gaps below by the corresponding grid gaps. This costs exp(o(L)). On the circle |z−L|=√L the entire bound gives max |S(z)|≤exp((b+1/2)L+o(L)). To get an arbitrarily small exponential overhead use instead radius r=√L/log L. The contour interpolation remainder, obtained by integrating S(z)∏(u−t_i)/[(z−u)∏(z−t_i)] with the Cauchy factor, is uniformly at most

    exp(bL+o(L)) [4 log L/(r−2 log L)]^k
      = exp((b−η/2)L+o(L)).

If k nodes were below exp((Θ−ε)L) in absolute value for the finite readings, choose b=Θ+η/8 and a fixed zero β>Θ−min(ε/2,η/4) with β≥1/2. The interpolant and remainder together contradict T65a for large L. Since η was arbitrary the lower assertion follows. The entire bound gives the upper assertion. On RH the T56 estimate through Y=exp(L+4√L) gives |W(exp v)|≤exp(v/2+O(L/√log L)) there by geometric dyadic summation. Integrating yields the claimed eventual zero bits. Any absolute error bounded by one in each reading preserves the conclusions, since the proof has exponential slack.

## T66. Reducing the majority to O(log log X) bits

There is a faster compression in the number of observations. We give the filter explicitly. Write L=log X, D=log L, let p be the largest even integer ≤D/log D, and put

    H_L(s)=exp(−(−1)^(p/2) s^p),
    k_L(u)=(1/2π) ∫_{−∞}^∞ H_L(it) exp(itu) dt.

Use sufficiently large L. For N=ceil(D) take N equally spaced nodes t in [L,L+D^(−5)]. At each node read

    V_L(t)=∫₀^{10L} W(exp v) k_L(t−v) dv.

This is again a real scalar, computed independently of any zero data. The T65 one-bit threshold and majority conclusions hold unchanged. For the median and exponent statement use log(exp(L/2)+|V_L(t)|)/L, incorporating the critical floor. The price of this formulation includes the larger history cutoff X^10. For a prescribed cutoff Y one simply takes X=Y^(1/10). The very short node interval is deliberate. It enables stable extrapolation in the exponent even for confluent frequencies.

### T66a. Filter bounds

Uniformly for |σ|≤2 and |τ|≥8p,

    |H_L(σ+iτ)| ≤ exp(−|τ|^p/2),

since the change in argument from iτ, multiplied by p, is ≤1/4 in magnitude. Inside this height the log modulus is at most (9p)^p=o(L/√D), by p≤D/log D. Moving the inverse integral to either boundary gives

    |k_L(u)| ≤ exp(o(L/√D)−2|u|).

The log modulus at each fixed complex s is bounded in absolute value by exp(O_s(p))=L^o(1). Thus the infinite version V of the reading is absolutely convergent. On I_L of T65 the finite tail costs O(exp(−6L)) by |W(exp v)|≪exp v. Uniformly for 0<b<2 with b>Θ,

    |V(t)| ≪_b exp(bt+o(L/√D)).

On RH the finite version has bound exp(L/2+O(L/√D)) on I_L by T56 at Y=exp(10L). This suffices for the bit threshold.

Repeat T65a with H_L replacing the Gaussian transform. The new vertical remainder at 1/4 is ≤exp(L/4+o(L)), while the residue has modulus exp(βL+o(L)) at every fixed zero of real part β≥1/2. The same J tails apply with the trivial growth bound on V. Thus

    sup_{I_L}|V| ≥ exp(βL−o(L)).

### T66b. Finite exponential representation

Take a fixed σ₀ strictly between 1/2 and Θ when Θ>1/2. For clarity the proof of the off-line assertion needs only zeros strictly above 1/2. Put T=(16L)^(1/p), so T∼D and T/p→∞. On the line Re s=2 write V as the inverse transform of

    H_L(s) (1−2·2^(−s)) / [s ζ(s)(1−2^(−s))].

Truncate at a height T′ in [T,T+1] then shift to a vertical line σ′ in [σ₀,σ₀+1/D]. Choose T′ and σ′ at distances ≥D^(−4) from all relevant ordinates and real parts respectively, for zeros through height T+5. The ordinary O(T log T) count leaves room. On these new contour pieces |1/ζ|≤exp(O(log² D)). To see this, center disks at 2+it, using the analytic function (s−1)ζ(s), bounded above by a fixed power of D for |t|≤T+1 on radius 7/2 and bounded below at the center by the absolute Euler product estimate. Jensen gives O(log D) zeros inside radius 3. Divide by their disk Blaschke factors there, choosing a radius between 5/2 and 3 avoiding boundary zeros. The quotient retains the boundary upper bound and the center lower bound. Harnack on the difference between the log upper bound and log modulus gives a polynomial lower bound in radius 2. Each removed factor there costs at most O(log D) in log modulus at the stated separation. The finitely bounded ordinates obey the same argument.

The old tails and horizontal pieces cost O(exp(−4L)) since T^p=16L. The new vertical integral is at most exp(σ₀L+o(L)) uniformly on I_L. Consequently for |u|≤2D,

    V(L+u)=P(u)+O(exp(σ₀L+o(L))),
    P(u)=Σ_ρ exp(ρu) P_ρ(u),

where the polynomials have degree less than the corresponding multiplicity, and the sum uses enclosed zeros. No coefficient bound or separation between distinct zeros is needed. Write d for total multiplicity. We require d=o(D). This follows from the classical zero density bound N(σ₀,T)≪T^{3(1−σ₀)/(2−σ₀)} log^5 T (Ingham, as used for right-hand zero sparsity), since σ₀>1/2 is fixed. The weaker O(D log D) ordinary count alone would give the same majority result with N=ceil(D log² D). The density input enters only the count of nodes.

### T66c. Stable interpolation of all multiplicities

Here are details of the determinant estimate to handle arbitrary subsets of the grid. For distinct λ_i and x_j set

    F(λ,x)=det(exp(λ_i x_j)) ∏_{h=0}^{d−1} h! / [Δ(λ)Δ(x)],

with increasing-power Vandermondes. The quotient extends to repeated entries. For |λ_i|≤B, |x_j|≤A,

    |F(λ,x)−1| ≤ exp(dAB)−1.

Indeed expand by the exponential series and Cauchy–Binet. The terms are indexed by 0≤h₁<⋯<h_d. Each term is a positive scalar ∏_{i=1}^d (i−1)!/h_i! times the product of two alternant quotients det(y_i^{h_j})/Δ(y), one for each variable list. These are Schur polynomials with nonnegative integer coefficients by the tableau formula, and the initial term is one. For nonnegative constant lists B and A the sum equals exp(dAB), seen by first letting all λ tend to B and taking the derivative rows of orders 0 through d−1, then all x to A. Equivalently take homogeneous coefficients first in a common scaling parameter, so no convergence at collisions is assumed. Positivity gives the displayed bound and absolute convergence everywhere.

At any d distinct sample nodes the denominator F of the interpolation formula is therefore ≥1/2 in modulus for large L, since B=T+3 and A=D^(−5). Replace one node by any u with |u|≤2D. The new F has modulus ≤exp(2dBD). The ratio of the x Vandermondes is ≤(3D·ND^5)^(d−1) by the least spacing. Cramer's rule now gives

    sup_{|u|≤2D}|P(u)| ≤ exp(o(L)) max_{selected nodes}|P|.

Indeed dBD=O(D³) and D³=o(L). At repeated frequencies the determinant formulas pass to derivative rows, which span precisely the polynomial multiples specified in T66b. At repeated evaluation nodes in the numerator the same bound holds by continuity.

Fix ε>0 and choose β>max(σ₀,Θ−ε) from a fixed zero. If d nodes have |V_L|≤exp((Θ−ε)L), interpolation and the contour error give a contradiction to T66a. The case d=0 is already excluded by the same local lower bound. Hence at most d−1 nodes are that small. At Θ=1/2 the same argument for the lower exponent requires moving the contour left of 1/2. The ordinary count then costs O(D log D), which exceeds N. The critical floor in the statement supplies exactly this lower bound. The majority test itself uses the raw magnitudes without any floor.

### T66d. Removing the critical floor using the ordinary zero count

A slight adjustment recovers the exponent directly from the magnitudes even on the critical line. Take p to be the largest even integer ≤D/(log D−log log D+5). Then T∼exp(5)D/log D and T/p→exp(5), enough for the 8p condition. Also (9p)^p≤L exp(−2p) eventually, preserving T66a. In the small-argument formula the bound p≤D/log D is replaced by this last inequality. Set N=ceil(D log log D), keep the interval length D^(−5), and always take σ₀=1/3. Now the ordinary count gives d=O(D)=o(N) and the same proof handles every Θ, including 1/2, with log(1+|V_L|)/L. This version needs no zero density estimate. Any diverging factor in place of log log D with log N=O(log D) suffices. To obtain just the median with a fixed error budget strictly below half, even a sufficiently large fixed factor suffices, since only the inequality d/N<1/2 minus the error fraction is then needed.

## T67. Arbitrarily slowly growing deterministic majority, positive weights

This is the recommended formulation of T65–66. It uses no zero density estimate or high-order kernel. Choose any integer N=N(L) tending to infinity. Put

    w=min(log L,N^(1/5)),   a=L/w²,   Y=exp(L+5L/w).

Take N equally spaced nodes t on [L,L+1], and use the real readings

    R_L(t)=∫₀^{log Y} W(exp v) exp((t−v)/2−(t−v)²/(4a)) dv / √(4πa).

Then for every ε>0 all but o(N) readings have

    | log(1+|R_L(t)|)/L − Θ | < ε.

One can replace every reading by a number within one absolute unit. The median recovers the raw exponent even with any additional fixed fraction <1/2 of arbitrary replacements. For the same error budget the majority at threshold exp(L/2+L/(log L)^(1/3)) characterizes RH, with eventual majority below on RH and above otherwise. This works on every unbounded sequence of L and uses only the period-four inverse through Y=X^(1+o(1)). The weights on W are positive and the weights on exp(−v/2)W(exp v) after division by exp(t/2) have total mass at most one. The subtraction forming W remains essential.

### Proof

The bilateral kernel transform is H(s)=exp(a(s−1/2)²). In place of the estimates in T66a one now has, for the infinite version R and b>Θ,

    |R(t)|≪_b exp(bt+a(b−1/2)²),

including the same bound with b=1 by the trivial estimate. On I_L the infinite tail is O(exp(−4L)) for large L. Indeed in the bound with b=1 the Gaussian in v is centered at t+a with variance 2a, so the tail costs exp(−(5L/w−2 log L−a)²/(4a))=exp(−(25/4+o(1))L) beyond the prefactor exp(t+a/4). On RH apply T56 at Y directly to the normalized positive average. The bound is exp(L/2+O(L/√log L)) on [L,L+1], independent of how slowly w diverges.

The T65a extractor J still gives sup_{I_L}|R|≥exp(βL−o(L)) for every fixed nontrivial zero ρ of real part β≥1/2. In detail the residue multiplier has log modulus a Re((ρ−1/2)²)=o(L), the new integral at 1/4 costs O(exp(L/4+a/16)), and the tails outside the interval are negligible using the trivial bound. No decay rate in terms of varying zeros enters this step.

Shift the T66b contour with T=4w, σ₀=1/3 and w replacing D in the separation construction. On the horizontal pieces and old tails the Gaussian transform supplies exp(−16L+O(a)) or better. The vertical integral costs exp(L/3+o(L)). Thus uniformly on I_L,

    R(L+u)=P(u)+O(exp(L/3+o(L))),

with total dimension d=O(w log(2w)), frequencies bounded by B=4w+3. This is an approximation to the actual signed waveform, without separating any nearly coincident zeros.

Partition [0,1] into ceil(w³) equal cells, assigning endpoints once. In each cell, d sufficiently separated small nodes would contradict the local lower bound. To see this, translate the cell's left end to zero, absorbing exponentials and polynomial translations in the coefficients. In T66c the denominator now has dBA≤dB/w³=o(1). The grid spacing is at least 1/N. When N is very large use only a separated subset as follows. If a fixed fraction η>0 of the full grid were small, some cell would contain at least ηN/ceil(w³) small nodes. This exceeds 2d eventually by N≥w^5. Taking every floor(ηN/(d ceil(w³)))th among them gives d nodes at distance ≫η/(d w³) apart. The Vandermonde ratio is at most (C D d w³/η)^d, D=log L, and the numerator F costs at most exp(3dBD). Together these are exp(o(L)) because w≤D. The interpolation then forces the supremum on I_L below exp(βL−o(L)) for a fixed β>max(1/3,Θ−ε), a contradiction. This proves the proportion assertion. For unrestricted N the contradiction applies to the separated d nodes just selected, not to arbitrarily close nodes in an oversampled cell.

The Gaussian scale is what permits slow growth. Its multiplier is exactly one at the real critical point, loses only exp(−o(L)) at every fixed zero and cuts the contour at any prescribed slowly growing height. The width of averaging in log time is √(2L)/w. In exchange the number of scalar observations has no required growth rate beyond divergence.

## T68. One complex reading at a fixed frequency, with deterministic resolution of ties

The Gaussian can also recover individual zeros. Fix c>0 and τ real. Put

    a=cL,   t=L+√L,   τ_L=τ+1/(2c L^(2/3)),
    s₀=1/2+iτ,    s_L=1/2+iτ_L,
    Y=exp(20(1+c)L).

Take the T67 integral through log Y with kernel

    k(u)=exp(s_L u−u²/(4a))/√(4πa).

Allow a fixed nonzero polynomial Q with complex coefficients, initially Q=1. Replace k by Q(∂_u)k in that integral and call the resulting complex reading Z_Q. All operations use the same period-four input. The frequency shift apart, these are Gaussian moments of one signed history.

For each distinct nontrivial zero ρ=β+iγ on or to the right of 1/2 let m_ρ be its multiplicity minus the order of Q there. Keep only m_ρ>0. Write

    f_ρ=β+c[(β−1/2)²−(γ−τ)²].

The scalar law is

    lim log(exp(L/2)+|Z_Q|)/L = max(1/2, sup f_ρ).

Moreover the raw logarithm has limsup strictly below rate 1/2 if there are no retained f_ρ≥1/2. If there are any such poles, take the lexicographic maximum of (f_ρ,β,γ). This is a single pole. For that pole

    log |Z_Q| = L f_ρ + √L β + L^(1/3)(γ−τ) + (m_ρ−1) log L + O(1).

Thus the terms in descending order give four successive limits, resolving even equal leading rates. The small imaginary shift has a purpose even at τ=0 where conjugate poles always tie. Two real linear functionals give one complex value.

### Proof and leading constant

Write G(s)=(1−2·2^(−s))/[s ζ(s)(1−2^(−s))]. On Re s=2 the full integral has multiplier Q(s)G(s) exp(cL(s−s_L)²). Truncation at log Y costs O(exp(−2L)) by completing the square as in T67. In fact the center in the absolute bound is t+cL and the tail distance exceeds 17(1+c)L. Derivatives contribute only a fixed polynomial in 1+|u|/L at fixed c,τ. Shift to a line σ=1/2−h with 0<h<min(1/4,1/(2c)) chosen away from zero real parts at bounded heights. On that line the rate is at most σ+ch²<1/2. It suffices to shift a fixed finite rectangle, choosing its top and bottom ±T away from zero ordinates, large enough that 2+c(9/4−(T−|τ|−1)²)<−3. The untouched tails and horizontal integrals are exponentially negligible by the Gaussian. All constants may depend on c,τ,Q. The factor G has a zero at 1, and no other poles in this rectangle besides the nontrivial zeros. Each pole left of 1/2 in the rectangle has rate <1/2 by the choice of h.

For a retained pole let C_ρ be the leading Laurent coefficient of QG, multiplying (s−ρ)^(−m_ρ). Define Φ(s)=ts+cL(s−s_L)². Its derivative at ρ is L(1+2c(ρ−s₀))+o(L), whose leading coefficient has real part ≥1 on the right. Since Φ″=2cL and all higher derivatives vanish, the residue is

    exp(Φ(ρ)) L^(m_ρ−1)
      [C_ρ (1+2c(ρ−s₀))^(m_ρ−1)/(m_ρ−1)! + o(1)].

The bracket tends to a nonzero number. The real part of Φ(ρ) is exactly L f_ρ+√L β+L^(1/3)(γ−τ)−L^(−1/3)/(4c). All comparisons are among a fixed finite list. Distinct pole contributions tie in at most the first two coordinates. This proves the assertions, and division by the displayed exponential and power of L recovers the complex leading coefficient. When no retained pole reaches the floor, use log zero equal to −∞ in the raw statement.

### T68a. A single frequency suffices for the edge

Take Q=1 and τ=0. Let F(c) be the displayed clipped limit. Then

    Θ−cγ² ≤ F(c) + Θ−β  for every right or critical zero,
    F(c) ≤ Θ+c/4.

Equivalently F(c)≥β−cγ². Thus lim_{c↓0} F(c)=Θ. RH holds exactly when F(1/k)=1/2 for every positive integer k, equivalently for an unbounded sequence of k. In that case for all sufficiently large k the raw rate is strictly less than 1/2 at τ=0, since the real point 1/2 is not a zero and the nearest ordinate has positive distance. Off RH the rate exceeds 1/2 at every sufficiently large k. This gives an iterated one-complex-reading threshold with no adjustable unknown phase.

### T68b. Recovering the entire right and critical list in exact limits

Fix c=1. For any rational τ, the branch with raw rate ≥1/2 returns one exact pole, its remaining multiplicity and its leading Laurent coefficient. Multiply Q by (s−ρ)^(m_ρ) and repeat until the raw upper rate falls strictly below 1/2. Only finitely many poles are eligible since |γ−τ|²≤3/4. Every strictly right-hand pole is eligible on an open interval about its ordinate, hence found at some rational τ. For critical poles use the slightly lower fixed threshold 1/2−1/32 and choose h in (1/8,1/4). The contour error is strictly below this threshold. Some left poles can now occur too, so include all poles with β>1/2−h in the list. In this strip Re(1+2(ρ−s₀))>1/2 and the same residue argument applies. Eligibility forces β>1/2−1/8 since β+(β−1/2)² is increasing there and its value at 3/8 is below the threshold. Every critical pole is now eligible on an open interval. Discard returned poles strictly left of the line. Reflection supplies the remaining zeros.

This last reconstruction uses exact successive limits, including exact coefficients in Q, and is not a finite precision root isolation algorithm. Errors in removing a recovered pole can reintroduce its exponential growth. The initial edge test uses Q=1 throughout.

## T69. Real Gaussian moments recover every zero in a prescribed band without sequential subtraction

T68b's sensitivity to subtraction can be removed. Fix any T≥1. Use

    c=1/(100T²),   a=cL,   t=L,   τ_L=0,   Y=exp(20(1+c)L).

Here τ_L=0 means exactly zero, with no perturbation. Use k(u)=exp(u/2−u²/(4a))/√(4πa). Form N=ceil(log L) and the 2N real moments

    z_j=∫₀^{log Y} W(exp v) k^(j)(L−v)dv,    0≤j<2N.

Each moment may be rounded with absolute error ≤exp(L/3). Define the N by N real symmetric matrix H=(z_{i+j}) starting at i=j=0. Count its singular values greater than exp(2L/5−L^(3/4)), obtaining d. If d=0 return the empty multiset. Otherwise take the leading d by d submatrices

    A=(z_{i+j}),    B=(z_{i+j+1})

and return the roots of det(B−sA) with multiplicities.

For this fixed T, for all sufficiently large L the degree is exactly the total multiplicity of the nontrivial zeros satisfying

    f_ρ = β+c[(β−1/2)²−γ²] ≥ 2/5.

The returned multiset can be matched to this list with maximum error O_T(exp(−κ_T L)) for some κ_T>0. In particular every zero with β≥1/2 and |γ|≤T is recovered, since then f_ρ≥0.49. Additional zeros can be returned according to the precise inequality above. No unknown zeros, multiplicities, separations or rank estimates enter the readings or the extraction rule. This is an asymptotic error guarantee, with no claimed effective startup L. The construction uses fixed T before L tends to infinity.

### Uniform moment expansion

Use the T68 rectangle with σ in (1/4,3/10) and fixed sufficiently large height, chosen away from zeros. Its vertical rate is below 0.31. The extra factors s^j cost exp(o(L)) on compact pieces. On the infinite tails the same holds at the endpoints and the growth beyond is absorbed by half of the Gaussian decay, taking the rectangle high enough. In the physical truncation, Cauchy's derivative estimate on the unit circle gives

    |k^(j)(u)| ≤ j! exp(O_c(1+|u|/L)) k(u)

for real u and L≥1. Since j≤2N the factorial costs exp(o(L)), leaving the tail negligible. Every omitted pole in the rectangle has a fixed strict gap below 2/5. Poles to the left of σ cannot qualify since β+c(β−1/2)²≤0.303 for 0≤β≤0.3. Consequently for some fixed e>0 uniformly over all the moments, including reading errors,

    z_j= Σ_{eligible ρ} Res_{s=ρ} [s^j G(s) exp(Lφ(s))] + O_T(exp((2/5−e)L)),
    φ(s)=s+c(s−1/2)².

Here G is from T68. The finite pole list is closed under conjugation. Equality at the cutoff is included in the main sum.

### Rank and pencil proof

Let r be the true total multiplicity. At a pole of multiplicity m let b_h be the coefficient of (s−ρ)^(−1−h) in G(s)exp(Lφ(s)) for 0≤h<m, and put b_h=0 for h≥m. Then b_h=exp(Lφ(ρ)) times a polynomial of degree ≤m−1−h for h<m. In particular b_(m−1) is the exponential times a nonzero constant. Form the block C_ρ=(b_{i+j}) for 0≤i,j<m. Reversing columns makes it triangular with constant anti-diagonal before reversal. Thus

    ‖C_ρ‖ ≤ exp(L f_ρ) poly_T(L),
    ‖C_ρ^(−1)‖ ≤ exp(−L f_ρ) poly_T(L).

Let V have rows indexed by i=0,…,N−1 and columns indexed by (ρ,h), 0≤h<m, with entries [u^h](ρ+u)^i. Its first r rows form an invertible square V₀ for N≥r, since a polynomial of degree <r vanishing to the prescribed orders is zero. Write C for the block diagonal matrix of the C_ρ. The unperturbed H equals V C V^tr by multiplication of Taylor polynomials. The transpose here is ordinary, including for complex entries. This matrix has rank r, and its leading r by r submatrix A₀=V₀ C V₀^tr has inverse norm at most exp(−2L/5) poly_T(L). The r-th singular value of the full matrix is at least the smallest singular value of this compression. The discarded matrix has norm at most N times its entrywise bound. Singular value perturbation therefore gives d=r eventually, also when r=0.

On jets at ρ multiplication by s acts by the lower triangular matrix J_ρ with diagonal ρ and ones immediately below. With J block diagonal, the exact shifted compression is B₀=V₀ C J V₀^tr, so

    A₀^(−1)B₀=(V₀^tr)^(−1) J V₀^tr.

This matrix is fixed even if the moment magnitudes have very different exponents. In particular

    A^(−1)B−A₀^(−1)B₀
      = A^(−1)[(B−B₀)−(A−A₀)A₀^(−1)B₀]

has norm O_T(exp(−eL/2)) by the inverse bound and a geometric series. This ordering avoids multiplying the moment error by the full growth of B₀. On a small circle of radius exp(−eL/(4r)) around each distinct pole, the resolvent of the fixed matrix is O_T(exp(eL/4)) by the finite Jordan series. The perturbation times the resolvent has norm <1, uniformly along the straight homotopy. Each circle retains its root count, giving the asserted matching including repeated poles.

### Interpretation

The singular value count handles unknown rank. The finite pencil handles conjugate pairs, zeros at equal rates and nonsimple zeros without splitting their residues manually. An absolute moment error of one is already much smaller than the allowed error, so integer moments suffice. Solving the pencil with uncontrolled floating point relative errors is a separate issue. The exponential guarantee concerns the roots of the specified rounded matrix polynomial.

## T70. A growing band with no zero separation assumption

The fixed-band pencil extends to T=L^b for any fixed 0<b<1/2. The key is to invert the residue pairing in the polynomial quotient, without inverting a Vandermonde on the individual zeros. All comparisons here are for sufficiently large L depending on b.

Use T69 with the following changes.

* In the moments replace W by M=(I−D)(I+2D)A from T60, so only three dilations of the same period-four inverse enter. The transform factor is now G(s)=1/[sζ(s)]. This removes possible small denominators of 1/G near the line one at nonzero ordinates.
* Set N=ceil(T log² L). Round each of the 2N moments independently with absolute error ≤exp(L/3).
* Among the N+1 equal bins partitioning [0.37,0.45], choose any bin whose interior contains no normalized log singular value L^(−1)log σ_j(H), using −∞ at zero. Such a bin always exists. Take its midpoint q and count d normalized log singular values above q. Use the leading d by d pencil of T69.

There is an absolute κ>0 such that its roots can be matched, including multiplicity, within exp(−κ L/N²) to precisely the nontrivial zeros satisfying

    f_ρ=Re φ(ρ) ≥ q,       φ(s)=s+(s−1/2)²/(100T²).

In particular these include every right or critical zero through T. At the band boundary this is an inclusion and matching assertion. It does not require deciding which side of T a numerically indistinguishable ordinate lies on. The extra returned zeros also belong to the true list within the matching error.

### T70a. Uniform contour estimates

Move from 2 to a vertical line in [0.25,0.28], with height between 40T and 40T+1, selected at distances ≥L^(−5) in the corresponding coordinates from zeros through height 40T+5. This is possible by the ordinary count O(T log T)=o(N). The disk argument of T66b gives exp(O(log² L)) reciprocal bounds. At most o(N) zeros counting multiplicity lie inside. The shifted vertical contribution is ≤exp(0.29L) for all 2N moments since |s|^(2N) costs exp(O(N log L)) and c=1/(100T²). The horizontal pieces and unshifted tails are negligible by c(40T)²=16. More explicitly beyond 40T the growth of 2N log(2+|τ|) is dominated by cLτ²/2 uniformly. The physical truncation bound of T69 remains valid since a=L/(100T²) tends to infinity. The unit-circle derivative bound costs j! exp(O(1+|u|/a)), with log(j!)=O(N log L), absorbed by the omitted Gaussian tail. With rounding included the error matrix norm is ≤exp(0.34L).

Write D₀ for the list of zeros crossed with multiplicities. All f≥0.36 zeros belong to D₀ by the height and real-part bounds. The derivative of φ is bounded by 3 on the rectangle enlarged by one. We will use repeatedly

    N log L=o(L/N).

### T70b. Norms of partial residue matrices

Split D₀ at any level h in [0.36,0.46] whose distance from every f in the list is ≥L^(−3). Such a level exists within any subinterval of length ≥L^(−2) there for large L. For the high part take all f>h and for the low part take the rest. For a nonempty part let r be its total multiplicity, and let u and v be respectively its smallest and largest f. Its residue matrix has entries

    Σ Res_{ρ in part} s^(i+j) G(s) exp(Lφ(s)),    0≤i,j<N.

The shifted matrix has one extra factor s. The following bounds are uniform:

1. The two norms are at most exp(Lv+O(N log L)).
2. The first matrix has rank at most r. For the high part its leading r by r square is invertible with inverse norm ≤exp(−Lu+O(N log L)).

For the norm estimates surround the distinct centers of each part by the union of disks of common radius between L^(−7) and 2L^(−7), avoiding tangencies. Integrate around the boundary of the union with positive domain orientation, including any inner boundaries. No disk meets a center in the other part by the separation in f, or a zero outside the rectangle by the contour choices. Every boundary point is at least L^(−7) away from the centers, and the total length is at most 4πr L^(−7). The T66b disk estimate, with the corresponding change in separation exponent, bounds G by exp(O(log² L)) on these curves. If needed on the left edge use disks centered at 2+it as there, since all real parts on the new curves exceed 0.24. The exponential rate differs by O(L^(−7)) from that of a center. Powers through 2N cost exp(O(N log L)). This proves the first assertion. The rank bound follows directly from vanishing modulo

    P(x)=∏_{ρ in part}(x−ρ)

with repetitions included.

### T70c. Inverting the pairing on the whole group

In C[x]/P use the monomial basis of degrees 0 through r−1. Denote the top coefficient functional by ℓ. For a polynomial p, ℓ(p mod P) equals the sum of residues of p/P at the roots, by division and expansion at infinity. For functions holomorphic in neighborhoods of the roots use their unique polynomial representatives matching the required jets. In particular let

    g(s)=P(s)G(s) exp(Lφ(s)).

This is holomorphic and nonzero at the roots in the high part. Its reciprocal is holomorphic in the union of disks there after removing the apparent singularities at the centers. Indeed 1/G=sζ(s) has its only pole at 1, separated by a fixed positive distance from nontrivial zeros. The unshifted square is the pairing ℓ(p q g mod P).

The basic matrix of ℓ(p q mod P) has inverse given by the coefficients of

    U(x,z)=(P(x)−P(z))/(x−z).

Indeed ℓ_z(U(x,z)q(z) mod P(z))=q(x) for deg q<r by the residue formula, or by expansion at infinity. Its coefficient norm is exp(O(N log L)) by the elementary symmetric sums and |ρ|≤41T+1. For multiplication by g the inverse sends an input q to the coefficients in x of

    (1/(2πi)) ∮ U(x,z) q(z) / [P(z)g(z)] dz.

The integral is on the same group boundary. The formula follows by replacing q/g by its jet representative and applying the preceding identity. On the boundary |P(z)|≥L^(−7r), |1/G(z)| is polynomially bounded, and exp(−L Re φ(z))≤exp(−Lu+o(1)). The two factors 1/P cost at most exp(O(N log L)). This proves the inverse bound. No intra-group spacing appears anywhere. The shifted high square equals the unshifted one times the matrix of multiplication by x modulo P, a companion matrix of norm exp(O(N log L)).

### T70d. Singular value counts without a gap in the true rates

A direct subtraction of the low part could swamp the smallest high singular value when two rates nearly coincide. Instead restrict inputs to

    p=P_low q,    deg q<r_high,

where P_low is the product for all low poles including repetitions, or one if empty. These polynomials fit inside N dimensions. All low residues vanish identically. On the first r_high output coordinates the high pairing is that of T70c with g replaced by g P_low. The inverse bound is unchanged in form since every point of the high boundary is at distance ≥L^(−7) from all low roots. Also ‖p‖≤exp(O(N log L))‖q‖ in coefficient norms. By the variational characterization the r_high-th singular value of the full residue matrix is at least exp(Lh−O(N log L)). The next is at most exp(Lh+O(N log L)) by the rank and low norm bounds. At rank zero only the upper bound is needed. The errors of T70a preserve these bounds after enlarging the constants.

For any x∈[0.37,0.45] choose good levels h on both sides at distances between L^(−2) and 3L^(−2). The preceding estimates imply, with a uniform E=O(N log L/L)=o(1/N),

    # {f>x+E} ≤ # {log σ_j(H)/L>x} ≤ # {f>x−E}.

Indeed use the high rank at a level just above x+E/2 for the lower estimate and just below x−E/2 for the upper, choosing E with sufficiently large constant. Here the stated L^(−2) distances are measured from those two shifted points. This gives the squeeze without requesting a true rate gap in advance.

Write Δ=0.04/(N+1) for the half-width of the selected empty bin. Apply the squeeze at q±3Δ/4. Their middle counts coincide. It follows that no f lies in [q−Δ/2,q+Δ/2], and d is exactly the high count at q. This also handles a singular value on a bin endpoint.

### T70e. Root matching

For d>0 use T70c on the high group at q. Its leading square has inverse norm at most exp(−L(q+Δ/2)+O(N log L)). The omitted part and errors in either square have norm at most exp(L(q−Δ/2)+O(N log L)). As in T69, the perturbed pencil matrix A^(−1)B differs from the companion matrix by at most exp(−LΔ+O(N log L)). For the resolvent of the companion use the T70c integral for multiplication by 1/(z−x), or directly the polynomial

    (P(z)−P(x))/[(z−x)P(z)] mod P(x).

For |z|≤42T+2, at distance ≥r₀ from every high root, its multiplication norm is ≤exp(O(N log L)) r₀^(−d) for r₀<1. To see the norm bound without iterating a large companion matrix, the column for x^j is represented by

    [z^j(P(z)−P(x))/P(z) − (z^j−x^j)]/(z−x),

a polynomial of degree <d. Its coefficients obey the stated bound. Take r₀=exp(−0.005L/N²). On the boundary of the union of disks around the high roots of common radius between r₀ and 2r₀ avoiding tangencies, the product of the resolvent and perturbation norms tends to zero. Thus each component retains its root count along the straight homotopy by the argument principle. Its diameter is at most 4d r₀. Since log N=o(L/N²), this proves the matching with, for example, κ=0.002. Empty rank gives the asserted empty multiset directly.

The contour, disk groups and high/low polynomials are used in the proof only. In particular the polynomial quotient construction requires no external zero list in the actual measurement. The bound b<1/2 comes from N² log L=o(L) and is a sufficient range for this argument.

### T70f. Native check with a repeated pole and a close neighbor

The synthetic moments were z_j=7x^j+3j x^(j−1)+2y^j+5z^j for j=0,…,12 with x=1/2, y=5001/10000, z=−1/3. These force a repeated pole at x. Inputs are reproducible by pencil.py. Duck 2.3.5 core 0.11.3, 512 bits, ordinary submissions.

* TWO108_RANK, GEN3_COMPLEX_RANK, RANK.json and RANK.return, COMPLETED, EXACT_RANK 4 on the 6 by 6 Hankel matrix. result_ref 8633f9c2c0fcd6e7debe7e7e3d9331a25298c3184d931705c6d191108e1b44f0.
* TWO108_PENCIL, GEN3_COMPLEX_SOLVE, PENCIL.json and full PENCIL.receipt, COMPLETED. result_ref 7264cbeef5a66ed40f2221f7bceecedef52ebe00dc754a93896c512047503cda. On the leading 4 by 4 shift solve, check_pencil.py verified that all real and imaginary rational enclosures contain the companion entries. Columns one through three are successive basis vectors starting at row two. The last column is (1667/40000,−15001/120000,−3751/15000,35003/30000), from the negative lower coefficients of (s−x)²(s−y)(s−z). Every width was below 2^(−400).

These check the exact rank and companion conventions on synthetic moments. They do not measure the asymptotic contour error on arithmetic data.

## T71. Exponentially higher bands by modulation

Use the same M from the period-four history through Y=exp(20.2L). Fix 0<b<1/2. At any real center τ with |τ|≤exp(L^b), take c=1/100, a=cL and

    N=ceil(L^b log L),
    z_j(τ)=∫₀^{log Y} M(exp v) exp(iτ(L−v)) k^(j)(L−v) dv,
    k(u)=exp(u/2−u²/(4a))/√(4πa),    0≤j<2N.

Use T70's singular bin and pencil with these complex moments, again allowing absolute errors ≤exp(L/3). Add iτ to every output root. Uniformly over the entire stated center range the outputs match the zeros with

    β+[(β−1/2)²−(γ−τ)²]/100 ≥ q

within r=exp(−0.002L/N²), counting multiplicities. All right or critical zeros within two ordinate units of τ qualify. The cost is 2N complex moments per center. Covering the full height range by unit spacing has cost proportional to the number of centers. The statement is also useful at just one chosen high band.

### Proof of uniformity

Write z=s−iτ in the proof of T70. The integral on Re z=2 now has integrand

    z^j G(z+iτ) exp(Lφ(z)),    φ(z)=z+(z−1/2)²/100.

The physical truncation estimate is unchanged since the modulation has unit modulus and the derivatives act on k alone. The rectangle in z has bounded size. By the centered Jensen estimate of T66b it contains O(log(3+|τ|))=O(L^b)=o(N) zeros including multiplicity, uniformly also in its enlargement by a fixed radius. Choose the two horizontal sides independently at heights of absolute value between 40 and 41 and the vertical side in [0.25,0.28], separated from the zeros by L^(−5). On these sides and the residue group boundaries the same Blaschke factor proof gives

    log⁺ |G(z+iτ)| ≪ log(3+|τ|) log L.

The polynomial growth input holds on the fixed strip of the enlarged disks, with the pole at 1 removed as before. The tail on Re z=2 uses the absolute reciprocal Euler product even where the shifted ordinate is small. The term 1/G on high group boundaries is bounded by exp(O(log(3+|τ|))) as the pole at 1 stays away from all nontrivial zeros. All polynomial quotient calculations now use roots ρ−iτ of bounded modulus. The same O(N log L) losses cover moment powers, denominators, norms and contour lengths. Since N² log L=o(L), all margins in T70 hold uniformly. Complex symmetry still uses ordinary transpose in the residue pairing and the Euclidean singular values in the variational argument. No claim of Hermitian positivity is needed.

### T71a. Joining overlapping lists

For unit-spaced centers, duplicates may be removed without resolving close pairs. At the boundary between τ and τ+1 choose a horizontal cut at ordinate in [τ+0.4,τ+0.6] farthest from the reported ordinates in the two lists. It has clearance ≫1/N by counting gaps. Keep each list only between its adjacent cuts. Every true right or critical zero in the covered range belongs to both lists near any candidate cut, and its matching error is much smaller than the clearance. Thus no such zero is lost or double counted. For a precise assertion about additional left-hand roots, within each cut interval return only the sublist above a vertical cut chosen similarly in [0.47,0.48] away from the reported real parts. Every true zero on or to the right of 0.47 within one unit of the center has rate ≥0.46, so the clipped output matches exactly the true zeros inside these rectangles with multiplicity. The cuts are part of the observation rule. The estimates alone need not decide exact equality of a real part to 1/2.

## T72. Uniform matching through exp(L^b) for every b<1 via polynomial fits

The singular bin spends a factor of N in the exponent. We can remove that cost by changing the decoder. This section also gives a uniqueness statement about noisy truncated moments that does not assume the poles are separated.

Fix 0<b<1, use T71 with N=ceil(L^b log L), |τ|≤exp(L^b), and the same 2N complex moments and absolute error budget. Let φ(z)=z+(z−1/2)²/100. For a monic polynomial P of degree d≤N put ℓ_P equal to the top coefficient on the quotient by P as in T70c. Interpret entire functions modulo P by their jets, including at multiple roots. A fit consists of P and a polynomial g of degree <d subject to the following open conditions:

* All roots of P have modulus <50.
* g is invertible modulo P. Both g and its inverse representative have coefficients of modulus <exp(L/100).
* For 0≤j<2N,

      |ℓ_P(z^j g exp(Lφ) mod P) − z_j(τ)| < exp(0.35L).

Degree zero is allowed with the zero functional and no g conditions. Select any fit. Add iτ to its roots. Clip the shifted list to |Im s−τ|≤a on top and ≤a′ in depth below the center, with a,a′ chosen independently in [1,2] for maximal clearance from the reported ordinates on the respective sides. Likewise retain only Re s≥u where u in [0.47,0.48] maximizes clearance from reported real parts. Ties of cuts can be settled either way.

For every sufficiently large L uniformly in τ the clipped list matches exactly the true zeros in that rectangle, including multiplicities, within

    exp(−0.005L/N).

Thus all right and critical zeros within one unit of the center are recovered. The clipping can instead use T71a's unit grid boundaries. Each fit may be chosen independently. Obvious changes to the bound by a factor two for rounding reported roots are absorbed by the slack below.

### T72a. Existence

Use the true rectangle of T71, and take P₁ to be the monic product of *all* crossed poles in the z coordinate with multiplicities. Their number is O(L^b)<N eventually. Take g₁ to be the jet representative of P₁(z)G(z+iτ). The T71 contour estimates still apply to the forward integral, since N log L=o(L) suffices. Its residue sum is exactly the displayed functional. To bound g₁ and its inverse use the T70c interpolation integral with U(x,z) and denominator P₁(z), multiplying by the function to be represented. On the disks used there both functions are holomorphic after removing the apparent singularities at the roots. On the boundary |P₁| and its reciprocal cost exp(O(N log L)), and the same bound holds for G and its reciprocal. Hence the coefficients of g₁ and its inverse cost exp(O(N log L))=exp(o(L)). This proves existence with strict slack.

### T72b. Two fits force the same high roots

Let (P₁,g₁) and (P₂,g₂) be any two fits of degrees d₁,d₂. When d₁>0 multiply the functional difference by P₂, that is, test on z^j P₂ for 0≤j<d₁. These polynomials have degree <2N and coefficient sum ≤51^N. The second functional vanishes, whence

    |ℓ_{P₁}(z^j P₂ g₁ exp(Lφ) mod P₁)| ≤ exp(0.35L+o(L)).

Use the basic inverse pairing U of T70c and then multiply modulo P₁ by the given g₁ inverse. Monomial reductions for degrees <2N have norm exp(O(N log N)) uniformly over all allowed polynomials. For example integrate the T70c representative formula on |z|=51, where |P₁|≥1 and |z|^(2N)≤51^(2N). Therefore

    R=(P₂ exp(Lφ) mod P₁)    has coefficients ≤ exp(0.36L+o(L)).

This conclusion is algebraic in the measured moment differences, and uses no inversion of the exponential. Interchange the fits to obtain the corresponding reverse bound.

Surround the combined roots of both fits by disks of common radius between r and 2r, r=exp(−0.01L/N), avoiding tangencies. Each connected component has diameter ≤8Nr. On any component meeting Re φ≥0.42 the entire component satisfies Re φ≥0.41 eventually, by the uniform derivative bound on |z|≤51. There

    |R(z) exp(−Lφ(z))| ≤ exp(−0.05L+o(L)).

On the boundary |P₂(z)|≥r^(d₂)≥exp(−0.01L). Rouché therefore makes the zero count of P₂ equal to that of P₂−R exp(−Lφ) in the component. The latter vanishes to at least the prescribed multiplicities at every root of P₁ there. This proves one inequality of counts. The reverse comparison gives equality. If one degree is zero, use the nonempty fit as the first one and the constant polynomial one as the second, giving an immediate exclusion of high roots. This argument applies to components with holes by using all oriented boundaries.

Compare the selected fit with the true one. Inside the clipping rectangle Re φ≥0.47−4/100=0.43, and every actual zero there is in the true rectangle. The cuts have clearance ≫1/N from the selected roots. Any component reaching the retained region and containing a root there has equal counts in both lists. Its diameter is below the clearance, so no root in that component is separated from its matching partner by a cut. Finally 8Nr≤exp(−0.005L/N) for large L. This proves the claim.

### T72c. Meaning of the fit rule

The existence quantifier can be implemented by search. With moments rounded to Gaussian integers, enumerate rational complex coefficients and dovetail strict inequality checks. The entire remainder map is continuous in monic coefficients even at repeated roots, by integration on |z|=51 or evaluation of a convergent power series at the companion matrix. The unit condition is open and inversion is continuous there. Strict slack at the true fit therefore gives an open neighborhood with rational witnesses. Computable parameters, for instance integer L and rational b and τ, allow certification to increasing precision, using any certified upper bound on the possible companion norm to bound the series tail. One may approximate roots for the cuts and select rational cuts of clearance at least 0.001/(N+1), since elementary gaps allow this on the shortest interval as well. This is an eventual terminating search for large L. Its running time is not bounded here. T70–71 give the more direct matrix procedure when the smaller height range suffices.

## T73. Direct matrix decoder for T72, avoiding the fit search

The same 2N moments suffice. We use singular subspaces twice. The first step supplies candidate root groups, possibly including extraneous roots. The second step measures the dimension of the space of allowable remainders in each group. This determines exactly how many roots to keep there, without dividing by distances inside the group.

Use the N by (N+1) Hankel matrix H=(z_{i+j}) for 0≤i<N, 0≤j≤N. View column vectors as coefficient lists in ascending powers. Let S be the span of its right singular vectors of singular value ≤exp(0.36L), including the entire nullspace. Select any polynomial Q of coefficient norm one in S of degree ≤floor(N/2). The proof below gives existence. Set

    r=exp(−0.001L/N).

Take connected components of the union of disks around all roots of Q with common radius in [r,2r] avoiding tangencies. Ignore components disjoint from

    |z|≤5,    Re φ(z)≥0.42.

For each remaining component let B be the monic product of its Q roots with their multiplicities, m=deg B. Map S to coefficient space of dimension m by taking remainders modulo B. With Euclidean coefficient norms, let k count the singular values of this map greater than exp(−0.01L). Keep m−k copies of any one center in the component. Add iτ and clip as in T72. The clipped multiset matches the same true rectangle as in T72 with maximum error ≤exp(−0.0005L/N) for large L.

The procedure consists of singular subspaces, a linear intersection, ordinary polynomial roots, remainders and singular value counts. The proof concerns these operations in exact arithmetic on the supplied noisy moments. It does not assume that unmonitored floating point operations preserve the small thresholds.

### T73a. What the first singular subspace captures

Use the true full rectangle polynomial P and g from T72a, with d=deg P=o(N). The residue matrix differs from H by norm ≤exp(0.34L). Every multiple p of P of degree ≤N is killed by the residue matrix. Hence its distance to S is at most exp(−0.02L)‖p‖, by orthogonal projection onto the higher singular space. Also dim S≥N+1−d, so S intersects the first floor(N/2)+1 coordinates nontrivially.

For any q∈S of norm at most one, multiplication by H has norm at most exp(0.36L). Inverting the top pairing and g exactly as in T72b, with the true g and its inverse bounded by exp(o(L)), gives

    R_q=(q exp(Lφ) mod P),    ‖R_q‖≤exp(0.36L+o(L)).

For d=0 all congruences are vacuous and R_q=0. Everywhere in |z|≤6 with Re φ≥0.41 the analytic function h_q=R_q exp(−Lφ) has modulus ≤exp(−0.05L+o(L)) and q−h_q vanishes at every true root there to its full order.

### T73b. Candidate groups and local division

For any normalized Q of degree n≤N/2, at points of |z|≤6 of distance ≥r/2 from every root,

    |Q(z)| ≥ (r/40)^n ≥ exp(−0.001L+o(L)).

Indeed divide the product of distances by the product of 1+|root|, using that the latter times the absolute leading coefficient majorizes the coefficient norm. For roots of modulus >13 the individual ratio is bounded below by 1/2, and for the others use r/28. This also handles a tiny leading coefficient. Consequently every true root in the displayed high region lies within r/2 of a Q root. All retained components lie inside that high region for large L by their diameter ≤4Nr and the fixed margin 0.42−0.41.

On the boundary of a retained component the comparison between Q and Q−h_Q gives by Rouché at least as many Q roots as true roots inside. Write A for the monic product of the latter with multiplicity, a=deg A≤m, and P=A C. Every boundary point is at distance ≥r/2 from every true root. Indeed a true root any closer would belong to the high region by continuity and hence lie within r/2 of a Q root, impossible at a boundary point. The same argument applies to holes. Thus |A|, |C| and |B| on the boundary are each at least (r/2)^N.

For q in the unit ball of S the remainder q mod A equals the jet representative of h_q there. The representative integral of T70c on the component boundary, using the preceding denominator bound, yields

    ‖q mod A‖ ≤ exp(−0.048L)

eventually. For a=0 use the zero remainder. In particular the same conclusion holds for Q. Write Q=B D with D possibly nonmonic. On the boundary |Q|≥exp(−0.001L+o(L)) while |B|≤exp(o(L)). Since D is nonvanishing throughout this component, h_Q/D is holomorphic there and represents B modulo A. The same estimate gives

    ‖B mod A‖ ≤ exp(−0.046L).

This step localizes the approximate divisibility even when Q has roots of arbitrarily large modulus elsewhere.

### T73c. Upper bound for the remainder rank

Polynomial division by any monic polynomial with roots in |z|≤6, on inputs of degree ≤2N, costs exp(O(N log N))=exp(o(L)) in coefficient norm for both quotient and remainder. For the quotient expand the reciprocal at infinity on |z|=7 and take the polynomial part. For the remainder subtract. The same bounds hold for fixed larger root disks after increasing the circle.

Write q=B v+w with deg w<m. Then

    w mod A = (q mod A) − ((B mod A)v mod A).

Consequently every unit input in S gives a w at distance ≤exp(−0.04L) from the subspace of degree <m multiples of A. This subspace has dimension m−a. Projection onto it gives a rank ≤m−a approximation in operator norm, so k≤m−a.

### T73d. Lower bound and matching

For m>a consider the m−a dimensional coefficient space of polynomials p of degree <m−a. Since C has no zeros inside the component, let v be the degree <m representative of p/C modulo B. The component integral with denominator B C and the boundary lower bounds gives

    ‖v‖ ≤ exp(0.003L) ‖p‖.

Then P v has degree ≤N since d=o(N) and m≤N/2. Its norm is ≤exp(0.003L+o(L))‖p‖ and its remainder modulo B is exactly A p. Project P v to S. The resulting w after reduction modulo B differs from A p by ≤exp(−0.016L)‖p‖ by T73a and the division bounds. Since A is monic, division gives ‖A p‖≥exp(−o(L))‖p‖. The map from p into S is therefore injective, and on its image the remainder map has minimum gain ≥exp(−0.004L). Thus k≥m−a. The case m=a requires only the upper bound.

Each retained component is consequently assigned exactly a roots. Every true zero in the clipping region has a Q neighbor as proved above, in a retained component. The clearance of the cuts and diameter bound complete the matching. Neither the rank assertion nor the error exponent uses any assumption on separation inside a component.

## T74. All subpower heights, and fixed resolution at small power heights

We remove both logarithmic losses in the grouped decoder. The only zero count input is the ordinary local O(log(3+|τ|)) from Jensen. Let H≥2 be a height limit, and take any integer N with

    log(3+H)=o(N),    N=o(L).

Use T71's 2N moments with c=1/100 for any |τ|≤H. T73 still works with the following change of groups. Use rectangular cells of side

    R=exp(−0.001L/N)

in the z=s−iτ plane. Select a grid translation from Q alone as described below. Retain only cells meeting the desired band, and count as in T73 with B the product of Q factors in a cell. The output matches true zeros in the retained cells to distance ≤2R with full multiplicities. Include all cells meeting [1/2,1] + i[−1,1]. Thus the recovered region covers the entire unit band on the right including the critical line. Its boundary is the reported grid. One can also choose shared cuts for adjacent lists as below.

The statement holds uniformly, including when H=exp(o(L)) grows faster than any exp(L^b) with fixed b<1. Moreover there exist absolute constants c₁,c₂>0 such that the argument works whenever

    log(3+H) ≤ c₁ N,    N ≤ c₂ L,

for large L, with the same distance bound. For any prescribed small fixed resolution one can therefore cover H=exp(δL) for sufficiently small fixed δ>0. Constants in this last existence assertion are not optimized.

### T74a. A real projection estimate

For a monic polynomial of degree n≥1 with real roots, the subset of the real line where its modulus is below (r/8)^n has length <r. Indeed if its length is at least r, take n+1 quantiles in its closure with successive spacings ≥r/n. Lagrange interpolation of the leading coefficient yields

    1 ≤ (r/8)^n (n/r)^n 2^n/n! ≤ (e/4)^n,

a contradiction. The same bound controls a complex product on vertical lines by using the real parts of the roots, and on horizontal lines by using the imaginary parts. A whole family of parallel lines at spacing R can avoid the bad projections by taking r=R/4 and reducing the exceptional set modulo R. One may choose a shift with strict slack by using a slightly smaller lower bound. This argument handles repeated and clustered roots.

### T74b. True rectangle bounds linear in log height

Write J=log(3+H). Move the Mellin contour as in T71. For the new left and horizontal sides select coordinates by T74a applied to all zeros in a fixed enlargement of the rectangle, with r a small fixed constant less than the width of each choice interval. There are O(J) such zeros. On each side the product of distances is ≥exp(−O(J)), and the same bound holds for any subproduct since each missing factor is bounded by an absolute constant. In the T66b disk argument the local Blaschke product lower bound therefore costs exp(−O(J)), by including all zeros met by the local disks in the enlargement. Thus |G(z+iτ)|≤exp(O(J)) there. The right side has the absolute Euler bound. On all sides also |P|≥exp(−O(J)) for the true product P, and the coefficient norm of P is exp(O(J)).

All powers through 2N in the rectangle now cost exp(O(N)) because z is bounded. The original tails are absorbed as in T71. For the physical truncation bound one must avoid a j! loss. Apply Cauchy on radius j for j≥1 to k(u)=exp(u/2−u²/(4a))/√(4πa). This gives

    |k^(j)(u)| ≤ k(u) (j!/j^j) exp(j/2+j|u|/(2a)+j²/(4a)).

For j≤2N=o(L) this preserves the exponential tail estimate at log Y=20.2L. It continues to do so for N/L sufficiently small. The contour and rounding error matrix still has norm ≤exp(0.34L).

The representatives of g=P G(z+iτ) and its inverse modulo P have coefficient norms exp(O(J)). Use the T70c representative formula on the chosen rectangle. The possible pole of 1/G at z=1−iτ is to be excluded. If close to the rectangle, subtract its residue when enclosed, or avoid the issue by applying the formula first to the analytic function (z+iτ−1)/g and then inverting the linear factor modulo P. The latter inverse has coefficients exp(O(J)) by the divided difference formula of T70e, since the nontrivial zeros are bounded away from 1 by a fixed distance. If |τ|>100 the factor 1/G has no such pole near the rectangle and no correction is required. The apparent singularities at zeros of P are removable by construction. All quotient operations on polynomials of degree O(N) with bounded roots in the divisor cost exp(O(N)), using the fixed larger circle as in T73c. This proves T73a with o(L) losses now bounded by O(N+J), also accounting for the coefficient norm comparisons.

### T74c. Observable grid and lower bounds on its edges

For Q from T73 use T74a separately on the roots of modulus ≤13 in both directions. On the selected grid edges in |z|≤6 the same normalization argument as T73b yields

    |Q(z)| ≥ exp(−0.001L−O(N)).

Farther roots cost at most a factor two each. Only consider cells meeting the target rectangle above, or more generally cells meeting |z|≤4, Re φ≥0.42. Require R sufficiently small that these cells lie in |z|≤5, Re φ≥0.415. A joint grid cut for two adjacent lists can use the union of both projected bad sets, of length ≤R/2 modulo R. The cuts between lists may be placed in the overlap at offsets between 0.4 and 0.6, with the same argument applied to shifted coordinates.

The new issue is control of the unknown P along grid edges. For any point w there in the retained cells take a small box containing w, with its four edges at distances between 0.0001 and 0.0002 from w in the respective coordinates. Choose those edges using the projection estimate on P with a small fixed r. Throughout this box Re φ≥0.41, and on its edges |P|≥exp(−O(N)). By T73a,

    (Q−h_Q)/P

is analytic in the box, and its boundary modulus is exp(O(N+J)) or less by the normalized Q and the exponential smallness of h_Q. The maximum principle gives the same estimate at w. Consequently the lower bound on Q and the smallness of h_Q imply

    |P(w)| ≥ exp(−0.001L−O(N+J)).

This holds on all retained edges. In particular both counts are unambiguous there. Every factor A or C formed by splitting P costs the same lower bound up to exp(O(N)), since the complementary factors are bounded above. For B the monic product in the cell, Q/B has coefficient norm exp(O(N)) by division, so B has the same lower bound. Conversely Q/B itself has this lower bound because B has bounded roots and degree ≤N.

### T74d. Rank and uniform constants

Rouché on the grid cell gives a≤m as before. Repeat T73b–d using the cell boundary. Each use of a reciprocal of A, B, C or Q/B costs exp(0.001L+O(N+J)); the product B C costs at most exp(0.002L+O(N+J)). Thus the bounds exp(−0.046L) for B mod A and exp(0.003L) for the inverse representative of p/C per unit input still hold. The singular gap straddling exp(−0.01L) is unchanged. A cell with no Q roots contains no true roots by the same Rouché comparison and can simply be skipped.

All margins used in these estimates are strict. The count d≤C J for an absolute C and each O(N+J) in the finitely many estimates have absolute constants. Choose c₁ small enough for d<N/3, then c₂ small enough to preserve the displayed exponential margins, the physical tail estimate and the smallness of R. This proves the asserted fixed-resolution version. For example, to achieve error below a given ε choose N/L smaller still so that 2 exp(−0.001L/N)<ε, then take δ strictly less than c₁ times that fixed ratio. No limiting claim at fixed δ with vanishing error is needed.

## T75. Same-endpoint rigidity at the actual extremum

Return to the starting cap-eight question. T17a allows an earlier prefix. The following recovers the same endpoint on *every* extremizing sequence, even when the supremum is unknown, and quantifies the possible discrepancy elsewhere. Work at caps 8 through 15 with d₀=2b−1<1/3. Write

    m_X=log E(M_f;X)/log X,
    v_X=max(d₀,log E(V;X)/log X).

Here V is the rational statistic of T14. Fix the limiting history and a nonempty class of sequences closed under subsequences and restriction to unbounded prefixes. Let D be the common supremum of the two limsup exponents, as in T17a. Thus d₀≤D≤1/3. If D=0 both exponents tend to zero. If D>0 then

    max(m_X,v_X) ≤ d₀+(1−d₀/D) min(m_X,v_X)+o(1).

In particular

    |m_X−v_X| ≤ d₀ (1−min(m_X,v_X)/D)+o(1).

For a version with no unknown constant replace D by 1/3. This gives a gap at most d₀(1−3d₀)+o(1)≤1/12+o(1) at every endpoint. More importantly if D>d₀ and either exponent tends to D then both do so at those very endpoints. One may isolate a class by a new hereditary condition before taking D.

### Proof and localization of the maximizing time

For each of the two energies we have E(A;y)≤y^(D+o(1)) along every unbounded prefix selection in the class. For bounded y the finite alphabet gives a uniform bound. Consequently if the endpoint exponent is a, with the baseline floor as above, then writing u=log y/log X gives uniformly

    log E(A;y)/log X ≤ min(a,Du)+o(1).

Indeed a violating subsequence would give an unbounded selection contradicting the definition of D, or a bounded one contradicting the uniform bound. The inverse baseline floor costs o(1). By T17 the two log envelopes at d₀ divided by log X agree up to o(1). Either one is at least max(m_X,v_X)−d₀−o(1), since y=1 gives zero in log scale. For the smaller exponent a the upper bound is

    max_{0≤u≤1} [min(a,Du)−d₀u] ≤ (1−d₀/D)a+o(1).

This proves the inequality. In fact for h=max(m_X,v_X)>d₀ with a fixed margin, any maximizing prefix of the smaller envelope obeys

    (h−d₀)/(D−d₀) − o(1) ≤ u,
    d₀ u ≤ a−h+d₀+o(1).

The first inequality forces u→1 at the actual extremum. The argument only proves log-scale localization, not y/X→1.

### T75a. Removing the global supremum

For any fixed sequence and either history let its within-prefix upper exponent be the limsup over X and all choices y≤X with y→∞ of log E(A;y)/log y, adjoining d₀. These two upper exponents coincide by T17a applied to the class of all such restrictions and subsequences. Their common value can replace D throughout T75. In particular a fixed discrepancy sequence with any excess can be restricted to a sequence of endpoints with equal limiting excess in both readings, and with both readings bounded by the same power exponent on every unbounded further restriction. To select the endpoints use successively larger y realizing the limsup within 1/j. This covers coefficientwise constant-one limits on the open range 1/2<Θ<2/3 as well.

### T75b. A route that does not by itself prove full endpoint equality

A tempting use of the periodic extension is to isolate a single changed prime by looking at its multiples with clean neighboring sites. Even perfect isolation only adds a local discrepancy step to the periodic background. At cap eight, T1 already deals with any limit attaining three. For a nonconstant limit of maximum two, multiplicativity permits only one enhanced base. If there are no other changed bases and the period is a power of two, the first non-unit digit at 2^j forces all subsequent digits zero after a two, or all subsequent digits two after a zero, by mean one and the geometric tail. Those backgrounds have discrepancy range one. A single isolated unit change can be accommodated at B≥4, the first integer discrepancy allowing a value eight. This explains why a local clean-neighbor argument alone does not exclude the relevant changes. The open issue involves joint occurrences or a quantitative restriction on the prime signal, not the existence of a single such local step.

## T76. Simultaneous resonances at every positive shifted excess

T26 detects the largest possible exponent. The following necessary bounds work below that exponent as well. Keep the hypotheses and notation of T25 and a fixed σ there. Put

    h=1−σ,    a=rh−1>0,    k=1/h<r.

Suppose along a subsequence log E_σ(M_f)/log X→2q>0. Then 0<q≤a/r and there exist a common real t and u=log |t|/log X satisfying

    q/a−o(1) ≤ u ≤ h−q+o(1),
    |R(σ+it)| ≥ X^((u+2q)/(2r−k)−o(1)),
    max_{1≤Y<X} |Σ_{Y<p≤X} c(p)p^(−σ−it)| ≥ X^(2q+(1−a)u−o(1)).

One may take t positive. The two signals are the actual ratio R=F_X/G_W−1 of T25 and a suffix of the changed-prime sum. At q=a/r the height is forced to u=1/r+o(1), the ratio has size ≥X^(h/r−o(1)) and the suffix has size ≥X^(h−o(1)). No assertion of sufficiency at nonmaximal q is implied by these inequalities.

### T76a. Causal frequency selection

T25 gives shifted norm X^(q+o(1)) for V. The bound q≤a/r follows from the subpower energy at τ+ε by Run 107 T49 and conversion of weights. Fix a small δ>0 and a sufficiently large integer m depending on δ. Write

    D(z)=((1−exp(−z))/z)^m,    A(z)=1−(1−D(z))^m.

A(s/U) is a fixed signed combination of probability averages of causal delays bounded by m²/U. Its total mass at s=0 is one. It is O_m((1+|s|/U)^(−m)) in the right half-plane and differs from one by O_m((|s|/U)^m) near zero. Use dyadic U from 1 through the first dyadic above X^(h−q+δ). The last average differs from V by O_m(1+x/U) pointwise through X by counting crossed integers and varying the weights. Its error norm is O_m(1+X^h/U). Thus one telescoping difference

    K_U(s)=A(s/U)−A(2s/U)

or the initial A(s) gives a filtered V_U with shifted norm X^(q+o(1)). The upper bound follows from bounded total variation of the causal averaging measure and the lower from the logarithmic number of terms. Filtering here always means translating the original zero-extended signal in log time.

Through X, V_U agrees up to bounded shifted norm with inversion of

    (−1)^(r+1) K_U(s) R(s)^r (s−1)/(r s(s+1)).

Indeed in the prime logarithm of T25 all lower positive powers divided by s are square integrable by (25.1), and the absolute coefficient errors act on the bounded-norm step response. Take m sufficiently large for direct contour shifting. By (25.1) the L² norm of R^r/(1+|t|) on |t|∼W is ≪W^(a+η), for any fixed η>0. Summing with the decay of K_U gives X^(q+o(1))≪1+U^(a+η). The initial term is therefore impossible. Writing u₀=log U/log X gives q/a−O(δ)≤u₀≤h−q+O(δ), taking η small.

### T76b. The simultaneous large values

Pair with V_U restricted to [1,X], zero beyond, and put

    B(t)=∫₁^X V_U(x)x^(−σ−it)dx/x.

Then ∫|B|²dt≪X^(2q+o(1)), and by the pairing and bounded error,

    ∫ |K_U R^r B| dt/(1+|t|) ≥ X^(2q−o(1)).

Outside U X^(−δ)≤|t|≤U X^δ, Cauchy on dyadic blocks and the L² bound above give a power saving by taking m sufficiently large, since K_U costs O_m(min(|s|/U,U/|s|)^m) on the line. This choice can be made before selecting U since U≤2X. Include bounded heights in the initial block.

On each remaining block |t|∼W write w=log W/log X. Wherever |R|≤X^((w+2q)/(2r−k)−δ), the squared norm of R^r/(1+|t|) there is at most

    O(W^(−1+η) X^(w+2q−δ(2r−k)))

by (25.1) at k, since kh=1 and k>2. Cauchy makes this contribution negligible. Wherever |B|≤X^(2q−a w−δ), the pairing integral there costs at most

    O(X^(2q−a w−δ) W^(a+η))

by (25.1) at r. Choose η small relative to δ and sum the logarithmically many blocks. Outside both discarded sets there is a common t with the required R and B bounds, up to the δ losses.

### T76c. Removing the endpoint terms

A sharp transform through X would carry terms of possible size X^(τ−σ) in the numerator. For a small excess this could exceed the prime signal being sought. The matched causal filter improves that cost to U^(a+η).

Indeed write dν(v) for the signed delay measure of K_U, Z=X exp(−v), P_Z the weighted prime sum through Z. Direct integration of each delayed signal gives

    B(t) = (s−1)/(s(s+1)) ∫ exp(−sv)P_Z(s) dν(v)
         + X^(−s) ∫ [D_c(Z)/s−2 F(Z)/(Z(s+1))] dν(v),

with F(Z)=Σ_{p≤Z} p c(p). Both D_c and F(x)/x come from the same prime polynomial using multipliers 1/s and 1/(s+1). After filtering, at x=X the absolute values of both divided by X^σ are ≪U^(a+η). In detail use the T25 prime logarithm through X, estimating its absolute coefficient errors directly by their norms on σ and every positive power R^j, 1≤j≤r, by absolute inversion. On heights W the integral of |R|^j/(1+|t|) is ≪W^(a+η) by (25.1) at r and Hölder. The K_U decay sums these bounds to the stated estimate. Causality ensures no unknown coefficients above X are used.

Now |tB(t)|≥X^(2q+(1−a)w−δ−o(1)), whereas the endpoint cost after multiplication by |t| is ≤X^(a w+O(δ)+O(η)). The gap is positive since 2q>0 and a≤1/2 for the allowed r,σ. Thus some prefix P_Z has the required size by bounded total variation of ν. A prefix is the difference of two suffixes allowing the full sum, so the assertion follows by sending δ to zero slowly. The same proof gives Z=X exp(−O_m(1/U)) for the prefix before subtraction. Conjugation permits positive t.

## T77. Full prime resonance at the same height scale

For the same u as in T76 there is a possibly different positive t′=X^(u+o(1)) with

    |P_X(σ+it′)| ≥ X^(2q+(1−a)u−o(1)).

In fact t′ can be chosen with both |t′| and |t| within X^o(1) factors of the filter scale U. The suffix version of T76 remains useful because it has exactly the same t as the ratio.

To prove this, extend only the prime input by zero beyond X. The output of its rational filter followed by the causal K_U agrees with V_U through X. Its full transform on σ is

    K_U(s′) (s′−1) P_X(s′) / [s′(s′+1)].

The transform B(t) of the restricted output is the convolution with the Fourier transform of the interval [0,L], divided by 2π. In absolute value the latter kernel is bounded by min(L,2/|t−t′|). By |P_X|≪X^h and the high and low decay of K_U, frequencies outside U X^(−2δ) through U X^(2δ) in absolute value cost O(X^(−3)) if m is chosen sufficiently large at the beginning. Indeed sum dyadic blocks with the bound L and integrate dt′/(1+|t′|). Inside this band the rational multiplier costs O(X^(2δ)/U), and the truncated interval kernel has L¹ cost O(log X) since the band has polynomial length. Apply the lower bound for B(t) in T76 and diagonalize δ. Conjugation permits either sign of the height.

### T77a. A shorter low-height range from the start of the ratio

Write w=1/(r+1). In T76–77 one may require additionally

    q ≤ r min(h u,u−σw) − u + o(1),

or equivalently

    u ≥ max(q/a,(q+rσw)/(r−1)) − o(1).

In particular at r=3 as σ decreases to 1/2, even a very small positive excess requires heights of exponent at least 3/16 up to the limiting losses. This uses actual agreement with the copied count through W, an input absent from a generic bound for a ratio of analytic functions.

Here are details to track the pole correction. Write G_W=ζJ and g for its coefficients, Δ=1−J(1). By the absolute coefficient norm bounds of Run 107 T49b, Σ_{n≤y}g(n)=J(1)y+O_η(X^η y^η) for every η>0, via floor convolution with J. Since f=g through W, |Δ|≤X^o(1)/W. The summatory function D(y) of F_X−G_W−Δζ is O_η(X^η y^η) on the full positive axis, and equals −Δ floor y through W. In particular

    R(s)=Δ/J(s) + s/G_W(s) ∫₁^∞ D(y)y^(−s)dy/y.

For fixed σ>b, the integral as a function of t has both sup and L² norms ≤X^o(1) W^(−σ), by absolute integration and Plancherel. The first term is O(X^o(1)/W). On dyadic heights T≥1 this gives

    ‖R‖_∞ + ‖R‖₂ ≤ X^o(1) T W^(−σ)

over any fixed polynomial height range, using the subpower reciprocal bound there. Consequently ‖R^r/s‖₂ on such a block is ≤X^o(1) T^(r−1) W^(−rσ). The frequency localization in T76b ensures some retained block has this norm ≥X^(q−o(1)) by Cauchy with B. Since all retained blocks share the height exponent up to O(δ), send δ to zero. This proves the second lower bound. The same argument works with any later agreement scale W=X^w provided the stated absolute norm and reciprocal bounds on J hold and the order-r representation still applies.

### T77b. Sharper simultaneous amplitude at low heights

For u<w put p=u−σw. The estimate just proved also yields on the selected heights

    |R(σ+it)| ≥ X^((u+q−p)/(r−1)−o(1)),
    |P_X(σ+it′)| ≥ X^(2q+2u−rp−o(1)).

The second inequality holds for the suffix at t as well. On a retained block the L² and supremum costs of R are both ≤X^(p+O(δ)+o(1)). For the small-R exclusion of T76b use the second moment, bounding |R|^(2r−2) by the proposed threshold with an arbitrarily small power saving. For the small-B exclusion use ∫|R|^r≤X^(rp+O(δ)+o(1)). Make the additional threshold losses larger than the O(δ) errors and let them descend with δ. The two exclusions can be imposed together with the earlier ones. Since p≤h u the new exponent for B is at least the previous one, so both T76c and T77 transfer as stated.

In particular the absolute prime bound gives the necessary inequality 2q+2u−rp≤h whenever u<w. These constraints restrict the shape of a possible excess; they do not yet rule one out.

## T78. The extremal height interval from the raw discrepancy

Let D denote the extremal ordinary exponent as in T75, with an extremizing sequence and D>d₀. For higher caps r≥3 one may use the following more general hypothesis directly. Set A=(1+D)/2, require max(b,τ₋)<A≤τ, and suppose the inverse has endpoint exponent D and the uniform earlier bound

    E(M_f;y) ≤ X^o(1) y^D       (1≤y≤X).

The bound means that its log excess above D log y is o(log X) uniformly. T75 supplies it for the extremal sequences at caps 8 through 15.

For every fixed max(b,τ₋)<σ<A the T76 and T77 conclusions hold with

    q=A−σ,       A/(r−1)−o(1) ≤ u ≤ 1−A+o(1).

Additionally there is a raw discrepancy resonance at a possibly different frequency t″=X^(u+o(1)) on the same height scale. With Δ, D(y) of T77a (here D without argument is the exponent), for some ε tending to zero sufficiently slowly,

    |∫₁^∞ D(y)y^(−ε−it″)dy/y| ≥ X^(A/(r−1)−u−o(1)).

For example at cap eight, for any possible extremal excess, the heights are at least X^((1+D)/4−o(1)), strictly above the quarter power.

### Late concentration

The endpoint lower bound after shifting weights to σ costs exactly 2σ−1, giving shifted exponent ≥2(A−σ). The earlier bound gives the reverse inequality by summing geometric blocks. It also gives subpower E_A(M_f) by partial summation. When A<τ use T25 at A to get subpower E_A(V). At A=τ use the direct T26 estimate |D_c(y)|≤y^τ X^o(1) and partial summation. Thus for the band selected by T76,

    ‖V_U‖_(A;X)≤X^o(1),      ‖V_U‖_(σ;X)=X^(q+o(1)).

Here the notation is the square root of the weighted integral, and the filters have bounded total variation for fixed parameters.

### Removing the count multiplier

Use s on a right half-plane and put

    C(s)=F_X(s)−G_W(s)−Δζ(s),     B(s)=(s−1)G_W(s)/(s+1).

In this section C(s) denotes the analytic discrepancy series, as distinct from the integer cap. Replace R by C/G_W in the filtered r-th power. Their difference before taking powers is Δ/J, a bounded multiplier on σ and A. The difference of powers divided by s therefore has bounded or subpower squared integral there by the estimates of T25 at lower orders. At A=τ the lower orders remain strictly subcritical. Denote by Z_U the signal with transform

    K_U(s) [(s−1)/(s+1)]^(r+1) C(s)^r/s.

It is obtained by multiplying the filtered leading term, up to its fixed nonzero scalar, by B(s)^r. On each of the two lines the prefix norms consequently obey

    ‖Z_U‖_(A;X)≤X^o(1),      ‖Z_U‖_(σ;X)=X^(q+o(1)).

To justify the two directions, use T11's causal transfer with B and 1/B, which have subpower growth there by the J bounds. Insert two extra uniform delays of width X^(−K) for a large fixed K. The delayed transfer has subpower operator norm on each prefix by T11. Removing the delays costs o(1) in norm because the filtered transforms on both sides have integrable first frequency moments bounded by a fixed power of X. Indeed C(s)=s∫D(y)y^(−s)dy/y is polynomially bounded there by T77a, R is polynomially bounded, U≤2X and the filter order may be taken above 4r+10. The derivative bound from absolute inversion in the weighted log coordinate gives the claimed removal cost. The analytic continuations agree with causal inversion by shifting from an absolute line, with the pole at one removed.

For fixed λ>0 the part through X^(1−λ) has σ-norm at most X^((1−λ)q+o(1)). Thus the late interval supplies the full lower norm. On changing weight to fixed 0<ε<σ this forces

    ‖Z_U‖_(ε;X) ≥ X^(q+(1−λ)(σ−ε)−o(1)).

### Direct upper bound near zero

On Re s=ε, C(s)/s is the transform of the discrepancy D(y), with supremum and L² norm X^o(1) by T77a. This shift crosses no poles of the displayed Z_U transform. Consequently on any height block T the L² norm before the filter is at most X^o(1) T^(r−1). Sum with K_U to get the same bound with U in place of T. Let λ,ε and the band losses tend to zero, giving u≥A/(r−1).

More precisely, as in T76, only blocks within factors X^δ of U are needed by choosing m large first. On such a block bound one factor C(s)/s by its L² norm and the other r−1 by their common supremum there. This forces the additional discrepancy resonance stated above. All limiting choices are by diagonalization from fixed positive margins. The upper endpoint is h−q=1−A. The collapse of the interval at A=τ agrees with T26.

## T79. A causal concentration inequality

This step strengthens the intermediate resonance to an unweighted peak with a height-independent exponent. A sharp truncation in time need not preserve small Fourier moments of order less than one. The following analytic filter permits the truncation without that assumption.

Let F be a transform on Re s=ε with finite integral I_p=∫|F(ε+it)|^p dt, 0<p<2. Given T>0 set

    d(t)=log⁺(|F(ε+it)|/T),
    B(s)=exp(−(1/π)∫ d(t)/(s−ε−it) dt),    Re s>ε.

Then B is analytic of modulus ≤1 there, and

    ∫ |B F|² on the boundary ≤ T^(2−p) I_p,
    sup_{c>ε} ∫ |1−B(c+it)|² dt ≤ (2/p) T^(−p) I_p.

Indeed d≥0 has integral ≤T^(−p)I_p/p. The real part of the integral in the negative exponential is the Poisson extension of d, with boundary value d almost everywhere. Thus the boundary modulus of B is min(1,T/|F|), proving the first inequality. For the second, |1−B|²≤2 Re(1−B). The bounded harmonic function Re(1−B) is the Poisson extension from any interior line. Evaluate at a real point far to its right, multiply by π times the horizontal distance to that line, and use monotone convergence of the resulting kernel x²/(x²+t²). The limit is ∫d, since x times the exponent integral at the distant point tends to ∫d/π by dominated convergence, and the exponential remainder is O(x^(−2)). This proves both estimates.

Each of B and 1−B acts causally on any weighted L² line to the right. For example 1−B belongs to the half-plane Hardy space H² by the second inequality. The Fourier–Laplace support theorem gives a kernel supported on nonnegative times, consistent across all interior lines. Alternatively first multiply by two small uniform-delay transforms as in T11, shift right to see causality, and pass to the L² limit. The operator norms are at most one and two respectively. Thus these multipliers can be applied to a prefix without knowing the future of the input. The filter itself may depend on the full analytic discrepancy extension used in the proof.

## T80. Full unweighted prime peak at every extremal exponent

Under T78's hypotheses let λ=rA/(r−1). At a height |t|=X^(u+o(1)) on the T78 scale,

    |Σ_{p≤X} c(p) p^(−it)| ≥ X^(λ−o(1)).

One can simultaneously retain the conclusions of T76–78 at the same height exponent, without asserting identical maximizing frequencies. For cap eight this gives λ=3(1+D)/4. Even an arbitrarily small positive extremal excess over the critical baseline would require a prime peak above exponent 3/4. At the top D=1/3 this agrees with T26.

### T80a. Concentrate the filtered history

Take the selected scale U=X^(u+o(1)) of T78, keeping the fixed band tolerances until the end. Use T79 with F the transform of Z_U from T78 on the ε line and p=2/r. By the L² bound on C(s)/s there,

    I_p ≤ X^o(1) U^(2−2/r).

Indeed the r-th power raised to 2/r is exactly a square, the remaining height factor after division by s is |s|^(2−2/r), and the filter gives a bounded multiple of U^(2−2/r) after including that factor. Choose a fixed small ξ>0 and take T=X^(λ−ξ)/U. Then

    ‖BF‖₂ on ε ≤ X^(A−(1−1/r)ξ+o(1)),
    ‖1−B‖₂ on σ ≤ X^(u−A/(r−1)+ξ/r+o(1)).

The symbol B here is the new filter of T79. It commutes with all the causal transfers of T78. On the A line the prefix norm of the filtered output B Z_U is subpower by contractivity. Interpolate the two estimates on the prefix by Hölder with weights x^(−2ε), x^(−2A). On σ the exponent is at most

    (A−σ)(A−(1−1/r)ξ)/(A−ε) + o(1).

Choose ε sufficiently small relative to ξ. This is strictly below A−σ=q. Consequently B V_U also has prefix norm strictly smaller in exponent than q. For this transfer use T78 in the reverse direction, now with all transforms multiplied by B. The error terms remain bounded in prefix norm by contraction. The delay removal argument still applies since |B|≤1 on the working line. Thus (1−B)V_U has prefix norm ≥X^(q−o(1)).

### T80b. Localizing the prime inputs near X

The full weighted polynomial P_X on σ would already give a peak of exponent λ−σ by the last norm and T79. For the unweighted version we first remove the early primes without an uncontrolled endpoint jump.

Fix small κ>0 and average over endpoints Y with log Y uniform in [v₀,v₀+1], v₀=(1−κ)L. Let V_early be the rational response to the primes through Y averaged this way. Its difference from the actual V up to each such endpoint is zero before averaging. More precisely V_early=V through exp(v₀), and for larger x its magnitude is ≪exp((v₀+1)(τ+o(1))) by T26 and partial summation. The following estimate is for the filtered output:

    ‖K_U V_early‖_(σ;X)
        ≪ X^((1−κ)q+o(1)) + X^((1−κ)(τ−σ)−u+o(1)).

To see this, in log time write the early signal as ψ(v)V(exp v)+J(v), where ψ is one through v₀, decreases linearly to zero at v₀+1 and remains zero. The remainder is zero before v₀ and otherwise

    J(v)=∫_{v₀}^{min(v,v₀+1)} [2 exp(−v) F(exp z)−D_c(exp z)] dz,

where F(y)=Σ_{p≤y}p c(p) as in T76. The first term costs the first norm bound by subpower E_A(V) and bounded filter variation. The remainder is continuous, absolutely continuous on compact intervals, with derivative O(X^((1−κ)τ+o(1))) by T26 and partial summation. The signed difference filter has mass zero and support of length O_m(1/U), so the filtered remainder costs the second bound after weighting. Since u≥A/(r−1)−o(1) and A>τ₋, we have u>τ−A with fixed slack. Indeed at A=τ₋ the difference A/(r−1)−(τ−A) is already positive for r≥3. Both terms are therefore negligible compared with X^q. Applying 1−B preserves this saving.

### T80c. Recovering the full polynomial

Let P_late(s)=Σ_{p≤X} (1−ψ(log p))c(p)p^(−s). Extend its input by zero after X. Its rational response after the two filters has full transform

    (1−B(s)) K_U(s) (s−1) P_late(s)/[s(s+1)].

The full L² norm on σ is at least X^(q−o(1)) by the prefix estimate. Outside U X^(−2δ)≤|t|≤U X^(2δ) the filter decay and the trivial absolute prime bound make this negligible by choosing m large as in T77. On the band use the H² estimate of T80a on 1−B and the rational cost O(X^(2δ)/U). Consequently

    max_band |P_late(σ+it)| ≥ X^(λ−σ−ξ/r−O(δ)−o(1)).

To remove the weight on the *full* polynomial, multiply the prime coefficients in log position v by (1−ψ(v))exp(σ(L−v)), tapering smoothly after L+1 and leaving them unchanged up to L. This multiplier has Fourier L¹ norm O_σ(X^(κσ)) by its integral and the variation of its first derivative. For rapid tail decay use a smooth probability density on [v₀,v₀+1] in T80b instead of the uniform one. The same proof applies with that density in the remainder integral and ψ its survival function. All fixed derivatives of the resulting multiplier have L¹ norm O_{σ,j}(X^(κσ)). Hence the part of its Fourier integral outside |v′|≤X^δ is negligible even against the trivial unweighted bound X, by taking sufficiently many integrations by parts. Inside, convolution expresses X^σ P_late(σ+it) using the full unweighted prime polynomial at frequencies t+v′. Since u is bounded away from zero these frequencies have the same log scale as δ decreases. The loss is at most X^(κσ+o(1)). Let κ,ξ,δ and the other tolerances descend by diagonalization. This proves T80.

## T81. Near-coincidence with the raw discrepancy, and either sign

The peak of T80 can be chosen within

    X^(2u−2A/(r−1)+o(1))

of a raw discrepancy peak t″ from T78. This is smaller by a power than the height X^u, since u≤1−A and A>(r−1)/(r+1) under T78. The assertion also holds if one requires either sign of the real or imaginary part of the full unweighted prime sum, with a possibly different t for each sign and still positive frequencies. In fact all four signed peaks may use the same t″.

Use the filter B of T79–80 and put K=U² X^(−2A/(r−1)+2ξ/r). Then ∫d≪K by the proof of T80. Replace the multiplier 1−B by (1−B)^j with a fixed sufficiently large integer j. This does not change the prefix lower exponent. In the binomial expansion every term with at least one B costs a power less by T80a and contractivity of subsequent factors. The H² upper bound costs at most a factor 2^(j−1). The early cutoff proof is unchanged.

Let S be the set of real y with |F(ε+iy)|≥T, where F and T are those of T80a. At distance at least K X^δ from S, the Cauchy integral defining B on σ has modulus O(X^(−δ)) before exponentiation, since d is supported on S. Consequently (1−B)^j there costs O_j(X^(−jδ)). Taking j large in terms of δ makes this part negligible in T80c, even by the trivial absolute prime bound and the integrable squared rational factor. Thus the late weighted peak can be required to lie within K X^δ of some y in S. This y has the same height exponent by the strict power gap above. The formula for F gives

    |C(ε+iy)/(ε+iy)| ≥ X^(A/(r−1)−u−O(δ+ξ)−o(1))

since |K_U| is bounded and |F|≥X^(λ−ξ)/U. Taking y=t″ proves the distance claim for the late weighted peak. The removal of the weight in T80c shifts frequencies by at most X^δ, absorbed into the distance bound. If necessary conjugate first to use positive frequencies.

### Signed recovery at the same location

The smooth weighted multiplier of T80c is supported on positive log positions away from zero, equals exp(σ(L−v)) on [v₀+1,L], and has all fixed derivative L¹ norms O(X^(κσ)). Apply it directly to the real or imaginary part of the full unweighted polynomial. The reflected frequencies are disjoint, so its output is the same weighted late polynomial up to the factor 1/2 or 1/(2i). Thus for each real coordinate its absolute maximum in distance X^δ of the chosen weighted peak is at least X^(λ−O(δ+ξ+κ)−o(1)).

For the sign assertion, let f be that real coordinate and t₀ the weighted peak location. Choose a nonnegative Schwartz function b of integral one, positive in a neighborhood of zero, with Fourier support in (−log 2,log 2), for example by squaring the modulus of a suitably bandlimited function and normalizing. Then b*f=0. On every interval of some fixed length centered at z,

    ∫ |f| ≤ C (b*|f|)(z) = 2C (b*f_±)(z)

for either sign. Cover |t−t₀|≤X^δ by O(X^δ) such intervals. In each, the integral is bounded by a constant times the maximum of f_± within 3X^δ of t₀ plus negligible tails by rapid decay and the trivial O(X) bound. The signed-coordinate convolution producing the weighted peak has kernel bounded by O(X^(κσ)) and negligible tail beyond X^δ. This forces each chosen signed maximum to have exponent ≥λ−O(δ+ξ+κ)−o(1). Pass down the margins simultaneously. This use of the spectral gap at zero removes the need to select a phase after observing the peak.

For caps 8 through 15 with D>d₀ the interval, peak and distance formulas read

    (1+D)/4 ≤ u ≤ (1−D)/2,
    prime peak exponent at least 3(1+D)/4,
    discrepancy peak exponent at least (1+D)/4−u,
    distance exponent at most 2u−(1+D)/2.

At the maximal D=1/3 the distance becomes subpower. This conclusion uses extremality only for localization of the weighted norm in T78.

## T82. Simultaneous lower-band resonances from the actual factors

Keep T78's assumptions, w=1/(r+1), λ=rA/(r−1). The raw discrepancy in T81 can be replaced by a product of r ordinary unweighted sums of the coefficient differences f−g, all at one positive frequency y=X^(u+o(1)) within X^(2u−2A/(r−1)+o(1)) of the signed full prime peaks. Here g is the copied multiplicative count with series G_W. Specifically there are intervals I_i⊂(W,W²] of log length at most one, with all n in I_i of size X^(a_i+o(1)), satisfying

    w≤a_i≤2w,       Σ a_i ≤ 1+o(1),
    ∏_{i=1}^r |Σ_{n∈I_i} (f(n)−g(n)) n^(−iy)| ≥ X^(λ−o(1)).

The intervals need not be distinct. Thus with δ_i≥0 denoting the loss of log amplitude relative to a_i, we have

    Σ δ_i ≤ 1−λ+o(1).

More precisely one can use the actual nonnegative part of the log loss; the individual amplitude is ≤X^(a_i+o(1)) by absolute summation.

### Start and end of the factors

Replace C(s) of T78 by F_X−G_W throughout the definition of Z_U, retaining the pole-removing polynomial quotient there. The difference on σ and A after dividing the powers by G_W^r is again a sum of lower powers of R and bounded Δ/J terms, so both prefix bounds and the causal transfer survive. Equivalently put

    Q(s)=(s−1)(F_X(s)−G_W(s))/[s(s+1)].

Its time function, in the x coordinate, is

    d(x)=D₁(x)−(2/x)∫₁^x D₁(v)dv,      D₁(x)=Σ_{n≤x}(f(n)−g(n)).

It vanishes through W by exact agreement. Since D₁(x)=Δ x+O_η(X^η x^η), d(x)=O_η(X^η x^η) by direct cancellation. The modified filtered transform is

    K_U(s) s^(r−1) (s−1)/(s+1) Q(s)^r.

The operator outside Q^r is causal, including differentiation. Through X only the part of d on (W,W²] can matter, because W² W^(r−1)=X. Partition this part in log intervals I of length ≤1, writing Q_I for each transform. Keep only ordered tuples whose lower endpoints have product ≤X. The omitted convolutions vanish on the prefix, including after causal filtering. Boundary values on a null set do not affect the norm. There are only O_r((1+L)^r) retained tuples. This gives the upper bound on Σ a_i. No lower equality for that sum is assumed.

### Repeating the outer argument

Use for F in T79 the sum of these filtered tuple transforms. Their time function agrees with the modified Z_U throughout the prefix. On ε every Q_I has both supremum and L² norm X^o(1), by d's bound and Plancherel. For p=2/r use Hölder on the r factors, then subadditivity of the p-th power over tuples. This gives exactly the T80a estimate X^o(1) U^(2−2/r). The entire causal argument uses only the ε full bound and prefix bounds elsewhere. In transferring back to V_U on σ, one may always use the original full analytic representation after restriction by causality. Consequently T80–81 give a common y with |F(ε+iy)|≥X^(λ−ξ)/U and all the signed prime peaks as stated. Some tuple then satisfies

    ∏ |(ε+iy) Q_(I_i)(ε+iy)| ≥ X^(λ−o(1))

after diagonalization.

### Returning to the literal differences

Write x=exp v. The distributional log derivative of d is the sum of the jumps f(n)−g(n) at log n and the smooth-between-jumps density −D₁(x)−d(x). This follows by differentiating the integral formula. The density equals −Δ exp v+O(X^o(1)) through W². Integrate by parts on a selected interval. Endpoint terms are X^o(1), and the transform of the density costs at most

    X^o(1) (1+W/|y|)

because |Δ|≤X^o(1)/W. Here u≥A/(r−1)≥w, using A>(r−1)/(r+1), so the total cost is subpower. Each factor in the product has trivial upper exponent a_i. The product lower bound forces every factor to have positive exponent, since a_i≥w and 1−λ<w under the strict hypothesis A>τ₋ for r≥3 (at r=3 the boundary values agree). Thus the subpower error is negligible. Remove the positive weight n^(−ε) by partial summation, choosing a subinterval if needed. This proves T82.

## T83. How many of these are genuine prime resonances?

For every index with δ_i<w/2 by a fixed margin there is an interval of primes J_i⊂(W,W²], at scale X^(b_i+o(1)), w≤b_i≤a_i, such that at the *same y*

    |Σ_{p∈J_i} c(p) p^(−iy)| ≥ X^(b_i−δ_i−o(1)).

Consequently at least r−1 indices qualify, and all r qualify when 1−λ<w/2. In particular all r qualify at r≥5. At cap eight at least two qualify, and all three do when D>1/6. Repeated indices can name the same interval and must not be counted as independent observations.

Indeed through W² the ratio F_X/G_W−1 has only prime and higher prime power coefficients above W. The latter have total absolute mass weighted by 1/n at most X^(−w/2+o(1)): retain the uniform absolute bound at 1/2+η of T7 and divide by W^(1/2−η), then let η decrease. Their contribution to a box through convolution with g is at most X^(a_i−w/2+o(1)) by the absolute summatory bound on g. The remaining part of the raw sum is

    Σ_{m≤X^(a_i−w+o(1))} g(m)m^(−iy)
          Σ_{p>W, mp∈I_i} c(p)p^(−iy).

Split m into dyadic blocks. On a block at scale X^v the sum of g(m) is at most X^(v+o(1)). Thus some inner sum has the required bound with b_i=a_i−v, keeping the same height. Since Σδ_i≤1−λ+o(1)<w with fixed slack, at most one index can approach w/2 or exceed it. For r≥5, 1−λ<1/(r−1)²≤1/(2(r+1)); for r=3 solve 3(1+D)/4>7/8. These estimates explain the one possible higher-power exception rather than silently replacing every local factor by a prime.

## T84. Removing the higher-power exception with an early enhancement

Suppose in T78 that some m=X^o(1) has f(m)≥2. This includes any nonconstant limiting history by T15. Then, with y on the T81 scale and at the same distance from *all four* full signed peaks, there are endpoints

    W=(X/m)^(1/r),     W<Z′≤Z=X/W^(r−1)

such that

    |Σ_{W<p≤Z′} c(p)p^(−iy)| ≥ X^(A/(r−1)−o(1)).

In particular the r-fold product bound of T82 holds using the same prime packet r times, at the precise scale X^(1/r+o(1)). For caps eight through fifteen the lower peak has exponent (1+D)/4, the full peak has exponent at least 3(1+D)/4, and both use the frequency bounds of T81. The lower packet is a sharp prefix inside the indicated band. It need not extend to Z.

### Enlarged agreement scale

Discard factors of m of local value one, retaining boundedly many bases. If discarding changes m, use that reduced m throughout. At most r−1 other bases admit enhancements through W, since multiplying r such witnesses together with m exceeds the cap. The T15 agreement argument, namely T1 with h=r and limiting cutoff exponent 1/r, applies. Thus g may be copied through W with all the same absolute and reciprocal bounds on the working lines. It agrees through W and the changed powers there have subpower count. One may use this g from the start in T76–82. In particular C/G_W and the prime logarithm estimates hold with degree r because W^(r+1)>X, and (25.1) remains valid by the J estimates. The lower bound u≥A/(r−1) is independent of the choice of W. Here Z/W=m=X^o(1), and Z<W² eventually.

### Subtract the higher powers before forming the outer filter

Write v(q) for the higher prime power coefficients of F_X/G_W−1 on W<q≤Z. As in T10 the coefficients of F_X−G_W on this band are the sum of the prime contribution and the contribution with Dirichlet polynomial

    H(s)=Σ_{W<q≤Z} v(q) q^(−s) Σ_{n≤Z/q} g(n)n^(−s).

Take Q(s) of T82 and write Q₀ for the transform restricted in log time to (log W,log Z]. Use as the transform in T79

    K_U(s) s^(r−1) (s−1)/(s+1) [Q₀(s)−(s−1)H(s)/(s(s+1))]^r.

On the prefix one can replace Q₀ by Q in this expression by support. On σ and A, H has subpower absolute coefficient norm by T7 and n≤m. Thus every new term with H costs subpower norm, since it contains at most r−1 factors of R, and the pole-corrected G_W has subpower growth. This follows from (25.1) with the strict lower-order margin as in T78. All causal prefix comparisons at the working lines are preserved, including after a contractive filter.

The new point is control on ε. On heights T′=X^(u+O(δ)),

    ∫_{|t|∼T′} |H(ε+it)/(ε+it)|² dt
       ≤ X^o(1) X^(1/(2r)) (T′+X^(1/(2r))) / T′².

For each n and fixed exponent j≥2 of q=p^j the log frequencies are separated by ≫Z^(−1/j), and their number is ≤Z^(1/j). The coefficients are X^o(1) by the local Taylor expansion at bases exceeding a fixed power of X. Indeed at copied bases the ratio is one through the copied depths, and changes beyond W on a retained base may be avoided by copying that base through X, as done in T1. All remaining nonzero v(q) are at bases exceeding X^δ₀ for a fixed small δ₀, so the degrees are bounded. Integrating pair products and summing the harmonic separation costs at most an extra logarithm. Sum over n≤m and exponents by Minkowski. The bound saves a power for sufficiently small δ since u≥A/(r−1)>1/(2r). The latter inequality follows already from A>τ₋. Off this band use a crude polynomial bound on H and take the filter order large relative to the band tolerance. Thus the estimate I_p≤X^o(1)U^(2−2/r) holds as in T80a, using the decay of K_U also for the polynomial growth outside. All arguments are first made with fixed positive margins.

### The forced value

T81 now gives a y such that, at s=ε+iy,

    |s Q₀(s) − (s−1)H(s)/(s+1)| ≥ X^(A/(r−1)−o(1)).

Integrating by parts as in T82 replaces s Q₀ by the full coefficient difference on (W,Z] to subpower error. The extra 2H/(s+1) costs o(1) by the absolute estimate |H|≤X^(1/(2r)+o(1)) and the height lower bound. The remaining sum is exactly

    Σ_{n≤m} g(n)n^(−s) Σ_{W<p≤Z/n} c(p)p^(−s).

Since m is subpower one inner prefix has the asserted size. Remove the positive real weight using partial summation from the left, preserving a prefix starting at W. This finishes the proof. The mean-square removal used the short multiplier range n≤m. With a general polynomially growing m the same argument need not preserve the outer integral bound.

## T85. One fixed lower prime band, with no higher powers or unknown packet endpoints

For T78 define, for any fixed Θ<θ<λ, also requiring θ<1,

    P_low(t;θ)=Σ_{W<p≤W²} c(p)p^(−θ−it),     W=X^(1/(r+1)).

There are positive frequencies |t|=X^(u+o(1)) at which either prescribed sign of either real coordinate has size at least

    X^((λ−θ)/r−o(1)).

These peaks may be required within X^(max(2u−2A/(r−1),1−λ)+o(1)) of the T81 full unweighted peaks. This is smaller by a fixed power than the height, since 1−λ<A/(r−1) under T78. No prime interval in this lower statistic is selected using the data. The bound extends to θ=Θ by taking limits with a smooth change of weight as explained below.

### Proof

In T82 let l_i be the log amplitude divided by log X in the i-th interval. Since Σ a_i≤1+o(1), some i has

    l_i−θ a_i ≥ (λ−θ)/r−o(1).

Write a=a_i, l=l_i. For any fixed small η>0 smooth the indicator of log I_i from the inside over width X^(−δ_i−η) at each endpoint. The discarded absolute sum is O(X^(a−δ_i−η+o(1))+X^o(1)) by the coefficient bounds; g has bounded or subpower coefficients through the range by the copied local construction. The interval is long enough for this taper since l>0 and the original amplitude is X^l. Call the smoothed log multiplier χ. It is supported inside (log W,2 log W), where F_X−G_W agrees coefficientwise with

    G_W(s) [P(s)+V₂(s)].

Here P is exactly the prime polynomial of the statement and V₂ the higher prime power part of T10 on the indicated range. On Re s=θ its absolute norm is bounded. To justify even θ below b, recall that the small retained bases are copied through X, and every remaining base is above a fixed positive power of X. The local ratio coefficients through W² at these bases have bounded degrees and bounded size. Thus the sum over powers of degree at least two is bounded at any θ>1/2. This uses no reciprocal estimate at θ for the fixed small local factors.

Use Mellin inversion with the Fourier transform of χ(v)exp(θv). Its L¹ norm is X^(θa+o(1)) by one integration by parts through reciprocal taper width and two thereafter. The part above X^(δ_i+2η) in absolute frequency is negligible to arbitrary fixed power by further integrations. Shift from an absolute line to θ in the integral for the smoothed sum with oscillation n^(−iy). The crossed pole of G_W at one contributes negligibly because its frequency displacement is y, of exponent u≥A/(r−1)>1−λ≥δ_i−o(1). The required derivatives at real part one have the same taper bounds with a in place of θa, and the polynomial factors at the pole grow at most polynomially. On the shifted line G_W has subpower growth in the retained frequency range by T11 for ζ and the absolute J bound, and polynomial growth suffices on the tails. Therefore

    X^(l−o(1)) ≤ X^(θa+o(1))
       (1 + max_{|t−y|≤X^(δ_i+2η)} |P_low(t;θ)|).

The positive margin in l−θa removes the constant. Let η descend to zero. To obtain either sign use T81's positive gap kernel and a smooth projection equal to one on [log W,2 log W], zero on the reflected band, supported on positive frequencies in the log-position convention. Its derivatives and kernel norms cost only subpowers. The same argument changes θ to Θ by starting with θ arbitrarily close above Θ and multiplying the positive-frequency selection by exp((θ−Θ)v) on the band, or conversely recovering the θ polynomial from the Θ polynomial using exp(−(θ−Θ)v). For the claimed lower bound use the latter direction. The signed estimates hold with additional displacements X^o(1) by diagonalization.

### T85a. Fixed tests at cap eight

If b<2/3 and D>d₀, take r=3 and θ=2/3. The same three power-scale conditions are necessary at the extremal endpoints:

    (1+D)/4 ≤ u ≤ (1−D)/2,
    full unweighted peak exponent ≥ 3(1+D)/4,
    fixed (X^(1/4),X^(1/2)] peak with p^(−2/3) exponent ≥ (1+9D)/36.

In the last line (3(1+D)/4−2/3)/3=(1+9D)/36. Either sign of the real part may be fixed in advance. In particular for a class closed as in T75, the uniform upper bound X^(1/36+o(1)) on that last signed maximum through heights X^(1/2) suffices to exclude all positive excess in the class. At D>0 the selected heights are strictly below X^(1/2). This is a sufficient upper-bound route, not an assertion that the bound has been established.

For a sharper quantitative version use the weight p^(−Θ), giving the required exponent (3(1+D)/4−Θ)/3. For a class where b=Θ<2/3, any positive excess forces an exponent strictly above Θ/6, by substituting D>2Θ−1. For the fixed θ=2/3 version one may likewise use the baseline-dependent threshold (1+9d₀)/36. These tests use only the lower-band changed primes. Their strength comes from the simultaneous product estimate and the causal logarithmic filter.

## T86. Reciprocal prime weights give a small-query sufficient condition

Use W=X^(1/(r+1)), λ=rA/(r−1) and put

    P₁(t)=Σ_{W<p≤W²} c(p) p^(−1−it),       e=(1−λ)/r.

Under T78, at heights on the same scale and within the same distance bound as T85, both signs of each real coordinate must reach X^(−e−o(1)). The point is that a negative log exponent is informative on this normalization. The weights sum to O(1) by the prime harmonic estimate, and even the elementary sum over all integers costs O(log X).

To justify the change to one without a pole on the contour, repeat T85 with θ=1+1/L. The full absolute norm of G_W is X^o(1) there, by ζ(1+1/L)=O(L) and the J bound. No shift past a pole is needed. Select the index with δ_i≤e+o(1) by T82. Its raw amplitude exponent is ≥a_i−e−o(1). The smoothed box multiplier has Fourier L¹ cost X^(a_i+o(1)), and the absolute higher-power contribution before that multiplier is at most X^(−w/2+o(1)). Since e<w/2 strictly, this contribution is negligible. Indeed 1−λ<w and r≥3. The frequency cost is now only X^(e+o(1)) for recovering the lower prime sum. Remove the extra 1/L in the weight by a smooth log-position projection, whose multiplier exp(−v/L) is bounded on the support and has scaled derivatives bounded independently of X. T81 signed recovery gives the assertion. The distance from the full peaks improves to

    X^(max(2u−2A/(r−1),e)+o(1)).

### T86a. A grid and a numerical upper bound on any possible excess

Take either sign η and let

    J_X = {j integer : X^(1/(r+1)) ≤ j/L ≤ √X},
    B_X = max_{j∈J_X} max(0,η Re P₁(j/L)).

The same lower bound holds for B_X. Indeed take the nearest j at a continuous peak. The positions log p/L are in [w,2w], disjoint from zero and from their negatives on the circle. As in T27 a smooth periodic multiplier selecting that band and correcting the fractional grid displacement has rapidly decreasing Fourier coefficients uniformly in X. Truncate at X^δ with arbitrarily small fixed δ and use the absolute sum bound. The nonnegative discrete kernel in T27 can have Fourier support in (−w,w), so its average of these cosine readings is exactly zero. It recovers either sign with subpower loss inside the grid. The heights fit with fixed power margins by u≥A/(r−1)>w and u≤1−A<1/2.

At caps 8 through 15 the forced exponent is

    −e = (3D−1)/12.

For a class as in T75 define M to be the supremum of limsup log B_X/log X over its sequences, using log zero equal to −∞. Then

    D ≤ max(d₀, 1/3+4M).

To see this without assuming the supremum attained, take sequences approaching it and use T75a on their unbounded prefixes. Along each extracted extremizing sequence with its own extremum above d₀ the previous lower bound applies. These extrema approach D. In particular M≤−1/12 suffices for no excess even if the baseline is unknown. The implication also follows with the less restrictive baseline-specific condition M≤(3d₀−1)/12. A large B_X alone need not certify inverse growth.

## T87. Individual coefficient sampling for T86, and its sharp power cost

The queries here return a single c(p), rather than the two prefix registers of T31–32. At cap eight a universal test of the T86a sufficient condition can use only ceil(X^(1/6)) randomly selected individual entries, with logarithmic losses in the additive error. The maximum over all tested phases costs no extra arithmetic queries. This concerns the prime input count, not the time to evaluate all phases.

For a general tolerance X^(−s) take K=ceil(X^(2s)), 0<s<w/2. Draw K independent integers n in (W,W²] with probabilities proportional to 1/n. Let Z be the sum of these integer weights. Return zero at composites and read c(n) at primes. For every j use the average of

    Z c(n) cos(j log n/L),

with the composite convention. These variables have mean Re P₁(j/L) and magnitude O_C(log X). By Hoeffding's inequality and a union bound over at most 2√X log X phases, with failure probability O(X^(−3)) all averages are within O_C(X^(−s) log² X) of their means. Sampling and phases can be discretized to total error o(X^(−s)), for example use total variation X^(−4) in each draw and absolute phase error X^(−3) with exact integer coefficients. The same conclusion for exact sampling holds along all integer X almost surely by summability, for any history at each X fixed before drawing. This does not assert one random sample works simultaneously against every input chosen after seeing it.

Taking s=1/12, the observed maximum plus the deterministic floor X^(−1/12) has the same log exponent up to o(1) as B_X+X^(−1/12), outside the failure event. Thus whenever the actual extremal exponent exceeds its baseline, the lower bound of T86a survives this sampling on the extremizing sequence. To test against the known baseline take s=(1−3d₀)/12 if d₀<1/3. At d₀≥1/3 the cap argument itself already excludes excess.

### T87a. Individual-query lower bound for arbitrary prime arrays

For arbitrary bounded signed prime arrays the random query exponent 2s is sharp for estimating B_X to additive error X^(−s) with probability at least 2/3 on every array. No multiplicative realization of the lower-bound arrays is assumed.

First choose j₀ in J_X with

    Σ_{W<p≤W²} cos²(j₀ log p/L)/p ≥ c₀>0.

Indeed each frequency is bounded away from 0 and π, so averaging the squares over the grid gives 1/2+O(1/|J_X|) uniformly by geometric summation. The prime harmonic mass tends to log 2. For the null distribution take independent uniform signs on these primes. For the alternative use independent signs of means η A₀ X^(−s) cos(j₀ log p/L), with A₀ fixed large enough that A₀ c₀>6. Then under the null the whole maximum is o(X^(−s)) with probability tending to one by Hoeffding, since Σ p^(−2)≪1/W and 2s<w. Under the alternative the designated signed reading exceeds 5X^(−s) with probability tending to one by the same estimate. Any uniformly successful estimator separates the two distributions with a fixed positive advantage by thresholding at 3X^(−s).

For an adaptive algorithm with K queries, repeated observations add no information and each fresh sign contributes at most O(A₀² X^(−2s)) to relative entropy by the elementary Bernoulli formula. This holds conditionally on the full preceding transcript and random seed. The chain rule and Pinsker's inequality bound the distinguishing advantage by O(A₀√K X^(−s)), proving K≫X^(2s).

For deterministic worst-case additive error, almost every prime in a top fixed-ratio band must be queried in the sense of power exponents. On the zero transcript, if only o(W²/log W) queries were made, the untouched primes in (W²/2,W²] have harmonic mass ≫1/log W by the prime number theorem. Average cosine squares over j as before on the untouched set, then assign signs matching the designated cosine there. The resulting same-transcript peak is ≫1/log W, contradicting the accuracy requirement. Reading the whole band suffices. Thus at r=3 and s=1/12 the deterministic and random powers in this individual-entry model are 1/2 and 1/6 respectively.

## T88. Measuring the actual period-four history through 2²³

This finite experiment uses no zero positions as inputs to the moment matrices. The reference in reading/03, page 32, gives 29 positive-height simple zeros through 100 and the first ordinate in (14.1347251417,14.1347251418). We used those numbers for comparison. T89 independently checks the candidates and total count.

### Input and measurements

Take X=8388608 and the period-four inverse coefficients a(n) of T60. Use the retained Run 107 TWO samcalc_v3_0.py sieve_mobius_omega on odd entries and a(2n)=−2a(n) on even ones. The prefix A had endpoint −5873039 and maximum absolute value 5873039. The signal A(x)+A(x/2)−2A(x/4) equaled the direct Möbius prefix at every tested integer including zero. Its endpoint was −10.

For τ=1,…,100 measure j=0,…,2n−1 as in T71, with t=8, a=1/2, v integrated from zero to log X. These are fixed finite parameters rather than the asymptotic relation a=L/100. Evaluate k^(j)(u)=p_j(u)k(u) using p₀=1, p₁=1/2−u/(2a) and p_(j+1)=p₁ p_j−j p_(j−1)/(2a). Solve the n by n moment pencil and add iτ. Keep roots with 0.25<Re s<0.75 and τ−0.5≤Im s<τ+0.5. The numerical scan uses a fixed dimension at each center. The asymptotic rank decoder is separate.

Independent quadrature in moment.py subdivides log time into cells of length 1/128 with the final cell shortened. On each cell interpolate the smooth kernel at 14 Gauss–Legendre nodes, integrating the interpolant against the actual staircase by matching monomial integrals. For mapped breakpoints u_i on [−1,1] the integral of u^j over each step is (u_(i+1)^(j+1)−u_i^(j+1))/(j+1); sum with actual prefix weights, rescale and solve the node Vandermonde for the integration weights. The 14-node version uses 28574 weighted nodes. A repeat at 10 nodes uses 20410. The total signed integration weights were −33.18390864944408 and −33.183908649444106 respectively. The installed menu has no log-cell moment quadrature, complex pencil root extraction or zeta evaluation. Independent checks used NumPy 1.26.4 double precision with OPENBLAS_NUM_THREADS=1, evaluate.py, scan.py, scan.out and scan{4,6,8,10,12}.out. The zeta residuals in the table use Euler–Maclaurin through order 12 at N=256.

    n     kept    |ζ|<10⁻³    |ζ|<10⁻⁶    |ζ|<10⁻⁹    largest |ζ|
    4       29        27          11           7         0.007159
    6       29        29          28          22         1.262e−6
    8       29        29          29          29         3.669e−11
    10      30        29          29          29         1.387
    12      31        29          29          29         1.361

The eight-dimensional scan yielded 14.134725141734695 first, median residual 8.06e−13, maximum absolute real displacement from 1/2 of 2.047e−11 or less, and minimum ordinate separation above 1.219. Repeating at 10 interpolation nodes moved no answer by more than 3.02e−14. The increased pencil dimensions 10 and 12 produced extra candidates. Thus choosing a larger dimension blindly can insert false roots; the independent local checks and the grouped rank method address different aspects of that issue.

### Native measured pencil

At τ=15 the first four measured moments, sent as exact decimals, were

    −0.47386753864282627 − 3.313471961108291 i
    −3.1039976797752979  − 1.2467105106636833 i
    −2.6307448757466076  + 2.0624562262958075 i
     0.46921771081153002 + 3.307553051551186 i.

Duck 2.3.5 core 0.11.3, TWO108_REALPENCIL, ordinary GEN3_COMPLEX_SOLVE at 256 bits, real.json and real.receipt, returned COMPLETED, result_ref 0d738172a8b1f1c304044f4e684f044e3da7efca50e39ca4dbaeb6784fb147d8. The matrix and right side are the order-two unshifted and shifted Hankel blocks. real_check.py verified all returned component widths below 2^(−175). Eigenvalues of the midpoint matrix plus 15i gave 0.499999999999978+14.134725141734684i and 0.500001352875969+21.0220379940108i. The intervals enclose the solve for the rounded inputs; they do not include quadrature or pole truncation error.

## T89. Independent integer verification of the extracted list

Here are the actual candidate centers. Divide each integer by 10¹³ and use real part 1/2. Every open disk of radius 10^(−10) about these centers contains exactly one simple zero on the critical line. Together they account for all nontrivial zeros with 0<Im s≤100.

    141347251417347 210220396387716 250108575801457 304248761258595
    329350615877392 375861781588257 409187190121475 433270732809150
    480051508811672 497738324776723 529703214777144 564462476970633
    593470440026024 608317785246090 651125440480827 670798105294946
    695464017111741 720671576744831 757046906990842 771448400688709
    793373750202524 829103808540806 847354929805116 874252746131154
    888091112076314 924918992705581 946513440405133 958706342282318
    988311942182039

### Local verification

certify.py, certify.out use Python integers and exact Fraction operations for this independent check. The only numerical input from the scan is the list above. The following gives the complete reproduction rule. Evaluate at each center s and s+10^(−8), and at 1/2+j/128+100i for j=0,…,192. With N=256 use

    Σ_{n<N} n^(−s) + N^(−s) [ N/(s−1)+1/2
               + Σ_{j=1}^{10} B_(2j) (s)_(2j−1) / ((2j)! N^(2j−1)) ],

where the rising product starts at s, B₀=1 and B_k=−Σ_{j<k} binom(k+1,j) B_j/(k+1). The periodic Bernoulli remainder has absolute value ≤4(103/(6N))^20 N <10^(−18), using |s+j|≤103 for 0≤j<20, the Fourier bound 2ζ(20)/(2π)^20 for the normalized periodic Bernoulli polynomial, and the integral of x^(−Re s−20).

The bracket is rational complex and its component absolute sum was checked below 1000. To reproduce n^(−s), use scale B=10^50. Write n=2^k u with 1≤u<2 and compute log u and log 2 by summing 2z^j/j for odd j=1,…,179 with z=(u−1)/(u+1) or 1/3. Floor each term after scaling. The error per logarithm is below 91/B including the tail; log n uses at most nine such contributions. Compute the complex exponential of −s log n/1024 through Taylor degree 60 by successive multiplication and division by j, then square ten times. Floor both components to scale B after forming the argument, each product/division step and each square. The argument modulus is below 0.56. The Taylor tail is below 10^(−80). Each term recurrence contracts previous term error by at most 0.56, with argument and rounding perturbations below 200/B per step. The summed error before squaring is below 10^5/B. Exact intermediate exponentials have modulus ≤1, so each squaring grows absolute error by at most a factor three plus 2/B. The resulting power error is below 10^(−39). These bounds and the exact bracket arithmetic give total absolute evaluation error below 2·10^(−18).

The largest computed sum of absolute real and imaginary components at the rounded centers was below 3.714·10^(−11). The smallest maximum absolute component of the forward difference quotient was above 0.78329. For |s−s_center|≤10^(−7), |ζ″(s)|<2000 follows by twice differentiating

    ζ(s)=s/(s−1)−s∫₁^∞ {x}x^(−s−1)dx

using Re s≥0.49, |s|≤102 and |s−1|>13. Thus |ζ′| at each center exceeds 0.78. On the circle of radius 10^(−10) the linear term has modulus >7.8·10^(−11), exceeding the constant plus the quadratic remainder. Rouché gives precisely one zero counted with multiplicity. Reflection ρ↦1−conjugate(ρ) leaves each disk invariant, so uniqueness puts it on the line.

### Completeness at height 100

The minimum computed real part on the 193 upper grid points was >1.19078. The derivative on 1/2≤σ≤2 at height 100 has modulus <240. Indeed the differentiated sum through N−1 costs ≤2√N log N. The two elementary endpoint corrections cost <2, and the remaining first-order Euler integral with periodic sawtooth bounded by 1/2 costs in derivative at most

    N^(−1/2) [2+102(2 log N+4)]/2.

Thus Re ζ stays positive on this whole segment by the nearest grid point distance 1/256. On Re s=2 it stays positive by absolute summation. In the Riemann–von Mangoldt argument formula along 2 to 2+100i to 1/2+100i the continuous argument is therefore principal, with terminal magnitude <0.1 by the first upper grid reading (real part >2.69, imaginary magnitude <0.021).

For clarity the unwrapped theta term is θ(100)=Im log Γ(1/4+50i)−50 log π. The leading Stirling expression is

    50 log(|1/4+50i|/π)−50−arg(1/4+50i)/4.

Its error is <0.01 by the 1/(12z) correction and the integral remainder bounded by (1/12)∫₀^∞ |z+x|^(−2) dx using the periodic second Bernoulli polynomial. For example 2.7672<log(50/π)<2.7674 and 1.56<arg z<1.58 give 87.9<θ(100)<88.1. The integer 1+(θ(100)+arg ζ(1/2+100i))/π is consequently 29. There are no top-edge zeros by positivity and reflection. This independently verifies the count for the measured list. It is a finite height conclusion.

## T90. Returning to the literal Run 107 floor recurrence

Run 107 TWO ended by asking for control of the terminal sum in T32–33. One can replace the entire final block of length D by **any diverging block**, with no change of inputs, recurrence or threshold and still admitting an arbitrarily long recurrence horizon. This uses the polynomial quotient observation behind T70. In T90 onward the letters m,n,J,D,Q refer to the Run 107 floor construction, not to the adaptive exponent.

For integer K≥2 set m=floor(log₂ K), n=floor(√m), J=Km, D=J+1, and f_j=((K+1)^j mod K^j)/K^j for 0≤j≤J. Define

    P(z)=(1−z)^D − (z/K) Σ_{j=0}^J f_j (1−z−1/K)^j (1−z)^(J−j),
    Q=K^(2J+1),      p_i=Q [z^i]P,
    A₀=1,            A_l=−Σ_{i=1}^{min(l,D)} p_i Q^(i−1) A_(l−i).

Then a_l=A_l/Q^l=[z^l]1/P. Let N≥Dm be arbitrary, n≥3 and 1≤H≤D. Define

    R_H=(1−2/n)^(2N) Σ_{j=0}^{H−1} a_(N−j)².

Thus R_H≤1 is the Run 107 integer comparison with lower index N−H+1. Put

    Λ=max(1, sup_{Re ρ>1/2} |ρ/(ρ−1)|).

For every H tending to infinity however slowly,

    max(1,R_H)^(1/(2N)) → Λ.

On RH the unclipped R_H tends to zero. Off RH it tends to infinity exponentially, and H need only be at least the total multiplicity of the limiting nearest roots. In particular R_H≤1 infinitely often, or eventually, is equivalent to RH, uniformly in the permitted N. No estimate of the nearest multiplicities is needed when choosing H divergent.

### Proof by local polynomial interpolation

Write g(z)=(s−1)ζ(s)/s with s=1/(1−z) in this paragraph, and G_K=P/(1−z)^D. Run 107 T32 proves G_K→g uniformly on compact subsets of |z|<1, with error exp(−Ω(m)) there, by the fractional-part quadrature. On RH the original full D-block upper bound of T33 applies immediately. For the off-line case put r=1/Λ<1. There are finitely many nearest zeros of g in this disk and they have positive total multiplicity d. Choose fixed circles with radii

    0<r₋<r<r₊<R<1

so the only zeros of g up through R are the nearest group. For large K precisely d zeros of P lie inside R, all in the stated annulus. Write B for the monic product of these d factors, E=P/B. On the circle R, |1/P|≤exp(O(D)) and |E|≤exp(O(D)) since G_K is bounded above and away from zero and the roots of B stay separated from the circle. Cauchy on r₋ yields the upper root bound 1/r₋, with exp(O(D)) negligible since N/D→∞.

Represent z^(N+1) E(z) z^(d−1) modulo B by its jet polynomial V of degree <d. On r₊ the divided-difference interpolation formula of T70c gives

    ‖V‖₁ ≤ C r₊^N exp(O(D)),

using a fixed positive distance of the roots from r₊ for all large K. On the circle R integrate V(z) z^(−N−1)/P(z) with the Cauchy factor. Its integral tends to zero by the ratio (r₊/R)^N. The residue at zero is Σ_{j<d} [z^j]V · a_(N−j). The total residue at the other poles is exactly one, since there V may be replaced by z^(N+1) E(z) z^(d−1), reducing the sum to that of z^(d−1)/B(z). This remains true at every collision, by congruence of jets. It follows that

    max_{0≤j<d}|a_(N−j)| ≥ r₊^(−N) exp(−O(D)).

Let r₊ decrease to r and r₋ increase to r. The normalization has N-th root tending to one. This proves the claim without assuming a single pole, simplicity, separation of numerical roots, or a horizon bound from above.

### T90a. A root pencil from the original integers

Off RH the last 2d coefficients suffice even to recover the approximating roots of P in this first group with O(exp(−cN)) error for some fixed c>0. Use the d by d matrices

    A=(a_(N−i−j)),    B′=(a_(N−i−j−1)),   0≤i,j<d.

Return roots of det(B′−zA). In fact the residues above give the unperturbed pairing −ℓ_B(pq z^(−N−1)/E mod B), with shifted matrix obtained by multiplication by z modulo B. The true matrix differs by O(R^(−N) exp(O(D))) in norm. Its unperturbed inverse has norm O(r₊^N exp(O(D))) by representing z^(N+1) E modulo B, as above, then using the basic inverse pairing. The companion is uniformly bounded. T69's inverse-difference identity therefore gives exponential accuracy at the matrix level. The union-of-disks resolvent argument of T70e at fixed d gives the stated root accuracy even at near collisions. The limiting roots of g themselves can move relative to those of P by a larger quadrature error.

For unknown d use a square size H′→∞ with 2H′≤D and the same backward entries. The d-th singular value is at least r₊^(−N) exp(−O(D)) by the leading compression. The (d+1)-st is at most R^(−N) exp(O(D)) by the bounding contour and rank d of the residue matrix. Thus d is the multiplicity of the first limiting log singular rate log Λ, in the sense that every fixed singular index through d has that rate and the next has strictly smaller upper rate. This last characterization is asymptotic.

## T91. No minimum relation between the floor mesh and the renewal horizon

Normalize the recurrence by its known binomial factor:

    b_l=[z^l](1−z)^D/P(z)
       =Σ_{j=0}^{min(D,l)} (−1)^j binom(D,j) a_(l−j).

These are exact rationals. Alternatively replace the homogeneous right-hand side of P times the series by (1−z)^D. Keep any divergent K,N with no relation between them, and put

    j=floor(min(m,N)^(1/4)),     c=1−4/j.

For sufficiently large inputs c>0. Take H≤N+1 tending to infinity. Then

    max(1,c^(2N) Σ_{i=0}^{H−1} b_(N−i)²)^(1/(2N)) → Λ,

and RH is equivalent to the unclipped expression inside this maximum being ≤1 infinitely often, equivalently eventually. Here and below a fourth root of an integer followed by a floor denotes an integer comparison, so the test is rational.

On RH, Run 107 T32 on |z|≤1−1/j gives |1/G_K|≤exp(O(j log(2j))). The same proof applies since j≤√m, using Harnack at distance ≫1/j on the s side. Cauchy at this radius and N≥j⁴ give decay even after summing N+1 terms. Off RH repeat T90 with E=G_K/B in place of P/B. On the fixed bounding circles all exp(O(D)) losses are now absolute constants by compact convergence. This proves the claim. The normalization removes the need to let N dominate the size of the denominator polynomial.

## T92. One rational complex coefficient, including exact tie resolution

Take the same floor residues and j,c as in T91, with log N=o(log K), for example N=m. Define

    h=1/j+i/j²,      z=h+cw,      L_N=[w^N] (1−z)^D/P(z).

Then

    max(1,|L_N|)^(1/N) → Λ.

More precisely |L_N| tends to zero on RH and grows exponentially off RH. Thus the single rational comparison |L_N|²≤1 at infinitely many K is equivalent to RH. It uses two real coordinates and no supplied zero data. This is a consecutive-order reduction for the normalized recurrence. It changes its Taylor center, which is why it can use just one order.

On RH, |w|≤1+1/j implies |z|≤1−1/j for large j. The bound of T91 and Cauchy give exponential decay in N/j. Off RH denote the finitely many nearest *distinct* zeros of g(z) by α, of orders d_α. Choose among them the largest real part, breaking any tie by largest imaginary part. Call the choice α₀. Indeed squared distances from h differ by differences in

    −2 Re α/j − 2 Im α/j².

Thus α₀ is uniquely nearest for large j, with separation in log distance at least a positive constant times 1/j² from every other nearest zero. Fix an outer circle |z|=R as in T90. The coefficient integral for L_N has integrand c^N (1/G_K(z))/(z−h)^(N+1). On the outer circle the integral is O((c/(R−|h|))^N).

For each α compare the enclosed residue contribution with that for g using the circle |z−α|=1/N. There |g|≫N^(−d_α), and |G_K−g|≤exp(−Ω(m)) by T32. The ratio of the two functions is therefore close to one there, and Rouché puts precisely d_α zeros inside, accounting for the whole group. The error in the residue contribution is at most

    O((c/|α−h|)^N N^(2d_α−1) exp(−Ω(m))).

This argument estimates the whole cluster without requiring any separation of the floor roots. If u_α is the leading Laurent coefficient of 1/g at α, the true pole contribution to the coefficient equals

    (c/(α−h))^N [u_α (h−α)^(−d_α) binom(N+d_α−1,d_α−1)
                      + O((N+1)^(d_α−2))].

For d_α=1 the lower-order Laurent part contributes zero. The leading constant has nonzero limit. Since log N=o(m), the approximation error is negligible relative to that pole's contribution. Since N/j²≫log N, the selected pole dominates all the other terms. This proves the law, including multiple nearest poles and conjugate ties.

### Integer form and uniform perturbations

Let E=K^(2J+1) j^(2D). Form Gaussian integer coefficients p_l′ and q_l′ of E P(h+cw) and E(1−h−cw)^D respectively, only through l=N. The chosen scale clears every denominator. Set

    T_l = (p₀′)^l q_l′ − Σ_{i=1}^{min(l,D)} p_i′ (p₀′)^(i−1) T_(l−i).

Then T_l=(p₀′)^(l+1) [w^l]1/G_K(h+cw), by multiplication. The comparison is

    (Re T_N)²+(Im T_N)² ≤ (|p₀′|²)^(N+1).

A zero p₀′ can be declared a failed test, since it is eventually excluded by g(0)=1. Every operation on the inputs is integer. Moreover replacing each f_j by a dyadic truncation with absolute error ≤2^(−m) preserves the proof. On the T32 disk |s|≤√m and Re s≥1/2, so |1−s/K|≤1−1/(4K) eventually. The change in G_K is O(√m 2^(−m)) by the geometric sum. This suffices also for the small comparison circles. For these truncated inputs use a clearing scale 2^m K^(J+1) j^(2D) instead. Truncation concerns stored fractional parts; computing them without a large intermediate integer is a separate task.

## T93. Streaming with O(m²) bits and tolerating wrap errors

Here K=2^m, N=m, j=8+floor(m^(1/4)), h=1/j+i/j², c=1−4/j, J=Km. The harmless addition of eight to j keeps the scale positive also in small checks. It preserves all T92 estimates asymptotically. Use B=2^(10m), and round each indicated real component down to a multiple of 1/B, including negative components. Denote this operation by brackets. The arrays have m+1 entries indexed from 0. The calculation needs only integer operations, using real and imaginary numerators over B.

1. Start W₀=1, P=1, S=0 as scalar and two polynomials through degree m. At step n=0,…,J take f={W_n}, and advance W_(n+1)=[(K+1)W_n/K].
2. Compute R=div(P) by R_(−1)=0, R_i=[(P_i+cR_(i−1))/(1−h)]. Add [fP_i/K] to S_i using the old P. Replace P_i by P_i−[R_i/K].
3. After the final step take G=1+S−div(S). Solve the reciprocal coefficients by U_l=[(1_{l=0}−Σ_{i=1}^l G_i U_(l−i))/G₀], taking the sum and division exactly before the displayed rounding. A zero divisor counts as failure.
4. Compare (B Re U_m)²+(B Im U_m)² with B², accepting equality or less.

This test and T92 have the same dichotomy and clipped exponential rate. It even tolerates replacing f independently by **any** value in [0,1] at every step within K^(−1/2) of a wrap, measured by min(f,1−f). For the integer implementation use multiples of 1/B.

### Wrap estimate

For b=(K+1)/K the scalar error is ≤K b^n/B≤K exp(m)/B by geometric summation. Up through n≤Km/4 the exact b^n increase by ≥1/K and range up to exp(m/4). Thus the number of indices near a wrap, even enlarged by the scalar error, is O(exp(m/4)(1+√K)). Elsewhere the fractional parts differ by at most the scalar error. On |w|≤1+1/j one has Re s≥1/2, |s|≤j with s=1/(1−h−cw). For large m the exact update multiplier 1−s/K has modulus ≤exp(−1/(4K)). Thus after the averaging division by K, wrap replacements through Km/4 cost exp(−Ω(m)), and the later whole tail costs O(exp(−m/16)). The additional factor s−1 costs O(j), preserving exponential accuracy.

### Polynomial rounding estimate

The calculation may be lifted to analytic functions on the same w disk. For div(P) use sP plus a correction from its rounded recursion. The residual (1−h−cw)R−P through degree m has coefficients O(1/B). Extend the residual by zero and divide back by 1−h−cw to define the analytic lift of R. This gives the correct first m+1 coefficients and a uniform perturbation O(j(m+1)2^m/B). Every independent rounding of an array likewise adds a polynomial bounded by O((m+1)2^m/B). Hence the update is multiplication by 1−s/K plus a uniformly exponentially small additive error, and accumulation in S uses the same control. Even bounding both summations by a factor (J+1)² keeps the error exp(−Ω(m)). The final lifted G therefore differs from g(h+cw) by exp(−Ω(m)) uniformly by T32 and the wrap estimate.

The reciprocal solve adds a residual to the numerator: through degree m, GU=1+E with coefficients of E bounded by O(|G₀|/B). Here G₀ tends to one. Extending E by zero yields the exact interpretation [w^m](1+E)/G of the last reading. All T92 contour estimates apply, since E is uniformly exponentially small and the denominator perturbation is of the same allowed order. This proves the test.

All lifted arrays before inversion have norms at most exp(O(m)) on the stated disk by the estimates above. For inversion use instead a fixed sufficiently small radius about zero on which the limiting g is nonvanishing. Cauchy then bounds the computed reciprocal coefficients by exp(O(m)), since the rounded numerator is bounded. Thus each stored scalar needs O(m) bits including intermediate products and sums. The array cost is O(m²) bits, and there are O(K m²) arithmetic operations on O(m)-bit integers. The stored growing power W_n has only O(m) integer bits. In particular the method does not construct K^J.

### T93a. Finite streaming evidence

stream.py and wrap.py implement the integer floors above independently because the installed menu has no variable-order floor renewal. The integer fourth roots in these six inputs were all one. The table gives |U_m|², then a second run replacing every noninitial near-wrap f by 1−1/B if f<1/2 and by zero otherwise, and the number of replacements.

    m       ordinary          near-wrap test      changes
    4       9.32704e−4        4.92075e−4              29
    6       5.35977e−5        1.91211e−5              96
    8       1.93987e−6        8.39838e−8             239
    10      1.84432e−8        4.06554e−9             629
    12      2.18281e−9        6.48494e−9            1486
    14      1.22379e−9        1.87360e−9            3555

A preliminary narrower window K^(−2) in stream.out changed only the initial site at these sizes, so wrap.out uses the wider proved window and excludes the initial site. At m=4,6,8 the ordinary rounded W sequence had zero large wrap disagreements with the directly computed rational powers; replacing its input with exact floor residues truncated to B changed the squared outputs by at most 1.67e−13, 2.69e−19, 7.72e−26 respectively. The ordinary terminal numerator pair at m=14 was

    47506884404521092692635286600026219595
    10977977782308287598650037458786589150

over 2^140. Native ordinary task TWO108_FLOW, flow.json and flow.return, returned COMPLETED, EXACT_LOG_EXPRESSION for the log of the squared modulus, result_ref 2c564c83ca5e1bf862fb40bf5b1ae8794e291736c4d0509b2e83ca309d5b4a60. These finite passes exercise arithmetic and perturbation behavior. Establishing infinitely many passes is still the missing implication for an independent closure.

## T94. Polynomial work for the same terminal test

T93 keeps the supplied Run 107 mesh. If the goal is the same limiting comparison with less work, the following rational input generator avoids the exponential mesh length. It uses the integer positions directly, the information that T34–35 of Run 107 showed can matter even under tiny displacements. No primality test, zero data, real logarithm or transcendental arithmetic enters the rule.

Set N=m, j=8+floor(m^(1/4)), h=1/j+i/j², c=1−4/j, z=h+cw. A rational parameter 1/2≤σ≤1 allows the shift

    s=σ−1/2+1/(1−z).

For the RH test alone take σ=1/2. Put M=4m and define the polynomial

    T(s)=M E_M(s)+(s−1) [
           Σ_{n=1}^{M−1} E_n(s)
           + E_M(s)(1/2+Σ_{l=1}^m B_(2l) (s)_(2l−1) M^(1−2l)/(2l)!) ].

Use the T89 Bernoulli recurrence and rising factorial. For k=ceil(log₂ n) by integer comparisons and B_d(v,x)=Σ_{a=0}^d (v)_a x^a/a! take

    E_n(s)= B_(16m)(s,1−n/2^k) [B_(16m)(−s,1/2)]^k.

The terminal reading is

    V_m(σ)=[w^m] s/T(s).

Test |V_m(1/2)|²≤1. On RH it passes eventually. Off RH it fails eventually with clipped m-th root of its modulus tending to Λ of T90. More generally, at any fixed rational σ<Θ the rate is

    max_{β>σ} |(ρ−σ+1/2)/(ρ−σ−1/2)| > 1,

and at σ≥Θ the reading tends to zero uniformly. These claims follow from the proof below. If the constant denominator vanishes record failure, an eventually unused rule.

### Uniform approximation

For |w|≤1+1/j, Re s≥σ+1/(4j) and |s|≤j+1 for large m. The binomial series for (1−x)^(−v) on |x|=3/4 has modulus ≤exp(O(j)) for v=±s by the analytic log on this disk. At |x|≤1/2 its tail beyond degree 16m is ≤exp(O(j))(2/3)^(16m) times an absolute constant. The two exact factors are (n/2^k)^(−s) and 2^(−s). The former has modulus ≤2^(j+1) and the latter ≤1. Therefore E_n approximates n^(−s) with uniform exponentially small error through all n≤M.

The Euler–Maclaurin identity of T89 to order 2m, multiplied by s−1, has remainder bounded by

    4|s−1| M ((j+1+2m)/(6M))^(2m),

using Re s≥1/2 and weakening the denominator of the integral bound. This is exponentially small. The elementary bracket multiplying E_M has bounded size since the correction terms sum geometrically by the same Bernoulli estimate. Hence T(s)−(s−1)ζ(s)=exp(−Ω(m)) in absolute value uniformly on the disk, including the removable point one.

### Shifted test and recovery of the edge

At σ≥Θ the zero-free half-plane gives the T32 lower bound exp(−O(j log(2j))) uniformly for |(s−1)ζ(s)/s| on the indicated shifted disk. For Re s≤2 take the Harnack disk centered at 2+i Im s of radius 2−Θ−1/(8j). It stays to the right of Θ, the center has a constant lower bound and the outer log upper bound is O(log(2j)). Farther right use absolute Euler convergence. Cauchy then gives uniform decay at order m. For σ<Θ the transformed zeros in |z|<1 are exactly z=1−1/(ρ−σ+1/2) with β>σ. There are none at the center, since the real zeta function has no zero in the relevant positive interval (use the alternating series below one). T92's tie resolution applies literally to the approximation T(s)/s in the transformed coordinate. This proves the claimed rates.

For a single sequence of rational outputs put q=2^floor(log₂ m) and return the largest failing σ=1/2+l/(2q), 0≤l≤q, adjoining 1/2 by convention. This tends to Θ. Uniform success excludes all σ≥Θ eventually, and each fixed dyadic σ<Θ eventually appears permanently and fails. No monotonicity across the tested grid is needed. The comparison at the left endpoint by itself is the RH criterion.

### Integer implementation and size

All polynomials in s have degree O(m log(2m)). Substitute s and multiply numerator and denominator by (1−h−cw)^d for a common degree d at least one and at least deg T. Clear rational denominators and run the T92 Gaussian integer recurrence through order m on these two polynomials. Compare the two squared norms there. Equivalently perform the operations as truncated series modulo w^(m+1) with nonzero constant denominators. The polynomial degrees, product counts and coefficient bit sizes are polynomial in m for the specified grid. For explicit size control B_k has denominator dividing (k+1)! by the recurrence or the series inverse of (exp x−1)/x, and |B_k|≤4k! for k≥1. The binomial coefficients in B_d have common denominator dividing (16m)!·2^(O(m log m)) before substitution. Raising to k=O(log m) and combining O(m) such summands still costs polynomially many bits even by multiplying denominators. Substitution introduces at most degree-many factors of the grid and center denominators. Finally a length-m cleared recurrence with inputs of bit size b₀ has bit size O(m(b₀+log(2m))) by the composition expansion. These bounds allow ordinary schoolbook arithmetic. No fast multiplication assumption is needed.

The rational generator changes the cost, not the remaining infinite assertion. It does not prove eventual passage.

## T95. A real renewal reads Θ directly at a single scale, either sign

Instead of a grid of shifts there is a moving real Taylor center. This version reads the rightmost real part itself, whether attained or not. It applies both to Run 107's floor data and to T94's polynomial data.

Take m→∞, K=2^m, J=Km, and the original f_j of T90. Let A be any positive integer tending to infinity with A≤m^(1/4). Put

    s(z)=1/2+A(1−z),
    G(s)=1−(s−1) K^(−1) Σ_{j=0}^J f_j(1−s/K)^j,
    b_l=[z^l] 1/G(s(z)).

Alternatively take G(s)=T(s)/s from T94. In either case select a sign e=±1 in advance and put

    H=ceil(A^(3/2)),       M_e=max(1, max_{0≤j<H} e b_(m−j)).

Then

    (A/m) log M_e → Θ−1/2.

Moreover RH is equivalent to the single comparison M_e≤(1+1/A²)^m infinitely often, equivalently eventually. For a prescribed arbitrarily slowly diverging block length H₀ use A≤floor(H₀^(2/3)) tending to infinity and test the indicated H≤H₀. Both signs separately have the same law. Smaller blocks will be specified below.

All comparisons are rational. The reading log may be replaced by the binary exponent floor(log₂ M_e) by integer comparisons, multiplying the resulting limit by log 2. For the polynomial input clear denominators of T(s(z)) and s(z) by the same multiplier and use the real version of the T92 recurrence. Flip both signs of numerator and denominator first if necessary to make the constant denominator positive. The floor input similarly uses the constant numerator one before clearing denominators.

### T95a. Removing input approximation from the coefficient analysis

Use g(s)=(s−1)ζ(s)/s. Both inputs approximate g on Re s≥1/2, |s|≤3A+1 to exp(−Ω(m)) absolute error. The floor estimate is exactly the T32 quadrature proof on this rectangle, using only |s|=O(m^(1/4)) and Re s≥1/2 in that proof. The polynomial estimate is T94 with the bound on |s| enlarged accordingly. On |z|≤exp(−2/A) the minimum real part of s is >2 for large A, so g is bounded away from zero by Euler convergence. Cauchy on this disk gives

    b_l=[z^l] 1/g(s(z)) + O(exp(−Ω(m)))     (0≤l≤m),

since the radius cost is ≤exp(2m/A). Thus the rest of the proof can work entirely with true zeros; no separation of approximating roots enters the moving-center estimate.

### T95b. Upper bound and RH margin

Write d=Θ−1/2. For any fixed λ>d the circle |z|=exp(−λ/A) maps to Re s≥1/2+λ−O_λ(1/A)>Θ with fixed slack. The reciprocal maximum is at most exp(O_λ(log A)), by Harnack as in T94 in the strip up to real part two and absolute convergence farther right. Cauchy gives the upper rate by sending λ down to d.

On RH take |z|=exp(−1/(4A²)). The real-part slack over 1/2 is ≥1/(5A). Harnack gives log reciprocal O(A log(2A)). Therefore all orders through m have modulus at most

    exp(m/(4A²)+O(A log(2A)))+o(1) < (1+1/A²)^m,

since A³ log(2A)=o(m). This proves the stronger critical implication.

### T95c. Isolating a fixed target in a moving disk

Fix any zero ρ₀ with real part 1/2+d₀>1/2. Its pole location z₀=1−(ρ₀−1/2)/A satisfies −A log |z₀|→d₀. Choose a radius R=exp(−λ/A), d₀/4≤λ≤d₀/2, separated from all pole moduli by ≥A^(−4). Such a choice exists. Indeed any pole inside or within A^(−3) of that disk has |γ|=O(√A), by

    |1−(ρ−1/2)/A|²=(1−(β−1/2)/A)²+γ²/A².

The ordinary zero count gives O(√A log A) poles there. On the selected circle 1/g has modulus ≤exp(O(log² A)) by the disk Blaschke argument of T66b, since the s distances are ≥A^(−3) and heights O(A). The point s=1 is removable.

Form a polynomial Q with roots at all poles inside R with full multiplicities except that at z₀ reduce the order by one. Normalize its remaining factor at z₀ to one, that is, Q(z)=(z−z₀)^(d′−1) times a polynomial equal to one at z₀, where d′ is the target order. The distance from the fixed ρ₀ to any distinct zeta zero is bounded below by a fixed positive number. Thus in z coordinates every denominator for this normalization costs O(A), and

    deg Q=O(√A log A),     ‖Q‖₁≤exp(O(√A log² A)).

Integrating Q(z) z^(−m−1)/g(s(z)) on the selected circle now crosses only one uncancelled simple pole. Its residue has modulus a fixed nonzero constant times A^(−d′)|z₀|^(−m−1). The outer integral is at most exp(λ m/A+O(√A log² A+log² A)), strictly smaller in exponential rate. Hence some j≤deg Q gives

    |[z^(m−j)]1/g(s(z))| ≥ exp((d₀−o(1))m/A).

This proves the unsigned assertion already for H≫√A log A with a sufficiently large constant. Importantly, the selected target is fixed before taking limits, even when Θ is unattained.

### T95d. Forcing the other sign within the same block

For each conjugate pair of poles α, conjugate α inside R use a real polynomial with nonnegative coefficients, constant one, vanishing at both. Here is an explicit choice. Write α=r exp(iθ) with 0<θ<π/2 for large A and k=floor(π/θ). The directions kθ and (k+1)θ straddle π. Use

    1 + [sin((k+1)θ−π)/sin θ] (z/r)^k
      + [sin(π−kθ)/sin θ] (z/r)^(k+1).

Direct substitution gives zero. There is no positive real pole. The two sine ratios are in [0,1], the degree is O(A/|γ|+1), and r≥1−1/(2A), so its coefficient norm is bounded by an absolute constant since nontrivial ordinates stay away from zero. Multiply over pairs with multiplicity to get B(z). Partial summation of the ordinary count gives

    deg B=O(A log² A),     ‖B‖₁=exp(O(√A log A)).

Now B(z)/g(s(z)) is analytic throughout the selected disk, so its coefficient at the unsigned winning order l=m−j is at most exp(λ m/A+o(m/A)) in modulus. Because B has constant one and nonnegative coefficients, a value of the opposite sign with magnitude at least exp((d₀−o(1))m/A) occurs among the preceding deg B orders. Both fit inside H for large A. The approximation error in T95a preserves the signs and rates. Let d₀ approach d. This proves the asserted limit and the eventual failure of the comparison off RH. The construction of B is used only in the proof. The actual recurrence uses no trigonometry or poles.

## T96. Almost every terminal order, and counting bits to recover Θ

In T95 one may take any integer H with

    √A log(2A)=o(H),        H=o(m/A).

In particular H=A eventually suffices. For every fixed ξ>0, all but o(H) of 0≤j<H obey

    | (A/m) log max(1,|b_(m−j)|) − (Θ−1/2) | < ξ.

Off RH the underlying dominant real signal also has o(H) sign changes, and agrees in sign with the actual readings outside o(H) exceptional orders. This permits an observation rule with no log evaluations and only a single bit per order.

* For RH, emit one when |b_(m−j)|>(1+1/A²)^m. On RH all bits are eventually zero. Off RH the fraction of ones tends to one, so the majority survives any fixed fraction of corruptions less than 1/2.
* For Θ, emit one when |b_(m−j)|>(1+j/(2HA))^m. If C is the count of ones, then 1/2+C/(2H)→Θ. A vanishing fraction of errors is harmless. A fixed fraction η of errors changes the decoder by at most η/2.
* If only a signed linear comparison is wanted, emit one when (−1)^j b_(m−j) exceeds the same varying positive threshold. Then 1/2+C/H→Θ. For the constant RH threshold the signed one fraction tends to zero on RH and 1/2 off RH.

The sign in the last rule alternates by index only, without depending on any input. Each comparison is on rational integers after clearing denominators. These are counts of terminal observations, not bounds on the number of preceding operations to form the array.

### Proof of the uniform proportion assertion

The critical and upper cases follow from T95b. Work off RH. Fix a target ρ₀ with d₀>0 as in T95c, and use the same circle R. For integer 0≤j<H the true coefficient of order m−j equals

    P(j)+O(exp(λ m/A+O(log² A))),

where P is the negative sum of residues of z^(j−m−1)/g(s(z)) at the enclosed poles. Use the real-axis branch of log z near one for the factors z^j. Then P(x) is a real exponential polynomial in x with complex frequencies log z_ρ and polynomial degrees less than the multiplicities. Its dimension n is O(√A log A) and all frequency moduli are O(1/√A)=:ω, by the disk geometry of T95c. It is real on the real axis by conjugation. The fixed-target argument gives

    M=max_{x∈[0,H−1]} |P(x)| ≥ exp((d₀−o(1))m/A).

We include the relative interpolation estimate used here, in the form of the moving-mode argument of THREE T66a in this run. For |x|≤12H,

    |P(x)| ≤ M exp(O(n+Hω)).

Indeed put h=H/[100(n+Hω)]. For the shift by h the characteristic roots are exp(h log z_ρ) within 1/20 of one. Interpolate v^(x/h) on those nodes with their multiplicities by a degree <n polynomial Q(v). The divided-difference integral on |v−1|=1/2, as in T70c, bounds its coefficient norm by exp(O(n+Hω)). The denominator product there costs at most (20/9)^n, the numerator polynomial has norm exp(O(n)), and |x/h|=O(n+Hω). Applying Q of the shift at zero gives P(x) because the identity holds for each exponential and its frequency derivatives up to the required orders. The sample points 0,h,…,(n−1)h lie in the real interval. This proves the bound independently of ill-conditioning between frequencies.

Suppose a fixed fraction η>0 of the integer samples had size ≤exp((d₀−ε)m/A) for some fixed 0<ε<d₀/4, along a subsequence. The approximation errors, including T95a, allow the same conclusion for P with ε halved. Interpolate on k=ceil(ηH/2) of those distinct integers. The real-interval Lagrange amplification is at most (2H)^(k−1)/(k−1)!=exp(O_η(H)), negligible on the m/A scale. The contour remainder on |z|=10H is at most

    2 M exp(O(n+Hω)) 9^(−k) = o(M).

This contradicts the maximum since n+Hω=o(H). Let d₀ approach Θ−1/2 by fixing a suitable zero for each margin. This gives the claimed proportion statement. It needs neither edge attainment nor a convergence rate in the zero density theorem.

By Jensen on concentric circles of radii 2H and 8H about a maximizing real point, the same relative estimate gives O(n+Hω)=o(H) zeros of P on the real interval. Thus apart from the negligible exceptional set the signs come in o(H) constant runs before alternation. Here one can use a single fixed positive d₀ for signs. It suffices that P dominate the approximation error on almost all indices by the previous argument. For the varying threshold, its scaled logarithm is j/(2H)+O(1/A). Outside an arbitrarily small fixed neighborhood of j/(2H)=Θ−1/2, the decision is therefore the prescribed step up to o(H) errors for the absolute test. In the signed version each constant-sign run below this boundary contributes half its length up to an additive one after alternation. Send the neighborhood width to zero. This proves all stated limits, including Θ=1.

## T97. The terminal readings resolve a second scale

Here is a sharper form of T95. Take H=A, assume m≥A⁴ as before, and define the **unclipped** quantity

    M(A,m)=max_{0≤j<A}|b_(m−j)|,
    z_ρ=1−(ρ−1/2)/A,    r_A=min_ρ |z_ρ|.

The minimum ranges over the nontrivial zeros and is attained for each A. Either generator of T95 gives

    log M(A,m) = −m log r_A + O(√A log²(2A)+log²(2m)).

In particular M is nonzero eventually. The formula applies also to an unattained edge and on RH. It implies the real rational threshold **one** suffices in the majority test of T96. Indeed on RH the whole block tends to zero. Off RH almost all absolute readings tend to infinity. For the constant-threshold sign-bit test with alternation the respective one fractions are still zero and 1/2 in the limit.

### Proof

Use the approximation of T95a for orders through m. A fixed first critical zero gives r_A≤√(1+γ₁²/A²), and the strip gives r_A≥1−1/(2A). On radius r_A exp(−1/m) the minimum Re s is at least 1/4 for large A. Every pole is at distance ≫A/m in the s coordinate. The T66b disk bound therefore gives log reciprocal O(log²(2m)) for g(s) there, with absolute convergence to the right of 2. At the lower real edge of the strip one can use radius 2 about 2+it for the inner Harnack estimate. Thus Cauchy gives the upper estimate, including the offset j<A which costs O(1) at this radius.

For the lower bound use a larger circle in the z plane of radius R between 1+1/(10A) and 1+1/(5A), with separation ≥A^(−4) from every pole modulus. Its minimum Re s is ≥0.3. The poles inside or close to this circle have |γ|=O(√A) by the formula of T95c with the larger radius; hence there are O(√A log A) such poles with multiplicity. The separation choice is possible by total length. Write B for the monic product of the enclosed poles with multiplicities. On the circle

    |B| ≥ exp(−O(√A log² A)),      |1/g(s(z))| ≤ exp(O(log² A)).

Select any nearest pole z_* and interpolate the analytic function

    g(s(z))/(z−z_*)

modulo B by the T70c contour formula to obtain a polynomial Q of degree <deg B. The quotient is analytic even at z_* and its boundary size is polynomial in A by the fractional-part formula and separation. The coefficient norm of Q is ≤exp(O(√A log² A)). Indeed the numerator divided difference of B has norm exp(O(deg B)), while the boundary reciprocal of B costs the bound just given. This normalization works even if the chosen pole depends on A and is arbitrarily close to another one.

Now Q(z)/g(s(z)) has exactly the principal part 1/(z−z_*) and no other pole in the disk, by the jet congruence. Integration against z^(−m−1) on R bounds a combination of the last deg B coefficients from below by

    r_A^(−m−1) − R^(−m) exp(O(√A log² A)).

The second term is negligible since log(R/r_A)≫1/A. The block contains all the needed orders. Dividing by the coefficient norm and returning to the approximating readings proves the claim, since r_A^(−m−1)≥exp(−O(m/A²)) and the input error decays exponentially in m. This proof needs neither fixed multiplicity nor a fixed maximizing zero.

### T97a. Two real centers classify the edge without knowing Θ

Let d=Θ−1/2. For each A take m=A⁴, or any larger integer, and put

    J(A)=A²(1−M(A,m)^(−2/m)).

The previous estimate gives the additive, not just relative, approximation

    J(A)= max_ρ [2A(β−1/2)−(β−1/2)²−γ²]+o(1).

In particular J(A)/(2A)→d. Only the rational input comparisons matter; the positive m-th root can be bracketed by integer powers to precision A^(−4) to keep the additive error o(1).

If a zero attains Θ let γ₀>0 be the smallest positive ordinate there. Then

    J(2A)−2J(A) → d²+γ₀².

If Θ is unattained, this difference tends to positive infinity. Indeed in the attained case every competing line has slope ≤2d, and any line beating the target must have intercept penalty (β−1/2)²+γ² at most the target's. There are only finitely many such competitors, so the target wins eventually. In the unattained case any maximizer must escape every bounded height range, since every finite list is eventually beaten by a steeper line. Evaluate the same maximizing line at 2A and subtract twice its value at A; the result is precisely its intercept penalty, tending to infinity. This proves the alternative without an assumed rate of approach to the edge.

Equivalently A²(log M/m−d/A) tends to (d²−γ₀²)/2 in the attained case, and to −∞ in the unattained case. This follows by expanding −log(1−J/A²)/2 and noting that 2Ad−J tends to infinity in the latter case. On RH the exact leading rate is

    log M = −(γ₁²/2+o(1)) m/A²,

where γ₁ is the first ordinate measured in T88–89. Hence even integer rounding to the nearest unit makes the whole terminal block zero eventually. Off RH nearly the entire block has growing rounded magnitude by T96.

### T97b. Exact finite polynomial checks for T94

polytest.py and polytest.out evaluate the complex-center T94 input at σ=1/2 by exact integer polynomials. Group n by k=ceil(log₂ n), share the common factorial and binary denominator for the rising-factorial sums, then combine the k blocks by Horner in B_(16m)(−s,1/2). Substitute s=j²/(j²−j−i−j(j−4)w) by a second cleared Horner step, retaining only through order m. The Gaussian integer recurrence gives the following readings. The bit count is that of the squared denominator before final reduction, and the comparison used exact integers.

    m     degree T    bits          |V_m(1/2)|²
    4        328        48321        4.76317e−4
    6        588       134239        5.29196e−5
    8        784       235848        2.09592e−6
    10      1140       452034        1.83301e−8
    12      1368       650383        2.12503e−9
    14      1596       886009        1.22003e−9
    16      1824      1179810        1.78267e−9
    24      3120      3213645        4.71625e−13

All eight passed. The six overlapping T93 cases had the same decisions despite different finite input approximations. This independent arithmetic implementation uses the variable-order polynomial and Gaussian integer series operations absent from the menu. The large unreduced denominators illustrate why a bounded-precision implementation is attractive even with a polynomial operation count.

## T98. Measuring the edge set and its multiplicities

Allow a fixed rational vertical displacement t in T95, setting s(z)=1/2+it+A(1−z). Use complex moduli for M(A,m;t) and the same formula for J(A;t). Then

    J(A;t)=max_ρ [2A(β−1/2)−(β−1/2)²−(γ−t)²]+o(1).

The proof of T97 is unchanged, since adding a fixed t preserves every height and norm estimate. In particular when the edge is attained, with E the closed discrete set of ordinates at β=Θ,

    lim [J(2A;t)−2J(A;t)] = d²+dist(t,E)².

Together with d from T97, the distances at rational t determine the entire set E by continuity. No limiting interchange in t is needed. In the unattained case every fixed t gives divergence to infinity.

### T98a. Removing the exponent to see multiplicity

Assume the edge is attained. Let k be the **largest** multiplicity among the one or two edge poles nearest t in ordinate. Write r for their common z-radius. At m=A⁴ or 2A⁴,

    log M(A,m;t)=−m log r + (k−1) log(m/A) − log A + O_t(1).

To verify the uniform constant, choose a squared distance penalty strictly between the nearest edge penalty and the next larger one, using any larger constant if there are no others. The circle with squared z-radius 1−2d/A plus that constant divided by A² encloses just the nearest poles for large A. Indeed any competing zero within it must have bounded |γ−t| and any fixed lower real part loses by order 1/A. The separation from pole radii is ≫1/A² by the strict choice and the same argument on a slightly enlarged circle. Thus the contour remainder is smaller by exp(−Ω(m/A²)) up to exp(O(log² A)). For a pole of order k the leading Laurent contribution at order l=m−j has magnitude comparable to

    r^(−m) A^(−k) m^(k−1),

uniformly for 0≤j<A. This follows by substituting s−ρ=−A(z−z_ρ); the factor r^j is bounded above and below, and each lower Laurent term costs O(A/m) relative to the top one. If two poles tie in radius and order, their leading phases differ by a nonzero constant times 1/A per index, up to O(1/A²). Over the A indices there are two indices separated by a fixed positive fraction of A where the relative phases differ by a fixed nonzero angle modulo 2π. The resulting two-by-two system has inverse norm bounded in terms of t and the two fixed poles. At one of these indices the combined magnitude is therefore comparable to that of the individual terms. This proves the formula even in a tie.

In particular

    k = 1 + lim [2 log M(A,m;t) − log M(A,2m;t) + log A] / log(m/A),
    m=A⁴.

The second reading uses the same A and t with its own input accuracy for horizon 2m. Every attained pole has an open interval of unique nearest ordinates, so the distance and multiplicity readings together recover the edge with multiplicities.

### T98b. Complex coefficient ratio for isolated winners

For a unique nearest winner and a fixed Taylor center with simple nearest pole z_* of 1/g, the true coefficients satisfy b_(l−1)/b_l=z_*+O(κ^l) for some κ<1 by the residue theorem on any circle before the next singularity. A fixed higher multiplicity gives a relative O(1/l) correction from the binomial coefficient. Thus for s(z)=3/2+it−z the direct finite estimate is 3/2+it−b_(l−1)/b_l. This estimate uses the reciprocal itself, without a generalized eigenvalue solve. For a finite rational approximant the statement refers to its own nearest poles when the order is sent to infinity at fixed approximant. The following check keeps track of that distinction.

## T99. Two adjacent integer registers per center, verified to radius 10⁻³⁰

This finite extraction uses one rational polynomial from T94 with m=20, M=80, binomial cutoff 320. It uses no ordinate data as input. A second computation, independent of the polynomial and renewal, verifies the returned ordinates. The frequency range repeats the T88 experiment for comparison.

### Reproduction rule

Write T(s)=Σ t_i s^i in rationals using T94. Set B=2^192 and store

    a_i=floor(B·128^i t_i).

Trim trailing entries of absolute value ≤1 until the last remaining coefficient has magnitude greater than one. Before trimming there are 2601 coefficients, with maximum absolute bit length 910. After trimming there are 1624. Neither trimming nor fixed-point arithmetic is assumed exact for the underlying analytic function; the verification below tests the resulting coordinates directly.

For each integer t=1,…,100 put s=3/2+it−z. Starting with zero, process the stored coefficients in reverse order by the polynomial update

    P ← a_i/B + [s P /128],

where brackets floor real and imaginary parts of each coefficient to multiples of 1/B, retaining through order 320 in z. Use the T93 reciprocal recurrence with numerator s in place of one, denominator P, and the same component floors after division. In detail

    b_l = [ ([z^l]s − Σ_{i=1}^l P_i b_(l−i))/P₀ ].

At order n=320, skip if |b_n|<2^(−75). Otherwise compute the rational complex estimate

    v=3/2+it−b_(n−1)/b_n.

Keep it when |Re v−1/2|<1/4 and |Im v−t|<1/2. Round the ordinate to the nearest multiple of 10^(−34), ties to even. This rule returns 29 estimates. In a first sweep to order 160 with a 2^(−40) cutoff the orders 8 and 16 returned 31 and 30 respectively, and orders 24,32,48,64,80,96,112,128,144,160 each returned 29. The largest double-precision residual at order 24 was about 0.00569. In the extended sweep, the largest absolute real displacement from 1/2 at orders 160,240,320 was respectively below 2.014e−16, 2.016e−24 and 3.497e−31. The largest ordinate shift from 240 to 320 was below 2.496e−24. The fixed polynomial and order are separate parameters.

### Certified output

Divide the following integers by 10³⁴. Each point 1/2 plus i times the resulting ordinate has exactly one simple critical zero within radius 10^(−30).

    141347251417346937904572519835624703 210220396387715549926284795938969028
    250108575801456887632137909925628218 304248761258595132103118975305840913
    329350615877391896906623689640749035 375861781588256712572177634807053328
    409187190121474951873981269146332544 433270732809149995194961221654068058
    480051508811671597279424727494275160 497738324776723021819167846785637241
    529703214777144606441472966088809901 564462476970633948043677594767061276
    593470440026023530796536486749922190 608317785246098098442599018245240038
    651125440480816066608750542531837050 670798105294941737144788288965222168
    695464017111739792529268575265547384 720671576744819075825221079698261684
    757046906990839331683269167620303459 771448400688748053726826648563046370
    793373750202493679227635928771162283 829103808540860301831648374947706094
    847354929805170501057353112068277404 874252746131252294065316678509192083
    888091112076344654236823480795093700 924918992705584842962597252418106931
    946513440405198869665979258152080522 958706342282453097587410292192466250
    988311942181936922333244201386223165

Use T89's independent rational verification with N=256, correction through order 40 and fixed-point scale 10^85. Compute the odd log series through j=249, and the exponential recurrence through Taylor degree 80 before ten squarings. The prior rounding argument now gives power error below 10^(−73). The periodic remainder is ≤4·256·(110/(6·256))^40 <10^(−40), since all evaluation points including the derivative probes satisfy |s+j|≤110 for j<40. In the rational calculation the coefficient bracket has component sum <1000. The maximum computed component sum for ζ at these centers was 3.7020e−31 or less. The smallest maximum absolute component of the forward quotient at step 10^(−8) exceeded 0.78329. The tighter integer comparisons were rerun on the complete 100-center file, checking residual <4·10^(−31) and forward component >0.78. T89's second derivative bound and Rouché give the stated disks and reflection puts the zeros on the line. They are disjoint and the upper boundary count of T89 still applies.

Files are polytest.py, translates.py, table20.txt, trans20_160.txt, trans20_320.txt, test_trans.py, transcheck.out, nextcert.py, lastcert.py, cert2.py, cert3.py and cert3.out. The integer computations are independent checks with the same missing menu operations as T94–97. An early analysis while the extended file had only 91 rows stopped on its count assertion; the retained check uses all 100 completed rows. The two adjacent registers are the final readout at each center, with all preceding coefficients used to form them.

## T100. An explicit finite exclusion from the rational recurrence

This version gives a consequence of passing at one stated scale. It does not use a limiting root matching argument. It also decouples the order of the input polynomial from the recurrence horizon.

Let A≥2^16 be an integer, l=bitlength(A), N=A⁴, B=2^(l³). Use T94 with m=A, M=4A and **binomial cutoff 32A** in place of 16A. For any rational t with |t|≤A form

    s=1/2+it+A(1−z),      P(z)=T(s),      b_j=[z^j]s/P(z).

A pass at this center means P(0)≠0 and |b_j|≤B at every j=0,…,N. At that same finite A it implies, for each nontrivial zero with δ=β−1/2≥0,

    δ ≤ [δ²+(γ−t)²]/(2A) + 2 l³/A³.

Consequently if every t=k/A with integer |k|≤A² passes, all nontrivial zeros through |γ|≤A satisfy

    |β−1/2| ≤ 3 l³/A³.

No claim of having run this large grid is made. The checks T88–89 and T99 are smaller distinct experiments.

### Explicit approximation on the closed disk

Here Re s≥1/2 and |s|≤3A+1≤4A. On the circle of binomial expansion radius 3/4, |log(1−v)|≤log 4, using its absolutely converging series. Thus each factor of T94 before exponentiation to k is approximated to error at most

    E=3·4^(4A) (2/3)^(32A) ≤ 2^(−10A).

The inequality follows already from (2/3)^5<1/7 and direct powers, or by 4^4 (2/3)^32<2^(−10) with fixed slack. The true factor 2^(−s) has modulus ≤1 and the remaining exact factor has modulus ≤2^(4A). Since k≤ceil(log₂(4A)), telescoping through the factors gives error ≤2^(−5A) per n. Euler–Maclaurin order 2A has error after multiplication by s−1 at most

    4(4A+1)·4A·(6A/(24A))^(2A),

using |s+j|≤6A through the remainder. The Bernoulli correction bracket is bounded by 2 by geometric summation. Adding the errors therefore gives

    |P(z)−(s−1)ζ(s)| ≤ 2^(−A)     for |z|≤1.

The degree D is at most 32A(1+ceil(log₂(4A)))+2A+1≤A². On the same disk the fractional-part formula bounds |(s−1)ζ(s)| by |s|(1+|s−1|/Re s), so |P|≤40A² using |s−1|≤3A+1. All coefficients of P have this same upper bound by Cauchy.

### Residual evaluated at the true zero

Put z_ρ=1−(δ+i(γ−t))/A. If |z_ρ|≥1 the first conclusion holds directly. Otherwise evaluate the polynomial identity

    P(z) Σ_{j=0}^N b_j z^j − s = Σ_{j=N+1}^{N+D} e_j z^j

at z_ρ. The product at the left before subtracting s has modulus ≤2^(−A)(N+1)B<1/4, since l³+4l+4<A for A≥2^16. But |s|=|ρ|≥1/2. Each tail coefficient costs ≤40A²(D+1)B and their absolute sum ≤A⁸ B. Hence

    1/4 ≤ A⁸ B |z_ρ|^(N+1),      −log|z_ρ| ≤ 2l³/N.

Using 1−|z_ρ|²≤−2 log|z_ρ| gives exactly the first displayed bound. For the grid choose a nearest center and use |γ−t|≤1/(2A) and δ²≤δ/2. Absorb δ/(4A) and reflect across the critical line to obtain the second bound.

### Completeness of the test in the limit

On RH all the centers pass eventually, uniformly even over |t|≤A. Use |z|≤exp(−1/N), so Re s≥1/2+A/(2N). The local disk argument of T66b gives log⁺|1/g(s)|=O(log² A) uniformly since all zero distances are at least A/(2N), the heights are O(A), and g(s)=(s−1)ζ(s)/s. This also handles the removable point one. The polynomial approximation error is smaller by a power of two exponential in A. Hence Cauchy gives log⁺ |b_j|≤1+O(log² A) for every j≤N, absorbed by log B. Conversely passes of the full grid infinitely often force RH by the explicit exclusion. Passing only the central t=0 infinitely often also suffices, since for each fixed zero the right-hand side of the first inequality tends to zero. Thus the grid is useful for the sharper finite width; the central recurrence alone suffices for the infinite equivalence.

## T101. Terminal entries only, with a fixed explicit start

Use the polynomial of T100 and **A≥2²⁰**, retaining N=A⁴, l=bitlength(A), D=deg P. At t=0 there is now an all-scales real integer criterion:

    RH  ⇔  |b_j|≤1 for N−D<j≤N at every integer A≥2²⁰
        ⇔  the same terminal test passes for unbounded A.

Moreover a single pass at a center |t|≤A with bound B≥1 on these terminal moduli implies for every right-hand zero

    δ ≤ [δ²+(γ−t)²]/(2A) + [8l+log B]/A³.

Here and below log denotes the natural logarithm except for bitlength and explicit subscripts. For the full t=k/A grid a bound B=2^(110l²) on terminal entries gives |β−1/2|≤80l²/A³ through height A. RH implies all these grid passes at every A≥2²⁰. The central test needs only real arithmetic, and has the smaller threshold. This is an equivalence and an explicit finite implication. Proving the integer test for unbounded A remains open.

### T101a. Uniform constants

The error |P(z)−(s−1)ζ(s)|≤2^(−A) in T100 holds unchanged on |z|≤1+1/A²: the proof only needs |s|≤4A, Re s≥0.49. The integral denominator weakened to one there remains valid.

We record an elementary local bound with slack. For Re s≥0.49, |Im s|≤3A, at distance ≥A^(−5) from every nontrivial zero,

    |g(s)|≥2^(−100l²),       g(s)=(s−1)ζ(s)/s.

For Re s≥2 use |g(s)|≥1/4 from the Euler product. Otherwise take the disk of radius 1.9 centered at 2+i Im s. The fractional-part representation bounds |g| there by 64A. The center lower bound is 1/4. Jensen gives at most 16l zeros within radius 1.75, since log(256A)/log(1.9/1.75)<16l. Divide by the disk Blaschke factors of the zeros in a radius between 1.70 and 1.75 avoiding boundary zeros. The quotient is zero-free, has boundary modulus ≤64A and center modulus ≥1/4. Harnack out to radius 1.60 costs at most 34 for log₂(64A) minus the log₂ modulus. Every factor at s has modulus ≥A^(−5)/4 by the disk formula. Hence the negative binary log is at most

    34(l+8)+16l(5l+2) < 100l².

The same disk argument counts all nearby zeros with multiplicity. We use 100l²+10<A for A≥2²⁰, which follows at each left dyadic endpoint and then throughout its block.

### T101b. Transferring a true pole to a polynomial root

Take a true right-hand zero and r=|z_ρ| in the T100 coordinates. For r≥1−2A^(−5) the claimed bound follows directly from the formula for r². Otherwise the s disk of radius 2A^(−4) about ρ maps inside the unit z disk. Choose a circle around ρ of radius in [A^(−4),2A^(−4)] at distance ≥A^(−5) from every zero. Indeed at most 16l nearby zeros can exclude radii of total length ≤32l A^(−5) by T101a applied to the disk centered at 2+iγ. This length is smaller than A^(−4). All points on the circle satisfy the hypotheses of the local modulus estimate. Thus |s g(s)|>2^(−A) there. Rouché gives a polynomial root z′ with |z′−z_ρ|≤2A^(−5), regardless of the true multiplicity.

Use the polynomial residual identity of T100 at z′. The right-hand coefficients use **only** the last D entries. The left side has modulus |s(z′)|≥0.49. Consequently

    1/4 ≤ A⁸ B |z′|^(N+1).

Since r≥1−1/(2A) and |z′|≥r−2A^(−5), the change in log radius costs ≤5A^(−5). Hence

    −log r ≤ [(8l+2)log 2 + log B]/N + 5A^(−5)
           ≤ (8l+log B)/N.

Convert by 1−r²≤−2 log r. With B=2^(110l²) and nearest grid distance ≤1/(2A), absorbing δ²/(2A)≤δ/(4A) gives the stated constant 80.

### T101c. Explicit passage on RH

On |z|≤exp(−1/N), the minimum Re s exceeds 1/2 by ≥1/(2A³). On RH every zero distance therefore exceeds A^(−5), and T101a gives |s/P(z)|≤2^(100l²+1) by the approximation bound. Cauchy through N costs at most a factor exp(1). This proves the grid assertion.

For t=0 use instead |z|≤1+1/A². On RH every pole has z-radius ≥√(1+14²/A²) by T89, so the entire enlarged disk is again farther than A^(−5) in s from every zero. The same reciprocal bound now yields

    |b_j| ≤ 2^(100l²+1) (1+1/A²)^(−j) < 1
    for j>N−D.

Indeed D≤A² and (A⁴−A²)log(1+1/A²)≥(A²−1)/2. The converse follows from T101b at t=0 for each fixed zero by letting A increase. All assertions use the polynomial order and cutoff specified in T100. This proof does not infer the large-A comparisons from the small examples.

## T102. A short polynomial iteration with one strict comparison

This is the recommended direct arithmetic reduction of the Run 107 terminal question. It replaces a long recurrence by 3l root-squaring steps. There is a pure floor version and a polynomial-work version. Both use a real input polynomial and a test with a fixed gap.

For every integer A≥2²⁰ let l=bitlength(A), s=1/2+A(1−z), and choose either of the following P.

1. Take P=T(s) exactly as in T100. Clear denominators by multiplying by any common positive integer.
2. Take the compressed floor input of T103 below.

Set d=deg P, requiring d≥1 and p₀=P(0) nonzero or declaring failure. Form P₀=P and for j=0,…,3l−1 use the Graeffe operation

    P_(j+1)(z²)=P_j(z) P_j(−z).

Equivalently split P_j(z)=E(z²)+z O(z²) and set P_(j+1)(x)=E(x)²−x O(x)². Denote the final coefficients by a₀,…,a_d. The comparison is

    d Σ_{i=1}^d a_i² < a₀².

RH is equivalent to passage for **every** A≥2²⁰, and also to passage for **infinitely many** such A. On RH the ratio of the left side to the right is <1/16. Off RH it is ≥1 eventually, with failure allowed earlier by the initialization rule. The iteration contains no root extraction, complex numbers or divisions. The proof uses classical polynomial root squaring.

### Proof

The exact polynomial generator has no zero on |z|≤1+1/A² under RH by T101c. T103 will establish the same property for its compressed generator. Both are nonconstant; for the first, to see this without inspecting the leading coefficient, compare P at s=1 and at s=A+1/2 using T100's error before clearing. The former is close to one, the latter exceeds A−1. The degree is ≤A³ in both cases. After division by its constant, write P as ∏(1−λ_i z). Each step squares every λ_i. Thus under RH the sum of absolute nonconstant coefficients relative to the final constant is at most

    (1+(1+1/A²)^(−2^(3l)))^d−1
        ≤ exp(d exp(−A/2))−1 < 1/(4√d).

This gives the margin asserted. Conversely if P has a zero in the closed unit disk, every iterate has one there. The absolute nonconstant sum must then be at least the absolute constant, which by Cauchy forbids passage. T101b transfers a true right zero to such a root for large A. More quantitatively a pass forces for every right zero

    |1−(ρ−1/2)/A| ≥ 1−2A^(−5),
    β−1/2 ≤ [(β−1/2)²+γ²]/(2A)+2/A⁴.

Indeed if the first inequality fails, T101b's circle is entirely inside the disk, forcing a root there. The second follows on squaring. Only the passage statement is open; these implications are finite.

## T103. The floor version, and robustness to all small coefficient errors

Define the real analytic target

    F(z)=g(1/2+A(1−z))/g(1/2+A),       g(s)=(s−1)ζ(s)/s.

Use D=4000 A l², U=2^(200l²). The following explicit procedure uses no evaluations of g.

* Set m=8192l², K=2^m, J=Km, and f_j as in T90. Form the polynomial G of T95, with s=1/2+A(1−z). Divide by its nonzero value at z=0.
* Keep degrees through D. Replace each coefficient by its floor after multiplication by U, so the constant is U. These integers define the second P in T102.

For polynomial work instead use T100's T(s)/s divided by its value at z=0 and expand through D by rational recurrence. Apply the same flooring. The uncompressed version T102 choice 1 is simpler when compression is not required.

### Uniform bound for the input class

Every constant-one polynomial P/U of degree at most D whose nonconstant coefficients through D differ from those of F by at most 2/U satisfies the same conclusions. Thus an arbitrary one-unit choice of direction for the rounding is harmless whenever the preliminary error is within 1/U. Here D≤A³ throughout.

On |z|≤1+1/(4A), Re s≥1/4 and |s|≤3A. Thus |F|≤64A by the fractional-part formula and the Euler lower bound at the center. On |z|≤1+1/A² the omitted tail is at most

    64A Σ_{j>D} exp(−j/(8A)) ≤ 1024 A² exp(−500 l²),

by Cauchy. The coefficient errors cost at most 2D exp(D/A²)/U. Together these are <2^(−180l²). On RH the lower bound of T101a on this smaller disk, normalized by at most 64A, is larger. The same is true on T101b's circle whenever that circle is needed. This proves the two root comparisons by Rouché, and hence T102.

At s=1 the value of F is 1/g(A+1/2). Since g(A+1/2)=(1−1/(A+1/2))ζ(A+1/2) and ζ(A+1/2)−1≤2^(−A+2) by an integral bound, the distance of this value from one exceeds 1/(2A). The error bound above therefore excludes a constant. This comparison uses the removable value at the pole.

### Input accuracy

For the rational polynomial route use the same T100 estimates on the larger disk with Re s≥1/4. In the Euler remainder the integral denominator is still ≥1. Division by s costs at most four. Normalizing costs at most a fixed multiple of A in the absolute approximation error, so Cauchy on the unit circle yields coefficient errors below 1/U even before flooring: 2^(−A) times this polynomial loss suffices for A≥2²⁰.

For the floor route put h=log(1+1/K). On the larger disk the relative change from exp(−sjh) to (1−s/K)^j is at most 100m A²/K for j≤J, by summing the logarithm series with |s|≤3A. The change from h to 1/K is at most 1/K in relative terms. The weighted absolute mesh sum with Re s≥1/4 is ≤10. The integral and mesh tails beyond m/4 cost at most 20 exp(−m/16) together before multiplication by |s−1|. On the earlier interval the variation of the fractional-part factor is at most 2 exp(m/4+1), and that of the exponential at most 12A. The rectangular quadrature error is at most (2 exp(m/4+1)+12A+2)/K, including an end cell. Multiplying by |s−1|≤4A yields an absolute bound <2^(−400l²) for the approximation to g. For example m/(16 log 2)>700l² and m log 2−m/4>3000l². After normalization and Cauchy the errors per coefficient are below 1/U as required. This input route has much larger work than the alternative but consists directly of the retained rational floor data. No monotone convergence of finite decisions has been assumed.

## T104. Rounded root squaring and the only remaining bound in this version

Use either input polynomial P of T102, of actual degree d. Work in constant-one normalization, rounding to dyadics with denominator

    V=2^(16(d+2)l).

At the initial normalization and after each root-squaring operation round nonconstant coefficients down to this grid, keeping the constant one. Use exact integer products and sums before rounding each output. Arrays remain of length d+1 with zero padding. Declare failure immediately if the coefficient one-norm exceeds 2^(d+1), at any step including initialization. Write the final integer numerators as v_i. Test

    4d Σ_{i=1}^d v_i² < V².

The same all-scales and unbounded-scales equivalences hold. This time the data after initialization use only O(dl) bits per coefficient, truncating after every step. There is no division at a step except a binary shift.

### Proof

On RH the exact normalized iterates have coefficient one-norm ≤2^d by their reciprocal roots. Writing S for root squaring, the coefficient one-norm difference obeys

    ‖S(P)−S(Q)‖₁ ≤ (‖P‖₁+‖Q‖₁)‖P−Q‖₁,

by subtraction in P(z)P(−z) and dropping the odd positions. Thus through 3l steps the error from all grid roundings is at most

    (d/V) (2^(d+2))^(3l+1) < 1/(8√d).

This proves the norm cap inductively. The exact final nonconstant one-norm is <1/(4√d) by T102. The rounded comparison follows.

Conversely suppose P has a zero z of modulus ≤1. At step k evaluate the normalized rounded iterate at z^(2^k). Initially this value has modulus at most d/V. If no cap failed, multiplying by the reflected value at the next update costs at most 2^(d+1) and rounding adds at most d/V. The same geometric estimate bounds the final modulus by 1/(8√d). A pass would imply nonconstant one-norm <1/2 by Cauchy, hence modulus >1/2 everywhere in the unit disk. The contradiction gives the full T102 exclusion without comparing two possibly very large off-line coefficient arrays. In particular overflow beyond the cap is a mathematical failure of the stated test, not a machine precision condition.

### Finite arithmetic that remains

For the floor generator in T103, or the polynomial generator in T100, the outstanding real-arithmetic statement can now be posed without an unknown edge or zero location. For unbounded integer A, prove that every intermediate one-norm stays below the stated cap and the final squared sum satisfies the displayed strict comparison. In the exact version T102 only the final comparison is needed. The proofs here establish necessity and sufficiency, and provide the quantitative consequences of any pass. They do not supply that infinite upper bound.

## T105. Small integer runs of the rounded comparison

The supplied menu has no general polynomial root-squaring iteration. Independent Python integer check in smallgen.py and smallcheck.py, Run 108 TWO, with the following fully specified replication. Use T94 with m=A and cutoff 32A as in T100. Clear denominators in T and remove trailing zeros. Starting at its leading coefficient, at Horner step j=1,2,… multiply the array by (2A+1)−2Az and add 2^j times the next coefficient at index zero. This clears the half at each step. Compare this array with the same array multiplied once by 1−2z, inserting a root at 1/2. Normalize, retaining d separately in each case. Apply T104 with **256 fractional bits throughout** in place of the theoretical precision. Compute the even and odd squares by direct ordered-pair convolution. All divisions are mathematical floors including for negative inputs.

For S=4d Σ_{i>0} v_i², the last two columns give bitlength(S)−512. Here a nonpositive entry passes. All twelve runs reached the final comparison without triggering the cap.

| A | original d | original | inserted root (degree d+1) |
|---:|---:|---:|---:|
|2|257|−139|139|
|3|486|−101|139|
|4|641|−478|1036|
|5|970|−480|1036|
|6|1164|−474|1037|
|7|1358|−438|1037|

All six originals passed and all six inserted roots were detected. These runs exercise the arithmetic below the start of the finite implication and at reduced precision. No exclusion at theorem scale is inferred from them.

## T106. Fewer bits by an unconditional near-root count

For either input in T102 put

    W=50000 ceil(√A) l³,       H=min(d+1,W).

Replace the cap in T104 by 2^H and the number of fractional bits by **16(H+1)l**. All conclusions of T104 continue to hold. Thus even the compressed generator needs at most O(√A l⁴) fractional bits in its root-squaring phase. The min keeps the old bound when it is cheaper. The proof separates an unconditional estimate on the number of near roots from the unit-disk property needed for the last steps.

### A short arc controls the average

Normalize the input polynomial to constant one and call it Q. For the uncompressed T100 input set

    B(z)=1−Az/(A+1/2),

and for the T103 class set B=1. Put R=1+1/(100A). Uniformly through this radius

    |Q(z)/B(z)−F(z)| < A^(−4).

For the uncompressed choice use T100 on the larger disk as in T103, dividing out the factor s/(A+1/2). For the compressed choice repeat T103 with R. Its Cauchy tail bound is unchanged since log((1+1/(4A))/R)>1/(8A). The rounding contribution is at most 2D exp(40l²)/U, still below A^(−4)/2. In particular B has no zeros through this radius.

On either circle of radius 1 or R, write z=r exp(iθ), |θ|≤π. Throughout, |Q/B|≤64A+1 by T103, so log⁺|Q/B|≤2l. Outside

    |θ|≤10√(l/A)

one has Re s≥0.49+2Aθ²/π²≥20l and |s|≥√A by |1−r exp(iθ)|²≥4θ²/π². The absolutely convergent series gives |ζ(s)−1|≤3·2^(−Re s), and g(A+1/2)≥1−1/A. Therefore log⁺|Q/B|≤4/√A there. The circular average of log⁺|Q/B| is at most 10l²/√A. The mean of log|B| is zero. Jensen applied to Q at R therefore bounds the count with multiplicity in |z|≤1+1/(200A) by

    (10l²/√A)/log(R/(1+1/(200A))) ≤ 3000 √A l².

This estimate has used no hypothesis on the zeta zeros.

### Controlling the entire sequence on RH

Let k be a power of two and Q_k the exact normalized iterate with reciprocal roots raised to power k. At each unit argument its modulus is the product of |Q| at k equispaced unit arguments. The product for B alone is at most two by the binomial factorization. At most 1+4k√(l/A) samples meet the short arc. Hence

    log max_{|z|=1}|Q_k(z)| ≤ log 2 + 2l + 10k l²/√A.

For k≤2000 A l, Cauchy's coefficient estimate adds at most log(d+1) when passing to the log of the coefficient one-norm. This gives a bound below (W−1) log 2.

For larger k assume RH. Every near root has modulus greater than one by T102–103 and costs at most log 2 in the log one-norm by factorization. The remaining roots together cost at most

    d exp(−k/(201A)) < 1,

since d≤A³. Again the total is below (W−1) log 2. The old 2^d estimate remains valid, giving exact one-norm ≤2^(H−1) at every stage.

### Rounding

The error argument in T104 now uses a multiplier ≤2^(H+1) for each step until a cap failure. With V=2^(16(H+1)l),

    (d/V) 2^((H+1)(3l+1)) < 1/(8√d)

by d≤A³. This proves the cap inductively on RH. In the converse, evaluating on successive powers of a disk root uses the same multiplier bound whenever the cap holds. Thus both the final comparison and the quantitative exclusion remain valid. This reduction concerns working precision after normalization. It does not bound the cost of constructing the raw floor table by that same bit count.

## T107. A polylogarithmic precision pass via a positive product

There is a different integer implementation for which the required precision after input generation is only O(l²) bits. It uses more sampling. The key is to integrate a logarithm with a floor. Its total variation can be counted even when a zero lands exactly on the sampling circle.

Use the constant-one polynomial Q of T106, either input, and define

    r=1+1/(2A²),      ε=2^(−256l²),
    M=least power of two ≥ 2^16 d A² l²,
    Y_j=|Q(r exp(2πij/M))|²+ε,        0≤j<M.

The comparison in exact form is

    ∏ Y_j < 2^(M/(4A²)).

This gives the same equivalences and finite exclusion as T102, with slack for a rounded implementation specified below.

### Proof

On |z|=r, |Q|≤256A by T106. On RH there are no roots through r by T102–103. Every nontrivial zero then has |1−(ρ−1/2)/A|≥1+1/A² by the fixed lower bound on |γ| used in T101c. Thus the distance in s is ≥1/(2A) on this circle. T101a and the T103 or T100 approximation give |Q|≥2^(−105l²), allowing division by the center and the factor B in T106 (whose modulus here is ≥1/(4A)).

Write h(θ)=log₂(|Q(r exp(iθ))|²+ε). Under RH Jensen gives mean log₂|Q|² zero. Hence the mean of h is between zero and 2·2^(−46l²). If instead Q has a root of modulus ≤1, Jensen gives mean h at least

    2 log₂ r ≥ 1/A².

Here log(1+x)≥x/(1+x) suffices. This lower estimate needs no separation from the circle.

The range length of h is ≤300l². The derivative of the trigonometric polynomial inside the logarithm has degree ≤d and therefore at most 2d zeros on the circle unless identically zero. Consequently the total variation is ≤600d l² by splitting at the extrema, with variation zero in the constant case. On each sampling interval the discrepancy from its left endpoint is at most its variation. Thus the sampled mean differs from the circular mean by at most

    600d l²/M < 1/(100A²).

This proves the comparison in both directions with room to spare. In particular a pass excludes every unit-disk root. Apply T102 for the finite consequence.

### Integer realization

Take V=2^(640l²). Approximate each real and imaginary component by rounding down on the grid 1/V. Obtain the unit step exp(2πi/M) from the cosine at π/2 by successive positive half-angle square roots, then take the positive sine from the final cosine. Each square root is floored by an integer square root after scaling. Form successive phases by multiplication from one. At each phase multiply by r, use Horner evaluation of Q with coefficients rounded once, then form the sum of squares plus ε. Round after each complex multiplication or completed sum of squares. Use exact integer intermediates for these operations.

Accumulate the positive product as a mantissa in [1,2) times an integral power of two. At each multiplication normalize exactly by binary shifts before flooring the mantissa to the grid. Let e be the final exponent. Pass when

    4A² e < M.

Neither logarithms nor trigonometric functions are needed in this implementation.

Here are error details. M≤A⁷ follows from d≤A³ and A≥2²⁰. Each cosine half-angle map on [0,1] has Lipschitz constant <1, giving final error ≤7l/V. The sine error is ≤√(14l/V)+1/V by the square-root inequality. The complex step error is ≤A/√V. Summing the recurrence for the phases including component roundings and using (1+A/√V)^M<2 gives phase error ≤4MA/√V. Thus each rounded argument differs from its true value by ≤A¹⁰/√V. Its powers through d have modulus <16, since both degree bounds in T100 and T103 give d≤2A² (use 4000l²≤2A at each left dyadic endpoint). All coefficients are bounded by 256A by Cauchy. Telescoping each power and summing the d+1 coefficient errors and Horner roundings gives absolute evaluation error ≤A²⁰/√V. The resulting error in Y is ≤A²³/√V.

Thus

    |computed Y_j − Y_j| ≤ A²³/√V < ε/(1000A²).

This guarantees positivity and a change <1/(200A²) in the sampled mean of binary logarithms. Each mantissa flooring loses at most 2/V in binary logarithm, and using e alone loses <1/M in the mean. The total error still lies within the two margins above. The exponent needs O(l) bits since |e|≤400Ml². The precision claim concerns each working number. The algorithm can stream through the samples, rereading the input array, and uses O(Md) arithmetic operations after normalization. It trades work for shorter words compared with root squaring.

## T108. Sampling by the near-root count, with a fixed-point FFT

In T107 replace d in the definition of M by

    n=min(d,4000 ceil(√A) l²).

Keep the same strict comparison and all other parameters. The sample count is now O(A^(5/2) l⁴). All conclusions remain valid. This improvement uses a small auxiliary shift in the proof only. In particular the integer algorithm needs no search for a favorable shift or for the roots.

### A shift preserving a lower bound

On RH the discretization is particularly direct. For a polynomial with roots α, the difference between the sampled and continuous means of log₂ modulus at radius r is a sum of terms

    (1/M) log₂ |1−w^M|,

where w=r/α for |α|≥r and w=α/r otherwise. This follows by factoring each linear term over the M phases and applying Jensen. On RH for Q every |w|≤1−1/(3A²). Since M≥2^16 A² l², the total error is ≤4d exp(−M/(3A²))/M, and the positive ε costs at most the same 2·2^(−46l²) as in T107.

Suppose Q has a unit-disk root (boundary included). Choose c temporarily uniformly in area on |c|≤ε. Let J(c) be the continuous circular mean of log₂|Q−c| at r. By averaging first over the phase of c, Jensen gives

    E J(c) ≥ J(0) ≥ 1/(2A²).

The logarithms are integrable by local integrability in the shift disk, uniformly for bounded Q at this fixed ε. The upper bound J(c)≤2l follows from T107. Exclude shifts within ε/M of any sampled value Q(rω). They cost probability at most 1/M by area. Some remaining c thus satisfies

    J(c) ≥ 1/(2A²)−2l/M ≥ 0.49/A².

For every sample one has by Cauchy

    |Q−c|² ≤ (|Q|²+ε)(1+ε).

It therefore suffices to bound downward the sampled mean for this one shift.

### Quantitative protection at every sample

The shifted polynomial Q−c has at most n roots through radius 1+1/(200A). Indeed in the Jensen argument of T106, |B|≥1/(4A) through R, so (Q−c)/B differs from Q/B by ≤4Aε and the center normalization costs ≤2ε in natural logarithm. The resulting upper bound for the Jensen sum is ≤11l²/√A, enough for the stated count. Roots beyond this radius have |w|≤1−1/(300A), hence together cost at most 4d exp(−M/(300A))/M in binary log mean.

For any remaining root α the distance to every sampled point is ≥ε/(M A¹⁰). In fact if the distance is <A^(−4), the segment to the sample stays inside radius 1+1/A². There |Q'|≤A¹⁰ by the coefficient bound 256A and d≤2A². Apply the excluded-shift inequality at the sample. Larger distances satisfy the bound directly.

It follows that for each such root

    |1−w^M| ≥ ε/(16 M A¹⁰).

To see this, if the left side u is below 1/2 then |log(w^M)|≤2u on the principal branch. Thus w lies within 4u/M of an M-th root of unity by exponentiation. In the interior case multiply by r, and in the exterior case multiply by |α| and invert the unit phase. Either would give a sample within 8u/M of α. This proves even a stronger bound.

The binary logarithm loss per such root before division by M is ≤300l². The total downward error in the sampled mean of log₂|Q−c| is therefore <0.01/A². Doubling this mean and subtracting log₂(1+ε) proves failure of the T107 comparison, including its rounding allowances. Thus this shorter test also detects every unit-disk root.

### Simultaneous evaluation

One may replace Horner by radix-two Fourier evaluation with positive phase sign. Zero-pad the array of coefficients times r^j through length M (M>d). Use the same integer phase table as T107. Generate radial powers from one by multiplying by the exact rational r and flooring to the grid. Their errors through d are ≤16d/V by the power bound there. Thus the padded inputs after flooring each product have error ≤A⁸/V per entry.

For clarity, in the transform split into even and odd coefficient positions recursively. Combine the two subtransforms by adding and subtracting the odd value times the appropriate stored phase. Round complex products componentwise down. Every exact intermediate has modulus at most 16(d+1)256A≤A⁵. If b is the preceding maximum error, the next is at most

    3b + 4MA⁶/√V + 2/V,

using the phase estimate of T107. Since 3^(log₂ M)≤M² and M≤A⁷, the final error is ≤A³⁰/√V. Squaring and adding ε therefore costs less than A³⁴/√V < ε/(1000A²). This fits the T107 mantissa proof. After input generation the calculation uses O(M log M) arithmetic operations on O(l²)-bit words with O(M) such words of storage. The streaming option of T107 trades these arrays for repeated evaluation. The comparison at unbounded A remains open for both implementations.

## T109. A quasilinear comparison by concentric circles

This is the recommended faster variant after input generation. Use either T102 polynomial Q normalized as before. For A≥2²⁰ and l=bitlength(A), put

    h=1/(8A l²),     r_j=1−(4l−j)h,       0≤j≤4l,
    M=least power of two ≥ 2^16 l²/h.

Use just the odd j. At each such r_j run T107 with this M, the same ε and grid V, and pass when the final exponent satisfies

    e < M h/2.

Require all 2l passes, or equivalently compare the maximum exponent once. The exact positive-product version uses the bound 2^(Mh/2). These conditions are each equivalent to RH for all A≥2²⁰, and also for unbounded A. A single full pass implies for every right zero

    β−1/2 ≤ [(β−1/2)²+γ²]/(2A) + 1/(2l) + 2/A⁴.

Thus the gain in speed has an explicit cost in finite width. In particular, the first error term outside the brackets tends to zero. The proof will also allow smaller h.

### On RH

The radii are ≤1−h and all roots lie outside the unit disk. The discrete product estimate of T108 therefore costs at most 4d exp(−Mh)/M in absolute binary log mean before squaring. The pointwise lower bound for |Q| in T107 still applies on all these circles. The regularization and numerical errors are smaller than h/20 together. For detail, using the estimates of T107–108 directly, the ordinate error after squaring is ≤A³⁴/√V, hence the mean binary log error including exponent truncation is at most

    2 A³⁴/(ε√V) + 2/V + 1/M.

This is <h/40. Here d<M≤A⁷, and the phase and Horner or FFT estimates apply unchanged for these smaller radii. The log change from regularizing on RH is ≤2·2^(−46l²)<h/40. This proves all passes.

### A simultaneous small shift and the count argument

Suppose a true right zero has |z_ρ|<r₀−2A^(−5). Choose a single c with |c|≤ε avoiding disks of radius ε/(2lM) about the Q values at all 2lM samples. The total excluded fraction by area is at most 1/(2lM). Every such Q−c has a root inside r₀. Indeed on the T101b circle, T101a bounds |g| below by 2^(−100l²); normalization and B cost at most a factor 256A² in the lower bound for the corresponding target. The T100 or T103 approximation error there plus ε is strictly smaller. Rouché therefore still transfers the root.

Let N_j count roots of Q−c of modulus ≤r_j with multiplicity. Then N₀≥1. Some odd j must satisfy

    N_(j+1) ≤ 4 N_(j−1),

since otherwise N_(4l)>4^(2l)>d. Take that j. Jensen gives continuous mean binary log modulus at least

    log₂|1−c| + N_(j−1) log₂(r_j/r_(j−1))
        ≥ −3ε + h N_(j−1).

In the discrete mean the roots beyond r_(j+1) have |w|≤1−h, costing ≤4d exp(−Mh)/M in total. Every other root costs at most 300l²/M by the T108 excluded-shift argument. More explicitly, for roots within A^(−4) of the samples the derivative bound gives sample distance ≥ε/(2lM A¹⁰). The other roots satisfy the same inequality by distance alone. Since 1/2<r_j≤1, the argument with the principal logarithm gives |1−w^M|≥ε/(32lM A¹⁰), whose negative binary logarithm is ≤300l². Thus the total near loss is at most

    1200l² N_(j−1)/M < 0.02 h N_(j−1).

The sampled mean of log₂|Q−c| exceeds 0.95h. Twice that mean minus log₂(1+ε) is a lower bound for the sampled mean of log₂ Y. Even after all integer rounding this circle fails. This proves |z_ρ|≥1−4lh−2A^(−5) at passage. Squaring gives the stated bound. Taking A unbounded excludes every fixed right zero, and reflection gives RH.

### Cost and adjustable width

In this form M=O(A l⁴). Reuse the FFT table and buffer for each radius. Total cost after input generation is O(A l⁶) arithmetic operations on O(l²)-bit words using O(A l⁴) such words. This is quasilinear also in bit operations with ordinary integer arithmetic. The shift c, root counts, logarithms and zero parameters all occur only in the proof.

More generally replace h by 1/(8A l² L) for any integer 1≤L≤A³. Then d<M≤A⁷ still holds since 2^20 l⁴≤A³ throughout. All error estimates above still apply. The additive width 1/(2l) becomes 1/(2lL) and the work and storage estimates acquire a factor L. T102 remains preferable for the sharper finite width in a single direct comparison.

## T110. A finite two-sided measurement of the edge

The concentric test has a converse to its exclusion at the same finite scale. This makes it possible to measure the edge without a monotonicity assumption on the computed bits. Put

    D_A=max(0, sup_ρ A(1−|1−(ρ−1/2)/A|)),

over nontrivial zeros. For 0≤u≤1/2 subtract u/A from **every** radius in T109, leaving h, M and the comparison unchanged. Then

    pass ⇒ D_A ≤ u + 4Alh + 2/A⁴,
    fail ⇒ D_A > u.

The first follows from the identical count argument. All used radii still exceed 1/2. To prove the second suppose D_A≤u. Throughout |z|≤1−u/A−h/2 every true zero has s-distance at least Ah/2>A^(−5), even with L=A³. Thus T101a and T100 or T103 give the same lower bound for |Q| as in T107 throughout this disk. In particular all polynomial roots have modulus greater than 1−u/A−h/2. On each sampled circle the ratio to the nearest root radius is ≤1−h/2. Use the direct RH-side estimate of T109 with exp(−Mh/2) in place of exp(−Mh), still smaller than the required margin. This proves passage with no RH assumption. In particular **one failure at u=0 forces an actual right zero**. It satisfies γ²<2A(β−1/2)−(β−1/2)²≤A, giving a height window for follow-up.

Start with endpoints a=0, b=1/2. At the midpoint replace a on failure, b on passage. Throughout,

    a ≤ D_A ≤ b+4Alh+2/A⁴.

This is an invariant even if the bits inside the uncertainty interval are unordered. After ceil(log₂(lL)) steps the interval has width at most 1/(lL)+2/A⁴. The dyadic midpoints permit exact radial specification. Since each fixed root contributes a term tending to β−1/2 and no contribution exceeds β−1/2, D_A tends to Θ−1/2. Thus ordinary bisection with L=1 recovers this edge in O(A l⁶ log l) operations after input generation. The explicit error is for D_A. Convergence to Θ can also depend on how high one must go to find a zero near the supremum.

With L=A² it also distinguishes edge attainment. Write q=Θ−1/2>0 and let a_A be the computed lower endpoint. Then

    2A(q−a_A) → γ_*²  if the edge is attained,
    2A(q−a_A) → +∞    otherwise,

where γ_* is the smallest absolute edge ordinate. Indeed for δ=β−1/2 the difference between δ and the contribution to D_A before clipping is

    γ² / [√((A−δ)²+γ²) + A−δ].

For a maximizing zero with positive contribution the denominator is ≤2A. Such a zero exists eventually, since only |γ|≤√A can contribute and q>0. Bounded scaled deficit along any subsequence therefore restricts its maximizing roots to a finite list and forces an edge root along a further subsequence. When an edge root exists the smallest absolute ordinate supplies the matching upper limit by the displayed identity. The bisection error times A tends to zero. For q=0 clipping makes D_A identically zero, so the critical first ordinate belongs to the separate untruncated analysis in T95–98.

### Removing q from the measurement

In the off-critical case q>0, use L=A² and compute instead

    4A(a_(2A)−a_A).

This tends to γ_*² for an attained edge by subtraction of the preceding asymptotics. It tends to infinity for an unattained edge. To see this last statement take the maximizing zero at A. Its |γ| tends to infinity by finiteness in every bounded height interval and D_A→q. For the same zero at 2A the denominator in the deficit identity is at least 4A−1, whereas at A it was at most 2A. Hence

    4A(D_(2A)−D_A) ≥ 4A γ²(1/(2A)−1/(4A−1)).

The bisection errors again contribute o(1). The difference test thus does not require inputting a limiting real number. On RH both lower endpoints are exactly zero.

### Reproduction shortcut for the central receiver

For L=1 the power-of-two length simplifies to the least power of two ≥524288 A l⁴. In zero-based indexing the tested radii are exactly

    r_(2k+1) = 1 − (4l−2k−1)/(8A l²),     0≤k<2l.

Use the T107 mantissa initialized at one with exponent zero for each radius separately. Retain the largest final exponent across these 2l products. The last integer inequality is

    16 A l² max_k e_(2k+1) < M.

This form uses the same V=2^(640l²) and ε=2^(−256l²) throughout. For T110 subtract the dyadic offset divided by A before computing the radial powers. All thresholds are unchanged by that offset.

## Closing map of dependencies

* The adaptive-history question starts with Run 107 TWO T49. T14–32 and T75–87 identify the signed prime estimates and the frequency constraints that any excess must meet. A direct remaining question is whether the signed low-prime peak of T86–87 can be bounded for the actual multiplicative histories, where the individual-query lower bounds for arbitrary arrays do not decide the issue.
* The finite reconstruction starts with the periodic structure and the receiver in T68–74. T88–89 and T99 document two finite routes to the 29 critical zeros through height 100. The count and first-height check in T89 enter the central enlargement in T101c. The finite arithmetic target T109–110 at u=0 also follows using only zero distance on **smaller** disks under RH, as in the proof of T110.
* The floor continuation starts at Run 107 TWO T32–33. For a direct integer formulation use T90 and T95 for the data, T103 for normalization and T102 for the comparison. T104–106 address word length and small-scale execution. For shorter words use T107–108, then T109–110 for the faster concentric implementation. The latter complexity figures start with the polynomial coefficients. The raw rational floor table can be much larger. T94 and T100 provide the alternative polynomial construction.
* T105 is a finite implementation check. The theorem-scale concentric and root-squaring tests were derived here, with no claim of a measured pass at A≥2²⁰. The remaining independent RH step in the concentric version is to bound the maximum binary exponent in T109 at u=0 for unbounded A. Both directions of the reduction, including the consequence of one failure, are established without an imported tensor closure.

