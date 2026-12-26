
## T3-66 | The particle price of preselecting the rates

A pair of short lists encloses the passive design constant over **all** positive settings and **all** real size fractions:

    0.178339116045 ≤ C_pass ≤ 0.178542619229.

The adaptive constant is F(x⋆)∈[0.189561061597093837,0.189561061597093838]. For the same fixed error probability α∈(0,1) the passive-to-adaptive particle ratio tends to F(x⋆)/C_pass by T3-63 and inversion of the strictly decreasing limiting error curves. Thus preselection costs between **6.17% and 6.30% more particles** in the weak factor-two regime. This compares independent binary readouts at equal particle budget. The leading wall-clock time and any operational costs of changing settings are separate objectives.

### T3-67 | Two finite certificates and the tails

Run python3 -B envelope.py. It reads snapshot.json. The authority for the numbers is the list of witnesses snapshot.json and the inequalities below. Its first three fields are L=128, N₀=1536, J₀=3584. Write q=129/128 for this grid ratio only. The last two dictionaries give nonnegative integer weights for 22 design atoms x_j=q^j and 22 adverse fractions θ_i=q^(−i) respectively. Normalize each dictionary by its own sum. The weights need no optimality assumption.

The design's minimum V over all grid fractions 0≤i≤N₀ exceeds 0.178434663580. Conversely the average F(θ_i x_j)/θ_i under the adverse weights is below 0.178451562493 for every grid setting 0≤j≤J₀. Any passive design is bounded above by its average over these adverse fractions, which is at most the maximum of this last function over all x. This is direct averaging, requiring no interchange of infinities.

For the lower bound interpolate as in T3-69 then cover 0<θ≤t=q^(−N₀) by adding atoms x=4·2^j/t of unnormalized mass 2t/2^j for all integers j≥0. At θ∈[t/2^(j+1),t/2^j] that atom alone contributes at least 2 min_{2≤x≤4} F(x)>0.24 before normalization, by T3-56 and endpoint checks. Divide the whole augmented design by 1+4t. Only finitely many rates are needed for the compact interval in T3-65.

For the upper bound, settings x<1 give F(θx)/θ≤1/12 by 1−J(z)≤z²/6 and coth(z/2)≤3/z for 0<z≤1. The former follows by comparing the series of sinh z/z with 1/(1−z²/6). At x>q^J₀ all adverse fractions give ≤2q^(2N₀−J₀)<1/20, by coth(θx/2)≤2 there. Neither outside range affects the upper bound.

### T3-68 | Numerical evaluation

All kernel values on the grid are built by samcalc at 124 trits. For z≤150 use

    F(z)=(1+e^−z)/(1−e^−z) · (1−2z e^−z/(1−e^−(2z)))²/z.

For z>150 the same formula gives |zF(z)−1|≤10 z exp(−z)<3^−124, since z exp(−z) decreases there. The resulting integer endpoints for F(q^(j−i)) and q^i are multiplied with the witness weights using exact integers. All normalization and interpolation adjustments use rational arithmetic. snapshot.log contains the minimizing and maximizing grid indices 668 and 178 respectively, the two grid bounds and final brackets after applying the tails and interpolation.

### T3-69 | Between grid points

Let E denote logarithmic differentiation z d/dz. Write J=z/sinh z, g=z coth z−1, r=1−J and a=Jg/r. Then

    E log F = −J−1+2a,    EJ=−Jg,    Eg=g+1−J²,
    E² log F = Jg−2Jg²/r²+2J(g+1−J²)/r.

Here 0<a≤2 since z² cosh z+z sinh z≤2 sinh²z by the series coefficients (2j)²≤2^(2j) for j≥1. Hence |E log F|≤3. Also Jg²/r²≤16 for z≤3 since J>1/4. For z≥3 use J≤1/3, g≤z and z³/sinh z≤6, giving ≤13.5. The positive terms in E² log F total at most 10, so |E² log F|≤32. These bounds also justify the derivative estimate for 1−J in T3-64 because E log(1−J)=a.

For each positive weighted sum Y evaluated against log x or log(1/θ), the corresponding individual terms have absolute log slope ≤4 and absolute second log derivative ≤32, including the factor 1/θ. Thus |Y'|≤4Y and |Y''|≤48Y, where primes are now ordinary derivatives in the log variable. In an interval of width h=log q≤1/128 the linear interpolation error at any point is ≤48 exp(4h)h²Y(point)/8 by the second derivative bound and slope inequality. This is below 0.00051 Y(point). The minimum grid bound divided by 1.00051 and then by 1+4t is a global design guarantee. The maximum grid bound divided by 0.99949 gives the global adverse guarantee.

### T3-70 through T3-72 | How the lists were found

T3-70. game.py and game.log attempted a restricted matrix game with best responses, dropping all unused actions after each solve. The resulting one-point supports cycled between size extremes through the 300-round cap. design.json is that superseded proposal. No mathematical impossibility follows from the cycle.

T3-71. retain.py and retain.log kept previous actions. The gap decreased but exact fractional tableaux became slow. This run was stopped in favor of common-denominator updates. No retained.json was produced.

T3-72. fast.py and fast.log used the same active-set approach with integer tableau updates. The finite game used integer approximations solely to propose weights. A pivot with old common denominator d and pivot numerator u replaces nonpivot entries by (u X_ij−X_ib X_aj)/d and takes u as the new denominator. The run was interrupted after round 58 once a useful certificate was extracted. The proposed gap need not vanish. Run python3 -B snapshot.py > snapshot.log to rebuild the round-57 witnesses from the first 57 additions in fast.log and certify them independently of the search objective. To check the existing lists directly run python3 -B envelope.py. No control_outcome was returned for these local experiments.
