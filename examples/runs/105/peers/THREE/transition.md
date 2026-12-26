
## T3-78 | Part of the integer transition closes

This sharpens T3-77. Write E_j(h) for the minimax error with j consecutive normal means spaced h>0 and unit variance. In T3-76 let M√d→τ∈(0,∞), put c₀=(r−1)/(2τ) and h=√(B F(x⋆)). Then the adaptive error limit is exactly E_{r+1}(h) whenever c₀≤c⋆. For the remaining τ there are the bounds below.

For the lower estimate use the r+1 top sizes j+i, j=M+1−r and 0≤i≤r. Write e=log((j+r)/j)−η. Choose log trap rates

    log K + log((j+i)/j) − i e/r.

They increase from log K to log K+η for large M. In the common-score argument of T3-64 the shift becomes i(h(q)−e/r)+O_r(h(q)/j), where h(q) there is the single-step score coefficient [1−J(jq)]/j. The accumulated centered error still vanishes because n times the supremum of V₀ h(q)² is bounded by T3-64. The quadratic cross error vanishes by Cauchy–Schwarz. Since j e/(r√d)→c₀ and j/M→1, T3-56's three regimes give supremal scaled information max(F(x⋆),c₀²/4). Gaussian supplementation and the prior argument in T3-73 give the lower bound

    liminf risk ≥ max{E_r(h), E_{r+1}(√(B max(F(x⋆),c₀²/4)))}.

The E_r part comes from the shorter admissible block. The upper bound E_{r+1}(h) from T3-73's decoder continues to hold for all τ, since at most r+1 candidates survive. This gives equality in the asserted region.

## T3-79 | Endpoint test in the remaining interval

For every fixed 0<a<1 there is another upper bound

    limsup risk ≤ E_r(h√(1−a)) + Φ(−r c₀√(Ba)/4).

Use the o(n) preliminary localization in T3-61. When the retained integer span is r steps its lower size i satisfies i/M→1. The extreme candidates at the slow setting have log odds separated by at least e−O(d/M), since the smallest required log range is at the top block. Use an independent fraction a of the particles at the slow setting with a midpoint threshold between the closest endpoint probabilities to discard one extreme. If the truth is interior, neither elimination loses it. If it is extreme, variance tends to 1/4 and the standardized half-gap is at least r c₀√(Ba)/4+o(1). The remaining block, also when no elimination was needed, fits r means. Use the remaining independent particles in T3-73's normal decision rule. The sum bound follows.

T3-80. At r=2, B=9 and τ=1/20 the lower bound from the two means is at least 0.2568526235031. Taking a=1/20 gives an upper bound below 0.2626094535492. The three-mean value prevailing for τ≥1/(2c⋆) instead is at least 0.3424701646708 by the equal-prior normal error. Thus the change already occurs at finite τ. Run python3 -B edge.py > edge.log. It uses the T3-62 integrated series at 120 trits, with arguments below four so terms decrease by the truncation point. The exact risk for 0<τ<(r−1)/(2c⋆) remains unresolved by these bounds.
