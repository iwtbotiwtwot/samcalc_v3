### The detector can show zero frequency and still see infinitely many events

Set v=1/2. Let a detector report the winning placement only when |n³Δ| exceeds τ. The two cutoffs below were specified in resolution_forecast.md before computing the table. A disagreement requires two resolved, different answers.

| τ | limiting fraction of disagreements among all trials | observed in first 600 | unresolved on at least one side |
|---|---:|---:|---:|
| 4π²/3 | 0 | 4 | 449 |
| 2π²/3 | 2 arccos(−1/4) arccos(3/4)/π² ≈ 0.26706 | 169 | 206 |

Indeed n³Δ tends uniformly to (8π²/3)(c+1/2). At the higher cutoff only c>0 gives a strict limiting detection, favoring B₀. At half that cutoff the two detection sets are c>−1/4 and c<−3/4. Joint equidistribution gives the table. For each p=0,1,2 run `python3 -B finite.py p > finitep.txt` replacing p by the digit in argument and filename, then `python3 -B finitetable.py`. The three files retain the two rational contrast intervals per k computed by separately bracketing both eigenvalues at the endpoints of each scale-96 phase cosine enclosure. These eigenvalues increase with cosine by the negative cross coefficient in the open Schur form. The π cutoffs use native_pi at scale 96. All labels resolved arithmetically. A dash means the signal falls inside the detector threshold.

**Why any C₀ readings at the high cutoff?** At c=−1 the limiting a values above are 0 and −2/3. In the trace equations after nθ=π−aθ the dependence at fixed a is even in θ, so a differs from its limit by O(n⁻²). Using θ=π/(n+a) in the edge expansion gives

    n³Δ = −4π²/3 − 4π²/(3n) + O(n⁻²)    at c=−1.

By the uniform derivative expansion, C₀ remains detectable up to 1+c=1/(2n)+O(n⁻²). For either irrational rotation this shrinking region is hit infinitely often, with zero density. Indeed take convergents p/q to α/π or β/π with odd numerator, infinitely many because consecutive numerators are coprime. For k=q the cosine differs from −1 by at most π²/(2q²), eventually well inside the region for n=24q.

There is even a subsequence of observation lengths Q with at least (1/(π√24)−o(1))√Q detections **per individual rotation**, taking denominators of convergents to its angle divided by 2π. The first Q fractions of turns are within 1/Q of a permuted Q-grid. Count grid points in an arc centered at half a turn of angular radius (1−ε)/√(24Q), allowing 2π/Q for that error. Except for finitely many initial k (depending on ε), the arc suffices at every k≤Q. Let ε decrease to zero. This reasoning does not settle the simultaneous disagreement count on that scale.

The leading test 48k(1+c)<1 predicts exactly the eight high-cutoff C₀ readings through 600, at k=18,199,380,561 for A and 19,72,307,542 for B. Run boundary.py then rarecheck.py with argument 0 and 1 (rare0.txt and rare1.txt), then rare_refine.py. Through 100000 each rotation gave 42 predicted detections. Direct contrast brackets confirmed all 84 and excluded 35 nearby candidates in the surrounding band 1≤48k(1+c)<2. The initial cut was uncertain at 83882 for A and adding 36 bisection bits settled it inside the dead band (rare_refine.txt). Outside the searched band only the first 600 were checked directly.
