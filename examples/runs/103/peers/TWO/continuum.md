## The size of the decision signal

A positive frequency of differing decisions coexists with a shrinking observable. For the two potential placements define Δ=λ_C−λ_B and c=cos φ. For fixed 0<v<1,

    n³ Δ → 4π² v(c+v)/(1−v²).

At the cancellation c=−v the power changes. For v=1/2, **n⁵ Δ → 10π⁴**. Thus choosing by sign alone and designing an instrument to resolve the choice are different questions. In the repetition experiment the required absolute resolution is typically of order n⁻³, with a smaller signal near the cancellation.

Here are details. Put x=λ−v and write Fⱼ=sin((j+1)θ)/sin θ when x=2cos θ. The secular equations set each trace to 2c. The balanced trace is 2cos(nθ)+vF_{n−1}. The other adds v²[(x−v)F_{n−3}−2F_{n−2}] as derived in the phase section. For v≤1, x≤2 for both. For C this follows by completing squares on the two bonds from the raised center to its neighbors with the holes. Each costs at least v/(1+v) times the center norm squared, paying the full center term v. Restriction to the n−3 unmodified sites gives x≥2cos(π/(n−2)). In this range the coefficient of sin(nθ)/sinθ in the second trace tends to v(1−v²)>0 for v<1. Consequently nθ=π+O(1/n). Set nθ=π−aθ. The two trace equations give respectively

    a_B → 2(1+c)/v,    a_C → [2(1+c)−2v²(1−v)]/[v(1−v²)].

Expanding x gives the stated difference. The expansions and their first c derivatives are uniform for c in [−1,1], since the limiting equations are linear in a with nonzero slope and the remainders are smooth in a and 1/n. The exact crossing in c is −cos θ √(v²+4sin²θ)=−v−(2/v−v/2)π²/n²+O(n⁻³). At c=−v the derivative formula then gives the fifth-power result.

At v=1 the second trace simplifies to 2cos(nθ)+(x−2)(F_{n−2}+F_{n−3}). For φ in [0,π) it gives nθ→φ and n²Δ→π²−φ². For φ=π the first crossing instead has nθ=π−aθ with a→3, giving n³Δ→6π². Indeed the order θ² coefficient of trace plus two is a²−2a−3 with roots 3 and −1. The first root in increasing θ is 3. No earlier root outside this scale occurs since the correction is O(θ|sin(nθ)|+θ²). For v>1 a localized level persists above 2 in x. Substituting x=r+1/r, r>1, gives r³−(v²+1)r+v=0 in the infinite-ring limit by matching the two decaying tails to the center, (x−v)(r+v)=2. The root above 1 is unique, since the cubic is negative at 1 and strictly convex thereafter. Truncation of the decaying mode supplies the limiting lower bound. Conversely along any subsequence with x bounded above 2 by a positive margin, eliminating the long path gives the same matching equation with an exponentially vanishing wrap correction.

### Critical tuning produces a continuous point interaction

Set v=1+τ/n. Substituting x=2cos(y/n) in the same exact trace gives the limiting equation

    cos φ = cos y − τ sin(y)/y.

This is the familiar [Kronig–Penney point-interaction dispersion relation](https://www.phys.nthu.edu.tw/~edyen/100-general-physics/notes/modern/Week11_1.pdf#page=29) in a one-period phase convention. Here it emerges from the three modified lattice sites with no continuum term inserted. At c=0 and τ>0 solve τ=y cot y for the first root 0≤y<π/2, continuing to τ=u coth u at y=iu above τ=1. The crossing is simple as a function of y². To control the hyperbolic side, only the central positive update can take x above 2. The trace at x=2 is 2−v(v−1)[(v+1)n−2v], which decides that crossing. At τ=1 it is −1/n+O(n⁻²) with x derivative asymptotic to 2n²/3, so n³(2−x)→−3/2.

margin_forecast.md precedes the six runs. python3 -B margin.py i > margini.txt for i=0,1,2 evaluates the two placements by compressed ordered Schur products with terminal closure u+2cw+r. first_margin.py stopped before any computation because the power routine initially passes an empty operand. margin.py implements that identity case. At n=10¹⁰, v=1/2 and c=0,−1/2,−1 the scaled gaps (powers 3,5,3) were 13.15947251768, 974.0909093659 and −13.15947253610. At v=1 and c=0,−1 the scaled gaps (powers 2,3) were 7.402203297363 and 59.21762637989. At v=2,c=0 the unscaled gap was 0.5 at the displayed precision. Exact shift brackets are in margin0.txt through margin2.txt.

crossover_forecast.md and python3 -B crossover.py > crossover.txt test τ=π/(3√3), 1 and (5/3)log 2 using the exact rational midpoints of 160-trit samcalc enclosures. At n=10²⁰ the values of n²(2−x) were 1.096622711232, −1.500000000000·10⁻²⁰ and −0.4804530139182, matching π²/9, the cubic edge correction and −log²2. Duck TWO_CROSS_LOG and TWO_CROSS_EVAL both returned COMPLETED (log2.submitted.json, logeval.submitted.json, log2.return, logeval.return). The 256-bit native logarithm interval was inside the 160-trit samcalc interval, and the 192-trit interval inside the native one. logcheck.txt records the initially tested opposite containment and logcheck.py with logboth.txt records both directions.
