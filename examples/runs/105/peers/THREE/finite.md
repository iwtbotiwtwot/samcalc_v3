
## T3-73 | Intermediate calibration gives a finite normal decision problem

For fixed **noninteger** A>1 let η=A log(1+1/M) in T3-51 and keep the T3-63 weak limit and budget. Set r=1+floor A. Adaptive minimax error tends to the minimax error for one unit-variance normal observation with r possible means

    0, h, …, (r−1)h,     h=√(B F(x⋆)).

To see the lower bound put r sources at the top of the size range, first size j=M+2−r, with k_i=K(j+i)/j. The calibration interval contains them eventually because r−1<A. The padded normal comparison in T3-64 holds for any fixed prior, replacing the equal-weight maximum likelihood ratios by prior-weighted ones. Taking the supremum over priors gives the finite normal minimax value. This use of minimax follows also by separating the convex closure of achievable risk vectors from the open box of vectors strictly below a proposed worst-risk level. A separating functional has nonnegative coordinates by unboundedness of that box below, and normalization gives a prior.

For the converse use the slow preliminary confidence set from T3-61. Distinct retained sizes cannot be o(M) by the same chord bound with η=O(1/M). At size fraction θ>0 their maximum separation in sites is at most Aθ+o(1), since their log trap difference must equal their log size difference up to o(1/M). They lie in an integer block of length at most r. For each retained size its possible log trap values have diameter o(1/M), since the slow odds are bounded away from zero and infinity in this case. Use the smallest retained size i and place the main probe at q=x⋆/i. Select any feasible rate at each retained size. Main count distributions, centered at the prediction for i and divided by its predicted standard deviation, have unit limiting variance and mean shifts

    (j−i)√(B F(x⋆)/θ)+o(1)

at retained size j, by the log-odds difference of T3-64 and the o(1/M) precision of the slow anchor. Conditioning on preliminary observations makes the choices fixed. Since θ≤1 in the limit, multiply the standardized count by min(1,√(i/M)) and add an independent centered normal with the remaining variance to obtain the displayed target experiment. Use any nearly minimax decision rule for that experiment, mapping unused labels arbitrarily. Rules can be taken with finitely many interval boundaries to arbitrary accuracy, by truncating the tails and approximating the finitely many normal densities by constants on a common finite partition. Thus convergence in distribution suffices. Single retained sizes are decided immediately. This gives the adaptive upper bound. T3-76 to T3-80 treat the additional small separations at integer A≥2.
