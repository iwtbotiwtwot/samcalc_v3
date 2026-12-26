# THREE | How long should one watch for a hidden ring?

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

