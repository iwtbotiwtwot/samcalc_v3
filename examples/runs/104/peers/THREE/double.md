
## Exactly two laws exclude both four and five children [PROVED with finite interval certificate]

Allow both parameters of the correction distribution to vary. In the full parameter range of the probability-law theorem there are **exactly two** pairs for which L is the total size of an ordinary Galton–Watson tree whose offspring distribution gives zero mass to both 4 and 5. For each pair all other counts occur. Write r=ε+δ and κ=1/2+r.

| r | δ | ε |
|---|---|---|
| 0.42335257641017294151… | −0.16077870013399929981… | 0.58413127654417224133… |
| 0.43395275935793263799… | 0.19206951882427983988… | 0.24188324053365279810… |

Each row is certified to 28 decimal places in double.log. The missing fourth and fifth counts concern **offspring per individual**, while every positive total size has positive probability.

### Finding both pairs and excluding all others

Use the preceding recurrences for φ with U² replaced by UV. Since κ>1 is impossible by the second derivative argument, it suffices to check 0≤r≤1/2, −1/2<δ<1/2, δ<r. For j=4,5 clear the positive denominator

    Q_j=∏_{i=1}^j (i²−δ²)^floor(j/i).

Then Q_j t_j has degree at most j in r and at most deg Q_j in δ. Indeed U_n,V_n each have one factor from each corresponding denominator up to n, and are bounded at infinity as rational functions of δ for fixed r. In every product contributing to index j the indices sum to j. Thus no factor occurs more often than the stated integer bound. This also proves the degree bounds for interpolation.

* Run python3 -B double.py. Exact rational seeds (0.42,−0.17) and (0.42,0.2) supply numerical Newton candidates. First derivatives are propagated together with the values by product and quotient rules in 220-trit balls. In each square of radius 10^−35, the maximum norm of the preconditioned center residual is below half the radius and the row norm of I−H J below 1/2, with H the inverse center Jacobian and J the interval Jacobian of (t₄,t₅). Thus both zeros exist. The logged list called negatives records **lower endpoints** below zero, including the two roots whose intervals straddle zero.
* Run python3 -B exclude.py. The script interpolates the two numerator polynomials at equally spaced rational nodes through the full degrees in both variables. It converts power coefficients a_i to Bernstein coefficients Σ_{i≤k} a_i binom(k,i)/binom(n,i) on the rescaled unit interval. Exact midpoint subdivision alternates axes. Bernstein coefficients of one strict sign exclude a zero by convexity. At the excluded edges δ=±1/2 the boundary coefficients alone may vanish, since all interior basis weights are positive in the δ coordinate. The first strict-only attempt reached a depth guard at the excluded corner (1/2,−1/2), retained in exclude_first.log. Treating that edge explicitly resolves it.
* In exclude.log the 292 leaves split into 180 excluded by coefficient four, 108 by coefficient five, and two in each of the candidate neighborhoods. Each surviving rectangle lies within 10^−6 per coordinate of an interval upper endpoint of the corresponding narrow root enclosure. On larger squares of radius 10^−5 about those enclosures the Jacobian contraction bounds are below 0.096, so two zeros in any such square are impossible. This is a complete cover and includes internal subdivision boundaries.

### Positive probability for all remaining counts

The same induction as for a single exponent works with adjusted constants. Here are the details needed to reproduce the certificate. Use v_n=[s^n](UV−1), and let u_n denote the coefficients of either U or V. The checks in double.py include both root boxes. Through index 512 they certify t_n>0 outside 4 and 5, b_n>0 for n>8, total negative part of b through 512 below 0.65, b₁<1.5, and for 32≤n≤512 the bounds b_n≤1.1d_n and n t_n≤40d_n. For 128≤n≤512 they give n u_n/d_n<1.2.

For either hypergeometric sequence write its parameters as −a,−b,c with a,b in (0,1), c+a+b=1+κ. The consecutive ratio of n u_n/d_n is

    (n+1)(n−a)(n−b)/[n(n+c)(n−κ)] ≤ 1+5/n²  for n≥512.

The quadratic terms cancel on subtraction, and c<1.5, κ<1 bound the remaining linear and constant terms. Thus n u_n/d_n≤1.2 exp(5/511)<1.25 beyond the seed. Adding 1.25/513 for each remaining coefficient sum proves (U(1)−1)+(V(1)−1)<0.53 and Σ v_j<0.58. Gauss summation gives Σ j v_j=U(1)V(1)[ε/2+(1/2+δ)r]/κ<2. These inequalities are checked in double.py. Hence v_m≤5d_m/m for m≥256 by the same split at m/8 and m/2: the total multiplier is bounded by 2.5+1.25(1.52·0.53+8.2·2/32)<5, using the first moment for the part beyond m/8.

Now Σ|b_j|≤1.58/0.42<3.77. In the b recurrence at n≥513 the part with j≤n/2 costs at most 1.1(0.58+14/n)d_n. The rest costs at most (12·3.77+41·1.1)d_n/n by splitting n−j at n/4 as before. This leaves b_n>d_n/8. For the upper bound only n−j≤8 can cause an increase, giving b_n≤[1+(5+12·0.65)/n]d_n<1.1d_n. Thus Σ|b_j|≤2.3 and Σ|t_n|≤exp((2.3+1.5)/2)<7. The offspring recurrence for n≥513 gives

    1/8−0.65·40·1.04/(n−8) ≤ n t_n/d_n ≤ 2.3·8.2·40/n+1.1·4.1·7.

The left side is positive and the right below 40. This proves the two asserted distributions and completes the exclusion.
