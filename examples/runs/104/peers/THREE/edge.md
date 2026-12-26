
## The weak peak escapes to an endpoint [PROVED]

A second singular limit appears in asymmetric sources. Fix 1/2≤p<1 and 0<q<p. Let σ=2ν+1−2p decrease to zero from above. The weak-side merger approaches the edge with one power and the critical squared smoothing width collapses with a different power:

    1−w_f ~ k* σ^(1/p),
    D_f ~ t* σ^[(2−p)/(p(1−p))].

Here w_f is reflected, so the actual weak peak lies near −1. Define positive constants

    I=∫₀¹ [−log(1−y)](1−y)^(p−1)y^(−2p) dy,
    B=2^(−p) (p−q)/p Beta(1−p,q),
    C=Beta(1/2,p),
    k*=[2(1−p)I/((2−p)B)]^(1/p),
    t*=[(2/C) k*^(2−2p)(I−B k*^p)]^(1/(1−p)).

This law predicts the merger without solving for a nearly invisible maximum.

### Endpoint derivation

Use x=1−t on the reflected side, h=1−w and source x^(p−1)(1−x/2)^(q−1) on (0,2). Divide the derivative by positive constants to form the integral of

    (h−x)[(h−x)²+D]^(−ν−1)

against this source. Set h=k σ^(1/p), D=t σ^[(2−p)/(p(1−p))], with k,t in any compact positive ranges. The derivative integral tends uniformly to

    I k^(−p) − B − (C/2) k^(p−2) t^(1−p).             (3)

Three contributions give this formula.

1. Subtract the pure power x^(p−1) extended to x>0. The difference g(x) is O(x^p) with derivative O(x^(p−1)) near zero. Its limiting contribution is −∫₀^∞ x^(−2p) g(x) dx=−B. To evaluate, scale x=2u. The subtracted beta integral ∫₀¹ u^(−p−1)[(1−u)^(q−1)−1]du−1/p is Beta(−p,q) by continuation of the convergent subtraction, or beta recurrence, giving the stated value. To justify the limit, pair |x−h|<h/2 using the derivative bound, costing O(h^(p−2ν)); the rest below 2h costs the same. Above 2h the integrable bound follows from x^(−2ν−1)|g(x)| with ν confined close enough to p−1/2.
2. For the pure power at D=0 use paired integration about h. Its contribution equals h^(−p−σ) times

       ∫₀¹ [(1−y)^(p−1)−(1−y)^(p−1+σ)] y^(−2p−σ) dy.

   The earlier endpoint substitution gives this identity. Dividing the integral by σ and taking the limit gives I by domination at both ends. Since σ log σ tends to zero, this yields the first term of (3).
3. The loss on smoothing this pure power is h^(−p−σ) times the integral over y>0 of

       [(1−y)_+^(p−1)−(1+y)^(p−1)] [y^(−2ν−1)−y(y²+z²)^(−ν−1)],  z=√D/h,

   where the first term in the difference is zero for y≥1. The first bracket is 2(1−p)y+O(y³) near zero. Rescale y=zv there. After division by z^(1−2ν) the limit is (1−p) times

       ∫_R [|v|^(−2ν₀)−v²(1+v²)^(−ν₀−1)]dv = C/(1−2ν₀),   ν₀=p−1/2.

   For the equality integrate the difference by varying the added squared scale from 0 to 1, using the beta integral at each scale. For domination use a multiple of v^(−2ν) near zero and v^(−2ν−2) at infinity. The part y≥1/2 costs O(z²), including the integrable singularity at one. Thus the coefficient is C/2, and h^(−p−σ) z^(1−2ν) tends to k^(p−2)t^(1−p). This proves (3).

For fixed k near k*, the limit has a unique positive zero in t. By uniform convergence and sign separation, the rescaled root graphs converge uniformly there to [(2/C) k^(2−2p)(I−Bk^p)]^(1/(1−p)). Elementary differentiation gives its strict interior maximum at k*. On any small closed neighborhood the finite-scale maximum must therefore occur in the interior for small σ. The unique-fold theorem identifies it as the global merger. Shrinking the neighborhood proves both equivalents without assuming in advance how quickly the peaks approach the edge.

**An elliptic return.** At p=1/2, q=1/4 one has I=π²/2 by expanding 1/(1−y) after reflection in the integral and summing inverse odd squares. Also C=π and B=K(1/2) by the beta integral for the lemniscatic period (equivalently substitute x⁴ into ∫₀¹ dx/√(1−x⁴), then x=sin θ and reflect θ). Therefore

    k*=π⁴/[9K(1/2)²]=3.14849158221815207881…,
    t*=π² (k*)²/9=10.87082010662833066872….

Run python3 -B edge_constants.py (edge_constants.log, 280 trits) for the enclosures.
