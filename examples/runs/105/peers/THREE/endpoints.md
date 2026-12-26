
## T3-46 | Two settings and two pairs suffice at every size

The asymptotic end competition in T3-43 has an exact counterpart. **For every b≥0, every b<l<h and every size range in T3-40, the sharp radius is min(G_n,G_M)/4.** Thus even a range of billions of unknown sizes needs just four evaluations of the endpoint statistic F_j. T3-45's large-range endpoint checks now give the global tolerance without an interior scan.

Extend F_j to F(x) on positive real sizes. Put K(t)=(t/(2 sinh(t/2)))² and define

    w(s)=1_[l−b,h−b](s)+1_[l+b,h+b](s)−1_[2l,2h](s).

Twice differentiating log R_x in x by its hyperbolic factorization gives

    x² (−F''(x)) = x ∫ w(s) K'(xs) ds.

Both positive intervals begin at or before 2l and end before 2h. Thus w is nonnegative before 2l and nonincreasing thereafter until 2h. It has one change from positive to negative ignoring zeros. By T3-47, for x₂>x₁ the ratio (−K'(x₂s))/(−K'(x₁s)) strictly decreases in s. So once the integral against −K' is nonnegative it stays strictly positive, by comparing this ratio with its value at the sign change. Near x=0, −F''(x)→(h²−l²)/6>0. For large x the smallest argument (l−b)x dominates the exponential tails and −F'' is negative. Hence −F' first increases then decreases, strictly. Its integral over [j,j+1] is G_j and is likewise unimodal. The sliding integral derivative compares the values at its right and left ends and decreases through zero while the ends straddle the peak. This gives the claimed minimum, with ties permitted at the ends.

### T3-47 | A self-contained kernel argument

For positive f write E_f(u)=u f'(u)/f(u). Put g(u)=u coth u−1. Then E_g has strictly negative derivative on (0,∞). Indeed g=u²/3−u⁴/45+O(u⁶), so this holds near zero. Suppose a first zero of that derivative occurs at a>0. Since g''=2g/sinh²u, E_{g''}=E_g−2u coth u is strictly decreasing through a. Integration from zero preserves a strictly negative elasticity derivative in this case. To see this for H(u)=∫₀ᵘf, integration by parts with lim_{v↓0} v f(v)=0 gives E_H=1+∫₀ᵘ E_f f/H(u) (the integral is divided by H(u)). Equivalently E_H'(u) = [f(u)/H(u)] [E_f(u) − (E_H(u)−1)]. This is strictly negative for decreasing E_f. Apply successively to g'' and g', using g(0)=g'(0)=0 and positivity on the open interval. This contradicts the putative zero at a.

Finally E_K(t)=−2g(t/2), and −K'=2K g(t/2)/t. Its elasticity is strictly decreasing as the sum E_K+E_g(t/2)−1. Differentiating the log ratio in T3-46 with respect to log s now gives its strict sign.
