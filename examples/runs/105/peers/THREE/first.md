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
