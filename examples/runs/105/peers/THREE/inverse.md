
## T3-10 | Five ticks identify a hidden biased walk, four can fail

Now allow unknown positive jump probabilities U,V,W summing to one for +1,−1,0. Start at zero on an unknown ring N≥6. On each arrival at zero, including a hold, kill with unknown probability p in (0,1). Observe exact survival fractions S_n beginning with S_0=1. **Five ticks suffice to recover p,W and the unordered pair {U,V}.** This is sharp even with a known large ring. Only reflection remains in the local parameters.

Let R_j be the free probability of return at tick j and f_j=pR_j for j≥1. With a common modulation factor c_i at tick i (0≤c_i p≤1), expand the survival product over visited trap times. Independence of increments gives

    S_n = 1 + Σ_{0<i₁<…<i_k≤n, k≥1} (−1)^k ∏_{j=1}^k c_{i_j} f_{i_j−i_{j−1}},    i₀=0.

Consequently no such modulation, even chosen adaptively from preceding exact survival readings, distinguishes systems with identical f through n. Conversely with c_i=1 the only new term is −f_n, so ordinary readings recover f recursively.

Before wrapping, R_j is the constant coefficient of (W+Uz+V/z)^j. Set A=f₁=pW, B=f₂/A=W+2UV/W, x=W/B. Then 0<x<1 and UV=W(B−W)/2. Expanding the next three coefficients gives

    f₃/(AB²) = 3x−2x²,
    f₄/(AB³) = (−7x³+6x²+3x)/2,
    f₅/(AB⁴) = (−3x⁴−10x³+15x²)/2.

Distinct candidates x,y agreeing through tick three must sum to 3/2. Dividing the fourth difference by x−y gives 7xy/2−15/8. Thus the only possible four-tick alias is xy=15/28 or x,y=(3±√(3/7))/4. The fifth divided difference there equals 3/112. Hence select the unique feasible x, recover W=Bx, p=A/W and solve for U,V from their product and sum 1−W. Reflection gives identical data forever. If starts at 0,+1,−1 are available, three first-tick losses instead give pW,pV,pU. Their sum gives p and fixes both directions.

## T3-11 | A realizable ambiguity

Take B=1/2, A=1/8 with both exceptional roots. In both cases 1/4<W<1/2, so p is admissible and 4UV=2W(1/2−W)≤1/8<(1−W)². Both roots for the jump probabilities are positive. On nine sites the two survival fractions agree exactly through four. At five the smaller-W survival exceeds the other by

    (3/112) A B⁴ √(3/7)/2 ∈ [0.0000684975241393670281,0.0000684975241393670282].

This number was predicted from coefficients before running the direct transition check. With each reading uncertain by an absolute radius less than half this gap the fifth intervals are disjoint for this pair. For statistical sampling the required sample size depends on the sampling law.

## T3-12 | When the circumference becomes visible

After local recovery, predict the infinite line survival sequence. All rings agree with it through tick N−1 and at tick N survival falls below it by exactly p(U^N+V^N). Only the two straight windings can add new returns and only the singleton term uses f_N. Thus the first departure identifies N, while any shorter prefix is shared with every larger ring. In the example the two 27-site minus nine-site survival gaps at tick nine start 0.00082006666 and 0.01026550548, a substantial difference despite the identical early observations.

Run python3 -B alias.py > alias.log. This independent check propagates populations directly at 180 trits using samcalc balanced_sum, for both signs with U≥V and N=9,27. It prints input and survival bounds and signed differences. All inputs are exact algebraic values enclosed outward. Exact coincidence follows from the coefficient argument. No control_outcome was returned for these local checks.
