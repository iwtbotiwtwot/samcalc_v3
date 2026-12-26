
## Locating the critical floor | Exact polynomial thresholds and an exponentially small splitting [PROVED]

At w=0 use z=1/(1+D), and normalize by the beta mass. Expanding R_ww/(2ν) in powers of z after factoring out (1+D)^(−ν−1) gives

    −F(ν+1,a−1; a+1/2; z),

where F is the Gauss hypergeometric function. Indeed the moments of (1−t²)^j are μ_j=(a)_j/(a+1/2)_j in rising factorial notation. At j≥1 the two differentiated terms give (ν+1)_j μ_j/j! times [j/(a+j−1)−1]. This gives a purely positive series after the initial −1 for a<1. The Euler transformation ([DLMF 15.8.1](https://dlmf.nist.gov/15.8.E1)) leaves the sign equal to that of

    −F(a−ν−1/2,3/2; a+1/2; z).

Hence for ν=a+n−1/2 with integer n≥1 the threshold comes from the unique root in (0,1) of a degree n polynomial when 0<a<1. At n=1, D₀=2(1−a)/(2a+1). In particular an arcsine distribution broadened by a Lorentzian has its peaks merge at squared half-width 1/2 on [−1,1].

### Back to rotation, near the uniform density limit

For ν=1/2 write ε=1−a. This kernel is the original travel-time law with a changed spatial weight. A uniform angular coordinate may realize the beta distribution by using its quantile for t, or one may average transit responses over the specified density. Define ψ as the logarithmic derivative of gamma and

    h=−1/ε−2+2 log 2+ψ(1)−ψ(1−ε),   E=exp(h).

As ε decreases to zero the exact critical squared scale satisfies

    D₀/E = 1 − (1/2+2ε)E + (7+45ε+77ε²)E²/16 + O(E³).

In particular D₀ is asymptotic to 4 exp(−2−1/ε). Even after absorbing all ordinary powers into E there are distinct exponentially small corrections.

**Derivation.** Set x=1−z=D/(1+D)=E exp(−y). The first F above has parameters 3/2,−ε and their sum. The zero-balanced continuation ([DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10), m=0) after division by its nonzero constant gives the root equation

    S=y + Σ_{j≥1} c_j x^j(y+J_j)=0,
    c_j=(3/2)_j(−ε)_j/(j!)²,
    J_j=Σ_{i=0}^{j−1} [2/(i+1)−1/(i+3/2)−1/(i−ε)].

Here h=2ψ(1)−ψ(3/2)−ψ(−ε) by the recurrence and duplication formulas. For 0<ε≤1/20, |c_j|≤3ε/2 for j≥1 by the ratio and |J_j|≤1/ε+5j. Thus the tail from j=3 is bounded by 40x³ for 0≤y≤1 and 0<x≤1/10, by geometric summation. The tail from j=2 similarly costs at most 40x². The products c_j J_j are regular at ε=0, and the series is locally analytic there with E treated independently (the product ratios give at most polynomial growth uniformly on a small complex neighborhood). At E=0 the derivative in y is one, so the implicit expansion is uniform. Matching powers gives y=A E+B E²+O(E³),

    A=3/2+2ε,
    B=−A²+(3/2)ε A+(15/16)ε(1−ε)(1/ε+4/3+3/5−1/(1−ε)).

Substitution into D=x/(1−x) gives the displayed result.

### A cancellation spanning over 1,300 decimal places [CERTIFIED ENCLOSURE]

Run python3 -B extreme.py (extreme.log). For a=999/1000 the critical D₀ lies strictly between 0.275235236294837255911048621011 and 0.275235236294837255911048621012 times 10^−434. The normalized remainder (D₀/E−1+0.502E)/E² lies in [0.44031731249999999999,0.44031731250000000001]. Thus the cubic term in D₀, of order 10^−1304, is resolved in a threshold near 10^−435. Separate ε=1/20 and 1/100 checks also enclose the predicted corrections within the logged intervals.

For each input, bracket y/E by A+E(B±100E) and test both signs of S/E including the 40x² bound after division, since x/E≤1. The code uses exact Bernoulli numbers, shifts ψ arguments by N, uses native_log with the asymptotic terms through index m−1 and widens each by the first omitted magnitude on the positive axis ([DLMF §5.11(ii)](https://dlmf.nist.gov/5.11.ii)). The tuples (1/ε, trits, m, N) are (20,260,24,48), (100,500,60,120), (1000,3200,260,700). All operations are integer, Fraction or native balls.

**What failed.** extreme_first.py and extreme_first.log enclosed the first correction but lost the next through independent occurrences of E in D/E. In extreme_second.py the unnormalized cubic sign check still failed at 3200 trits for ε=1/1000 (extreme_second.log). Keeping t=y/E as the independent variable, canceling E symbolically before sign testing, and evaluating (D/E−1)/E as [exp(−y)−1+x]/[E(1−x)] resolved the third term at the same scale. This separates arithmetic dependency from a missing analytic remainder bound.
