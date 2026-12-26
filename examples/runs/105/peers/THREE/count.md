## T3-5 | From a continuous clock to TWO's arrival trap

Use Run 105 TWO T105-A with N=3^a≥9, jumps −1,0,1 equiprobable and independent, retaining fraction 1−p on arrival at zero, p=h/d in (0,1), 3∤d. Put A=I+adjacency, E=e₀e₀ᵀ and D=I−pE. The observable is the limiting one-step survival ratio λ from zero, the Perron root of DA/3 by primitivity. Multiplying the eigen-equation by D⁻¹ gives exactly

    3N²(1−λ)=L_N(3Nλp/(1−p)).

For p~G/N with G>0, λ→1 by the bound L_N<π², and 3N²(1−λ)→L_∞(3G). In steps the e-folding time is asymptotic to 3N²/L_∞(3G). In particular p=h/(Nh+1) with h=1,3,9 gives identical leading physical clocks but all three distinct count schedules in TWO T105-A. Even the finite-time survival probabilities can be brought arbitrarily close. Choose h in each of the three classes arbitrarily large and d=Nh+1. Couple the jumps and uniform retention draws. Up to step t the probability of differing decisions is at most t times the absolute difference of the two p values.

## T3-6 | The intermediate counting clock is an algebraic degree

For the preceding walk, if 3 divides h exactly once, λ has degree **r=(N−1)/2 over the rationals**. This equals the step spacing of the intermediate count clock in TWO T105-A. No smaller rational linear recurrence can generate even the scalar survival sequence. This degree result uses the same model and is independent of the counting argument.

Reflection fixes the trap. On even vectors indexed by distances 0,…,r the unfiltered matrix B has diagonal 1 except final 2, upper diagonal 1 except first 2, and lower diagonal 1. Filtering multiplies row zero by 1−p. Free eigenvalues are 1+2cos(2πj/N), j=0,…,r, exactly one zero. The filtered matrix still has a simple zero because it is similar to a symmetric matrix by positive diagonal scaling and has unchanged rank. Write H_p(z) for its monic characteristic polynomial divided by z. Positive Perron symmetry puts 3λ among these r roots.

Let F be the full free characteristic polynomial. In the full determinant, row linearity and equality of all principal cofactors by translation give

    F_p=(1−p)F+p z F'/N.

Indeed the cofactor sum is F', and suppressing arrivals at zero leaves only z in row zero. Odd vectors vanish at the trap and their block is unchanged. Since F has a double zero, division by the odd factor and z gives

    H_p(0)=H_0(0)(1−p+2p/N).

The absolute value of H_0(0) is N. To see this, F=2[T_N((z−1)/2)−1] by the cosine roots with multiplicities and monicity. At z=0 the phase arccos((z−1)/2) has derivative −1/√3, so the leading term is −N²z²/3. The nonzero even spectrum consists of the nonzero odd spectrum plus 3, giving |H_0(0)|²=N². Thus |d H_p(0)|=N(d−h)+2h has valuation exactly one when 3∥h.

Modulo 3, A is nilpotent since the cyclic shift S satisfies (S−I)^N=0 and A=S⁻¹(S−I)². Filtering by p divisible by 3 preserves this reduction. Therefore dH_p is an integer polynomial reducing to d z^r, with 9 not dividing its constant. Eisenstein gives irreducibility. A rational recurrence annihilating survival must vanish at λ by division by the leading exponential and passage to the limit. Conversely the even block after one step has dimension r on its image, giving an eventual recurrence of that order.

## T3-7 | Worked example and independent determinant check

At N=9, p=3/28 the polynomial in z=3λ is

    28z⁴−165z³+243z²+78z−231.

The constant has exactly one factor of three. At p=9/82 the constant is −675 and has three factors of three, an extra cancellation when the two summands have equal valuation. Run python3 -B even.py > even.log. The script uses samcalc convolve at scale zero and the tridiagonal leading minor recurrence independently of the cofactor formula. Columns give N,h,d,degree,constant,its valuation,valuation of the gcd below leading degree, and ascending coefficients for N=9. Cases N=9,27,81,243 each use h=1,3,9,27 and d=Nh+1. No rounding or sampling.

## T3-8 | Hidden hierarchy inside one count schedule

Let b=v₃(h)≥1 under T3-5. Although all b≥2 share TWO's free count schedule, their relaxation spectra distinguish levels all the way to a. Plot each nonzero coefficient of H_p at its degree and ternary valuation. The lower convex boundary has vertices

    (0,v₃(N(d−h)+2h)),  ((3^k−1)/2,a−k) for k=max(1,a−b+1),…,a.

For b<a the first height is b. Each edge falls one unit and its horizontal length gives the degree of a single irreducible factor over the 3-adic rationals. In particular **every** root, including the measured 3λ, has rational degree at least (3^(a−b+1)−1)/2. This also excludes rational λ throughout 1≤b<a. For b≥a the first length is one and the first drop can exceed one.

Here is a derivation. The free polynomial has factor z−3, followed by one monic factor for each order 3^k, k=2,…,a. For a primitive root w at that order, the values 1+w+w⁻¹ are paired under inversion, yielding 3^(k−1) distinct roots. Their product polynomial is integral by conjugacy and algebraic integrality. It reduces to a pure power of z by the free nilpotence argument. Its constant has absolute value 3 by the ratio of consecutive free constants in T3-6 (also valid at N=3). Thus each factor has one edge dropping one. The lower polygons of products concatenate in increasing slope order. Indeed for any weight t the smallest and largest minimizing degrees of v₃(c_j)+tj add in a product, as each extreme minimizing pair is unique and cannot cancel. This yields the stated free vertices beginning at (0,a).

Only one row changes, so H_p agrees coefficientwise with H_0 modulo 3^b over the local integers. All vertices below b remain fixed. For b<a, coefficients strictly before the first retained free vertex had height at least b by integrality and the free polygon. The new constant has height b, so the initial segment connects directly to that vertex. Subsequent slopes increase strictly. For b≥a only the constant vertex can move and it can only rise. This gives the full formula. By the Newton polygon theorem over the 3-adic field each edge groups the roots with valuation equal to its negative slope. Conjugates over this field have equal valuation. A factor with this single slope must have horizontal length divisible by its reduced denominator by integrality of the endpoint heights. Each edge here already has minimal length, including the possible steep unit edge.

T3-9. Before the new computation, the prediction for N=243,h=27 was lengths 13,27,81 (outbox.jsonl). Running python3 -B polygon.py > polygon.log gave (0,3),(13,2),(40,1),(121,0). It checked all 25 cases a=2,…,6, b=1,…,a+1, h=3^b, d=Nh+1 by constructing the independent continuant and taking the lower hull. For b=a the first height here was a+1.

### T3-81 | Independent rationality check from the full determinant

The earlier argument sent in outbox.jsonl line 4 can also be closed directly. For T3-5 and 1≤b<a, suppose z=3λ rational. It lies strictly between the largest two free eigenvalues by the strict rank-one secular equation (the free diagonal resolvent has positive spectral weights at both poles). More explicitly DA gives A v=z v+zp E v/(1−p). Between those poles the rank-one equation has a root by opposite divergent signs, and there is no positive root above 3. The upper free eigenvalue itself cannot persist, since at p>0 Perron monotonicity is strict. Hence F(z)≠0 and p=N/(N−zF'/F). The monic local polynomial and its nilpotent reduction force v₃(z)≥1. Besides the double zero and the eigenvalue 3, all free eigenvalues have valuation <1 by the free factors in T3-8. Thus zF'/F equals 2+z/(z−3) modulo terms of positive valuation. If v₃(z)>1 the first two terms together have valuation zero. If v₃(z)=1 write z=3w. For w≡−1 modulo three they sum to a unit and for w≡1 they have negative valuation. Consequently v₃(p)≥a, a contradiction. T3-8 strengthens this to a degree bound.
