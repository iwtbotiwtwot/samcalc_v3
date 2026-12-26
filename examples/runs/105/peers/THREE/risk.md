
## T3-59 | Exact limiting error, even with adaptive rates

The switch in T3-55 also governs minimax probability of naming the wrong size. With its assumptions, let the fixed sample budget satisfy n d/M²→B∈(0,∞) and put S=max(c²/4,F(x⋆)). With Φ the standard normal distribution function,

    inf over protocols sup over N,k Pr(wrong size) → Φ(−√(B S)/2).

The infimum allows randomized settings chosen after seeing previous binary outcomes. A predetermined schedule attains the limit. Equivalently for a fixed target error α∈(0,1/2), the least particle count is asymptotic to 4[Φ⁻¹(1−α)]² M²/(d S), by monotonicity and continuity. This sharp prediction and the finite bounds T3-51 concern independent walkers. Each yields one bit at the programmed random horizon. No times of death, individual clock values or extra trajectories enter the inference.

### T3-60 | Adaptive lower bound by matching information

Take the adjacent endpoint hypotheses in T3-56, and write p for the first death probability, D for the second minus first log odds at a chosen setting. Put I=p(1−p)D² and let I_max be its supremum over positive q. By T3-56 and the uniform angle comparison, I_max=(S+o(1))d/M². Uniformly |D|≤2/M for large M.

Under the first source, a bit Y contributes to the log likelihood ratio of the second against the first

    D(Y−p)−I/2+O(I/M).

This is Taylor's formula for the log normalizer from T3-52, including probabilities close to zero and one. For this binary comparison alone, enlarge the experiment at each step with an extra independent normal reading of variance one. Its conditional means are zero and √(I_max−I) under the two respective hypotheses. The original protocol ignores these extras in choosing rates. An optimal decision in the enlarged experiment can always ignore them too, giving a lower bound on the original error.

Under the first hypothesis the centered increments D(Y−p)+√(I_max−I)Z, Z standard normal, have conditional variance exactly I_max. The sum of conditional absolute third moments is at most a constant times n(I_max/M+I_max^(3/2)), tending to zero. This gives a Gaussian limit directly. For any fixed real u the conditional characteristic function is 1−u² I_max/2 plus an error bounded by |u|³/6 times the third moment. Iterate conditional expectations, using that the leading term is deterministic and the cumulated errors vanish. Query randomization is common to the hypotheses and adds no likelihood term. The full log ratio therefore tends in distribution to Normal(−BS/2,BS), uniformly in the sense that the argument works for any sequence of policies.

The best average error under equal prior weights is half the expectation under the first source of min(1,exp(log ratio)). This bounded continuous function passes to the limit, giving Φ(−√(BS)/2) by splitting the Gaussian integral at zero. Worst-case error is at least this average even before the extra readings are removed.

### T3-61 | A decoder attaining the bound

Use ceil(n√d) independent preliminary particles at q_s=√(2d)/M. Keep every size for which some allowed trap has predicted angle within d^(1/8)/M of the empirical angle. The probability of discarding the true size tends uniformly to zero by T3-53, since the concentration exponent is of order d^(−1/4). With no retained size choose arbitrarily. With one, use it.

For any two retained parameter choices of different sizes, the slow chord is o(1/M). The argument in T3-57 forces a single adjacent pair i,i+1 with i/M→1. Three retained sizes are impossible for all sufficiently large M, by applying the same reasoning to the outer pair. Moreover the lower-size log trap is log K+o(1/M) and the upper is log K+η+o(1/M), since their difference is (1+o(1))/M and the entire allowable interval has that length. All these conclusions are uniform by contradiction along subsequences.

Use the remaining particles independently. When c≥c⋆ take q_s. At this setting all possible lower-size log odds exceed the upper-size values for these pairs, because the gap at the closest endpoints is ≥(c√d−O(d))log(1+1/M). Test using the midpoint of the two endpoint death probabilities, at k=K for i and k=K exp η for i+1. Threshold errors are largest at these closest endpoint probabilities by stochastic ordering of the binomial. Both approach 1/2 and their distance divided by a single-particle standard deviation is ≥(c/2−o(1))√d/M.

For c<c⋆ take q_f=x⋆/M. Again use the midpoint of the same two endpoint predictions, now with the upper size giving higher death probability. All retained parameters within each size alter those probabilities by o(d/M), by the preceding trap localization and the O(d) logit derivative. The endpoint probabilities have common leading value d coth(x⋆/2)/x⋆. Their difference in single-particle standard deviations is (√F(x⋆)+o(1))√d/M by T3-57.

In either case the remaining sample variance of the count diverges, including on the fast branch where it is of order M². Standardizing the binomial gives a normal limit (the bounded centered summands divided by the count standard deviation vanish uniformly). Conditional on the preliminary readings and retaining the truth, the two tails at the midpoint are bounded asymptotically by Φ(−√(BS)/2). This yields the matching upper bound. In this regime the preliminary reading only resolves which neighboring comparison must be made. The second setting is determined before observing any data.

### T3-62 | Direct binomial check

Run python3 -B risks.py > risks.log, with 120 trits. Compare just (M,K) and (M+1,K exp η), d=1/M, n=9M³. Use every particle at the branch's main setting and take the exact likelihood threshold. The experiment here is the simple binary comparison, so no localization sample is needed. For death odds o<r the smaller-odds decision includes counts up to

    floor[n log((1+r)/(1+o))/log(r/o)].

The interval endpoints agreed on every threshold. At each odds value the script starts an unnormalized binomial mass at one near its mode and propagates both ways with exact successive ratios rounded outward on a 3^120 denominator grid. When the next upper ratio U/V<1 and current upper integer weight h is small, the whole remaining tail is bounded by ceil(hU/(V−U)) grid units since successive ratios decrease. Normalization outward gives the two error enclosures. Normal probabilities use the first 80 integrated exponential series terms and a first-omitted-term allowance bounded by the magnitude of the final retained numerator term for arguments <2.

| M | particles | equal-prior error c=0 | equal-prior error c=2c⋆ |
|---|---:|---:|---:|
| 10 | 9000 | 0.265393 | 0.122222 |
| 30 | 243000 | 0.259123 | 0.107705 |
| 100 | 9000000 | 0.257468 | 0.101225 |
| 300 | 243000000 | 0.257051 | 0.098605 |
| limit | | 0.256853 | 0.095749 |

The table rounds to six decimal places. risks.log retains both errors and the complete numeric bounds.
