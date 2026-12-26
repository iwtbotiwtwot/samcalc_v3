
## Can the integer law be the size of a family tree? [PROVED with finite interval certificate]

The correction law yields a further sharp transition in probability theory. Set δ=0 and allow 0≤ε<1 including the limiting law at zero. An ordinary Galton–Watson tree starts with one individual, with each individual independently producing children from the same distribution. Its total size includes the ancestor.

**The law of L above is such a total size exactly for 0≤ε≤ε_b**, where

    0.415140600718043087888640805133 < ε_b < 0.415140600718043087888640805134.

At equality an individual can have every nonnegative number of children except five. The original arcsine example ε=1/2 lies beyond this threshold. This is an exact obstruction to this particular tree representation. The probability law for L itself remains valid.

### Why five matters

Write φ(s)=s/Y(s)=Σ t_n s^n. A probability generating function P(z)=f(Rz) for total size must satisfy P=z g(P), by conditioning on the ancestor's children. Its only possible offspring generating function is g=Rφ. Conversely nonnegative t_n suffice since g(1)=1, and the unique formal solution with zero constant term counts finite trees and sums to one. For nonnegative coefficients convergence up to one follows also by the absolute coefficient bound below. In this case g'(1)=1 from Y'(1)=0.

For κ=1/2+ε, U=V=F(−1/2,−ε;1;s) set

    1−1/W=Σ b_n s^n,    1−(1−s)^κ=Σ d_n s^n,    U²−1=Σ v_n s^n

with indices starting at one. Log differentiation gives

    b_n=d_n+v_n−Σ_{j=1}^{n−1}v_j b_{n−j},     n t_n=Σ_{j=1}^n b_j t_{n−j},     t₀=1.

The first sparse probe (tree.py, tree.log) suggested a failure around the fourth coefficient. At ε=0.436 coefficient four is positive but five is already negative. The recurrence gives

    t₅=43/2560 + 43ε/6144 −1537ε²/12288 −107ε³/2048
                      +2041ε⁴/12288 +821ε⁵/15360.

Indeed all coefficients at index n have degree at most n by the recurrences. Run python3 -B fifth.py (fifth.log) for exact interpolation and 128 rational sign bisections. This polynomial has two sign changes, is positive at zero, negative at one half and positive eventually. Thus only one root lies in (0,1/2), with t₅ negative from that root through one half. For ε>1/2, κ>1 gives Y'(1)=Y''(1)=0 by the differential equation, since U and its first derivative stay finite. Nonnegative offspring coefficients would force g''(1)=0 despite g(0)>0 and g'(1)=1, which is impossible.

### Why no later coefficient intervenes

The rest proves sufficiency including the root. Work on 0≤ε≤52/125=0.416 under the condition t₅≥0. Here d_n>0, Σd_n=1. Run python3 -B branching.py. Its 100-trit interval recursion covers this closed interval by 63 subintervals (branching.log). The only conditional clipping is at index five, replacing the endpoints there by their maxima with zero, which encloses every case satisfying the condition. Through index 256 the program certifies:

* b_n>0 except possibly indices 2 and 4, with combined negative part ≤1/2.
* b_n≤1.1d_n for n≥32.
* t_n>0 except possibly index 5 and n t_n≤32d_n for n≥32.

Here are tail details for independent verification. Let u_n=[s^n]U. From the coefficient ratios,

    n u_n/d_n = [ε/(2κ)] ∏_{j=1}^{n−1} [1+ε/(2j(j−κ))] ≤1.

For the last bound take ε=0.416, separate j=1 and use Σ_{j≥2}1/[j(j−1)]=1, exp(ε/2)≤1/(1−ε/2). Also u_{j+1}/u_j≤(j/(j+1))^(5/2) when ε>0 by squaring the elementary factor (j−1/2)/j. At zero the positive-index coefficients vanish. Hence Σ_{j≥1}u_j≤u₁+(7/3)u₂<1/4 (bound u₁≤0.208, u₂≤0.416·0.584/16). Therefore Σv_j≤9/16 and Σj v_j≤0.72, using U'(1)=εU(1)/(2κ) by Gauss summation. For m≥128,

    v_m≤3 d_m/m.

Indeed v_m=2u_m+Σu_j u_{m−j}. Sum twice over j≤m/2. The ratio d_{m−j}/d_m is at most m(m−1)/[(m−j)(m−j−1)] by telescoping. Relative to d_m/m the bound for u_{m−j} is therefore ≤1.52 when j≤m/8 and ≤8.2 up to m/2. The sum of u_j for j>m/8 is ≤0.208(2/3)16^(−3/2)<0.0022. This gives 2+2(1.52/4+8.2·0.0022)<3.

First extend the b bounds by induction for n≥257. The recurrence gives Σ|b_j|≤25/7 by geometric convolution since Σv≤9/16. For the subtracted convolution with j≤n/2, d_{n−j}/d_n≤1+7j/n by the same telescoping bound and convexity. Hence this part costs ≤1.1 d_n(9/16+7·0.72/n). For j>n/2 put i=n−j. When i≤n/4, v_j≤7.2 d_n/n, and otherwise v_j≤24.6 d_n/n. Consequently this part costs at most

    (7.2·25/7 + 24.6·1.1) d_n/n

using |b_i|≤1.1d_i in the second range. Subtracting both bounds leaves b_n>d_n/8. Only indices i=2,4 can increase the upper bound, giving b_n≤d_n[1+(3+7.2/2)/n]≤1.1d_n.

Now Σ b_j=1 by taking s to one, hence Σ|b_j|≤2. Since b₁=1/2+2ε≤1.332, the exponential formula φ=exp(Σ b_j s^j/j) gives Σ|t_n|≤exp(1+1.332/2)<6. For n≥257 the j≤n/2 part of n t_n is bounded above by 2·8.2·32 d_n/n. The remaining part is bounded above by 1.1·4.1·6 d_n. Together these are below 32d_n. The lower bound uses the positive j=n contribution and the only possible losses j=2,4:

    n t_n ≥ d_n [1/8 − (1/2)·32·1.04/(n−4)] >0.

This closes both inductions. In particular at ε_b there are no other missing offspring counts.
