
## Local tail constants and computing rare sizes [PROVED]

Set a=1+κ and M=a U(1)V(1). For the total-size law, including the limiting corner,

    Pr(L=n) ~ M^(1/a) n^(−1−1/a) / [−Γ(−1/a)].

For the branching cases certified above with offspring count B,

    Pr(B=n) ~ n^(−1−a) / [M Γ(−a)].

Thus B has finite mean one but infinite variance. The amplitudes obey a source-independent product law: the total-size amplitude times the offspring amplitude to power 1/a is 1/[−Γ(−1/a) Γ(−a)^(1/a)].

**Proof.** In a complex sector about s=1 avoiding the cut [1,∞), Gauss continuation gives U(s)=U(1)+O(1−s) and likewise V (the excess is a>1, with a possible logarithm at integer excess only in higher order). Integrating Y'/Y yields

    Y(s)/R = 1−(1−s)^a/M + O(|1−s|^(a+1)).

The local inverse therefore equals 1−M^(1/a)(1−z)^(1/a)+O(|1−z|^(2/a)) for the normalized argument z. For instance take the a-th root of 1−Y/R, obtaining a nonzero linear part and quadratic remainder on a sector. For each small target therein a circle of radius a large constant times the squared distance from the origin around the linear inverse gives uniqueness by Rouché. This covers a slit sector of opening greater than π in z. Elsewhere on the unit circle |f(Rz)|<1 by strict positivity of the distribution on all integers n≥1. The ODE continues the inverse analytically there because its right side is analytic in the value and z≠0. For the listed tree cases U,V have no zeros on the closed disk by the bounds on their positive-index sums. Thus g=Rs/Y is also analytic across the unit circle except at one, where its first nonanalytic term is (1−s)^a/M, with 1<a<2. The coefficient asymptotics follow by the binomial formula and [singularity transfer, Theorem VI.3](https://algo.inria.fr/flajolet/Teach/fascII.pdf#page=138). In the arcsine case U(1)=4/π, so the total-size amplitude is 2√2/π^(3/2). At the limiting corner the offspring amplitude is 1/(2√π).

**Calculating the small coefficients.** Run python3 -B tails.py 0 4096 and python3 -B tails.py 1/2 4096. These use the coefficient identity Pr(L=n)=[s^(n−1)](Rφ(s))^n/n. At the corner, exponentiation by the logarithmic coefficient recurrence works (corner.log). At ε=1/2 direct logarithmic recursion lost strict positivity at n=2048 (tails_first.py and arc_first.log). The signed recurrence pays for cancellations repeatedly. Forming Rφ first and squaring truncated polynomials instead preserves the result through n=4096 at the same 320 trits (tails.py and packed.py, arc.log).

For a length-n interval vector let m be its lower integer endpoints, L their absolute sum, w the largest interval width in grid units. Replace convolution of m with itself by three nonnegative squares via 2(m₊²+m₋²)−|m|², with squares here meaning polynomial squares. Pack each into a single integer with radix the first byte power selected by the bit length of L². Every coefficient is ≤L² so no cross-slot carry occurs. Widen the resulting integer coefficients by 2wL+nw² to cover both cross terms and the error square, then divide outward by 3^k. This is an integer implementation of interval coefficient multiplication with a single rounding per output. Truncating at degree n−1 cannot affect the requested coefficient.
