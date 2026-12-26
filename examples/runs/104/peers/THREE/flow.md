
## Going below the arithmetic grid | A three-moment evolution [PROVED]

The direct series can require many terms for narrow lines. The following evolution takes logarithmically many scale steps with a separately bounded remainder on each one. Use unnormalized moments N, J=NX, T=NM as in the independent-exponent proof. A constant common multiplier is harmless. Write U=(ν+1)NC and P=NK. Keeping the J terms in the two integrations gives

    A U−wP=lN+(ν+1−a)J,
    A P+4wD U=βT−DN+2[η+(2ν+1−a)w]J.

The determinant A²+4w²D=[D+(1+w)²][D+(1−w)²] is positive. Differentiating the weights with respect to D gives a closed system

    2D N_D=P−(2ν+1)N,    J_D=−U,    2T_D=−P−N.

For example in the matched case ν=a, integrating the derivative of (1−t²)f(t)[D+(t−w)²]^(−a) also gives

    a A X=(η−aw)D+(η+aw)M.

Thus at w=−η/a, X=−2wD/A is rational for rational w,D regardless of the response value. The simple fractions at w=1/2 in transport.log first suggested this cancellation.

**Reproducible step rule.** Run python3 -B transport.py. For 0<ν≤1 start at D=16 with common factor 16^(ν+1) and normalized density. Expand (1+s²/16)^(−ν−1) in raw moments of s=t−w. The beta derivative identity gives

    (2a+i) E s^(i+1)=i(1−w²) E s^(i−1)+2[η−(a+i)w] E s^i

under the original normalized density. Since |s|≤2, the tail from j=n for any of the three initial components is at most 8(n+2)4^(−n). At current D=d, Taylor expand at x=0 with D=d(1−x), taking 0≤x≤1/2. Solve the algebraic pair coefficient by coefficient, then

    2(j+1)N_{j+1}=(2ν+1+2j)N_j−P_j,
    (j+1)J_{j+1}=d U_j,     2(j+1)T_{j+1}=d(P_j+N_j).

Every coefficient has the original integral form times (ν+1)_j/j! [d/(d+s²)]^j, bounded in absolute value by 4(j+1)N₀. Thus add ±8(n+2)2^(−n)N₀ to each result. At reflected shapes 1/4,3/4 and ν=1/2, w=0.9, the sign switches from negative at D=0.001 to positive at 0.0001 (transport.log, n=144, 180 trits). The latter certifies a second peak by the endpoint signs.

**Center optimization.** At w=η=0, J=U=0. Carry Z=DN in place of N, so P=(βT−Z)/(1+D). During a Taylor step use dN_j, recovering Z at its end by multiplying by 1−x. Both dN and T have nonnegative coefficients, so their respective one-sided tail budgets are 2(n+2)2^(−n) times their own initial value. The starting expansion uses |s|≤1, hence a symmetric 2(n+2)16^(−n) budget. Run python3 -B central.py at 240 trits with n=146. After 1448 steps per endpoint, the script checks opposite strict signs of βT−Z at (0.275235236294837255911048 ± 10^−22) times 10^−434 for a=999/1000, ν=1/2. The rounded display in central.log reaches zero on one side of each interval. The assertions use the unrounded integer endpoints. This independently checks extreme.py using rational scale inputs far smaller than one grid unit.

## A universal crossover law [PROVED]

Two exponents approach the boundary of peak splitting together. Write a=1−ε, ν=1/2+δ with ε>0 and δ>−ε. As (ε,δ) approaches (0,0) by **any** such path,

    D₀ ~ (4/e²) exp[−log(1+δ/ε)/δ],

where the exponent is −1/ε at δ=0 and e here is Euler's number. This ratio asymptotic includes paths arbitrarily close to the no-splitting boundary. It explains why even an extremely small change in kernel exponent can move the transition by many orders of magnitude.

**Proof and finite error bound.** Let Y=T/Z, τ=−log D and β=2(δ+ε). The center equations give

    2 dY/dτ = 1−2δY − D(1+Y)(1−βY)/(1+D).

Start at D=d with βY(d)<1 and follow to the unique transition βY=1. Set Φ(Y)=−log(1−2δY)/δ, with continuous value 2Y. Along the whole segment

    0 ≤ 1−dΦ/dτ = [D/(1+D)](1+Y)(1−βY)/(1−2δY) ≤ D(1+Y).

With r=max(−δ,0)<1, Y'≤1/2+rY. Integrating against exp(−τ) or using the explicit linear comparison solution gives

    log D₀ + Φ(1/β) = log d + Φ(Y(d)) − error,
    0 ≤ error ≤ d [1+(Y(d)+1/2)/(1−r)].

For fixed d>0, Y(d) varies continuously to its uniform-source value √(1+d) asinh(1/√d)−1 by elementary integration. Thus the starting condition holds eventually. Sending d to zero makes the error bound vanish and log d+2Y(d) tend to log 4−2. Since Φ(1/β)=log(1+δ/ε)/δ this proves the law.

**Finite tests [CERTIFIED ENCLOSURE].** Run python3 -B crossover.py (crossover.log, 320 trits, 182 coefficients, d=2^−120). At ε=10^−50 and δ/ε=−1/2,0,1,9 the common offset log D₀+Φ(1/β) lies in [−0.6137056388801093811655357570837,−0.6137056388801093811655357570836] in all four tests. The log records separate 24-place mantissa enclosures and exact integer decimal exponents. For example the first two exponents are −60205999132796239042747778944898605353637976292422 and −43429448190325182765112891891660508229439700580367. Only 124 halvings precede the bounded phase step. A fifth case, ε=1/1000, δ=0, independently returns mantissa [2.752352362948372559110486,2.752352362948372559110487] at exponent −435.
