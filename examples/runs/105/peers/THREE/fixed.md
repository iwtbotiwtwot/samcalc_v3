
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
