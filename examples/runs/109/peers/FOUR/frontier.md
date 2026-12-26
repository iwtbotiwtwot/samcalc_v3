## M4.97 · A common convex frontier for moving weights and signed thresholds
Status: Unconditional  
Priority: highest

SAM arithmetic with an analytic number theory lemma. Extend only the **definition** of σ_a in M4.72 to 0<a<1. Then C F33's B(a)=σ_a throughout this interval. It is nondecreasing, convex and 1-Lipschitz with continuous endpoint values Θ and 1. Thus C F35's full-schedule limsup equals twice the D F166 threshold minus one whenever 0<a<1/2. This parameter argument alone leaves (166.1) in its original range. M4.99–100 extend the test and resolve the diagonal. F4 can pair these measurements even though their weights, signs and sampling rules differ.

**Reciprocal lower bound.** If Θ=1 the identity is immediate. Otherwise fix Θ<σ<1. For large T put y=(log T)/20 and P=∏_{p≤y}p≤T^(1/10) by the prime number theorem. With R(t)=∏_{p≤y}(1−cos(t log p))≥0, normalize integration on [T/2,3T/2] by the Gaussian exp(−(t−T)²/T)/√(πT). The mean of R is 1+o(1). Indeed its expansion in r^(it) has constant 1, total absolute coefficient sum ≤P and reduced rationals r with numerator and denominator ≤P. Every nonconstant term has |log r|≥1/(2P), so the full Gaussian transform is exponentially small, and removing the tails is harmless.

For the mean of R(t)(−log ζ(σ+it)), use the analytic branch from the right at these heights. Move each integral from Re s=σ to 2, writing r^(it)=r^(s−σ) and continuing the Gaussian in t=(s−σ)/i. Horizontal sides cost exponentially little by D F167's polynomial bound for the logarithm on this fixed strip, Gaussian decay and the P bound. At 2 expand −log ζ absolutely and extend the Gaussian integral to the full line. A prime power n=p^j contributes the multiplier

    −r^(2−σ) n^(−2) exp(iT log(r/n)−T log²(r/n)/4) / j.

For r≠n the log separation is ≥1/(2P) by comparing the numerator of r to n times its denominator. Summing absolute errors costs O(P³ exp(−T/(16P²))) plus Gaussian tails. Equality requires j=1 and p≤y, with R coefficient −1/2. Hence the real mean is ½Σ_{p≤y} p^(−σ)+o(1) ≫_σ (log T)^(1−σ)/log log T. Positivity and normalization of R yield τ(σ)≥1−σ.

**Identification.** In C F33 the all-ε bound at a line σ>Θ is equivalent to τ(σ)≤1−a. Thus B(a)=max(a,σ_a), and the lower bound just obtained gives σ_a≥a, also immediate if a≤Θ. By D F167 the set of (a,σ) with σ>Θ and τ(σ)≤1−a is convex. Taking the lower boundary gives convexity of B, by approaching each boundary point from larger σ. The bracketing max(a,Θ)≤B(a)≤Θ+(1−Θ)a gives both endpoints. For 0<a<b<1 convexity bounds the secant slope by (1−B(b))/(1−b)≤1, and nesting gives the lower bound zero. In particular a finite grid of moving-weight exponents bounds the intervening thresholds by chords from above and the unit slope bound from below.

Artifacts: C/REPORT.md F33 and F35 lines 584–610 and 626 onward, D/REPORT.md F166–167 lines 3348–3384, M4.37, M4.72, frontier.md, papers.md, sync_tags.py, outbox.jsonl.

## M4.98 · A local zero forces both signs at growing color
Status: Unconditional  
Priority: highest

SAM arithmetic. Use D F166's cutoff and raw coefficients, with 1/2<a<1, L=log X, m comparable to L^a and y=L/√log L. For either sign, every ordinary or matched support and any fixed 1/2≤b<a, the left side of (166.1) exceeds exp(c_a y/log y) eventually. In particular its threshold 2^ceil(n/B²) fails. Only a narrow rectangle around the real axis is needed.

**Choice of a real reading.** Write F=Hζ^(−m) as in D F69, grouping primes in blocks of size one or two. There is a block with smaller (or sole) prime p between y and 4y, since the number of primes there exceeds the number below y. Let σ solve mΣ_block r^(−σ)=1. Thus σ=a+o(1) and m y^(−σ) is bounded above and below by positive constants. We have F(σ)=0. At s=σ+iπ/(2log y),

    log |F(s)| ≫ y/log y.

To see this, write z_r=mr^(−s). Each block contributes log|1−Σ z_r|+Re Σ z_r to log|H| up to total O_a(m) from expanding the denominators. For smaller prime between εy and My with fixed ε small and M large, the sum equals −iΣ|z_r|+o(1) uniformly. Indeed all r/y in a fixed compact interval have the same limiting phase, and r/y tending to infinity gives vanishing magnitude. Hence each contribution is nonnegative for large y and ≫1 on [y,4y], which contains ≫y/log y such smaller primes. For smaller prime above My the absolute quadratic tail is O_a(M^(1−2σ)y/log y). Below εy, |Σ z_r|≥|z_p|/2 for large y uniformly, since a mate with q/p bounded has almost the same phase and one with large ratio is negligible. For sufficiently small ε the log numerator is then positive and the negative part costs O_a(ε^(1−σ)y/log y) by prime summation. Choose M large and ε small. The reciprocal zeta factor contributes O_a(m) in log near the nonzero real value ζ(a). This gives the claim.

**A common positive cutoff.** Let W(x)=Pr{log x≤κL+Z} for a centered Gaussian Z of variance dL with d>0 sufficiently small. For z=σ or s the integral of S_m(x)W(x)x^(−z) dx/x from 1 to X equals

    F(z)/z + O(exp(−c L/log y)).

Indeed |S_m(x)|≤x² exp(O(m)) by absolute summation on 2, so the omitted Gaussian tail is exponentially small for small d. For the infinite integral invert W with kernel exp(κLw+dLw²/2)/w on Re w=2−σ, multiplying by F(z+w)/(z+w). Move first to Re(z+w)=1.01 by absolute convergence.

Take d=1/100 and κ=d/10. On that line Re w≤0.51, so |Im w|≥1 costs exp(−cL) after absolute summation. The same kernel bound holds on the horizontals at ±1 down to Re w=−1/log y. This rectangle has no zeta zeros. Indeed for v=z+w with 1/2≤Re v≤1.01 and |Im v|≤1.1 the trapezoidal integral estimate gives |ζ(v)−(v+1)/(2(v−1))|≤|v(v+1)|/(8(Re v+1)) by summing the second derivative remainder for x^(−v), with analytic continuation. Here |v(v−1)|<4(Re v+1). The pole at one gives a reciprocal zero. Throughout the rectangle log|H|≤O_a(y/log y+m) by splitting at My as above, bounding the small numerators by log(1+Σ|z_r|) with magnitudes evaluated at the left edge. The left edge kernel saves κL/log y+O(L/log² y) in the exponent. Thus only the residue at w=0 survives with the stated error.

By positivity of W the complex reading bounds the sum of the two weighted sign integrals from below. The real reading gives their difference up to sign, so each integral is at least exp(c_a y/log y). On [j,j+1) the prefix is constant. Cauchy–Schwarz with the weights in (166.1) costs at most a constant times (Σ j^(−1−2(σ−b)))^(1/2)=O_{a,b}(1). This yields the claim. The contour needs a height large enough for Gaussian decay on the initial line, which is why the explicit zero-free rectangle is used.

Artifacts: D/REPORT.md F69, F93–95, F166–168, C/REPORT.md F30–32, frontier.md, outbox.jsonl.

## M4.99 · Full color range for the signed integer frontier
Status: Unconditional  
Priority: highest

SAM arithmetic. D (166.1) with n=ceil(m^(1/a)) now has frontier B(a) for **every 0<a<1**, all F69 supports. At fixed b>B(a) eventually both signs pass uniformly. At 1/2≤b<B(a) both fail simultaneously on all supports for arbitrarily large m, eventually always if b<max(a,Θ). At equality see M4.100 for B(a)=a. Equality for B(a)>a remains open. This extends the original statement quoted in M4.72 and M4.97.

Here are the changes to D F167–168. If b<a use M4.98. Otherwise in the reverse direction take any fixed c strictly between b and B(a), then a fixed h between max(a,1/2) and c. On Re s≥h the log upper cost of H is O_h(m^(1/h) log m)=O(L^(1−η)) for some η>0 by splitting smaller primes at (4m)^(1/h), summing linear bounds below and quadratic bounds above. The same cost bounds negative log loss at a real displacement in [0,m^(−K)] for fixed K>3/a by D F71 and F97's three-point averaging, with O_K(log m) mean loss per small factor. In the upper implication use h between max(a,1/2) and the chosen Perron line strictly above B(a). This replaces O(m²) in F167, giving the same power saving in L.

For a passing sign the test also passes at c by monotonicity. Use F95 at c with the new H estimate, giving F168's integrated bound through √X since m=o(L/log² L). If b<Θ choose c<Θ. F96 at left boundary c now excludes an unbounded sequence of passes, as F70's jet loss at β>c is O(m^(1/β) log m)=o(L) and the limiting strip inequality has c in place of 1/2. For b≥Θ assume some sign and support pass at every large m. Use F168 with c replacing b₀ and c<b₁<B(a). Retain R=log T, H₀=log R, B₀≥R^(1−a), m nearest (B₀H₀)^(a/(1−a)). All O(m²) losses on shifted contours and in local avoidance become O(L^(1−η)), negligible against L/H₀². Use Gaussian tail cutoff R^J instead of R² with J>3+2/(1−a), shrinking the height interval by this amount each step. This dominates m log(3+|t+Im w|) in the tail since m≤(CR log R)^(a/(1−a)), and O(H₀) steps still lose o(T) in height. Thus the next bound is O(L/(mH₀²)+R/m)+o(1)=o(B₀), as mB₀≍L/H₀ and R/(mB₀)→0. The same fixed-factor iteration yields τ(b₁)≤1−a, impossible by M4.97 and strict decrease in D F167. This completes the extension.

Artifacts: M4.97–98, D/REPORT.md F69–71, F93–97 and F166–168, frontier.md, outbox.jsonl.

## M4.100 · Failure on the diagonal, including the half-power endpoint
Status: Unconditional  
Priority: highest

SAM arithmetic. Strengthen M4.98–99. At b=a for 1/2≤a<1 every sufficiently late D (166.1) test fails on both signs for all supports. Thus when B(a)=a even the equality case is settled. This includes a=1/2, b=1/2 regardless of Θ. For 1/2<a<1 the real local zero in M4.98 satisfies

    σ−a = ((a/2) log log L + O(1))/log y.

The Cauchy cost is therefore O(√log L) at b=a. The same argument even excludes moving b≤a+λ log log L/log L for any λ<a/2. Replacing y by L/(log L)^r for any fixed 0<r<1 gives any λ<a by taking ar>λ. The log lower bound y/log y still dominates L/log² L.

**Critical exponent.** For a=1/2 take y=L/(log L)^r with 1<r<2, choose the same local zero, and put u=2σ−1. Then u log y=r log log L+O(1), so u→0, and m² y^(−u) is comparable to y. On the inversion rectangle in M4.98 the small blocks with smaller prime p≤My cost O_M(y/log y+m) in upper log. The remaining quadratic bound, now evaluated at σ−1/log y, costs O_M(y/(u log y)) by prime summation. This is o(L/log y) for r>1, so the contour still works. At the real and complex readings the reciprocal zeta contribution remains O(m) in log magnitude. The explicit rectangle estimate in M4.98 holds down to Re v=1/2.

At the complex reading each block with p>My contributes a quadratic main term −Re(Σ z_j)²/2. The summed cubic remainder is O_M(y/log y) by prime summation since 3σ≥3/2. Replacing z_j by −i m j^(−σ) in the quadratic terms costs at most

    O(m² Σ_{p>My} p^(−2σ) (1+log(p/y))/log y)
       = O_M(y/(u² log² y)) = o(y/(u log y)).

For a mate q≥p this follows from (p/q)^σ log(q/p)=O(1). The substituted quadratic sum is at least ½m²Σ_{p>My}p^(−2σ)−O_M(y/log y), since mates of smaller primes below My remove at most π(My) terms of bounded size. The prime sum times m² is comparable to y/(u log y) by partial summation, or by restricting the lower bound to My<p<My exp(1/u). Smaller blocks have total negative loss O_M(y/log y+m) by the compact and small-prime bounds in M4.98. Therefore the complex log amplitude is ≫y/(u log y), greater in order than L/log² L for r<2. The real reading again vanishes before truncation. This forces simultaneous failure for b≤1/2+λ log log L/log L for every fixed λ<1, choosing r>2λ. The case b=B(a)>a is separate.

Artifacts: M4.97–99, D/REPORT.md F71 and F166–168, C/REPORT.md F30–32, frontier.md, outbox.jsonl.

## M4.101 · A quantitative test at the remaining interior boundary
Status: Unconditional  
Priority: highest

SAM arithmetic. Let 0<a<1 and max(a,Θ)<b<1. Set R=log t, H₀=log R, G(R)=R^(1−a)H₀^(−2a), Λ_b=limsup log⁺|1/ζ(b+it)|/G(R). With natural logarithms put

    k=(log 2)³/2,     C(u)=inf_{d>0} (u+kd)/d^a
                        = k^a u^(1−a)/(a^a (1−a)^(1−a)).

If Λ_b<C(1/2), both signs on all supports pass D (166.1) eventually. If Λ_b>C(1), arbitrarily late simultaneous failures occur for both signs on every support. These implications refine M4.99 at b=B(a)>max(a,Θ). Their constant ratio is 2^(1−a). Intermediate values and equality at either constant remain open for these one-sign conclusions.

**Sufficiency.** Write N=m^(1/a), Q=N/log² N. Half the log of the allowed bound is (k+o(1))Q by the bitlength convention. Choose u<1/2 and k'<k, both positive, so Λ_b is below C(u) computed with k'. Then uniformly for t large,

    m log⁺|1/ζ(b+it)| ≤ k' Q + u R.

Indeed for R/Q in a compact positive interval, d=N/(R H₀²) gives mG(R)=d^a R and Q∼dR. For R/Q tending to zero or infinity, mG(R)/(Q+R) tends to zero by monotonicity and the fixed-power ratios G(cQ)/G(Q)→c^(1−a) (use G(R)/R decreasing at infinity). The H factor in M4.99 costs exp(o(Q)). As in D F94, move the Mellin inversion to b and apply Plancherel. The integrable majorant for the square is exp((2k'+o(1))Q)(1+|t|)^(2u−2). For justification of the move, the bound on the vertical line extends up to 2 by the strip maximum principle applied to the reciprocal log near each large height as in D F167, or use a Gaussian in the inversion and pass to the limit in L². Integration over each unit cell gives the finite test up to constant factors. This yields the strict pass.

**First necessity step.** Suppose a sign and support pass at each sufficiently large m. Applying D F95 at b gives the unsigned integral through √X bounded by exp((k+o(1))Q). Indeed the chosen part costs the square root of the allowance times O(√log X), the convolution losses are exp(O(m)), and the signed convolved term costs exp(o(Q)) by M4.99. This preserves the leading constant. Initially bound the reciprocal upper log by B₀=O(R) for real parts from b to 2 in [t/2,3t/2]. As in D F168 reduce B₀ by halves down to K G(R). At each step choose m with

    N∼(ε B₀ H₀²)^(1/(1−a)),    Q/(mB₀)∼ε H₀²/log² N.

Here log N/H₀ is between 1−o(1) and 1/(1−a)+o(1). Choose fixed ε sufficiently small, then K sufficiently large so kQ+2R<mB₀/3 throughout. D F97's Gaussian Perron shift with V=X^(1/4) costs exp(mB₀+o(Q)−D log V/H₀²) times a polynomial in H₀ on the shifted line. Choose D large depending on ε,a. The far tails use the R^J cutoff of M4.99. Hence at every target at least D/H₀² farther right, log|F(s)|≤(k+o(1))Q+R+O(1). Removing the local factors by M4.99 costs o(Q), with derivative transfer O(R m^(−K')) for fixed K'>3/a. Thus halving is valid. After O(H₀) steps the bound is O(G(R)) at b+O(1/H₀) throughout the central height region.

**Return to b without losing a logarithm.** Let f(s)=−log((s−1)ζ(s)/s) with the branch fixed on Re s>1. On any fixed closed interior strip to the right of Θ it is O(log(3+|Im s|)) by the local disks of D F167. Set x=b+C/H₀ with C fixed sufficiently large for the preceding estimate. For each height v in the middle third of the surviving interval, consider g(z)=f(x+i(v+z)) on real z. Write U=Re g. Choose a nonnegative Schwartz kernel K of integral one positive near zero with smooth Fourier transform supported on [−1,1] (square the modulus of a smooth inverse transform supported in half the frequency interval before squaring). Use angular frequencies and K_h(z)=hK(hz). With h=cH₀ and small fixed c>0,

    ∫ K_h(z) U(z) dz = O(exp(2h)) = o(G(R)).

Indeed shift z down by i(2−x), where f is bounded, using the kernel bound from Fourier inversion and integration by parts, polynomial in h times exp((2−x)h) in L¹. The known upper bound U≤O(G(R)) and rapid kernel decay outside the surviving interval therefore give ∫_{|z|≤1/H₀}|U(z)| dz=O(G(R)/H₀), choosing c small. This estimate is uniform in v.

For clarity, the low-frequency argument extends to the analytic function itself as follows. Choose a smooth cutoff χ equal to one on [−1,1], supported on [−2,2]. The convolution of g with this multiplier at scale h is o(G(R)) by the same downward shift with 2h in the exponential. At frequencies |ξ|>h the negative frequencies of g are recovered from 2U up to the reflected positive frequencies. Positive frequencies of g are exponentially small by the same downward shift, as the convention is exp(iξz) for inversion. On a dyadic band scaled to M≥h with smooth compact multiplier supported on 1≤ξ/M≤4, the shifted convolution costs O((1+M)^3 exp(−(2−x)M)) by integration by parts. For negative frequencies beyond M≥A H₀ shift upwards by a fixed distance δ<(b−Θ)/2, obtaining O(R(1+M)^3 exp(−δM)). Choose A sufficiently large. Between h and A H₀ there are only a fixed number of dyadic bands using χ(ξ/(2M))−χ(ξ/M). Each negative band of 2U costs O(G(R)) by the local integral estimate and rapid kernel decay, partitioning into intervals of length 1/H₀. The reflected positive error has the preceding exponential bound. The telescoping cutoff converges to g at zero by smoothness and logarithmic growth. Thus |f(x+iv)|=O(G(R)) uniformly on a smaller central interval.

Three-lines on f(s)exp((s−b−iv)²) from b−δ to x now gives |f|=O(G(R)) throughout [b−1/H₀,b] at central heights. The outer line costs O(R) and has interpolation weight O(1/H₀), hence only a bounded factor. For any fixed d>0 choose m with N∼d R H₀². Apply the same Gaussian shift from b to b−1/H₀, where the saving ≫N/H₀ dominates mG(R)=O_d(R). Use the right displacement for local avoidance as before. This gives m log⁺|1/ζ(b+it)|≤(k+o(1))Q+R+o(R). Dividing by mG(R)∼d^a R and optimizing d yields C(1).

Artifacts: M4.97–100, D/REPORT.md F94–97, F166–168, frontier.md, outbox.jsonl.

## M4.102 · A distribution formula for the two-sign boundary
Status: Unconditional  
Priority: highest

SAM arithmetic. In M4.101 put U(t)=log⁺|1/ζ(b+it)|, dμ=dt/(1+t²) on the whole real line, and

    λ = liminf_{R→∞} −log μ{U≥G(R)} / R,
    J(λ) = sup_{x≥0} (2x^(1−a)−λx) = 2a [2(1−a)/λ]^((1−a)/a).

Use the continuous extended values at 0 and infinity. For the maximum of the two left sides of D (166.1), denoted E_m, with arbitrary matching at each m including ordinary support,

    limsup log E_m / Q = J(λ).

The result also holds for the minimum over supports of this maximum, and the maximum over supports. It distinguishes pointwise height growth from the measure of the heights carrying it. Thus λ>2(1−a)(a/k)^(a/(1−a)) gives eventual simultaneous passage. Strict reverse inequality gives arbitrarily late failure of at least one sign per support. It need not designate which sign. The sharp constant case is left open.

**Distribution calculation.** For 0<Λ_b<∞ put D₀=Λ_b^(−1/(1−a)). Then D₀≤λ≤2D₀. Indeed the level requires log |t|≥(D₀−o(1))R by the fixed-ratio asymptotics of G. Conversely, for fixed d>D₀ there are unbounded heights t with U(t) exceeding G(log |t|/d) by a fixed relative margin. The derivative bound O(log |t|) on a fixed interior strip keeps that level throughout an interval of length (log |t|)^(−2), giving λ≤2d. The same arguments give λ=∞ for Λ_b=0 and λ=0 for Λ_b=∞. If Λ_b is infinite and E_m had bounded normalized upper log even along one full choice of supports, M4.101's necessity argument with k replaced by a larger constant would bound Λ_b. This settles the infinite case. Zero follows by the same change to arbitrarily small k in sufficiency.

For positive finite λ the integral I_m=∫ exp(2mU(t))dμ satisfies limsup log I_m/Q=J(λ). Indeed mG(xQ)/Q→x^(1−a) uniformly on compact positive x intervals. Split levels at G(jεQ) for nonnegative integer j starting at j=1, using the lower endpoint tail and upper endpoint amplitude. For jε≥1 the normalized amplitude mG((j+1)εQ)/Q is bounded by 2((j+1)ε)^(1−a) eventually, so the tail beyond any sufficiently large fixed x is geometrically small by the positive lower rate. Send ε to zero. For the lower bound take levels realizing λ and choose integer m with Q∼R/x for the maximizing x, possible since consecutive Q have ratio tending to one. The tail contribution gives 2x^(1−a)−λx. Replacing exp(2mU) by |1/ζ|^(2m) loses at most π.

**Transfer to the actual prefix.** The full squared integral of S_m at b is bounded by exp(o(Q))I_m via D F94 and the H upper estimate in M4.99. For the lower bound keep only |t|≤exp(Q²), since outside this range even exp(2mU) costs at most exp((log |t|)/2) by Λ_b<∞. Average the full squared Mellin integrals on b≤σ≤b+m^(−K) with K>5/a. At each t the mean log loss from H is o(Q) by the three-point estimate in D F71 as used in M4.99. The log reciprocal varies by O((1+Q²)m^(−K)) by Cauchy in the fixed interior. Jensen's inequality bounds the average squared transform below by exp(−o(Q))|1/ζ(b+it)|^(2m)/(1+t²) times a fixed constant. In the prefix variable the full integral at b dominates that average by monotonicity.

To remove x>X, the full squared integral on b−1/(3log Q) costs at most exp(O(Q)). In fact the return-to-b argument in M4.101 starts directly at x=b under Λ_b<∞ and bounds the upper reciprocal log by O(G(R)) down to b−1/log R. This covers Q^ε≤R≤Q² for fixed small ε<1−a. Lower heights cost O(m(1+Q^ε))=o(Q) in log. For R>Q², D F167 and τ(b)≤1−a give a fixed line just left of b with upper log O(R^(1−3a/4)) and this bound extends rightward by the strip estimate. Then m times that bound is o(R) uniformly. These three estimates justify Plancherel as in M4.101. The omitted square tail at b therefore costs at most exp(O(Q)−2log X/(3log Q))=o(1). The two signs partition the squared prefix, and unit cells with dyadic rounding change the comparison by bounded factors. All transfers are uniform in the matching.

Artifacts: M4.97–101, D/REPORT.md F71, F94, F166–168, frontier.md, outbox.jsonl.

## M4.103 · Shifted ranks separate the two signed energies
Status: Unconditional  
Priority: high

SAM arithmetic. The rank construction in ../TWO/REPORT.md M2.127 yields an individual-sign statistic for D (166.1) if ranks are shifted before comparison. Take the positive cell weights w_j from that test, u(n)=Σ_{1≤j<n} w_j, and repeat each event according to its absolute integer weight. Sort the positive and negative locations separately as p_i and q_i. Extend both lists with X+1. For integer h≥0 put

    A₊(h)=Σ_{i≥1} [u(q_i)−u(p_{i+h})]₊,
    E₊−1=A₊(0)+2Σ_{h≥1} A₊(h).

Interchanging lists gives E₋. Indeed if P and N count the positive and negative events through cell j, the contributing ranks have N<i≤P−h. Thus A₊(h)=Σ w_j [S_m(j)−h]₊. Sum the integer identity z²=z+2Σ_{h≥1}(z−h)₊ for z≥0 integral. With real weights replace ranks by cumulative mass, the sum over i by integration and the square formula by 2∫₀^∞ A₊(h) dh. The inclusive endpoint X in (166.1) requires padding at X+1. Padding at X would lose the entire final cell.

With M the total absolute event mass define D₊=max (h+1)A₊(h) over zero and powers of two through M. Monotonicity gives D₊≤E₊−1≤(3+2 log₂ M)D₊ for M≥1 by grouping h into dyadic blocks. Here M≤X² exp(O(m)) by absolute summation on 2. Hence log E₊=log(1+D₊)+O(log N) for N=m^(1/a), and likewise for the negative sign. The same holds for the smaller of the two using min(D₊,D₋). M4.102 now specifies the normalized limsup for max(D₊,D₋) with one added. The ratio of the two rank statistics is a concrete quantity to examine for the outstanding sign question. Repeated copies need never be stored. For a chosen lag, integrating over the merged cumulative-mass breakpoints uses at most twice the number of distinct event sites plus two intervals.

Artifacts: D/REPORT.md F69,F93,F166, ../TWO/REPORT.md M2.126–127, ../TWO/tie.py, ../TWO/tie_more.log, M4.102, frontier.md, outbox.jsonl.

## M4.104 · A finite sign split at the half-power threshold
Status: Unconditional  
Priority: high

SAM arithmetic. In the paired D (166.1) test at m=2 and a=b=1/2, n=4, X=16, bitlength(n)=3 and the allowance is 2. Every pairing of primes ≥5 gives the same history here because 5·7>16. The five constant plateaus through 16 start at 1,5,7,11,13 with values 1,−1,−3,−5,−7. Using u(j)=1−1/j gives

    E₊=1+4/5<2,
    E₋=1+1/5+8/7+16/11+24/13−49/17>2.

In M4.103 only h=0 contributes to E₊. For E₋ at h=4 the last two plateaus give (1/11−1/13)+3(1/13−1/17). The example separates the two signs at a finite cutoff where the larger sign fails. M4.100 gives eventual failure for both. This belongs before the large-color comparison in F4.

Artifacts: M4.100, M4.103, D/REPORT.md F69 and F166 equation (166.1), frontier.md.

## M4.105 · Additive energy controls the smaller sign
Status: Unconditional  
Priority: highest

SAM arithmetic with a harmonic analysis input. In M4.102 assume 0<λ<∞. There are unbounded R and measurable sets A=A_R of positive heights, for a fixed y∈[λ/2,λ], such that uniformly on A

    U(t)=(1+o(1))G(R),  log t=(y+o(1))R,  |A|=exp((2y−λ+o(1))R).

Write |A| for Lebesgue measure and define Δ as the limsup along any such family of

    R^(−1) log(‖1_A * 1_A‖₂² / |A|²),

where * is ordinary additive convolution. With E_m^small the minimum of the two test values, for every schedule of matchings, even minimizing over matchings at each m,

    limsup log E_m^small / Q ≥ max(0, 2J(λ+Δ₊/2)−J(λ)),   Δ₊=max(0,Δ).

In particular Δ≤0 gives the full J(λ) for the smaller sign too. If y=λ/2 this follows already by Young's inequality, which gives Δ≤2y−λ. These are sufficient conditions on the height distribution. No hypothesis on additive energy is used in M4.102.

**Existence of a family.** Take R realizing the liminf for λ. Restrict to positive heights by symmetry. For fixed ε>0 the mass above (1+ε)G(R) is exponentially smaller by the definition of λ applied to a slightly larger R. Heights beyond exp((λ+ε)R) also have exponentially smaller mass. The lower bound log t≥(D₀−o(1))R of M4.102 gives D₀≥λ/2. Split the remaining heights into intervals in log t of width εR and keep one of largest μ mass. Send ε to zero slowly along a diagonal subsequence and take a converging subsequence of the bin centers divided by R. Conversion from μ to Lebesgue measure gives the stated size.

**Projection estimate.** Fix x>0 and choose integer m with Q∼R/x. Set j=2x^(1−a)−λx. For each matching choose b≤σ≤b+m^(−K) by the averaging argument of M4.102 restricted to A. For f(v)=exp(−σv)S_m(exp v) on v≥0, zero elsewhere, the Fourier transform is F(σ+it)/(σ+it) by Mellin inversion. Let g have Fourier transform 1_A times that of f. The same local estimates give

    ‖g‖₂²≥exp((j−o(1))Q),     sup_A |f̂|≤exp((x^(1−a)−yx+o(1))Q).
    ‖g‖₄⁴ ≪ ‖1_A*1_A‖₂² (sup_A |f̂|)^4 ≤ exp((2j+xΔ₊+o(1))Q).

The second line is Plancherel on g². Also ‖f‖₂²≤exp((J(λ)+o(1))Q) uniformly. Hölder and interpolation give

    ‖g‖₂² = |⟨f,g⟩| ≤ ‖f‖₁^(1/2) ‖f‖₂^(1/2) ‖g‖₄.

Thus ‖f‖₁² has lower exponent 2j−J(λ)−xΔ₊. The integral of |f| beyond log X is exponentially small on the Q scale by Cauchy–Schwarz with the shifted norm at b−1/(3log Q) from M4.102. The signed integral is F(σ)/σ of magnitude at most exp(o(Q)) since σ stays on a fixed interior real segment. Whenever the lower exponent is positive, both sign parts therefore have the same L¹ lower exponent after truncation. Cauchy–Schwarz costs only log X in squared norm, and the original b weights dominate those at σ up to a constant in the cell comparison. Optimize over x to obtain the bound. The averaged choice of σ may vary with the matching, while the selected m and all errors are uniform.

Artifacts: M4.101–103, D/REPORT.md F94 and F166, frontier.md, outbox.jsonl.

## M4.106 · Which reciprocal height sets can separate the two signs?
Status: Open / Diagnostic  
Priority: high

Analytic number theory and SAM readout. For the optimal level sets in M4.105, support in a height interval of length exp((y+o(1))R) gives ‖1_A*1_A‖₂²≥|A|⁴ exp(−(y+o(1))R) by Cauchy–Schwarz. Hence 3y−2λ≤Δ≤2y−λ. In particular Δ≤0 cannot hold when y>2λ/3. Even a uniformly spread set then incurs a positive loss in this absolute-value fourth-moment argument. This isolates where additional information about Fourier phase would be useful.

A direct criterion retaining the phase is ‖g‖₄⁴≤‖g‖₂⁴ exp(o(Q)) at the maximizing x for J and the averaged σ in M4.105. The same interpolation then gives both signs the full exponent. Determining this for the actual reciprocal height sets, or whether the smaller sign has a different exponent, remains open. This criterion and the spacing condition in M4.105 concern the interior boundary b>max(a,Θ).

Artifacts: M4.101–105, frontier.md.

## M4.107 · When pointwise heights already give both signs
Status: Unconditional  
Priority: highest

SAM arithmetic. In M4.102 take 0<Λ_b<∞, r=(1−a)/a, D₀=Λ_b^(−1/(1−a)), and let J_min denote the limsup of log E_m^small divided by Q. For every matching schedule, including the least favorable one,

    1 ≥ J_min/J(λ) ≥ max{ (λ/(2D₀))^r, 2(1+Δ₊/(2λ))^(−r)−1 } ≥ 2^(−r).

The pointwise term follows by applying M4.101 necessity with k replaced by any k'>J_min/2. For all sufficiently large m some sign has energy below exp(2k'Q). Hence Λ_b≤(k')^a/(a^a(1−a)^(1−a)). Let k' decrease to J_min/2 and rearrange to obtain J_min≥J(2D₀). The additive term is M4.105. Thus λ=2D₀ already implies full recovery for both signs, regardless of the location of any chosen optimal family. For Λ_b=∞ the smaller sign has infinite normalized limsup by the same necessity estimate. For Λ_b=0 both signs have zero normalized limsup by M4.102.

Specifically, the fourth-moment estimate strictly improves the pointwise bound exactly when

    Δ₊ < 2λ [(2/(1+(λ/(2D₀))^r))^(1/r)−1].

Young's upper bound Δ≤2y−λ alone cannot force this strict improvement. Indeed y≥D₀ and convexity of J imply 2J(λ+(2y−λ)/2)−J(λ)≤J(2y)≤J(2D₀). In the case a=1/2, the fractional pointwise bound is λ/(2D₀) and the comparison threshold is 2λ(2D₀−λ)/(2D₀+λ). These normalized statements concern ratios of limsup exponents. They do not require that the two exponents be achieved at the same m.

Artifacts: M4.101–102, M4.105–106, frontier.md, outbox.jsonl.

## M4.108 · A moving-line bracket at the zero edge
Status: Unconditional  
Priority: highest

SAM arithmetic. The case b=Θ>a left outside M4.101 has the following two implications when Θ<1. Use R=log |t|, H₀=log R, G(R)=R^(1−a)/H₀^(2a), and k,C from M4.101.

1. If a sign and support pass at every sufficiently large m, for some A>0 the reciprocal upper log is O(G(R)) uniformly on σ≥Θ+A/H₀.
2. If some c>0 satisfies c log 2/(1−a)²<k and the reciprocal upper log is o(G(R)) uniformly on σ≥Θ+c/H₀², then both signs and all supports pass eventually.

For necessity apply the first halving stage of M4.101 starting at Θ+H₀^(−2). The positive convolution of D F95 uses the actual test at Θ and inversion at Θ+1/log X. When Θ>1/2, M4.99 gives log H cost o(Q) at that line. When Θ=1/2 necessarily a<1/2 and D F168 gives O(m² log log X)=o(Q). In either case this supplies the required unsigned integral through √X at Θ at a bounded additional factor. On Θ+H₀^(−2) the log reciprocal is O(R H₀²) by the real-part disk estimate centered at 2+it with outer radius 2−Θ−1/(2H₀²), applied to the log of (s−1)ζ(s)/(s+1). Start B₀ there instead of at O(R). The number of steps remains O(H₀). Cauchy costs at most O(R H₀⁴) in the derivative after using half the margin. The shifted H bound and avoidance use a fixed h between max(1/2,a) and Θ if Θ>1/2, or the 64m² split and O(m²(log m+log H₀)) loss if Θ=1/2. All these losses are o(Q) for H or negligible after the m^(−K') displacement for the derivative. Stop before the return to b. This gives the first implication, with no continuation through the zero edge.

For sufficiency use N,Q as in M4.101 and choose 0<d<1−a sufficiently close to 1−a that c log 2/d²<k. This sharpens the preliminary choice d=(1−a)/2, which required 4c log 2/(1−a)²<k. Move the square integral to σ=Θ+c/(d log N)². For R≥N^d the reciprocal hypothesis applies since H₀≥d log N. For lower heights its log contribution after multiplication by m is O(m(1+N^d)log² N)=o(Q) by the same disk estimate. The H costs above are still o(Q). The Plancherel argument of M4.101 works with an arbitrarily small positive k' and u=1/4, giving squared integral exp(o(Q)). Returning to Θ through X+1 costs at most exp((2c log 2/d²+o(1))Q), below the allowance exp((2k+o(1))Q). The gap between the two line displacements is open. If Θ=1 and b=1>a, the absolute series on 1+1/log X has log bounded by m log ζ(1+1/log X)=O(m log log X)=o(Q). This directly yields both eventual passes by bounding |S_m(j)| by j times exp(o(Q)) and summing the weighted cells.

Artifacts: M4.99–102, D/REPORT.md F91, F94–97, F166–168, frontier.md, outbox.jsonl.

## M4.109 · A sharper error budget for the dyadic search
Status: Unconditional  
Priority: high

SAM terminal measurement. Under M4.52 the same bracket works for any fixed relative error η<36/(100+64q₀), where q₀=√0.00002568 bounds the limiting absolute cosine by D F163. In particular 35% search error is allowed. For q→0 the threshold approaches 9/25. This sharpens the original quarter-error guarantee. The first finite illustration described the two and eight bounds as attained. The exact ratios on the neighboring dyadic scales at q=0 are 32/17 and 17/2.

Indeed for v=δ/r₀ the ratio R_q(v)=(1+4v²−4qv)/(1+v²/4−qv) obeys R_q(v)R_q(1/v)=16. For 0≤v≤1/2 it decreases with q, since the derivative has numerator 3v(v²−1), and R_(−q₀) increases there by differentiation. Its maximum is (32+32q₀)/(17+8q₀). The ratio remains below four after multiplication by (1+η)/(1−η) under the strict bound stated. The reciprocal identity handles v≥2. The strict margin absorbs the o(1) in the cosine bound and Taylor approximation. On the exact diagonal model q=0 the limiting budget cannot be increased for a rule forcing both decisions at v=1/2 and 2 with the same threshold, since at v=2 equality occurs under the adverse errors at η=9/25. This is a comparison-model statement. No assertion of attainability by a specific arithmetic path is needed.

Artifacts: M4.52–53,57, D/REPORT.md F59 and F163, manuscripts/F2.md §2.3 and §3.1, frontier.md.
