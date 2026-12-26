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
