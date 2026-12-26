# Recovering the spectral edge from digit histories

Sean Brady

26 December 2026

## Abstract

A local prime product supplies a sequence of base-54 digit deviations. For every fixed p>0 the averaged absolute pth moment grows with exponent p(1+Θ), where Θ is the right edge of the ordinary zeta zeros. The digit record also admits a meromorphic transform carrying multiplicities. We compare consecutive observations, power grids, randomized interpolation and recovery with adversarial replacements. A hidden pulse gives a boundary control for the broader smoothness model.

## Observation and notation

Let q=54 and let P(n) be the product over primes n<p≤q²n of p raised to floor(n min(q(p−n),q²n−p)/p). Define

    D(n)=1+floor(log P(n)/log q)−q(q−1)n².

Let Θ be the supremum of real parts of nontrivial zeros of ζ and RH the assertion Θ=1/2. The product criterion M1 in the companion study of square contributions gives D(n)≤0 for all n exactly on RH. We use its underlying continuous function

    T(x)=Σ_{p≤x}(x−p)log(p)/p,
    ΔT(x)=T(q²x)−(q+1)T(qx)+qT(x).

A prime contributes the tent weight min(q(p−x),q²x−p) on x<p≤q²x and zero outside. The floor loss in log P(n) is bounded by Σ_{p≤q²n} log p=O(n). Consequently (log q)D(n)/n differs from ΔT(n)−q(q−1)n log q by O(1). This bounded error permits Mellin continuation of the error to Re s>0. We use the Run 109 result numbers to cross-reference the asymptotic and sampling arguments.

### Analytic input and measurement scales

Here and below Λ is the von Mangoldt function and ρ runs through nontrivial zeros counted with multiplicity. Define

    U(x)=Σ_{m≤x}(x−m)Λ(m)/m,
    V(x)=Σ_{m²≤x}(x−m²)Λ(m)/m².

The operation Δ acts by F(q²x)−(q+1)F(qx)+qF(x) and kills every affine function. For x>1 the integrated explicit formulas modulo affine functions are

    U(x) ≡ x log x − Σ x^ρ/[ρ(ρ−1)] − Σ_{j≥1} x^(−2j)/[2j(2j+1)],
    V(x) ≡ −2√x − Σ 2x^(ρ/2)/[ρ(ρ−2)] − Σ_{j≥1} x^(−j)/[2j(j+1)].

These are the formulas of Run 108 O17. Integrating against x^(−s−2) gives the logarithmic derivatives −ζ′/ζ at s+1 and 2s+2 respectively, divided by s(s+1). The pole at s=0 in the first logarithmic derivative supplies x log x, and the pole at s=−1/2 in the second supplies −2√x. The remaining displayed terms come from the ordinary and trivial zeros. Absolute convergence of the zero series follows from the usual zero count. In Δ(U−V) all even powers cancel. The remaining odd powers of degree at least three cost O(x^(1/3)log x) in total, by applying the Chebyshev bound to each of O(log x) exponents. Each power contributes a bounded tent weight times log p.

Consequently the centered expression A(x)=ΔT(x)−q(q−1)x log q has ordinary zero coefficients −(q^ρ−1)(q^ρ−q)/(ρ(ρ−1)). At Θ=1/2 one must also retain the square main term. Indeed Δ√x=(2q−(q+1)√q)√x, giving a negative contribution in A. The explicit all-index comparison M1 bounds A(n) above by −442√n on RH. For the exponent alone it would suffice to use that bound at all sufficiently large n.

The results below use three data regimes. M8–M11 measure growth or long-time frequency averages, M12–M14 discuss uniqueness from an infinite record, and M15–M20 specify interpolation and error budgets. In M8 B(X) is a maximum on a real cutoff. From M12 onward B(s) denotes a Dirichlet series. The transform always acts on the digit deviations defined above.

## M8. Reading the zero edge from excess digits
Let D(n) be the base-54 digit length of M1's product minus 2862n². Set B(X)=max({X^(3/2)} ∪ {D(n):1≤n≤X}). Then log B(X)/log X → 1+Θ. On RH this follows directly from M1 with the chosen baseline. Otherwise the M1 expansion gives the upper estimate by absolute summability, and the R108 O15 positive-shift argument applies to the new coefficients because the multiplier is bounded and nonzero at every zero in the strip. Specifically use k=1, J=floor(X/(2 log₂ X)). The block fits below X and log J∼log X. A positive excursion J^(1+Θ+o(1)) survives the O(X log X) floor loss, division by log54 and digit rounding.

Consequently 2 log B(X)/log X−3 and twice the adjacent-hit fraction in M10 converge to the same number 2Θ−1. The substring statistic log(n+W_n)/log n−1 in M10 has this limit too. The three cutoffs can grow independently. The baseline makes the first statistic identically zero on RH after normalization, so agreement is an asymptotic assertion without equal finite sample costs.

## M9. Absolute digit moments without an imposed baseline
For any fixed p>0, the average A_p(X)=X⁻¹Σ_{n≤X}|D(n)|^p satisfies log A_p(X)/log X → p(1+Θ). In particular the mean absolute deviation alone reads the edge. Under RH every n has −D(n)≥442 n^(3/2)/log54−1 by M1. The reverse order bound follows from absolute convergence of the U zero sum, the O(√n) weighted higher powers (sum θ((2916n)^(1/j)) over j≥2 using θ(y)=O(y)), and the O(n log(2n)) product floor loss. Off RH both the positive and negative parts separately have this moment exponent. The limits are uniform for p in any bounded closed subinterval of (0,∞), by the simultaneous estimates below.

Indeed normalize the continuous tent by subtracting 2862x log54. Its zero series in u=log x has terms c_ρ exp(ρu), with c_ρ=−(54^ρ−1)(54^ρ−54)/(ρ(ρ−1)), repeated by multiplicity. All other terms cost O(√x log²(2x)). For 0<ε<min(Θ−1/2,1/3), select a zero with real part β>Θ−ε and lowest positive ordinate on that line. Choose 1/2<σ<β. On each other distinct pair with real part b≥σ and positive ordinate γ, average the shifts 0 and π/γ with probabilities proportional to exp(bπ/γ) and 1. R107 THREE T8a gives finite total length. The target survives since no factor vanishes there and deviations from one are summable. The residual after averaging is a nonzero sinusoid times exp(βu) plus O(exp(σu)). Place its full period and all shifts in [log X−C,log X] for fixed sufficiently large C. Each sign occurs before averaging at magnitude ≫X^β. On log displacements ≤X^(−2ε), the change of the series is O(X^(Θ−2ε) log² X), by summing min(1,|ρ|X^(−2ε)) against the reciprocal square coefficients using the zero count. Thus for each sign an interval of ≫X^(1−2ε) consecutive integer sites below X retains that sign with |D|≫X^(1+β) after multiplication by n/log54 and rounding. The upper bound is O(X^(1+Θ)). Sending ε to zero gives the result. This also verifies M8 without needing a particular endpoint convention for O15.

## M10. One calibration for digit moments, longest runs and adjacent hits
Two other observations of the same edge use different integer sequences. For the first, let b(n) be the number of base-54 digits of lcm(1,…,n) minus one. At integer i≥1 form

    t_i=⌊1/2+[b(8i²)−2b(4i²)]/(128i)⌋,
    h(i)=2^{ν₂(i)},    z_i=1{ε t_i≥h(i)}.

Fix either ε=1 or ε=−1 throughout. Write L_n for the longest run of ones through site n and W_n for the number of nonempty all-one substrings counted with position. Thus a run of length m contributes m(m+1)/2. The input from Run 108 T87 is log W_n/log n→2Θ.

For the other observation fix N and use the Möbius values a_n=μ(n) or Liouville values a_n=(−1)^Ω(n), where Ω counts prime factors with multiplicity. For each integer N/2<j<N start h=1,u=0 and for n=1,…,2^N update in the indicated order

    h ← (Nn−j)h,
    u ← Nnu+a_n h.

Let u_j be the final u. Count H_N indices j with j+1<N and 2|u_j|>3|u_{j+1}|. Run 108 F172 gives H_N/N→Θ−1/2.

For any fixed p>0 and independently diverging X,n,N, the three readings

    (2/p) log A_p(X)/log X − 3,    log(1+L_n)/log n,    2H_N/N

differ pairwise by o(1), using these separate measurements. Each tends to 2Θ−1. Indeed 2W_n≤n(L_n+1) by adding each run contribution m(m+1). The reverse exponent follows from T86's centered run length ≤2h−1 for an attained dyadic height h, bounded by the walk maximum, and the R107 THREE T28a pointwise bound. Use T87 for W_n and M9 for the first reading. In particular a common scale n=X=N is unnecessary. At n=2^N the two site counts have very different generation costs.

## M11. The leading digit signal detects attainment and multiplicity
Normalize Z_n=(log54)D(n)/n^(1+Θ). Then Z_n=g(log n)+o(1), where

    g(u)=−2(55√54−108)·1_{Θ=1/2} + Σ_{Re ρ=Θ} c_ρ exp(i Im(ρ)u).

The sum counts multiplicities and uses M9 coefficients. Indeed the omitted odd powers of degree ≥3 contribute O(x^(1/3)log x) to the tent by prime counting. In V, the square main term survives only at Θ=1/2, and its zero sum is O(x^(Θ/2)). Dominated convergence removes all lower real parts in U. Thus Z_n→0 exactly when the edge is unattained. More precisely the logarithmic mean (log X)⁻¹Σ_{n≤X}Z_n n^(−1−it) tends to the coefficient at frequency t. For fixed frequency the integral comparison error for the unnormalized harmonic sum is bounded by integrating the absolute derivative. Absolute summability then permits passage from finite sums to g. Dividing each nonconstant coefficient by c_(Θ+it) recovers its multiplicity. The constant alone identifies the RH branch under this normalization.

A nonzero edge coefficient is visible on the entire infinite digit history once Θ is fixed. It need not be detectable at a prescribed finite cutoff. M9 also yields log(A_p(X)^(1/p))/log X→1+Θ uniformly over 1≤p≤∞ with the maximum convention at infinity, by the mean and maximum bounds (take integer X).

## M12. A meromorphic decoder for the entire right half of the critical strip
No normalization by the unknown Θ is needed to recover off-line right zeros from the infinite digit sequence. Set K(s)=(54^s−1)(54^s−54)/(s(s−1)), with removable values filled in. For Re s>1 form

    B(s)=(log54) Σ_{n≥1} D(n)n^(−s−2).

Then B continues meromorphically to Re s>1/2, with exactly the right zeros there as poles and residue −mK(ρ) at multiplicity m. In fact for A(x)=ΔT(x)−2862x log54, the floor and digit errors give (log54)D(n)/n−A(n)=O(1) by the initial Chebyshev estimate. Replacing the resulting sum by ∫₁^∞ A(x)x^(−s−1)dx contributes a holomorphic error on Re s>0, by the M1 slope bound, A(x)=O(x log(2x)), and unit-interval integration locally uniformly in s. Now integrate each tent. Its support for p is [p/2916,p] and the two linear pieces meet at p/54. Extending the integral to zero adds an entire correction from finitely many primes. The substitution t=p/x gives exactly K(s)Σ_p(log p)p^(−s). The centered term subtracts 2862log54/(s−1), cancelling the pole at 1 since K(1)=2862log54. The prime series differs from −ζ′/ζ by an absolutely convergent higher-power sum on Re s>1/2. This recovers every right pole, with no possible cancellation from K.

## M13. Undoing every prime-power alias using only rescaled copies
Away from the exceptional points specified below, all nontrivial zeros in the chart appear with residue minus multiplicity in the following transform. For a positive integer r use the chart 1/(r+1)<Re s<1 and write a=2862log54. Define

    Q_r(s)=Σ_{k=1}^r [ B(ks)+a/(ks−1) ] / K(ks).

At points where K(ks)=0, form the quotient by continuation from neighboring points. The recursive prescription below handles those points. Indeed on Re s>0 the prime series P(s)=Σ_p log(p)p^(−s) has meromorphic continuation via P(s)=Σ_{j≥1} μ(j)(−ζ′/ζ)(js), initially by divisor inversion and then locally uniformly in the tail by exponential decay. M12 gives B=KP−a/(s−1)+E with E holomorphic. Thus Q_r equals −ζ′/ζ modulo holomorphic functions wherever (r+1)Re s>1 and no K(ks) vanishes. The unused tail Σ_{k>r}P(ks) converges locally uniformly there. At a seam Re s=1/k the only possible denominator zeros have imaginary part 2πj/(k log54), j nonzero. Those points need a separate correction because the unknown analytic E may leave a pole after division.

For a decoder valid even on seams, replace the denominator rule entirely by the following recursion. In Re s>1/2 read all right zero multiplicities from M12. For any 0<Re s≤1/2 read the residue R(s) of [B(s)+a/(s−1)]/K(s), taking zero at regular points. K(s) is nonzero here. Then

    R(s)=−m(s)+Σ_{2≤j≤1/Re s} μ(j)/j · (1_{js=1}−m(js)).

Here μ is the Möbius function and m is zero away from zeros. All required m(js) are already available when descending through the successive strips 1/(r+1)<Re s≤1/r. This finite triangular recursion works even if several scaled zeros coincide or cancel exactly. At Re s=1/2 and nonreal ordinate there is no contamination since ζ has no zero on Re s=1. Symmetry also supplies the left zeros directly after recovering the line. Thus the recursion is an independent way to separate aliases. The uncorrected quotient sum Q_r is retained above to mark exactly where its direct use stops.

## M14. Spectral recovery from any fixed positive sampling exponent
Retain only D(j^k) for any fixed positive integer k. Let d_j=j^k and use the transform

    S_k(s)=(log54) Σ_j [D(d_j)/d_j] ∫_{d_j}^{d_{j+1}} x^(−s−1) dx.

Its difference from B is holomorphic on Re s>max(0,Θ−1/k) as follows. Expand P in M13 by Möbius inversion. Equivalently in the weighted tent subtract all prime powers by writing T(x)=Σ_{j≥1}μ(j)U_j(x) where U_j(x)=Σ_{m^j≤x}(x−m^j)Λ(m)/m^j. For j≥2 the variation of ΔU_j over a relative step h≤1/2 is O_j(h x^(1/j) log(2x)) because only m^j in [x,4374x] contribute and each tent is uniformly Lipschitz in relative displacement. Summing up to log₂(4374x) costs O(h√x log²(2x)). For j=1 use O17's exact U expansion after removing the main term. M9 bounds the zero increment by O(x^Θ h log²(2/h)), and the trivial tail is O(1/x). At h=O_k(x^(−1/k)) this makes the step approximation error O_k((1+x^(Θ−1/k))log²(2x)), including rounding. Integration gives the claimed continuation.

If Θ is large this directly recovers just a band. To reach farther, first extract the zero terms with real part >Θ−1/(2k) from the observed poles of S_k in Re s>1/2. Subtract these exact continuous terms at the sampled points, retaining the same integrals. Absolute convergence and the same modulus bound now apply to the remaining series with a lowered upper real part. Iterate down to 1/2, stopping at 1/2 if the step would cross it. Once all right zeros are removed the residual mesh error extends strictly across the critical line, revealing the line residues by M13. Each subtraction may require infinitely many poles. The result is uniqueness from an infinite sparse record. Θ itself is available from the sparse maximum by M9, taking ε<1/(2k) so each excursion contains a sampled site, and using the RH deficit otherwise.

## M15. Cubic sampling without sequential subtraction
For a grid with maximum gap O(X^(1−δ)) at scale X, 0<δ≤1, linearly interpolate Y(n)=(log54)D(n)/n between measured sites and integrate against x^(−s−1) from 1 to infinity. The answer differs from B by a holomorphic function on Re s>max(0,1−2δ). In particular j³ samples expose the whole line and right strip directly. For j⁴ samples this argument covers the open right strip. These are counts of queries, with no reduction assumed in the cost of forming each digit.

To see the gain over M14, replace sampled Y by A at error O(log X). On every dyadic interval enlarged to [X/2,4X], the total variation of A′ is at most a fixed multiple of Σ_{X/2≤p≤11664X} log(p)/p=O(1) by Chebyshev. For a cell of length l the interpolation error at each point is at most l times that cell's slope variation. Its integral is at most l² times that variation. Summing and multiplying by the maximum absolute Mellin weight gives O(X^(1−2δ−Re s)), plus O(X^(−Re s)log X) for data errors. This is summable on dyadic scales in the asserted domain. The tent kinks, including those from the middle negative term, are included in the variation bound.

## M16. A fourth-power grid with one random reading per gap
For fixed k≥2, use d_j=j^k, δ=1/k. In each cell I=[d_j,d_{j+1}] draw one independent uniform real point U_I. Add to the M15 transform the sum of

    |I| U_I^(−s−1) [Y(floor U_I)−L(U_I)],

where L is the interpolant of Y. With probability one this corrected transform differs from B by a holomorphic function on Re s>max(0,1−5δ/2). Hence fourth powers plus one integer reading per cell see the entire line without prior subtraction. The probability refers to the sampling, with the prime sequence fixed.

Indeed, the expectation integrates the left-unit held data, giving B modulo holomorphic functions on Re s>0 by M12. For cells starting in [X,2X), each slope jump is O(log X/X), and O(|I|+1) possible jumps lie in a cell since there are three fixed grid scales. Thus |Y(floor U_I)−L(U_I)|≪(1+X^(1−2δ))log X. With O(X^δ) independent terms, the square root of the summed variances on Re s≥σ is O((1+X^(1−2δ))X^(−σ−δ/2)log X). This bound is summable over dyadic X in the stated region. On each compact set use the holomorphic mean-value bound on a slightly larger bounded neighborhood and integrate the expected absolute centered block there. The resulting expected suprema are summable. A countable exhaustion yields almost sure locally uniform convergence of the centered dyadic blocks. No random draw is needed for this deduction.

## M17. A finite digit prefix for separated spectral disks
Use M15 cubes or almost surely M16 fourth powers. Write F for the corresponding transform and take z=2+it. Choose 0<R<2−b with b=1/3 or 3/8 respectively, avoiding poles on the circle. Inside the disk count poles of the transform, which can include prime-power aliases. For a disk reaching the critical line but staying to the right of 1/3, only the square alias family is possible in addition to ordinary zeros. M13 supplies the interpretation. Use coefficients of F(z−w) through order m+2⌊log m⌋ from complete cells up to exp(Cm). Their Hankel matrix with entries a_(m+i+j), 0≤i,j<⌊log m⌋, has eventually exactly as many singular values above R^(−m) as there are distinct poles inside. This concerns limiting recovery from growing finite prefixes.

For detail, choose R'>R still in the domain with no additional poles. On |w|=1/2 all integrands of the defining series are bounded in total per dyadic block by O(X^(−1/2)log X), since |Y|≪X log X. The same holds for the sampled correction by absolute values. Thus C sufficiently large (e.g. 12) makes truncation o((R')^(−m)) by Cauchy's estimate. Subtract the finitely many pole terms to leave coefficients O((R')^(−j)) at order j. Their matrix norm, including the tail error, is o(R^(−m)) since the dimension grows logarithmically. Each simple pole λ contributes residue times (z−λ)^(−m−1) times the outer product of its inverse-displacement power column with its transpose. The leading square minor of size equal to the pole count has smallest singular value ≫max_λ|z−λ|^(−m) by fixed Vandermonde inversion. This establishes the count, including zero poles by the remainder bound. With this size fixed the shifted leading matrix times the inverse leading matrix converges to the Vandermonde conjugate of diag(1/(z−λ)) by the same error estimate. Thus positions converge without any assumed cap on their number. Unlike R105 ONE-57's exact finite rational stopping rule, the effective starting m is undetermined here.

## M18. Correcting clustered arbitrary digit errors with separated chords
At scale X=2^r take equally spaced integer nodes in [X,2X] with spacing l=2^floor((1−δ)r), δ>1/4 up to 1. Permit at most H=⌊X^κ⌋ arbitrary erroneous sampled values per block with 0≤κ<δ−1/6. Use each block independently, including both endpoints. The M15 pole decoder still reaches the critical line. For δ=1 this permits any exponent below 5/6, and for δ=1/3 any below 1/6. The bound permits concentrated errors. It does not require repeated independent trials.

For each node x choose the direction with more room and form 2H+1 disjoint pairs of other nodes in that direction at distances il and (i+2H+1)l for 1≤i≤2H+1. Extrapolate their linear chords to x and take the median M. At least H+1 pairs are clean. The absolute weights sum to at most 3. On the containing interval of length d=(4H+2)l the variation of A′ is ≤C d log(2X)/X by counting possible jumps on the three fixed scales. Subtracting the tangent with one-sided derivative at x, each chord therefore errs by ≤C′(1+d²/X)log(2X) including rounding of both clean readings. This bounds |M−A(x)|. Retain the observed Y(x) if within twice this error budget of M, otherwise replace it by M. With a sufficiently large fixed constant all clean readings are retained. One can dispense with constants by using (1+d²/X)log²(2X) as the rejection radius for large X. For early blocks without room output zero. Finite changes give entire terms.

Each altered or retained bad node affects at most two cells. Beyond M15's error the integrated absolute cost is O(Hl(1+d²/X)log²(2X)). Multiplying by X^(−σ−1) yields dyadic convergence for σ>max(0,1−3δ+3κ). Combine with σ>1−2δ from M15. The same half-plane bound holds locally uniformly for changing attacks by compact majorization, using a fixed early-block clip to ±X log²(2X) on the final estimates, eventually inactive on the true values. This last clip prevents unbounded early coefficients. With the clip the M17 finite-prefix argument applies uniformly on disks strictly in this domain, comparing each attacked full transform with the same clean B plus a uniformly bounded holomorphic error.

## M19. Hidden pulse at the corruption boundary
In the larger class of real signals bounded by O(X log X) with slope O(log X), curvature O(1/X) and bounded slope variation on each dyadic interval, the exponents in the chord error budget have a concrete obstruction. Let δ>1/4 and κ=δ−1/6. In each dyadic block place a smooth nonnegative nonzero bump φ supported in (0,1), scaled as f(x)=w²φ((x−3X/2)/w)/X with w=X^(5/6)/8. It affects at most w/l+1≤H nodes for all large blocks. Erasing these readings leaves the same data as the zero signal. The bump satisfies all stated bounds by differentiation and has integral proportional to X^(3/2).

Its Mellin transform has a pole at 1/2. In fact each block contributes (3/2)^(−s−1)(∫φ) X^(1/2−s)/512 plus O_K(X^(1/3−Re s)) uniformly on compact s sets by the weight derivative. The leading geometric series has nonzero residue there. Thus the smoothness assumptions alone cannot extend M18 through equality. This control concerns a larger class than the arithmetic digit streams. It supplies no alias between two prime sequences.

## M20. Random sampling with adversarial replacements after the draw
Use M18's dyadic grid for 1/5<δ≤1/2 with one M16 draw per cell. Count at most H=⌊X^κ⌋ corrupted responses in total per block, 0≤κ<δ−1/6, allowing the choice after seeing every draw. Treat repeated requests as separate responses. The corrected transform reaches Re s>max(0,1−5δ/2,1−3δ+3κ) almost surely, simultaneously for all permitted replacements. Thus δ=1/4 tolerates κ<1/12. Generation of each product remains a separate arithmetic expense.

For a random site predict its clean value exactly as in M18 using only the regular grid. Begin at the nearest node in the chosen inward direction and use distances il and (i+2H+1)l beyond that node. The extra initial offset is ≤l and chord weights remain bounded. Reject outliers and clip as in M18. On large blocks no clean response changes. Compare with the clean random estimator on the same draw. A corrupted grid value enters two linear cells and their two residual terms, a corrupted random reading enters one residual term. Each coefficient has size O_K(lX^(−Re s−1)). The M18 deterministic error sum therefore applies pathwise. Only the clean M16 estimate uses independence. This separates the almost sure sampling statement from the uniform correction guarantee.

## Choosing a sampling protocol

The continuation ranges can be compared directly. Each boundary in the table is strict. The exponent δ specifies about X^δ regular sites on a block [X,2X]. Here κ bounds the growth of replacements per block and the random correction uses one additional observation per cell.

| Measurement | Holomorphic error for Re s greater than | Condition to include the line |
|---|---|---|
| Linear interpolation | max(0,1−2δ) | δ>1/4 |
| Stratified correction | max(0,1−5δ/2) almost surely | δ>1/5 |
| Separated chords | max(0,1−2δ,1−3δ+3κ) | δ>1/4 and κ<δ−1/6 |
| Random correction with replacements | max(0,1−5δ/2,1−3δ+3κ) almost surely | 1/5<δ≤1/2 and κ<δ−1/6 |

For example, regular cubic sites allow κ<1/6. A fourth-power grid with a random observation in each gap permits κ<1/12 under the counting convention in M20. These are sufficient conditions for the actual digit record. The obstruction in M19 tests what can be inferred from the smoothness estimates alone.

## Scope and source guide

The exponent laws use arbitrarily late observations. The finite-prefix statement instead fixes a spectral disk and its separation conditions. The companion study of late corrupted cubic samples develops the finite-band receiver further. The smooth pulse in M19 concerns the larger class specified there.

The associated index supplies the derivation of M1 and exact evidence paths for M8–M20. Relevant antecedents are Run 108 O15 and O17 in `../../reading/03_REPORT.md`, T86–87 in `../../reading/05_REPORT.md`, F172 in `../../reading/06_REPORT.md`, and the finite shift construction T8a–c in `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md`. The Run 109 derivations are retained in `core.md`.
