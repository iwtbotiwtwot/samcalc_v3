### Analytic basis for the short F47–48 chain

Here are the zeta facts needed for the **equivalence**, so it can be read independently of the longer energy arguments. For Re s>1 the Euler product follows by geometric series and unique factorization, and its reciprocal has coefficients μ. Partial summation gives

    ζ(s)=s/(s−1)−s∫₁^∞ {x} x^(−s−1)dx.

Thus (s−1)ζ(s) is holomorphic with polynomial growth on fixed strips strictly inside Re s>0, has value 1 at 1, and ζ is negative on (0,1). For σ>1, nonnegativity of 3+4cos u+cos(2u) in the Euler log gives ζ(σ)³|ζ(σ+iv)|⁴|ζ(σ+2iv)|≥1. If v≠0 and ζ(1+iv)=0 the left side tends to zero as σ decreases to 1, excluding such a zero. To see the required symmetry, periodize exp(−πt x²) at period one. Its absolutely summable Fourier coefficients are t^(−1/2) exp(−πn²/t) by the elementary Gaussian integral. Evaluating at zero gives θ(t)=t^(−1/2)θ(1/t), θ(t)=Σ_{n∈ℤ} exp(−πt n²). Mellin integration of (θ(t)−1)/2 for Re s>1 with weight t^(s/2−1), splitting at 1, yields

    π^(−s/2) Γ(s/2) ζ(s)
      = 1/(s−1) − 1/s
        + (1/2)∫₁^∞ (θ(t)−1)(t^(s/2)+t^((1−s)/2))dt/t.

The last integral is entire by exponential decay. The expression is invariant under s↦1−s. Since gamma has no zeros, an off-line nontrivial zero supplies a zero to the right of 1/2. Conjugation preserves zeros by the real coefficients. This elementary functional equation is the only use here of a Gaussian lattice sum.

For each height v, center a disk at 2+iv. At the center |ζ|≥1/ζ(2) by the reciprocal series. Jensen at radius 1.95 bounds the number of zeros within 1.85 by O(log(2+|v|)) since the pole-cleared function has polynomial growth and the center has a fixed lower bound. Taking overlapping centers covers each unit-height strip between real parts 1/2 and 1. Divide out those zeros inside a disk of intermediate radius in (1.75,1.85) by its Blaschke factors. The quotient has unchanged boundary modulus and no smaller central modulus. Apply Harnack to the difference of the log of a polynomial upper bound and the harmonic log modulus of the quotient. On radius 1.55 its log modulus is bounded below by −C log(2+|v|). Each removed factor at a point at distance ≥δ from the zeros costs at most log(C/δ) in negative log. Thus on the relevant portion 1/2≤Re s≤2, distance ≥δ, 0<δ≤1/2,

    |1/ζ(s)| ≤ exp(C log(2+|v|) log(C/δ)).

For the critical branch at Re s=1/2+1/l take δ=1/l. For the converse use the polynomially separated edges specified in F47 or the fixed-height rectangle of F48. Mellin inversion for the stretched weight follows by the substitution u=(n/x)^(1/R) in its Mellin integral, giving R times the beta integral at (Rs,l+1), hence the finite product in F47. Absolute vertical integrability of that product and its multiple by s for l≥2 permits ordinary Fourier inversion and differentiation before summing the absolutely convergent series on Re s=2.

