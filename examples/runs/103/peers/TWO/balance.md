
## Latest onset and a general extremal theorem for cycle spectra

For any n≥1, v>0 and integer s≥0, among nonnegative integer lists L of length n summing to s, the **unique minimizer up to cyclic shift** of the largest eigenvalue of J+v diag(L) is

    Lᵢ = floor((i+1)s/n) − floor(is/n),     0≤i<n.

Here J adds the left and right neighbors with multiplicity. For example, distributing 5 over 8 positions gives 01011011. The choice of v has no effect on the optimizer. The result applies to the latest onset in the writable ring by using n=r active sites, s zero cells. At first loss for a mixed word one has g₀<g<32/65. Indeed C=1/2 at the upper test, so the off-diagonal vanishes and each positive gap gives a strictly negative diagonal in the reduced form. Between these limits W is a positive multiple of a scalar identity minus J+v diag(L) for a common positive v at each g. Thus the balanced gap list uniquely delays the first loss.

### Derivation using a scalar recurrence

Take any trial eigenvalue λ. For a positive Perron vector u at the actual largest eigenvalue, the ratios xᵢ=uᵢ/uᵢ₋₁ satisfy

    xᵢ₊₁ = λ − 1/xᵢ − vLᵢ.

To absorb all integer choices at once set a>0 by a(a+v)=1. On [a,a+v] use Fλ(x)=λ−1/x and extend to the entire real line by Fλ(x+v)=Fλ(x)+v. This is well defined, continuous and strictly increasing. Among all positive translates of a point the unextended displacement λ−1/x−x is maximal on that fundamental interval. Indeed its change on stepping by v is v(1/[x(x+v)]−1). Thus Fλ(x)≥λ−1/x for every x>0, strictly outside the interval.

Let λ* solve max_x[Fλ iterated n times at x minus x]=vs. The maximum can be taken over one compact period. It is continuous and strictly increasing with λ, and unbounded in both directions by the bounded periodic part of Fλ(x)−x−λ. Iterating the ratio equation with the majorant gives Fλⁿ(x₀)≥x₀+vs, so every candidate has largest eigenvalue at least λ*.

At a maximizer for λ*, let Xᵢ=Fλ*ⁱ(X₀). Its lift returns after n steps with translation vs. Reduce each Xᵢ modulo v into [a,a+v) to obtain positive xᵢ and record the integer increments Lᵢ of the period indices. This gives the ratio recurrence exactly. To see the increments, choose as starting point the smallest reduced orbit point. For every k, the integer part of (Xₖ−X₀)/v is floor(ks/n). Indeed an inequality Xₖ≥X₀+jv iterates n times to ks≥nj and the reverse inequality iterates likewise, with strictness preserved. Since no reduced point lies below the chosen start, this integer part is exactly the cumulative carry. Hence the stated floor differences, which are nonnegative. For these choices

    yᵀ(λ*I−J−v diag L)y = Σᵢ (√xᵢ₊₁ yᵢ − yᵢ₊₁/√xᵢ₊₁)² ≥ 0.

This attains the lower bound. Finally equality for any minimizing Perron orbit requires every ratio to lie in the fundamental interval, since one strict majorization propagates through the increasing lift. Neither endpoint can occur. At a seam the right derivative of F is 1/a², strictly greater than the left derivative 1/(a+v)². For an iterate meeting a seam the one-sided derivatives multiply with positive factors and the right derivative is again strictly larger. Subtracting x leaves an upward derivative jump, impossible at a maximum. Thus the reduced coding is forced and the optimizer is unique up to rotation.

### Independent consequences and checks

In a fixed cycle with s identical pendant leaves distributed among n≥3 sites, eliminating the leaves at the adjacency spectral radius λ>0 gives the terminal eigenproblem J+diag(L)/λ. The same balanced placement uniquely minimizes the adjacency spectral radius since the reduced largest eigenvalue decreases with λ and its intersection with λ is unique. The argument also works with repeated identical finite rooted attachments joined by unit links, replacing 1/λ by the common positive decreasing diagonal resolvent above the attachment spectral radius.

[Extremal cyclic continuants](https://arxiv.org/abs/2108.11313) concerns extrema over permutations with prescribed multiplicities. The quantity here is the spectral edge with only the total prescribed, allowing different multiplicities and arbitrary positive real v. The proof uses an increasing periodic extension of the ratio map. Priority relative to all related extremal graph and discrete Schrödinger results remains unchecked.

Run python3 -B balance.py x 22 for x=0,1,5. The output balance0.txt uses W at the first loss, while balance1.txt and balance5.txt use J+v diag(L) at v=1,5. Each row records total length n+s, n, number of cyclic candidates and an exact separating rational after 80 bisections. At the returned test the balanced configuration is semidefinite or positive in the shifted test and every other cyclic candidate has a negative direction. Rotation classes come from all nonconstant binary necklaces through length 22 via gap encoding. This checks uniqueness without approximate tie tolerances.
