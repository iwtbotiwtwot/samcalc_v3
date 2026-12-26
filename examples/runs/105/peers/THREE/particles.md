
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
