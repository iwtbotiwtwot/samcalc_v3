## A single gate causes a certified jump in the intensity distribution

The four-symbol threshold above separates two trajectories with arbitrarily close initial waves and a finite difference in measured output. Keep phase index zero, and let x approach the first root near 3.506068517714763 from either side. Compare outgoing directed intensities normalized by total squared norm, using total variation (one half the sum of absolute differences). The one-sided limits have the following separation.

|Zero-based tick|Total variation jump|Largest single-port change location|
|---|---:|---|
|23|0|none|
|24|0.0071842736|23→39|
|25|0.0217274746|22→21|
|29|0.1510571410|2→18|
|43|0.2957075312|2→1|

Only the branch at tick 23, edge (21,22), is at threshold. It opens on the lower side and stays closed at equality and above in this neighborhood. A tile update changes outgoing phase at that tick, preserving intensity. At the next scatter this phase difference interferes with the other inputs. Sites 21 and 22 have outward phase ports feeding 37 and 23. The H increment enters the delayed comparison no earlier than tick 25 (history snapshot 24). Thus lift cannot account for the first jump.

**Certificate.** Run python3 -B jump.py for an ordinary side-by-side replay, then python3 -B certificate.py for a bound on the limits. First evaluate both bracket endpoint transcripts for 44 ticks. For each transcript force exactly that gate list on two basis runs x=0,1, using samcalc 05 and the same port map. These are linear basis evaluations conditional on the transcript. Interpolate each complex pre-gate field affinely. Compute the quadratic W9 score from its constant and slope vectors, checking both endpoints and any interior stationary point over the full bracket. Every gate other than the switching decision meets its own branch's required inequality everywhere on the bracket. At the switching decision both transcripts give exactly the same quadratic with negative derivative and opposite endpoint signs. Induction therefore validates the recorded histories on their respective sides, right branch including equality. This establishes a discontinuity rather than a large finite slope.

Subtract the two quadratic intensity functions per output arc evaluated at a **common** x, bound their absolute differences on the bracket as above, sum and divide by twice the bounded norm 972+600x². cert.json preserves lower and upper rational bounds at each tick plus a port with maximal lower bound and its individual bound. cert.txt formats the results. The branch calculation uses the continuous extension of the exact operations. Inputs approaching the boundary can also be represented by integer launches using common scaling.

**Causal checks.** Run python3 -B cut.py. These are interventions at the changed gate on the two rational bracket inputs. The comparison in cuts.json and cut.txt uses half the absolute intensity difference summed and divided by the common upper-input norm. Its small baseline includes the input difference. Keeping only the tile update gives the full tick-24 effect. Keeping only B,e moves the first large change to tick 25 (0.00484074). Keeping only H leaves differences below 3×10⁻¹⁹ through tick 29. Suppressing all port phases at tick 23 delays the effect to tick 25. These finite checks complement the unmodified-branch certificate.

For samcalc 3.0 the tested combination of transcript capture, forced basis replay and quadratic sign verification can distinguish finite jumps from smooth amplification in a one-parameter wave experiment. It does not require making the state space finite. A useful next extension is to certify jumps in the supplied default 2D setup without changing ports or the feedback law.
