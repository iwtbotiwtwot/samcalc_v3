## T3-26 | Finite enclosures far below the grid

Use N=6, k=1, δ=10^(−m) for m=9,18,45,90. Run python3 -B late.py > late.log. This builds on the logarithmic transport idea in Run 104 THREE TH3-11/14. Here the observable is the optimum excess survival contrast, and both spectral and timing errors are propagated into its mantissa.

| m | best time, approximately | gain mantissa enclosure | decimal exponent |
|---|---:|---|---:|
| 9 | 34,441,030,564.22967 | [1.7502278323218,1.7502278326755] | −1464518700 |
| 18 | 66,513,156,064,640,041,857.902 | [2.7424683221755,2.7424683221756] | −2828305624047555917 |
| 45 | 1.6109474 × 10^47 | [2.3498566759187,2.3498566759188] | −6850151019708232199221271718942276276404556981 |
| 90 | 3.1753714 × 10^92 | [3.9509472633091,3.9509472633092] | −13502472716536001650988320189133373831265190902576645441825869518201266292010150051020329407 |

The measured quantity is a difference of probabilities. The bounds describe expected values with exact model inputs, without measurement noise. These scales explain why the location can change dramatically while the observable has already leveled off.

### T3-27 | Explicit error accounting for the table

Here are bounds sufficient to reproduce the certificates. For δ≤10^−9, direct polynomial bounds give 0<7−C≤107δ, 0.05<A<0.06 and 0.09<γ<0.11. For example T₆=32z⁶−48z⁴+18z²−1, S=32z⁵−32z³+6z, so D'(1)=106, S(1)=6 and the sum of absolute second derivative coefficients of D is below 2500.

For the ring, divide the folded evolution by the positive eigenvector in T3-24 and multiply by exp(δt). The transformed generator Q has row sums zero. In P=I+Q/4 every stay and every adjacent move on 0,…,5 has probability ≥1/16. Indeed the eigenvector starts at 1,2−δ and its successive increments decrease by 2δ times the current entry, so adjacent ratios are between 1 and 2. Every row of P³ assigns at least 16^−3 to site 2. Subtracting this common mass contracts the range of a function by at least that fraction. Averaging the bound (1−16^−3)^floor(j/3) over Poisson(4t) gives

    |e^(δt)b(t)−A|≤2 exp(−t/3072).

The derivative of the left signed remainder is bounded by 16 exp(−t/3072) by applying Q to the same centered evolution.

For the line, divide the density by √(2x)/π. The ratio R=√(1−x/2)/(1+2x−x²), extended by zero past 2, lies in [0,1] and satisfies

    0≤R−(1−9x/4)≤7x².

On [0,2], multiply the difference by the denominator. The numerator becomes √(1−x/2)−1+x/4+(11/2)x²−(9/4)x³. Rationalizing the first three terms bounds them between −x²/8 and 0, giving both inequalities. Beyond 2 they follow directly. Write w=1/t, J=c t^(−3/2) and M_j for the jth moment of x weighted by exp(−xt) including the atom. For t≥10^5, Gaussian gamma integrals and the exponentially small atom give

    1−27w/8 ≤ l/J ≤ 1−27w/8+28w²,
    |M₁/J−3w/2|≤9w²,    M₂/J≤4w².

Indeed the leading normalized moments are 1,3w/2,15w²/4 and the atom contributes less than w²/100 to each. Thus the hazard at 10^5 exceeds 10^−5. Since 7−C≤107δ, T3-25 applies up to 10^5. From there to 3/δ, b≥0.049 exp(−3) while l<10^−7. Later −l'/l≤1.6/t and the ring derivative remainder is below δ/10 relative to its main amplitude, so the ratio is strictly decreasing.

For y=δt≥3 define

    F(y)=y−(3/2)log y−log(A/c)+(3/2)log δ+log(1−27δ/(8y)).

Then |log(l/b)−F(y)|≤80w² by the preceding bounds, since the ring relative error is below w² in this range. late.py uses nine approximate Newton updates only to propose a center. Strict interval signs including ±80w² at both endpoints certify the bracket, independent of how the center was obtained. Working precision is 10m+140 trits. No time discretization is used.

At the crossing divide the gain by exp(−γt)J. Its difference from

    (1−27w/8)δ/[γ(γ+δ)]−3w/(2γ²)

is at most 10000 w². Expand 1/(γ+x)=1/γ−x/γ²+x²/[γ²(γ+x)] in the tilted line integral. The three moment errors cost at most (28/γ+9/γ²+4/γ³)w². Replacing the integrated ring term by l(t)/(γ+δ) costs at most w² after division by J because 4 exp(−t/3072)/(γJ)<w² for t≥3×10^9. The sum fits the allowance. The time bracket enters both the prefactor and scaled_exp, which keeps the ternary exponent separately. No subtraction of two near-equal survival readings is needed.
