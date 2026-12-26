
### How much resolution can repetition buy?

**For this fixed cubic reader the supremum of the smallest separation over all positive repetition counts is 0.000557420759719553…**, about 11,097 times the single-pass gap. No finite repetition count attains it. The mechanism combines equidistribution of circuit phases with an exact packing constraint. Of the 316 layouts just eleven enforce the optimum. Two of those eleven are mirrors and must move together under repetition.

For a concrete tradeoff between pass count and resolution, 9 passes yield a minimum separation of about 1.54335 × 10⁻⁷, 194 yield 1.75535 × 10⁻⁶, and 72,941 yield 2.54658 × 10⁻⁶. These counts were selected by a binary64 search through 100,000, then independently certified at ternary scale 96. The much larger supremum gives no short waiting-time guarantee.

**Reduction to a geometric problem.** For layout i let wᵢ=cos θᵢ be its real component, θᵢ in (0,π), and define Zᵢ=Sᵢ/(1−wᵢ²)^(3/2). Each cyclic product has the same θᵢ. Taking its k-th power multiplies every imaginary component by sin(kθᵢ)/sin θᵢ. The new reading is therefore

    Sᵢ(k) = Zᵢ sin³(kθᵢ).

There are 189 distinct w values, each shared by one, two or three layouts. The closure of the readings as k varies consists of **all** vectors Zᵢ t_g where one independent multiplier −1 ≤ t_g ≤ 1 applies to each group g of equal w.

Here are the arithmetic details for this finite instance. Write w=a/m, m=5^26. The 189 numerators are coprime to 5, so 2w cannot be an algebraic integer. Hence none of the phases exp(iθ) are roots of unity. For every two distinct a,b, the integer (m²−a²)(m²−b²) is nonsquare by direct integer square-root check. Thus each phase lies in a different imaginary quadratic field. In the compositum each field gives a distinct nontrivial sign character, taking its phase to itself or its inverse. Apply every automorphism to any multiplicative relation and multiply the resulting relations with exponents given by one chosen character. By character orthogonality this isolates just the chosen phase raised to its exponent times the group order. Its exponent must be zero. This works even when the square classes have dependencies. Every nonconstant Fourier mode on the 189-dimensional torus now averages to zero by geometric summation, giving equidistribution and hence the stated closure. In particular every strictly suboptimal positive gap threshold is exceeded with positive asymptotic density.

**Upper bound from eleven points.** Indices in this paragraph are zero-based in optimal.json insertion order, with the corresponding bit strings printed in sup.txt. Select, in this order,

    66 115 209 307 217 6 259 39 120 310 100.

Write C=Z₁₀₀, f=Z₆₆/(Z₆₆−Z₁₁₅) and D=C/(5+f). All eleven readings are in [−C,C], where C≈0.00290287605. Layouts 66 and 115 share one multiplier with Z₆₆ positive and Z₁₁₅ negative. If the gap is δ then layout 66 has absolute reading at least fδ, with f≈0.207692752. Suppose δ≥D. In sorted order layout 66 must be the middle of these eleven. Otherwise six gaps must fit on one side, but 6D>C+|Z₆₆|. On the side toward the nearer endpoint five gaps must fit, forcing

    5δ + fδ ≤ C.

This gives δ≤D. Equality requires an endpoint at absolute C. Only layout 100 has that radius among the eleven. Its multiplier would have to be ±1, impossible for any finite k since its phase is not a root of unity.

**Attaining the bound in the closure.** Place the eleven selected readings at (j+f)D, respectively for

    j = 0, −1, 1, −2, 2, −3, 3, −4, 4, −5, 5.

The first two require exactly the same multiplier by definition of f, and the last requires 1. Use each selected multiplier on its entire group. All other multipliers are the explicit rational decimals in repaired.txt, one row per group in first-occurrence order, ignoring those rows already fixed by the eleven. Every multiplier has absolute value at most one. Every pair involving at least one layout outside the eleven has separation above D by at least 1.67219 × 10⁻⁹. The remaining gaps follow exactly from the displayed grid. Continuity and the phase closure finish the argument.

**How to check or reuse it.** After optimal.py, run `python3 sup.py` with repaired.txt. This uses 05 TernaryBall at scale 96 to bound the constants, verify the inequalities and enclose the separations. sup.json stores radii with sign and target readings in units of 3^−96. sup.txt includes field checks. For finite counts run `python3 repeatcube.py` then `python3 powercheck.py` (repeatcube.txt, powercheck.txt, powercheck.json). The latter evaluates sine ratios by balanced addition and cosines by the product-to-sum identity, keeping the angular denominator implicit.

To regenerate the packing, run `python3 instance.py`, `g++ -O3 repairpack.cpp -o repairpack` then `./repairpack < instance.txt > repaired.txt`. The initial greedy search in pack.py reached 0.00045 (pack.txt) and stalled when previously placed readings blocked later groups even after fixing the eleven (dense.py, dense.txt). The successful search projects the forbidden distances from occupied readings back to intervals on the new group's multiplier. Sweep the interval endpoints for a position of minimum weighted conflict, evict conflicting groups and reinsert them with growing priority. Fixed groups stay put. The recorded run with mt19937 seed 297 needed 450 insertions including repairs (repairpack.txt). Floating point selects the candidate. Only the separate certificate depends on it.

**Size test.** `python3 extendcube.py 21` checks every antipodal word at each even length 2 through 42 up to translation. At each fixed length the single-pass S values are all distinct using exact integer coefficients in Q(√2) after clearing the common scale. At 42 this covers 49,940 layouts. For all tested lengths, ⟨x²z⟩ vanishes exactly on the reflection-symmetric layouts. The smallest mirror gap can fall to about 1.37 × 10⁻¹⁶ at length 38 (extendcube.txt, final column measures mirrors only). Whether a chiral antipodal word can have exactly zero cubic signal remains open.
