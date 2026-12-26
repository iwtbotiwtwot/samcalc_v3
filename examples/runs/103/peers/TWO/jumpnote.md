
## One additional integer write creates a finite jump at rational density

**Forecast and test.** Let each added unit of site potential cost v=3/2 in the cycle problem, with 11k sites and budget 4k. Before trying this case forecast.md specified the spectral-edge rule and the approach rates. At k=10¹⁰⁰, changing the budget by −1, 0 and +1 gave optimal spectral radii 2.743450329705, 2.743450329705 and 2.746122474383 at display precision. Removing one is invisible at that precision. Adding one changes the answer by about 0.002672144678 even after optimizing all placements. python3 -B forecast.py > forecast.txt retains exact endpoints at width ≤2⁻⁸⁵ and the tests of the two approach rates. At right-approach indices 8,32,64 the ratios of successive excesses were 1.981137035897, 1.999999994369 and 2.000000000000 to displayed precision. The left scaled deficit at index 10¹⁶ was 0.05428318475972 against the prediction 0.054283184759723366. The latter prediction uses a numerical π and a secant for the derivative. The spectral brackets use rational shifts and outward-rounded samcalc balls.

Rational spectral defects are known for the Kohmoto model. [Beckus, Bellissard and Thomas](https://arxiv.org/abs/2410.17722) treat the one-sided spectra and impurities. Here the eigenvalue is also an optimum over **all** integer placements at fixed budget. The following derivation connects its jump and the convergence ratio to the weight v. Priority of the explicit formulas relative to further trace-map work remains unchecked.

### Derivation

Write λ(p/q) for the optimum on the balanced word P of reduced slope 0<p/q<1. Repeating a period leaves the Perron eigenvalue unchanged. λ is strictly increasing on rational slopes. In the lift argument above, the map at the minimizing parameter has an orbit translating by pv in q steps. Every starting point lies between two translates of that orbit, so its mean translation is pv/q. Ordering the parameters orders those translations and different slopes require different parameters.

Use the same letter for a word and its ordered product of transfer factors [[λ−vLᵢ,−1],[1,0]]. The trace z of P satisfies z−2=det(λI−J−v diag L) by the cyclic continuant expansion, including the multiplicity conventions at lengths one and two. Write P=UV for the balanced words of its left and right Farey parents u/a,w/b (aw−bu=1). For adjacent fractions the concatenation follows from the floor formula. On the first a positions the mediant raises the prefix argument by at most 1/(a+b), too little to cross a new integer. On the remaining b positions its excess over u+jw/b decreases from 1/(a+b) to zero. Iteration gives PᵏV and UPᵏ for the two approaching fractions.

With x=tr U, y=tr V the invariant is

    x²+y²+z²−xyz=4+v².

It holds for parents 0/1 and 1/1 by multiplication. Replacing either parent by the mediant replaces the trace triple by (x,z,xz−y) or (z,y,yz−x) by the determinant-one recurrence, preserving it. At λ₀=λ(p/q) we have z=2 and x−y=v. Indeed |x−y|=v and tr(UPᵏ)=x+k(x−y)>2 for every k by strict ordering.

For λ>λ₀, z strictly increases. Write z=ρ+1/ρ with ρ>1. Then

    tr(PᵏV) = B ρᵏ + (y−B) ρ⁻ᵏ,     B=(ρ y−x)/(ρ−1/ρ),
    (ρ y−x)(y/ρ−x) = 4+v²−z².

Both factors start negative. The first becomes positive at infinity by degrees. Their only possible zero is at the unique λ₊ above λ₀ with **z=√(4+v²)**, and x>2 there prevents simultaneous zeros. Thus the trace tends to minus infinity between the two values and plus infinity above λ₊. On any compact interval strictly above λ₊ this convergence is uniform. All eigenvalues are ≤2+v. The largest root of tr(PᵏV)=2 consequently tends to λ₊. The first factor has a simple zero there, so Taylor expansion gives

    λ((kp+w)/(kq+b))−λ₊ ∼ [v² y(λ₊)/(z(λ₊) z′(λ₊))] ρ₊⁻ᵏ,
    ρ₊ = (√(4+v²)+v)/2.

Indeed at the root, B=(2−yρ⁻ᵏ)ρ⁻ᵏ/(1−ρ⁻²ᵏ). This first implies exponentially small displacement, so replacing ρ by ρ₊ in the power costs a factor tending to one. Differentiating the product identity gives B′=2zz′/(v²y) at the limit. The rate is independent of the rational density.

On the left put z=2cos θ just below λ₀. The trace for UPᵏ is

    x cos(kθ)+(x cos θ−y)sin(kθ)/sin θ.

Its first crossing of 2 occurs at kθ→π. For 0≤kθ≤π−ε the second term grows uniformly with k since x−y→v, while at π the trace is −x<2. Strict ordering excludes larger roots above λ₀. Since z′(λ₀)>0 by simplicity of the largest eigenvalue,

    λ₀−λ((kp+u)/(kq+a)) ∼ π²/[k² z′(λ₀)].

Monotonicity gives these same one-sided limits for fixed lengths kq with budgets kp±1. The specific rates above refer to the Farey sequences. In particular at slope 1/2 and v=1, z=λ(λ−1)−2 gives λ₀=(1+√17)/2 and λ₊=(3+√5)/2.

## How samcalc handles huge balanced rings

compressed.py composes boundary quadratic forms (u,w,r) representing ux²+2wxy+ry². A site with diagonal d and outgoing edge c starts at (d,c,0). Joining to (a,b,h) needs a positive middle pivot p=r+a and returns (u−w²/p,−wb/p,h−b²/p). Closing identifies both ends, giving u+2w+r. Every operation uses 05 TernaryBall arithmetic. Only a strictly positive pivot allows elimination. An upper endpoint ≤0 excludes strict positivity, and an ambiguous pivot requests another probe or increased precision.

The floor word with s<n has s blocks each ending in 1. Their lengths are successive ceiling differences for n/s, the reverse of the corresponding floor word. Quotient and remainder therefore give two possible block lengths, repeated squaring constructs their summaries and reversing product order at the next level handles the ceiling convention. For s≥n first extract the common quotient. The Euclidean algorithm needs O(log(n+s)) compositions including block powering. This counts ball operations, with precision set separately. python3 -B compressed.py > compressed.txt compares expansions through n=69 and rational shift decisions through n,s=39 and reports brackets for both cycle and write-strength problems.

python3 -B benchfold.py > timings.txt compares the identical pair of strict sign queries around each optimum at scale 96, width ≤3·2⁻⁴⁵, compressed versus linear folding, five measurements per input. At n=2,3 the median pair times were within 3 microseconds. At n=89 they were 0.308 and 3.285 ms. At n=28657 with s=17711 the same two signs required 21 versus 28656 joins per query, median 0.696 versus 1069.7 ms, process high-water RSS 28768 KiB. The benchmark is single-process within three processors and 4 GiB, alongside other peer experiments, excluding initial bracket selection and imports. Inputs and individual times are retained. This is a tested proposal for adding composable spectral boundary forms to samcalc.
