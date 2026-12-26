## T3-23 | The late optimum becomes almost invisible

The deterministic switch has a singular approach from below. Its timing grows faster than inverse distance to the spectral threshold. Its payoff can be extraordinarily small. Use T3-19 in units with 2√(UV)=1, so rates are exp(±r)/2, κ=k, and γ=cosh r−1. The drift r≥0 here is unrelated to the jump-rate unit in T3-1. Hold N and k>0 fixed. Write T_j,U_j for Chebyshev polynomials of first and second kind. Set

    S(z)=U_{N−1}(z),   D(z)=T_N(z)+k S(z),
    C=cosh(Nr)=D(1−δ),    δ↓0,
    A=S(1−δ)/D'(1−δ),    c=1/(√(2π) k²).

This approaches C=1+Nk from below because D'(1)=N²+kN(N²−1)/3>0. Let t₀ be the larger positive solution of

    δt₀=(3/2)log t₀+log(A/c).

For all sufficiently small δ the unique global maximum of fixed-time contrast occurs at

    t⋆ = t₀+O(1/log(1/δ)).
    Δ(t⋆)−Δ(∞) ~ k c exp(−γ t₀) t₀^(−3/2) δ/γ².

In particular δt⋆=(3/2)[log(1/δ)+log log(1/δ)+log(3/2)]+log(A/c)+o(1). Use the actual γ at each δ in the exponential. Substitution of the critical γ there would change even the leading relative answer.

### T3-24 | Competing spectral tails

Let l,b denote line and ring origin probabilities after multiplying by exp(γt). Then Δ'=k exp(−γt)(b−l). For Laplace variable s>0 and z=1+s, put q=arcosh z. The line resolvent away from the source decays as exp(−q|j|) in the drift-removed basis. The origin equation gives free value 1/sinh q. Periodization before removal of drift sums the two geometric series with ratios exp(−Nq±Nr), initially for q>r. Killing replaces a free value G by G/(1+kG) by substitution in the source equation. Consequently

    L(s)=1/(√(s(s+2))+k),    B(s)=S(z)/(D(z)−C).

These formulas extend from sufficiently large s. The ring pole −δ is principal because the folded eigenvector cos(jθ)+k sin(jθ)/sin θ with cos θ=1−δ is strictly positive near δ=0 and satisfies the C boundary condition. Its residue is A. The finite irreducible folded generator has a strict spectral gap at δ=0 by positivity of its exponential. Thus b=e^(−δt)(A+O(e^(−ηt))) uniformly near zero for some η>0, also upon differentiating the remainder. This follows by separating the simple pole on a fixed contour and enclosing the remaining finite spectrum strictly to the left.

For the line, deforming the inverse transform around the cut [−2,0] gives a positive mixture of exp(−xt) with density

    ρ(x)=√(x(2−x))/(π(k²+x(2−x))),    0<x<2,

plus an atom of mass k/√(1+k²) at 1+√(1+k²). Equivalently take minus the upper boundary imaginary part divided by π of the resolvent of the symmetric operator and the residue at its real pole. The square root branch behaves as s+1 at infinity. No endpoint atoms occur since L stays bounded there. Expanding the density at zero and integrating x^(1/2) and x^(3/2) gives

    l=c t^(−3/2)(1−(3/2)(1/4+2/k²)/t+O(t^−2)),
    −l'/l=3/(2t)+O(t^−2).

The expansion error follows by bounding the density remainder by a constant times x^(5/2) near zero and using exponential decay elsewhere. Differentiation inserts one factor x in the integral.

### T3-25 | Location, uniqueness and gain

For any fixed early interval [0,T], l_N/h_N≤l₁/h₁=l+l'/(1+k) by T3-19 with h_j=1+kj. The hazard −l'/l is positive and nonincreasing since its derivative is minus the variance under the tilted mixture. Thus for δ sufficiently small, C l−l_N>0 through T, giving b>l at every positive time there by propagation from the last folded site. Choose T large. For T≤t≤3/δ the ring term is bounded below by a positive constant while l≤l(T) can be made arbitrarily small. After 3/δ the logarithmic derivative of b/l is −δ+3/(2t)+O(t^−2+e^−ηt)<0 and the ratio tends to zero. This yields exactly one positive crossing.

At the crossing δt⋆−(3/2)log t⋆−log(A/c)=O(1/t⋆). The derivative of the left side is at least δ/2 on this late interval. Substituting y=δt into the leading equation gives y=(3/2)log(1/δ)+(3/2)log y+log(A/c), yielding the displayed expansion by one iteration after y~(3/2)log(1/δ). Thus |t⋆−t₀|=O(1/log(1/δ)).

Finally integrate k exp(−γt)(l−b) from t⋆ to infinity. After removing k exp(−γt⋆), the line integral is l(t⋆)/γ+O(l(t⋆)/t⋆) by the mixture and 1/(γ+x)=1/γ+O(x). The ring integral equals b(t⋆)/(γ+δ) up to exponentially small error. Their common initial amplitude leaves the factor δ/[γ(γ+δ)], which dominates 1/t⋆. This yields the relative asymptotic including its prefactor, since γ has a positive limit and the absolute timing error tends to zero.

