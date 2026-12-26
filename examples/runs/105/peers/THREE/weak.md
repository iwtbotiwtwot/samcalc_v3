## T3-32 | Two limits that do not commute

The fixed-k tail in T3-23 cannot just be used at a vanishing trap. The near-boundary timing contains another transition, **δ of order k² log(1/k)** for fixed circumference. It separates two different logarithmic laws for the optimal time. This is a continuous-time result in the units of T3-23. Hold N≥6 fixed, take k↓0, and allow any 1≤C<1+Nk. Define δ by the near-one solution D(1−δ)=C as before. It is positive and O(k), A→1/N. Write

    P(v) = E[2u/(2u+v)],    u distributed as Gamma(shape 1/2,rate 1),
    L = log(A √(2π/δ)),    ρ = k²/δ,    y=δt.

The following **single scalar equation** predicts the absolute peak time uniformly. Let y₀>3 solve

    y₀ = L + (1/2)log y₀ − log P(ρy₀).

Then for all sufficiently small k the fixed-time contrast has just one positive peak and

    |t⋆−y₀/δ| = O(1/y₀).

In particular, remove L+(1/2)log L from δt⋆. If ρL→v<∞, the residual converges to −log P(v). If ρL→∞, instead put J=L+log ρ. Then δt⋆=J+(3/2)log J+o(1). Indeed P(0)=1, vP(v)→1 by dominated convergence, and ρL→v<∞ gives y₀/L→1 by bracketing the equation at (1±ε)L. For ρL→∞ the equation becomes y₀=J+(3/2)log y₀+o(1) with J→∞. On δ=k² log(1/k)/v for fixed v>0 one has ρL→v. At δ=k/12 for N=6 the leading y is (1/2)log(1/k), while δ=k³ gives (5/2)log(1/k). The same six-site instrument can see either behavior.

### T3-33 | Uniform line estimate and peak comparison

The small-energy shape behind P is familiar from the Robin heat kernel (see [The Dirichlet-to-Robin Transform](https://arxiv.org/abs/math-ph/0408054)). Here it follows directly from the discrete line density in T3-24. Replace that density by √(2x)/[π(k²+2x)] on x>0. Its Laplace integral is l₀(t)=P(k²t)/√(2πt), where the subscript denotes an approximation in this section. On 0<x≤1 the ratio of true to approximate densities lies between √(1−x/2) and its reciprocal, within x of one. The tilted variable u=tx under the approximate integral lies between Gamma(1/2,1) and Gamma(3/2,1) in stochastic order. Relative to the former density its weight is increasing, relative to the latter decreasing. Thus its mean lies in [1/2,3/2] and its second moment is ≤15/4.

Contributions from x>1 are exponentially small uniformly for k≤1. For detail the true measure has mass one and support below 3. The approximate integral has lower bound 10^−2 t^−3/2 for t≥2 by integrating u from 1/2 to 1, and its omitted first two terms (mass and first moment above 1) are bounded by integrating exp(−tx)(1+x)/√(2πx). Consequently for t≥10^5

    |l/l₀−1|≤2/t,     0.4/t≤−l'/l≤1.6/t.

For the hazard use the first moment comparison with normalized error ≤(15/4)/t plus exponentially small tails in the u variable. The estimate also gives the logarithmic derivative of l₀ between −3/(2t) and −1/(2t). Therefore the equation residual y−L−(log y)/2+log P(ρy) has slope at least 1/2 for y≥3 and a unique late zero. The ring gap in T3-24 stays uniform as k→0 since the limiting folded chain is finite irreducible. Thus substituting the true masses changes the log equation by O(1/t) uniformly there.

For the early comparison in T3-25 choose a large fixed T. The line hazard at T is bounded below independently of k, whereas (1+Nk−C)/(1+Nk)≤Nk tends to zero. Hence the early sign still holds. From T to 3/δ compare l(T) with the uniform positive ring lower bound as there. After 3/δ the hazard bound gives strictly decreasing b/l. This establishes the peak and the claimed absolute error by dividing the log error by the slope in time.

### T3-34 | Four independent paths to the corner

Run python3 -B weak.py > weak.log. Take N=6, k=10^−m, m=9,18,36. The four columns below are δt⋆ rounded to six decimals.

| m | δ=k/12 | δ=m²k² | δ=mk² | δ=k³ |
|---|---:|---:|---:|---:|
| 9 | 11.973070 | 19.713370 | 21.823547 | 56.999918 |
| 18 | 22.653045 | 39.941896 | 42.518117 | 109.791381 |
| 36 | 43.704894 | 80.933792 | 83.950621 | 214.411684 |

For these cases T=10^5 suffices. Indeed 6k≤6×10^−9 < 0.4/T and A>0.16 by the explicit polynomials of T3-27 with S multiplied by k in D. The eigenvector starts at 1,1+k−δ and its entries through site 6 lie between 0.99 and 1.01 by the same increment recursion. The transition lower bound 1/16 and ring error of T3-27 still apply. Thus l(T)≤(1+2/T)/√(2πT)<0.002 while b≥0.15 exp(−3) on the middle interval. For t≥3/δ the logarithmic error is ≤6/t including both ring and line errors.

For v<12 use

    P(v)=1+Σ_{n≥0} v^(n+1)/(2n+1)!! − √(πv/2) exp(v/2).

To verify this, insert 1/(2u+v)=∫₀^∞exp(−(2u+v)s)ds into 1−P. Integrate in u then set r=√(1+2s). Subtract the Gaussian integral from 0 to 1 from the full half-line integral. Expanding exp(v(1−r²)/2) on [0,1] gives the series by integration by parts. After 155 terms twice the last term bounds the remaining positive sum by the ratio test. For v>10^5 use the finite geometric expansion of 2u/(2u+v) in 2u/v. The 21 terms have magnitudes (2j−1)!!/v^j, j=1,…,21. The negative next term bounds the signed remainder by the exact geometric remainder identity, irrespective of convergence. All evaluations used one of these domains. Precision is 12m+120 trits. Iteration only proposes a center and strict opposing signs with 6/t errors certify the endpoints. The logged shift is the residual relative to L+(log L)/2. The third path approaches the interior v=log 10, while the second approaches zero much more slowly than the first.
