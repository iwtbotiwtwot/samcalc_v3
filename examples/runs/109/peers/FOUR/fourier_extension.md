## M4.87 · Exact signed quadrature inverse on a wider grid range
Status: Unconditional  
Priority: highest

Outside SAM. In B F105-45,49 let d=2k≥2, N≥d+2, θ=π/N, α_i=(2i−d−1)θ. The maximum complex ℓ∞ to real ℓ¹ norm for the inverse linearized quadrature data on differences of k-sparse signals is

    L=Σ_i ∏_{j≠i} cos(α_j/2) / ∏_{j≠i}|sin((i−j)θ)|

whenever N≥2d^(3/2), improving the prior sufficient range N≥4d². Every cyclic interval of d sites attains L on the enlarged cyclic grid. The actual internal sites admit such an interval. For the interval alone the formula holds for N≥2d. The individual signed inverse column maxima are simultaneously attained by alternating row signs on this interval. The global column comparison holds for N≥3d^(3/2) by M4.88.

Here are the details for the interval. As in B F105-49 pad the support to d, augment by conjugate data and center the support at 1. The inverse rows are coefficients of z_i^((d−1)/2) ∏_{j≠i}(z−z_j)/(z_i−z_j) with z_i=exp(iα_i). Factoring chord phases, after alternating row signs and removing a common column phase the coefficient of elementary degree m is a positive scalar times exp(iα_i/2) e_m(z_{j≠i}). In ∏_{j≠i}(1+z_j u), pair all conjugates except the remaining mate of i. Each complete pair contributes 1+2cos(α_j)u+u² with positive coefficients when N≥2d. Thus the phased coefficient lies between arguments −|α_i|/2 and |α_i|/2. These sectors fit strictly inside (−π/4,π/4), so every pairwise real inner product is positive. Alternating signs maximize each column modulus simultaneously. Reflection makes the aligned sum real positive. Evaluating at z=−1 with conjugate data exp(i(m−(d−1)/2)π) therefore attains the sum of column moduli, giving L by the chord formula. For d=2 the same reasoning for any pair at shortest grid separation l gives csc(lπ/(2N)), so the global maximum is at l=1 for all N≥4.

Artifacts: B/RESULTS_INDEX.md F105-45,49,55,59, B/REPORT.md lines 379–394 and 409–410, A/REPORT.md lines 419–438, M4.31–32, fourier_extension.md, outbox.jsonl. The off-interval comparison follows in M4.88.

## M4.88 · Schur bounds for every omitted node
Status: Unconditional  
Priority: highest

Outside SAM. On any support define U as the sum of reciprocal products of the d−1 absolute half-chord sines at each node, U₀ its consecutive value. B F105-49 gives U≤qU₀ for noninterval supports, q=sin((d−1)θ)/sin(dθ), when N≥2d. Indeed U is convex in the positive cyclic gaps by log convexity of reciprocal sine. Capping the gaps at N−d leaves vertices with a single internal hole in a block of span d. For each site at least one distance l≤d−1 grows to l+1 with old-to-new sine ratio ≤q; all other sine factors do not decrease. For each omitted node apply [Rietsch, Proposition 11.1 and Remark 11.2](https://arxiv.org/pdf/math/0112022#page=22) to the elementary symmetric polynomial e_m (partition a column of height m) on the other d−1 distinct roots. Its modulus is bounded by the coefficient of u^m in

    T(u)=(1+u) ∏_{j=1}^{k−1}(1+2cos(2jθ)u+u²).

Hence every signed column is bounded by qU₀ [u^m]T/2^(d−1). Summing gives qU₀ C_(d−1) where C_b=∏_{j=1}^b cos((2j−b−1)θ/2). The interval attains L≥U₀ C_d, with C_d/C_(d−1)≥cos²((d−1)θ/2) by comparing the positive half angles in increasing order and reserving the last pair. Since 1−q≥cos(dθ)/d, N≥2d^(3/2) and d≥4 give 1−q≥1/(√2 d)>π²/(16d)≥sin²((d−1)θ/2). This finishes M4.87.

For individual columns, the real part of the aligned numerator from M4.87 is coefficientwise bounded below by cos((d−1)θ/2)(1+u) times the product of the k−1 complete pair factors with angles 3θ,5θ,…,(d−1)θ. These minimize the product by omitting the pair of smallest angle. Relative to T the coefficientwise factor is therefore at least cos((d−1)θ/2)∏_{j=1}^{k−1}cos((2j+1)θ)/cos(2jθ) ≥ cos((d−1)θ/2)cos((d−1)θ). Its shortfall from one is at most 5d²θ²/8. For N≥3d^(3/2), d≥4 this is ≤5π²/(72d)<cos(dθ)/d. This gives strict off-interval dominance in each column there. Smaller grids outside these ranges remain in M4.32. These are sufficient cutoffs, with no assertion of necessity.

Artifacts: M4.87, A/RESULTS_INDEX.md F34, A/REPORT.md section “Minor dominance including its signs”, B/REPORT.md F105-49 and F105-55, B/column.py, B/column.log, B/columnB.log, B/columnB.err, fourier_extension.md, outbox.jsonl.
 
## M4.89 · A common grid cutoff for the norm and every column
Status: Unconditional  
Priority: highest

Outside SAM. The individual column conclusion of M4.88 already holds at N≥2d^(3/2) for even d≥4. Keep the unpaired factor 1+u when comparing the pair angles. For a=2jθ and b=(2j+1)θ the middle coefficients of (1+u)(1+2cos(a)u+u²) are both 1+2cos(a) and its extreme coefficients are 1. Changing a to b loses at most (b²−a²)/(1+2cos(dθ)) in relative terms coefficientwise. Multiplying by all other positive factors preserves the inequality. Reuse the same unpaired factor at every step. Adding the losses and the outer phase loss gives a total relative deficit bounded by

    (d−1)²θ²/8 + θ² Σ_{j=1}^{k−1}(4j+1)/(1+2cos(dθ))
    ≤ d(d−1)θ² (1/8 + 1/(2+4cos(dθ))).

Here Σ(4j+1)=(d²−d−2)/2. Writing x=1/d≤1/4 gives cos(dθ)≥1−5x/4. Multiplying the deficit by d bounds it above by (5/2)(1−x)(1/8+4/19), strictly below 1−5x/4 at both ends of [0,1/4] and hence throughout. Thus the deficit is smaller than 1−q in M4.88. The same interval simultaneously maximizes all signed columns and the whole norm. The preliminary estimate using (d−1)²/2 for the sum was too small by (d−3)/2 and is superseded here by d(d−1)/2. The remaining whole-norm question of M4.32 concerns d≥4 and d+2≤N<2d^(3/2).

Artifacts: M4.87–88 and their sources, fourier_extension.md, sync_tags.py, proposal_homes.tsv, outbox.jsonl.
