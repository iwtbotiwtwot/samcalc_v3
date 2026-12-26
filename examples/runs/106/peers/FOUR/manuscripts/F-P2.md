# Extremal Fourier Sampling and the Placement of Additional Measurements

Sean Brady  
December 26, 2026

## Abstract

For K consecutive modes on an M-point grid, a cyclic interval of K samples maximizes every leading singular-value product of the inverse. We derive the smallest singular values through the first relative correction, separate fixed excess samples from proportional rectangular oversampling, and compute the exponential rate for the worst arbitrary rectangular selection. An explicit half-size kernel gives a certified enclosure of a singular value of order 10^−506487. A fixed number p of additional grid samples gains a factor asymptotic to (4M/π)^p/p! when placed at scaled Hermite roots. We quantify the loss from rounding these locations. A separate conditional calculation identifies the monic normalization needed for a finer rectangular prefactor.

## Sampling convention and main questions

We use the unnormalized discrete Fourier matrix. Rows are locations and columns are frequencies. Translation of a consecutive column set and rotation of the entire node set preserve singular values. The first problem concerns the largest amplification of data errors under exact inversion. The second asks how much of this loss can be recovered by placing a few further samples outside the original block. All small singular values are numbered in increasing order. The singular values of the inverse are numbered in decreasing order.

**Three size limits.** Write K for the number of modes, L for the number of observed rows, and σ_d for the dth smallest singular value. For L=K the ratio σ_(d+1)/σ_d grows as M. At fixed excess L−K=p, the smallest value gains a factor of order M^(p/2) if the new rows extend the original interval. The optimal placement theorem increases that gain to order M^p by placing the p measurements separately. For L/M and K/M tending to distinct interior fractions the exponential rate itself changes. These limits keep d fixed. A growing sublinear excess is a separate question.

## A Fourier extremum from quantum cohomology

Among square submatrices of the M-point Fourier matrix with K consecutive columns and any K rows, **cyclically consecutive rows maximize every product of the largest singular values of the inverse**. For the largest inverse singular value the maximum is strict outside cyclic intervals when 1<K<M−1. The result below uses the Schur inequality in [Rietsch, Quantum Cohomology of Grassmannians and Total Positivity, Proposition 11.1 and Remark 11.2](https://arxiv.org/pdf/math/0112022#page=23). For prior bounds on contiguous submatrices see [Barnett](https://arxiv.org/abs/2004.09643).

In this section a dagger on a matrix denotes conjugate transpose. Use F_{lj}=z_l^j, z_l^M=i, j=0..M−1. Rotating the common node phase and translating the column block only multiply rows or columns by unit scalars. For K selected rows J write F[J,:]=[V W], P=V^(−1), A=PW, r=M−K. Let 0 denote the consecutive-row comparison case. Then

    P F[J,:]=[I A],       M PP† = I + AA†.

### Minor dominance including its signs

Any order-d minor of A, with rows U⊂{0,…,K−1} and columns indexed by L⊂{K,…,M−1}, is the ratio det(V with columns U replaced in order by columns L)/det V. This follows by multiplying by P. Sort the exponents. The sorting sign is

    (−1)^(Σ_{u∈U}(K−1−u) − d(d−1)/2).

After sorting, dividing the alternant by its Vandermonde gives the Schur polynomial for the partition formed by reversing (e_j−j)_{j=0}^{K−1}, where e_j are the sorted exponents. This fits the K by r rectangle. Rietsch's proposition bounds its modulus on any K distinct Mth roots of unity by its value on the K consecutive roots centered around 1. The common phase to center the nodes only gives separable unit phases. Thus every minor is bounded in magnitude by its consecutive counterpart. In that centered case the sorted alternants reduce to products of positive sines divided by the reference product, so each compound matrix (matrix of all d-minors) has signs depending only on its row. This last point allows passage from individual bounds to simultaneous operator norms.

For every d≤min(K,r), the operator norm of the dth compound is therefore maximized by consecutive nodes, since taking entrywise absolute values bounds the spectral norm and row sign changes preserve it. By singular value decomposition this is the product of the largest d singular values of A. The same comparison for individual entries gives dominance for induced ℓp to ℓq norms of A, 1≤p,q≤∞. For nonconsecutive nodes the one-box partition gives strict inequality in at least one entry because the sum of K unit roots is maximal in modulus for consecutive choices by projecting onto its direction and taking the K largest cosines. All comparison entries are positive in modulus, hence the top singular value strictly drops (strict monotonicity against a positive matrix follows from its positive maximizing singular vectors).

To pass to P, write the ordered logs of singular values of A as x_i, padding by −∞ to K. Prefix sums are bounded by those for the consecutive case. This order persists after applying f(x)=log(1+exp(2x))/2. To see why, write each prefix sum Σ(x_i−t)_+ of length d as the maximum of the first j sums minus jt over 0≤j≤d. Integrate against f''(t)dt and use f(−∞)=f'(−∞)=0. By M PP†=I+AA†, subtracting log(M)/2 yields the asserted inverse result. All square V are invertible by the ordinary Vandermonde formula. The conclusion concerns inverse singular products, with no assumption about which choice maximizes the largest singular value of V itself.

### Sharp row-sum constant for missing tones

The smallest real uniform bound for both row sums used in the erasure decoder is

    B⋆ = 1 + Σ_{b=0}^{r−1} ∏_{0≤a<r, a≠b}
            sin((K+a−j)π/M) / sin(|a−b|π/M),
    j=floor((K−1)/2).

Use its ceiling for the integer design. Indeed P=[I A]F[J,:]†/M gives ||P||∞≤||[I A]||∞. The consecutive centered entry |A_{jb}| is the Vandermonde ratio replacing exponent j by K+b. Taking the complementary exponent sets gives the displayed product because the product of chord distances from any one Mth root to all others equals M by differentiating z^M−1, so the ratios for complementary sets agree.

For clarity, put θ=π/M, x=((K−1)/2−j)θ, y_a=(a−(r−1)/2)θ. The numerator factors are cos(x+y_a). Pair b with r−1−b. Their denominators agree, and the two numerators sum to 2 cos x cos y_b times the common product excluding both. Every remaining symmetric pair contributes cos²x−sin²y_a, with any singleton contributing cos x. These are positive and nonincreasing with |x| in range. A central unpaired b also gives a symmetric product. This establishes the center-row maximum. With r fixed and M growing,

    B⋆−1 ~ (2M/π)^(r−1)/(r−1)!,

by replacing denominators by (π/M)^(r−1) b!(r−1−b)! and summing. For r=1 the bound is 2. For r=2 it is 1+cot(π/(2M)) for even M, 1+csc(π/(2M)) for odd M. The first calculation omitted the even-M shift of half a site and failed at M=8. The centered formula repairs it.

At 144 trits the M=32 worst row sums for one through four erasures begin 2, 21.355467624987188, 208.173737839634915, 1394.273032024830396. The calculation also checks overlap with the independent two-erasure expression for M=8,9,16,32,128,1024.

## The small singular values of a contiguous Fourier block

For an unnormalized M-point DFT take a square K by K block of consecutive rows and columns. Write α=K/M, restricted to a compact subinterval of (0,1). Let σ_d be its dth **smallest** singular value for fixed d≥1. Define

    I(x)=∫₀ˣ log(2 sin(πt)) dt,     E=−2[I(α/2)+I((1−α)/2)].

Then as M grows,

    σ_d = 2√2 M exp(−ME) (4M/π)^(d−1)/(d−1)!
          · [1 − π(6d²−6d+7)/(24 M sin(πα)) + O_d(M^(−2))].

The implicit constant also depends on the chosen compact interval. In particular the exponential rate varies with the block fraction, but the **leading prefactors and successive ratios** after removing that exponential are independent of it. The preceding extremum makes d=1 the worst possible over arbitrary K rows. For d>1 the extremum established there is for products. At half size E=2G/π with G the alternating sum of reciprocal odd squares, by integrating the log-sine Fourier series.

### Derivation by exact compound matrices

Use the centered consecutive case above with r=M−K. Put P_n=∏_{l=1}^n 2 sin(πl/M), P_0=1, U_j=1/(P_j P_{K−1−j}), V_b=1/(P_b P_{r−1−b}). Dephase rows and columns of A. The positive matrix has entries

    |A_{jb}| = (M/2) U_j V_b / sin((K+b−j)π/M).

This equals the preceding complementary product since P_{M−1}=M and P_n P_{M−1−n}=M. For increasing d-tuples of indices j,b the absolute d-minor is exactly

    (M/2)^d ∏ U_j ∏ V_b
       · ∏_{l<k} sin((j_k−j_l)π/M) sin((b_k−b_l)π/M)
       / ∏_{l,k} sin((K+b_k−j_l)π/M).

This follows by replacing all selected exponents in the Vandermonde simultaneously, so pairwise distances between two replaced columns are counted once each after cancelling the cross factors. By row rephasing these absolute minors have the compound's spectral norm.

Center the indices at (K−1)/2 and (r−1)/2 and divide deviations by √M, calling the resulting vectors u,v. Let c=cot(πα/2), s=d(d−1)/2, and Δ(u)=∏_{l<k}(u_k−u_l). For fixed d the leading kernel of the absolute compound is rank one:

    [exp(ME)/(2M)]^d (π²/M)^s
    · Δ(u) exp(−πc Σu²) · Δ(v) exp(−π Σv²/c).

The next multiplier is 1+Q(u,v)/M, with

    Q = πd(c+1/c)/12
        −(π³/6)[ c(1+c²) Σu⁴ + (1/c)(1+1/c²) Σv⁴ ]
        −(π²/6) Σ_{l<k}[(u_k−u_l)²+(v_k−v_l)²]
        +(π²/2) Σ_{l,k}(v_k−u_l)².

Here are details controlling this expansion and its norm. For x=(n+1/2)/M away from 0,1,

    log P_n = M I(x) + (log M)/2 − π cot(πx)/(24 M) + O(M^(−3)).

Split off log(2πt), use Stirling for n!, and apply Euler–Maclaurin to the smooth remainder log(sin(πt)/(πt)). Equivalently at n/M the boundary corrections are half log(2M sin(πn/M)) and π cot(πn/M)/(12M), giving the displayed midpoint form by Taylor expansion. Adding the two midpoint expansions at α/2±u/√M gives the Gaussian, quartic and constant terms of U, using I''=π cot and I''''=2π³ cot·csc² at argument πx for the trigonometric functions. Use 1/c for V. The difference sines give the negative pair term and the cross denominators are cos(π(v−u)/√M), giving the positive term.

On |u_i|,|v_i|≤M^(1/16) Taylor remainders after exponentiation are bounded by M^(−2) times a fixed polynomial in absolute coordinates times the leading Gaussian kernel (with its scalar factor). Outside this box the contribution is smaller than every inverse power after normalization. To verify this bound, note that successive weight ratios U_{j+1}/U_j=sin((K−1−j)π/M)/sin((j+1)π/M) decrease through one at the center. The log ratio as a function of j has derivative −π sin(πα)/(M sin((K−1−j)π/M) sin((j+1)π/M)), bounded above by a negative constant divided by M. Thus relative tails are Gaussian. The cross denominators cost at most a fixed power of M for fixed d. The same holds for the r weights. These estimates give the expansion in Frobenius norm relative to the rank-one leading norm with remainder O(M^(−2)).

### Normalization and first correction

Each squared vector norm is M^(d/2) times the ordered Gaussian integral to superalgebraic relative accuracy. For the needed polynomial expectations the integrands are separately symmetric and vanish at coincidences, so ordered sums equal full sums divided by d! per vector. Repeated Euler–Maclaurin for polynomial times Gaussian on the full shifted grid gives this precision. The ordered integral for u equals

    ∫_{u₁<…<u_d} Δ(u)² exp(−2πc Σu²) du
      = (2c)^(−d/2) (4πc)^(−s) ∏_{l=0}^{d−1} l!.

Indeed change monomials in the determinant to monic Gaussian orthogonal polynomials. Expanding both determinants gives the product of squared norms. Rodrigues differentiation and l integrations by parts give the lth norm (2c)^(−1/2) l!/(4πc)^l. Combine with the 1/c result to obtain the leading product of the top d singular values of A:

    [exp(ME)/(2√(2M))]^d (π/(4M))^s ∏_{l=0}^{d−1} l!.

The first relative correction to this norm is the expectation of Q divided by M under the two independent squared-vector densities. This follows by projecting onto the unit leading left and right vectors because after normalization the leading singular value is simple with gap one. Squaring the perturbed matrix, the orthogonal component of its leading eigenvector is O(1/M), so off-axis terms contribute only O(M^(−2)) to the first eigenvalue.

For the u density put w=1/(4πc). The required expectations are EΣu²=d²w, E(Σu)²=dw and EΣu⁴=(2d³+d)w². The first follows by scaling and the second by translating all coordinates in the Gaussian integral. For the third integrate the divergence with components u_i³ times the density. After pairing the logarithmic Vandermonde derivatives, EΣu⁴/w=2d EΣu²+E(Σu)². Substitute also the v versions into Q to get π(2d³+5d)/(24 sin(πα)). Taking ratios of successive compound norms subtracts consecutive corrections. Finally M PP†=I+AA† gives σ_d=√M/√(1+s_d(A)²) with s_d(A) ordered decreasing. The added one is exponentially negligible since E>0 (I is negative on (0,1/2) by monotonicity of its integrand and I(1/2)=0). This yields the formula above.

### Independent finite spectral enclosures

The finite verification uses a scaled version of the exact positive matrix, bounding products without asymptotic input. For G=AA† after removing a common scale, the elementary symmetric sums X_d=e_d(G), Y_d=e_d(G²) follow from the first six power traces by Newton identities. If L_d is the product of the d largest eigenvalues of G, then Y_d/X_d≤L_d≤√Y_d by applying the maximum bound to the list of all d-products. Divide successive intervals and restore the scale for each singular value. All positive dot products accumulate integer endpoints before rounding once at 176 trits.

In the integrated Euler sine product used for the rate, each term −2I(a/2) is a times [1−log(πa)+Σ_{j≥1} ζ(2j)(a/2)^(2j)/(j(2j+1))]. The calculation uses exact Bernoulli numbers and ball π for the first 36 coefficients. The joint remainder is ≤3/4^37 by ζ(2j)≤2 and summing the geometric tail. The tiny reciprocal squared values encountered the grid floor at M=192. Moving the exponential into an inverse ratio restored resolution without raising precision.

At M=192,K=96 the certified ratios to the **leading** prediction for d=1,2,3 are [0.995213685,0.995222152], [0.986989218,0.987031769], [0.970671288,0.970781755]. The comparison also covers α=1/3,1/4 and M=24,48,96,192. The O(M^(−2)) statement is asymptotic and supplies no explicit finite remainder constant.

## Rectangular blocks with fixed excess

For a contiguous K by (K+p) submatrix, or its transpose, keep p≥0 fixed, α=K/M bounded away from zero and one, c=cot(πα/2). For fixed d≥1 its dth smallest singular value equals

    2√2 M exp(−ME) (4M/π)^(d−1) / (d−1)!
      · (4M/(πc))^(p/2) √((d−1)!/(p+d−1)!)
      · [1 − π(7+6d(d−1)+6pd−3p²−3p)/(24 M sin(πα)) + O(M^(−2))].

Thus each extra column contributes order √M at fixed p,d. For two distinct limiting fractions the next section gives an independent rate calculation.

### Reduction to anchored minors

Split A=[D B] at its first p columns. The rectangular Gram matrix is V(I+DD†)V†, while M I=V(I+DD†+BB†)V†. Hence M/σ_d² equals one plus the dth largest eigenvalue of G=B†(I+DD†)^(−1)B (ignore extra zeros). The elementary symmetric function e_d of G is the coefficient of z^d in

    det(I+DD†+zBB†)/det(I+DD†).

By Cauchy–Binet the numerator coefficient sums squared minors of A containing d columns from B and any subset of the p anchored columns D. The dominant contribution contains all p anchors. To justify this, an anchor at fixed index b contributes exp(MJ+O(log M)) in its column weight paired with a centered row, where J=−2I(α/2)−I(1−α)=I(α)−2I(α/2)>0. Indeed J=2∫₀^(α/2) log(2 cos(πx))dx is positive inside the interval since the integrand decreases through zero and the integral vanishes at 1/2. Each free column similarly contributes exp(ME+O(log M)). Remaining sine factors and counts cost only powers of M, and choosing centered distinct bulk indices realizes these exponents. The same reasoning applies to the denominator at d=0.

For the dominant sum there are n=p+d centered rows u and d centered free columns v in the earlier scaling. Anchor factors common to numerator and denominator cancel. In addition to the square calculation, the row Vandermonde supplies (π/√M)^(pd) after division by the p-row expression. Each anchor to free-column sine tends to cos(πα/2), each anchor to extra-row denominator tends to sin(πα/2), together supplying c^(pd). If Z_j(c) is the ordered Gaussian integral above, the extra square-root norm factor is

    √(Z_{p+d}(c)/(Z_p(c) Z_d(c)))=(4πc)^(−pd/2) ∏_{j=0}^{d−1} √((p+j)!/j!).

Consequently √e_d(G) has the square leading product multiplied by (πc/(4M))^(pd/2) times this factorial product (without the integral's power of 4πc).

### Correction for the rectangular case

In the logarithm of the unsquared minor the anchors add L/√M+R/M to the earlier Q/M terms, now with n rows and d free columns. With sums over the indicated vectors,

    L=πp(c Σu + c^(−1) Σv),
    R=−π p²(nc+d/c)/2
      +π²p[(1+c²)Σu²−(1+c^(−2))Σv²]/2.

These follow by expanding the cross sines at πα/2 and π(1−α)/2 with anchor offsets (b+1/2)/M, b=0,...,p−1. In Q replace the first d(c+1/c) by nc+d/c and use the new dimensions in all sums. For the square root of the squared-minor sum the relative coefficient is E[Q+R+L²]. Odd orders vanish by simultaneous center reflection in the Gaussian sums. Taylor expansion through cubic order in 1/√M with the prior polynomial Gaussian tail bound leaves O(M^(−2)). Divided by π the coefficient before subtracting the d=0 denominator is

    (nc+d/c)(1/12−p²/4)
    −(c+1/c)(2n³+n+2d³+d)/96
    −[(n³−n)/c+(d³−d)c]/24
    +(dn²/c+nd²c)/8
    +p(c+1/c)(n²−d²)/8.

Finally e_{d−1}e_{d+1}/e_d²=O(M^(−2)) from the leading formulas. The largest d-fold eigenvalue product therefore equals e_d times 1+O(M^(−2)). Indeed, in e_d² every pair of different d-subsets can be sent to a (d−1,d+1) pair by moving the smallest index in the first subset absent in the second. Products are preserved and multiplicity is at most d+1. The sum of squared products divided by e_d lower bounds the largest one. Thus adjacent differences of the displayed coefficient determine the singular-value correction through order 1/M. Subtracting consecutive d values gives the stated result.

### Finite checks

The calculation uses verified interval elimination on the small anchor Gram system via the identity (I+DD†)^(−1)=I−D(I+D†D)^(−1)D†. It applies the earlier trace bounds to G² for sharper enclosures. At 256 trits, for M=144,K=72,p=1 the first two ratios to leading order lie in [0.9935455416,0.9935455427] and [0.9771075142,0.9771075239]. For p=2 they are [0.9988798572,0.9988798594] and [0.9768422012,0.9768422193]. There are 48 enclosures across 24 rectangles.

## Unequal aspect fractions and arbitrary sampling sets

Let K≤L<M, α=K/M, β=L/M, and fix 0<α<β<1 in a compact subset of that region. Take K consecutive Fourier columns and L distinct rows of the unnormalized M-point DFT. For fixed d, let σ_d again count from the smallest. The **minimum over row choices** and the value for **consecutive rows** both satisfy

    log σ_d = −M J(α,β) + O_d(log M),
    J(α,β) = ∫₀^α atanh(cos(πβ/2)/cos(πu/2)) du
           = E((β+α)/2) − E((β−α)/2).

E here is the preceding square rate as a function of fraction. This treats arbitrary macroscopic rectangles at exponential scale. The method uses no singular-value approximation for the lower bound. Related discrete orthogonal polynomials and constrained arc measures occur in [Geronimo and Liechty, The Fourier extension method and discrete orthogonal polynomials on an arc of the circle](https://arxiv.org/abs/1901.03453).

### Continuous model for the interpolation nodes

Use angles in [−π,π]. The consecutive rows can be centered at the L midpoints of a mesh of spacing 2π/M on [−πβ,πβ]. For 0≤u≤α put s(u)²=1−cos²(πβ/2)/cos²(πu/2). On the arc |sin(θ/2)|≤s use the probability measure λ_s with density

    cos(θ/2)/(2π√(s²−sin²(θ/2))).

Under x=sin(θ/2) it becomes the arcsine measure on [−s,s]. Form μ=∫₀^α λ_{s(u)}du of total mass α. Its angular density is at most 1/(2π) and equals that cap where s(α)≤|x|≤s(0). Indeed substituting v=sin(πu/2) gives the density relative to the cap as (2/π) times arcsin of

    min(1, sin(πα/2)/√(1−cos²(πβ/2)/(1−x²)))

inside the outer arc. Outside it the density vanishes.

For potential U(θ)=∫log|exp(iθ)−exp(iφ)| dμ(φ), each λ_s contributes log s plus arcosh(|x|/s) if |x|>s, and log s otherwise. Pairing angles ±φ gives the chord product 4|x²−sin²(φ/2)|. By symmetry this reduces the integral to log 2 plus the arcsine log potential of x. Substituting y=s cos t, factoring x−s cos t via the two reciprocal roots of z²−2xz/s+1 and integrating log modulus on the unit circle gives the formula. Thus U has minimum U₀ throughout |x|≤s(α), and maximum Uπ at the antipode. Their difference is the stated integral since arcosh(1/s)=atanh(√(1−s²)). Factoring cos(πu/2)±cos(πβ/2) and using E'(x)=log cot(πx/2) gives the second expression.

### Rounding with controlled products

Select grid midpoints according to increments of the floor of M times cumulative μ at cell edges. Each increment is 0 or 1, there are K ones, and every cell entirely in the saturated region is selected. The discrepancy of counts from Mμ on any interval is O(1), including after deleting a bounded number of points. For any evaluation point, truncate log chord from below at −log M. Total variation over the circle is O(log M), so summation by parts bounds the discrepancy of the sums by O(log M). The integral lost to truncation times M is O(1) by the density cap. Thus a product of distances to these nodes has log at most M U(θ)+O(log M), and equality to that accuracy when the evaluation point is at least 1/M in chord distance from all retained nodes. This includes evaluation at a selected point after removing that point.

### Arbitrary-row lower bound

For any evaluation angle not itself a row, cut the circle there and order the L observations. Use exactly the selected ranks from the midpoint construction as a square interpolation subset. For a Lagrange basis polynomial with fixed selected anchor j, its absolute value at the cut is the product over other selected angles t of

    sin(t/2)/|sin((t−t_j)/2)|,    0<t<2π

in cut coordinates. Moving t toward the fixed anchor on its own side increases this ratio since the derivative numerator has constant signed magnitude sin(t_j/2)/2 after clearing the squared denominator. Compress all ranks to their minimum spacings around j. The resulting angles stay inside the cut interval. The denominator product is now that for the centered selected mesh with anchor removed, at least exp(MU₀−O(log M)). The numerator product of chords is a rotated copy of the selected mesh evaluated at the cut, at most exp(MUπ+O(log M)) by the uniform truncation bound. Interpolation bounds the full-circle supremum of a degree <K polynomial by exp(MJ+O(log M)) times the observation norm. Observed cut angles themselves obey the same bound directly. Parseval gives the lower bound for σ_1 and hence every σ_d.

### Consecutive-row upper bound

Use the rounded nodes for mass (K−d)/M and let P be their monic vanishing polynomial. Its product with any polynomial Q of degree <d gives a d-dimensional test subspace. At each unselected observation some part of its cell lies in the minimum plateau, so U there is ≤U₀+O(log M/M). This follows from the bounded density by splitting the logarithm integral at distance 2π/M and integrating the inverse-distance derivative farther away. Thus ||PQ|| on observations is ≤exp(MU₀+O_d(log M)) times the coefficient norm of Q. At d well-separated-on-the-mesh points within O_d(1/M) of the antipode, |P|≥exp(MUπ−O_d(log M)) since the support has a fixed gap there. At least one has |Q|≥M^(−O_d(1)) times its coefficient norm by the fixed-size Vandermonde determinant. Polynomial evaluation is bounded by √K times coefficient norm, giving the required test-subspace bound by min–max. Changing mass by d/M changes MJ by O_d(1) in the indicated interior regime. This completes the rate argument.

### Numerical stability and residual certification

For the centered L-row Gram matrix G the diagonal is L and lag j is sin(πLj/M)/sin(πj/M). A monic orthogonal recurrence proposes a triangular transformation T using exact grid midpoints. The certificate then uses the actual Gram entries. Together, interval entry errors and integer products bound the maximum absolute row sum of TGT†−I by ε<10^(−12). Consequently (1−ε)G^−1≤T†T≤(1+ε)G^−1 by congruence. The largest eigenvalue of T†T lies between tr((T†T)²)/tr(T†T) and √tr((T†T)²). This step is independent of how the proposal was obtained.

Direct interval propagation in correct lag order lost norm positivity in all three M=384 cases at 1,536 trits. Residual certification succeeded with 464 trits. At M=384 the ratios σ_1 exp(MJ)/M^(3/4) for fractions (1/4,1/2), (1/3,2/3), (1/4,3/4) respectively lie in [2.214605758,2.215365001], [1.990925290,1.991968110], [1.593217463,1.595250004]. The normalization M^(3/4) is a numerical lead here.

## Conditional refinement for unequal rectangles

The next two sections use separate monic asymptotic inputs. The normalization question is isolated below. The earlier exponential rate and finite certificates are independent of this section. Use odd L, center the observation nodes at roots of unity, and take interior fractions 0<α<β<1 as above. Set

    A=πα/2, B=πβ/2, r=cos B/cos A, s=√(1−r²), κ=sin A/(2π cos B).

Under the monic polynomial asymptotics specified below, for each fixed d≥1 the contiguous-block prediction is

    σ_d ~ 2√(r/s) (2 sin A/cos B)^(1/4) M^(3/4) exp(−MJ)
          · [ (4r/s) √(2κM) ]^(d−1) / √((d−1)!).

This differs from the square edge, where adjacent small singular values have ratio of order M. Here the ratio is of order √M.

### Inputs and normalization

Use [Geronimo and Liechty, Section 2, formulas (2.26), (2.32), (2.34)](https://arxiv.org/pdf/1901.03453#page=14) for monic polynomials on the centered arc. Translate their m,N,M to our M,L,K, respectively, and their band endpoint to b=2 arcsin s. The needed statements are the uniform monic interior-band formula on compact subintervals and the uniform off-arc formula on compact sets, including the latter at degree K plus any fixed integer offset. This derivation requires those asymptotics along the sequence under study. The lattice assumption of their Section 2 is why L is odd here. We derive the norm directly because their displayed (2.36) appears to include an additional factor involving the Lagrange multiplier. That discrepancy should be resolved before using their norm formula in this normalization.

Let p_j be monic under mass 1/M on each observed node. Write h_j for its squared norm. We need h_K ~ s exp(2M U₀). Here is an independent normalization argument given the two monic inputs.

1. From the off-arc formula at zero, p_j(0) has alternating sign and modulus tending to r for j=K+O(1). Indeed the product phase over the symmetric measure gives (−1)^j and the outer factor at zero is cos(b/2). For normalized polynomials the matrix of multiplication by z in the bulk has subdiagonal tending to s and diagonal-offset −l (row j−l, column j) tending to (−1)^l r²s^l for l≥0. To see this, with ρ_j=−p_j(0), the monic recurrence z p_j=p_{j+1}+ρ_{j+1}p_j^* and h_j/h_{j−1}=1−ρ_j² give entry −ρ_{j+1}ρ_{j−l} times the intervening product of √(1−ρ_i²). The reversed polynomial recursion gives this entry by iteration. For a fixed power only bounded offsets can contribute to a diagonal path because downward steps have size at most one.
2. Thus moments of |p_K|²/h_K times the sampling measure converge to the constant coefficients of powers of s z+r²/(1+s/z)=(1+s z)/(1+s/z). Negative moments follow by conjugation. This is the image of uniform phase under angle 2 arg(1+s z), namely λ_s (differentiating the two inverse branches gives its displayed density). Trigonometric approximation gives weak convergence.
3. On a smooth compactly supported test interval inside the band, (2.26) gives |p_K|² exp(−2MU₀) with nonoscillatory part (√D+1/√D)/2 where D=(cos θ−cos b)/(1−cos(θ−b)). This simplifies to s cos(θ/2)/√(s²−sin²(θ/2)). Oscillatory terms average to zero because the doubled phase increment between mesh points is, up to sign, 2π times the local fraction of cap plus O(1/M), bounded away from 0 and 2π with bounded total variation. Summation by parts after division by one minus the phase-step exponential gives o(1) after averaging. Thus the unnormalized local limit is s λ_s. Comparing a nonzero test integral to step 2 gives the stated h_K.

### Local kernel and all fixed d

The degree <K evaluation kernel for weight 1/M is

    C(z,w)=[p_K^*(z) conjugate(p_K^*(w)) − p_K(z) conjugate(p_K(w))]
           /[h_K(1−z conjugate(w))].

This telescopes from the monic recurrence. On all M grid nodes, the matrix C/M has nonzero eigenvalues M/σ_j² by discrete Fourier orthogonality. Restrict first to a fixed small neighborhood of −1. Write z=−exp(ix). In the off-arc formula the logarithmic potential contributes modulus exp(MU(π+x)), with phase linear in x of slope K/2, by symmetry of paired nodes in the equilibrium integral. Remove that phase by diagonal conjugation. The residual monic factor is

    F(x)=(γ+γ^−1)/2=cosh(l(x)/2+i b/4),
    l(x)=atanh((s/r) tan(x/2)),  γ=((z−exp(−ib))/(z−exp(ib)))^(1/4)

with γ=1 at infinity. The reversed factor is its conjugate up to a constant phase. Dividing the difference in the kernel cancels the zero at x=y. This also works for the analytic errors because the two factors are analytic locally after consistent continuation, satisfy the reversal identity on the real arc and hence the removable diagonal zero, and the off-arc uniform estimate gives convergence of all fixed derivatives on a smaller neighborhood by Cauchy's formula.

Up to a separable phase and the exponential exp(M(U(π+x)+U(π+y)−2U₀)), the limiting kernel therefore is

    sinh((l(x)−l(y))/2)/(2 sin((x−y)/2))
    = H f(x) f(y)/(1−τ(x)τ(y)),
    H=s/(4r),   τ=tanh(l/2),   f=sec(x/2) cosh(l)/cosh(l/2).

In particular f(0)=1, τ'(0)=H. The formula follows using tanh l=(s/r)tan(x/2). By the Cauchy determinant, the d-point principal determinant of the limiting kernel divided by Δ(x)² tends to H^(d²) as the points approach zero. The same limit applies to the varying kernels because taking row and column divided differences removes both Vandermondes continuously under local analytic convergence.

The potential satisfies U(π+x)=Uπ−κ x²/2+O(x⁴) by differentiating the arcsine mixture. Outside any fixed neighborhood of the antipode, diagonal kernel values are exponentially smaller. For this estimate, interpolate from the rounded consecutive subset above using the actual numerator potential U(θ) in place of Uπ. Hadamard's determinant inequality controls all principal minors involving such nodes. Inside the neighborhood the bounded divided differences and the strict quadratic maximum give Gaussian domination. Summing ordered minors of C/M on the scale x=u/√M gives, with h=d(d−1)/2,

    e_d(C/M) ~ exp(2dMJ) H^(d²) M^(−d/2−h)
                · (√(π/κ)/(2π))^d (2κ)^(−h) ∏_{l=0}^{d−1} l!.

Here the mesh in u is 2π/√M, and the ordered integral is the Gaussian Vandermonde integral already evaluated. Adjacent symmetric sums have e_{d−1}e_{d+1}/e_d²=O(1/M), so the same product comparison as in the fixed-excess case applies. Taking successive ratios and converting M/σ_d² yields the prediction.

### Checks against the original Gram matrix

The higher-index computation extends the residual certificate using exact integer Gram contractions through the sixth trace power. For M=240,K=60,L=121 the ratios to the prediction lie in [0.99276524,0.99333239], [0.97247589,0.97419065], [0.93358168,0.93643637] for d=1,2,3. The two comparisons use nine and twelve rectangles respectively, all with odd L. The finite enclosures certify those ratios independently of the imported asymptotic statements. The following continuation treats even L. The transition to growing sublinear excess remains open.

## Unequal rectangles with even row count under the same monic inputs

The parity assumption in the external arc formulas can be removed from the target matrix by adding one row. The following argument retains the same monic inputs as the odd case. Write β for the odd base fraction and add the next exterior grid point at angle πβ+π/M. The band endpoint b stays a fixed distance inside the observation arc for interior α,β.

**Continuing to the next node.** The exterior monic approximation is needed right up to that moving point. A compact-subset estimate alone would not justify this. In a fixed small disk about the limiting positive endpoint, replace the saturated outer part of exp(Mg) by the exact product of z−z_j over its grid cells. Here g denotes the complex logarithmic potential for μ, with real part U on the circle. Choose the inner cutoff on a cell edge strictly within the saturated region but outside the disk. Leave the potential integral for all other cells and the nonsaturated region unchanged. Call the resulting analytic factor D(z). On compact sets away from the saturation segment, D/exp(Mg)=1+O(1/M) by midpoint summation. The same comparison works for the reversed factor with the constant phase chosen by real symmetry.

The quotient p_K/D has simple poles at the saturated nodes in the disk. Its residues are exponentially small because the monic test polynomial on the rounded K-node set gives h_K≤exp(2MU₀+O(log M)) by the plateau argument, so each observation value is at most exp(MU₀+O(log M)). Meanwhile the modulus of D' there is exp(MU(node)+O(log M)) by log truncation and deletion of that node. The saturation gap U−U₀ is bounded below on a slightly enlarged disk along the arc. Subtract these principal parts. The resulting function is polynomially bounded in M throughout the disk. To see the bound on a boundary circle, adjust its radius by O(1/M) so distances from the nodes are at least a constant over M. Interpolate p_K minus the monic product on the K rounded nodes there by Lagrange. The same truncated-log estimate for complex arguments (log distance restricted to an arc has boundedly many monotone pieces) bounds the numerator products by exp(M Re g(z)+O(log M)) and D from below on that scale. The anchor denominators cost at most exp(−MU₀+O(log M)) after inversion. Use the maximum principle inside. The reversed polynomial satisfies the identical estimates.

On all but an arbitrarily short arc of that circle around its crossing of the saturated segment, the difference from the analytic exterior factor F of the monic formula is O(1/M), with exponentially small subtractions. On the remaining part it is at most a fixed power of M. Apply the Poisson upper bound for log modulus to the difference on a smaller concentric disk. Choosing the exceptional arc short enough gives o(1) there, also for each fixed derivative by interior analyticity. At the new grid point and on a disk of radius a sufficiently small constant over M about it, the removed principal parts and their fixed derivatives are exponentially small. Thus the analytic amplitude used in the kernel calculation remains valid there with D replacing the scalar exponential. In particular the common scalar cancels in the normalized rank-one update. The argument uses the external O(1/M) approximation off the arc, with consistent local branches for the reversed polynomial.

**Kernel update.** With y equal to the added point the new kernel is C(z,w)−C(z,y)C(y,w)/(M+C(y,y)). Its diagonal at y before the update is exponentially larger than M by the same saturation gap and the positive limiting local kernel. In the previous Cauchy representation write u=τ(x), v=τ(x'), a=τ(πβ−π). Subtracting the normalized column at a from 1/(1−uv) multiplies the kernel by

    (u−a)/(1−au) · (v−a)/(1−av).

The analytic amplitude argument controls the cross kernel with one or both arguments at the new point, including its removable diagonal. Consequently the leading d-point determinant near the antipode is multiplied by a^(2d). The tail bound persists because the update decreases the kernel in positive semidefinite order. Each small singular value gains the factor 1/|a|, and

    |a|=√((sin B−sin A)/(sin B+sin A))=exp(∂J/∂β).

That is exactly the factor from changing β to β+1/M in exp(−MJ), up to relative o(1). The smooth prefactor changes by 1+o(1). Thus the same prediction extends to even L under the stated inputs. There are 27 independent enclosures, including M=240,K=60,L=120 with first ratio [0.99278552,0.99333879].

### Diagnostic on the unequal-rectangle normalization

For monic degree K and mass 1/M at L observed nodes, h_K is the reciprocal of M times the last diagonal entry of the inverse unnormalized degree-through-K Gram. This follows from minimizing the quadratic form at fixed leading coefficient one. The residual method bounds this entry by the last diagonal of T†T with the same relative controls. Integrating log s(u) gives

    U₀=I((β+α)/2)−I((β−α)/2)+2 I((1−α)/2).

At M=480, K=120, L=241 the ratio h_K/[s exp(2MU₀)] lies in [0.9977220558,0.9977220559]. For K=160,L=321 it lies in [0.9984347016,0.9984347017]. The possible extra exp(ℓ) factor with ℓ=2MU₀/K would be [0.4753832851,0.4753832852] and [0.7270562316,0.7270562317], respectively. These measurements distinguish the normalizations numerically. The convention in (2.36) remains to be reconciled with these ratios. The prefactor calculation uses its own norm derivation.

## A million-by-million Fourier certificate

For the upper left 1,000,000 by 1,000,000 block of the unnormalized 2,000,000-point Fourier matrix the smallest singular value lies in

    [3.850681136838507631259802141027932152,
     3.850681136838507631259802141027932153] × 10^(−506487).

The result applies to any cyclic translate. Combined with the Schur comparison it is also the worst minimum for any million rows with the columns fixed consecutive. The finite calculation does not substitute an asymptotic prediction for the matrix. It reduces a trillion entries to moments for an **8 by 8 positive matrix** and explicitly pays both truncation errors.

### Positive kernel

Write M=4n,K=2n. In the exact A formula the two weights coincide and peak at j=n−1,n. Divide each by its maximum. At half-integer offsets ±(i+1/2), i=0,...,n−1, the normalized weight is w_i with

    w_0=1,   w_{i+1}/w_i=(1−tan((i+1)π/M))/(1+tan((i+1)π/M)).

With signed angles x_j=π(j−n+1/2)/M, the positive matrix after dephasing equals Z times the kernel w_j w_l sec(x_j−x_l), using the symmetric weight convention. Here Z=M/P_n^4 by the consecutive-entry formula. The kernel is symmetric and strictly positive entrywise, so its spectral norm λ is the positive Perron eigenvalue. Thus σ_min=√M/√(1+Z²λ²).

Keep i<T=10000 on each side. Each removed entry is bounded by M w_T (the smallest cosine is sin(π/M)≥2/M), hence spectral cost at most M² w_T. Reflection symmetry makes the leading vector even. On that subspace the kernel has the same action as

    w_j sec x_j · w_l sec x_l · Σ_{a≥0} (tan x_j tan x_l)^(2a),

by averaging opposite signs. This sum consists of positive semidefinite rank-one terms. Keep a=0..p−1 for p=8. With t_i=tan(π(i+1/2)/M), the nonzero eigenvalues of the truncation are those of the p by p Gram matrix

    H_ab=2 Σ_{i<T} w_i²(1+t_i²)t_i^(2a+2b).

The missing norm is at most its omitted trace 2Σ w_i²(1+t_i²)t_i^(4p)/(1−t_i⁴). Ratios (Hy)_j/y_j of any positive vector bracket the top eigenvalue by positive iteration bounds. Twelve iterations with normalization by floor(√(M/2)) suffice here. Every positive iterate gives a valid bracket. propagates both tangent progressions by angle addition and all finite bounds with outward rounding at 196 trits.

### Scalar normalization with explicit remainder

For f(x)=log(2sin πx), at n=M/4 use

    log P_n = M I(1/4) + log(2M sin(π/4))/2
            + Σ_{j=1}^5 B_{2j} f^(2j−1)(1/4) / ((2j)! M^(2j−1)) + R.

Split off log(2πx) as before. Stirling through order nine bounds its error by 691/(2730·12·11·n^11). For the smooth remainder g the Euler sine product gives |g^(10)|≤4·9!·(4/3)^10 on [0,1/4] by summing inverse tenth powers of distances to nonzero integers. The periodic Bernoulli factor divided by 10! is ≤4/6^10 by its absolutely convergent Fourier series. Multiply by length 1/4 and M^(−9) for the remaining error. The enclosure includes both errors. The integrated sine-product series at a=1/2 uses 64 terms with remainder ≤3/16^65. The final conversion computes log σ_min. For H=log(Zλ) the omitted half log(1+exp(−2H)) is bounded by one ternary grid unit after checking 2H>2·196.

For the large block, rescaling the projective iterates prevents loss of relative resolution. The pointwise trace estimate also improves small direct checks. Independent Gram residual comparisons at M=48,80,128 give a direct-to-reduced ratio in [0.99999999999799,1.00000000000201] at M=128.

The million-size ratio to the leading asymptotic lies in [0.999999541850944982667797682901500024,0.999999541850944982667797682901500025]. Subtracting 1−7π/(24M) and multiplying by M² gives [−0.505475282753498518692989,−0.505475282753498518692988]. This last interval is a finite residual and suggests a next coefficient.

## All orders for the smallest singular value at half size

For M even put t=π/M and divide σ_min by 2√2 M exp(−ME), E=2G/π. The resulting R has a rational Poincaré expansion

    R ~ 1 − 7t/24 − 59t²/1152 − 20111t³/414720 − 3066067t⁴/39813120 + … .

In particular the second coefficient in powers of 1/M is −59π²/1152 ≈−0.50547453095857. The twelve-term evaluation and the independent million-size enclosure agree through the 36 reported fractional digits.

### Recursion

In the square Gaussian calculation at half size set X=2√π u and Y=2√π v. After factoring out the leading Gaussian and conjugating by its unit vector, the normalized top eigenvalue is given to all algebraic orders by the integral kernel against standard Gaussian measure

    W(X) W(Y) sec(√t (X−Y)/2),       log W(X)=Σ_{j≥1} t^j L_j(X).

Here the secant is used as a **formal power series**. Its distant poles are never integrated. For l=0..floor((j+1)/2) put m=j+1−2l. Then

    L_j(X) = −2 Σ_l B_{2l}(1/2) tan^(2(l+m−1))(π/4) X^(2m)
                      / [(2l)! (2m)! 4^m].

The superscript on tan denotes differentiation. This is the midpoint Euler–Maclaurin series for the two sine products, with l=0 for the integral. In particular B_0=1 and B_{2l}(1/2)=(2^(1−2l)−1)B_{2l}. The log-secant term at order j is tan^(2j−1)(0) (X−Y)^(2j)/[4^j(2j)!].

Exponentiate to obtain kernel coefficients A_j, starting with A_0=1. Normalize the eigenfunction coefficients f_0=1, E f_j=0 for j>0. At order j form

    g_j(X)=Σ_{l=1}^j E_Y[A_l(X,Y) f_{j−l}(Y)],
    λ_j=E_X g_j,      f_j=g_j−Σ_{l=1}^j λ_l f_{j−l}.

The desired coefficients are those of the reciprocal of 1+Σλ_j t^j. The exponentially small distinction between √(1+Z²λ²) and Zλ has no algebraic coefficients. To justify any fixed truncation, use the same center box and tail bounds as in the square derivation, expanding Euler–Maclaurin and the analytic factors through that order. The Gaussian-weighted remainder is bounded by a fixed polynomial times the next power of t in norm. Shifted Gaussian sums for each polynomial coefficient agree with the integrals up to arbitrary inverse powers. Sampling the truncated eigenfunction times the leading Gaussian on the original grid therefore gives a vector of norm tending to one in the normalized grid metric and a residual of the next order. The leading rank-one limit separates this eigenvalue from all others.

### A factorial bound

The formal coefficients satisfy |[t^j]R|≤C^j j! for some constant C. Indeed a log-kernel monomial of degree 2m at order j has absolute coefficient ≤C₀^j q! for q=max(0,2l−2), by the Bernoulli generating function and Cauchy bounds on tan derivatives in fixed disks. Use q=0 for log secant. In each case m+q≤j+1. A product of h such monomials of total order n has Gaussian L² norm at most C₁^n (Σm)! ∏q!, by even Gaussian moments. Division by h! on exponentiation leaves at most C₂^n n!, since (n+h)!/h!≤4^n n! for h≤n. The number of compositions and monomial choices is at most exponential. Hence the kernel coefficients satisfy the factorial estimate in operator norm. For the normalized simple eigenvalue expand the resolvent on the circle of radius 1/2 around 1. The unperturbed norm bound is 2 and each order is a sum over compositions with factorial products ≤n!. Integrating gives the same bound for the spectral projection and its first spectral moment. Taking the ratio of their constant-vector matrix elements, then inverting the eigenvalue, preserves that bound by the same composition argument. This establishes positive convergence radius after division by j!, without specifying its exact value.

### Exact calculations and open large-order behavior

The direct bivariate recurrence gave 28 terms. An independent arrangement for 144 terms divides the eigenfunction by W, placing W² into the integration measure. It sets the value of the new eigenfunction at zero to one, uses only even powers, and stores coefficients at order j as integers after multiplying by 8^j(4j)!. Exact divisibility is checked in the weight recurrence. The resulting eigenvalue and inverse coefficients match the direct expansion through 28. All 144 nonconstant inverse coefficients are negative. The sign at arbitrary order remains open.

Let a_j be the coefficient in R. A candidate for the limiting j a_j/a_{j+1} is 4G=2πE≈3.66386238. At j=143 the ratio is about 3.63333. Successive extrapolations approach 3.6639 as numerical diagnostics. At j=144, −a_j(4G)^j/j! is about 3.82744. Forming the factorial quotient first reached the grid floor. Moving 4^j into the rational numerator resolves the quotient at the same 160 trits.

For even M=12,…,120, consider truncation near the smallest term. The calculation chooses n minimizing the magnitude of term n among available orders ≥2 with the lower π endpoint for ranking, then compares the sum through n−1 to an independent direct Perron enclosure. At M=120,n=139 the residual (R−partial) exp(2ME)/M lies in [−4.2964320048,−4.2964320047], with first omitted term in the same units [−0.9394866850,−0.9394866849]. Near −4 is natural from expanding the exact factor (1+1/(Zλ)²)^(−1/2), since (Zλ)^(−2)~8M exp(−2ME). Determining the truncation contribution on that scale remains open.

## Optimal placement of a fixed number of additional samples

Start with K consecutive samples of a signal on K consecutive Fourier modes of an M-point grid, 0<α=K/M<1 bounded away from the endpoints. Add p fixed extra sample rows, keeping the original unit-magnitude entries. Write V for the original square sampling matrix in this section, and σ_1≤σ_2≤… for its singular values.

**Placement rule.** Center the new rows opposite the middle of the observed band, at grid offsets √M times the p roots of the monic Hermite polynomial for Gaussian variance c/(4π), c=cot(πα/2). Round each to a nearest grid index. This gives

    σ_min(augmented)/σ_{p+1}(V) → 1.

No rank-p addition to the Gram matrix can exceed that ceiling, by intersecting its nullspace with the first p+1 singular directions. Thus the rule attains a gain asymptotic to (4M/π)^p/p! over the original minimum. Continuing the observed band at its endpoint instead gains only order M^(p/2). For p=2 the optimal offsets are ±√(Mc/(4π)). For p=3 use zero and ±√(3Mc/(4π)).

**Continuous placements.** For all sufficiently large blocks in the indicated regime, placing the p samples at suitable true zeros of the (p+1)st smallest Fourier singular mode attains the **exact** interlacing ceiling. The zeros have the same limiting scaled offsets. This assertion is asymptotic in its existence threshold. It does not specify a minimum finite M.

### Inverse trace and the design polynomial

Use the transpose convention from the compound calculation, so V^T is its square block, and A^T maps values on the K original rows to all r=M−K missing rows. Write D^T for the corresponding map to the p additional positions. Take the new positions at bounded scaled offsets z_i from the center (r−1)/2 of the missing band, with scale √M. They are distinct and initially may be taken separated on this scale. Put Q(v)=∏(v−z_i). If S is the new sampling matrix,

    M tr((S†S)^(−1)) = tr((I+DD†)^(−1)(I+AA†)).

This follows by factoring out V in both full and augmented Gram matrices, taking transposes and using cyclicity. The identity part contributes at most K. The other term is the coefficient of t in det(I+DD†+tAA†) divided by det(I+DD†).

As in the fixed-excess calculation, the dominant denominator terms are squared minors on all p anchors D, since now every anchor has bulk exponential weight. The dominant numerator uses all anchors plus one free missing-band column. Write h_j(c)=j!/(4πc)^j /√(2c) for the monic squared norm under exp(−2πc u²)du. In the ratio of the two sums:

* the additional column and row give (exp(ME)/(2M))² and one √M mesh factor for each.
* the p new row differences and p new column differences give (π²/M)^(2p) after squaring.
* the ordered row integrals give Z_{p+1}(c)/Z_p(c)=h_p(c).
* all anchor weights and anchor differences cancel, and the free-column integral is ∫Q(v)² exp(−2πv²/c)dv.

Hence

    tr((S†S)^(−1)) ~ exp(2ME)/(4M²) (π²/M)^(2p)
                         · h_p(c) ∫Q(v)² exp(−2πv²/c)dv.

The Gaussian tail argument for the square minors applies unchanged. The formula also holds when rounded offsets merge on the scaled axis with separation at least a fixed inverse power of M. For these offsets, factor out the exact anchor differences before passing to the limit. Anchors lost from a minor cost an exponential versus at most polynomial gains. The continuous version follows directly by trigonometric Lagrange interpolation. In centered frequencies the value at any missing coordinate y (in grid units measured from the first original sample) uses weights

    ∏_{l≠j, 0≤l<K} sin(π(y−l)/M)/sin(π(j−l)/M).

These are real by the sine product and give the exact trigonometric interpolant after removing the common carrier. In the missing band their signs depend only on j. Up to the column factor ∏_{l=0}^{K−1} sin(π(y−l)/M) and the original node weights the matrix is cosecant, so the identical sine-minor formula applies by the Cauchy determinant. At the antipodal center those column factors are within bounded ratios of the nearest discrete factors because the derivative of their log vanishes at the center by symmetry and the second derivative is O(1/M) throughout bounded scaled offsets. They cancel from the anchored ratio.

Among monic Q the unique minimizer of the integral is the monic Hermite polynomial by orthogonality. Its norm is h_p(1/c), and h_p(c)h_p(1/c)=(p!)²/[2(4π)^(2p)]. Thus the trace is asymptotic to 1/σ_{p+1}² by the square result. As it bounds the largest inverse eigenvalue from above, interlacing proves the grid placement claim.

### Why true zeros attain equality

The square compound convergence gives more than singular values. On the missing band the normalized exterior product of the first d left singular vectors of the interpolation map A^T (ordered by decreasing amplification) converges up to sign in Euclidean norm to the normalized sampled vector

    Δ(v) exp(−π Σv²/c).

Indeed the normalized compound is a rank-one matrix plus a perturbation tending to zero in operator norm, and the signs in its missing-band coordinate are constant after the centered real interpolation convention. In wedge notation the displayed vector spans the exterior power of the first d sampled Gaussian-weighted monomials. Inner product of two unit decomposable wedges is a determinant of overlaps. If its absolute value tends to one, every overlap singular value tends to one, so the orthogonal projectors converge. Subtracting the d−1 projector from the d projector gives convergence, up to sign, of direction d to the sampled monic degree d−1 Hermite polynomial times exp(−πv²/c), normalized. The sampled Gram moments converge to the continuous moments by Gaussian summation.

If V f=σ_d u for a unit right singular mode f, then u is the corresponding eigenvector of (A^T)† A^T by full-grid orthogonality. Hence its missing values σ_d A^T u point in the direction just described. The interpolation weights and the observed-space Gram are real in the centered convention, and the eigenvalue is simple for large M by the distinct asymptotic scales. We can choose the entire interpolant real on the arc. Take d=p+1. On fixed intervals immediately to either side of each simple Hermite root the limiting vector has strictly positive squared mass and opposite signs. Norm convergence forces at least one sampled value of the correct sign in each interval. By continuity there is a real zero between them, and shrinking the intervals along a diagonal sequence gives p zeros with offsets converging to the respective roots. The argument is uniform along compact aspect ranges by subsequences.

At these points the augmented Gram preserves the eigenvalue σ_{p+1}² exactly. The inverse trace asymptotic just derived leaves o(1/σ_{p+1}²) for all other inverse eigenvalues combined. For sufficiently large M none can be as large as the preserved inverse eigenvalue. This establishes exact optimality for freely placed samples.

### Finite design comparison

For M=384,K=192,p=3 the three nearest grid positions have missing-band indices 86,96,105. The minimum divided by the leading expression for σ_4 is in [0.96917389,0.96923271], versus [0.61335315,0.61338852] for adjacent center samples 94,95,96. These are ratios to a common leading formula. The calculation uses the full finite rank-update spectrum via trace bounds and interval solves, and compares to center placements independently of the placement asymptotic.

The complete sweep uses M=96,192,384,768 with K=M/2 or 2M/3 and p=1,2,3. For M=768,K=384 and p=3 the rounded design attained [0.98455325,0.98456791] of the leading ceiling versus [0.62284042,0.62284947] for three adjacent center samples.

**Finite placement comparison.** For p=3 and K=M/2, each bracket encloses the minimum singular value divided by the leading prediction for the fourth singular value of the original square. Indices count from zero within the missing band.

    M     Rounded roots    Hermite placement            Central placement
    96    19,24,28         [0.87334438, 0.87432614]     [0.55893266, 0.55943138]
    192   41,48,54         [0.93547361, 0.93571733]     [0.59474876, 0.59488411]
    384   86,96,105        [0.96917389, 0.96923271]     [0.61335315, 0.61338852]
    768   178,192,205      [0.98455325, 0.98456791]     [0.62284042, 0.62284947]

### Exact finite placement check

For M twice an odd K, a single extra grid sample at the center of the missing band leaves the entire odd sector unchanged. This supplies a direct way to certify that the finite interlacing ceiling is reached. Use the positive symmetric A=Z a from the half-size calculation. Let v be the middle column of a and u the difference of its two neighbors. The largest squared inverse singular value times M/Z² after adding the center row is the largest generalized eigenvalue of

    (aa†+I/Z², I+Z²vv†).

On the even sector its upper bound is the generalized trace, computed with the rank-one inverse. On the odd sector a lower bound is the ordinary Rayleigh quotient at u. If the even upper bound is smaller, the updated maximum is the original odd maximum. The original top direction was even and simple by positivity. Interlacing then establishes equality with the second original inverse value.

At 200 trits this certifies **exact optimality** at M=10,14,18,22,26,30,34,50,66,98,130,194,258. At M=6 the trace bound is too large by a factor 1.5. In that case the original centered Gram has diagonal 3, first off-diagonals 2, corners 0, giving eigenvalues 3−2√2,3,3+2√2. Adding the antipode vector (−1,1,−1) yields diagonal 4 and every off-diagonal 1, with eigenvalues 3,3,6. The new minimum is again the original second value.

## How accurately must the extra samples be placed?

For the square starting problem define v=c/(4π), w(x)=exp(−x²/(2v)), and let P be the monic degree-p Hermite polynomial for w with roots ξ_i. Write h_p=∫P²w, Q(x)=∏(x−z_i) for the proposed scaled locations. For bounded positions separated by at least an inverse power of M,

    σ_min(augmented)/σ_{p+1}(V) = √(h_p/∫Q²w) + O(1/M).

In particular p adjacent center samples have limit √(p!/(2p−1)!!). The local efficiency loss for z_i=ξ_i+δ_i is

    1 − √(h_p/∫Q²w) = Σ δ_i²/(2v) + O(||δ||³).

Each sample has the same second-order weight. For bounded physical errors e_i in grid steps from the ideal Hermite rule, including rounding, the sharper finite expansion is

    1 − σ_min(augmented)/σ_{p+1}(V)
         = [2π/(cM)] Σ e_i² + O(M^(−3/2)).

Here is the additional control needed beyond the inverse trace. In the generalized eigenvalue representation, with R=I+DD†, the identity part R^(−1) has bounded norm. For the large part R^(−1/2) AA† R^(−1/2), e_d is again the ratio of the d-free-column coefficient to the all-anchor denominator. In the bulk placement setting its leading form is

    [exp(ME)/(2M)]^(2d) M^d (π²/M)^(2pd+d(d−1))
       · Z_{p+d}(c)/Z_p(c)
       · ∫_{ordered} Δ(y)² ∏_{i=1}^d [ Q(y_i)² w(y_i) ] dy.

This uses exactly the same sine products as the inverse trace, now with d extra rows and d free columns. At d=2 the ratio e_2/e_1² is O(M^(−2)). The largest eigenvalue lies between e_1−2e_2/e_1 and e_1. The bounded part affects relative errors exponentially little. Hence the trace estimate gives the actual minimum through first relative order.

For z near the distinct Hermite roots the ratio has the form F(z)+C(z)/M+O(M^(−2)) with F=√(h_p/∫Q²w) and C smooth. Indeed, divide out all anchor-only weights and pair differences before expanding. The remaining sine differences divided by their arguments, cross cosines and centered free weights all have expansions in integer powers of 1/M with polynomial coefficients in the scaled coordinates. The same Gaussian tail and summation estimates apply uniformly in bounded z, with anchor rows bounded away from collision here. Thus the first correction is smooth, with bounded derivatives on these neighborhoods. At each fixed limiting aspect ratio, interlacing implies C(ξ)≤0. Exact continuous optimizers approach ξ, so 1=F(z_M)+C(z_M)/M+O(M^(−2)) with F≤1 implies C(ξ)≥0 by continuity. It follows that C(ξ)=0 throughout the interior.

Finally ∫Q²w=h_p+∫(Q−P)²w. The first variation of Q is −Σδ_i P(x)/(x−ξ_i). These basis polynomials are mutually orthogonal because a mixed product contains P times a polynomial of degree p−2. Put D_i=P(x)/(x−ξ_i). The difference P'−D_i vanishes at ξ_i, so D_i(P'−D_i) is P times a polynomial of degree below p. Thus the squared norm of D_i equals its pairing with P'. The pairing equals p h_{p−1} by P'=pP_{p−1} and monicity. This yields the two loss formulas on setting δ_i=e_i/√M. Nearest-grid rounding is therefore optimal to the displayed order among bounded placement errors.

### First displacement of the optimal continuous samples

The same calculation gives the next term in the scaled locations of the continuous optimizers constructed above. Put b₄=−π³(1+c^(−2))/(3c). Then

    z_i = ξ_i + v ξ_i [(2p+1)π²/3 + b₄(ξ_i²+(2p+1)v)]/M + o(1/M).

To derive it, write the inverse trace as its z-dependent leading term times 1+R(z)/M+O(M^(−2)). The z-dependent part of R, up to a constant, is

    (2π²/3) Σ z_i² +
    E_Q[ b₄ y⁴ + π²(1+2p/3)y² + (2π²/3)y Σ z_i ],

where E_Q uses density proportional to Q²w. Indeed the free-column weight squared supplies the quartic. Cross denominators contribute π² times the sum of squared row-column differences, subtracting the p anchored denominator rows in the trace ratio. Symmetry kills linear row means. The p free-to-anchor column differences contribute −(π²/3)Σ(y−z_i)². Anchor-only factors cancel. At ξ the derivative of E_Q on a fixed test polynomial f is −2 E_P[(f(y)−f(ξ_i))/(y−ξ_i)], since P is orthogonal to P/(y−ξ_i). Use E_P y²=(2p+1)v by the monic Gaussian recurrence and E_P y=Σξ_i=0. Thus

    ∂_i R(ξ)=−2ξ_i[(2p+1)π²/3+b₄(ξ_i²+(2p+1)v)].

For rigor, extend the smooth expansion of the ratio one order further. If T=e_1 and λ is the largest eigenvalue of the large part, T−λ=O(T/M²), so e_2=λ(T−λ)+O(T²/M⁴), giving λ=T−e_2/T+O(T/M⁴). Thus the second-order coefficient exists and is continuous by the same minor expansions. The square comparison value likewise has a second-order coefficient obtained by projecting the leading rank-one compound onto its simple singular direction and expanding the isolated spectral projector by the resolvent series through order two. All required polynomial Gaussian sums have errors smaller than any fixed inverse power. In the ratio F+C/M+O(M^(−2)), the Hessian of F at ξ is −I/v and the gradient of C is −∇R(ξ)/2. Exact equality for the chosen continuous optimizer and C(ξ)=0 first force z−ξ=O(1/M) by the quadratic loss. Comparing all trial positions ξ+h/M through second order then forces M(z−ξ) to approach the unique maximizer of −|h|²/(2v)+h·∇C(ξ). This yields the stated displacement without differentiating any remainder estimate.

## Scope of the sampling laws

The square comparison concerns every leading product of inverse singular values. The macroscopic rectangular comparison is an exponential-rate statement. It does not need the conditional monic prefactor. The certified half-size calculation uses finite positive moments and explicit tails. The Hermite placement theorem instead exploits the shape of a fixed number of near-null modes. Its fixed-p hypothesis keeps the limiting polynomial degree fixed. Allowing p to grow with the block size would require uniform control of that degree and of the separation of the scaled roots.
