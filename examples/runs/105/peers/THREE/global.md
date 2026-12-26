
## T3-35 | Exactly one peak across the entire six-site transition

For N=6 and k=1 in T3-23 there is **exactly one positive maximum** for every 1≤C<7. The contrast rises strictly before that time and falls strictly after. At C≥7 it rises to its endpoint by T3-19 (strict for positive times by the same forcing argument). The three local maxima located in T3-28/30 are therefore global. This covers the intermediate drift range, including cases with nonreal relaxation modes. It also gives a design procedure without scanning for competing peaks.

### T3-36 | A continuum of drifts from rational comparisons

Let a_m(C),d_m be the origin entries of the mth powers of the folded and half-line matrices P=I+G/2 in T3-28 respectively. Then

    Δ'(t)=exp(−(γ+2)t) Σ_{m≥0}(a_m(C)−d_m)(2t)^m/m!.

Only m≥6 contribute. Each a_m for m≥6 increases strictly with C≥1 by nonnegative path weights including a full circuit with any additional waits in the interior. For 6≤m≤78 the differences are positive even at 1. For each m=79,…,4096 the file certified.log gives an integer j_m with C_m=j_m/3^20 between 1 and 7 such that

    a_m(C_m)>d_m,    a_{m+1}(C_m)<d_{m+1}.

These paired strict signs imply that for **any** C in the range, a nonpositive coefficient at m forces a strictly negative one at m+1. No interpolation or coverage assumption about a parameter grid is involved.

For reproducibility run python3 -B separate.py 79 4096 > separators.log followed by python3 -B certify.py > certified.log. The first search uses 72-trit integer approximations and bisection to propose the j_m. For the line it expands (√(1−z)−z/2)/(1−z−z²/4), the origin series 1/(√(1−z)+z/2) from the free lazy line with its hold at zero removed. Equivalently the free series is 1/√(1−z) by central binomial coefficients. The second script independently propagates unrounded integer line counts with multiplier 4. It uses samcalc balanced_dot_product at 80 trits for binary matrix powers, checking both signs and all indices. The last two columns of certified.log are lower and upper integer endpoints for the respective differences in units 3^−80. The first pass alone is unnecessary for the inference once the rational witnesses are supplied.

T3-37. The pilot command python3 -B separate.py 6 40 > early.log stopped immediately because both differences were positive even at the left endpoint. The recorded exception tuple was (6,3486784401,3486784402,11000195090302331255781322204478,27500487733642890992513209440556). The diagnostic sign.log used l=line(200) then printed m,powers(m,grid)−l[m] from 6 until the first negative at 79. This yielded the split into initial automatic signs and rational comparisons. Neither local check returned control_outcome.

### T3-38 | Infinite tail, including parameters arbitrarily close to 7

For 1≤C≤7 let D(cos θ)=C with 0≤θ<π/6. Such a solution exists since D(1)=7 and D(cos(π/6))=−1. The vector h_j=cos(jθ)+sin(jθ)/sin θ, using continuity at zero, has h₀=1 and h₆=C. Its entries are positive through site 6 because the sampled sinusoid begins positive, ends positive, and spans less than π. The differences decrease by 2(1−cos θ)h_j, giving 1≤h_j≤1+j by concavity and the initial slope. This vector restricted to 0,…,5 gives the Perron eigenvalue λ=(1+cos θ)/2 of P, strictly below one when C<7.

The stochastic transform R_ij=P_ij h_j/(λ h_i) has R^6 entrywise at least P(1)^6/6 since h_i≤6. The column minima of (4P(1))^6 sum to 1440, and the first column is (150,262,269,252,269,262). Thus six steps contract the range by factor at most 1−15/256, and its stationary origin probability π₀≥150/(6·4096)>0.006. In particular

    |a_m/λ^m−π₀| ≤ (1−15/256)^floor(m/6) < 10^−6/m     (m≥4096).

The last bound follows at 4096 using 1−x≤exp(−x) and continues by the exponential bound with floor(m/6)≥m/6−1.

From T3-24 the line powers are moments of 1−x/2. With v=x/2 the continuous part has measure

    (4/π) √(v(1−v))/(1+4v(1−v)) dv,    0<v<1,

and the atom has modulus of its power base below 1/4. Consequently for m≥4096

    d_m < 2 m^(−3/2),    d_{m+1}/d_m > 1−3.1/m.

For the upper bound integrate v^(1/2) exp(−mv). For the ratio, the mean of v under the continuous weight times (1−v)^m is at most twice the beta mean (3/2)/(m+3) since the denominator lies between one and two. The continuous mass after weighting exceeds 0.01m^(−3/2) by integration up to 1/m, so the atom changes the ratio by less than 0.1/m.

If a_m≤d_m, then λ<1−5/m. Otherwise λ^m>0.006 gives a_m>0.005×0.006, exceeding the upper bound on d_m. The contraction estimate now gives a_{m+1}/a_m<1−4/m, strictly below the line ratio. Thus once nonpositive the coefficients stay negative. For C<7 they eventually are negative by λ<1 and the polynomial lower bound on d_m.

Finally divide the series by t raised to the first index with negative coefficient. The resulting function is strictly decreasing from positive infinity to a negative value or negative infinity, by the signs of all powers. This establishes T3-35. The same argument shows peak time strictly increases with drift magnitude before the switch since every positive-time derivative after removal of the exponential has strictly increasing series in C.
