
## T3-55 | A jump between two optimal observation scales

Use the particle model of T3-51. In the joint limit M→∞, d=KM→0 set η=(1−c√d)log(1+1/M) with fixed c≥0. A nonadaptive design allocates fractions of its particles to query values q. For two candidate sources define the squared chord

    H² = (√p−√p')²+(√(1−p)−√(1−p'))²

of their death probabilities at a setting. This is twice the squared Hellinger distance in the convention Hellinger squared = one minus affinity. Average the chord squared over settings, then minimize over **all different sizes and all allowed k,k'**. The supremum of this minimum over designs, multiplied by 4M²/d, tends to

    max{ c²/4, F(x⋆) },     F(x)=coth(x/2)(1−x/sinh x)²/x.

The unique maximizer x⋆>0 solves x²(2 cosh x+1)−2x sinh x−sinh²x=0. The switching value is c⋆=2√F(x⋆)≈0.8707722127. For c≥c⋆ use q=√(2d)/M alone. For c<c⋆ use q=x⋆/M with fraction 1−√d, and the slow q=√(2d)/M for the remaining √d fraction. The corresponding mean times are asymptotic to M²/d and 2M²/x⋆². This optimizes a specified separation criterion. For independent readings affinities multiply, so the mean squared chord gives the leading per-particle negative log affinity up to a factor two for close alternatives. The finite-confidence error estimates are T3-51.

### T3-56 | Why no observation rate can beat the limit

Use the pair (M,K),(M+1,K exp η). The log-odds change is exactly

    log(1+1/M) [1−c√d−R],    R=average of J(tq) on M≤t≤M+1 under normalized dt/t,

where J(x)=x/sinh x. Uniformly, the chord is the angle difference times 1+O(M^−2), and the angle difference in magnitude is √V times the absolute log-odds change divided by two, up to relative O(1/M), by the bounded log derivative of variance. Thus the scaled squared chord is (1+o(1))V(1−c√d−R)²/d. Consider any sequence of settings, x=Mq.

* At a positive finite limit of x, V/d→coth(x/2)/x and the limiting score is F(x).
* For x→∞, V/d≤coth(x/2)/x→0.
* For x→0, 1−R=O(x²), and √(V/d)(1−R)=O(x) by the same odds bound. The residual c√V is at most c/2, reached at x=√(2d) as the death odds tend to one.

These subsequence bounds limit every design average. The derivative of F has the sign of the displayed root equation by logarithmic differentiation. The coefficient of x^(2j) in that equation is [8j(j−1)−2^(2j−1)]/(2j)! for j≥2. It is positive for 2,3 and negative thereafter, with earlier coefficients zero. Dividing by x⁶ therefore gives a strictly decreasing function from positive infinity to negative infinity. This establishes uniqueness.

### T3-57 | Why a vanishing allocation protects the full size range

At the slow setting, with i<j two sizes, both death odds at size i are comparable to M/i uniformly in allowed k. The absolute log-odds difference is at least

    (1−O(d)) log(j/i)−η,

since J(tq)=1−O(d) throughout the range. The chord is bounded below by a constant times √(i/M) times the lesser of one and the positive part of this expression, by the angle argument in T3-53.

Consider any pairs with bounded scaled design score. Both proposed designs allocate at least √d to the slow setting, so their slow chord must be O(d^(1/4)/M)=o(1/M). If i=o(M), the lower bound above is ≳1/√(iM), impossible. With i/M bounded away from zero the actual log-odds difference must be o(1/M), forcing j−i=1, i/M→1 and M log(k'/k)→1. Indeed the distance in log size times M is at least (j−i)M/j, while Mη→1. At these sizes V→1/4 for the slow setting. The residual difference is at least (c√d−O(d))log(1+1/M), giving the lower limit c²/4 for the slow-only design. For the mixed design, the faster setting now has V/d→coth(x⋆/2)/x⋆ and M times its signed log-odds change tends to 1−J(x⋆). Its allocation tends to one, giving F(x⋆). This establishes the full maximin value.

T3-58. Run python3 -B calibrate.py > calibrate.log. samcalc with 270 trits brackets x⋆ in [3.757951866703446136,3.757951866703446137], F(x⋆) in [0.189561061597093837,0.189561061597093838], and c⋆ in [0.870772212687322348,0.870772212687322349]. For the T3-56 pair with d=1/M, M=10^m, m=3,6,12,18, the script computes both finite scores directly from square roots. At m=18 the slow and fast scores respectively start 0.047390 and 0.189561 at c⋆/2, then 0.758244 and 0.189561 at 2c⋆. At c⋆ the slow score still exceeds the fast score by about 2.55×10^−10 at m=18. The limiting tie does not impose an exact finite tie.
