
## T3-48 | A fourth-order trap setting

Return to the size reversal T3-3. For a unique fixed strength g>0 the scaled lattice rate approaches the continuum at fourth order in 1/N. Let y⋆ be the unique nonzero solution of y=3 sin y in (0,π), and set g⋆=2y⋆ tan(y⋆/2). Then

    L_N(g⋆)−L_∞(g⋆) = y⋆^6 (1+5 cos y⋆)/(1280 N⁴) + O(N^−6).

Indeed with h=N^−2 and y fixed, expanding x=2N asin(y/(2N)) gives x=y+y³h/24+3y⁵h²/640+O(h³). Since the log derivative of tan(x/2) is 1/sin x,

    log(G_N/G_∞) = a(y)h + b(y)h² + O(h³),
    a = y²(y/sin y−3)/24,
    b = −y⁴/64 + 3y⁵/(640 sin y) − y⁶ cos y/(1152 sin² y).

These analytic expansions are uniform on compact subintervals of (0,π). The zero of a is simple by strict decrease of sinc. At it b=−y⋆⁴(1+5 cos y⋆)/640>0 since y⋆>2π/3. Invert the expansion using (log G_∞)'=4/y⋆ at that point and square the resulting frequency. This gives the formula and shows that every other fixed positive strength has a nonzero second-order term. For two large sizes N<M≤∞ their equal-rate strength g_NM satisfies

    g_NM = g⋆ − G_∞'(y⋆) b(y⋆) (N^−2+M^−2)/a'(y⋆) + O(N^−4).

For this formula divide the analytic difference in h by N^−2−M^−2 before expanding. The divided difference extends across coincident mesh sizes so the remainder is uniform even for adjacent integers.

## T3-49 | Every intermediate size has its own winning interval

For 3≤N<M<P≤∞ the crossings obey

    4 < g_NM < g_NP < g_MP < g⋆.

Thus the fastest scaled escape among all integer sizes and the continuum moves through the integers in order as strength rises, reaching the continuum at g⋆. In particular each finite size has a nonempty interval of strict optimality.

For a proof keep y fixed and vary N continuously over the common frequency domain x<π. Use u=asin(y/(2N)) and x=yu/sin u. Then the derivative of log G_N with respect to log u has sign

    B(u)−sinc x,     B(u)=(tan u/u−1)/tan²u.

This follows by differentiating log cos u+log tan(x/2). For 0<u≤π/6 put E=(1−u cot u)/u². The partial fractions of cotangent (or logarithmic differentiation of the sine product) give E=Σ_{j≥1}2/(π²j²−u²), increasing from 1/3 to at most (36/35)/3=12/35. Hence B=E(1−u²E) lies above 0.30. Also B≤1/3 since E−1/3≤u² E/π²≤u² E². Its logarithmic-variable derivative uB'≥−2u² E² follows by differentiation and 2u²E<1.

Whenever x≥2π/3 and sinc x≥0.30,

    u d(sinc x)/du = (cos x−sinc x)u²E ≤ −0.80 u²/3.

This is strictly below the lower bound for uB'. For smaller x the sign of B−sinc x is negative, and for sinc x<0.30 it is positive. Hence G_N(y) as u increases can only decrease then increase, with no flat interval. At y=y⋆ the difference begins at zero and is positive thereafter, so G_N(y⋆)>G_∞(y⋆) for every finite N. At the crossing of any two sizes, every third size strictly outside their interval has larger inverse strength at that frequency (or smaller frequency ceiling). Its actual rate there is smaller. Apply T3-3 first at the crossing of N,M and then at that of M,P to get the strict ordering. The upper bound follows by comparison to infinity. Convergence of the adjacent crossings to g⋆ follows from T3-48.

T3-50. Run python3 -B tuned.py > tuned.log. The script brackets y⋆ and each finite frequency on [2,3] at 130 trits. It gives g⋆ in [9.902196805140468452,9.902196805140468453] and fourth-order coefficient in [−0.246396579643220171,−0.246396579643220170]. The scaled residual N⁴(L_N−L_∞) moves from [−0.2810319887,−0.2810319886] at 3 sites to [−0.2463968599,−0.2463968598] at 1000. Both limits were predicted before the finite sweep.
