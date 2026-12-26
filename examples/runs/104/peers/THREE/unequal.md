
## General result | Unequal shapes and independent exponent [PROVED]

The preceding moment argument and an endpoint rescaling remove the last matching restriction. On [−1,1] use

    f(t)=(1+t)^(p−1)(1−t)^(q−1),     p>q>0,
    R(w,D)=∫ f(t)[D+(t−w)²]^(−ν)dt,   ν,D>0.

Reflection covers q>p. The right maximum is unique and globally dominant. **A second mode exists for some scale exactly when p<min(1,ν+1/2).** In that case there is one threshold D_f. For 0<D<D_f there is one additional left maximum and one minimum between it and the center. They meet in a stationary inflection at D_f and disappear. Thus for Student noise of any positive degrees of freedom (ν>1/2), two modes survive weak smoothing exactly when both endpoint densities diverge. The response for ν≤1/2 is a kernel average without a probability normalization on the real line.

### Critical curves

Set a=(p+q)/2, δ=(p−q)/2. Use the previous notation with f replacing the symmetric weight. On the right use position w>0 and bias η=δ. On the reflected left use w>0 and η=−δ. Write l=(1−a)w+η. The derivative of (1−t²)f is 2(η−at)f in these oriented coordinates. The preceding integrations at X=0 give

    (ν+1)AC=wK+l,
    (A+4w²D/A)K=βM−D−4Dw l/A.                        (2)

These are again identities up to smooth multiples of X. The update is explicit because the new term in the second integration is 2ηX.

First suppose p<1. On the right the paired difference f(w+s)−f(w−s) is positive for 0<s<1−w, then negative out to 1+w. Indeed f is increasing for positive t and f(t)>f(−t) there. On the reflected left the log ratio on the paired part is

    2(1−p) atanh(s/(1−w)) − 2(1−q) atanh(s/(1+w)).

The ratio of the two atanh terms increases strictly from (1+w)/(1−w) to infinity. This follows by cross multiplying their power series derivatives and pairing indices, since ratios of corresponding coefficients increase geometrically. Thus when l≥0 the difference is positive on the paired part and negative on the remaining tail. When l<0 there can be two changes, so the single-crossing argument alone is insufficient. A preliminary draft incorrectly excluded this region. The argument below accounts for it.

On either side with l≥0 a zero of X has X_D<0 by the same decreasing weight argument. At fixed w every such root is unique. These roots form smooth graphs D(w) over open subintervals. Every interior stationary point of a graph is a strict maximum: at X=K=0 equation (2) requires β>0, C>0, M_w<0 and (w l/A)_w>0. Thus K_w<0, giving X_ww<0 and D''<0 exactly as before. In particular at l=0 any zero has K>0 by the first identity.

On the right, for each fixed D the sign at w=0 is positive by reflection, and at 1 negative. At large D the sign at any fixed w is that of μ−w with μ=δ/a the source mean (unless equal). Thus the graph can only exist for w>μ: for w<μ a root crossing down with increasing D is impossible, and at μ openness excludes a root. Near μ from above, roots exist and tend to infinity because X(μ,D)>0 for each finite D. A graph there cannot turn upward as all stationary points are strict maxima. To exclude disconnected components, observe that for each fixed interior w>0 there is positive X at sufficiently small D when ν≥1/2 by f'(w)>0. When ν<1/2 and β>0 the compact argument following (1) works on any [0,w₁] since X(0,D)>0, M/D diverges uniformly, and the last term of (2) is O(D). When β≤0 all zeros cross down in w by (2) directly. This proves right uniqueness. Reflection proves dominance.

On the reflected left the large-D sign is always negative. If p≥ν+1/2 compare to symmetric shape p: the ratio of reflected density to symmetric density is (1+t)^(q−p), decreasing. Multiplying the symmetric derivative integrand by this factor gives a strictly smaller result than multiplying by its value at w, since the integrand has sign t−w. The symmetric theorem therefore excludes a left mode.

For p<min(1,ν+1/2) and ν≥1/2, X is positive at small D at every fixed w>w₀ by the paired derivative argument. For ν<1/2 the sign at D tending to zero is that of the finite paired integral

    J(w)=∫₀^∞ [f(w+s)−f(w−s)] s^(−2ν−1) ds

with the reflected density extended by zero. This limit follows by domination using cancellation at s=0. Near w=1 put ε=1−w and s=ε y. Dividing J by ε^(p−1−2ν) gives a limit of

    2^(q−1) ∫₀¹ [(1−y)^(p−1)−(1−y)^(2ν−p)] y^(−2ν−1) dy >0.

Indeed the negative half before substitution has factor (1+y)^(p−1) for y>0. Substitute y=x/(1−x) there. A common small cutoff changes by O(cutoff²), with vanishing cost because 2ν<1. For passage to the limit the paired difference is uniformly O(y) near zero, the endpoint y=1 is integrable, and for 2<y<1/ε the tail is bounded by a constant times y^(p−2−2ν). The remaining region s≥1 has bounded original mass and vanishes after division.

**The two-change region.** On the reflected left let w₀=δ/(1−a), so l=(1−a)(w−w₀). Assume p<min(1,ν+1/2), hence β>0. We prove every zero with 0<w<w₀ has K>0. Suppose first K<0 at a zero. Then C<0 by (2), hence X_D>0. Following the implicit graph through this point in the region K<0 gives D'=−K/X_D>0. The maximal such segment has two finite ends, each with K=0 and 0<w<w₀:

* D is bounded above by the uniform large-D negative sign on this closed position interval (the reflected mean is negative). A positive limiting D cannot reach w=0 or w=w₀ by the strict central sign and the l=0 result. At an interior limit with K≤0, C<0 ensures continuation.
* A zero-scale limit at the lower end is impossible. For ν<1/2 the compact M/D bound gives K>0 at small scales. For ν≥1/2 the local derivative is strictly negative throughout any compact interval [0,w₂] with w₂<w₀. The divergent negative short-distance contribution dominates uniformly there by the paired estimate used above.

At X=K=0 on this segment boundary differentiation of (2) at fixed D yields

    (A+4w²D/A) K_w = −(2D/A)[(β+3+4w(w+l)/A)l+2(1−a)w].

Thus K_w has the sign of L−2 with

    L=(w₀−w)(β+3+4w(w+l)/A)/w.

At the lower end L≤2 and at the upper end L≥2, since D'=0 there. But L decreases strictly with w at fixed D. Indeed set y=w/√(1+D), m=w₀/√(1+D). Then

    L=(β+3)(m/y−1)+4(m−y)y/(1−y²)−4(1−a)(m−y)²/(1−y²).

The derivative of the second term is at most 4m/(1+y)² by m≤1. The third contributes at most 8m/(1+y)² since (m−y)(1−my)≤m(1−y)². Their sum is smaller than 3m/y². Moreover L≤2 forces w+l>0. If w+l≤0, then w≤1/2, (w₀−w)/w≥1 and 4w(w+l)/A≥−4w(1−2w)/(1−w²)>−1. Once w+l>0 it stays positive to the right and increasing D also decreases L. This contradicts the endpoint inequalities.

Finally an isolated K=0 with l<0 would have C<0 and lie on a smooth graph with K≥0, hence K_w=0 and D'=D''=0 there. The differentiated identity then gives K_ww<0 by strict negativity of L_w at L=2. To justify this differentiation, the formula for K_w on the graph differs from its displayed value by smooth multiples of K and D' after substituting (2) and M_w. Both terms have zero derivative at the putative contact. This excludes even a tangency and proves the assertion.

**Joining the regions.** On w>w₀ there are no gaps in the positions admitting a scale root. For ν≥1/2 all these positions admit one by the positive local derivative at small D. For ν<1/2 the preceding endpoint limit guarantees existence near 1. On each compact [w₀,w₁] with w₁<1, equation (2) gives K>0 at every zero for sufficiently small D by uniform divergence of M/D. Hence if a position admits a root then every larger position below 1 does too: take D so small that X is positive at the first position and all intervening zeros would cross upward.

The graph over w>w₀ tends to zero at 1 by the strict endpoint sign and boundedness of D. At its lower end it either tends to zero or extends to a positive root at w₀ with positive slope (K>0 and X_D<0). Indeed any positive subsequential limit forces continuation by the implicit function theorem. It has exactly one maximum since all interior stationary points are strict maxima. For each fixed D the region 0<w≤w₀ starts with X negative and admits only upward crossings, so it supplies exactly the missing upward crossing if the graph starts above D, including a crossing at w₀ for equality. All other crossings are determined by the two monotone pieces of the graph. This proves the stated count and merger.

### Remaining density shapes

If p≥1>q the source increases, excluding a left mode. For right uniqueness set y=(t−w)/(1−w), L=(1+w)/(1−w), h=D/(1−w)². The derivative sign is that of

    ∫_{−L}^1 y (1−y)^(q−1) (1+y/L)^(p−1) (h+y²)^(−ν−1) dy.

At any zero increasing h strictly lowers the sign by pairing ±y (positive short-distance differences and a negative tail, with the multiplying ratio increasing in |y|). Increasing L then preserves negativity: the ratio of new to old (1+y/L)^(p−1) is decreasing in y, equals one at zero, and the new interval adds only negative mass. Both h and L increase with w. For q≥1 the log-concavity proof in the matched section applies to every ν. This completes the proof.
