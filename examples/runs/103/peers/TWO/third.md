### Which competitors can intervene?

Here is a partial global result for n≥5. **At v≥2/3, whenever B is at least as good as C, it is globally optimal. At their crossing they alone minimize up to rotation.**

First take a single extra with two holes at distances a and b to its left and right and remaining arc length h=n−a−b. Write x=λ_B−v=2cos θ, 0<θ≤π/n, and Sⱼ=sin(jθ)/sin θ. The range follows by deleting B's empty site for the lower bound and the constant-potential comparison for the upper bound. Expanding the three altered transfer factors at their actual spacings, the determinant difference from B divided by v² is

    S_{a+b} S_h − S_a S_{b+h} − S_b S_{a+h} − v S_a S_b S_h
      = S_a S_b S_h [−2 sin θ cot(hθ) − v].

The bracket increases strictly with h, largest uniquely for a=b=1. Its sign there is nonpositive whenever B wins or ties, by the comparison already derived. Thus every other one-extra placement has strictly negative determinant at the cut.

For at least two extra units use the unit-modulus free traveling wave at phase φ with principal angle in [0,π]. Its cost at the same cut is v−nδ, where δ=2cos(φ/n)−x>0 (strict since a free top traveling wave is not an eigenvector after making the hole, and equality of edges would require a free top vector vanishing there, possible only at π). At π use δ=0. Add corrections in phase at each extra as before. Each extra site of multiplicity m saves at least (mv+δ)²/(x−mv) if the denominator is positive, and otherwise a principal block already fails. Adjacent corrections help since cos(φ/n)>0. For v≥2/3, two extras therefore save strictly more than v since x<2 and 2v²/(2−v)≥v when v<2. For v≥2 even a single extra fails the diagonal test. At v=1/2 the same reasoning excludes three or more extras at the crossing, leaving only the two-extra case to settle.

### A third decision and a sequence of localized-mode thresholds

At v=1/2 a different regime appears **past** the first crossing. Let Dⱼ be (0,2) repeated j times followed by 0, the other sites carrying ones. Thus D₀=B, D₁=C. Even D₂ can strictly beat both. For the quaternion experiment with the choice enlarged to these three, the limiting winners in order of decreasing c are D₀, D₁, D₂ with boundaries **−1/2 and −7/8**. Put p=arccos(7/8)/π. The two matched layouts now disagree with density

    1 − (2/3)² − (1/3−p)² − p².

This is a three-way choice. It leaves open how often a still different placement wins globally.

To derive this, use the ordinary path Laplacian on the altered segment of length m=2j+1, plus v diag(+1,−1,…,+1). This is the contribution to the form at x=2 after assigning every exterior bond its own squared difference. Write Mⱼ for the product of the m transfer factors with first rows (2±v,−1) and second rows (1,0). The determinant of the segment form is

    Rⱼ=(1,−1)Mⱼ(1,1)ᵀ = v cos((j+1/2)t)/cos(t/2),    v=2 sin(t/2).

The first equality follows by the continuant recurrence with equal values at each end and its exterior neighbor. For the second, each added pair has determinant one and trace 2−v², with initial R₀=v and R₁=v−v³. For j≥1 the first positive zero occurs at vⱼ=2 sin(π/(4j+2)). The segment form starts positive definite for small positive v since the constant kernel lifts with positive derivative 1/m. At the zero its null vector has strictly negative signed potential energy since the gradient energy is positive. It therefore gives a negative direction for all larger v. Extending each endpoint by a long linear taper makes the extra energy arbitrarily small, so on sufficiently long rings the top x exceeds 2 by a fixed positive amount independently of twist. Outside the segment the recurrence then has real reciprocal roots off the unit circle, giving exponential decay from its ends. Below the threshold x≤2 by the squared differences. At v=1/2 this separates j=1,2 from all j≥3 with fixed j.

For each subcritical fixed j the open exterior forces θ≤π/(n−m+1). Using T for the unaltered transfer matrix and Mⱼ(x) for the altered product at x gives

    2c = tr([cos((n−m)θ) I + S_{n−m}(T−cos θ I)] Mⱼ(x)).

The coefficient of S tends to Rⱼ>0, forcing nθ→π with π−nθ=O(1/n). Thus in θ=π/(n+a) the limiting a is (2c+tr Mⱼ)/Rⱼ−m. At v=1/2 for j=0,1,2 these are respectively 4+4c, (14+16c)/3 and (56+64c)/5. Taking the lower envelope proves the two boundaries. Joint equidistribution gives the disagreement formula.

Run OPENBLAS_NUM_THREADS=1 python3 -B alternating.py for the discovery screen and determinant checks (alternating.txt). Some open prefixes were inconclusive. The independent generalization of the compressed Schur solver in three.py brackets each full edge with rational endpoints. third_forecast.md records the prediction. Run python3 -B three.py > three.txt. At c=−9/10 the winner changes from D₁ at n=24 to D₂ at 1000 and 100000. At −17/20 it remains D₁ and at −99/100 it remains D₂ for all three sizes.
