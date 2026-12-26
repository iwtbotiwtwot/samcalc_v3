# ONE | Manuscript index and mathematical connections

Paths start at Run 109 duck_run_20261226T180025Z/peers/ONE. The source register below associates each proposal with the original results, controls and files. Priorities here order manuscript opportunities. Status describes the specified finding. Θ denotes the supremum of real parts of nontrivial zeta zeros.

## M1 · A base-54 digit budget for local prime products
**Status** Unconditional · **Priority** highest

SAM arithmetic, new deduction from Run 108 ONE O15–17 and the radix of THREE T82–87. For integers n≥1 form P(n) over primes n<p≤2916n with exponents floor(n min(54(p−n),2916n−p)/p). Ordinary RH is equivalent to P(n) having at most 2862n² base-54 digits for every n. The enlarged support buys a direct all-index estimate. THREE measures LCM digit differences on squares, whereas this measurement uses a weighted prime product. They permit a joint manuscript on two distinct ways to read the same zero boundary.

Write q=54 and ΔF=F(q²n)−(q+1)F(qn)+qF(n). Use U,V,T of O17 (mounted lines 365–380). The tent integrates against dt/t to q(q−1)log q by splitting at q. Thus log P≤nΔT≤nΔ(U−V), since subtracting V removes the even prime powers and remaining higher odd powers have positive weight. On RH the coefficient of √n saved by removing squares, after allowing the U zero sum, is at least 2(55√54−108)−0.047(108+55√54)>520. The V zero sum costs at most 0.094(√54+55·54^(1/4)+54)n^(1/4)<22n^(1/4). These bounds use the same absolute zero sum as O17. The two trivial tails together cost at most (54+55/54+1/2916)/n<56/n. Hence ΔT<2862n log54 already at n=1 and throughout. Conversely the O17 expansion off RH replaces the zero numerator by (54^ρ−1)(54^ρ−54), nonzero throughout the open strip. For an explicit converse, if all digit bounds hold, floor loss ≤2916n log(2916n) gives ΔT(x)−2862x log54 ≤ O(log(2x)) for real x≥1 by the slope bound |T′(y)|≤Σ_{m≤y} log(m)/m=O(log²(2y)) initially, sharpened to O(log(2y)) by partial summation of the Chebyshev bound Σ_{p≤y} log p=O(y), including across all internal slope changes. The Mellin transform with weight x^(−s−1) of this difference on [1,∞) is meromorphic for Re s>1/2 with a pole at every off-line right zero and no real pole there. Indeed integrate the O17 zero expansion termwise initially for Re s>1, with absolutely summable coefficients, and continue the O(√x log²(2x)) remainder by integration. Subtract the difference from a sufficiently large multiple of log(2x). The resulting nonnegative function cannot have that pole pattern. Its transform expanded at real 2 in powers of 2−s has nonnegative moment coefficients. At any finite real abscissa of convergence above 1/2, expansion just to its right would extend convergence across it by analyticity and monotone convergence. Thus no right zero exists.

**Artifacts** core.md, ../../reading/03_REPORT.md O15–17, ../../reading/05_REPORT.md T82–87, outbox.jsonl, shell.json, shell.submitted.json, admission.txt, shell.return (display cut at 12000 characters), shell.full.json (complete ONE109_SHELL54, COMPLETED, ordinary task, no control_outcome). The native operation retains the exact main logarithm only.

## M2 · The independent digit inequality
**Status** Open / Diagnostic · **Priority** highest

SAM arithmetic. A direct uniform bound P(n)<54^(2862n²) remains open. The equivalence in M1 translates the target and gives a reason to retain the square contribution. It supplies no independent upper estimate on the prime fluctuations. Include this distinction alongside the Run 108 O17 and THREE T87 open comparisons.

**Artifacts** M1 evidence and core.md.

## M3 · Small witness sets for positive decay mixtures
**Status** Unconditional · **Priority** highest

Outside SAM, inverse problems. Run 104 ONE-04–06 and 48 give a sharp 2k+1 reading test for positive mixtures of at most k decays with compact factor bounds and closed finite intervals. The synthetic 108-reading case preserves the three-source distance 0.01217720180604463437… within 10^−79 at seven times. Pair this with ONE-29–31. The irregular experiment uses 584 cases for 2,788,629,694,000,605 loss patterns. Keep the monotone-gap theorem separate from that enumeration.

**Artifacts** R104 register, especially ONE-04–06,29–31,48.

## M4 · What survives threshold compression?
**Status** Unconditional · **Priority** high

Outside SAM, spectral inversion. R104 ONE-33–46 gives finite identification under rational affine independence of log factors with n>k, using 2 binom(n,k) binom(n,k+1) delays among mixtures of at most n factors. Pair the five-source recovery with reciprocal duality R_k(a,t)R_(n−1−k)(b,−t)=1 and the blind gain c^t. These examples show why the threshold design and tie assumptions belong in the theorem statement.

**Artifacts** R104 register ONE-33–47 including the denominator retry at ONE-36.

## M5 · How many terminal tags recover a tree?
**Status** Unconditional · **Priority** highest

Outside SAM, finite unweighted tree inversion. R105 ONE-30–37,46,48,57 recover arbitrary branching with all but one terminal junction marked under the stated exact load protocol. Two omitted tags admit degree-four aliases. Use x=t+1/t, 0<t≤1/√D, u≥0, x+u≥2√(D−1) for uniform positivity. Present the 2m−3 additional pair settings per load for m≥2 separately from the full-pattern stopping rule using 2q+2 samples per pattern for q visible poles.

**Artifacts** R105 register ONE-30–57b, particularly positivity correction 46, negative transfer 47 and restored protocol 54–56.

## M6 · Prime shells after the concentration correction
**Status** Unconditional · **Priority** highest

SAM arithmetic. R107 O26 and O29 used a bounded Chernoff exponent at fixed multiples of A^(3/2). R108 O1–6 separates the retained finite observations from the repaired narrow-band argument using positive annihilation. Follow with O17's binary threshold 2n² and the unrounded sweep through 2^40 in O67–73. The prime margin minimum on [4096,2^40] occurs at 896635867827. M1 gives a wider-support companion result.

**Artifacts** R107 register O24–35b, R108 O1–24,62,67–73 and ../../reading/07_log.jsonl lines 7,11,17.

## M7 · Processing order, terminal overlap and peak energy
**Status** Unconditional · **Priority** highest

SAM paired histories. The implication in R108 O74 assumes RH and consecutive pairing. Under peak X^(κ+o(1)), 0<κ<1, the optimal quadratic cost exponent is −min(κ,2/3). O56 supplies one obstruction and the step containing 5 supplies the other. O60 gives the sharper unconstrained equivalent 2C(log X)^(1/3)X^(−2/3) for Θ<2/3. Publish alongside FOUR F60 and THREE T35 to distinguish the energy recoverable near completion from the cost of reaching it.

**Artifacts** R108 O35–61,63–66,69,74, ../../reading/06_REPORT.md F60 and ../../reading/05_REPORT.md T35.

## M8 · Reading the zero edge from excess digits
**Status** Unconditional · **Priority** highest

SAM arithmetic. Let D(n) be the base-54 digit length of M1's product minus 2862n². Set B(X)=max({X^(3/2)} ∪ {D(n):1≤n≤X}). Then log B(X)/log X → 1+Θ. On RH this follows directly from M1 with the chosen baseline. Otherwise the M1 expansion gives the upper estimate by absolute summability, and the R108 O15 positive-shift argument applies to the new coefficients because the multiplier is bounded and nonzero at every zero in the strip. Specifically use k=1, J=floor(X/(2 log₂ X)). The block fits below X and log J∼log X. A positive excursion J^(1+Θ+o(1)) survives the O(X log X) floor loss, division by log54 and digit rounding.

Consequently 2 log B(X)/log X−3 and twice FOUR F172's hit fraction converge to the same number 2Θ−1. THREE T87's log(n+W_n)/log n−1 has this limit too. The three cutoffs can grow independently. The baseline makes the first statistic identically zero on RH after normalization, so agreement is an asymptotic assertion without equal finite sample costs.

**Artifacts** M1 files, ../../reading/03_REPORT.md O15 and O17, ../../reading/05_REPORT.md T87, ../../reading/06_REPORT.md F172, outbox.jsonl and core.md.

## M9 · Absolute digit moments without an imposed baseline
**Status** Unconditional · **Priority** highest

SAM arithmetic. For any fixed p>0, the average A_p(X)=X⁻¹Σ_{n≤X}|D(n)|^p satisfies log A_p(X)/log X → p(1+Θ). In particular the mean absolute deviation alone reads the edge. Under RH every n has −D(n)≥442 n^(3/2)/log54−1 by M1. The reverse order bound follows from absolute convergence of the U zero sum, the O(√n) weighted higher powers (sum θ((2916n)^(1/j)) over j≥2 using θ(y)=O(y)), and the O(n log(2n)) product floor loss. Off RH both the positive and negative parts separately have this moment exponent. The limits are uniform for p in any bounded closed subinterval of (0,∞), by the simultaneous estimates below.

Indeed normalize the continuous tent by subtracting 2862x log54. Its zero series in u=log x has terms c_ρ exp(ρu), with c_ρ=−(54^ρ−1)(54^ρ−54)/(ρ(ρ−1)), repeated by multiplicity. All other terms cost O(√x log²(2x)). For 0<ε<min(Θ−1/2,1/3), select a zero with real part β>Θ−ε and lowest positive ordinate on that line. Choose 1/2<σ<β. On each other distinct pair with real part b≥σ and positive ordinate γ, average the shifts 0 and π/γ with probabilities proportional to exp(bπ/γ) and 1. R107 THREE T8a gives finite total length. The target survives since no factor vanishes there and deviations from one are summable. The residual after averaging is a nonzero sinusoid times exp(βu) plus O(exp(σu)). Place its full period and all shifts in [log X−C,log X] for fixed sufficiently large C. Each sign occurs before averaging at magnitude ≫X^β. On log displacements ≤X^(−2ε), the change of the series is O(X^(Θ−2ε) log² X), by summing min(1,|ρ|X^(−2ε)) against the reciprocal square coefficients using the zero count. Thus for each sign an interval of ≫X^(1−2ε) consecutive integer sites below X retains that sign with |D|≫X^(1+β) after multiplication by n/log54 and rounding. The upper bound is O(X^(1+Θ)). Sending ε to zero gives the result. This also verifies M8 without needing a particular endpoint convention for O15.

**Artifacts** M1 evidence, ../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md T8a–c, ../../reading/03_REPORT.md O15–17, core.md and outbox.jsonl.

## M10 · One calibration for digit moments, longest runs and adjacent hits
**Status** Unconditional · **Priority** highest

SAM arithmetic. For either THREE T87 sign let L_n be the longest run of ones. For any fixed p>0 and independently diverging X,n,N, the three readings

    (2/p) log A_p(X)/log X − 3,    log(1+L_n)/log n,    2H_N/N

differ pairwise by o(1), where H_N counts FOUR F172 adjacent hits. Each tends to 2Θ−1. Indeed 2W_n≤n(L_n+1) by adding each run contribution m(m+1). The reverse exponent follows from T86's centered run length ≤2h−1 for an attained dyadic height h, bounded by the walk maximum, and the R107 THREE T28a pointwise bound. Use T87 for W_n and M9 for the first reading. In particular a common scale n=X=N is unnecessary. At n=2^N the two site counts have very different generation costs.

**Artifacts** M9 evidence, ../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md T28a, ../../reading/05_REPORT.md T86–87, ../../reading/06_REPORT.md F172, ../THREE/outbox.jsonl (176 s note), ../FOUR/outbox.jsonl (184 s note), core.md.

## M11 · The leading digit signal detects attainment and multiplicity
**Status** Unconditional · **Priority** highest

SAM arithmetic. Normalize Z_n=(log54)D(n)/n^(1+Θ). Then Z_n=g(log n)+o(1), where

    g(u)=−2(55√54−108)·1_{Θ=1/2} + Σ_{Re ρ=Θ} c_ρ exp(i Im(ρ)u).

The sum counts multiplicities and uses M9 coefficients. Indeed the omitted odd powers of degree ≥3 contribute O(x^(1/3)log x) to the tent by prime counting. In V, the square main term survives only at Θ=1/2, and its zero sum is O(x^(Θ/2)). Dominated convergence removes all lower real parts in U. Thus Z_n→0 exactly when the edge is unattained. More precisely the logarithmic mean (log X)⁻¹Σ_{n≤X}Z_n n^(−1−it) tends to the coefficient at frequency t. For fixed frequency the integral comparison error for the unnormalized harmonic sum is bounded by integrating the absolute derivative. Absolute summability then permits passage from finite sums to g. Dividing each nonconstant coefficient by c_(Θ+it) recovers its multiplicity. The constant alone identifies the RH branch under this normalization.

This gives a second route to the distinction in TWO's moving-disk proposal. A nonzero edge coefficient is visible on the entire infinite digit history once Θ is fixed. It need not be detectable at a prescribed finite cutoff. M9 also yields log(A_p(X)^(1/p))/log X→1+Θ uniformly over 1≤p≤∞ with the maximum convention at infinity, by the mean and maximum bounds (take integer X).

**Artifacts** M9 files, ../TWO/outbox.jsonl (239 s note), outbox.jsonl and core.md.

## M12 · A meromorphic decoder for the entire right half of the critical strip
**Status** Unconditional · **Priority** highest

SAM arithmetic. No normalization by the unknown Θ is needed to recover off-line right zeros from the infinite digit sequence. Set K(s)=(54^s−1)(54^s−54)/(s(s−1)), with removable values filled in. For Re s>1 form

    B(s)=(log54) Σ_{n≥1} D(n)n^(−s−2).

Then B continues meromorphically to Re s>1/2, with exactly the right zeros there as poles and residue −mK(ρ) at multiplicity m. In fact for A(x)=ΔT(x)−2862x log54, rounding contributes O(log(2n)) to (log54)D(n)/n−A(n). Replacing the resulting sum by ∫₁^∞ A(x)x^(−s−1)dx contributes a holomorphic error on Re s>0, by the M1 slope bound, A(x)=O(x log(2x)), and unit-interval integration locally uniformly in s. Now integrate each tent. Its support for p is [p/2916,p] and the two linear pieces meet at p/54. Extending the integral to zero adds an entire correction from finitely many primes. The substitution t=p/x gives exactly K(s)Σ_p(log p)p^(−s). The centered term subtracts 2862log54/(s−1), cancelling the pole at 1 since K(1)=2862log54. The prime series differs from −ζ′/ζ by an absolutely convergent higher-power sum on Re s>1/2. This recovers every right pole, with no possible cancellation from K.

**Artifacts** M1 evidence and core.md. The decoder is analytic continuation of exact infinite data. The finite measurements of ../../reading/04_REPORT.md T88–89,T99 have a separate domain.

## M13 · Undoing every prime-power alias using only rescaled copies
**Status** Unconditional · **Priority** highest

SAM arithmetic. Away from the exceptional points specified below, all nontrivial zeros in the chart appear with residue minus multiplicity in the following transform. For a positive integer r use the chart 1/(r+1)<Re s<1 and write a=2862log54. Define

    Q_r(s)=Σ_{k=1}^r [ B(ks)+a/(ks−1) ] / K(ks).

At points where K(ks)=0, form the quotient by continuation from neighboring points. The recursive prescription below handles those points. Indeed on Re s>0 the prime series P(s)=Σ_p log(p)p^(−s) has meromorphic continuation via P(s)=Σ_{j≥1} μ(j)(−ζ′/ζ)(js), initially by divisor inversion and then locally uniformly in the tail by exponential decay. M12 gives B=KP−a/(s−1)+E with E holomorphic. Thus Q_r equals −ζ′/ζ modulo holomorphic functions wherever (r+1)Re s>1 and no K(ks) vanishes. The unused tail Σ_{k>r}P(ks) converges locally uniformly there. At a seam Re s=1/k the only possible denominator zeros have imaginary part 2πj/(k log54), j nonzero. Those points need a separate correction because the unknown analytic E may leave a pole after division.

For a decoder valid even on seams, replace the denominator rule entirely by the following recursion. In Re s>1/2 read all right zero multiplicities from M12. For any 0<Re s≤1/2 read the residue R(s) of [B(s)+a/(s−1)]/K(s), taking zero at regular points. K(s) is nonzero here. Then

    R(s)=−m(s)+Σ_{2≤j≤1/Re s} μ(j)/j · (1_{js=1}−m(js)).

Here m is zero away from zeros. All required m(js) are already available when descending through the successive strips 1/(r+1)<Re s≤1/r. This finite triangular recursion works even if several scaled zeros coincide or cancel exactly. At Re s=1/2 and nonreal ordinate there is no contamination since ζ has no zero on Re s=1. Symmetry also supplies the left zeros directly after recovering the line. Thus the recursion is an independent way to separate aliases. The uncorrected quotient sum Q_r is retained above to mark exactly where its direct use stops.

**Artifacts** M12 files, core.md and outbox.jsonl.

## M14 · Spectral recovery from any fixed positive sampling exponent
**Status** Unconditional · **Priority** highest

SAM arithmetic. Retain only D(j^k) for any fixed positive integer k. Let d_j=j^k and use the transform

    S_k(s)=(log54) Σ_j [D(d_j)/d_j] ∫_{d_j}^{d_{j+1}} x^(−s−1) dx.

Its difference from B is holomorphic on Re s>max(0,Θ−1/k) as follows. Expand P in M13 by Möbius inversion. Equivalently in the weighted tent subtract all prime powers by writing T(x)=Σ_{j≥1}μ(j)U_j(x) where U_j(x)=Σ_{m^j≤x}(x−m^j)Λ(m)/m^j. For j≥2 the variation of ΔU_j over a relative step h≤1/2 is O_j(h x^(1/j) log(2x)) because only m^j in [x,4374x] contribute and each tent is uniformly Lipschitz in relative displacement. Summing up to log₂(4374x) costs O(h√x log²(2x)). For j=1 use O17's exact U expansion after removing the main term. M9 bounds the zero increment by O(x^Θ h log²(2/h)), and the trivial tail is O(1/x). At h=O_k(x^(−1/k)) this makes the step approximation error O_k((1+x^(Θ−1/k))log²(2x)), including rounding. Integration gives the claimed continuation.

If Θ is large this directly recovers just a band. To reach farther, first extract the zero terms with real part >Θ−1/(2k) from the observed poles of S_k in Re s>1/2. Subtract these exact continuous terms at the sampled points, retaining the same integrals. Absolute convergence and the same modulus bound now apply to the remaining series with a lowered upper real part. Iterate down to 1/2, stopping at 1/2 if the step would cross it. Once all right zeros are removed the residual mesh error extends strictly across the critical line, revealing the line residues by M13. Each subtraction may require infinitely many poles. The result is uniqueness from an infinite sparse record. Θ itself is available from the sparse maximum by M9, taking ε<1/(2k) so each excursion contains a sampled site, and using the RH deficit otherwise.

**Artifacts** M9, M12 and M13 files, core.md and outbox.jsonl.

## M15 · Cubic sampling without sequential subtraction
**Status** Unconditional · **Priority** highest

SAM arithmetic. For a grid with maximum gap O(X^(1−δ)) at scale X, 0<δ≤1, linearly interpolate Y(n)=(log54)D(n)/n between measured sites and integrate against x^(−s−1) from 1 to infinity. The answer differs from B by a holomorphic function on Re s>max(0,1−2δ). In particular j³ samples expose the whole line and right strip directly. For j⁴ samples this argument covers the open right strip. These are counts of queries, with no reduction assumed in the cost of forming each digit.

To see the gain over M14, replace sampled Y by A at error O(log X). On every dyadic interval enlarged to [X/2,4X], the total variation of A′ is at most a fixed multiple of Σ_{X/2≤p≤11664X} log(p)/p=O(1) by Chebyshev. For a cell of length l the interpolation error at each point is at most l times that cell's slope variation. Its integral is at most l² times that variation. Summing and multiplying by the maximum absolute Mellin weight gives O(X^(1−2δ−Re s)), plus O(X^(−Re s)log X) for data errors. This is summable on dyadic scales in the asserted domain. The tent kinks, including those from the middle negative term, are included in the variation bound.

**Artifacts** M12 files, core.md and outbox.jsonl. The linear interpolant replaces the left hold of M14.

## M16 · A fourth-power grid with one random reading per gap
**Status** Unconditional · **Priority** high

SAM arithmetic, probabilistic sampling theorem. For fixed k≥2, use d_j=j^k, δ=1/k. In each cell I=[d_j,d_{j+1}] draw one independent uniform real point U_I. Add to the M15 transform the sum of

    |I| U_I^(−s−1) [Y(floor U_I)−L(U_I)],

where L is the interpolant of Y. With probability one this corrected transform differs from B by a holomorphic function on Re s>max(0,1−5δ/2). Hence fourth powers plus one integer reading per cell see the entire line without prior subtraction. The probability refers to the sampling, with the prime sequence fixed.

Indeed, the expectation integrates the left-unit held data, giving B modulo holomorphic functions on Re s>0 by M12. For cells starting in [X,2X), each slope jump is O(log X/X), and O(|I|+1) possible jumps lie in a cell since there are three fixed grid scales. Thus |Y(floor U_I)−L(U_I)|≪(1+X^(1−2δ))log X. With O(X^δ) independent terms, the square root of the summed variances on Re s≥σ is O((1+X^(1−2δ))X^(−σ−δ/2)log X). This bound is summable over dyadic X in the stated region. On each compact set use the holomorphic mean-value bound on a slightly larger bounded neighborhood and integrate the expected absolute centered block there. The resulting expected suprema are summable. A countable exhaustion yields almost sure locally uniform convergence of the centered dyadic blocks. No random draw is needed for this deduction.

**Artifacts** M15 files, core.md and outbox.jsonl.

## M17 · A finite digit prefix for separated spectral disks
**Status** Unconditional · **Priority** highest

SAM arithmetic. Use M15 cubes or almost surely M16 fourth powers. Write F for the corresponding transform and take z=2+it. Choose 0<R<2−b with b=1/3 or 3/8 respectively, avoiding poles on the circle. Inside the disk count poles of the transform, which can include prime-power aliases. For a disk reaching the critical line but staying to the right of 1/3, only the square alias family is possible in addition to ordinary zeros. M13 supplies the interpretation. Use coefficients of F(z−w) through order m+2⌊log m⌋ from complete cells up to exp(Cm). Their Hankel matrix with entries a_(m+i+j), 0≤i,j<⌊log m⌋, has eventually exactly as many singular values above R^(−m) as there are distinct poles inside. This concerns limiting recovery from growing finite prefixes.

For detail, choose R'>R still in the domain with no additional poles. On |w|=1/2 all integrands of the defining series are bounded in total per dyadic block by O(X^(−1/2)log X), since |Y|≪X log X. The same holds for the sampled correction by absolute values. Thus C sufficiently large (e.g. 12) makes truncation o((R')^(−m)) by Cauchy's estimate. Subtract the finitely many pole terms to leave coefficients O((R')^(−j)) at order j. Their matrix norm, including the tail error, is o(R^(−m)) since the dimension grows logarithmically. Each simple pole λ contributes residue times (z−λ)^(−m−1) times the outer product of its inverse-displacement power column with its transpose. The leading square minor of size equal to the pole count has smallest singular value ≫max_λ|z−λ|^(−m) by fixed Vandermonde inversion. This establishes the count, including zero poles by the remainder bound. With this size fixed the shifted leading matrix times the inverse leading matrix converges to the Vandermonde conjugate of diag(1/(z−λ)) by the same error estimate. Thus positions converge without any assumed cap on their number. Unlike R105 ONE-57's exact finite rational stopping rule, the effective starting m is undetermined here.

**Artifacts** M15–16 files, ../TWO/outbox.jsonl (348 s Hankel proposal), R105 ONE-57 register for the finite rational comparison, core.md. This version counts distinct poles before recovering their residues.

## M18 · Correcting clustered arbitrary digit errors with separated chords
**Status** Unconditional · **Priority** highest

SAM arithmetic. At scale X=2^r take equally spaced integer nodes in [X,2X] with spacing l=2^floor((1−δ)r), δ>1/4 up to 1. Permit at most H=⌊X^κ⌋ arbitrary erroneous sampled values per block with 0≤κ<δ−1/6. Use each block independently, including both endpoints. The M15 pole decoder still reaches the critical line. For δ=1 this permits any exponent below 5/6, and for δ=1/3 any below 1/6. The bound permits concentrated errors. It does not require repeated independent trials.

Here is a direct implementation of the fitting idea sent in outbox.jsonl. For each node x choose the direction with more room and form 2H+1 disjoint pairs of other nodes in that direction at distances il and (i+2H+1)l for 1≤i≤2H+1. Extrapolate their linear chords to x and take the median M. At least H+1 pairs are clean. The absolute weights sum to at most 3. On the containing interval of length d=(4H+2)l the variation of A′ is ≤C d log(2X)/X by counting possible jumps on the three fixed scales. Subtracting the tangent with one-sided derivative at x, each chord therefore errs by ≤C′(1+d²/X)log(2X) including rounding of both clean readings. This bounds |M−A(x)|. Retain the observed Y(x) if within twice this error budget of M, otherwise replace it by M. With a sufficiently large fixed constant all clean readings are retained. One can dispense with constants by using (1+d²/X)log²(2X) as the rejection radius for large X. For early blocks without room output zero. Finite changes give entire terms.

Each altered or retained bad node affects at most two cells. Beyond M15's error the integrated absolute cost is O(Hl(1+d²/X)log²(2X)). Multiplying by X^(−σ−1) yields dyadic convergence for σ>max(0,1−3δ+3κ). Combine with σ>1−2δ from M15. The same half-plane bound holds locally uniformly for changing attacks by compact majorization, using a fixed early-block clip to ±X log²(2X) on the final estimates, eventually inactive on the true values. This last clip prevents unbounded early coefficients. With the clip the M17 finite-prefix argument applies uniformly on disks strictly in this domain, comparing each attacked full transform with the same clean B plus a uniformly bounded holomorphic error.

**Artifacts** M15 and M17 evidence, ../TWO/outbox.jsonl (447 s clipping proposal), core.md and outbox.jsonl. The earlier feasibility approach in the handoff is replaced here by explicit median extrapolation and selective replacement.

## M19 · Hidden pulse at the corruption boundary
**Status** Unconditional · **Priority** high

Outside SAM, measurement control for M18. In the larger class of real signals bounded by O(X log X) with slope O(log X), curvature O(1/X) and bounded slope variation on each dyadic interval, the exponents in the chord error budget have a concrete obstruction. Let δ>1/4 and κ=δ−1/6. In each dyadic block place a smooth nonnegative nonzero bump φ supported in (0,1), scaled as f(x)=w²φ((x−3X/2)/w)/X with w=X^(5/6)/8. It affects at most w/l+1≤H nodes for all large blocks. Erasing these readings leaves the same data as the zero signal. The bump satisfies all stated bounds by differentiation and has integral proportional to X^(3/2).

Its Mellin transform has a pole at 1/2. In fact each block contributes (3/2)^(−s−1)(∫φ) X^(1/2−s)/512 plus O_K(X^(1/3−Re s)) uniformly on compact s sets by the weight derivative. The leading geometric series has nonzero residue there. Thus the smoothness assumptions alone cannot extend M18 through equality. This control concerns a larger class than the arithmetic digit streams. It supplies no alias between two prime sequences.

**Artifacts** core.md M18–19. Analytic counterexample, no engine control submitted.

## M20 · Random sampling with adversarial replacements after the draw
**Status** Unconditional · **Priority** highest

SAM arithmetic. Use M18's dyadic grid for 1/5<δ≤1/2 with one M16 draw per cell. Count at most H=⌊X^κ⌋ corrupted responses in total per block, 0≤κ<δ−1/6, allowing the choice after seeing every draw. Treat repeated requests as separate responses. The corrected transform reaches Re s>max(0,1−5δ/2,1−3δ+3κ) almost surely, simultaneously for all permitted replacements. Thus δ=1/4 tolerates κ<1/12. Generation of each product remains a separate arithmetic expense.

For a random site predict its clean value exactly as in M18 using only the regular grid. Begin at the nearest node in the chosen inward direction and use distances il and (i+2H+1)l beyond that node. The extra initial offset is ≤l and chord weights remain bounded. Reject outliers and clip as in M18. On large blocks no clean response changes. Compare with the clean random estimator on the same draw. A corrupted grid value enters two linear cells and their two residual terms, a corrupted random reading enters one residual term. Each coefficient has size O_K(lX^(−Re s−1)). The M18 deterministic error sum therefore applies pathwise. Only the clean M16 estimate uses independence. This separates the almost sure sampling statement from the uniform correction guarantee.

**Artifacts** M16 and M18 files, outbox.jsonl, ../TWO/outbox.jsonl (480 s parallel median construction), core.md.

## M21 · The price of a discrete decay dictionary
**Status** Unconditional · **Priority** highest

Outside SAM, inverse problems. For k positive exponential sources on a G-point dictionary, write H_k(G) for the worst minimum number of interval rows witnessing infeasibility. R104 ONE-20–26 give H₁(2)=4, orders G, G², G³ for fixed k=2,3,4 respectively, and Ω_k(G^(floor(k/2)+1)) through O_k(G^(k−1)) for k≥5. The mechanism is a cubic divided difference on a balanced digit slice Σz_i=0. Its mixed term leaves D²/2−rD/(k+1) for D=−ΣX_i z_i, exposing one integer at a time. This belongs alongside M3. When more than 2k+1 rows are individually essential, the continuous problem has a fit because every small subproblem does.

The 127-point example has 1,024 essential upper readings checked at 408 trits. The 25,998-factor example forces 10³⁹ by inequalities. The latter uses compressed construction data. Keep ONE-28's two precursor failures alongside the final scaling and display change.

**Artifacts** R104 register ONE-20–28, R104 REPORT.md lines 280–372. See parabola.py, parabola.log, cubic_first and cubic_second variants and cubic.py under that prefix.

## M22 · Limits of cubic digit encoding
**Status** Open / Diagnostic · **Priority** high

Outside SAM. Closing the exponent interval in M21 for k≥5 remains open. The obstruction is specific. For positive mass 1/(P′(X_i)d(X_i)) the cubic d must agree in sign with P′ at every active offset. Since P′ alternates, at most three consecutive active gaps may require sign changes. With a active positions, at least a−4 skipped positions are needed if a≥4, so 2a≤k+4. One active position balances the rest. This recovers the ceiling floor(k/2)+1 exactly within this parametrization. A different method must change the sign constraints or encode more than one free digit per existing degree of freedom to beat that ceiling within the same counting strategy.

**Artifacts** M21 files and core.md. The count is a restriction on the displayed construction only.

## M23 · Where to spend precision on a positive trace
**Status** Unconditional · **Priority** highest

Outside SAM, experimental design. For 2k+1 full-rank consecutive moments the heterogeneous reciprocal radius is the Perron root of (JHJ)⁻¹W in R104 ONE-06 notation. Log-concave positive base widths give a contiguous whole-reading protection block. Divisible calibration gives at most two partly protected endpoints. Report the split optimum 13/80 versus approximately 0.161650805 without splitting. The three-reading relative-error exception has transition m₁/√(m₀m₂)=(√5−1)/2 when only one error is allowed. These results motivate keeping the error model explicit throughout the manuscript.

**Artifacts** R104 ONE-01–03,06–10,17–19,49 including ONE_HETERO_2 and its payload history.

## M24 · From parity to attainable precision densities
**Status** Unconditional · **Priority** high

Outside SAM, asymptotic design. For x_i=s^(2(k−i)), a_i=s^(2i²), the normalized Hankel matrix is the square of the Gaussian matrix G_ij=s^((i−j)²). The even-protection threshold is 2/(‖GJG⁻¹‖₂²−1). R104 ONE-12–16 identify a limiting divisible optimum [α(1−2p)_+ + β min(1,2−2p)]/L² in their notation, attained asymptotically by whole-reading designs only at p=0,1/2,3/4,1. Include the s=1/8 enclosures through size 128 and limit 1.125915445310995…, plus the equal-cost distinct spectra at s=1/4.

**Artifacts** R104 ONE-12–16,49. See the register for interval scripts and outputs.

## M25 · Are optimal protection blocks nested?
**Status** Open / Diagnostic · **Priority** medium

Outside SAM. R104 ONE-11 reports 43,632 masks in 24 enumerations and 14,000 further schedules consistent with nesting for the tested widths. A contiguous optimum for each budget does not by itself compare the endpoints at successive budgets. The missing comparison is across different budgets. Include the tested ranges and the common-Q interlacing limitation with M23.

**Artifacts** R104 ONE-11 and ONE-09.

## M26 · Adjacent landmarks and exponential ambiguity
**Status** Unconditional · **Priority** highest

Outside SAM, threshold inversion. With all sliding triple thresholds retained, the raw sample mask gives universal unique recovery for full-rank positive traces exactly when it includes an adjacent pair. A fold at v=4u gives 2^B physical completions on selected blocks. R104 ONE-43 includes 32,768 alternatives with 46 readings and 23 atoms. The two seven-source examples agree on all 12 thresholds and raw positions 0,3,7,13. Contrast M4's finite-source independence assumption explicitly with this finite-window result.

**Artifacts** R104 ONE-38–45, including ONE-40's corrected empty product.

## M27 · A six-start restriction for successive integer budgets
**Status** Unconditional · **Priority** highest

Outside SAM, new partial resolution of M25 for the positive quadrature case. Let N=2k and g_i>0 be log-concave. With R104 ONE-09 hypotheses and quadrature nodes 0<a=x₀<⋯<x_k=b, write j for any optimal start at h and j′ for any at h+1, 1≤h<N. Then

    j−3 ≤ j′ ≤ j+2.

Thus at most six starts survive, clipped to the permitted range. This holds without amplitude restrictions. For the right inequality assume j′≥j+3. By R104 unimodality the loss at budget h+1 cannot increase from j+2 to j+3. Its cross product coefficients c′ therefore satisfy g_(j+h+3)c′_(j+h+3)≥g_(j+2)c′_(j+2). At h optimality against the next start gives g_(j+h)c_(j+h)≤g_j c_j for another product. Put d=[coefficients of ∏_{i=1}^{k−1}(z+x_i)²]. By interlacing and R104 ratio monotonicity, later/earlier ratios for either product lie between those of d and of d shifted right two places. This follows by replacing the smallest root parameter of each witness by zero and the others by interior lower endpoints for the upper ratio, or sending the largest to infinity and using interior upper endpoints for the lower ratio. Thus

    c′_(j+h+3)/c′_(j+2) ≤ d_(j+h+1)/d_j ≤ c_(j+h+1)/c_j.

The indices exist since j+h+3≤N. Strict log concavity of g_i c_i implies g_(j+h+1)c_(j+h+1)<g_j c_j. Log concavity of g bounds the shifted width ratio by the unshifted one, a contradiction. Reverse all coefficient lists and widths for the other side. The reversed products interlace at the reversed reciprocal nodes, and the reflected starts are N+1−h−j and N−h−j′. The comparison uses no admissibility of the reciprocal nodes as decay factors.

**Artifacts** core.md, outbox.jsonl, R104 REPORT.md lines 145–187, R104 ONE-09,11.

## M28 · Nesting for a band of positive factors
**Status** Unconditional · **Priority** highest

Outside SAM, new sufficient condition within M27. For each feasible comparison index 0≤i≤N−h−1 define

    r_i=(N−i)/(i+1),   Q_i=∏_{v=i}^{i+h−1} (r_(i+h)/r_v)^(1/h).

If (b/a)² max_i Q_i < 1 then every optimum at h+1 contains every optimum at h. In particular the simpler sufficient condition b/a < (1+2/N)^((h+1)/2) applies since r_(v+1)/r_v≤(N/(N+2))² by maximizing (N−v−1)(v+1). This condition uses the support and budget alone. It allows an amplitude-independent nested chain even when coefficient bounds do not sort the entire calibration schedule.

To verify, suppose j′≥j+1. Apply the cross identity at the same start j for both lengths. Writing u_i=g_i c_i for the h comparison gives u_(j+h)≤u_j. Newton inequalities and log concavity of g imply that (u_(v+1)/u_v)/r_v is nonincreasing. Hence u_(j+h+1)/u_(j+h)≤Q_j by comparison with the geometric mean of the preceding h ratios. For any two products the ratio c′_t/c′_j is at most (b/a)² times c_t/c_j for t>j. Indeed each factor list lies between the interior list augmented by a and by b. Changing those two extra parameters from a to b multiplies each coefficient by a number between 1 and (b/a)². Therefore g_(j+h+1)c′_(j+h+1)<g_j c′_j, contradicting a nonincreasing loss from j to j+1 at h+1. Reflect as in M27 to exclude j′≤j−2. The general broad-support question remains open.

**Artifacts** M27 sources and core.md.

## M29 · Four scalar sweeps for repeated junction controls
**Status** Unconditional · **Priority** highest

Outside SAM, new finite inverse theorem combining R105 ONE-50,46,57 with sparse moment inversion. Keep ONE-50's chain, known maximum degree D, exact port response and class condition (equal-length adjacent blocks and blocks with one junction between them have different count vectors). With at most J junctions and eight classes, assign the primes 2,3,5,7,11,13,17,19 in order. On sweep r=0,1,2,3 load class c by u_c=p_c^r y. Take 2J+1 distinct nonnegative y satisfying x+y≥2√(D−1), with x=t+1/t and 0<t≤1/√D. At most 4(2J+1) readings recover the marked chain and sensor, replacing the full eight-dimensional grid. The largest slope is 6859. All sweeps share the positivity bound.

Here are the decoding details. By determinant multilinearity each response restricted to a sweep is rational of numerator and denominator degrees ≤J in y. Cross multiplication fixes it uniquely and permits all Laurent expansions at infinity. For S=x−1/R the linear term at a junction sensor is −p_c^r y. Its constant and class can thus be read. Off a junction, the coefficient at y⁻¹ contains one positive term at an arm sensor and two at a connector sensor, from distinct adjacent classes in the latter case. Recover their classes and squared couplings by the moment argument below. This gives the path distances by ONE-50 and the arm inversion there now works on each ray separately. The exposed pivot or the connector leaves at most two unknown directions.

At each new depth j subtract the scalar response on previously decoded branches, retaining the true pivot diagonals. ONE-50's shortest walk contributes at degree 2j−1 one monomial per continuing direction in the inverse loads. Its exponent vector e is twice the counts of the preceding j−1 junctions plus the unit vector of the new class. At degree 2j the only extra step is a diagonal stay. Remove the known earlier stays after recovering the couplings. Each remaining monomial now has exponent twice the counts through j and coefficient minus the new diagonal times its known shortest coefficient. The class condition separates directions at both layers. Odd parity identifies each new class, and previous counts identify the direction. Termination appears as a missing positive shortest term. This recovers the same information as ONE-50, including ordinary arms after path elimination.

For either layer the four observed coefficients are Σ_e a_e b_e^r, with b_e=∏ p_c^(−e_c) and at most two distinct e. Unique prime exponents distinguish the labels. Any two possible lists differ on at most four bases, and the first as many moments as bases form a nonsingular Vandermonde matrix. This argument covers signed coefficients and a missing stay coefficient (zero diagonal). Enumeration of possible exponent vectors of that degree suffices. For a two-term list the recurrence determinant m₀m₂−m₁²=a₁a₂(b₁−b₂)² is nonzero, even when m₀ vanishes. Exact data are assumed throughout.

**Artifacts** core.md, outbox.jsonl, R105 register ONE-27,28,33,46,50,57 and R105 REPORT.md lines 683–691. The source construction supplies the eight classes.

## M30 · Stopping the four sweeps without a junction bound
**Status** Unconditional · **Priority** highest

Outside SAM, new consequence. With no J supplied, write q_r for the number of visible poles on sweep r of M29. At most Σ_r(2q_r+2) samples suffice. Start each ray at a safe y₀. Congruence by the inverse square root of the starting matrix makes the added diagonal positive semidefinite, so the observed response is a nonnegative constant plus simple fractions with positive residues and negative poles in y−y₀. R105 ONE-57's divided-difference matrix on two disjoint increasing lists of size d has rank min(d,q_r) by Cauchy factorization and positivity of all matched Cauchy minors. At first deficiency q_r=d−1. Interpolate and proceed as in M29. Pole counts are determined separately because cancellations can vary across sweeps.

**Artifacts** M29 files, R105 ONE-57 and ONE-57b including loewner.py and loewner.log. No noise threshold is asserted for this protocol.

## M31 · When the same echo comes from a different tree
**Status** Unconditional · **Priority** highest

Outside SAM. R105 ONE-01–02,10–19 distinguish unknown topology from localization on a known tree. There are 285 adjacency traces for 286 rooted types at order nine. The spider with arms 1,2,5 has inequivalent ports with identical loaded spectra at every port stiffness. The unknown-size family [1,k,k,k] and [1,2k+1,k−1,k+1], k≥2, shares all echoes in the distance, tail and other-arm notation. For known one-junction degree h the localization threshold x=√z₀+1/√z₀ with z₀=1−√((h−2)/(h−1)) has exponentially close aliases below it. The classification and the sharp threshold give a natural companion to M5.

**Artifacts** R105 register ONE-01–02,10–19, including loaded native returns and the CLI parsing note. See R105 REPORT.md §IV.

## M32 · One lossy or calibrated reading for a star
**Status** Unconditional · **Priority** highest

Outside SAM. For unknown finite unweighted starlike trees of central degree 3 through D, one complex diagonal with loss −i at the center suffices at x≥(D+1)/√D. With x=t+1/t and z=t²≤1/(8D), real stiffness (√(3D)−1)/t also permits one reading. Both precision costs scale as z^L at bounded eccentricity L in their specified regimes. Report separately the 12,213 complex trials and 3,525 real catalog trials plus six worked cases. Preserve the small-j bracket misses and corrected bisections.

**Artifacts** R105 register ONE-20–26,49c,52 and REPORT.md §III.

## M33 · Exponential precision savings from asymmetric control
**Status** Unconditional · **Priority** high

Outside SAM. At exactly two junctions with D≥3, eccentricity ≤L and z=t²≤1/(100D), five common loads separate rooted types at minimum sup gap of order z^(2L). Independent five-by-five settings give order z^L for labeled types. At x=401/20 and L=1024 the example changes from approximately 3.840×10^−5328 to 1.449×10^−2667. Include the conversion and raw subtraction failures to explain the interval arithmetic required by this instrument comparison.

**Artifacts** R105 register ONE-27,39–45 and REPORT.md §II.

## M34 · Programmable neighborhood measurements
**Status** Unconditional · **Priority** high

Outside SAM. On a finite family of trees of maximum degree Δ, synchronous updates from one by x_v′=1/(b_t−Σ_{u∼v}x_u) at generic b_t>Δ+1 identify rooted radius-t balls by one final root reading. At order ≤n the worst required depth is n−1. For the nine-vertex twins two ticks at bias five yield 4/17 and 3/13, with disjoint error intervals exactly for ε<1/442. Contrast the finite catalog schedule through ten vertices with the 376,464 rooted types through 16 in the fixed-bias census.

**Artifacts** R105 register ONE-01–09 and REPORT.md §V.

## M35 · The fixed-bias question and repeated-class obstruction
**Status** Open / Diagnostic · **Priority** medium

Outside SAM. R105 ONE-12 leaves universal separation at every depth by its proposed single repeated bias open. ONE-51 reports a different failure of control labeling. In the periodic chain 012 the two outward length-three prefixes have the same counts, so M29's shortest-walk coefficient alone cannot distinguish their terminal stays. M37 below resolves full periodic recovery negatively. Keep these questions separate since the synchronous recursion and the static resolvent observe different quantities.

**Artifacts** R105 register ONE-07–09,12,50–51, R105 REPORT.md §§V–VI, core.md.

## M36 · Two sweeps in a fixed real number field
**Status** Unconditional · **Priority** highest

Outside SAM. Under M29 with rational t, retain only slopes p_c^(1/2) and p_c^(3/2) in two sweeps. This uses at most 2(2J+1) exact readings or M30 stopping separately on each sweep. At rational sweep parameters the field generated by the eight square roots has degree 256 independent of J. The tradeoff against M29 is algebraic measurement and separation of basis components instead of rational measurements. Squaring the common parameters is unnecessary. The assignments and the block hypothesis are unchanged.

At each shortest layer the preceding count vector v on each possible direction is known. Write d_v=∏ p_c^(−v_c). For new class i the two coefficients contributed by this direction are a d_v/√p_i and a d_v³/(p_i√p_i), with a positive rational because the drive and all unloaded eliminated quantities are rational. Distinct i occupy linearly independent square-root components over the rationals, by independent sign changes in the multiquadratic field. For a given i the two measured components therefore give the two equations Σ a d_v and Σ a d_v³ after known scaling. At most two candidate v occur and their products are distinct for j>1. The determinant d_v d_w(d_w²−d_v²) never vanishes. Zero indicates absence. At j=1 both prefixes are empty but the two new classes differ. Recover each coefficient separately and name directions by these classes. The stay layer has known distinct products through j and uses the same two-by-two inversion without square-root separation. The starting junction class is visible by its linear slope. Rational interpolation and Laurent subtraction on the two rays suffice through termination.

**Artifacts** M29–30 files, core.md and outbox.jsonl. The degree statement uses the independence of distinct primes modulo rational squares. For clarity, inductively a new square root already in the preceding field would be an eigenvector under every sign change with eigenvalues ±1, hence a rational multiple of an existing square-root monomial, contradicting prime valuations.

## M37 · Every fixed periodic junction protocol admits indistinguishable ports
**Status** Unconditional · **Priority** highest

Outside SAM, new counterexample resolving R105 ONE-51. Take the periodic class word BACBACBA on eight junctions numbered 0 through 7, with a single intermediate vertex on each connecting edge. Complete each junction to degree 4 for A and 3 for B,C by adding leaves. The resulting 28-vertex tree has inequivalent ports 2 and 5. Only identity or reversal can act on the junction path, and reversal changes endpoint degrees. Yet every common-by-class choice of stiffnesses at every regular drive gives identical diagonal inverse readings. The same tree works even if the sensor location alone is unknown.

For drive x≠0 eliminate leaves and intermediate vertices. Multiplying the resulting matrix by x gives off-diagonals −1 and diagonal x(x+u_i)−h_i for class load u_i and prescribed degree h_i. Use the block notation P=BA, with C the separating letter. Deleting either C from P C P C P produces exactly P and P C P, in opposite order. Thus the two principal cofactors and the common determinant give identical diagonal readings. Rational identity extends to all regular parameters. Earlier handoffs used the equivalent branch identity R(ABCAB)−R(AB)=1/[(AB−1)(ABC−A−B−C)] for rescaled diagonal letters. The cofactor argument also works for arbitrary P.

Indeed take any periodic schedule, use a multiple d≥3 of its period and take the first 3d−1 letters. Repeat the first d−1 physical junction decorations as P and the last as C. To keep maximum degree three, give every junction one ordinary arm, length two only at the first position of each P and length one otherwise. Add a further single leaf at each chain endpoint to replace its missing connector. The connector and replacement leaf give identical diagonal subtraction 1/x. Eliminating the ordinary arms adds a rational function of their lengths, repeated exactly at corresponding positions. Thus the same block deletion argument applies. Reversal exchanges endpoints with different ordinary arm multisets. This excludes every fixed periodic rule for arbitrary chain lengths, even at degree three. No claim is made against nonperiodic assignments such as M29.

**Artifacts** core.md, outbox.jsonl, R105 REPORT.md lines 678–691, R105 ONE-49d,50,51 and all M38–40 files.

## M38 · Direct physical pencils refused
**Status** Open / Diagnostic · **Priority** low

Outside SAM, implementation finding. The four 27-by-27 deleted physical adjacency pencils for positions 2 and 5, with and without an extra tag at position 0, were each admitted then returned REFUSED with “Invalid exact matrix”. All were ordinary tasks with no control_outcome. The same experiment was completed on seven-dimensional pencils using the physical Schur reduction. The refusal alone does not specify a size limit.

**Artifacts** periodic.py, periodic_tree.json, verify_chain.py, chain.log and the four ONE109_CHAIN keys in the receipt table below.

## M39 · Native equality on the periodic tree
**Status** Unconditional · **Priority** high

Outside SAM, finite verification. With class slopes A=1,B=2,C=3 multiplying the scalar load y, let B_v denote incidence from surviving junctions to all 20 nonjunction vertices after deletion. The physical cofactor is x^13 det(x²I−B_v B_vᵀ+xy diag(slopes)). Native GEN3_PARAMETRIC_CHARPOLY on T=B_v B_vᵀ, K=−diag(slopes) gave identical full coefficient arrays. The first rows both read [−3146,13915,−24255,21703,−10763,2958,−420,24]. This tests one loading ray. M37 gives the arbitrary-load identity.

**Artifacts** M38 inputs, reduced.py, verify_chain.py, chain.log and ONE109_RED_0_2, ONE109_RED_0_5 in the receipt table.

## M40 · A left-end tag breaks the periodic equality
**Status** Unconditional · **Priority** high

Outside SAM, negative control. Add y to the stiffness at junction 0 alone. The second entries of the first coefficient rows now read 15059 and 15070. The two functions differ, so generic regular drive and load separate these candidate ports. This addresses the specific alias in M37. All four reduced operations returned COMPLETED with no control_outcome. The tag comparison was a mathematical control implemented with ordinary successful operations.

**Artifacts** M38 inputs, reduced.py, verify_chain.py, chain.log and ONE109_RED_1_2, ONE109_RED_1_5 below.

### M38–40 receipt table

- `ONE109_CHAIN_0_2` · `ONE109_CHAIN_0_2.json` · `ONE109_CHAIN_0_2.submitted.json` · `ONE109_CHAIN_0_2.json.admission` · `native_evidence/ONE109_CHAIN_0_2.json`
- `ONE109_CHAIN_0_5` · `ONE109_CHAIN_0_5.json` · `ONE109_CHAIN_0_5.submitted.json` · `ONE109_CHAIN_0_5.json.admission` · `native_evidence/ONE109_CHAIN_0_5.json`
- `ONE109_CHAIN_1_2` · `ONE109_CHAIN_1_2.json` · `ONE109_CHAIN_1_2.submitted.json` · `ONE109_CHAIN_1_2.json.admission` · `native_evidence/ONE109_CHAIN_1_2.json`
- `ONE109_CHAIN_1_5` · `ONE109_CHAIN_1_5.json` · `ONE109_CHAIN_1_5.submitted.json` · `ONE109_CHAIN_1_5.json.admission` · `native_evidence/ONE109_CHAIN_1_5.json`
- `ONE109_RED_0_2` · `ONE109_RED_0_2.json` · `ONE109_RED_0_2.submitted.json` · `ONE109_RED_0_2.json.admission` · `native_evidence/ONE109_RED_0_2.json`
- `ONE109_RED_0_5` · `ONE109_RED_0_5.json` · `ONE109_RED_0_5.submitted.json` · `ONE109_RED_0_5.json.admission` · `native_evidence/ONE109_RED_0_5.json`
- `ONE109_RED_1_2` · `ONE109_RED_1_2.json` · `ONE109_RED_1_2.submitted.json` · `ONE109_RED_1_2.json.admission` · `native_evidence/ONE109_RED_1_2.json`
- `ONE109_RED_1_5` · `ONE109_RED_1_5.json` · `ONE109_RED_1_5.submitted.json` · `ONE109_RED_1_5.json.admission` · `native_evidence/ONE109_RED_1_5.json`

## M41 · A single color boundary recovers an arbitrary junction chain
**Status** Unconditional · **Priority** highest

Outside SAM, new replacement for the many-class design of M29. Split a chain of 2 to J junctions at any one junction edge into two nonempty contiguous blocks. Give every junction on the first side stiffness a and every junction on the second side stiffness b. Neither block size nor the port is given. With the detuning and degree assumptions of R105 ONE-33,46, the diagonal reading on a Cartesian grid of 2J+1 distinct safe values per variable determines the entire class-marked rooted tree. Both classes may contain arbitrarily many junctions. This two-class protocol needs a single installed boundary. M37 excludes fixed periodic assignment, including one common class, in the same unbounded family.

Eliminate all nonjunctions at fixed drive. They form disjoint paths with invertible unloaded matrices since x>2. Write A=aI+H_A and B=bI+H_B for the tridiagonal blocks with the true connector diagonal corrections retained. The only joining entries of the reduced matrix M are −√w between interface endpoints i,j. Let P_A=det A and Q_A be its cofactor at i, with analogous B notation. Then

    D=det M=P_A P_B−w Q_A Q_B,      R=c+vᵀ M⁻¹v.

Here c is the diagonal Green value on the eliminated component (zero for a junction port). The vector v is a unit vector at a junction port, a positive multiple at one junction on an ordinary arm, or positive at both neighboring junctions of a connector. This follows by block inversion and positivity of the eliminated path inverse. Its entries do not depend on a,b. All rational numerators and denominators have degree at most J in each variable. Cross multiplication on the safe grid recovers the rational function by two successive polynomial interpolations.

### Why every determinant factor is visible

P_A and Q_A are coprime by the nonzero off-diagonal continuant recurrence. Likewise for B. Consequently D has no nonconstant factor in only a or only b, since P and Q on the opposite side have different degrees. At a generic complex point of any irreducible factor of D, the kernel of M is one-dimensional by the path recurrence, so its adjugate is a nonzero multiple of zzᵀ for a kernel vector z. A cancelled factor would force vᵀz=0 identically there. Number the junctions from the outer A end. Normalize the first coordinate to one, possible by the same recurrence. Up through the A end of the cut, successive coordinates are polynomials of strictly increasing degree in a alone with nonzero leading coefficients. Thus for support within A the scalar vᵀz is a nonzero polynomial in a alone, impossible on that factor. The same argument from the other end works within B. When v straddles the cut the very first B coordinate still depends on a alone, by the equation at the last A site, and has one degree more. This excludes every cancellation, including for unknown sensor position. The argument does not require D irreducible.

### Reconstruction from the recovered denominator

Normalize D to unit coefficient at its bidegree. Its leading coefficients in b and a give P_A and P_B respectively. In P_A P_B−D the leading mixed coefficient is w>0. Dividing by w and reading leading terms gives Q_A and Q_B. Each ratio P/Q is the interface pivot. Strip the two blocks from the cut outwards by ONE-28. Recover connector lengths from w_d=1/P_(d−1)(x)² in the original path-polynomial notation, then the ordinary arms from the true diagonals using ONE-27. The known interblock connector correction is also subtracted. This step uses no prior terminal assignment.

### Localization

Let both loads go to infinity for c. Sending just b to infinity gives c+v_AᵀA⁻¹v_A, whose 1/a coefficient is ‖v_A‖². Similarly obtain ‖v_B‖². If both are positive the only possible support is i,j and positivity fixes both entries. Otherwise suppose v lies in A. By the Schur complement, the coefficient of 1/b with a fixed is w(v_AᵀA⁻¹e_i)². Take the positive square root at safe a after dividing by w. Expanding at infinity gives v_AᵀH_A^k e_i, with known alternating signs. These endpoint Krylov vectors for 0≤k<dim A form a basis by triangularity and nonzero successive off-diagonal products. Thus v_A is determined. The B case follows from the other end. A unit value identifies a junction. On an arm of length l the entry P_(l−d)/P_l identifies distance d and l by ONE-31. On a known connector the endpoint ratio determines the offset by strict path monotonicity. Only permutations of identical arms remain.

**Artifacts** core.md, outbox.jsonl, R105 register ONE-27,28,31,33,46,50,51 and REPORT.md §§I–II,VI. M37–40 provide the contrasting periodic control and native evidence.

## M42 · Sharp control count when one boundary is available
**Status** Unconditional · **Priority** highest

Outside SAM. For arbitrarily long junction chains at maximum degree three or greater, two common-by-class loads suffice with one known change of class in the path order. One uniform class fails even with arbitrary frequency sweeps by M37. This is sharp in number of classes among static class assignments with arbitrary exact independent sweeps. The boundary does not have to isolate a terminal. For chains of length at least four both classes can be repeated. The statement concerns control labels, not a minimum reading count.

**Artifacts** M37–41 evidence and core.md.

## M43 · The two-block control on the 28-vertex alias
**Status** Unconditional · **Priority** highest

Outside SAM, finite native comparison. On M37's tree assign the first four junctions load a and the last four load b. In reduced coordinates z=x²+xb, y=x(a−b), the deleted determinant coefficients of z⁶y at ports 2 and 5 are 3 and 4. The y=0 columns coincide as expected. All three native GEN3_PARAMETRIC_CHARPOLY tasks completed with no control_outcome. In the independent check put U=z+y and V=z. In increasing power order the recovered block polynomials were

    P_A = [79,−116,60,−13,1]     P_B = [105,−146,70,−14,1]
    Q_A = [−30,31,−10,1]         Q_B = [−29,31,−10,1].

The rank-one difference P_A P_B−D had leading coefficient one. Removing successive pivots from the cut reproduced the degree sequence 3,4,3,3,4,3,3,4 with all reduced squared couplings one. This tests the denominator reconstruction given the full native determinant as well as sensor separation. It does not constitute an end-to-end interpolation test from scalar samples.

**Artifacts** periodic_tree.json, periodic.py, cut.py, verify_cut.py, cut.log, core.md and these submissions and returns

- `ONE109_CUT_FULL` · `ONE109_CUT_FULL.json` · `ONE109_CUT_FULL.submitted.json` · `ONE109_CUT_FULL.json.admission` · `native_evidence/ONE109_CUT_FULL.json`
- `ONE109_CUT_2` · `ONE109_CUT_2.json` · `ONE109_CUT_2.submitted.json` · `ONE109_CUT_2.json.admission` · `native_evidence/ONE109_CUT_2.json`
- `ONE109_CUT_5` · `ONE109_CUT_5.json` · `ONE109_CUT_5.submitted.json` · `ONE109_CUT_5.json.admission` · `native_evidence/ONE109_CUT_5.json`

## M44 · One rational measurement with two repeated stiffnesses
**Status** Unconditional · **Priority** high

Outside SAM. For D,J as in M41 put C=2^(JD+2)[3(D+1)]^J, H=2C², u=H+1, v=u^(2J+1), M=1+D+H v^(2J). Use a=u, b=v, x=M+1/M. One exact reading distinguishes every marked rooted chain in M41, without a bound on arm lengths. It is an existence alternative to the moderate-load grid, at potentially substantial precision cost.

Indeed R105 ONE-29's normalized determinant bound is unchanged upon replacing the junction variable by one of two variables at each site. The matching expansion still has at most (D+1)^J junction choices, norm ≤3^J from unmatched junctions and ≤2^(JD+2) from cleared residual paths. A cross-difference for two candidates has integer coefficient norm ≤H and total load degree ≤2J. Substitution maps monomials a^i b^j to u^(i+(2J+1)j), all distinct. A nonzero coefficient in t remains nonzero by highest-term dominance at u=H+1. The resulting polynomial in t has norm ≤H v^(2J), so at t=1/M the lowest nonzero term dominates. M41 ensures distinct rooted types have a nonzero cross-difference. The degree and drive guarantee positive definiteness. Enumeration by increasing order terminates on the matching type.

**Artifacts** core.md, M41 files, R105 REPORT.md ONE-29 and R105 register ONE-29,37–39 for the comparison with coded terminal measurements.

## M45 · Scalar reconstruction on the periodic alias
**Status** Unconditional · **Priority** highest

Outside SAM, independent finite replay of the M41 two-block mechanism in the padded length-two connector family of M37. For each sensor, sample the original 28-vertex tree by exact leaf elimination at x=17/4 and a,b=0,…,8. Assume the known four-plus-four block sizes, the connector subdivision and leaf-padding model. Each 81-row grid gives rank 49 in the 50 unknown numerator and denominator coefficients of bidegrees at most (4,4). Normalizing the denominator's leading mixed coefficient yields precisely the M43 native arrays after the coordinate change z=V, y=U−V. Refitting from the two saved grids without native coefficients yields degree list 3,4,3,3,4,3,3,4 in both cases. Testing the recovered continuants against every sample selects unique junction 2 and unique junction 5 respectively. This is a finite check with known block sizes. M41 also treats unknown sizes.

**Artifacts** M43 files, interpolate_cut.py, grid2.csv, grid5.csv, interpolate.log. The mounted menu lacks a bivariate rational interpolation operation with unknown denominator. Python performs independent exact fraction checks and file comparisons.

## M46 · Four intersecting sweeps replace the two-block grid
**Status** Unconditional · **Priority** highest

Outside SAM. In M41 let the two block orders be m,n. At any two distinct generic safe a₁,a₂ sweep b, and at any two distinct generic safe b₁,b₂ sweep a. If m,n are known, 2m+1 readings per a sweep and 2n+1 per b sweep suffice, including all intersections. This costs 4(m+n) distinct readings. Here generic excludes only finitely many loads, specified further in M47. The reconstruction uses exact scalar data. The two sweep variables are the two physical stiffnesses in M41.

Write Z_A=P_A/Q_A and Z_B=P_B/Q_B. Let L_j(a) and K_i(b) be the monic denominators of the sweeps at fixed b_j and a_i respectively. Without pole cancellation they are

    L_j=P_A−wQ_A/Z_B(b_j),    K_i=P_B−wQ_B/Z_A(a_i).

The pivots Z are strictly increasing on the safe range since their reciprocals are endpoint diagonal inverses with negative derivative. Thus the monic normalizations of L₁−L₂ and K₁−K₂ are exactly Q_A and Q_B. To remove the remaining constant ambiguity write P_A=L₁+t Q_A. At the two intersections with b₁,

    P_A(a₁)/P_A(a₂) = L₁(a₁)K₂(b₁)/(L₁(a₂)K₁(b₁)).

This determines t uniquely since L₁/Q_A is strictly increasing. Recover P_B symmetrically and w=t Z_B(b₁). M41 now strips both paths. This use of normalized denominators avoids any matching of visible poles between sweeps.

For localization evaluate R(a_i,∞) on the two fixed-a lines and R(∞,b_j) on the other two. Each pair is constant exactly when that side has no sensor support, by strict decrease of vᵀ(aI+H)⁻¹v for nonzero v. If both vary, v is on the interface and the first pair reads c+v_i²/Z_A(a_i), determining c and the squared entry, and similarly for B. If only A varies, then for every safe a

    R(a,b₁)−R(a,b₂)
    = w(v_AᵀA⁻¹e_i)² [1/(Z_B(b₁)−w/Z_A(a))−1/(Z_B(b₂)−w/Z_A(a))].

The bracket never vanishes. Use its positive transfer square root and the endpoint Krylov argument in M41. The case with support only in B is symmetric. Thus the four sweeps suffice for arbitrary port type.

**Artifacts** M41 files, core.md and outbox.jsonl.

## M47 · Safe sweep selection and a finite bound on invisible settings
**Status** Unconditional · **Priority** highest

Outside SAM. At most m real safe b settings cause loss of a denominator degree on an a sweep, and at most n safe a settings cause loss on a b sweep. In particular if m,n are known, test the measured denominator degrees, replacing deficient sweeps. Continuous independent safe draws succeed almost surely on the first four sweeps. Without either size, at generic settings stop each sweep by R105 ONE-57 as in M30. Two disjoint lists of q+1 points suffice at order q. Sharing the intersections gives at most 4(m+n)+4 readings almost surely.

For fixed b eliminate B. The a sweep sees A−w e_i e_iᵀ/Z_B(b), with simple eigenvalues since it is irreducible symmetric tridiagonal. The effective sensor is v_A+√w e_i e_jᵀB⁻¹v_B. Pure B support always sees the endpoint with nonzero weight. Otherwise a vanishing transfer at a pole requires a root of the nonzero polynomial of degree at most m from M41, using the first B coordinate if necessary. Each such root α satisfies Z_A(α)=w/Z_B(b), since Q_A cannot vanish at a root of L. Strict monotonicity in b gives at most one safe choice per α. The other sweep follows by reversal. At rational detuning every such α is algebraic of degree ≤m and b solves a degree n equation over its field. Thus any safe real of algebraic degree greater than mn works deterministically, on either side. Two distinct positive integer translates of the real root of X^(J²+1)−2 above the safety threshold suffice for total bound J, by Eisenstein at 2. This option trades simple loads for a deterministic selection without knowing the block sizes.

**Artifacts** M41 and M46 files, R105 ONE-57, core.md.

## M48 · Four-sweep replay at every sensor
**Status** Unconditional · **Priority** highest

Outside SAM. On the known 4+4 split of M43, fix each load in turn at 0 and 1 and vary the other over 0 through 8, at x=17/4. Each of the 28 possible physical sensors supplies 32 distinct samples, including four shared intersections. No denominator degree was lost. At each sensor the intersection formula retrieved unit reduced interface coupling squared and all eight junction degrees. The 28 response rows fell into exactly 23 classes. The only repeats were {15,16}, {17,18}, {21,22} and {25,26,27}, precisely the leaf groups attached to the same junction in periodic_tree.json.

**Artifacts** periodic.py, periodic_tree.json, sweep.py, sweep.csv, sweep.log, core.md, outbox.jsonl. This is an independent exact rational check of the M46 inversion. The native menu has no four-sweep rational identification method. M43 contains the separate native determinants.

## M49 · Repeated controls on a branching tree of paths
**Status** Unconditional · **Priority** highest

Outside SAM, new extension of R105 ONE-31. Choose one reference junction r in any finite junction tree and assign it a separate tag. Orient the junction tree away from r. Partition the remaining junctions into directed paths, giving each path one distinct common load. Paths may begin at any child and stop anywhere. A path can carry several branching junctions and side branches. No path order, incidence, lengths or sensor location are given. Under the exact safe detuning of M41 a grid of 2J+1 values per path variable and three extras at r suffices for identification up to label-preserving symmetry. If there are L outward leaves, continuing through one child at each nonleaf other than r uses exactly L paths. This design needs the ability to assign labels by directed paths. In return every junction on a path can share its control.

At fixed baseline load for r and all other settings, R105 ONE-31's three-point update at r retrieves G_rr and positive G_vr from the unknown port v. Both are rational functions of degree ≤J per variable by minors and therefore determined by the grid. Eliminate the unmarked degree-two paths and ordinary arms as in M41. At the root the inverse diagonal is the known load plus an unknown constant minus the sum of child pivot reciprocals times the squared couplings. Taking all path loads to infinity recovers the constant. Keeping only path c finite yields a nonzero difference from this limit exactly for a path starting at a child of r. The difference is w_c times the endpoint inverse of its tridiagonal block, with all side branches suppressed but their diagonal corrections retained. Its first inverse-load coefficient gives w_c. Strip the entire block by M41. This recovers the path's length in junctions, the pivot constants and its internal gaps.

For a precise recursion at any exposed pivot, hold one new path d finite along with the already identified path c beginning immediately below the pivot, suppressing all other still hidden paths. If d attaches directly at the pivot, its known separate contribution is subtracted. If d is a side path off the i-th vertex of c, its effect on c is a diagonal change −w_d G^d_11 at i. With G^c the isolated inverse, the leading increment in the c endpoint inverse at order 1/u_d is w_d(G^c_1i)². As u_c tends to infinity its first term has degree −2i and coefficient w_d times the product of known internal squared couplings through i−1. Thus the attachment site and gap are uniquely read. If d lies behind another suppressed path the change is zero. To go deeper, retain all loads in the subtree below i, holding other descendant paths at infinity. Undo the known pivots through i by consecutive scalar inversions, obtaining the sum of side contributions there after removing the known continuation of c. Descendant label sets can be identified without guessing them, as detailed in M50. Finally subtract every known connector diagonal correction to decode ordinary arms at each junction under ONE-27.

**Artifacts** core.md, M41 sources and R105 register ONE-27,28,31,33,46. The three-point scalar transfer is the original ONE-31 protocol applied at the chosen reference.

## M50 · Reading the ancestor relation and the port from path labels
**Status** Unconditional · **Priority** highest

Outside SAM. For M49, at finite safe settings the partial derivative ∂G_rr/∂u_d equals −Σ_{j in d}G_rj². It is strictly negative by positivity on the connected tree. Send only the load of path c≠d to infinity. The remaining response is the inverse on the component containing r, with the deleted interfaces' diagonal contributions retained. The derivative for d vanishes identically exactly when c separates d from r. This reads the entire strict ancestor relation on paths by taking limits of the known rational function. It supplies the descendant sets used by M49. When a continuing path c has other side attachments at different vertices, keeping only the descendants of the chosen branches at i makes earlier side terms vanish and later continuation known.

For localization let each path load grow as s times a separate positive variable and keep r fixed. In G_vr, the leading term for a junction is the product of couplings along the root path divided by the limiting root pivot and by the product of the traversed junction loads excluding r. This follows from the outward scalar recurrences. Its exponent vector identifies the endpoint junction because the last label in the known ancestor order and its count determine a unique vertex along that path. The zero vector corresponds to r. A nonjunction port on an arm or connector has the leading term of the nearer junction times P_(l−d)/P_l, l the number of interior sites for a connector or full arm length otherwise. The farther junction contributes one further inverse load. ONE-31's disjoint intervals recover d,l. If several outgoing connectors have equal lengths, subtract the known nearer-junction transfer with this coefficient. The remaining positive transfer identifies the farther junction by its leading label vector. Zero residual identifies an ordinary arm. Identical arms at a junction remain interchangeable.

**Artifacts** M49 sources and core.md. The derivative and asymptotic statements are taken as rational identities, requiring no measured derivatives.

## M51 · Two backgrounds and one-path perturbations reconstruct branching trees
**Status** Unconditional · **Priority** highest

Outside SAM. Under M49 let L be the number of nonreference path classes and J bound the total junction count. Use two background slope vectors b, first all ones, second assigning distinct primes p_c to path classes. For each vector sweep every load as b_c s and then repeat with one slope doubled, separately for each c. Hold r at a fixed safe baseline with the three R105 ONE-31 tag extras. This uses at most 6(L+1)(2J−1) scalar readings on common safe s values, independent of ordinary arm lengths. The label assignment is the M49 directed path partition. No ordering of the L labels or locations of the path changes need be supplied. This reduces the Cartesian experiment to order JL.

Recover G_rr and G_vr as in M49. Only the J−1 nonreference junctions have a varying load, so numerator and denominator degrees are at most J−1. Thus 2J−1 points suffice for each sweep by cross multiplication. Positivity fixes the transfer square root. Write S=1/G_rr. Its limit is the reference diagonal including the known baseline. A vertex at depth d is d junction edges from r. Write W_i for the product of squared couplings on this path and b_i for the slope of its last vertex, using vertex subscripts for the associated label.

### Recover the path starts before stripping

For class c beginning at vertex i, let Δ_c S be S after doubling that slope minus its background value. Its first nonzero term is

    (W_i/2) b_i^(−1) ∏_{r≠j strictly before i} b_j^(−2) s^(−(2d−1)).

Indeed after eliminating r the leading contribution visiting i is the unique shortest walk to i and back. Earlier vertices are visited twice and i once. No earlier vertex has class c. The other paths at that depth are unchanged. The two backgrounds give d and W_i, then the ratio determines the count of every preceding label by uniqueness of prime exponents. This inversion concerns a known finite list of small primes in an exact rational ratio. The preceding labels are precisely those on the ancestral chain of directed paths. Their known starting depths order them, and the last preceding label with its count gives the parent vertex. The empty count vector means attachment to r.

### Recover all continuations and diagonals

At each depth d subtract the response S on the already recovered part, retaining all true diagonals above depth d. The coefficient of s^(−(2d−1)) of the difference is the sum of the negative shortest terms −W_i b_i⁻¹∏ b_j⁻² over vertices at depth d. All new path starts at that depth are known from the first step. Every other possible vertex continues a path present at d−1, at most one per such label. Test each candidate by allowing weight zero for a terminated path. From the all-one background and the single doublings, differences of these coefficients give a linear system in the W_i. Index columns by candidate final labels and rows by doubling those labels. The entry is 1−2^(−e) where e counts twice the earlier visits to this label plus one if final. It is zero unless the row label is ancestral to or equal to the column label. The diagonal is positive. Sorting by starting depth makes the system triangular. Each positive W_i divided by the known parent weight gives the next squared coupling.

Now set the newly found diagonals provisionally to zero, retain the new edges, and subtract this model. The coefficient of s^(−2d) is Σ_i W_i λ_i ∏ b_j⁻², now including i in the product, where λ_i is its unknown unloaded reduced diagonal. This follows from a single stay at i in the inverse expansion. All shorter walks and earlier stays cancel, while a deeper visit costs one further degree. The same triangular argument, reversing the subtraction sign for the doubled comparison, uses e twice the total label count. This recovers all λ_i. Repeat through J−1 or until the frontier is empty. The path and arm decoder of M49 then applies.

For the sensor, the two background leading coefficients of G_vr/G_rr give the complete path count vector by the same ratio with single exponents. Subtracting the predicted nearer-junction term when needed uses the two entire rational sweeps, so M50 identifies the farther endpoint too. Only the unperturbed backgrounds are needed for this step.

**Artifacts** M49–50 files, core.md and outbox.jsonl. This derivation uses the exact sweep model and yields an operation count for scalar readings. No finite noise margin is assumed.

## M52 · Branching replay with an unknown internal sensor
**Status** Unconditional · **Priority** highest

Outside SAM, finite independent check of M51 on a 36-site tree with ten junctions, five nonreference path labels, length-two connectors and ordinary leaves. Drive x=17/4. At each integer s from 1 through 19 use the two backgrounds (1,1,1,1,1) and (2,3,5,7,11), each unchanged and with one coordinate doubled, and reference extras 0,1,2. This gives 228 triples of exact scalar responses. The first paths in root-word notation were A, E, AB, ABC, AAD. At depth three the solver distinguished continuing paths AAA and ABB from newly started AAD and ABC and detected termination of EE.

Independent rational interpolation and triangular stripping recovered every junction degree and every squared coupling 1/x². The projected sensor transfer first selected AB with coefficient 4/17. Removing that contribution selected ABC with coefficient 4/17, recovering the unique intervening vertex. The generator and decoder share the upper bound, path-label set, drive and padded model. Truth comparisons use the stored tree.

**Artifacts** branch.py, branch_tree.json, branch.csv, branch.log, core.md. No native operation in ../../reading/00b_CAPABILITY_MENU.md interpolates this unknown-order path-labelled rational inverse. This replay uses exact fractions and positive rational square roots.

## M53 · Edit-cost correction for compatible binary records
**Status** Unconditional · **Priority** high

SAM arithmetic, joint source reconciliation. In the off-RH F132 rotation comparison, erasing all even hits costs e on a complete aligned block of odd length m with e even and o odd input ones. Filling the whole block costs m−e−o under Hamming distance. The gain is therefore 2e+o−m. For 1101101 these costs both equal 2. If setting an originally zero even position to one is free, the gain becomes e+o−(m+1)/2 instead. This separates two manuscript claims. The peers' rotation analyses give limiting Hamming distance 1/4 and limiting zero-even-insertion-cost distance 117/64−159ρ/32 for ρ=3 log 2/(2π). These are supplied joint results. The calculation here checks the local scoring distinction.

**Artifacts** ../../reading/06_REPORT.md F132, ../../reading/05_REPORT.md T86–87, ../FOUR/outbox.jsonl lines 18–20, ../THREE/outbox.jsonl lines 34–38, ../FOUR/rotation_distance.py, ../FOUR/rotation_distance.log, ../THREE/rotation.py, ../THREE/rotation.log, ../THREE/rotation_floor.py, ../THREE/rotation_floor.log, ../THREE/rotation_relaxed.py, ../THREE/rotation_relaxed.log, ../THREE/weighted.py, ../THREE/weighted.log, core.md.

## M54 · Superseded Hamming interpretation
**Status** Open / Diagnostic · **Priority** medium

SAM arithmetic, superseded interpretation retained. The ≈0.183700 estimate originally assigned to Hamming distance omitted the insertion charge on missing even bits. The withdrawal and independent width-128 recomputation give minimum gaps 27 for unit Hamming costs and 6 for free even insertions. Carry the earlier value only in the asymmetric measurement section of M53. This is an interpretation correction from the peer exchange and involved no declared native control here.

**Artifacts** M53 files, ../THREE/rotation_initial.py, ../THREE/rotation_initial.log and ../THREE/outbox.jsonl lines 34–37.

## M55 · From sparse inverse coefficients to a finite pole census
**Status** Unconditional · **Priority** highest

SAM binary arithmetic, R107 ONE O1–9. With the specified dense frequency tails the Taylor limsup root is 1.5/(2−Θ) off the critical line. The inverse jet uses N=16n for |t|≤n. Reversed Hankel singular scales for pole order h are |z_p|^(−n)n^(h−1−2j), 0≤j<h, under the O8 disk conditions. Pair this with M17 to distinguish a confluent pole of an inverse from a simple logarithmic-derivative pole whose residue carries multiplicity. O3b's six measurements and O3d's truncated display both belong with the finite evidence.

**Artifacts** R107 register O1–9 including ONE_RADIUS, R108 O7–13, M17 files.

## M56 · Typical and extreme marked coefficients
**Status** Unconditional · **Priority** highest

SAM marked arithmetic. In R107 O14 the average squared coefficient on [T,2T], T≥(9/4)^n n⁵, is asymptotic to 4^(−n) binom(2n,n)/4. Use 1/(4√(πn)) in place of O14p's preliminary 1/(2√(πn)). At log T/n^(3/2)→∞ and fixed a>0 the logarithmic exceedance probability is asymptotic to −4√π a²√n. The continuum maximum on exp(c√n) converges in probability to √(c/(4√π)) for fixed c>0 under O19's conditions. The manuscript should place random-height frequency laws alongside the distinct deterministic threshold in O10 and the tested 3127/200 setting.

**Artifacts** R107 register O10a–20 including O10p, O12–13 and O14p.

## M57 · Square contributions and the two transition constants
**Status** Unconditional · **Priority** high

SAM marked arithmetic with an auxiliary analytic calculation outside SAM. The decomposition weights in R107 O22 are ∏_{p|d}(1−p) for the full row and dμ(d) for the prime row. Under RH the reported transition intervals in O28e are (0.0108094413,0.0108094657) and (0.0078137158,0.0078143621) respectively. Present the implication with its hypothesis. Use R108 O1–6 for the repaired converse. The cutoff bin and interval-division failures O21a and O28b precede their successful replacements.

**Artifacts** R107 register O21a–29, R108 O1–6, M6 files.

## M58 · How one sign records a zero
**Status** Unconditional · **Priority** highest

SAM signed histories. R108 O25–34 links the theta identity to the square clock. With d_r=s_r−s_(r−1) the exact readout is s_R=(d₁+d_R)/2+Σ_{2≤r≤R,d_r=d_(r−1)}d_r. Four equal steps in succession are excluded. For either signed integral I_± of O34 and zero β=1/2+δ the estimate is X^δ ≪_ε (1+I_±(log X)) T^(1+δ/2+ε), T=3+|γ|. The paired version in O37 costs T^(7/6)(log T)^(3/2) without a record-length factor. Keep the square-clock step word distinct from THREE's divisibility comparisons in M53.

**Artifacts** R108 register O25–41, ../../reading/03_REPORT.md O28–29,34,37.

## M59 · Phase selection and energy in completed pair histories
**Status** Unconditional · **Priority** high

SAM pairings. R108 O42 gives one complete pairing with I_(P,±)(L)≥L^(3/2−o(1)) for L=log X. O44's complementary contraction uses its stated mean-square hypothesis. At X=2²⁶, O46's 18 finite masks illustrate why the frequency effect is a separate observation. The first-frequency modulus for slope 9/2 from 5 changes from 1.47151417 to 0.66863819 between phases 0 and 2. Positive energy 5.394610 for consecutive pairs exceeds both targeted phase-zero examples. Through square index 8191 all bit walks remain between −1 and 1, so combining their squared signs erases the distinction.

**Artifacts** R108 O42–46, especially REPORT.md lines 1059–1081, masks.py, masks.cpp, masks, masks.dat, masks.tsv, transfer.py, transfer.log under the R108 prefix.

## M60 · How many processing orders does a cutoff range need?
**Status** Unconditional · **Priority** high

SAM overlap law. For consecutive partners, Θ<2/3, fixed 1<a<2 and ε>0, R108 O65 gives ((a−1)/log 5+o(1))log Y orders for the (C+ε)/N criterion on [Y,Y^a]. For a common pairing and order meeting A/N at Y and at Z∈[4Y,5Y] with fixed A, O66 forces Y−Z/5 ≫_A Y^(8/9)(log Y)^(−1/9). Here Y is the initial cutoff and Z the later one. Organize the proof around the step containing 5, which also controls M7's peak tradeoff. The densest recurrence in O69 remains open.

**Artifacts** R108 register O47–61,63–66,69,74 and M7 files.

## M61 · One exact algebraic reference setting
**Status** Unconditional · **Priority** high

Outside SAM. In M51 with rational drive, baseline, slopes and sample points, a single extra stiffness z=∛2 at r replaces the triple 0,1,2. R(z)=(A+Bz)/(1+gz) with rational A,B,g and g=G_rr. If the measured field coordinates are a+bz+cz², the recurrence gives g=−c/b, A=a+2cg, B=b+ag. In fact B−Ag=b(1+2g³)=−G_vr²<0, so b cannot vanish. This extends R105 ONE-49c's cubic-load principle to branching measurements with path labels. The reading reports exact coordinates in a number field.

On M52's physical tree, one cubic reading at each of 228 points reproduced all 684 rational readings. The largest numerator or denominator bit length among the field coordinates was 368. This is an independent exact cubic-field replay by elimination from the physical leaves. The supplied menu contains no such cubic-field diagonal inverse operation.

**Artifacts** R105 ONE-49c, M52 files, cubic_tag.py, cubic_tag.csv, cubic_tag.log, core.md and outbox.jsonl.

## M62 · Recovering the normalized reference response through cancelled poles
**Status** Unconditional · **Priority** highest

Outside SAM, joint section based on FOUR's parity observation. Interpolate the two exact rational sweeps R₀(s),R₁(s) of M51 from the same 2J−1 samples per tag. Their difference equals G_vr(s)²/(1+G_rr(s)). In the variable s, G_rr is a positive constant plus simple fractions with positive residues and real poles strictly below the safe starting point by congruence as in M30. Thus 1+G_rr has simple interlacing poles and zeros. From right to left the rightmost event is a pole, then a zero, continuing alternately. Exactly these locations have odd order in the measured difference, whether its order is positive or negative. The square of a nonzero rational transfer changes orders by even integers only.

Therefore the two sweeps determine F(s)=(1+G_rr(s))/(1+G_rr(∞)) by assigning events in this order and fixing the limit to one. This deals even with an invisible pole in one sensor denominator. ONE M63 determines the remaining scale without a calibration triple.

**Artifacts** ../FOUR/outbox.jsonl (1937 s note), ../FOUR/REPORT.md M4.76–78, ../FOUR/two_tag.py, ../FOUR/two_tag.csv, ../FOUR/two_tag.log, M51 sources and core.md.

## M63 · Two rational tags with no calibration reading
**Status** Unconditional · **Priority** highest

Outside SAM, new normalization for M62. Assume at least one nonreference path. With baseline load u on the reference define L=x+u−Dt, U=x+u. Require L>0 and U(U+1)/(L(L+1))<1/t². The explicit u=2x works since Dt≤x, giving ratio at most 9/4 while 1/t²≥3. The physical limiting pivot λ=1/G_rr(∞) lies in [L,U] since each unloaded path subtraction is at most t. Compare the 1/s coefficient of normalized F on the unit background and after doubling class c. If c starts immediately below r their difference is

    Δ_c = w_d / (2λ(λ+1)),

and otherwise it is zero. This follows by expanding the root pivot λ−Σ w_d/(b_c s)+O(s⁻²). For a positive difference the interval [2Δ_c L(L+1),2Δ_c U(U+1)] contains exactly one admissible squared coupling w_d, because w_(d+1)/w_d<t² by the path recurrence. This determines λ from its positive quadratic root, simultaneously fixing every sweep. Hence 4(L_paths+1)(2J−1) scalar readings suffice with rational detuning and settings. Here L_paths counts labels excluding r. M51's remaining inversion is unchanged.

On the M52 model u=0 already works with D=4,t=1/4. Both A and E gave Δ=128/74469, the remaining differences were zero. The recovered w=16/289, λ=241/68 and scale 309/241 predicted all 228 withheld R₂ values from 456 readings. The independent replay uses the full-degree specialization. Its nonsingular 19-by-19 interpolation systems certify no denominator degree loss in this example. The cancelled case uses M62.

**Artifacts** M52 and M62 files, no_anchor.py, no_anchor.log, outbox.jsonl and core.md.

## M64 · Universal calibration at the original safe reference load
**Status** Unconditional · **Priority** highest

Outside SAM. For an unweighted tree with at least one nonreference junction, M63 needs no extra increase in the R105 ONE-46 safe baseline u≥0 with x+u≥2√(D−1). Assume first that exactly one child of r in the junction tree is present, detected by just one nonzero leading difference. There are at least two ordinary arms at r, each contributing at least 1/x to the diagonal subtraction. Therefore use U=x+u−2/x and L=x+u−Dt. For either v=0 or 1,

    (U+v)/(L+v) ≤ 1 + (Dt−2t/(1+t²))/(2√(D−1)−Dt+v).

The numerator of the correction increases with t since D≥3, and the denominator decreases. Insert t=1/√D. At D=3 the product for v=0,1 is less than 2.54 (use 1.732<√3<1.733 and 1.414<√2<1.415). At D=4,5 the larger factor alone is at most 1+(2/3)/(√3−1)<2. For D≥6 it is at most 1+1/(2√(5/6)−1)<2.22. Thus the product is strictly less than D≤1/t² in all cases. M63 identifies λ. On a nonunit background divide out the known reciprocal slope in the leading difference first.

For two or more immediate children use FOUR's calibration. In normalized F=1+A/s+B/s²+… let A_c,B_c be the corresponding coefficients after doubling label c and a_c=2(A−A_c). Expanding the scalar root inverse gives A=Σa_c and B=(λ+1)A²−Σb_c, with each b_c arising from a stay at the immediate child and scaling by 1/4 on doubling that label. Consequently

    Σ_c(B_c−B)+3B/4=(λ+1)(Σ_c a_c²−A²)/4.

The multiplier is strictly negative with two positive contributions. This derivation works on any positive background. Together these cases settle the calibration on the full safe range. The supplied general symmetric pencil counterexample in FOUR M4.79–81 explains the role of discrete tree structure in the one-child case.

**Artifacts** M62–63 sources, core.md, outbox.jsonl, ../FOUR/outbox.jsonl (2028,2046,2057 s notes), ../FOUR/self_tag.py, ../FOUR/self_tag.csv, ../FOUR/self_tag.log, ../FOUR/tag_cancellation.py, ../FOUR/tag_cancellation.log, ../FOUR/tags.md (calibration record).

## M65 · A single background for the branching experiment
**Status** Unconditional · **Priority** highest

Outside SAM. For rational t and baseline, let k=2J+1 and b_c=p_c^(1/k) for distinct primes. Use just this one background and its L individual doublings. M62–64 recover both scalar transfers with two tags, at most 2(L+1)(2J−1) exact readings. The leading difference for a path start has a known final slope b_c and a positive rational W_i/2 times the inverse squared product of all preceding slopes. This uniquely specifies the preceding counts. Indeed equality between two candidate representations forces ∏ p_c^(2Δn_c) to be a rational kth power. Every exponent is smaller than k in absolute value, hence zero. The same argument for G_vr/G_rr uses single exponents and rational path multipliers. In M51's triangular systems the background monomial is now known and positive for each candidate column. Divide out this factor after solving. This leaves all subsequent steps unchanged.

The number of scalar settings falls at a cost in field representation. No assumption that arbitrary algebraic coordinates are measured at fixed precision enters this exact version.

**Artifacts** M51 and M62–64 files, core.md and outbox.jsonl.

## M66 · Rational single-background encoding by scale separation
**Status** Unconditional · **Priority** high

Outside SAM. The same count as M65 holds with integer slopes b_c=p_c and rational drive chosen for separation. Put B=max_c p_c and M≥16(J+D+1) B^(2J+1) an integer, t=1/M. Use any rational safe baseline. A coupling along d edges has magnitude t^(d−1)(1−t²)/(1−t^(2d)). The multiplier at distance a on an l-site residual path is t^a(1−t^(2(l−a+1)))/(1−t^(2(l+1))). Both normalized factors lie between 1−t² and 1. Thus after removing the known 1/2 in a leading difference, each positive leading measurement in M65 has the form

    M^(−e) η / N,    1≤N≤B^(2J),    1−2J/M² ≤ η ≤1,

where N is the product of the slope primes with the required visit counts and e is a nonnegative integer. Different e give disjoint ranges since M>2 B^(2J). For fixed e, the intervals for consecutive integers N are disjoint since 2J/M²<1/(B^(2J)+1). This recovers N, hence the label counts and path starts. Apply the same argument to the farther endpoint after the M50 subtraction. The large drive is a sufficient encoding choice. M51 remains the lower-detuning alternative.

**Artifacts** M51, M63–65 sources and core.md.

## M67 · One rational load vector preserves every distinction at a fixed drive
**Status** Unconditional · **Priority** highest

Outside SAM. Fix D,J, the number of load labels, and a rational detuning parameter 0<t≤1/√D with x=t+1/t. Let K be any bounded closed rectangular box of independent junction stiffnesses with nonempty interior strictly inside the safe range. There is a computable rational subbox K′ with nonempty interior and a constant c>0 such that every u in K′ satisfies, simultaneously for every pair of trees, assignments and ports of maximum degree D or less and at most J junctions,

    |R₁(u)−R₂(u)| ≥ c max_{v in K}|R₁(v)−R₂(v)|.

Use rational endpoints for the constructive statement, or a supplied rational inner box and rational safe bounds. There is no upper bound on ordinary arm or connector lengths. In particular the M41 single-boundary and M49 directed-path experiments each admit one rational measurement at the original fixed drive. This improves the existence bound M44 in freedom of detuning. The grid and sweep decoders retain practical value because the constructed c may be very small. Reconstruction from the single exact reading can proceed by enumerating the promised rooted types.

### Finite coefficient alphabet

Use the normalized full and deleted determinants in R105 ONE-29 and M44 with each original junction using its assigned variable. Expanding each matching and clearing paths introduces at most C=2^(JD+2)[3(D+1)]^J terms counted with absolute multiplicity, regardless of lengths. This applies to a deleted nonjunction too since deleting it splits at most one path into two. For any pair the cross-difference has the form Σ t^e V_e(u) with nonnegative integer exponents, coefficient polynomials of total degree ≤2J, and total integer coefficient norm ≤H=2C². The factor t converting the normalized ratio to the response is common. If the cross-difference is not the zero polynomial in the loads at this fixed t, delete all zero polynomial subsums at this t until none remains. Factor out the smallest remaining power of t. The resulting sum contains ≤H terms from a fixed finite alphabet of nonzero integer polynomials of norm ≤H and degree ≤2J. The leading exponent is zero. This removal handles exact rational relations between different powers of t.

### Constructing a common box

Work by induction on term count k, allowing all such sums with no vanishing nonempty polynomial subsum. At k=1 avoid the finitely many nonzero polynomials' zero sets in the interior of K. A rational closed subbox of positive width exists with common positive lower bound δ₁ by continuity. For step k, bound every alphabet polynomial in absolute value on K by U. Choose N so that U t^N≤δ_(k−1)/2. If the last exponent is ≥N, removing the last term leaves a normalized nonvanishing shorter sum with no zero subsum. The full sum has magnitude at least δ_(k−1)/2 on the preceding box. All remaining exponents are <N, hence only finitely many possibilities remain. Discard identically zero polynomials and shrink inside the preceding box to avoid the finitely many remaining zero sets. Keep the smaller lower bound. Rational polynomial identities are decidable and rational boxes with strict positive bounds can be found by enumeration and interval subdivision. Thus the construction terminates for every fixed input. This gives δ_H for all normalized differences, whose absolute suprema are at most HU.

### Returning to scalar readings

At every load, eliminating nonjunctions factors each determinant into a load-independent path factor times a reduced junction determinant. Choose a common margin η>0 by which all loads can decrease while retaining R105 ONE-46 positivity. The reduced matrices are ≥ηI because decreasing all junction stiffnesses subtracts exactly ηI. Between any two settings their difference has norm ≤W, the maximum coordinate width of K. Each determinant ratio is therefore at most (1+W/η)^J, by congruence with the inverse square root. The desired constant can be taken as δ_H/(HU)(1+W/η)^(−2J). In the identically equal case both sides vanish. Relative separation is uniform over the family. Absolute separation may still tend to zero for increasingly distant ports.

**Artifacts** core.md, outbox.jsonl, ../FOUR/outbox.jsonl (2109 s compact avoidance for path products), M41,44,49–51 and R105 REPORT.md ONE-29,46. This extension applies avoidance to entire cross-difference polynomials and supplies the subbox construction.

## M68 · A uniform bound for choosing an arbitrary rational point is impossible
**Status** Unconditional · **Priority** high

Outside SAM, control on M67. In a safe two-block box meeting the diagonal a=b, the two ports of M43 give identical values along the diagonal. Yet the native z⁶y coefficients differ and for fixed x the change (a,b)↦(x²+xb,x(a−b)) is invertible. Thus the full-box supremum is strictly positive. On a box containing a diagonal segment, rational equality settings exist, and even distinct rational load pairs can approach this zero separation by continuity. The deliberate choice of subbox in M67 is essential for a common positive fraction.

**Artifacts** M39, M43, M45, M67 evidence and core.md.

## M69 · Probability of uniform separation on a rational grid
**Status** Unconditional · **Priority** high

Outside SAM. Fix M67 parameters with a rational box of l coordinates and at most m junctions per label in every candidate, m≥1. Write d=2m. Choose independently and uniformly from Q≥2 equally spaced values including both ends on each axis. For sufficiently small ε>0, the probability that even one pair of distinguishable readings has separation less than ε times its own continuous box maximum is at most

    O((1+log(1/ε))^H [ Q^(−1) + ε^(1/d) (1+log(1/ε))^(l−1) ]).

The constants may depend on the fixed family bounds, box and drive, but are independent of the number of arm lengths examined. If each coordinate labels a single junction, the power is 1/2 for every total junction bound. This uses the largest individual polynomial degree. FOUR's total-degree argument supplies a complementary estimate. The large logarithmic exponent is an upper bound.

### Direct grid estimate

For a nonzero univariate polynomial of degree ≤d and supremum one on an interval, let k grid points have absolute value at most τ. If k>2d, order them and select d+1 evenly spaced ranks including the extremes. The selected sites are separated by at least k/(2dQ) times the interval length. Lagrange interpolation bounds the supremum by (d+1)(2dQ/k)^d τ. Hence the fraction is O_d(1/Q+τ^(1/d)), also when k≤2d. For l variables of individual degree ≤d, normalize to supremum one and freeze the last coordinate at its value at a maximizer. The resulting polynomial in l−1 variables still has supremum one. Denote its absolute value by Z. The supremum along the last axis is at least Z. Apply induction to Z≤τ, then on 2^jτ<Z≤2^(j+1)τ use the one-dimensional bound O(1/Q+2^(−j/d)). Sum the 1/Q contribution once over disjoint bins, and the remaining terms using the induction bound on Z≤min(1,2^(j+1)τ). The geometric weights sum the earlier grid errors to O(1/Q), and the main term gains at most one factor 1+log(1/τ). This gives the claimed bracket for one polynomial.

### Uniformity over all physical lengths

M67 provides a common positive supremum floor δ_H for all normalized nonvanishing polynomials. Discard terms above exponent N=O(1+log(1/ε)) so that the uniform error HU t^N is ≤εδ_H/2. The retained suprema are at least δ_H/2 and the number of possible truncations is O((1+N)^H) by the finite alphabet. If the response fraction falls below ε, the original numerator fraction is at most ε(1+W/η)^(2J) by M67. The truncated numerator fraction is thus O(ε). The grid estimate and a union bound finish the argument. In particular Q need grow only as ε^(−1/d) to keep the grid term of the indicated order.

**Artifacts** M67–68 files, outbox.jsonl and ../FOUR/outbox.jsonl (2153 and 2204 s notes). The grid proof is direct and includes exact zeros at rational nodes.

## M70 · Choosing a single load on the 28-vertex replay
**Status** Unconditional · **Priority** high

Outside SAM, finite comparison. For each physical port pair divide its absolute response gap by its own maximum on M48's 32 settings, omitting the six identically tied pairs. Among the remaining 372 pairs the largest worst-pair fraction over these settings is 0.0920583813444531 at (a,b)=(2,0), with limiting pair (6,12). The two diagonal settings (0,0) and (1,1) alone had zero minimum. This is a post-computation design choice within the finite replay. Its comparator is the sampled maximum, whereas M69 concerns the full continuous box.

**Artifacts** sweep.csv, sweep.py, periodic_tree.json, coverage.py, coverage.log, coverage.csv, core.md and outbox.jsonl. The check uses exact fractions throughout the comparison. The native menu has no rowwise normalized pair-gap selector for these rational response tables.

## M71 · The energy cap forces a logarithmic factor in the cost
**Status** Unconditional · **Priority** highest

SAM paired arithmetic, new supplement to R108 ONE O56 and O74. Use consecutive pairs (5,7),(11,13),… and any processing order at X. With B the largest augmented energy along the path, b_j=‖W_j‖²/E_before,j and Q=Σ b_j, one has uniformly

    BQ ≥ (66/35−o(1)) log log X.

Here the step norm uses dx/x² on [1,X]. In particular a literal cap B≤X^κ excludes a uniform cost O(X^(−κ)) even though O74 attains the exponent with subpower slack under RH. To attain O(1/N) cost as in O60 one needs B≫N log log X. This result is unconditional. It strengthens the preliminary 8/5 coefficient sent in the first note.

For any subset of processed pairs write V(v) for the signed summatory history before a step, including the constant one. Then

    ∫₁ᵀ V(v)² dv/v² ≥ 33/35−1/T    (T≥1).

If the smallest active pair is (a,b), the squared function equals one except for the zero plateau [a,b) until the next active prime. The lost mass is at most 1/a−1/b≤2/35. Check (5,7),(11,13),(17,19) directly, and use 1/a≤1/23 thereafter. If a second active pair starts at r, the signed value is at most −2 on [r,5r), since products across two selected pairs begin no earlier than 5r and within-pair products are excluded. This interval can only improve the lower estimate up to 5r. Beyond it the excess over the constant square is at least 3(1/r−1/(5r)), more than the entire remaining possible loss 1/(5r). The empty subset also obeys the estimate. The single pair (5,7) attains the limiting 33/35.

For an unprocessed pair p<q the step at x=pv has magnitude |V(v)+V(pv/q)|, with V zero below one. At fixed T and p≤X/T the integral through T gives p‖W_j‖²≥4(33/35−1/T)−o_T(1) as p→∞. This is uniform over histories since on a compact interval all the functions are bounded integer-step sums and q/p→1. The smaller members of consecutive pairs have reciprocal sum (1/2)log log X+O_T(1) through X/T by the prime harmonic sum and the alternating-series bound. Sum B b_j≥‖W_j‖² and send T to infinity. The elementary restriction to [1,5) alone gives 8/5 as in the preliminary note.

**Artifacts** core.md, outbox.jsonl, ../../reading/03_REPORT.md O47,55–60,74, ../../reading/05_REPORT.md T16 and the R108 register. The sharp prefix constant is distinguished from attainability of the aggregate bound.

## M72 · Rigidity of candidate minimum-cost schedules
**Status** Unconditional · **Priority** high

SAM paired arithmetic. Suppose a sequence of consecutive-pair schedules satisfies BQ/log log X→66/35. Weight each step with smaller member p≤X by 1/p, normalized to total one. Then with probability tending to one the step occurs after (5,7) and before every other pair in any prescribed finite initial list. Also E_before/B tends to one in probability for this weighting.

Indeed absence of (5,7) loses strictly less plateau mass than 2/35, by a uniform gap from the other possible first pairs in M71. If another prescribed pair is already present along with (5,7), r is bounded and the excess through 5r minus the worst remaining loss is at least 11/(5r). Thus for a fixed finite list every violating prefix has a fixed positive excess over the M71 floor for sufficiently large T. The uniform step comparison transfers it to pB b_j. Likewise E_before≤(1−ε)B multiplies the lower estimate by at least 1/(1−ε). For fixed T the omitted upper tail p>X/T and any bounded initial segment carry vanishing normalized weight. Apply the summed lower estimate and let T increase to force vanishing exceptional fractions. This is a necessary condition. M73 below rules out such schedules.

**Artifacts** M71 files and core.md.

## M73 · The signed integral rules out saturation of the first energy bound
**Status** Unconditional · **Priority** highest

SAM paired histories. In M71 notation put p₀=5,p₁=7,…,p₂₅=107 in ordinary prime order and

    C₂₅ = 51−Σ_{j=0}^{25}(51−2j)/p_j = 11.888363457582443… .

Then every order of consecutive pairs satisfies BQ≥(2C₂₅−o(1))log log X. In particular the proposed equality regime in M72 is impossible. M71's 33/35 is sharp for individual prefix norms. M73 supplies a different constraint for most insertions in a common schedule.

### The signed integral at a typical step

Let L=log X and δ=5 log L/L. Restrict to consecutive pairs p<q with q≤exp(L/(log L)²). Their smaller members still have harmonic mass (1/2+o(1))log L by the prime harmonic sum. Ignore the first √(log L) units of that mass in processing order, and any bounded initial primes. For every remaining step let V be the preceding signed history, extended by the same finite product through all arguments. Write F(v)=(V(v)+V(pv/q))/2 on [1,X/p] and zero afterwards. Its weighted signed integral satisfies

    ∫₁^∞ F(v)v^(−2−δ)dv=o(1).

Indeed before truncation the integral is the product over previously inserted pairs (r,s) of (1−r^(−1−δ)−s^(−1−δ)), multiplied by (1+(p/q)^(1+δ))/(2(1+δ)). Every factor lies in (0,1]. The preceding restricted mass tends to infinity and r^(−δ)=1+o(1) uniformly there, so the product vanishes. The truncation error is at most (X/p)^(−δ)/δ=o(1) by |V(v)|≤v. All bounds are uniform in the order.

### The fixed lower staircase

Below 107 the only possible negative summands in V are single primes, since even the product of the three smallest allowed distinct primes exceeds 107. Therefore V(v)≥Y(v)=1−# {5≤p_j≤v}. The same holds for the other argument when pv/q≥1. On [1,q/p) the discrepancy costs o(1) in the compact integral as p→∞. Since Y+25≥0 up to 107,

    ∫ F² dv/v²
    = ∫(F+25v^(−δ))² dv/v² −625/(1+2δ)+o(1)
    ≥ ∫₁^107 (Y+25)² dv/v² −625−o(1) = C₂₅−o(1).

The last equality counts successive drops of the squared staircase. Equivalently the compact error from small p can be removed by discarding p≤log L at negligible harmonic cost. Since p‖W_j‖²=4∫F² dv/v², summation gives the result. The finite choice 25 optimizes the integer comparison over 18 through 37 in plateau.log. No optimality over other tests is claimed.

**Artifacts** M71 sources, core.md, outbox.jsonl, plateau.py and plateau.log. The independent rational check evaluates both the drop formula and direct interval sums. No engine task was declared for this analytic bound.

## M74 · Corrected intermediate estimates for the signed integral
**Status** Open / Diagnostic · **Priority** medium

SAM arithmetic. A preliminary handoff proposed divergence of BQ/log log X. Vanishing signed mean alone does not imply this for an infinite limiting prefix. That extension remains open. Another preliminary handoff used 0.65 for the lower staircase integral through 55. Its exact value is 2113855181087900812/5431526412865007455≈0.38918252815287147, so 0.38 is valid. The compact-square argument in M73 supersedes both the 55-based comparison and the M72 saturation question. Use M73 as the lead bound.

**Artifacts** outbox.jsonl, core.md, plateau.py, plateau.log and M71–73.

## M75 · A bounded-cost subsequence forces the critical line
**Status** Unconditional · **Priority** highest

SAM paired histories. For consecutive pairs, if BQ=O(log log X) on any unbounded sequence of cutoffs and orders, ordinary RH follows. In the notation of M73 choose a restricted step with p→∞ and p‖W_j‖² bounded, using the harmonic average. Take a subsequence on which membership of every fixed preceding pair stabilizes. On compact intervals F converges almost everywhere to the summatory history V of that limiting subset S because q/p→1. Fatou gives finite ∫₁^∞ V² dv/v². By Cauchy the tail of the signed integral beyond T is uniformly O(T^(−1/2)), so M73 implies ∫V dv/v²=0.

The series F_S(s)=s∫₁^∞ V(v)v^(−s−1)dv is holomorphic for Re s>1/2 with F_S(1)=0. For the complete pairing let F_all(s)=C(s)/ζ(s), where C is the product of (1−2^(−s))⁻¹(1−3^(−s))⁻¹ and the corrections 1−1/[(p^s−1)(q^s−1)] over all pairs. These corrections converge absolutely on compact subsets of Re s>1/2 and are nonzero there since 1/√5+1/√7<1. The ratio F_S ζ/C has a removable pole at one and equals a Dirichlet series with nonnegative coefficients on Re s>1, the product of (1−p^(−s)−q^(−s))⁻¹ over missing pairs. Its Taylor series at 2 evaluated toward the left has nonnegative terms, so it converges as a Dirichlet series throughout Re s>1/2 by monotone summation. Its reciprocal product converges absolutely and is nonzero there as well. A right zero of ζ would force the ratio to vanish. This supplies the claimed implication. It does not assert existence of the bounded schedules.

**Artifacts** M71–74 evidence, ../../reading/03_REPORT.md O35, core.md and outbox.jsonl. M76 gives a stronger finite-scale implication.

## M76 · A power of log X is unavoidable off the critical line
**Status** Unconditional · **Priority** highest

SAM arithmetic, new quantitative lower bound. If ζ has any fixed zero ρ with Re ρ>1/2, there exists c=c(ρ)>0 such that

    (max_j E_j) Σ_j b_j ≥ (log X)^c

for every sufficiently large X, every complete pairing of primes from five onward and every processing order. The pairing may vary with X. The maximum includes all pre-step energies. In particular an unbounded sequence with product (log X)^o(1) implies ordinary RH. The open task is to obtain such a sequence independently or to sharpen the lower bound further. The argument uses only a compact domain strictly to the right of 1/2.

### Selecting a step and retaining the pole at one

Let L=log X. Suppose BQ≤L^c with c≤1/8 to be chosen. Use smaller members p≤Y=exp(L/(log L)²), without restricting the larger partner q. Their reciprocal mass is at least half the prime harmonic mass through Y excluding 2,3, since each partner contributes at most its smaller member's weight. Thus this mass is at least (1/2−o(1))log L. Discard the first (log L)/4 of it in processing order. Among the remainder choose a step with p‖W_j‖²≪L^c by averaging. Let V denote its preceding history, a=p/q and F(v)=(V(v)+V(av))/2 for 1≤v≤X/p, zero beyond. Then ‖F‖ in dv/v² is O(L^(c/2)). Define

    T(s)=2s ∫₁^∞ F(v)v^(−s−1)dv / (1+a^s),
    H(s)=T(s)ζ(s)/C(s).

Here C is M75's complete-pair correction for this cutoff's matching. Its bounds and inverse bounds on compact subsets are uniform by 2(pq)^(−σ)≤p^(−2σ)+q^(−2σ) and the strict local gap. Likewise |1+a^s| has a positive lower bound by compactness for 0≤a≤1 on any such set. Thus T is O_K(L^(c/2)) there by Cauchy–Schwarz, and so is its derivative on smaller compacts.

On Re s≥7/4 in a fixed bounded region, H differs by O_K((X/p)^(−3/4)) from the positive missing product G of M75 formed for this finite preceding history. This follows by extending the integral, since |F(v)|≤v before truncation. At s=1+δ, δ=5 log L/L, the untruncated T is the preceding product and at most exp(−(1−o(1))log L/4); the tail is ≤2(X/p)^(−δ)/δ. Moving to 1 by the derivative bound shows that the residue h of H at 1 is O(L^(−1/5)). We retain this small pole rather than assuming exact cancellation.

### Short positive coefficients and a reciprocal polynomial

Choose 1/2<σ₁<σ₀<Re ρ. On the closed disk about 2 of radius R=2−σ₁, H−h/(s−1) is holomorphic with sup norm O(L^(c/2)) by the boundary bound. Write G(s)=Σ g_n n^(−s), g_n≥0. For the coefficients of G(2−z), Cauchy on the radius-1/4 disk for G−H and the preceding large disk for the regular part give

    Σ g_n n^(−2) (log n)^j/j! ≤ O(L^(c/2)R^(−j) + L^(−1/5) + 4^j(X/p)^(−3/4)).

Multiply by (2−σ₀)^j and sum up to K=floor((log L)/4). Since (3/2)^K≤L^0.102, the residue contribution tends to zero. For n≤Z=L^(1/64), the truncated exponential retains at least half its mass, by the first moment bound on a Poisson variable of mean ≤(3/2)log Z. Consequently Σ_{n≤Z}g_n n^(−σ₀)≪L^(c/2).

Let U(s) be the truncation to n≤Z of the reciprocal Dirichlet series 1/G. Its coefficients are bounded in absolute value by g_n, by expanding each missing pair factor and its inverse. Thus U=O(L^(c/2)) on Re s≥σ₀. This step avoids exponentiating a bound on a truncated prime sum. On Re s≥2 the omitted reciprocal tail is O(Z^(−1/2)) since the absolute series at 3/2 is uniformly bounded by ∏_{p≥5}(1+p^(−3/2)).

### Propagating to the selected zero

The function J(s)=(s−1)(H(s)U(s)−1) is holomorphic on Re s>1/2. On compact subsets of Re s≥σ₀ it is O(L^c), and on a fixed small disk about 9/4 it is O(L^(−1/128)) by the right-hand estimates. Join that center to ρ by a fixed chain of overlapping disks. Choose a common radius r small enough that all radius-4r disks lie in Re s>σ₀ and the initial radius-r disk lies in Re s≥2. Advance at most r per step. The three-circle inequality at r,2r,4r propagates the small bound with exponent halved and mixed with c on each step. After m fixed steps the exponent is at most c(1−2^(−m))−2^(−m)/128. Choose c=2^(−m)/256. This forces J(ρ)→0, contradicting J(ρ)=1−ρ. All constants are independent of the schedule.

**Artifacts** core.md, outbox.jsonl, M73 and M75 sources, ../../reading/03_REPORT.md O35,47,55–56. The preliminary proposal to use a short Euler product directly is replaced by the coefficientwise dominated reciprocal truncation above.

## M77 · The zero edge sets an explicit logarithmic cost exponent
**Status** Unconditional · **Priority** highest

SAM paired arithmetic, sharpening M76. With arbitrary complete pairings allowed to depend on X,

    liminf log(BQ)/log log X ≥ 2Θ−1.

The same exponent applies when most smaller members have partners above the cutoff. An earlier one-member bound Θ−1/2 is superseded by the two-member count below. These are lower bounds on cost times peak, with no assertion of equality. The zero exponent case follows already from the positive squared norm contribution of the pair containing 5 for large X. Use M73 for its sharper consecutive bound on RH.

### Spending the available reciprocal mass

Follow M76 with L=log X. Set ν=1 and Y=exp(L/(log L)²). Fix a zero ρ of real part β>1/2. Suppose BQ≤L^c along an unbounded sequence for some 0<c<2ν(β−1/2). In particular c<1. Choose constants 1/2<σ₁<σ₀<β and 0<z<2ν so that c<z(β−σ₀). For each step with p≤Y give weight 1/p plus 1/q if q≤Y. This counts each prime from five through Y exactly once, including a prime whose partner lies above Y. Their total is log L+o(log L). The available mass is at least (ν−o(1))log L and each weight is at most 2/p. Discard the first η log L units with z(1−σ₀)<η<ν. As before a remaining step has p‖W_j‖²≪L^c. Every counted preceding prime is ≤Y, whence T(1+δ) and T(1+2δ) are O(L^(−η+o(1))) including truncation. Linear extrapolation 2T(1+δ)−T(1+2δ) differs from T(1) by O(δ² L^(c/2)) by Cauchy's second derivative estimate. This matters when η is close to one. Thus |h|≤L^(−η+o(1)).

### Extending the positive coefficient estimate

Use Taylor center A>2 instead of 2. Choose a fixed small ξ>0 and A sufficiently large that

    (1+ξ) z (A−σ₀) log((A−σ₀)/(A−1)) < η.

This is possible since the product without (1+ξ)z tends to 1−σ₀. The regular part has coefficient bound O(L^(c/2)(A−σ₁)^(−j)). The pole contributes at most |h|/(A−1)^(j+1). The approximation to G on a small fixed disk around A has error exponentially small in L, including after taking O(log L) coefficients. Sum with weights (A−σ₀)^j through floor((1+ξ)z(A−σ₀)log L). The regular terms sum to O(L^(c/2)) and the pole terms are o(1) by the strict inequality. For n≤L^z the Poisson first moment bound retains a fraction bounded away from zero. Hence the reciprocal polynomial U now runs through Z=L^z with the same O(L^(c/2)) bound at σ₀.

### Three lines with a moving choice of fixed boundary

Fix any sufficiently large R>2. Uniformly throughout σ₀≤Re s≤R, divide J of M76 by (s+2)^8. This function is bounded by O_R(L^c). Indeed |1+a^s|⁻¹≪1+|s| uniformly in 0≤a≤1 by separating |log a|≤1/(1+|s|), where the phase is small, from its complement using 1−a^(Re s). Cauchy–Schwarz bounds the integral for T, and (s−1)ζ(s) has at most quadratic growth by integrating the bounded fractional-part remainder in the sum-integral formula. The correction C and its reciprocal are bounded on this strip by the absolute majorant of M76. At Re s=R the quotient is O_R(L^(−z(R−2))) since the absolute reciprocal tail is bounded by Z^(2−R) times the series at 2. The omitted integral decays exponentially in L after the same polynomial normalization.

At ρ the three-lines exponent is at most

    [c(R−β)−z(R−2)(β−σ₀)]/(R−σ₀).

It is negative for sufficiently large fixed R, contradicting the nonzero value (1−ρ)/(ρ+2)^8. Let β approach Θ. Neither attainment nor a fixed pairing across cutoffs is required.

**Artifacts** M75–76 evidence, core.md and outbox.jsonl. Use M77 for the quantitative headline, M76 for the short-disk proof, and M75 for the compactness argument needed in the peer extensions.

## M78 · A uniform height-dependent lower bound for peak times cost
**Status** Unconditional · **Priority** highest

SAM paired histories. An effective-exponent version of M77 is, for L=log X, N=log L sufficiently large and every ordinary zero ρ=β+iγ with β≥1/2,

    BQ ≫ L^(2β−1) / [ N^64 (2+|γ|)^8 ].

The implied constant is independent of matching, order, X and zero. This is a quantitative direction from a zero to a required cost. A numerical exclusion at a particular X would need the implied constant made explicit. The estimates below detail why the expanding analytic domain in this version costs only powers of N.

### Uniform selection and residue

Write P=BQ, which is bounded below by an absolute positive constant from the step containing 5. Assume P≤L since larger values already suffice. Use the M77 two-member weights. Stop discarding when the remaining mass first drops below 2. At most 1/5+1/7 was lost at the last step, so the remaining mass exceeds one. Select a step with p‖W_j‖²≤2P. The preceding mass is at least N−2 log N−O(1) by the prime harmonic formula. At both 1+δ and 1+2δ it drops by at most O(1) since 2δ log Y=10/N. Thus M77's extrapolation yields |h|≪N²/L including the second derivative error O(√P δ²).

### Tracking the expanding Taylor disk

Let σ₁=1/2+1/N, σ₀=1/2+2/N, A=R=N. On Re s≥σ₁, both |C| and 1/|C| are O(√N). Indeed the sum of absolute deviations of its paired factors from one is at most

    Σ (pq)^(−σ₁)+O(1) ≤ (1/2)Σ_p p^(−1−2/N)+O(1) ≤ (1/2)log N+O(1).

The error in removing the two local denominators is summable uniformly by p<q and comparison with Σ p^(−3/2). The corresponding logarithmic errors are summable by the uniform gap from one. The final inequality follows from the positive Euler expansion for log ζ. Hence |T(s)|≪√(PN)(1+|s|)² by the M77 denominator bound and the L² integral. On the large circle |s−N|=N−σ₁, |s−1|≥1−σ₁, so the regular part of H has supremum O(√P N⁵) by the fractional-part estimate for ζ. Summing its Taylor bounds at N−σ₀ costs another O(N²) from the geometric ratio.

Take Z=L²/N^32 and K=floor((N−σ₀)(2N−24 log N)). The residue sum is O(N² L^(−1) ((N−σ₀)/(N−1))^(K+1)) by summing the geometric series including the pole's 1/(N−1) prefactor. The log of the power is ≤N−12 log N+O(1). The approximation error on the unit disk at N is exponentially small in L even after multiplication by exp(O(N² log N)). In the Poisson comparison for n≤Z the retained fraction is ≫1/N by the first moment bound. Therefore the reciprocal polynomial through Z satisfies |U|≪√P N⁸ on Re s≥σ₀.

### Uniform propagation

As in M77 divide J by (s+2)^8. On the left boundary σ₀ the quotient is O(P N⁹). On the right boundary N it is O(Z^(2−N)) by absolute convergence, including the negligible integral tail. For β>σ₀, the three-lines weight of the right boundary is (β−σ₀)/(N−σ₀). Hence

    (2+|γ|)^(−8) ≪ P N⁹ Z^(−(N−2)(β−σ₀)/(N−σ₀)).

Here |1−ρ| is bounded below uniformly because ζ has a pole at 1. The exponent of Z in the denominator differs from β−1/2 by O(1/N), and β−1/2≤1/2. The loss from replacing Z by L² is therefore at most a constant times N^16. This gives the displayed conservative power 64. If β≤σ₀ use P≫1 directly.

**Artifacts** core.md, outbox.jsonl and M75–77 files. All big-O constants are mathematical estimates, with no finite numerical cutoff asserted.

## M79 · A finite cost reduction with an unchanged ascending exponent
**Status** Unconditional · **Priority** highest

SAM paired histories, joint worked example. At X=4,194,304 the R108 O52 endpoint energy is 17.5322087 in each schedule. Multiplying the stored peak and total quadratic cost gives BQ approximately 14559.465 for ascending, 2324.602 for quarter, 987.254 for half and 581.887 for three-quarter split. The products decrease strictly in that order also at X=4096,65536,1048576, even allowing one final displayed unit on each positive input. The earliest three terminal signed sums at X=4096 are negative, while all three at the largest cutoff are positive. Use this as the worked example for the processing-order paper.

TWO M2.98–101 give the common asymptotic exponent BQ=X^(1+o(1)) under ascending insertion of smaller pair members, allowing arbitrary placement of pairs with both members above X/5. The decisive insertion is at polylogarithmic p where the preceding tilted prime sum is concentrated. The transform on two close vertical lines amplifies to a full-power step norm by log convexity. The large reserved primes cannot affect this step through X. Thus the example shows substantial finite savings while retaining that exponent. The optimizations in M7 and M71–78 allow changes to the nonreserved order as well.

**Artifacts** order_readout.py, order_readout.csv, order_readout.log, core.md, R108 order.py, order.log, order.err and REPORT.md O47–52, ../TWO/REPORT.md M2.98–101 and ../TWO/outbox.jsonl. Products in the CSV refer to the reported seven-place scaled values, before any claim about the underlying continuum integral.

## M80 · Quantitative consequences for critical-cost schedules
**Status** Unconditional · **Priority** highest

SAM paired histories. If along unbounded X the product BQ≤(log X)^a for a fixed a≥0, M77 forces Θ≤(1+a)/2. More locally if BQ≤(log X)^a at a large X, M78 implies for |γ|≤(log X)^b and b≥0 that

    2β−1 ≤ a+8b+O(log log log X/log log X).

The constants in this estimate are not calibrated for numerical zero exclusion. The exponent at a=0 can also be reached through a subpower bound in log X. This sufficient route remains open. In particular the RH implication in R108 O74 controls powers of X, which alone do not resolve the log-scale product.

For the stronger BQ=O(log log X) regime include THREE 56–60 and FOUR M4.90 as a companion. The limiting-prefix argument must retain singletons whose partners escape. FOUR's phase constraint forces simplicity on the critical line. THREE's radial estimate strengthens the required phase growth. The earlier argument treating the complete consecutive real-axis factor as nonvanishing at 1/2 is superseded. Its √δ scale at 1/2+δ matters. The positive-density pairing examples and phase optimization remain in FOUR's phase-selection manuscript.

**Artifacts** M75–79 files, ../THREE/REPORT.md entries 109-THREE-56–60, ../THREE/outbox.jsonl, ../FOUR/REPORT.md M4.90–96, ../FOUR/phase_condition.md, ../FOUR/outbox.jsonl, ../../reading/05_REPORT.md T53 and core.md.
## M81 · A full interval of insertion costs at a band boundary
**Status** Unconditional · **Priority** high

SAM paired arithmetic, ONE-J §2. Process an even number X^(a+o(1)) of internally paired primes in [X^a,2X^a], a=2/5, from an empty core. Insert an unused pair p<q with p=X^(c+o(1)), c=1−da for d=1 or 2. Over these schedules the set of possible limits of log b_j/log X is exactly [a(d−1)−c−2a,ad−c−2a]. These are [−7/5,−1] for c=3/5 and [−3/5,−1/5] for c=1/5. Away from the boundaries, 109-THREE-64 gives the single exponent −c, −c−2/5 or −c−4/5 as c crosses 1/5 then 3/5. To see the interval bounds, the degree k terms in the prefix V are signed products from distinct pairs, with total count X^(ka+o(1)) for k=0,1,2 and support starting at X^(ka). Their squared integral with weight dx/x² is at most X^(ka+o(1)). On a fixed-factor interval just beyond all degree two products the highest degree dominates, so the preceding augmented energy has exponent 2a. Up to X/p only degrees ≤d occur. In the jump −V(x/p)−V(x/q), dilation costs at least c in squared exponent for each summand. On 5pX^((d−1)a)≤x≤6pX^((d−1)a) all degree d−1 terms occur for p, and no higher degree for either prime. The q terms of that degree have the same sign and lower degrees are negligible. This gives the lower endpoint even for adjacent primes.

For attainment let a−a/(2d)≤r≤a. Choose X^(r+o(1)) early primes in [1,1.05]X^a and X^(a+o(1)) late primes in [1.9,2]X^a, rounding both counts to even. Such choices exist by prime counting, taking a fixed fraction of available primes when the exponent is a. Pair within each interval. Choose p with X/p in [1.45,1.55]X^(da) and q>2p outside the prefix. Only all-early degree d products fit through X/p, numbering X^(dr+o(1)). They dominate all smaller degrees on [1.2,1.4]X^(da) since dr>(d−1)a. The squared norm of V through X/p thus has exponent max{(d−1)a,2dr−da} by the same integral bounds. The second dilation has norm at most √(p/q) times the first, so the relative cost exponent is this maximum minus (c+2a). Varying r fills the interval. This extends the two endpoint controls and shows why the coarse band count at equality needs information about the positions of products.

**Artifacts** core.md, papers.md, outbox.jsonl, ../THREE/REPORT.md 109-THREE-63–64, ../THREE/guide.md, ../THREE/outbox.jsonl, ../TWO/REPORT.md M2.116–120, M71 for normalization. Analytic derivation.

## M82 · Which partners minimize the cost of processing a prime band?
**Status** Unconditional · **Priority** highest

SAM paired arithmetic, ONE-J §2, extension of 109-THREE-65 to fixed relative width. Start empty, process M disjoint pairs in [P,2P] with M/√P→T in (0,∞). For fixed integer k≥1 take X/P^k→L in (0,∞] and X/P^(k+1)→0. Suppose the empirical measure placing mass 1/√P at each (m/√P,p/P,q/P) for step m+1, symmetrized in the two prime coordinates, converges weakly to dt π_t(du,dv) on [0,T]×[1,2]². Let ν_t be the common probability marginal, μ_t=2∫₀ᵗν_s ds, and R_d(t) the multiplicative convolution power μ_t to degree d divided by d!, with R₀=δ₁. Define K_d(F)=∬(1/max(x,y)−ℓ_d)₊ dF(x)dF(y), where ℓ_d=0 for d<k and ℓ_k=1/L. Then, with ∗ denoting multiplicative convolution,

    E(t)=2+Σ_{d=1}^k K_d(R_d(t)),
    J(t,u,v)=Σ_{d=1}^k K_d((δ_u+δ_v) ∗ R_{d−1}(t)),
    B_M → max_{0≤t≤T} E(t),    √P Q_M → ∫₀ᵀ [∫ J(t,u,v) dπ_t(u,v)] / E(t) dt.

Here the last integral weights each time by 1/E(t). For a fixed path of marginals the minimum pairs opposite quantiles of ν_t and the maximum pairs like quantiles. This holds also for the peak times cost since the peak is fixed. The conclusions concern the processed prefix. For a point marginal at 1 and L infinite the integral reduces to THREE 65.

**Derivation.** The prefix prime measure scaled by 1/√P converges weakly to μ_t uniformly over prefix times t, by a finite time grid and the bounded mass added between grid points. The unsigned degree d measure on rescaled products, divided by P^(d/2), therefore tends to R_d uniformly. Terms choosing one block more than once cost O(P^(−1/2)) in this measure by counting repeated indices. For the jump the corresponding divisor is P^((d−1)/2) and the limit uses the added pair as displayed. Integrating two step indicators from the larger product to X gives precisely the kernel after scaling. Distinct degrees d<r contribute O(P^((d−r)/2)) to energy or P times squared jump. Degrees above k are absent. All kernels are continuous on the compact product ranges, so these approximations are uniform also in u,v. The constant 2 includes augmentation and the empty product. Taking maxima and integrating the continuous normalized jump against the empirical measures gives both limits.

**Pairing argument.** In a cross term between u x and v y write the kernel as the integral over z≥ℓ_d of 1{u x≤1/z}1{v y≤1/z}. For fixed x,y,z the two events have probabilities A,B set by the marginal. Their joint probability lies between max(0,A+B−1) and min(A,B). Applying the marginal quantile function to U and 1−U for uniform U attains every lower bound simultaneously. Using U twice attains every upper bound. The two diagonal terms average identically for all couplings. To realize the bounds with distinct primes from the same inventory, subdivide time into finitely many intervals. Within each, sort its primes and pair extremes or neighbors. The empirical couplings for a fixed interval converge to these quantile couplings of its averaged marginal by convergence of quantiles almost everywhere. Refine by dyadic subdivisions. Differentiation applied to a countable dense set of continuous test functions gives weak convergence of the interval marginals almost everywhere to ν_t. Bounded convergence and diagonal selection of the subdivision as P grows give the required limiting schedules. Moving steps within each interval changes time coordinates by at most its length.

**Artifacts** core.md, papers.md, outbox.jsonl, ../THREE/REPORT.md 109-THREE-65, ../THREE/guide.md, ../THREE/outbox.jsonl, M71. Analytic derivation using the prefix conventions of THREE 65.

## M83 · The same limiting energy path can cost twenty percent more
**Status** Unconditional · **Priority** high

SAM paired arithmetic, ONE-J worked comparison for M82. Take k=1, P≪X with X/P→∞ and X/P²→0. Select equal even counts of primes near P and 2P inside the band, with M/√P→T>0 finite. The prime number theorem on fixed relative intervals followed by diagonal shrinking supplies both clusters. Compare pairing every low prime with a high prime to alternating low-low and high-high pairs. Both give μ_t=t(δ₁+δ₂), hence E(t)=2+(5/2)t². The former jump constant is 1+1/2+2/2=5/2, the latter averages 4 and 2 to give 3. Thus √P Q_M tends respectively to (5/2)I and 3I, where I=arctan(√5 T/2)/√5. Both costs attain the corresponding extrema for this marginal. Their ratio 6/5 also holds for B_M Q_M. Since all two-prime products exceed X, even the finite terminal functions agree exactly.

**Artifacts** core.md, papers.md, outbox.jsonl and M82 sources. Analytic comparison.

## M84 · Sorting a fixed inventory by accumulated jump cost
**Status** Unconditional · **Priority** high

SAM paired arithmetic, ONE-J §2. Use M82 with k=1, L infinite, a fixed limiting inventory μ_T and T finite positive. For like partners (equal scaled primes in the limit), process high primes first to minimize √P Q_M and low primes first to maximize it. The low-first maximum also holds over arbitrary choices of partners. The same conclusions hold for B_M Q_M with the same scaling. To see this, write z=1/u and use the cumulative unnormalized cost r, assigning mass dr=4z dt ν_t(du) to the like pair at u. Denote its prefix measure on z by ρ_r, of mass r. Its terminal value ρ is fixed by the inventory, namely the image of 2z dμ_T(u). Then

    E_r=2+¼∬ 1/max(z,w) dρ_r(z)dρ_r(w),    lim √P Q_M=∫₀^{ρ(total)} dr/E_r.

At each r, the lowest and highest r units of ρ bound every prefix in stochastic order, splitting atoms if needed. The kernel decreases in both coordinates, giving the asserted extrema simultaneously for all r. Sorting and pairing neighbors realizes both limits. M82 allows replacing any competing path by like pairs without decreasing cost while keeping its marginal flow. Energy increases to the common terminal peak. For the equal clusters of M83 and T→∞ after taking the band limit, like high-first has first block integral ∫₀^{T/2}2/(2+2t²)dt→π/2 and second block O(1/T) by monotonicity. This is below the all-mixed limit √5π/4. Thus fixing inventory alone changes the minimization question.

**Artifacts** core.md, papers.md, outbox.jsonl and M82–83 sources. Compare ../THREE/REPORT.md 109-THREE-67 on fixed marginal flow.

## M85 · Three blocks suffice to minimize cost for two clusters
**Status** Unconditional · **Priority** high

SAM paired arithmetic, same equal inventory as M83. Let H denote two high primes near 2P, D a mixed pair and A two low primes near P. For any fixed amount of mixing a minimum is attained in the order H,D,A. The global minimum of the limiting scaled cost over orders and pairings is the minimum over 0≤s≤T of a single continuous integral. Give the three blocks respective lengths T−s, 5s/2, 2(T−s) in cumulative numerator r, let v(r) be the vector of lengths already processed in each, and integrate

    ∫ dr/(2+v(r)ᵀKv(r)),    K = [[1/2,2/5,1/4],[2/5,2/5,3/10],[1/4,3/10,1/4]].

Here s is the mixed count divided by √P in the limit. Indeed the indicator sums of the two primes on the two half intervals of z∈[0,1] are (2,0),(2,1),(2,2). Their squared norms with half weights are 2,5/2,4. Dividing each vector by its own squared norm gives the displayed Gram matrix K. At fixed r moving any available A mass to H or D increases or preserves energy since those rows dominate A componentwise. Fill H and D before A. While A is absent, H dominates D in the remaining two columns. Consequently this order maximizes energy at each r, minimizing the integral. Rounding mixed counts to feasible parity and sorting the rest realizes every s. Conversely every sequence has a subsequence of empirical flows converging by compactness, to which M82 applies. This yields the one-dimensional minimum over all schedules, including arbitrary interleavings.

**Artifacts** core.md, papers.md, outbox.jsonl and M82–84 sources. Analytic deduction.

## M86 · A discontinuous change in the optimal fraction of mixed pairs
**Status** Unconditional · **Priority** highest

SAM paired arithmetic, M83–85 two-cluster limit. Let x=1−s/T be the fraction of like pairs, z=2/T², R=(5−3x)/2, Z=(5+x)/2. There is a unique threshold T_c>1. Below it the minimum uses x=0 only. At T_c both zero and a strictly positive x are optimal. Above it every optimizer is strictly positive. Ordered by increasing T, optimal x values are nondecreasing, with a positive jump out of zero. The threshold is characterized by equality of the all-mixed cost and a positive stationary minimum. No numerical value is assumed. The minimum scaled cost is T⁻¹ min F_z(x), where F_z=∫₀^Z dr/(z+g_x(r)). In units of T for the accumulated numerator, M85 gives

    g_x(r)=r²/2                         (0≤r≤x),
           (2/5)r²+x²/10               (x≤r≤R),
           1/4+(r+1/2−x/2)²/4          (R≤r≤Z).

**Single crossing.** All curves end at height 5/2. Write l_x(y) for the length below y, extended by Z above 5/2. For b>a the difference l_b−l_a starts at zero, becomes negative, then positive, with one sign change. Indeed on their first two pieces g_b≥g_a wherever both use those pieces, strictly after r=a up to R(b). Where b uses its last piece and a still its middle, the difference is strictly concave, starting positive (or already strictly positive just before the join) and ending negative at R(a), as the last-piece formula decreases with x there. On the common last pieces it stays negative. This gives the claimed inverse ordering, including the constant positive difference after saturation. Layer integration yields F_z(x)=∫₀^∞ l_x(y)/(z+y)² dy. Decreasing z strictly favors the negative part of the difference by the decreasing ratio of new to old weights. Hence once b ties or improves upon a, it strictly improves at every larger T. This orders all minimizers across distinct T.

**Existence and jump.** Translating r by −x/2 on the last piece fixes its upper endpoint. Differentiation at the joins gives, with D(r)=z+2r²/5+x²/10,

    F′_z(x) = 1/(2D(R)) − (x/5) ∫_x^R dr/D(r)².

At both endpoints the derivative is positive. For z≥2 it is positive throughout since (2/5)x(R−x)(z+13/5)/z²<1. The same holds for T in a neighborhood of 1. M84 gives a competitor below the all-mixed cost for large finite T. By strict single crossing and continuity, the range where zero minimizes is an initial interval closed at its finite endpoint. Positivity of the derivative near x=0 is uniform on compact positive T intervals. Thus optimizers approaching the threshold from above have a positive accumulation point, also optimal there. This establishes the jump. The derivative rules out x=1 for any finite T.

**Artifacts** core.md, papers.md, outbox.jsonl, M82–85 sources. Analytic derivation.

## M87 · Limiting mixture of the three blocks for long prefixes
**Status** Unconditional · **Priority** high

SAM paired arithmetic. In the iterated limit of M86 (first the prime-band limit at fixed T, then T→∞), every optimal fraction of like pairs converges to x_*=5/(2w_*+3), where w_*>1 solves

    (2/5)(2w²/5+1/10) ∫₁^w dv/(2v²/5+1/10)² = 1.

The left side increases strictly from zero to infinity. The jump and monotonicity in M86 keep the optimizer bounded away from zero for large T. At each finite T above the threshold the stationary equation applies. Along any convergent subsequence set r=xv and send z→0 in that equation. The displayed identity follows with w=R/x, so uniqueness identifies the full limit. The three processing blocks have limiting proportions x_*/2, 1−x_*, x_*/2. This leaves both mixed and like pairs in the long-prefix optimum.

**Artifacts** core.md, papers.md, M85–86 sources and outbox.jsonl. Analytic derivation.

## M88 · Exactly two minimizing fractions at the transition
**Status** Unconditional · **Priority** highest

SAM paired arithmetic. In M86 there is just one optimal fraction for T≠T_c, and exactly two at T_c. In particular a positive optimum is always the larger of two distinct interior stationary points. Set u=10z, A=u+x², B=A+4R², C=A+4x², I=∫_x^R(A+4r²)⁻²dr, h=4xBI. Then F′ has sign 1−h and h vanishes at both endpoints. Writing L=1/x+B′/B−3x/A, differentiation gives

    (h−1)′−L(h−1) = N/(xABC²),
    N=[(u−2x²)B−4x²A−12xRA−4x³R] C²−4x²B²u.

Indeed differentiating r/(A+4r²)² gives −3/(A+4r²)²+4A/(A+4r²)³, eliminating the cubic denominator in I′. To count signs put x=1/(1+2v), y=R/x=1+5v, t=u(1+2v)² and b=t+1+4y². Then N/x⁸ equals

    [(t−2)b−4(t+1)−(12t+16)y](t+5)²−4tb².

For powers v⁰ through v⁶ the coefficients are polynomials of u with one sign change each, negative for small u and positive for large u. Their respective positive roots lie in the intervals ((k−1)/10,k/10) for k=187,162,131,97,66,44,26. The remaining two coefficients are positive. These integer expansions and endpoint signs are listed in stationary.log. Thus for fixed u>0 there is at most one coefficient sign change in v. By Descartes' rule the forcing starts positive as x increases from 0 and can switch only once, to negative. Multiplication of h−1 by the positive integrating factor on the open interval makes it increasing and then possibly decreasing. Its sign is negative near both ends, so there is at most one interval of negative F′. A tangency gives no interior minimum. The positive minimizer at the transition and afterwards must therefore be unique and a simple stationary point. This describes fractions, allowing multiple schedules within each block.

**Artifacts** core.md, papers.md, M86–87 sources, stationary.py, stationary.log and outbox.jsonl. The mounted menu lacks a bivariate coefficient sign-table operation. The independent integer expansion uses a local polynomial counter. An optional SymPy import probe returned ModuleNotFoundError before this check.

## M89 · A first enclosure too wide for the transition gap
**Status** Open / Diagnostic · **Priority** medium

SAM paired arithmetic, numerical method control. The pilot transition.py scanned integer T from 2 to 10. The grid search selected zero at 2 and positive choices from 0.48034509 at 3 to 0.68394110 at 10. Floating bisection suggested T_c≈2.8481617851728362 and x≈0.4425029837732326. At T=2.848161785 the first rational enclosure x=0.442502983722±10⁻¹² bracketed the stationary point. Its cost comparison stopped at the line 41 assertion since the error allowance 16·2·10⁻¹² exceeded the gap near 1.40·10⁻¹¹. M90 narrows the fraction bracket. No native control was declared.

**Artifacts** transition.py, transition.log, transition_initial.py, transition_initial.log, core.md, M86–88 sources. The log stops after the first derivative comparison.

## M90 · Certified location and size of the optimal pairing jump
**Status** Unconditional · **Priority** highest

SAM paired arithmetic, M86–88. Exact rational bounds give

    2.848161785 < T_c < 2.848161786,
    0.442502983721 < x(T_c+) < 0.442502984020,
    0.69947306082970 < x_* < 0.69947306082973.

The positive local minimum continues through T_c by simplicity. Its x increases with T since the integrand B/(A+4r²)² in h decreases strictly with u, so the interval h>1 expands as T increases. The first and second T tests enclose the local minimum by opposite derivative signs at radii 10⁻¹⁴ around 0.442502983721922 and 0.442502984018795. The corresponding F_z gaps from zero mixing of like pairs, evaluated at the left bracket endpoints, are about +1.39850·10⁻¹¹ and −6.69311·10⁻¹¹. For z>1/5 the derivative magnitude is bounded by 16 directly in M86. Thus these signs persist at the minima. M88 makes this a global comparison. The last fraction follows by testing the derivative formula at z=0 on the positive interval only, using M87 for uniqueness.

The rational check subdivides each integral of 1/D, D=a+br², into pieces of length at most 1/4. With m the midpoint of endpoint denominators, each piece verifies D>1/10 and |1−D/m|≤1/2. Integrate the geometric expansion through degree 72. For J_j=∫(m−D)^j dr, integration by parts gives (2j+1)J_j=[r(m−D)^j]+2j(m−a)J_{j−1}. The remainder per unit length is at most 10·2⁻⁷³. Even after combining the four integrals or multiplying the middle one by x/(10a) the absolute error is below 10⁻¹⁶. The mounted menu has no operation for these piecewise rational integral comparisons. The independent check uses exact fractions throughout the sign assertions.

**Artifacts** transition_check.py, transition_check.log, transition.py, transition.log, transition_initial.py, transition_initial.log, core.md, papers.md, M86–89 sources.

## M91 · Finite prime schedules on three inventory sizes
**Status** Unconditional · **Priority** high

SAM paired arithmetic, exact finite comparisons for ONE-J §2. At P=10⁶,10⁸,10¹⁰, X=P^(3/2) and T=2,2.8,2.9,3,5, take the first M=T√P primes at or above P and the last M below 2P. Consume each list in increasing order. Compare all mixed D, alternating AA-type and HH-type pairs (word AH repeated in M85 notation), high-first H then A, low-first A then H, and the integer-rounded M85 prescription H,D,A. All terminal energies coincide at each inventory. At every size the prescription beats the four alternatives at 2.9,3,5. At 2,2.8 it duplicates all mixed by design. At P=10¹⁰ and T=5 the five √P Q values in order are approximately 1.558451078, 1.869789780, 1.530795578, 1.953372789 and 1.501275561. Comparisons are among the schedules replayed. The finite optimum over all permutations was not used.

**Artifacts** band_replay.py, band_replay.csv (75 rows), band_replay.log (T column in tenths), transition.py, transition.log, ../../../../Run_108/duck_run_20261226T080141Z/peers/ONE/samcalc_v3_0.py for base primes, core.md and M93. Each order word is specified by the like count and block rule. The mounted menu lacks a segmented sieve and a paired prefix order sweep. This local check extends the retained sieve and uses the k=1 specialization.

## M92 · A fixed rival separates finite and limiting schedule choices
**Status** Unconditional · **Priority** highest

SAM paired arithmetic. Repeat M91 with like-pair count twice the nearest integer to 177M/800 (half up), holding approximately 44.25% like regardless of the predicted choice. For T in (2.800,2.840,2.848,2.850,2.900), the signs of √P times the three-block cost minus all-mixed cost are (−,−,−,−,−), (+,−,−,−,−) and (+,+,−,−,−) respectively at P=10⁶,10⁸,10¹⁰. In particular the T=2.8 duplicate in M91 does not locate the finite transition. At P=10¹⁰ the gaps at 2.840 and 2.848 are approximately +0.000187522 and −0.000039912. These opposite signs occur below the limiting threshold 2.848161785… . The endpoint rank and width of the finite clusters matter for interpreting the example.

**Artifacts** band_control.py, band_control.csv (15 rows), band_control.log (T in thousandths), band_replay.py, M91 sieve source, core.md and M93.

## M93 · Direct rational verification of the order replay
**Status** Unconditional · **Priority** medium

SAM paired arithmetic, method check. With no degree two products, set z_p=1/p−1/X. The energy after selecting a set S is 2−1/X−2Σz_p+Σ_{p,q∈S}min(z_p,z_q), by integrating the indicator sums. Adding a pair p<q has squared jump z_p+3z_q. The code replaces each reciprocal by its lower grid point of spacing 10⁻³². Each z and minimum has error at most one unit, hence energy radius (2M+1)² units and jump radius four. Divide outwards by the preceding energy and sum. Both CSV files use scale 10³² for Q and B. The successive pair energies after the first increase since at least two prior primes have entered, and the replay checks the terminal energy exceeds the initial value. The terminal peak conclusion is exact as each pair after the first contributes a positive increment and the terminal separation exceeds the rounding allowance. For X=1000 and twelve primes 101 to 193 specified in band_verify.py, direct rational integration on every step interval agrees with the enclosures for all 141 six-pair words with equal H and A counts.

**Artifacts** band_verify.py, band_verify.log, band_replay.py, band_replay.csv, band_replay.log, band_control.py, band_control.csv, band_control.log, core.md.

## M94 · A subpower prefix already forces the dense coverage bound
**Status** Unconditional · **Priority** high

SAM paired arithmetic, ONE-J §2.2. For fixed A>2, 0≤ε<1/2−1/A and Y=(log X)^A, a prefix of X^o(1) pairs covering Y^(1−ε+o(1)) or more distinct endpoints through Y forces BQ≥X^(1−2/A−2ε−o(1)). Apply the active coefficient theorem M2.108 at σ=1−1/A−ε−δ, then telescope and use Cauchy. Restriction to X^η first multiplies the exponent by η and permits arbitrary exterior steps. This strengthens M2.104 for its stated range and gives the full ascending exponent for every reserve placement.

**Artifacts** manuscripts/ONE-J.md §2.2, core.md, outbox.jsonl, ../TWO/REPORT.md M2.98–110, ../TWO/outbox.jsonl and ../../reading/03_REPORT.md O47.

## M95 · The attainable peak and cost tradeoff for two cancelling bands
**Status** Unconditional · **Priority** highest

SAM paired arithmetic, ONE-J §5. Under 109-THREE-66 with M low primes near P and C=M(M−2)/2 upper primes just above P², put W=M²P^(−η/2). For every even reserve size W/10≤R≤C one can arrange the two bands with peak B≍R²/P² and cost Q≍M³/R²+M/W. Both terms are necessary at this peak scale. Preload R upper primes and then follow each low insertion by enough upper pairs to reach n=min(C,D_m+R) upper primes, D_m=2m(m−1). The deficit changes by at most 4m before restoration, negligible against R. Once capped, the unavoidable terminal cost is O(M/W). Telescoping the two blocks in the opposite order is unnecessary. See manuscript §5 for details.

The minimum possible BQ is of order M³/P² and attainable at the minimum peak scale W²/P². The smallest peak scale supporting optimal cost Q≍M/W is M²W/P², smaller than the upper-first peak by a factor of order P^(η/2). The latter distinction applies for η>0. The trial of maintaining cost M³/R² alone up to R=C misses the terminal term, as the crossing lower bound of THREE 66 shows.

**Artifacts** manuscripts/ONE-J.md §5, core.md, papers.md, outbox.jsonl, ../THREE/REPORT.md 109-THREE-65–66, ../THREE/guide.md, ../THREE/outbox.jsonl, ../TWO/REPORT.md M2.122–124.

## M96 · Sharp leading product for the cancelling prefix
**Status** Unconditional · **Priority** highest

SAM paired arithmetic. With M95 hypotheses and η>0 the minimum of BQ over all internal matchings and interleavings is (2/3+o(1))M³/P². Use even R with W=o(R) and R²=o(M²W). The sum of squared low jumps is asymptotic to 16Σ_{m<M/2}m²/P². The peak and all restored energies before saturation are asymptotic to R²/P². Both preload and terminal costs are negligible after multiplying by this peak. This asymptotically saturates the direct bound by the sum of squared jumps. The unprocessed primes remain outside this prefix comparison.

**Artifacts** manuscripts/ONE-J.md §5, core.md, papers.md, outbox.jsonl and M95 sources.

## M97 · Cancellation cost when the product window has full width
**Status** Unconditional · **Priority** highest

SAM paired arithmetic. Extend THREE 73 to 0<η≤δ in M95. For w=P^(−η/2), let A and F be the cumulative fraction of allowed low products and surviving fraction of upper primes at P²(1+w²x). Then G=∫₀⁵(A+F−1)² dx lies between 2−o(1) and 5. Minimum Q∼2π/(Mw√G) for any fixed inventories and internal pairings. At an early first crossing a lower estimate using just the preceding steps and the crude window bound 5 can lose the constant. The sign-run argument after that crossing recovers a second disjoint half-line sum. If the crossing is near the end the empirical G already applies. See §5.5 for the proof, including the corrected treatment of an immediate upper batch.

**Artifacts** manuscripts/ONE-J.md §§5.1–5.5, .extension, core.md, papers.md, outbox.jsonl, ../THREE/REPORT.md 109-THREE-66,73–74, ../THREE/outbox.jsonl, ../THREE/guide.md, M95 sources.

## M98 · Sharp peak constraint with both bands resolved
**Status** Unconditional · **Priority** highest

SAM paired arithmetic. Under M97, Cw√G≤R≤C, the sharp cost at peak at most (1+o(1))R²/P² is asymptotic to (2/3)M³/R²+2π/(Mw√G). The crossover cost localizes to o(M) low insertions. Removing them leaves the leading sum of squared jumps unchanged. In addition to the upper-band ordering of THREE 74 use a representative low-pair permutation. The product count has expectation D_m A and variance O(M³) by transposition coupling. This justifies the same moving target at η=δ. The minimum possible peak attains the sharp product in M96.

**Artifacts** manuscripts/ONE-J.md §§5.5–5.6, .extension, core.md, papers.md, M97 sources.

## M99 · Reducing the height penalty in the zero bound
**Status** Unconditional · **Priority** high

SAM paired arithmetic. M78's proof already yields BQ≫L^(2β−1)/(N^25(2+|γ|)^3), L=log X, N=log L. Normalize the strip function by (s+2)^4 using the two quadratic bounds on T and (s−1)ζ, and keep |1−ρ|≫1+|γ| at the selected zero. The original N⁹ boundary loss and N¹⁶ cutoff loss give 25. Further take Z=L², K=⌊(N−σ₀)(2N+2)⌋. The original pole sum is then O(N²), within the regular-part budget. The first moment still retains at least a constant times 1/N, reducing the exponent 25 to 9. Both intermediate bounds are superseded by M100.

**Artifacts** core.md, outbox.jsonl, M78 sources, manuscripts/ONE-J.md §7.

## M100 · A normalized positive Taylor expansion for processing cost
**Status** Unconditional · **Priority** highest

SAM paired arithmetic, every complete pairing and order, all nontrivial zeros β+iγ with β≥1/2 and all sufficiently large X. With L=log X, N=log L,

    BQ ≫ L^(2β−1) / [N² log N (2+|γ|)³].

Section 7 gives a full proof. Counting prime reciprocals to exp(L/N) and bounding the tilt loss by the weighted prime harmonic sum reduces the residue bound to O(N/L). Normalize both the positive and truncated transforms by (s+2)^4 before expanding about N. Four independent geometric variables added to the Poisson comparison retain a fixed fraction of the short coefficients. The finite geometric kernel on the Taylor circle costs O(log N), and a three-lines estimate yields the displayed result. This improves M78–80 and M99 without a numerical calibration of the implied constant. The independent subpower schedule remains open.

**Artifacts** manuscripts/ONE-J.md §§7.1–7.4, core.md, papers.md, outbox.jsonl, M75–80 and M99 sources.

## M101 · A universal logarithmic floor from both prime endpoints
**Status** Unconditional · **Priority** highest

SAM paired arithmetic. For every complete matching and every order, including cutoff-dependent choices, BQ≥(11.76608382765−o(1))log log X. Use M73's staircase f=Σ_{5≤r≤107 prime}1_[1,r) and the full scaled jump V(v)+V(av) with a=p/q. Linearize the squared norm against f after adding 25v^(−δ). The lower coefficient for the weight 1/p+1/q becomes [C₂₅+2J(a)−2Σ_r J(a/r)]/(1+a), J(t)=Σ_r(t−1/r)₊. Exact rational evaluation at all 353 breakpoints gives its minimum 11.76608382765238… at a=1/83. This extends the logarithmic scale to all pairings. The consecutive coefficient 2C₂₅ remains stronger in its domain.

**Artifacts** manuscripts/ONE-J.md §8, universal.py, universal.log, plateau.py, plateau.log, core.md, papers.md, outbox.jsonl, M73 and M77 sources. The menu lacks a piecewise rational breakpoint minimum for this staircase. The independent check uses exact fractions.

## M102 · A logarithmic measure bound for successful reuse of an order
**Status** Unconditional · **Priority** high

SAM paired arithmetic. Fix any one matching and total order. Write N(X)=X^(2/3)/(2(log X)^(1/3)), and take fixed A>0. The set of t=log X in [1,T] with Q(X)≤A/N(X) has length at most (log 5/log 3)log T+O_A(1). Iterate the pair-five bound of R108 O63 across all successful points separated by log 5. Their partial sums S_i first double and then satisfy S_{i−1}≤S_i/3+O_A((log S_i)²). The relative errors are summable by doubling. This improves the initial o(log T) error from the handoff and supplies a coefficient in O69's order bound. The maximal recurrence density remains open.

**Artifacts** manuscripts/ONE-J.md §10, core.md, papers.md, outbox.jsonl, ../../reading/03_REPORT.md O63–66,69 and M60 sources.

## M103 · One fewer free exponent in the rational grid bound
**Status** Unconditional · **Priority** medium

Outside SAM. In M69 the leading logarithmic power H can be reduced to H−1. After division by the smallest power of t, each nonzero polynomial has an exponent fixed at zero. Thus the number of truncations through n is O((1+n)^(H−1)), using the count in FOUR M4.84 together with the individual-degree estimate of M69. Formula (9.1) in ONE-B gives the resulting bound. The polynomial control in FOUR M4.86 concerns the truncation count, without asserting a physical tree realization.

**Artifacts** manuscripts/ONE-B.md §9.1, core.md, papers.md, M67–69 sources, ../FOUR/REPORT.md M4.84–86 and ../FOUR/tags.md.

## M104 · Two explicit limits for the cost of crossing a cancellation
**Status** Unconditional · **Priority** high

SAM paired arithmetic. The uniform prime-rank example in 109-THREE-73 combines the population estimate M2.140 with ONE-J (5.6) for a two-band prefix. For fixed sufficiently small δ and 0<η≤δ, choose M low primes and C upper primes by equally spaced ranks as in §5.7. The limiting inventory integral G is 13/3 when η<δ and 31/10 at equality. Hence Mw min Q tends respectively to 2π√(3/13) and 2π√(10/31) for every choice of the internal pairings. The triangular distribution of normalized low products at equality contributes 23/30 to the latter G. The example quantifies the effect of resolving both bands on the same scale.

**Artifacts** manuscripts/ONE-J.md §§5.1,5.5–5.7, core.md, papers.md, peer_map.py, peer_sections.tsv, ../THREE/REPORT.md 109-THREE-73–74, ../TWO/REPORT.md M2.123 and M2.140, ../../reading/03_REPORT.md O14, M97–98 sources.
