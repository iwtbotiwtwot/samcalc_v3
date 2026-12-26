
## T3-39 | Two readings recover circumference with an uncalibrated trap

Take continuous rates exp(±b)/2, known b≥0, unknown k>0 at zero. Start there, draw an independent exponential observation time with rate cosh q−cosh b, q>b. Measure survival S. Units are those of T3-23. The allowed error ε here is absolute in **log odds**, hence multiplicative in death-to-survival odds, independently bounded in each reading. This models bounded calibration error. Sampling design must separately supply the required precision.

From the same free resolvent as T3-24, the adjusted reading is

    Z(q)=log[(1/S−1)sinh q]=log k+log R_N(q),
    R_N(q)=sinh(Nq)/(cosh(Nq)−cosh(Nb)).

Indeed the Laplace transform of the absorption density is kG/(1+kG), which is the probability of death before the exponential readout. With zero bias, R_N=coth(Nq/2). Thus exp(Z(2q)−Z(q))=cosh(Nq)/(1+cosh(Nq)). This gives an explicit inverse for N, then k. The symmetry b↔−b cannot be resolved from survival alone.

## T3-40 | Sharp adaptive impossibility boundary

Allow any number of probes in the band l≤q≤h with b<l<h, including adaptive choices. Candidate sizes are integers n,…,M+1 with n≥3. Write

    F_j=log R_j(l)−log R_j(h),     G_j=F_j−F_{j+1}.

Every size is identifiable uniformly over k>0 **if and only if** ε<min_{n≤j≤M} G_j/4. Two endpoint readings attain the optimum. One reading cannot identify size, because for any candidate k can be chosen to match it.

For i<j the function log(R_i/R_j) decreases strictly in q. To see this write cosh(Nq)−cosh(Nb)=2 sinh(N(q−b)/2)sinh(N(q+b)/2). The negative derivative is

    H(q)−[H((q−b)/2)+H((q+b)/2)]/2,    H(x)=j coth(jx)−i coth(ix).

It is positive since H increases, by decrease of x/sinh x. Endpoint differencing removes log k with error ≤2ε. Hence G_j>0 and adjacent pairs set the minimum separation. For necessity take a minimizing pair. Shift the two log trap strengths relative to one another so the maximum and minimum of their reading differences are opposite. Now their curves differ everywhere by ≤G_j/2. The pointwise midpoint can answer **every** query for either source at error G_j/4, even along an adaptive transcript. In the unlimited-band limit l↓b,h→∞ the supremal radius is log(1+1/M)/4, from the limiting ratio (j+1)/j at the low end.

## T3-41 | A pair constrained to q and 2q

For b=0 let f(x)=log(cosh x/(1+cosh x)). The gap is G_j=f((j+1)q)−f(jq). Since f'=tanh(x/2)/cosh x has strictly concave log, the integrals over sliding intervals of fixed width first rise then fall. Explicitly the derivative with respect to the left endpoint has sign f'(x+q)/f'(x)−1, which decreases through zero in sign. Thus only j=n and M can limit tolerance. In q each gap has a unique maximum since x f''/f'=x/sinh x−x tanh x decreases strictly, so f'((j+1)q)/f'(jq) decreases from one to zero. At an intersection where G_n increases and G_M decreases, the lower envelope has its unique global maximum.

For fixed n and large M this happens with

    Mq ~ W₀(8M/(2n+1)),     ε_opt ~ (2n+1)q²/16,

where W₀ solves W exp W equal to its argument. In the range (log M)/2≤Mq≤2 log M, the short gap is (2n+1)q²/4 times 1+o(1), the long gap 2q exp(−Mq) times 1+o(1), uniformly by the derivative formula. The short gap increases there while the long decreases by the elasticity bound above. Opposite order at the endpoints gives the intersection and the stated balance. This quantifies the loss from constraining the two settings.

T3-42. Run python3 -B design.py > design.log. It brackets equality of exponentiated gaps with 160 trits and 32 decimal root digits and checks both derivative signs. For sizes 6,…,243 the optimal q is in [0.01509799809270827974,0.01509799809270827975], allowing log-odds error strictly below 0.0001841668513750566729. The slower mean is about 8773.705 time units. The unrestricted supremum is about 0.0010309293. Other maxima in the log cover size caps 27,2187,100001,10000000001.

## T3-43 | Which end of the size range limits precision?

Take l=b+a/M and h²=l²+c/M with fixed a,c>0. Suppose b→0 and Mb→B∈[0,∞]. Then the optimal tolerance radius times 4M tends to

    min{ (2n+1)c/12,  φ(a)+φ(a+2B)−φ(2a+2B) },   φ(s)=s/(exp s−1), φ(∞)=0.

For fixed b>0 instead, put d=a+c/(2b). The two entries in the minimum become

    (d−a)[(n+1)coth((n+1)b)−n coth(nb)]/2,    φ(a)−φ(d).

Thus measuring for times of order M² and M suffices for order 1/M resolution at zero drift. At fixed nonzero drift both means are of order M. These statements refer to log-odds errors and exponential observation times.

**Derivation.** For fixed j and vanishing drift expand log(sinh x/x)=x²/6+O(x⁴) in the factorization of T3-40. After removing terms independent of j and q-only differences, the first mixed term is j²(q²−b²)/12. The derivative of the remainder is O_j(q³) uniformly for b≤q, so M G_j→(2j+1)c/12. At fixed positive drift the continuous limit H(0)=0 in T3-40 gives the first displayed fixed-b entry with j in place of n. Both limits increase with j by strict convexity of x coth x.

For j/M→θ∈(0,1], integrate −∂_j log R_j across the unit interval. Its exact expression is

    (q−b)/expm1(j(q−b))+(q+b)/expm1(j(q+b))−2q/expm1(2jq).

For b→0 the h terms vanish after multiplication by M since M(h−b)→∞. At l this gives the second entry with φ(s) replaced by s/expm1(θs). For fixed b only the first term survives at either endpoint. These functions decrease strictly in θ because the absolute θ derivative [s/(2 sinh(θs/2))]² decreases in s. Thus the limiting large-size minimum occurs at θ=1.

For j→∞ with j/M→0, use T3-40 with i=j and upper index j+1. Here H(x)=∫_j^(j+1) F'(tx)dt with F(x)=x coth x. For fixed b, H(q),H((q+b)/2) tend uniformly to one, H((q−b)/2) to zero, giving (d−a)/2 after integration and scaling. This exceeds the fixed-n limit. For vanishing b and j(q−b)≤1 the integrand in T3-40 is at least a positive constant times min(jq,1). Indeed discard half the positive difference involving (q+b)/2, and in the other half use F'(tx) increasing from zero to one with positive slope on bounded intervals, comparing arguments tq and t(q−b)/2≤min(tq/2,1). If h≤b+1/j integrate this bound over the band, using min(jq,1)≥q min(j,1/h). Multiplication by M then gives divergence. Otherwise use b+1/(2j)≤q≤b+1/j, eventually inside the band, to get order at least M/j. The three subsequence cases exhaust possible minimizing indices.

## T3-44 and T3-45 | Stable finite checks

T3-44. The direct hyperbolic calculation band.py (partial band.log) stalled on fixed b=1/10, M=10^10, when positive exponentials would require very large integer parts. Execution was interrupted. Do not replay the large positive-exponent case. The bounded form in T3-45 completes the same inputs.

T3-45. Run python3 -B stable.py > stable.log, with 130 trits. The identity

    R_N(q)=(1−exp(−2Nq))/[(1−exp(−N(q−b)))(1−exp(−N(q+b)))]

uses only negative exponents. Beyond argument 200 the bound [0,3^−130] includes the exponential. Scans use n=6,a=1 and c=1/2 or 1, b=0,1/M,1/10. At M=100,1000 all adjacent gaps were checked. For larger M=10^4,10^6,10^10 only the two ends were computed. At M=10^10 and c=1/2 the two scaled gaps are about (0.541667,0.850918) for zero drift, (0.541667,0.664534) for b=1/M, and (0.512748,0.472995) for b=1/10. The limiting sensor constraint changes ends. This is the finite check of the preceding asymptotic prediction.
