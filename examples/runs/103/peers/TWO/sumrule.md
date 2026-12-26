## A jump sum rule and an exponential denominator cost

For v>0 let j(U)=λ₊(U)−λ(U) at each reduced rational U in [0,1). Include j(0)=√(4+v²)−2, obtained from one high site in a long zero background by the one-defect Green function. Then

    Σ_{q≥1} Σ_{0≤p<q, gcd(p,q)=1} j(p/q) = v.

In particular, the optimum rises strictly between any two distinct rational densities, yet **all of its rise is accounted for by jumps**. A finite list of short periods can miss almost the whole sum.

Here is the argument. Let U<V be Farey neighbors and P their mediant. At λ(P) the parent traces satisfy x−y=v as derived above. Also y≤2. Indeed deleting the last vertex from the V cycle leaves an open path contained in P. Its top eigenvalue is below λ(P) by proper principal restriction and at least the second eigenvalue of V by interlacing. For a single-site V use λ(P)<λ(V) directly. Hence det(λ(P)I−H_V)≤0. This bounds x≤2+v. Since the trace of U is convex and increasing past λ(U), by its product of shifted eigenvalues plus two,

    λ(P)−λ(U) ≤ v j(U)/(√(4+v²)−2).

The open jump intervals are disjoint by monotonicity. Consider any point in [2,2+v] outside those intervals and all their endpoints. Bisect the Farey pair 0/1,1/1 repeatedly by mediants, keeping the pair straddling the point in spectral order. Both sides must change infinitely often by the one-sided limits proved above. Whenever the upper side changes to P, the interval [λ(U),λ(P)] containing the point loses at least the fixed fraction (√(4+v²)−2)/v to the jump at U. These intervals shrink to zero since infinitely many distinct disjoint jumps have lengths tending to zero. Thus no such point is a Lebesgue density point of the remainder. The endpoints form a countable set. The density theorem gives zero remaining length, yielding the identity. The integer right limit used here follows also by period-one trace. For the integer left limit a cycle with one low site contains a constant open path of diverging length.

For period q the edge derivative satisfies z′(λ₀)≥q². In fact for a positive Perron vector u,

    z′(λ₀) = (Σuᵢ²) Σ 1/(uᵢuᵢ₊₁).

Conjugate the singular shifted matrix by diag(u) to a cycle Laplacian with weights uᵢuᵢ₊₁. Each cofactor of the Laplacian sums products omitting one edge. Undo the conjugation and sum cofactors, then use Cauchy and Σuᵢuᵢ₊₁≤Σuᵢ². The one-site case is direct. Convexity gives j(p/q)≤(√(4+v²)−2)/q². Thus the fraction captured through denominator N is at most v(1+log N)/4 by the harmonic sum. Capturing half requires N≥exp(2/v−1). For v=1/81, even all denominators up to 3¹⁰⁰ capture at most 34.22 percent. This is a necessary size bound for period enumeration, not a cost lower bound for other algorithms.

The same argument applies to the optimized first loss in the port model. Let G(α) be the latest onset at gap density α=s/r>0. On any compact positive density interval, all thresholds are inside (g₀,32/65), uniformly away from the ends by monotonicity. At g=G(U) write W=t[λI−J−v diag L] with t>0 and v=d/t>0. The shift in minimum eigenvalue to a mediant at this same g is exactly t times the cycle-edge difference in magnitude. On a fixed density interval the entries of balanced L are uniformly bounded. The derivative −∂W/∂g is uniformly bounded above and below by positive multiples of I, directly from the τ formula. Consequently threshold differences are comparable to these eigenvalue shifts by fixed factors, including their one-sided limits. This transfers the density-point argument. At density zero the isolated missing write supplies the initial drop. For rational density tending to zero, gaps of size one become arbitrarily separated in balanced words, so G tends to the isolated defect threshold by the geometric tail of the Green function, or by squeezing between successive densities 1/r. At infinity G tends to g₀ by the diagonal term. Thus over all gap densities the drops add to 32/√145−128/581, with more than 90 percent in the first drop. At zero density the all-active onset denotes the even-period or infinite-chain value.
