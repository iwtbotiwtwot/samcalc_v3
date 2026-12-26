
## Sharp coupling interval for every ring length

Replace the last term by 2g cᵢxᵢzᵢ, with stiffness p=32 in place of 32. For g>0, the complete inertia law above (including strict positivity at full occupancy, excluding the numerical margin claims) holds simultaneously for every word and length precisely when

    p²(1+2g) < (9p²+7p+1)g²     and     g < p√(2/(9p+2)).

Thus the endpoints are about 0.455201212042372 and exactly 32/√145. **Two words, 1010 and 11, certify the entire interval.**

For 0<g<p the port blocks have positive diagonal p and off-diagonal gcᵢ. Eliminate them. Set C=pg/(p−g), A=C(4p−5g)/(p+g). The active cell contributes

    (1/2+A)a² + 2(C−1/2)ab + (1/2−2C)b²

and inactive cells remain half squared differences. This follows by subtracting the inverse port-block form in pTy from p||Ty||². With sink coordinates set to zero, use 2|ab|≤a²+b² and sum. The coefficient of b² after bounding is nonpositive. As each nonzero active endpoint b is also an active start, a lower bound is the inactive gradient plus

    [1+A−2C−2|C−1/2|] Σ_active yᵢ².

For C≤1/2 the bracket is A−2C>0 (g≤32/65). For larger C it is 2−9pg²/(p²−g²), positive up to the upper endpoint. This gives strict positivity on the sink-zero subspace. At or beyond the upper endpoint the alternating direction on 11 fails, and g≥p already fails a port principal minor.

For C>1/2 the sinks alone carry negative diagonal 1−2C. For C≤1/2 prescribe arbitrary values sⱼ at successive sinks, interpolate linearly across each inactive run to the first active start uⱼ, and set any remaining active starts to zero. Replacing an inactive run by one step bounds its cost above. Take uⱼ=C sⱼ/(1+A). The resulting upper bound before this substitution is

    Σⱼ [(1−2C)sⱼ² + (1+A)uⱼ² − sⱼuⱼ − 2(1/2−C)uⱼsⱼ₊₁ Iⱼ],

where Iⱼ indicates a single-cell active run. Using Σ|sⱼsⱼ₊₁|≤Σsⱼ² gives at most [1−2C−C²/(1+A)]Σsⱼ². Negativity is exactly the first displayed inequality after clearing positive denominators. Conversely on 1010 the two sinks with opposite values have precisely that effective eigenvalue after minimizing over the two starts, by symmetry. Thus nonnegativity loses a required negative mode. The interval endpoints are excluded.

python3 -B strength.py > strength.txt compares the reduced and full exact inertias through the tested lengths 4 and 6 and evaluates the reduction at length 10 for nine strengths. The bracketing rationals immediately below and above the lower endpoint give one and two negative eigenvalues on 1010 respectively. At g=8/3 the full word already has a negative direction while all mixed length-ten words still satisfy the count.
