
## The correction coefficients form a probability law [PROVED]

The threshold expansion led to a discrete distribution. Its support is all positive integers, its mean is infinite and its parity bias encodes the original rotor. This also gives the exact convergence boundary of the expansion.

Take ε=1−a in (0,1), δ=ν−1/2 in (−1/2,1/2) and 0<ε+δ<1. Put κ=1/2+δ+ε and define

    U(s)=F(−1/2,−ε;1+δ;s),
    V(s)=F(−1/2−δ,−ε−δ;1−δ;s),
    W(s)=U(s)V(s)/(1−s)^κ.

All three have nonnegative coefficients and constant term one, with strictly positive coefficients in W. Define f(y)=y+Σ_{n≥2} c_n y^n by

    y f'(y)=f(y) W(f(y)).

Equating coefficients determines (n−1)c_n from strictly positive lower-order terms. Its radius is

    R=[U(1)/V(1)]^(1/δ),

with continuous interpretation when δ=0. **The probabilities are Pr(L=n)=c_n R^n**, c₁=1. Define

    ρ=[sin(πε)/sin(π(ε+δ))]^(1/δ),   ρ|_{δ=0}=exp(−π cot(πε)).

Whenever 2ε+δ≤1 the original symmetric threshold is

    D₀=−f(−Rρ)=E[(−1)^(L−1) ρ^L].

Here E denotes expectation. The series converges absolutely also at equality. When 2ε+δ>1 it diverges at that argument. The threshold still exists by the mode theorem.

### Proof of the probability law and identity

For δ≠0 the two local Gauss equation solutions at s=0 are U and s^(−δ)V. Dividing the equation by its leading coefficient and integrating the Wronskian derivative gives the Wronskian −δ s^(−δ−1)(1−s)^κ. Thus

    Y(s)=s[U(s)/V(s)]^(1/δ),     sY'/Y=1/W(s).

Equivalently Y=s exp(∫₀^s (1/W(t)−1)dt/t), which also defines the δ=0 case. Its inverse at zero is f. On [0,1) this inverse continues increasingly to f(R)=1, with R=Y(1) finite and positive by the integral. For a direct convergence proof truncate the positive formal series at degree n to f_n. It satisfies y f_n'≤ f_n W(f_n) while f_n<1, by coefficient comparison through n and positivity beyond. Integrating gives Y(f_n(y))≤y. No partial sum can reach 1 before R. Thus the series converges inside R and equals the inverse, and monotone convergence yields Σ c_n R^n=1. Since W(s) diverges at 1, the derivative there is infinite, proving the exact radius and infinite mean. More precisely

    1−f(Rt) ~ [(κ+1) U(1)V(1)(1−t)]^(1/(κ+1))   as t increases to 1

by integrating the equation for Y. Finiteness at 1 follows from the positive excess 1+κ in each Gauss series.

To connect to the physical threshold set s=−D. Apply the connection formula [DLMF 15.8.4](https://dlmf.nist.gov/15.8.E4) to the center equation F(3/2+δ,−ε;3/2−ε;1/(1+D))=0, then the Pfaff transformation [DLMF 15.8.1](https://dlmf.nist.gov/15.8.E1) at D/(1+D). The resulting equation is

    D^δ = C V(−D)/U(−D),
    C = [ε/(ε+δ)] Γ(1+δ)Γ(1−ε−δ)Γ(3/2)
                      / [Γ(1−δ)Γ(1−ε)Γ(3/2+δ)].

This is Y(−D)=−C^(1/δ). By [Gauss summation](https://dlmf.nist.gov/15.4.E20) and gamma reflection, C/[U(1)/V(1)]=sin(πε)/sin(π(ε+δ)). For ρ≤1 the series path on −Rρ≤y<0 stays in −1<f(y)<0 by the strict triangle inequality (both parities have mass) and uniqueness for the ODE away from y=0. It cannot meet a zero of U or V, which would be an equilibrium. Thus inversion gives the physical root by uniqueness. The δ=0 formula follows by continuity of the simple central threshold and the integral for Y (or the zero-balanced formula). At the boundary the inverse continues locally on the negative axis because W there is finite and nonzero. Comparing the two sines gives ρ≤1 exactly for 2ε+δ≤1.

**The rotor is exactly on this boundary.** At ε=1/2, δ=0, R=16 exp(−4) by Gauss summation and the log derivative. Since D₀=4d*,

    Pr(L odd)=1/2+2d* ∈ [0.60524278294899354886,0.60524278294899354887].

The first coefficients before multiplying by R^n are 1, 3/2, 195/64, 1363/192. The mass above 48 is in [0.144794071728,0.144794071729]. The identity evaluates parity despite this long tail.

### A limiting law and exact reproduction

At the corner ε=δ=0 the generating equation still makes sense, now W=(1−s)^(−1/2) and R=4 exp(−2). With t=2(1−√(1−s)), direct integration gives Y=t exp(−t)/(1−t/4) and s=t−t²/4. Hence

    c_n=[t^(n−1)] (1−t/2)(1−t/4)^n exp(nt) / n,

beginning 1, 1/2, 7/16, 23/48. This explains the first limiting correction coefficients obtained from the singular expansion. The corner law is defined by the limiting ODE, with no claim of a split at a=1.

Run python3 -B law.py (law.log). It computes 48 exact rational coefficients at four parameter pairs by series division of 1/W and Lagrange inversion

    c_n=[s^(n−1)] exp(−n Σ_{j≥1} [t^j](1/W(t)) s^j/j)/n.

The two explicit radii are evaluated at 480 trits. In particular the logged truncations include parity partial sums and omitted probability bounds. The full rotor parity uses the independent peak.py bracket through the proved identity.
