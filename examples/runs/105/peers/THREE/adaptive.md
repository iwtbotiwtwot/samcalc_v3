
## T3-63 | With a factor-two trap uncertainty, feedback has a sharp advantage

Stay with independent particle bits from T3-51 and k∈[K,2K]. Let M→∞, d=KM→0, and n d/M²→B∈(0,∞). Write F(x) as in T3-55 and define

    V(μ,θ)=∫ F(θx)/θ dμ(x),    C_pass=sup_μ inf_{0<θ≤1} V(μ,θ),

where μ ranges over probability distributions on positive x. Now the minimax error probabilities tend to

    adaptive rates        2Φ(−√(B F(x⋆))/2),
    preselected rates     2Φ(−√(B C_pass)/2).

Preselected includes random schedules independent of outcomes. There is a strict gap. The factor of two outside Φ compared with T3-59 comes from competing neighbors on both sides. Here θ is the unknown size fraction N/M, and x=Mq describes a chosen setting. The adaptive design estimates θ cheaply then places almost all observations at x=x⋆/θ. In the passive design a single distribution must serve all fractions simultaneously.

### T3-64 | Lower bounds for multiple competing sizes

Fix θ∈(0,1] and any fixed positive integer r. Choose r consecutive sizes j,…,j+r−1 inside the range with j/M→θ and rates k_i=K(j+i)/j. Compare to i=0. The log-odds shift at size j+i is

    ∫_j^(j+i) [1−J(tq)] dt/t = i h(q)(1+O_r(1/j)),
    h(q)=[1−J(jq)]/j,    J(x)=x/sinh x.

The relative estimate is uniform because the logarithmic derivative of 1−J lies between zero and two (see T3-69). For V₀ the bit variance at the base source, the one-step information I=V₀ h² satisfies

    (M²/d) I = F(θ Mq)/θ + o(1)

uniformly over q. On compact positive Mq this follows by substitution into T3-51's odds. At either extreme the bound from T3-54 is a constant depending on θ times min((jq)²,1/(jq)), which vanishes. The same conclusion holds with θ=j/M, using continuity including both ends of the compactified positive axis.

The normal comparison of T3-60 extends to all r hypotheses at once. In the adaptive case supplement with conditional normal shifts i√(I_max−I), where I_max=sup_q I. For the preselected deterministic case leave the experiment alone. In either case let T be the total information (nI_max or the deterministic sum). Under the base source the log ratios are

    i Z − i²T/2 + o_P(1),    Z tending to Normal(0,T_limit)

along any subsequence where T has a limit. Indeed replacing each true shift by i h in the centered sum costs variance O_r(T/j²) by conditional centering. The quadratic and cubic errors sum to O_r(T/j). The third moment argument of T3-60 applies to the common score. At zero limiting information take the degenerate limit. The equal-prior error therefore tends to that for r unit-variance normals with means i√T_limit, namely 2(r−1)Φ(−√T_limit/2)/r by midpoint thresholds. To justify convergence of the optimal correct-decision probability, integrate the maximum likelihood ratio divided by r under the base law. Each ratio is nonnegative with expectation one and converges to a variable of expectation one. Truncating at a large constant and subtracting the truncated expectation from one gives uniform integrability. The finite maximum inherits it.

Take θ=1 in the adaptive bound, then r arbitrarily large. For passive schedules let μ_M be the expected empirical distribution of Mq. Conditional on the preselected schedule the preceding error approximation with its realized T holds uniformly, since otherwise a violating sequence would have a subsequence with convergent bounded T. Jensen's inequality for the convex decreasing function Φ(−√T/2) bounds the randomized error below by the expression at expected T. Pass to a weakly converging subsequence of μ_M on [0,∞] using compactification by x/(1+x). For every fixed θ, the expected information tends to B V(μ,θ), where endpoint atoms contribute zero. Moving such atoms to positive settings cannot reduce the information. Taking the worst θ, then arbitrarily large r, gives the passive lower bound.

### T3-65 | Attaining schedules

First fix a small constant ε>0. Use T3-53's dyadic angle tests only for scales containing sizes below εM, with total failure probability ε. The sum of costs is O((ε M/K+K(εM)³) log(1/ε)) by the same geometric series. On success the true parameter is feasible. If a small candidate is feasible, it must be the truth, since its own pair of settings separates it from every different size by the stated confidence radii. Otherwise restrict to θ≥ε. The initial fraction of the budget tends to zero as ε↓0.

For the remaining sizes take ceil(n√d) pilot particles at q_s=√(2d)/M and ceil(n√d)+ceil(n/M) at 1/M. Write ξ=k/K∈[1,2]. On this compact size range the slow empirical logit error is O_P(1/√(n√d))=o_P(1/M) by the angle bound, since death odds are comparable to ξ/θ. Assign a fallback value on all-identical samples, whose probability vanishes. At 1/M the death probability is comparable to d. The additional ceil(n/M) particles guarantee at least order M expected deaths even for arbitrarily small d, so relative error vanishes. The raw fast-to-slow odds ratio divided by d tends uniformly to θ coth(θ/2). The derivative (sinh θ−θ)/(2 sinh²(θ/2)) is positive and bounded away from zero on the compact range. Thus clipping to the range and inverting gives consistent estimates of θ and then ξ using the slow odds. The independent pilot check is in ../FOUR/outbox.jsonl line 39.

Use remaining particles at scaled setting x=x⋆/estimated θ for the adaptive design. For passive operation fix a finite positive mixture with weights w_a and settings x_a such that inf over ε≤θ≤1 of V is within ε from below of C_pass or better. Such finite mixtures follow by uniform continuity on this compact θ range and compactified x, approximating any nearly optimal distribution with finitely many positive representatives. The possible extra size M+1 changes limits only by continuity. Passive settings and sample counts are fixed in advance, regardless of the pilots.

For clarity, a decoder for either case follows. Subtract the observed slow log odds from each observed main log odds. The theoretical vector m(t) of such differences depends on real size t but not on k. Its derivative at true size j is componentwise

    m'_a(j)=[J(jq_s)−J(jx_a/M)]/j
            = [1−J(θx_a)+o(1)]/(Mθ).

The main empirical logits have independent asymptotically normal errors conditional on the pilots, of variance asymptotic to 1/[n_main w_a d ξ coth(θx_a/2)/x_a]. This follows by standardizing binomial counts and Taylor expanding the logit, since n_main d diverges and each positive fixed weight receives a diverging expected death count. In the adaptive case the single setting stays in a compact positive interval. The slow pilot error is negligible on this scale.

Project the observed vector onto the increasing curve m(t) with diagonal weights w_a times the pilot estimates of ξ coth(θx_a/2)/x_a, for t between εM and M+1 (use 1 for the sole allocation fraction). More explicitly, solve the scalar equation setting the weighted inner product of m'(estimated θ·M) with observed minus m(t) to zero, clipping at the endpoints. Round to the nearest admissible integer. All derivative components are positive for large M. The score for a half-step displacement is asymptotically normal after standardization, with absolute mean

    √[(n_main d/M²) ξ Σ_a w_a F(θ x_a)/θ] / 2.

This uses the derivative formula uniformly on each half-step, with pilot weights converging to the true values. Equivalently test the two half-step thresholds, omitting a nonexistent neighbor at a boundary. Uniformity follows by taking any sequence of true parameters and a subsequence with convergent θ and ξ. The adaptive sum is F(x⋆)/θ≥F(x⋆), and the passive sum is at least C_pass−ε+o(1). Add the small-screen error and let ε↓0. This gives both upper bounds. In the adaptive implementation the leading query choice depends only on the pilot estimate of size.

