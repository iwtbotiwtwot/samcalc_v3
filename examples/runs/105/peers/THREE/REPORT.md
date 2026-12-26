# THREE | How many particles reveal a hidden ring?

**Choosing the observation time after a pilot measurement saves particles.** In the weak-trap regime below, even the best schedule fixed in advance requires **6.17% to 6.30% more particles** for the same limiting chance of identifying the circumference. The calculation also gives a practical rule for the main observation time and a way to tell when feedback stops helping.

Start each particle at the only trap on a ring. It jumps left and right at rate 1/2 in each direction and can disappear at rate k while at the trap. The size is any integer from 3 through M+1. The trap strength is constant across trials and known only within [K,2K]. For each fresh particle choose a rate, draw an independent exponential observation time, and keep just one bit indicating whether it survived. Only the rate and bit enter the decoder. Take M large with d=KM tending to zero. Costs count particles. The time unit is the reciprocal of the total jump rate.

The main setting after a pilot is q≈3.7579518667 divided by the estimated circumference. The exponential rate is cosh q−1. For a large ring of size N this means an average wait of about 0.142 N² time units. The pilot measures an approximate size and a combination of size and trap strength. The main reading distinguishes neighboring sizes. T3-65 gives the complete procedure, including how to handle sizes much smaller than the upper bound.

### T3-82 | Worked decision

For n independent particles with nd/M² tending to B, the best worst-case error tends to 2Φ(−√(BC)/2), where Φ is the standard normal distribution function. The constants below come from a direct rate optimization and a separate pair of finite lists enclosing the best passive design over every positive rate. Passive here includes randomized schedules independent of the observed bits.

| Schedule | C | limiting error at B=64 |
|---|---:|---:|
| Pilot followed by a tuned rate | 0.189561061597… | 0.08158819… |
| Best preselected rates | [0.17833911,0.17854262] | [0.09099502,0.09117946] |

The distinction is between two information models. If a sensor supplies log odds with a fixed bounded error, two extreme settings already do as well as any adaptive protocol (T3-40 and T3-46). If a sensor supplies individual survival bits, precise odds near zero or one cost particles. With a factor-two trap uncertainty the adaptive advantage above follows. With much tighter calibration a second transition appears, and preselected rates attain the adaptive limit (T3-55 to T3-61).

Run python3 -B example.py > example.log for the table and ratio. The 120-trit normal integral uses the series in T3-62. Evaluating separately at the two endpoints by monotonicity sharpens direct interval propagation. At B=9 the corresponding errors are 0.51370525 and between 0.52620185 and 0.52643771. All these are enclosures of limiting predictions. Finite binomial checks on two specified sources appear in T3-62.

### How the question changed

The first sweep found that a small ring can decay either faster or slower than a large one after rescaling time. Each pair reverses exactly once. Alongside Run 105 TWO's arrival-loss counts, the physical clock led to a different question. If a count law changes sharply while the decay barely changes, which survival reading actually reveals the underlying ring? In the tick model two different walks can agree for four observations even with a modulated trap. The fifth resolves the local walk, but the first signal of a large circumference can be exponentially small. Replacing a fixed tick by a random horizon made a large contrast possible. The final step was to price that measurement in individual particles.

| To reproduce or use | Sections |
|---|---|
| Invert the readings and choose a sensor band | T3-39 to T3-47 |
| Count particles, compare feedback with fixed schedules | T3-51 to T3-72, T3-74 and T3-75 |
| Track the calibration transition | T3-55 to T3-61, T3-73, T3-76 to T3-80 |
| Distinguish a ring from an infinite line, even near a timing singularity | T3-10 to T3-38 |
| Compare ring sizes and the arithmetic of surviving counts | T3-1 to T3-9, T3-48 to T3-50 and T3-81 |

All findings are outside SAM, in stochastic processes, inverse problems and experimental design. Subsections define their local symbols. In particular k is a continuous killing rate and p in the discrete walk is an arrival-loss probability. In the statistical derivations p denotes a Bernoulli death probability.

### Evidence and context

Run 105 session duck_run_20261226T034032Z, peers/THREE. All script and evidence paths are relative to that directory. The unchanged local samcalc_v3_0.py is a byte copy of ../../reading/01_samcalc_v3_0.py. ring.py checks its loaded path and SHA-256 against both source and preparation value 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. Calculations are deterministic with no random seeds. Core enclosures use ternary intervals, including scaled exponents, and exact counts use integers and rational arithmetic. The native symbolic denominator check is THREE_FOLD6 in T3-31. No native task here was a declared control. Local diagnostics are identified separately.

For a short reproduction run calibrate.py, envelope.py, example.py and risks.py with python3 -B in that order. The first gives the optimal adaptive constant. The second evaluates the retained design and adverse weights. The third turns both constants into limiting error bounds. The fourth checks finite simple hypotheses by binomial probabilities. No optimizer run is required to verify the design bounds. Further commands accompany the results. Use fresh output names to preserve the retained logs. RESULTS_INDEX.md locates all findings and evidence.

[Random walks with imperfect trapping in the decoupled-ring approximation](https://arxiv.org/abs/cond-mat/0107434) studies single-trap ring survival perturbatively. The present work uses an exact single-site resolvent to design measurements with unknown size and killing rate. Run 104 TWO T2-A covers uniform translation menus. Arrival-specific filtering changes the transition and calls for the separate argument in T3-5 to T3-9. Run 104 THREE TH3-11 and TH3-14 motivate resolving the critical timing difference in log coordinates. Earlier measurement design and residual calculations in Run 104 ONE-04/05 and FOUR F47/F61 concerned different data models.


[Controlled Sensing for Multihypothesis Testing](https://arxiv.org/abs/1205.0858) studies controlled tests at fixed sample sizes and sequentially, including optimal binary error exponents. T3-59 and T3-63 address a growing set of ring sizes with a common unknown nuisance parameter and a nonvanishing limiting error. Their constants come from the specific survival law derived below.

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

## T3-46 | Two settings and two pairs suffice at every size

The asymptotic end competition in T3-43 has an exact counterpart. **For every b≥0, every b<l<h and every size range in T3-40, the sharp radius is min(G_n,G_M)/4.** Thus even a range of billions of unknown sizes needs just four evaluations of the endpoint statistic F_j. T3-45's large-range endpoint checks now give the global tolerance without an interior scan.

Extend F_j to F(x) on positive real sizes. Put K(t)=(t/(2 sinh(t/2)))² and define

    w(s)=1_[l−b,h−b](s)+1_[l+b,h+b](s)−1_[2l,2h](s).

Twice differentiating log R_x in x by its hyperbolic factorization gives

    x² (−F''(x)) = x ∫ w(s) K'(xs) ds.

Both positive intervals begin at or before 2l and end before 2h. Thus w is nonnegative before 2l and nonincreasing thereafter until 2h. It has one change from positive to negative ignoring zeros. By T3-47, for x₂>x₁ the ratio (−K'(x₂s))/(−K'(x₁s)) strictly decreases in s. So once the integral against −K' is nonnegative it stays strictly positive, by comparing this ratio with its value at the sign change. Near x=0, −F''(x)→(h²−l²)/6>0. For large x the smallest argument (l−b)x dominates the exponential tails and −F'' is negative. Hence −F' first increases then decreases, strictly. Its integral over [j,j+1] is G_j and is likewise unimodal. The sliding integral derivative compares the values at its right and left ends and decreases through zero while the ends straddle the peak. This gives the claimed minimum, with ties permitted at the ends.

### T3-47 | A self-contained kernel argument

For positive f write E_f(u)=u f'(u)/f(u). Put g(u)=u coth u−1. Then E_g has strictly negative derivative on (0,∞). Indeed g=u²/3−u⁴/45+O(u⁶), so this holds near zero. Suppose a first zero of that derivative occurs at a>0. Since g''=2g/sinh²u, E_{g''}=E_g−2u coth u is strictly decreasing through a. Integration from zero preserves a strictly negative elasticity derivative in this case. To see this for H(u)=∫₀ᵘf, integration by parts with lim_{v↓0} v f(v)=0 gives E_H=1+∫₀ᵘ E_f f/H(u) (the integral is divided by H(u)). Equivalently E_H'(u) = [f(u)/H(u)] [E_f(u) − (E_H(u)−1)]. This is strictly negative for decreasing E_f. Apply successively to g'' and g', using g(0)=g'(0)=0 and positivity on the open interval. This contradicts the putative zero at a.

Finally E_K(t)=−2g(t/2), and −K'=2K g(t/2)/t. Its elasticity is strictly decreasing as the sum E_K+E_g(t/2)−1. Differentiating the log ratio in T3-46 with respect to log s now gives its strict sign.

## T3-51 | Counting individual particles changes the optimal trap

Under a concrete sampling model the best trap is neither very strong nor very weak. For an unknown ring size between 3 and M+1 with M≥6, jump rates 1/2 in each direction, trap at the start and unknown killing rate k∈[K,2K], the minimax particle budget for exact size recovery with error probability ≤α, 0<α≤1/4, is

    Θ((K M³ + M/K) log(1/α)).

Each fresh particle yields just one bit, alive at an independent exponential readout of chosen rate cosh q−1 or dead by then. The observer records only the rate and the binary outcome. The budget counts independent particles, with no charge for elapsed time. Even adaptive rate selection cannot improve the order. In particular a trap calibrated to within a factor two should be made of order 1/M in these time units, giving order M² particles at fixed confidence. For a fully calibrated weak trap the cost remains of order M² even below that scale.

More precisely, allow k∈[K,K exp η], 0≤η≤log 2, and define

    d=KM,   λ=max(0,1−η/log(1+1/M)).

Then the budget up to universal constants is

    M² log(1/α) × { d                    for d≥1,
                    1/(d+λ²)            for d≤1. }

The formulas agree up to a factor two at one. A calibration error of order one part in M can therefore change the weak-trap cost by an arbitrarily large factor. The threshold width in λ is of order √d. These estimates give the order of the finite-sample cost.

### T3-52 | Adaptive lower bounds

The death log odds for query q>0 are

    z_j=log k+log coth(jq/2)−log sinh q.

An independent Bernoulli readout with log odds z has variance V=exp z/(1+exp z)². Changing z by |Δz|≤2 costs at most exp(2)V(Δz)²/2 in relative entropy by Taylor expansion of log(1+exp z), since |d log V/dz|≤1. Throughout this section constants in inequalities marked ≲ or ≳ are universal.

Compare j=M with j=M+1 and put x=Mq. At common k=K the absolute log-odds change is ∫_M^(M+1) q/sinh(tq) dt ≤ x/(M sinh x). For d≥1, V≤sinh q/K≤sinh x/d by convexity. Thus any reading costs at most a constant times 1/(dM²) in relative entropy, since x²/sinh x is bounded.

For d≤1 choose the larger ring's k to be K exp(min(η,log(1+1/M))). Now the change has magnitude at most a constant times

    [λ+min(x²,1)]/M,

by subtracting the integral from ∫ dt/t and using 1−v/sinh v ≤ min(v²,1). Also V≤min(1,K coth(x/2)/sinh q)≲min(1,d(1+1/x)/x). Thus every query costs at most a constant times (λ²+d)/M². In particular the uncalibrated case cancels the leading low-frequency distinction by choosing k proportional to size.

For completeness, sum the conditional entropy costs over readouts by factoring the likelihood ratio along the transcript. Conditioning on the same recorded past selects the same query rule in both experiments, including randomized choices. A decision with error ≤α in each must have transcript divergence at least (1−2α)log((1−α)/α) by grouping outcomes by the decision on the smaller size and applying the log-sum inequality. This is bounded below by a universal multiple of log(1/α). The lower bounds follow.

### T3-53 | Achievable sampling schedules

Use the angle θ=arcsin √p for death probability p. Its derivative in log odds is √V/2. A log-odds difference of magnitude at least a≤1 therefore separates angles by at least exp(−1/2) a√V/2, by integrating only the first a units from the true value. An empirical angle from R independent bits has probability ≤2 exp(−R u²) of error ≥u. Indeed the two binomial Chernoff bounds follow by minimizing the exponential moment (1−p+p exp t)^R at the corresponding empirical fractions. The Bernoulli relative entropy is ≥−2 log cos(angle difference) by Jensen applied to the square-root likelihood ratio, hence at least the squared angle difference.

Take dyadic size scales s=2,4,8,… up through the largest power of two at most M+1. For true size j∈[s,2s] query q=1/s,2/s. The log-odds difference between settings, adjusted by known log sinh terms, is f(j/s) from T3-41. Every different integer size changes this by at least c/s for an absolute c>0. Use monotonicity and the positive minimum of f' on [1/2,5/2] for the nearest neighbors. Thus at least one log odds differs by c/(2s) regardless of the other trap strength. At the true size both variances are bounded below by a constant times min(Ks,1/(Ks)), since coth is bounded on these arguments and sinh q is comparable with q. Consequently

    R_s = ceil(C₀(s/K+Ks³) log(C₁ M/(αs)))

particles per setting suffice for large universal constants. Specifically assign each setting a confidence radius in angle from the preceding bound with failure allocation proportional to αs/M. Accept a size if some admissible k matches every angle within its respective radius. With probability ≥1−α the true pair is feasible, and at the true dyadic scale the angle separation excludes every wrong size by the triangle inequality. Summing the geometric budgets including the logarithms yields T3-51 when d≥1 or λ²≤d.

For λ²>d with d<1 a single setting q=√d/(4M) suffices. Neighboring sizes j,j+1 have possible log-odds intervals separated by at least

    [1−(M+1)²q²] log(1+1/j)−η ≥ (λ/2)log(1+1/j),

since (M+1)²q²≤d/8 and d<λ². The possible intervals thus remain ordered. At size j, death odds are comparable to M/j and V≳j/M. Nearest-interval decoding in angle has margin ≳λ/√(Mj)≳λ/M. The angle bound gives the remaining upper estimate.

### T3-54 | How many distinct rates are necessary?

In the weak uncalibrated case d≤1, η=log 2, at fixed confidence, **Θ(log log M) different settings** are necessary and sufficient to achieve order M/K particles with a fixed menu of rates. This contrasts with two readings in T3-40, where measurement precision is supplied independently. Here the same error in log odds has a cost determined by the probability being measured.

For necessity repeat the lower-bound comparison at neighboring j,j+1 with k=K,K(1+1/j). The argument with x=jq bounds each divergence by

    constant × (K/j) min(x²,1/x).

If at most C₀ M/K particles are used, some permitted setting must give divergence at least c K/M, with c depending only on the budget constant and confidence. Thus writing u=log(M/j), v=log(Mq), the menu must hit [u/2−O(1),2u+O(1)]. Choose u values from a sufficiently large fixed constant up to (log M)/2 in geometric progression of ratio five, rounding j to the nearest integer. These intervals are disjoint and their count has order log log M. This applies even to adaptive selection from a fixed menu.

For sufficiency use a baseline q₀=1/M. Add q_v=exp(v)/M for v=1,(3/2),(3/2)²,… capped at log M with the final cap included. The first setting covers −log(1+1/M)≤u≤1.2. Each further setting covers 0.8v≤u≤1.2v, with no gaps. Compare adjusted log odds at q₀ and q_v. The derivative magnitude of the difference at real size t is

    [J(t/M)−J(tq_v)]/t,      J(x)=x/sinh x.

For t within one step of j≥3, this is ≳min((jq_v)²,1)/j. Indeed tq_v≥e t/M, t/M≤2, and J strictly decreases, with 1−J(x)~x²/6. If tq_v≥1 use J(2)>0 for large arguments and compactness on the intermediate region. Thus the same lower bound holds on the separation from any other integer size by monotonicity.

At q≤1 the death odds at size j are comparable to K(1+1/(jq))/q. The inverse variances at the two settings are therefore ≲1+d exp u+exp(v)/d, using the largest odds at q₀ and smallest at q_v. As in T3-53 the required sample count for this pair, before the log confidence factor, is bounded by a constant times

    j² max(1,exp(4(u−v))) [1+d exp u+exp(v)/d].

Divide by M/K=M²/d. The result is ≲exp(−0.4v) in the specified interval. When u≤v the largest exponent is v−2u or −u, and when u≥v it is 3u−4v or 2u−3v. The first setting costs only a constant multiple. Allocate failure probabilities proportional to α exp(−0.2v) and use independent baseline samples for each pair. The sum including the confidence factors is O((M/K)log(1/α)), as required.

## T3-55 | A jump between two optimal observation scales

Use the particle model of T3-51. In the joint limit M→∞, d=KM→0 set η=(1−c√d)log(1+1/M) with fixed c≥0. A nonadaptive design allocates fractions of its particles to query values q. For two candidate sources define the squared chord

    H² = (√p−√p')²+(√(1−p)−√(1−p'))²

of their death probabilities at a setting. This is twice the squared Hellinger distance in the convention Hellinger squared = one minus affinity. Average the chord squared over settings, then minimize over **all different sizes and all allowed k,k'**. The supremum of this minimum over designs, multiplied by 4M²/d, tends to

    max{ c²/4, F(x⋆) },     F(x)=coth(x/2)(1−x/sinh x)²/x.

The unique maximizer x⋆>0 solves x²(2 cosh x+1)−2x sinh x−sinh²x=0. The switching value is c⋆=2√F(x⋆)≈0.8707722127. For c≥c⋆ use q=√(2d)/M alone. For c<c⋆ use q=x⋆/M with fraction 1−√d, and the slow q=√(2d)/M for the remaining √d fraction. The corresponding mean times are asymptotic to M²/d and 2M²/x⋆². This optimizes a specified separation criterion. For independent readings affinities multiply, so the mean squared chord gives the leading per-particle negative log affinity up to a factor two for close alternatives. The finite-confidence error estimates are T3-51.

### T3-56 | Why no observation rate can beat the limit

Use the pair (M,K),(M+1,K exp η). The log-odds change is exactly

    log(1+1/M) [1−c√d−R],    R=average of J(tq) on M≤t≤M+1 under normalized dt/t,

where J(x)=x/sinh x. Uniformly, the chord is the angle difference times 1+O(M^−2), and the angle difference in magnitude is √V times the absolute log-odds change divided by two, up to relative O(1/M), by the bounded log derivative of variance. Thus the scaled squared chord is (1+o(1))V(1−c√d−R)²/d. Consider any sequence of settings, x=Mq.

* At a positive finite limit of x, V/d→coth(x/2)/x and the limiting score is F(x).
* For x→∞, V/d≤coth(x/2)/x→0.
* For x→0, 1−R=O(x²), and √(V/d)(1−R)=O(x) by the same odds bound. The residual c√V is at most c/2, reached at x=√(2d) as the death odds tend to one.

These subsequence bounds limit every design average. The derivative of F has the sign of the displayed root equation by logarithmic differentiation. The coefficient of x^(2j) in that equation is [8j(j−1)−2^(2j−1)]/(2j)! for j≥2. It is positive for 2,3 and negative thereafter, with earlier coefficients zero. Dividing by x⁶ therefore gives a strictly decreasing function from positive infinity to negative infinity. This establishes uniqueness.

### T3-57 | Why a vanishing allocation protects the full size range

At the slow setting, with i<j two sizes, both death odds at size i are comparable to M/i uniformly in allowed k. The absolute log-odds difference is at least

    (1−O(d)) log(j/i)−η,

since J(tq)=1−O(d) throughout the range. The chord is bounded below by a constant times √(i/M) times the lesser of one and the positive part of this expression, by the angle argument in T3-53.

Consider any pairs with bounded scaled design score. Both proposed designs allocate at least √d to the slow setting, so their slow chord must be O(d^(1/4)/M)=o(1/M). If i=o(M), the lower bound above is ≳1/√(iM), impossible. With i/M bounded away from zero the actual log-odds difference must be o(1/M), forcing j−i=1, i/M→1 and M log(k'/k)→1. Indeed the distance in log size times M is at least (j−i)M/j, while Mη→1. At these sizes V→1/4 for the slow setting. The residual difference is at least (c√d−O(d))log(1+1/M), giving the lower limit c²/4 for the slow-only design. For the mixed design, the faster setting now has V/d→coth(x⋆/2)/x⋆ and M times its signed log-odds change tends to 1−J(x⋆). Its allocation tends to one, giving F(x⋆). This establishes the full maximin value.

T3-58. Run python3 -B calibrate.py > calibrate.log. samcalc with 270 trits brackets x⋆ in [3.757951866703446136,3.757951866703446137], F(x⋆) in [0.189561061597093837,0.189561061597093838], and c⋆ in [0.870772212687322348,0.870772212687322349]. For the T3-56 pair with d=1/M, M=10^m, m=3,6,12,18, the script computes both finite scores directly from square roots. At m=18 the slow and fast scores respectively start 0.047390 and 0.189561 at c⋆/2, then 0.758244 and 0.189561 at 2c⋆. At c⋆ the slow score still exceeds the fast score by about 2.55×10^−10 at m=18. The limiting tie does not impose an exact finite tie.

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

## T3-63 | With a factor-two trap uncertainty, feedback has a sharp advantage

Stay with independent particle bits from T3-51 and k∈[K,2K]. Let M→∞, d=KM→0, and n d/M²→B∈(0,∞). Write F(x) as in T3-55 and define

    V(μ,θ)=∫ F(θx)/θ dμ(x),    C_pass=sup_μ inf_{0<θ≤1} V(μ,θ),

where μ ranges over probability distributions on positive x. Now the minimax error probabilities tend to

    adaptive rates        2Φ(−√(B F(x⋆))/2),
    preselected rates     2Φ(−√(B C_pass)/2).

Preselected includes random schedules independent of outcomes. There is a strict gap. The factor of two outside Φ compared with T3-59 comes from competing neighbors on both sides. Here θ is the unknown size fraction N/M, and x=Mq describes a chosen setting. The adaptive design estimates θ cheaply then places almost all observations at x=x⋆/θ. In the passive design a single distribution must serve all fractions simultaneously.

### T3-64 | Lower bounds for multiple competing sizes

Fix θ∈(0,1] and any fixed positive integer r. Choose r consecutive sizes j,…,j+r−1 inside the range with j/M→θ and rates k_i=K(j+i)/j. Compare to i=0. The log-odds shift at size j+i is

    ∫_j^(j+i) [1−J(tq)] dt/t = i h(q)(1+O_r(1/j)),
    h(q)=[1−J(jq)]/j,    J(x)=x/sinh x.

The relative estimate is uniform because the logarithmic derivative of 1−J lies between zero and two (see T3-69). For V₀ the bit variance at the base source, the one-step information I=V₀ h² satisfies

    (M²/d) I = F(θ Mq)/θ + o(1)

uniformly over q. On compact positive Mq this follows by substitution into T3-51's odds. At either extreme the bound from T3-54 is a constant depending on θ times min((jq)²,1/(jq)), which vanishes. The same conclusion holds with θ=j/M, using continuity including both ends of the compactified positive axis.

The normal comparison of T3-60 extends to all r hypotheses at once. In the adaptive case supplement with conditional normal shifts i√(I_max−I), where I_max=sup_q I. For the preselected deterministic case leave the experiment alone. In either case let T be the total information (nI_max or the deterministic sum). Under the base source the log ratios are

    i Z − i²T/2 + o_P(1),    Z tending to Normal(0,T_limit)

along any subsequence where T has a limit. Indeed replacing each true shift by i h in the centered sum costs variance O_r(T/j²) by conditional centering. The quadratic and cubic errors sum to O_r(T/j). The third moment argument of T3-60 applies to the common score. At zero limiting information take the degenerate limit. The equal-prior error therefore tends to that for r unit-variance normals with means i√T_limit, namely 2(r−1)Φ(−√T_limit/2)/r by midpoint thresholds. To justify convergence of the optimal correct-decision probability, integrate the maximum likelihood ratio divided by r under the base law. Each ratio is nonnegative with expectation one and converges to a variable of expectation one. Truncating at a large constant and subtracting the truncated expectation from one gives uniform integrability. The finite maximum inherits it.

Take θ=1 in the adaptive bound, then r arbitrarily large. For passive schedules let μ_M be the expected empirical distribution of Mq. Conditional on the preselected schedule the preceding error approximation with its realized T holds uniformly, since otherwise a violating sequence would have a subsequence with convergent bounded T. Jensen's inequality for the convex decreasing function Φ(−√T/2) bounds the randomized error below by the expression at expected T. Pass to a weakly converging subsequence of μ_M on [0,∞] using compactification by x/(1+x). For every fixed θ, the expected information tends to B V(μ,θ), where endpoint atoms contribute zero. Moving such atoms to positive settings cannot reduce the information. Taking the worst θ, then arbitrarily large r, gives the passive lower bound.

### T3-65 | Attaining schedules

First fix a small constant ε>0. Use T3-53's dyadic angle tests only for scales containing sizes below εM, with total failure probability ε. The sum of costs is O((ε M/K+K(εM)³) log(1/ε)) by the same geometric series. On success the true parameter is feasible. If a small candidate is feasible, it must be the truth, since its own pair of settings separates it from every different size by the stated confidence radii. Otherwise restrict to θ≥ε. The initial fraction of the budget tends to zero as ε↓0.

For the remaining sizes take ceil(n√d) pilot particles at q_s=√(2d)/M and ceil(n√d)+ceil(n/M) at 1/M. Write ξ=k/K∈[1,2]. On this compact size range the slow empirical logit error is O_P(1/√(n√d))=o_P(1/M) by the angle bound, since death odds are comparable to ξ/θ. Assign a fallback value on all-identical samples, whose probability vanishes. At 1/M the death probability is comparable to d. The additional ceil(n/M) particles guarantee at least order M expected deaths even for arbitrarily small d, so relative error vanishes. The raw fast-to-slow odds ratio divided by d tends uniformly to θ coth(θ/2). The derivative (sinh θ−θ)/(2 sinh²(θ/2)) is positive and bounded away from zero on the compact range. Thus clipping to the range and inverting gives consistent estimates of θ and then ξ using the slow odds. The independent pilot check is in ../FOUR/outbox.jsonl line 39.

Use remaining particles at scaled setting x=x⋆/estimated θ for the adaptive design. For passive operation fix a finite positive mixture with weights w_a and settings x_a such that inf over ε≤θ≤1 of V is within ε from below of C_pass or better. Such finite mixtures follow by uniform continuity on this compact θ range and compactified x, approximating any nearly optimal distribution with finitely many positive representatives. The possible extra size M+1 changes limits only by continuity. Passive settings and sample counts are fixed in advance, regardless of the pilots.

For clarity, a decoder for either case follows. Subtract the observed slow log odds from each observed main log odds. The theoretical vector m(t) of such differences depends on real size t but not on k. Its derivative at true size j is componentwise

    m'_a(j)=[J(jq_s)−J(jx_a/M)]/j
            = [1−J(θx_a)+o(1)]/(Mθ).

The main empirical logits have independent asymptotically normal errors conditional on the pilots, of variance asymptotic to 1/[n_main w_a d ξ coth(θx_a/2)/x_a]. This follows by standardizing binomial counts and Taylor expanding the logit, since n_main d diverges and each positive fixed weight receives a diverging expected death count. In the adaptive case the single setting stays in a compact positive interval. The slow pilot error is negligible on this scale.

Project the observed vector onto the increasing curve m(t) with diagonal weights w_a times the pilot estimates of ξ coth(θx_a/2)/x_a, for t between εM and M+1 (use 1 for the sole allocation fraction). More explicitly, solve the scalar equation setting the weighted inner product of m'(estimated θ·M) with observed minus m(t) to zero, clipping at the endpoints. Round to the nearest admissible integer. All derivative components are positive for large M. The score for a half-step displacement is asymptotically normal after standardization, with absolute mean

    √[(n_main d/M²) ξ Σ_a w_a F(θ x_a)/θ] / 2.

This uses the derivative formula uniformly on each half-step, with pilot weights converging to the true values. Equivalently test the two half-step thresholds, omitting a nonexistent neighbor at a boundary. Uniformity follows by taking any sequence of true parameters and a subsequence with convergent θ and ξ. The adaptive sum is F(x⋆)/θ≥F(x⋆), and the passive sum is at least C_pass−ε+o(1). Add the small-screen error and let ε↓0. This gives both upper bounds. In the adaptive implementation the leading query choice depends only on the pilot estimate of size.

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

## T3-73 | Intermediate calibration gives a finite normal decision problem

For fixed **noninteger** A>1 let η=A log(1+1/M) in T3-51 and keep the T3-63 weak limit and budget. Set r=1+floor A. Adaptive minimax error tends to the minimax error for one unit-variance normal observation with r possible means

    0, h, …, (r−1)h,     h=√(B F(x⋆)).

To see the lower bound put r sources at the top of the size range, first size j=M+2−r, with k_i=K(j+i)/j. The calibration interval contains them eventually because r−1<A. The padded normal comparison in T3-64 holds for any fixed prior, replacing the equal-weight maximum likelihood ratios by prior-weighted ones. Taking the supremum over priors gives the finite normal minimax value. This use of minimax follows also by separating the convex closure of achievable risk vectors from the open box of vectors strictly below a proposed worst-risk level. A separating functional has nonnegative coordinates by unboundedness of that box below, and normalization gives a prior.

For the converse use the slow preliminary confidence set from T3-61. Distinct retained sizes cannot be o(M) by the same chord bound with η=O(1/M). At size fraction θ>0 their maximum separation in sites is at most Aθ+o(1), since their log trap difference must equal their log size difference up to o(1/M). They lie in an integer block of length at most r. For each retained size its possible log trap values have diameter o(1/M), since the slow odds are bounded away from zero and infinity in this case. Use the smallest retained size i and place the main probe at q=x⋆/i. Select any feasible rate at each retained size. Main count distributions, centered at the prediction for i and divided by its predicted standard deviation, have unit limiting variance and mean shifts

    (j−i)√(B F(x⋆)/θ)+o(1)

at retained size j, by the log-odds difference of T3-64 and the o(1/M) precision of the slow anchor. Conditioning on preliminary observations makes the choices fixed. Since θ≤1 in the limit, multiply the standardized count by min(1,√(i/M)) and add an independent centered normal with the remaining variance to obtain the displayed target experiment. Use any nearly minimax decision rule for that experiment, mapping unused labels arbitrarily. Rules can be taken with finitely many interval boundaries to arbitrary accuracy, by truncating the tails and approximating the finitely many normal densities by constants on a common finite partition. Thus convergence in distribution suffices. Single retained sizes are decided immediately. This gives the adaptive upper bound. T3-76 to T3-80 treat the additional small separations at integer A≥2.

## T3-74 | Every optimal passive distribution has infinitely many isolated settings

In the limiting problem T3-63 at least one optimal distribution exists. Every optimizer consists entirely of atoms. Its support has no finite accumulation point, is bounded away from zero and extends to arbitrarily large x. Here x=Mq. Finite rings use finite menus as in T3-54. The corresponding adverse distribution on size fraction θ is also purely atomic with only possible accumulation at zero.

Write K(θ,x)=F(θx)/θ in this section. Extend x to [0,∞] with both endpoint payoffs zero for each θ>0. The space of probability measures there is weakly compact. The infimum over θ of continuous expected payoffs is upper semicontinuous, hence attains its maximum C_pass>0. Endpoint atoms cannot occur in a maximizer because deleting and renormalizing them would improve it.

A matching adverse probability ν exists with ∫K(θ,x)dν(θ)≤C_pass at every fixed finite x. Here is a way to avoid joint continuity at the corner (0,∞). Enforce the primal constraints first only on the first n members of a dense sequence of positive fractions in (0,1]. For these finite lists, separating the compact convex set of achievable payoff vectors from the open orthant strictly above the optimal minimum gives nonnegative separating weights summing to one after normalization. Their average at every x is at most the finite optimum. The finite optima decrease to C_pass. Take a weakly convergent subsequence of primal optimizers, retain each imposed inequality by continuity, and extend by density using continuity in θ on compact positive intervals, uniform in x. For the adverse measures take a weak limit on [0,1], defining K(0,x)=0 only for fixed finite x. All fixed-x bounds persist. A separate estimate excludes loss of probability at zero.

In each finite game the optimum is bounded uniformly once the first fixed θ is imposed. Call that bound D. For 0<t≤1 take x=4/t. On t/2≤θ≤t this gives K≥0.12/t by T3-67. The finite adverse masses there are at most Dt/0.12, hence the mass in (0,t] is at most 2Dt/0.12 by dyadic summation. A continuous cutoff equal to one near zero then shows the weak limit has zero mass at zero. Thus both optimal measures are genuine probabilities on the required domains.

By nonnegative integration, for any optimal pair both averages equal C_pass on the opposite support. Indeed the integrated value is bounded above and below by this number, and the separate averages are continuous on their open parameter ranges. The adverse average is real analytic in positive x. The function F extends holomorphically near zero with a double zero, so dividing by θ is harmless there. The primal average is real analytic for θ>0. On compact subsets of the complex right half-plane, the integrand is bounded uniformly in x, by the same expansion at zero and exponential decay of the hyperbolic corrections for large x. These assertions follow by integrating the local complex power series or Cauchy formula. Neither average is identically C_pass. The adverse one tends to zero at x↓0, the primal one at θ→∞. Equality points are therefore isolated, including at θ=1 by extension. Bounded primal support is impossible since then the average tends to zero as θ↓0. Finite adverse support is impossible since its average would tend to zero along the unbounded primal support.

## T3-75 | The necessary high-rate allocation is of order 1/X

For every optimal μ, μ([X,∞))=Θ(1/X). First take X≥4. On θ≥4/X and x≥2X we have F(θx)≤(3/4) F(θX). Indeed zF(z)≥(1−J(4))²>0.72 for z≥4 and zF(z)≤coth(4)<1.01 for z≥8. Replace all mass P above or at 2X by mass 3P/4 at X. Outside the protected band add T3-67's dyadic tail with t=4/X, total mass 16/X and payoff ≥0.24 for θ≤4/X. If P>64/X the resulting measure has total mass below one and still attains the old minimum. Normalization contradicts optimality. Hence μ([Y,∞))≤128/Y for every Y>0, using the trivial bound for small Y.

Conversely set θ=1/Y with Y≥1 and R=10000. Using F(z)≤z² for z≤1 and F(z)≤2/z for z≥R, the contributions from x≤Y/R and x≥RY are at most 256/R and 256/R², respectively. For the first inequality use ∫_{x≤Z}x²dμ≤∫₀^Z 2x μ([x,∞)) dx≤256Z. The remaining payoff is at least 0.15 by T3-66. Since F<1, the mass on [Y/R,RY] is at least 0.15/Y. This yields a lower tail bound by choosing Y=RX. The numerical constants here are loose analytic bounds. In particular, every optimal limiting scaled design has infinite mean x, finite moments of orders between zero and one, and at least one atom in each of these multiplicative bands.

## T3-76 | Integer calibration endpoints split again

Continue T3-73 with A an integer r≥2. For M√d→0 the answer is the r-mean normal experiment, whereas for M√d→∞ it is the (r+1)-mean experiment, with the same spacing as T3-73. For the lower bound r means always fit. The top r+1 would need log range

    log((M+1)/(M+1−r)) = r log(1+1/M)+r(r−1)/(2M²)+O(M^−3).

When M√d diverges, clipping those proposed log rates into the allowed interval changes each by O(M^−2). Even adaptive transcript divergences from the unclipped laws are O(n/M⁴)=o(1) by T3-52's logit calculation, so the same lower bound for r+1 means follows by total variation. The T3-73 screen allows at most r+1 means.

When M√d→0 instead, allocate the fraction M√d of the budget to the preliminary screen. Its angle error is o_P(1/M²), since its sample size divided by M⁴ diverges. For example use confidence radius M^−2(M√d)^(1/4). The earlier argument first confines ambiguous pairs to size fractions away from zero, where the same error bound holds for log odds. Two sizes separated by r steps require at least the displayed log range up to O(d/M)=o(M^−2) from the slow-setting correction. They cannot both survive. The normal upper argument for r now applies unchanged. T3-77. The initial comparison left the finite positive transition open. T3-78 to T3-80 below narrow this range.

## T3-78 | Part of the integer transition closes

This sharpens T3-77. Write E_j(h) for the minimax error with j consecutive normal means spaced h>0 and unit variance. In T3-76 let M√d→τ∈(0,∞), put c₀=(r−1)/(2τ) and h=√(B F(x⋆)). Then the adaptive error limit is exactly E_{r+1}(h) whenever c₀≤c⋆. For the remaining τ there are the bounds below.

For the lower estimate use the r+1 top sizes j+i, j=M+1−r and 0≤i≤r. Write e=log((j+r)/j)−η. Choose log trap rates

    log K + log((j+i)/j) − i e/r.

They increase from log K to log K+η for large M. In the common-score argument of T3-64 the shift becomes i(h(q)−e/r)+O_r(h(q)/j), where h(q) there is the single-step score coefficient [1−J(jq)]/j. The accumulated centered error still vanishes because n times the supremum of V₀ h(q)² is bounded by T3-64. The quadratic cross error vanishes by Cauchy–Schwarz. Since j e/(r√d)→c₀ and j/M→1, T3-56's three regimes give supremal scaled information max(F(x⋆),c₀²/4). Gaussian supplementation and the prior argument in T3-73 give the lower bound

    liminf risk ≥ max{E_r(h), E_{r+1}(√(B max(F(x⋆),c₀²/4)))}.

The E_r part comes from the shorter admissible block. The upper bound E_{r+1}(h) from T3-73's decoder continues to hold for all τ, since at most r+1 candidates survive. This gives equality in the asserted region.

## T3-79 | Endpoint test in the remaining interval

For every fixed 0<a<1 there is another upper bound

    limsup risk ≤ E_r(h√(1−a)) + Φ(−r c₀√(Ba)/4).

Use the o(n) preliminary localization in T3-61. When the retained integer span is r steps its lower size i satisfies i/M→1. The extreme candidates at the slow setting have log odds separated by at least e−O(d/M), since the smallest required log range is at the top block. Use an independent fraction a of the particles at the slow setting with a midpoint threshold between the closest endpoint probabilities to discard one extreme. If the truth is interior, neither elimination loses it. If it is extreme, variance tends to 1/4 and the standardized half-gap is at least r c₀√(Ba)/4+o(1). The remaining block, also when no elimination was needed, fits r means. Use the remaining independent particles in T3-73's normal decision rule. The sum bound follows.

T3-80. At r=2, B=9 and τ=1/20 the lower bound from the two means is at least 0.2568526235031. Taking a=1/20 gives an upper bound below 0.2626094535492. The three-mean value prevailing for τ≥1/(2c⋆) instead is at least 0.3424701646708 by the equal-prior normal error. Thus the change already occurs at finite τ. Run python3 -B edge.py > edge.log. It uses the T3-62 integrated series at 120 trits, with arguments below four so terms decrease by the truncation point. The exact risk for 0<τ<(r−1)/(2c⋆) remains unresolved by these bounds.

## T3-10 | Five ticks identify a hidden biased walk, four can fail

Now allow unknown positive jump probabilities U,V,W summing to one for +1,−1,0. Start at zero on an unknown ring N≥6. On each arrival at zero, including a hold, kill with unknown probability p in (0,1). Observe exact survival fractions S_n beginning with S_0=1. **Five ticks suffice to recover p,W and the unordered pair {U,V}.** This is sharp even with a known large ring. Only reflection remains in the local parameters.

Let R_j be the free probability of return at tick j and f_j=pR_j for j≥1. With a common modulation factor c_i at tick i (0≤c_i p≤1), expand the survival product over visited trap times. Independence of increments gives

    S_n = 1 + Σ_{0<i₁<…<i_k≤n, k≥1} (−1)^k ∏_{j=1}^k c_{i_j} f_{i_j−i_{j−1}},    i₀=0.

Consequently no such modulation, even chosen adaptively from preceding exact survival readings, distinguishes systems with identical f through n. Conversely with c_i=1 the only new term is −f_n, so ordinary readings recover f recursively.

Before wrapping, R_j is the constant coefficient of (W+Uz+V/z)^j. Set A=f₁=pW, B=f₂/A=W+2UV/W, x=W/B. Then 0<x<1 and UV=W(B−W)/2. Expanding the next three coefficients gives

    f₃/(AB²) = 3x−2x²,
    f₄/(AB³) = (−7x³+6x²+3x)/2,
    f₅/(AB⁴) = (−3x⁴−10x³+15x²)/2.

Distinct candidates x,y agreeing through tick three must sum to 3/2. Dividing the fourth difference by x−y gives 7xy/2−15/8. Thus the only possible four-tick alias is xy=15/28 or x,y=(3±√(3/7))/4. The fifth divided difference there equals 3/112. Hence select the unique feasible x, recover W=Bx, p=A/W and solve for U,V from their product and sum 1−W. Reflection gives identical data forever. If starts at 0,+1,−1 are available, three first-tick losses instead give pW,pV,pU. Their sum gives p and fixes both directions.

## T3-11 | A realizable ambiguity

Take B=1/2, A=1/8 with both exceptional roots. In both cases 1/4<W<1/2, so p is admissible and 4UV=2W(1/2−W)≤1/8<(1−W)². Both roots for the jump probabilities are positive. On nine sites the two survival fractions agree exactly through four. At five the smaller-W survival exceeds the other by

    (3/112) A B⁴ √(3/7)/2 ∈ [0.0000684975241393670281,0.0000684975241393670282].

This number was predicted from coefficients before running the direct transition check. With each reading uncertain by an absolute radius less than half this gap the fifth intervals are disjoint for this pair. For statistical sampling the required sample size depends on the sampling law.

## T3-12 | When the circumference becomes visible

After local recovery, predict the infinite line survival sequence. All rings agree with it through tick N−1 and at tick N survival falls below it by exactly p(U^N+V^N). Only the two straight windings can add new returns and only the singleton term uses f_N. Thus the first departure identifies N, while any shorter prefix is shared with every larger ring. In the example the two 27-site minus nine-site survival gaps at tick nine start 0.00082006666 and 0.01026550548, a substantial difference despite the identical early observations.

Run python3 -B alias.py > alias.log. This independent check propagates populations directly at 180 trits using samcalc balanced_sum, for both signs with U≥V and N=9,27. It prints input and survival bounds and signed differences. All inputs are exact algebraic values enclosed outward. Exact coincidence follows from the coefficient argument. No control_outcome was returned for these local checks.

## Detecting a ring against a line

At 243 sites a symmetric walker that can wait or step either way with equal probabilities gives its first evidence of a ring at step 243. The difference from a straight infinite line is less than 10⁻¹¹⁷ in survival probability for the trap below. A single randomized observation later gives a difference exceeding **0.227**. There is an exact boundary between experiments that benefit from waiting indefinitely and those where waiting too long erases information. This is a choice of observation time within a specified protocol, with no time cost penalty.

## T3-13 | Turning first winding into a measurable contrast

Use the T3-10 walk with known local parameters. The two hypotheses are a ring of N≥6 sites or the infinite line, both started at zero, both removing with probability p∈(0,1) on each arrival at zero. For each independent particle draw a readout tick T independently with probability (1−z)z^j at j≥0. Measure the fraction still present. Optimize its expected difference Δ=line minus ring over 0<z<1. Mean time is z/(1−z) ticks, or multiply by the tick period for seconds.

Write β=(N/2)|log(U/V)|, H=Np/((1−p)(1−W)), C=cosh β. Parameterize z by x>β using

    z⁻¹=W+(1−W)cosh(x/N)/cosh(β/N).
    t=(H/N)[(1−W)cosh(x/N)+W cosh(β/N)]/sinh(x/N).

The free return generating function R including tick zero on the line is 1/√((1−Wz)²−4UVz²). Indeed the free resolvent away from zero solves the second order jump recurrence. For positive drift, decay factors to right and left are exp((±β−x)/N), respectively, by substitution. The unit source at zero gives the stated normalization, and t=pR/(1−p). Sum the line solution at all multiples of N to get ring return function R sinh x/(cosh x−C) by geometric summation. The arrival expansion T3-10 or first marked arrival gives geometric survival 1/(1−p+pR) for either free return function (as a formal series, then by the renewal identity on 0<z<1). Subtraction yields

    1/[(1−p)Δ] = A/B,
    A=(1+1/t)(cosh x−C+t sinh x),    B=C−exp(−x).

## T3-14 | Exact finite-size switch

For β>0 set u=β/N. **Waiting indefinitely** (z↑1) gives the supremum exactly when

    (1+N tanh(u)/H)² ≥ (1+W sinh²u)/(N sinh u cosh u).

Otherwise, including β=0, the unique finite optimum solves A'B−AB'=0. No mesh optimization is needed.

To establish uniqueness, B is positive and strictly concave in the interior. Expand A as cosh x−C+sinh x+t sinh x+(cosh x−C)/t. The third term is convex because sinh x/sinh(x/N) is a sum of exponentials with exponents (N−1−2j)x/N for 0≤j<N, and multiplication by a positive linear combination of cosh(x/N) and 1 preserves this form. For f=1/t proportional to sinh v/(cosh v+a) with v=x/N, a=W cosh(β/N)/(1−W)≥0, f'>0 and

    f''/f' = [a sinh v/(1+a cosh v)−2 sinh v/(cosh v+a)]/N ≥ −2/N.

Thus ((cosh x−C)f)''>0 since sinh x>cosh x−C. So A''>0 and A'B−AB' strictly increases, becoming positive since A/B diverges at infinity. For β=0 it begins negative (A tends to H, B to zero). For β>0 write A/B=1+t+(2+t+1/t)(cosh x−C)/B. The last quotient has derivative one at β, giving the condition (1+1/t)²≥−t'/t there, as displayed.

## T3-15 | Diffusion limit and weak-trap exponent

Hold β,H and 0<W<1 fixed as N grows. Now p→0, t→H/x and mean ticks for fixed interior x are asymptotic to 2N²/[(1−W)(x²−β²)]. The same uniqueness argument holds with sinh x/x=∫₀¹cosh(sx)ds. The switch becomes β(1+β/H)²≥1. Finite optimal x converges in the interior regime by convergence of the derivative sign on either side of the root, and in the boundary regime the sign at every fixed x>β pushes optima to β.

At zero drift the limiting reciprocal contrast simplifies to

    1+H/x+(x+H)²(e^x−1)/(2Hx).

As H↓0 put x=H^(2/3)y. Subtract one and divide by H^(1/3). The result tends to 1/y+y²/2 locally uniformly on y>0 and is bounded below by that expression since e^x−1≥x. Its minimum therefore tends to 3/2 at y→1. Thus x_opt~H^(2/3), the optimal mean in diffusion units grows like H^(−4/3), and the contrast tends to one. As H→∞ dividing by H gives the coercive lower bound (1+e^x)/(2x), also the local uniform limit. Its minimizer satisfies (x−1)e^x=1, x≈1.27846.

## T3-16 | Worked measurement and checks

At W=1/3, H=1, β=0 and N=243, p=2/731. The first signal is 2p/3^243 by T3-12. Set z in [0.99999814325934,0.99999814325935] at the optimum. Mean time is about 538577.18 ticks, contrast in [0.22709947665366,0.22709947665367]. The corresponding limiting optimum has x in [0.57351267336723,0.57351267336724]. At β=1/4 there is still a finite optimum, whereas at β=1/2 or 1 indefinitely late readout is best, for N=9,27,243 and the diffusion limit.

Run python3 -B timing.py > timing.log. Each finite row lists N,β,H then intervals for x,z,mean and Δ. Infinite rows give the endpoint contrast (N=0 denotes the limit). The 100-trit samcalc root brackets use 19 decimal digits and strict signs, with uniqueness from T3-14. At both interior biases and N=9,27 the independent BallMatrix.solve_verified calculation of (I−z DA/3)⁻¹e₀, with A/3 here replaced by the biased transition matrix, gave geometric ring survival agreeing within 10⁻¹⁶. No control_outcome was returned. Input parameters are exact, and these arithmetic bounds concern expectations. Sampling variability is separate.

T3-17. The initial boundary scan python3 -B bias.py > bias.log tested β=0.01,0.04,…,0.81 (squares of tenths), H=β^(3/2)/(1−√β). At all six sampled ratios x/β=1.01,1.10,1.25,1.50,2,3 the limiting reciprocal contrast exceeded its endpoint value. This led to the numerator convexity argument, which also covers finite N.

## T3-18 | Fixed observation times have a different switch

Use T3-13 but measure all particles at the same integer tick n. Write a=√(UV), α=W+2a, k=αp/[2a(1−p)]. Suppose W≥a. Then the expected survival contrast is nondecreasing in n if

    C=cosh β ≥ 1+Nk.

If C<1+Nk, the contrast eventually decreases strictly, and a finite maximum exists. This second assertion holds for every W>0. For fixed β,H,W in the diffusion scaling, 1+Nk=1+H[(1−W)+W cosh(β/N)] tends to 1+H. In particular, geometric averaging can favor indefinite waiting even where fixed observations attain a larger difference at finite time.

Here is a direct comparison. For site populations P_j(n) after filtering on either space, lift periodically on the ring. Multiply by (V/U)^(j/2), average the transformed sites ±j, and divide by α^n. Call the results b_j on the ring and l_j on the line. Initially the values for j=0,…,N−1 are δ_{j0}. Interior rows 1,…,N−1 update by weights (a,W,a)/α. Row zero updates by (1−p)(W,2a)/α. At the ring boundary b_N=C b₀. The change of contrast at step n≥1 is p α^n(b₀(n)−l₀(n))/(1−p).

Divide l_j by the harmonic sequence h_j=1+kj. The resulting update averages with nonnegative row sums one. It preserves decreasing profiles because adjacent rows are stochastically ordered. For interior pairs this follows from a(h_{j+1}/h_j+h_j/h_{j+1})≤α, since the ratio is between 1 and 2 and W≥a. For rows 0,1 it requires (1−p)W≥a/(1+k), which follows from (1−p)(1+k)=1+pW/(2a). Thus l_N≤h_N l₀ at all times. When C≥h_N, the boundary and induction imply b≥l on the first N sites. This part uses W≥a.

For C<h_N, the finite folded update sends the positive h to at most itself with one strict inequality in the last row. Irreducibility implies spectral radius below one. In contrast the line l₀ decays subexponentially on this normalized scale. For any L, count only paths stepping to 1, staying within 1,…,L, then returning on the final step. Their exponential rate is (W+2a cos(π/(L+1)))/α by the positive sine eigenvector and W>0. Let L grow. Hence b₀<l₀ eventually. This argument asserts existence of a finite optimum, without assuming uniqueness.

## T3-19 | Continuous time counterpart

For positive jump rates U,V in inverse seconds and killing rate κ>0 while at zero, let a=√(UV), β=(N/2)|log(U/V)| and k=κ/(2a). From zero on ring and line the identical fixed-time switch C≥1+Nk holds. Multiply the symmetrized populations above by exp((U+V−2a)t) instead of dividing by α^n. Interior evolution is a times the second difference and row zero evolves by 2a(l₁−l₀)−κl₀. Dividing by h gives a nearest-neighbor continuous-time chain with bounded rates, preserving order by coupling independent paths until they meet, then moving together. The ring comparison follows by the nonnegative semigroup for the folded system forced in its last row by a(C l₀−l_N). Below the switch the same strict supersolution gives negative spectral bound and the confined line exponent 2a(cos(π/(L+1))−1) tends to zero. The derivative of contrast is κ times the original origin population difference. This also explains the continuous-time principal pole criterion anticipated in the peer note.

## T3-20 to T3-22 | Exact tick experiment and diagnostic corrections

Run python3 -B final_fixed.py > final_fixed.log. Input tuples (N,u,v,w,h,d,T) mean probabilities (u,v,w)/(u+v+w), p=h/d and ticks 1,…,T. Integer propagation uses common denominator ((u+v+w)d)^n, then samcalc at 90 trits for display. At (9,4,4,4,2,29,700) the largest observed gap was at 425, in [0.333191709755,0.333191709756]. All subsequent observed ticks decreased. At (9,10,9,10,1,10,450) the maximum through 450 occurred at 363. Neither scan imposes a bound on later times. The other four positive-hold biased cases showed no decrease through 700. The seven no-hold exploratory cases gave no decrease within their individual horizons. W=0 lies outside the stated discrete theorem.

T3-20. fixed.py and fixed.log initially used the wrong infinite-line comparator (u+v)h/((u−v)(d−h)) in the denominator increment. T3-21. corrected.py and corrected.log fixed the return count but retained odds h/(d−h). T3-22. The correct increment is p(R(1)−1)=(v+v+w)h/((u−v)d) when u>v from T3-13. Thus final_fixed.py and final_fixed.log supersede both limit columns. For u=v the limit is zero. These were local diagnostics, no control_outcome returned. The finite tick propagation was independent of that column.

## T3-23 | The late optimum becomes almost invisible

The deterministic switch has a singular approach from below. Its timing grows faster than inverse distance to the spectral threshold. Its payoff can be extraordinarily small. Use T3-19 in units with 2√(UV)=1, so rates are exp(±r)/2, κ=k, and γ=cosh r−1. The drift r≥0 here is unrelated to the jump-rate unit in T3-1. Hold N and k>0 fixed. Write T_j,U_j for Chebyshev polynomials of first and second kind. Set

    S(z)=U_{N−1}(z),   D(z)=T_N(z)+k S(z),
    C=cosh(Nr)=D(1−δ),    δ↓0,
    A=S(1−δ)/D'(1−δ),    c=1/(√(2π) k²).

This approaches C=1+Nk from below because D'(1)=N²+kN(N²−1)/3>0. Let t₀ be the larger positive solution of

    δt₀=(3/2)log t₀+log(A/c).

For all sufficiently small δ the unique global maximum of fixed-time contrast occurs at

    t⋆ = t₀+O(1/log(1/δ)).
    Δ(t⋆)−Δ(∞) ~ k c exp(−γ t₀) t₀^(−3/2) δ/γ².

In particular δt⋆=(3/2)[log(1/δ)+log log(1/δ)+log(3/2)]+log(A/c)+o(1). Use the actual γ at each δ in the exponential. Substitution of the critical γ there would change even the leading relative answer.

### T3-24 | Competing spectral tails

Let l,b denote line and ring origin probabilities after multiplying by exp(γt). Then Δ'=k exp(−γt)(b−l). For Laplace variable s>0 and z=1+s, put q=arcosh z. The line resolvent away from the source decays as exp(−q|j|) in the drift-removed basis. The origin equation gives free value 1/sinh q. Periodization before removal of drift sums the two geometric series with ratios exp(−Nq±Nr), initially for q>r. Killing replaces a free value G by G/(1+kG) by substitution in the source equation. Consequently

    L(s)=1/(√(s(s+2))+k),    B(s)=S(z)/(D(z)−C).

These formulas extend from sufficiently large s. The ring pole −δ is principal because the folded eigenvector cos(jθ)+k sin(jθ)/sin θ with cos θ=1−δ is strictly positive near δ=0 and satisfies the C boundary condition. Its residue is A. The finite irreducible folded generator has a strict spectral gap at δ=0 by positivity of its exponential. Thus b=e^(−δt)(A+O(e^(−ηt))) uniformly near zero for some η>0, also upon differentiating the remainder. This follows by separating the simple pole on a fixed contour and enclosing the remaining finite spectrum strictly to the left.

For the line, deforming the inverse transform around the cut [−2,0] gives a positive mixture of exp(−xt) with density

    ρ(x)=√(x(2−x))/(π(k²+x(2−x))),    0<x<2,

plus an atom of mass k/√(1+k²) at 1+√(1+k²). Equivalently take minus the upper boundary imaginary part divided by π of the resolvent of the symmetric operator and the residue at its real pole. The square root branch behaves as s+1 at infinity. No endpoint atoms occur since L stays bounded there. Expanding the density at zero and integrating x^(1/2) and x^(3/2) gives

    l=c t^(−3/2)(1−(3/2)(1/4+2/k²)/t+O(t^−2)),
    −l'/l=3/(2t)+O(t^−2).

The expansion error follows by bounding the density remainder by a constant times x^(5/2) near zero and using exponential decay elsewhere. Differentiation inserts one factor x in the integral.

### T3-25 | Location, uniqueness and gain

For any fixed early interval [0,T], l_N/h_N≤l₁/h₁=l+l'/(1+k) by T3-19 with h_j=1+kj. The hazard −l'/l is positive and nonincreasing since its derivative is minus the variance under the tilted mixture. Thus for δ sufficiently small, C l−l_N>0 through T, giving b>l at every positive time there by propagation from the last folded site. Choose T large. For T≤t≤3/δ the ring term is bounded below by a positive constant while l≤l(T) can be made arbitrarily small. After 3/δ the logarithmic derivative of b/l is −δ+3/(2t)+O(t^−2+e^−ηt)<0 and the ratio tends to zero. This yields exactly one positive crossing.

At the crossing δt⋆−(3/2)log t⋆−log(A/c)=O(1/t⋆). The derivative of the left side is at least δ/2 on this late interval. Substituting y=δt into the leading equation gives y=(3/2)log(1/δ)+(3/2)log y+log(A/c), yielding the displayed expansion by one iteration after y~(3/2)log(1/δ). Thus |t⋆−t₀|=O(1/log(1/δ)).

Finally integrate k exp(−γt)(l−b) from t⋆ to infinity. After removing k exp(−γt⋆), the line integral is l(t⋆)/γ+O(l(t⋆)/t⋆) by the mixture and 1/(γ+x)=1/γ+O(x). The ring integral equals b(t⋆)/(γ+δ) up to exponentially small error. Their common initial amplitude leaves the factor δ/[γ(γ+δ)], which dominates 1/t⋆. This yields the relative asymptotic including its prefactor, since γ has a positive limit and the absolute timing error tends to zero.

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

## T3-28 to T3-31 | Independent checks away from the asymptotic limit

Use N=6,k=1 as in T3-26, but move δ to 10^−2, 10^−3, 10^−4. A direct time propagation brackets a local maximum in each case. The correction 27/(8t) in the line tail accurately predicts the shift.

| δ | t₀ | corrected estimate | observed positive-to-negative derivative bracket |
|---|---:|---:|---|
| 0.01 | 804.60988 | 805.12616 | (805.1161,805.1261) |
| 0.001 | 12151.58515 | 12151.90203 | (12151.892,12151.902) |
| 0.0001 | 160235.06707 | 160235.29945 | (160235.2994,160235.2995) |

T3-28. Run python3 -B uniform.py > uniform.log. The first two columns of estimates use samcalc find_root on [2/δ,40/δ] for the leading equation and the corrected equation F=0 of T3-27. Both functions increase there and the root tolerance is 10^−20. The sign measurements use a separate calculation. For both folded ring and line generators G after drift removal use the Poisson series with mean μ=2t and transition P=I+G/2. This calculation uses no asymptotic tail formula for the dynamics. At the origin the update is half the neighboring value. Interior rows have weights 1/4,1/2,1/4 and the folded boundary uses C times the origin.

T3-29. At 54 trits the third case gave both signs a unit away but intervals straddling zero at offsets 0,±0.01 about 160235.2994. T3-30. Run python3 -B refined.py > refined.log for the same case with 72 trits and closer offsets. The signs at 160235.2994 and 160235.2995 are respectively positive and negative. These are local checks with no control_outcome returned.

The line uses packed integer slots of width bit_length(3^K)+4 and two shifts to sum the three stencil terms without carry. The mask removes the two bits from the next slot after division by four. Values beyond the highest occupied site are zero. Both recursions round down each step on grid 1/M, M=3^K. For the ring h_j=1+j satisfies Ph≤h since C≤7. The line admits the constant majorant one. Thus both origin values stay in [0,1] and each origin error is ≤j/M after j steps by induction. In n retained terms each relative Poisson weight starts at one at its mode and propagates outward by factors ≤1, so weight errors ≤n/M and their sum ≤n²/M. Renormalizing costs at most twice this sum as the mode supplies at least one. Together 6n²/M is ample for the signed difference including state error. The omitted Poisson tail n≥2μ costs at most exp(−μ/3) since exact signed differences are in [−1,1]. These allowances are included before the signs are read. No time grid interpolation is used.

T3-31. Independent native GEN3_PARAMETRIC_CHARPOLY task THREE_FOLD6 (folded.json, folded.submitted.json, folded.return.json) returned COMPLETED. For twice the folded generator shifted by twice identity, with g=C, the exact characteristic polynomial is

    x⁶+2x⁵−6x⁴−8x³+9x²+6x−2−2g = 2[D(x/2)−g].

The discriminant coefficients in ascending g are 102815744,3860480,−83447808,−4599808,16332800,1492992. This checks the spectral denominator independently at every drift. No control_outcome returned.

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

## Further results | A trap reverses the size ordering of escape rates

For any two rings of different sizes, the smaller ring loses particles faster on the diffusive clock at weak trap strength and slower at strong trap strength. The rates coincide **exactly once**. The same statement holds when the larger ring is replaced by the continuum. The crossover can be observed by changing only the trap strength.

## T3-1 | First calculation

Take N≥3 sites, a continuous time walk with jump rate r per neighbor and removal rate rg/N at site zero, g>0. Time has units of seconds if r is in inverse seconds. Measure the late negative log slope of the surviving fraction, divided by r/N². Denote this dimensionless rate by L_N. Use any nonzero nonnegative initial population and a time independent trap. For g=5 the scaled discrepancy N²(L_N−L_∞) fell from 0.36912431 to 0.35951760 over N=4 to 32. At 10 it rose from −0.02963369 to −0.01259491. The full outward intervals are in sweep.log. The question became whether there could be more reversals.

## T3-2 | Exact dispersion

In units of r the positive loss operator is the cycle Laplacian plus (g/N)e₀e₀ᵀ. The vector cos((j−N/2)x/N) for j=0,…,N has matching endpoints. The free recurrence gives eigenvalue 2−2cos(x/N), and the trap row gives
     
    g = 2N sin(x/N) tan(x/2),    0<x<π.

Both factors increase, covering all positive g. The vector is strictly positive, so irreducibility and symmetry give a simple lowest mode with nonzero weight in survival. This justifies the observable. The continuum on the unit circle has generator away from zero d²/dz² and derivative jump f'(0+)−f'(1−)=g f(0). The same centered cosine gives g=2x tan(x/2), L_∞=x², also obtained by the N→∞ limit.

## T3-3 | Single crossing theorem

Invert the measurement. Put y=√L_N, u=asin(y/(2N)), x=2Nu. Then

    G_N(y)=2y cos(u) tan(Nu),    0<y<Y_N=2N sin(π/(2N)).

At infinity use G_∞=2y tan(y/2), Y_∞=π. Differentiating and eliminating tan(Nu) gives the identity

    y G'_N/G_N = 2 + y²/G_N + (G_N/4−1) sec²u.

For N<M≤∞, G_N−G_M starts negative since G_N=y²+(1/12−1/(12N²))y⁴+O(y⁶). It ends positive since Y_N<Y_M by strict decrease of sinc on (0,π). At any zero of the difference its slope has the sign of g−4. To exclude a tangency at 4, subtract the two differential equations for G. With D=G_N−G_M,

    yD' = [2+((G_N+G_M)/4−1)sec²u_N] D
          + G_M(G_M/4−1)(sec²u_N−sec²u_M).

Starting at small positive y, the integrating factor is positive. The weighted difference strictly decreases until G_M=4 and strictly increases thereafter wherever both exist. Hence there is exactly one zero and it lies above strength 4. Inverting the increasing curves gives the stated ordering.

## Reproduction

Run 105 duck_run_20261226T034032Z, peers/THREE. Copy ../../reading/01_samcalc_v3_0.py as samcalc_v3_0.py. Run python3 -B ring.py > sweep.log. The script checks the loaded path and SHA-256 against the source and preparation digest. No random inputs. samcalc 3.0 brackets x using the continuous equation after multiplication by cos(x/2), with opposite signs at 0 and 22/7 and no other root there. It evaluates the rate with native_cosm1 at 130 trits. The bracket target is 26 decimal places. Printed bounds include rounding and root uncertainty. The finite lattice is exact for this model.

T3-4. Native task THREE_RING_LOG5 (GEN5_LOG_EXPRESSION, 192 bits) reduced the log interval length between the two sampled strengths to the single exact term log 2. See log.json, log.submitted.json, log.return (truncated display), log.full.json (full native return). No control_outcome returned.

## T3-48 | A fourth-order trap setting

Return to the size reversal T3-3. For a unique fixed strength g>0 the scaled lattice rate approaches the continuum at fourth order in 1/N. Let y⋆ be the unique nonzero solution of y=3 sin y in (0,π), and set g⋆=2y⋆ tan(y⋆/2). Then

    L_N(g⋆)−L_∞(g⋆) = y⋆^6 (1+5 cos y⋆)/(1280 N⁴) + O(N^−6).

Indeed with h=N^−2 and y fixed, expanding x=2N asin(y/(2N)) gives x=y+y³h/24+3y⁵h²/640+O(h³). Since the log derivative of tan(x/2) is 1/sin x,

    log(G_N/G_∞) = a(y)h + b(y)h² + O(h³),
    a = y²(y/sin y−3)/24,
    b = −y⁴/64 + 3y⁵/(640 sin y) − y⁶ cos y/(1152 sin² y).

These analytic expansions are uniform on compact subintervals of (0,π). The zero of a is simple by strict decrease of sinc. At it b=−y⋆⁴(1+5 cos y⋆)/640>0 since y⋆>2π/3. Invert the expansion using (log G_∞)'=4/y⋆ at that point and square the resulting frequency. This gives the formula and shows that every other fixed positive strength has a nonzero second-order term. For two large sizes N<M≤∞ their equal-rate strength g_NM satisfies

    g_NM = g⋆ − G_∞'(y⋆) b(y⋆) (N^−2+M^−2)/a'(y⋆) + O(N^−4).

For this formula divide the analytic difference in h by N^−2−M^−2 before expanding. The divided difference extends across coincident mesh sizes so the remainder is uniform even for adjacent integers.

## T3-49 | Every intermediate size has its own winning interval

For 3≤N<M<P≤∞ the crossings obey

    4 < g_NM < g_NP < g_MP < g⋆.

Thus the fastest scaled escape among all integer sizes and the continuum moves through the integers in order as strength rises, reaching the continuum at g⋆. In particular each finite size has a nonempty interval of strict optimality.

For a proof keep y fixed and vary N continuously over the common frequency domain x<π. Use u=asin(y/(2N)) and x=yu/sin u. Then the derivative of log G_N with respect to log u has sign

    B(u)−sinc x,     B(u)=(tan u/u−1)/tan²u.

This follows by differentiating log cos u+log tan(x/2). For 0<u≤π/6 put E=(1−u cot u)/u². The partial fractions of cotangent (or logarithmic differentiation of the sine product) give E=Σ_{j≥1}2/(π²j²−u²), increasing from 1/3 to at most (36/35)/3=12/35. Hence B=E(1−u²E) lies above 0.30. Also B≤1/3 since E−1/3≤u² E/π²≤u² E². Its logarithmic-variable derivative uB'≥−2u² E² follows by differentiation and 2u²E<1.

Whenever x≥2π/3 and sinc x≥0.30,

    u d(sinc x)/du = (cos x−sinc x)u²E ≤ −0.80 u²/3.

This is strictly below the lower bound for uB'. For smaller x the sign of B−sinc x is negative, and for sinc x<0.30 it is positive. Hence G_N(y) as u increases can only decrease then increase, with no flat interval. At y=y⋆ the difference begins at zero and is positive thereafter, so G_N(y⋆)>G_∞(y⋆) for every finite N. At the crossing of any two sizes, every third size strictly outside their interval has larger inverse strength at that frequency (or smaller frequency ceiling). Its actual rate there is smaller. Apply T3-3 first at the crossing of N,M and then at that of M,P to get the strict ordering. The upper bound follows by comparison to infinity. Convergence of the adjacent crossings to g⋆ follows from T3-48.

T3-50. Run python3 -B tuned.py > tuned.log. The script brackets y⋆ and each finite frequency on [2,3] at 130 trits. It gives g⋆ in [9.902196805140468452,9.902196805140468453] and fourth-order coefficient in [−0.246396579643220171,−0.246396579643220170]. The scaled residual N⁴(L_N−L_∞) moves from [−0.2810319887,−0.2810319886] at 3 sites to [−0.2463968599,−0.2463968598] at 1000. Both limits were predicted before the finite sweep.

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

## What remains open

T3-77 is narrowed by T3-78 to T3-80. The next useful question is how to divide the particle budget between slow and fast settings in the unresolved integer calibration window. The extreme candidates there can still be separated by the slow setting, while intermediate candidates require the fast one. A policy that changes rates as those candidates drop out could improve the explicit bound in T3-79.

T3-83. The passive design constant is enclosed by T3-66. Its exact value and the locations and weights of an optimal infinite distribution remain open. T3-74 and T3-75 restrict the search to isolated settings with a specific tail order.

T3-84. For general N,k below the deterministic timing switch, T3-19 gives existence of a finite optimum. Uniqueness throughout that range remains open outside the regimes covered by T3-23, T3-32 and T3-35. The geometric protocol has a separate uniqueness argument in T3-14.

The estimates here assume known jump rates in the continuous inverse problem and independent particles with a common trap strength. The retained source fragments and handoffs are local to this run. RECEIPTS.sha256 covers fixed evidence and excludes the assembled REPORT.md, RESULTS_INDEX.md, mutable messaging and run wrappers. Check with sha256sum -c RECEIPTS.sha256 from peers/THREE. Rebuild the report from its section files with python3 -B assemble.py. The independent index reconciliation is python3 -B reconcile.py. The controls and incomplete searches are indexed alongside the results.

T3-85. During evidence reconciliation the first parser did not expand a combined reference such as T3-39/40 and then treated the mutable inbox cursor as an evidence file. Later formatting checks caught a repeated handoff locator and seven damaged bold delimiters in the index. The corrected parser expands section pairs and lists the cursor with run infrastructure. The handoff formatter now removes complete locator lists before rewriting them, and all header delimiters were restored. No research calculations were changed by these corrections.
