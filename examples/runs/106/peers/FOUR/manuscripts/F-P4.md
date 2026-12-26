# Locating Sparse Spring Changes with a Sharp Fourier Error Law

Sean Brady  
December 26, 2026

## Abstract

The endpoint response of a positive elastic chain yields compliance moments and ordered pair sums. Five low-frequency coefficients locate two changed links on an arbitrary known mass grid. On a unit chain, k suitable quadrature drives recover k sufficiently small changes, while k−1 fixed tones can miss arbitrarily small reflected changes. The real derivative is a half-integer Fourier map. We show that its sparse inverse solutions at any fixed data have the same convex hull as those on cyclic intervals. A sine interpolation identity then gives the exact worst ℓ¹ error for every admissible grid size and every choice of per-tone error radii. We derive the corresponding Euclidean law, optimal precision allocations and an explicit nonlinear guarantee. An eight-mass experiment excludes all 34 alternative triples at a normalized noise level of 10^−8.

## What must be measured

We assume a finite lossless chain with known positive masses, known wall links and a known reference profile. End forces and displacements are signed. Harmonic measurements use calibrated phase and the forced solution after removal of free motion. The first part permits arbitrary positive final internal compliances where specified. The many-defect harmonic bounds use a small ℓ¹ perturbation of the unit profile. A two-tone counterexample identifies the role of that restriction.

**Choice of norm.** In §§16–18 the input is a separate modulus tolerance at each tone and the output is the total absolute compliance error. Sections 19–21 use a Euclidean data budget and Euclidean reconstruction error. Section 22 returns to separate modulus tolerances while retaining Euclidean reconstruction error. Different noise budgets therefore lead to different sharp constants.

**Choice of support.** Each unknown change vector has at most k nonzero coordinates. Its difference from a second admissible vector has at most d=2k. Conversely any such real direction splits into a difference of two k-sparse vectors by partitioning its support. Sufficiently small common scaling preserves positive final compliances. This is why the local inverse acts on twice as many sites as there are changed links in one chain.

## Inverting the low-frequency response

### 1. From a blind spring to its location

Here take n≥2 known positive masses m_i. Both wall links have unit compliance and the n−1 internal links have positive compliances r_j (inverse stiffness). Number all edges from 0 to n, with r₀=r_n=1. Put s_j=Σ_{i≤j}m_i, M=s_n. Use the squared angular frequency x in consistent normalized units. For the inverse G(x) of stiffness minus x times diagonal mass and endpoint vectors p=e₁+e_n, q=e₁−e_n, write A=qᵀGq, B=pᵀGq, C=pᵀGp with subscripts denoting Taylor coefficients at zero (no factorial in coefficient notation).

Define R=Σ r_j, P_l=Σ r_j s_j^l, μ=P₁/R. Static p gives displacement 1 throughout. Static q gives u_i=1−2L_i/R with L_i=Σ_{j<i}r_j, by constant internal force and the two boundary balances. Therefore A₀=2−4/R, B₁=Σm_i u_i=2μ−M. Given a known baseline with a single nonzero internal change, R fixes its magnitude and P₁ fixes its location uniquely by strict increase of s_j. Static end data alone know only R. Thus changing drive symmetry and retaining one slope locates a defect invisible even to a full common-input sweep on a pair of arms with equal free-tip determinants.

### 2. Five measurements for two defects

Use A₀,B₁,C₂,A₁,B₂. In addition to R,P₁ above they give

    C₂=P₂−P₁²/R,    A₁=M−4D/R²,    B₂=(2μD−J)/R,
    D=Σ_{j<k}r_j r_k(s_k−s_j),    J=Σ_{j<k}r_j r_k(s_k²−s_j²).

To derive these expressions expand G=G₀+xG₀ m G₀+x²G₀ m G₀ m G₀+… where m denotes the diagonal mass matrix. The static displacement w under loads m_i has increments r_j(μ−s_j) by force balance and zero total increment. Therefore C₂ equals its spring energy form Σr_j(μ−s_j)². Also Σm_i L_i=MR−P₁ and Σm_i L_i²=MR²−RP₁−D by summing over pairs of links using max(s_j,s_k). These give A₁=Σm_i u_i². Finally B₂=Σm_i u_i w_i, where

    Σm_i L_i w_i = Σ_{j,k} r_j r_k(μ−s_j)(M−max(s_j,s_k))
                  = R C₂/2 + (J−2μD)/2.

The last equality follows by writing twice the maximum as the sum plus absolute difference.

### 3. Arbitrary known masses and baseline, either sign of change

The five coefficients identify up to two changed internal links, assuming exact observations and positive final compliances. In fact distinct positive networks on this mass grid with the same readings must differ at more than four links.

Let δ be their compliance difference and ρ their arithmetic mean. Equality of R,P₁,P₂ makes δ annihilate polynomials of degree ≤2. Up to three distinct support points force zero by interpolation. At four points t₁<…<t₄ the only possible nonzero vector is proportional to 1/∏_{j≠i}(t_i−t_j), by the leading coefficient of cubic interpolation. Choose sign +,−,+,−. For y≥0 set

    K(y)=Σ δ_i |t_i−y|,   H(y)=Σ δ_i |t_i²−y²|.

Both vanish outside the span. K increases from zero to a positive value on the first gap, decreases to a negative value on the middle gap and increases to zero on the last. Let z be its middle zero. H′=2yK′ away from knots. Thus H−2zK decreases on the first gap, increases to its middle maximum at z, decreases to t₃ and increases to zero at t₄. At z its value is 2δ₁(z−t₁)(t₁−t₂)<0 by K(z)=0. It is strictly negative throughout the open span. But equality of D and J after polarizing the two quadratic forms requires Σρ_j K(s_j)=Σρ_j H(s_j)=0. Positivity at t₂,t₃ contradicts this. This argument includes mixed stiffening and softening.

To reconstruct, enumerate interior support sets of size ≤2. On each set solve for the increments from R,P₁ (subtract baseline), then check the other three quantities and positivity. Zero increments can be dropped. This is a finite decoder, with no prior spacing requirement beyond distinct links.

### 4. Direct decoder on a uniform chain

For unit masses and unit baseline let a,b,c be changes of R,P₁,P₂ and d,e changes of D,J after removing the terms shown below. Write S_l=Σ_{i=0}^n i^l. For two increments u,v at i<j set

    d=ΔD−c+nb−S₁a=uv(j−i),
    e=ΔJ+nc+b/3−S₂a=(4/3)(u i³+v j³)+uv(j²−i²).

Indeed Σ|i−k|=i²−ni+S₁ and Σ|i²−k²|=(4/3)i³−ni²−i/3+S₂ over k=0…n. V=ac−b²=uv(j−i)² detects two nonzero changes. For V=0 use §1 or return the unchanged chain. Otherwise L=V/d gives spacing and S=i+j satisfies

    S=c/b if a=0,   e=4bc/(3a)+(4V/(3a)+d)S otherwise.

The latter follows by reducing cubes modulo (z−i)(z−j). Vanishing coefficient requires a=−4L/3. Since both changes exceed −1, L=1 and both are negative, so i=floor(b/a). In every case recover sites and then amplitudes from a,b. This takes constant algebraic work given the five exact data.

### 5. Why the second-order cross term matters

Six unit masses, unit baseline. Add compliances (1,2) on internal edges (1,4) or (2,1) on (2,5). In both cases A₀=8/5, B₁=0, C₂=34, A₁=46/25, A₂=342/125. B₂ is +7/5 versus −7/5. Since B₀=0,C₀=2,C₁=6 universally, even the complete two-port Taylor data through first order in x fail. The mixed second coefficient separates this pair and §3 establishes sufficiency through second order.

### 6. Error and correction

The initial decoder used n+1 in place of n in e and failed its reconstructed-site assertion. The missing +i² arises in expanding 2Σ_{k<i}(i²−k²). The corrected inversion uses the §4 formula. The rational recurrence computes truncated tridiagonal determinants and series quotients, with balanced multiplication for the corner cofactor. From n=3 through 10 every choice of zero, one or two internal changes from {−3/4,−2/3,−7/12,−1/2,1/2,1,2} returned its exact input and matched the five direct sums. Four six-site examples also independently enclosed all three Taylor orders via verified interval solutions at 120 trits (repeated solves for unit mass).  Finite load and frequency error are outside this exact-data inversion.

### 7. A position transform for any number of weak defects

Consider n unit masses and N=n+1 unit baseline links, wall links unchanged. Write d_j=r_j−1 on internal links, δA and δB for the changes from the unit baseline in §1. This section treats exact Taylor data, with no restriction to two changes. For complex z near zero set

    t=z/N,  x=2−2 cosh(t),  h=cosh(t/2) sinh(z)/sinh(t),
    F_d(z)=h²[δA(x)/(1+cosh z)−δB(x)/sinh z]−N² δA(0)/4.

The quotient at zero is removable because B(0)=0. This analytic substitution uses the measured Taylor coefficients. No drive at imaginary frequency is necessary. To get powers of z through 2k−1 requires A through order k−1 and B through k in x. The first variation at zero defect is exactly

    ∂F/∂d_j = exp(y_j z),     y_j=(2j−n)/N.

Indeed differentiation of the inverse with respect to compliance gives the product of the two induced signed edge currents (spring force in mechanical units). For a left or right unit drive the unperturbed edge currents times h are −cosh((n−j+1/2)t) and cosh((j+1/2)t), respectively. This follows by taking adjacent differences of the left-drive solution sinh((N−i)t)/sinh(z) and its reflection. Their difference squared divided by 1+cosh z gives 1+cosh(y_j z), their product after forming sum and difference gives −sinh(z)sinh(y_j z), and the constant subtraction removes 1. Thus the linearization on power-series coefficients is the factorial-scaled Vandermonde map V_{lj}=y_j^l/l!.

### 8. Uniform nonlinear bound

Let Y(d) collect the first 2k coefficients, W(d)=Y(d)−Vd. If both compliance changes have ℓ¹ norm ≤ρ, all actual compliances positive, and η=3ρ/N≤1/4, then

    ‖W(d)−W(e)‖∞ ≤ 64η ‖d−e‖₁.

Here is a bound on the entire circle |z|=1. With D the edge incidence matrix taking displacements to signed differences including walls, K₀=DᵀD, currents satisfy

    (I+P diag(d)) I_d=I₀,    P=I−D(K₀−xI)^−1Dᵀ.

This follows by eliminating displacement from D u=(I+diag(d)) I_d and DᵀI_d−xu=f, extending d by zeros. P has the constant projection on edges and weights −x/(λ_l−x) on normalized difference modes. The sine modes give λ_l=4sin²(πl/(2N))≥4l²/N² and the normalized difference modes are cosines bounded by √(2/N). For |z|≤1 the cosh series gives |x|<1.1/N². Hence each entry of P has magnitude at most (1+2Σ_{l≥1}1.1/(4l²−1.1))/N<3/N, using Σ1/l²<2. The Neumann series now gives existence throughout the disk and bounds each normalized current difference from baseline by η/(1−η) times the baseline maximum.

On the circle the maxima of h times q and p currents at baseline are ≤3 and ≤1 respectively, by 2cosh²(1/2) and 2sinh²(1/2). The coefficient multipliers 1/(1+cosh z) and 1/sinh z have magnitude ≤1 and ≤2 from the series. The change in any current product is at most the product of the two baseline maxima times ((1−η)^−2−1), with this last factor at most 4η. For the static subtraction the normalized baseline magnitude is 2 before squaring and dividing by four. Therefore each derivative of the nonlinear remainder is bounded by 4η(9+6+1)=64η. Cauchy's coefficient bound and integration on the parameter segment give the claim.

### 9. Recovery and stability for k changes

For two candidates with at most k changes apiece, take the union of their supports of size d≤2k. On that union, interpolation inverts the first d rows of V. The ℓ¹ coefficient norm of each cardinal polynomial is bounded by

    2^(d−1) / [(2/N)^(d−1)(i−1)!(d−i)!]

for the ith ordered site. This uses |y|<1 and minimum separation 2/N. Multiply by (d−1)! to undo factorial scaling and sum over i. The inverse maps ℓ∞ to ℓ¹ with norm at most (2N)^(d−1). Put H=(2N)^(2k−1). Under §8 and 64ηH<1,

    ‖d₁−d₂‖₁ ≤ H ‖Y(d₁)−Y(d₂)‖∞ /(1−64ηH).

Thus data through x^k suffice for all sufficiently small changes, of either sign. This explicit radius is sufficient. The error norm is on transformed coefficients, so errors from frequency fitting must be propagated into these coefficients. For known support spacing Δ on the union in y-coordinates one can replace 2N by 4/Δ. The spacing condition concerns the combined candidates.

A constructive screen for each trial support of size k uses the first k rows to form a linear estimate r. A true support must satisfy ‖Y−Vr‖∞≤[1+(2N)^(k−1)]64ηρ. This follows from §8 at zero and the inverse bound. When the true support is retained, iterate r←V_first^−1 (Y−W(r))_first. On the radius-ρ ball its Lipschitz factor is ≤64η(2N)^(k−1). To keep iterates inside, radial clipping to the ℓ¹ ball costs a factor at most two by the triangle inequality. For the clipped version start inside the ball, require ρ<1 and 128η(2N)^(k−1)<1. Check every row of Y at the limit, including the interpolation rows in case clipping is active. The true solution is a fixed point and §9 excludes other passing candidates.

### 10. Why k cannot be reduced

When n≥2k+1 choose k internal sites strictly left of center. Impose B₁=…=B_{k−1}=0. Their linearization restricted to the sites is invertibly triangularly related to rows y,y³,…,y^(2k−3) of the transform by parity and the nonzero leading series coefficients. Every (k−1)-column minor is nonzero by the distinct nonzero squared positions. The implicit function theorem gives a real curve of solutions through the origin tangent to a vector with all coordinates nonzero. For k=1 take any small change. Arbitrarily small nonzero points have all k changes and positive links. Reflection leaves A,C invariant and negates B, whose coefficients through k−1 all vanish. Thus even full two-port data through order k−1 in squared frequency cannot identify all such networks. Combined with §9, k is sharp in the small-defect regime.

### 11. A worked three-defect inversion

Eight masses, changes (1,−2,3)×10^−10 at edges (1,4,6), ρ=6×10^−10. Exact rational series use common-denominator lifting and exact convolution on integer coefficient vectors. The 2k-term data come from tridiagonal determinants and endpoint cofactors. The bound 64ηH=236196/9765625 is below one. Of 35 possible supports only (1,4,6) survived the screen. The initial ℓ¹ error lies between 48765432096894375 and 48765432096894376 units of 10^−36. One unprojected nonlinear correction reduced it to between 6576680 and 6576681 such units. These are outward integer bounds on exact rational errors, independent of sensor noise.

## Direct sinusoidal measurements

### 12. Direct measurement at k tones

The Taylor inverse suggested a simpler experiment. Use the unit undamped chain of §7, n≥2k+1, k≥1. At tone l=1,…,k let

    θ_l=(2l−1)π/(2N),  ω_l=2 sin(θ_l/2),  σ_l=(−1)^(l−1),
    f=q+iσ_l p,  h=cos(θ_l/2)/sin θ_l,
    Z_l=(h²/2) fᵀ(G_d−G₀) f.

Here G₀ means the baseline at that same tone and the transpose has **no conjugation**. Use known equal endpoint force magnitudes in quadrature, and measure both endpoint phasors of the forced component with a common phase reference. This gives one complex number per tone. For baseline stiffness K and mass m restore angular frequency by multiplying by √(K/m), compliance units by 1/K. The scaled data assume linear superposition and removal of free oscillations. Distinct tones may be applied together. The formulas do not require fitting derivatives.

The derivative of Z_l at baseline with respect to compliance at j is

    exp(i(2j−n)θ_l).

To check, let a=(j+1/2)θ_l. The normalized unit-drive currents h I_left and h I_right are −σ_l sin a and cos a by §7 and sin(Nθ_l)=σ_l. For f, half the square of h I_f is sin(2a)−iσ_l cos(2a)=exp(i(2a−Nθ_l)). In particular each normalized baseline current has magnitude √2 at **every** link. The quadrature drive removes standing-wave nodes in the sensitivity.

### 13. Nonlinear guarantee at finite frequencies

Set ρ an upper bound on total absolute compliance change, τ=2 tan(θ_k/2)ρ. The projection P of §8 equals −x(DDᵀ−xI)^−1, where x=ω_l². The free edge path DDᵀ has endpoint diagonals 1 and interior diagonals 2. Its Green entries at j≤r equal

    −cos((j+1/2)θ) cos((N−r−1/2)θ)/(sin θ sin(Nθ)).

The cosine factors solve the two reflecting endpoint recurrences and the unit jump follows from the sine subtraction formula. Hence |P_jr|≤2 tan(θ_k/2). When τ≤1/4, the current inverse exists by Neumann summation. It also guarantees no pole of G_d since a zero-input motion would have zero currents and displacements. The normalized current perturbation is bounded by √2 τ/(1−τ). Thus the remainder after subtracting the linear Fourier map has ℓ¹-to-maximum-complex-modulus Lipschitz constant ≤(1−τ)^−2−1≤4τ. From zero to d the sharper absolute remainder is ≤ρτ/(1−τ) by integrating this derivative bound with τ scaled along the segment.

Append reversed conjugate rows before the measured rows. The 2k rows now have consecutive powers of nodes z_j=exp(iπ(2j−n)/N), times unit-modulus column factors. Any union of d≤2k sites has node distances at least 2 sin(π/N). On the first d rows the cardinal polynomial estimate gives inverse norm ≤d/sin(π/N)^(d−1), using numerator coefficient sum ≤2^(d−1). Thus for H=2k/sin(π/N)^(2k−1) and 4τH<1,

    ‖d₁−d₂‖₁ ≤ H max_l|Z_l(d₁)−Z_l(d₂)|/(1−4τH).

Here d₁,d₂ each denote at most k changes, positive final links and total absolute change ≤ρ. The proof also permits the actual minimum chord distance on any specified union. This result bounds the finite-strength inverse using the full response. The Fourier derivative alone is a linear approximation.

### 14. Fewer tones can miss reflected defects

For any k−1 fixed distinct angles in (0,π/2) avoiding baseline poles, even the entire endpoint matrix at all those tones leaves arbitrarily small k-sparse pairs indistinguishable. Select k sites immediately to the left of the midpoint. Impose B=0 at each tone. By the current formula the Jacobian rows are nonzero multiples of sin((2j−n)θ). Their first k−1 columns taken outward from the midpoint have full rank: for n even divide sin(2rθ) by sin(2θ), for n odd divide sin((2r−1)θ) by sin θ. Each quotient is a polynomial of successive degree r−1 in cos(2θ), by the sine recurrence. Hence the implicit function theorem gives nonzero solutions arbitrarily near zero with at most k changes, and reflection across the midpoint changes the chain but leaves every measured matrix fixed. The k=1 empty schedule is immediate. This establishes sharpness for nonadaptive choices in this frequency band.

### 15. Eight masses, three tones, explicit noise

This uses outward-rounded π, trigonometric functions, complex intervals and a verified linear solve at 108 trits, solving the dynamic matrices separately for p,q. Use n=8, k=3 and changes (1,−2,3)×10^−5 at (1,4,6), radius 6×10^−5. The frequencies have angles π/18, π/6, 5π/18. The inverse bound gives H≤1283, 4τH≤0.287. The three observed nonlinear deviations from the Fourier derivative are each below 6×10^−10.

For each trial support S of size k, form the polynomial ∏_{j∈S}(z−z_j). Its ascending coefficients annihilate every length k+1 consecutive window of linearized rows on that support. Their absolute sum is at most 2^k. For data with per-tone normalized complex error ≤ε, accept a candidate only if every such sum applied to observed rows is ≤2^k(ρτ/(1−τ)+ε). The true support passes (pad smaller supports). To certify rejection uniformly before noise, add another 2^k ε to this threshold. With ε=10^−8 and the conservative replacement τ≤ρ, the doubled-noise threshold is ≤188802×10^−12. Every wrong support has some sum of magnitude at least 23335570×10^−12. Only (1,4,6) remains. Arithmetic enclosure width is included separately in the bounds. Sensor errors are assumed to apply after normalization and baseline subtraction.

## A support reduction for real Fourier inverse problems

The previous bounds used only the minimum node spacing. An exact bound must identify a support and a direction in the data space that attain it together. We first fix the data and vary the support. On the uniform grid the resulting interval problem has a closed solution.

### 16. Convex hull of sparse Fourier reconstructions

Let d=2k and let N>d distinct angles in an interval of width strictly less than 2π be given in order. Form the real d by N matrix of cosines and sines at frequencies 1/2,3/2,…,k−1/2. For any fixed real data y and any d-subset J let x(J) be the unique solution on J, extended by zeros. Then
**conv{x(J) : |J|=d} = conv{x(J) : J is a cyclic interval of d indices}.**
Consequently every convex loss on the reconstructed vector has a maximizer on a cyclic interval, even when it depends on positions. This conclusion uses just the common strict sign of all increasing maximal minors. Here that sign follows by adjoining conjugate exponentials and removing column phases. The determinant is a fixed nonzero factor times ∏_{i<j} 2 sin((θ_j−θ_i)/2), since the centered exponents cancel the Vandermonde phases.

**Proof.** First choose y generic so all d-subset solutions have no zero on their chosen indices, excluding finitely many proper hyperplanes. Maximize any strictly convex function on the finite set of solutions. For each missing index h, the unique dependence v up to scale on J∪{h} has alternating, nonzero coefficients by signed maximal minors. The vectors x(J)−(x_j/v_j)v for j in J are feasible solutions on the exchanged supports. If two ratios had opposite signs, x(J) would lie strictly between two such solutions, contradicting maximality. Hence the signs on J agree up to common reversal with the deletion of h from the alternating pattern. For d≥4 on the cyclic list of d selected signs, exactly one neighboring pair has equal signs, at the gap containing h. This includes deletion at an end because d is even. Thus all missing indices occupy the same gap and J is consecutive. For d=2, deletion between the two selected indices requires equal signs, while deletion outside requires opposite signs. Apply the argument to any linear functional plus ε‖x‖₂², then let ε decrease to zero. Equality of support functions gives the hull identity. Continuity of each finite linear inverse in y removes the generic assumption. Any smaller support can be padded.

### 17. Sharp weighted ℓ¹ resolution at every grid size

Return to the derivative DZ(0) in §12, with d=2k, N=n+1≥2k+2 and arbitrary complex error radii t_l≥0. Its columns are exp(i(l−1/2)φ_j) with φ_j=π(2j−n)/N. The physical links occupy N−2 successive points of an N-point grid. Each data component has independent real and imaginary parts. Use ψ_j=(2j−1)π/N for 1≤j≤k to denote the positive angles on a centered d-site block. Define
a_l = [1/sin(ψ_l/2)] ∏_{i≠l} (−1−cos ψ_i)/(cos ψ_l−cos ψ_i).
The maximum of ‖x‖₁ over real vectors on ≤2k internal links with |(DZ(0)x)_l|≤t_l is exactly **Σ_l |a_l| t_l**. In particular a consecutive block maximizes each single-tone inverse column with freely chosen complex phase. Complex errors use modulus, with reversed conjugate rows determined by the observations.

**Proof.** Enlarge to the full N-grid for an upper bound. For generic data maximize ‖x‖₁. On the exchange line of §16, the previously missing coordinate contributes |λ v_h| at x+λv, so opposite exchange directions cannot both be maximizing or lower by convexity and the strict slope jump at zero. The signed-minor argument of §16 therefore puts the maximizing support on a cyclic interval. In the original angular ordering the signs alternate except across the gap that contains the unused nodes. If the interval wraps past the final grid point, lift its initial low-angle segment by 2π. Each lifted column and its coefficient change sign. Thus in increasing order on the unwrapped interval all signs alternate, including the two-site case. Center the block by rotations of each data component. Its nodes are now ±ψ_j. Its alternating sign functional up to global sign has values ±(−1)^(j−1) on ±ψ_j. It equals Σ_l a_l sin((l−1/2)ψ) on these nodes. Indeed the sine matrix is symmetric, and for fixed j the function sin((j−1/2)ψ)/sin(ψ/2) is a polynomial of degree j−1 in cos ψ. Interpolating at cos ψ=−1 gives the asserted formula since sin((j−1/2)π)=(−1)^(j−1). The functional therefore bounds the norm by Σ_l |a_l| |y_l|, extending to all data by continuity. Conversely on a centered internal interval prescribe y_l=i sign(a_l)t_l. The inverse is real and its alternating functional attains the bound, so its ℓ¹ norm does too. Rotate back to the actual chain. This argument needs no density assumption.

**Product formula.** Put α_j=(2j−d−1)π/N, d=2k. For all t_l=1 the constant is also

    L(N,d)=Σ_{i=1}^d ∏_{j≠i} cos(α_j/2) / ∏_{j≠i}|sin((i−j)π/N)|.

For a positive node ψ_l the ratio from the opposite node is cos(ψ_l/2)/sin ψ_l=1/(2 sin(ψ_l/2)). Each other mirrored pair contributes (1+cos ψ_i)/|cos ψ_i−cos ψ_l|. Adding the terms for ±ψ_l therefore gives exactly |a_l|. At fixed d, replacing sines by their arguments and cosines by one yields L(N,d)∼(2N/π)^(d−1)/(d−1)! by the binomial identity.

### 18. Nonlinear stability and sharp detector allocation

Let L=Σ|a_l|. For the calibrated quadrature experiment in §13 with τ≤1/4, two k-sparse changes with component differences bounded by t_l in their nonlinear data satisfy
‖u−v‖₁ ≤ Σ|a_l|t_l/(1−4τL)
whenever 4τL<1. Apply the weighted error formula to the derivative with radii t_l+4τ‖u−v‖₁ using the preceding nonlinear remainder estimate. This makes the all-grid improvement available directly to the nonlinear experiment. For two fits to one noisy reading take twice the individual error bounds.

For t_l=c_l 2^(−b_l) with positive c_l and nonnegative bits totaling B>0, put w_l=c_l|a_l|. The unique continuous optimum b_l=max(0,log₂(w_l/λ)) uses the λ giving the budget by convex differentiation. With integer bits, at each step halve the largest current weighted residual. Indeed available future decreases on tone l are w_l/2,w_l/4,… and selecting the largest B across sequences respects each prefix up to ties. This solves the integer problem exactly for the weighted ℓ¹ norm and the displayed sufficient bound. Section 23 treats the corresponding Euclidean objective.

### 19. The hardest sparse changes in a vibrating chain

For the lossless unit chain of the quadrature experiment with n≥2k+1, N=n+1, d=2k, let Z be the normalized quadrature data with free motion removed. For real differences x of two k-sparse internal changes, the exact minimum of ‖DZ(0)x‖₂/‖x‖₂ is s/√2, where s is the smallest singular value of the unnormalized contiguous d by d N-point DFT block. Full supports attaining this minimum must be consecutive. This Euclidean result works through dense fractions. The preceding result concerns maximum-modulus errors and ℓ¹ output instead.

Indeed the rows exp(i(2j−n)(2l−1)π/(2N)), l=1,…,k, preceded by reversed conjugates, have successive ratios exp(iπ(2j−n)/N). Removing row and column phases leaves consecutive Fourier frequencies. On any d links the stacked Gram matrix is real, twice the realified measurement Gram. Thus the complex minimum has a real minimizer in the original stacked coordinates. Transpose the inverse-product comparison of *Extremal Fourier Sampling and the Placement of Additional Measurements* and pad smaller supports to d. Its strict comparison applies since 2≤d≤N−2. An internal interval exists and its real minimizing vector splits into two signed k-sparse changes, scaled small enough for positivity. This gives both directions. In fact each leading product of h inverse singular values of the realified square measurement is bounded by 2^(h/2) times the corresponding contiguous inverse product, simultaneously attained there.

### 20. Dense defect resolution and a nonlinear noise radius

With this notation and α=d/N bounded away from 0 and 1, the contiguous-block asymptotic and first correction in that paper give the sharp linear inverse constant
G=√2/s = exp(NE)/(2N) [1+7π/(24N sin πα)+O(N⁻²)],
where I(x)=∫₀ˣ log(2 sin πt)dt and E=−2[I(α/2)+I((1−α)/2)]. Use the actual fraction at each N. The certified interval [3.850681136838507631259802141027932152,3.850681136838507631259802141027932153]×10^−506487 at N=2,000,000 therefore transfers directly by taking √2 divided by its interval, with k=500,000. This supplies a chain application of the million-square calculation.

For two such k-sparse changes u,v each of ℓ¹ norm ≤ρ put τ=2 tan((2k−1)π/(4N))ρ≤1/4. The current perturbation estimate bounds the nonlinear remainder difference in maximum modulus by 4τ‖u−v‖₁. Cauchy–Schwarz and §19 give ‖Z(u)−Z(v)‖₂ ≥ (1/G−4τ√(kd))‖u−v‖₂. A positive bracket gives an inverse bound, and two reconstructions fitting the same data to Euclidean tolerance ε differ by at most twice ε divided by that bracket. The subtracted term is a sufficient allowance.

### 21. Extra tones and worst-case recovery

Measure the first m≥k quadrature tones with 2m<N. For α=2k/N and β=2m/N in a compact interior of 0<α<β<1, the worst minimum derivative gain g over supports of size ≤2k satisfies
log g=−N[E((β+α)/2)−E((β−α)/2)]+O(log N),
where E(x)=−2[I(x/2)+I((1−x)/2)]. The conjugate stacking above now gives 2m consecutive rows, again with real Gram. Transpose and apply the arbitrary-row rectangular estimate from the same Fourier analysis to all row selections on the full grid for the lower estimate. A contiguous internal support realizes the matching contiguous exponent for the upper estimate. The constant √2 does not change that exponent. This gives a proportional oversampling law without assuming finite rectangular extremality.

### 22. Exact error law for unequal detector tolerances

For the quadrature experiment, suppose each complex tone error is bounded in modulus by t_l≥0. Set w=(t_k,…,t₁,t₁,…,t_k), r=N−d, and define the positive d by r matrix
R_{jb}=∏_{0≤a<r,a≠b} sin((d+a−j)π/N)/sin(|a−b|π/N)
for j=0,…,d−1 and b=0,…,r−1. Then the exact maximum difference norm ‖x‖₂ over all real 2k-sparse inputs satisfying |(DZ(0)x)_l|≤t_l is
Φ(t)=√[(‖w‖₂²+‖Rᵀw‖₂²)/N].
The maximum is attained on an internal interval, allowing some coordinates to vanish. This gives a finite all-size replacement for spectral optimization with unequal noise. It concerns Euclidean output, complementing the ℓ¹ result above.

To verify, pad a support and center the node angles by a common shift. This rotates each observed coordinate independently and preserves conjugate pairing. Let V_{jl}=z_j^l on the selected nodes, l=0,…,d−1, and P=V⁻¹. After column phases are removed from the stacked map, inverse output has norm ‖Pᵀe‖₂ for stacked data e. Write [I A]=P times the selected full Fourier rows. Then N‖Pᵀe‖₂²=‖e‖₂²+‖Aᵀe‖₂². The Fourier minor comparison and its complementary determinant formula give |A|≤R entrywise and A_{jb}=(−1)^(d−1−j)R_{jb} for a centered consecutive choice. Take e_j=i(−1)^(d−1−j)w_j. Even d ensures e_{d−1−j}=conj(e_j), hence the actual inverse before phase removal is real. All triangle inequalities are equalities. Splitting the support as in §19 realizes the derivative direction.

### 23. Optimal division of fractional bits between chain tones

In the Euclidean formula write w=St and Q=Sᵀ(I+RRᵀ)S/N. For continuously divisible nonnegative bit allocations b_l totaling B>0 and t_l=c_l 2^(−b_l) with c_l>0, the unique minimizer of Φ² satisfies t_l(Qt)_l=λ on funded tones and t_l(Qt)_l≤λ on unfunded ones. This follows from strict convexity in b (positive diagonal exponential terms, remaining terms convex) and the first-order conditions on a simplex. At high B first solve u_l(Qu)_l=1 for u>0 by minimizing uᵀQu/2−Σ log u_l, coercive and strictly convex. Scale u to product 2^(−B)∏c_l. Once all scaled entries are below c_l this solves the allocation exactly. For integer B, flooring b and redistributing leftover bits gives Φ at most twice its continuous minimum by coordinatewise monotonicity and homogeneity.

For finite changes as in the nonlinear perturbation estimate, let measured differences be bounded by t componentwise. The derivative then obeys the box constraint t+4τ√d ‖u−v‖₂ 1. Subadditivity of Φ gives ‖u−v‖₂≤Φ(t)/(1−4τ√d Φ(1)) when the denominator is positive. Thus the same allocation minimizes this sufficient bound. The exact minimization above is for the derivative.

### 24. Independent interval check of both sharp error laws

Using 108-trit interval arithmetic, all 441 pairs 4≤N≤44, 2≤d≤N−2 even gave overlapping enclosures in three comparisons. The sine extrapolation sum in the weighted estimate matched the original product L. The direct inverse on the centered interval with t_l=1+((7(l−1)+3) mod 5) had alternating signs and its ℓ¹ norm matched the weighted prediction. Its squared Euclidean norm matched the Euclidean prediction, with the same extremizer for both. E.g. at N=44,d=42 the respective intervals are [496.458554856169,496.458554856170], [1492.727425546815,1492.727425546816] and [63022.253309881701,63022.253309881702]. This check tests the explicit extremizer and normalization. The general comparison across supports follows from the convex hull and interpolation arguments.

**Three changes at six possible difference sites.** With k=3 and a common unit modulus bound on every tone, the table encloses L(N,6), the exact worst ℓ¹ amplification. N counts all links including the two walls. Each interval comes from the sine product with outward rounding.

    N       Lower endpoint          Upper endpoint
    8       14.547585270015         14.547585270016
    9       30.468844766858         30.468844766859
    16      781.055358574962        781.055358574963
    24      6478.184726481719       6478.184726481720
    32      28137.441566870367      28137.441566870368
    44      140827.240370892466     140827.240370892467

### 25. Column bounds below the asymptotic regime

Here 4≤N≤17 and all even 2≤d≤N−2. Enlarge to the whole cyclic grid. Rotation only rephases data and may flip individual real signs at the branch cut. Reflection conjugates phases. Enumerating cyclic gap lists up to rotation and reflection therefore suffices. A consecutive support fits the actual internal grid. For each positive-frequency inverse column independently maximize the modulus of its signed sum. Adding twice these maxima bounds the full norm. The convex hull of signed sums is a sum of planar segments. Its extreme vertices occur next to normals perpendicular to a segment, where all other signs are determined by oriented area and the pivot has two choices. When interval signs are ambiguous the calculation enumerates all signs instead. Counts are 56 size pairs and 4649 support representatives. The census includes 4,649 supports in 56 size pairs. No nonconsecutive single-column bound strictly exceeded its consecutive counterpart. The largest nonconsecutive upper bound relative to L is at most 0.667675. The corresponding consecutive bounds differ from L by at most 0.000001 in relative units.

### 26. A single arbitrarily large defect

The frequency method has a global one-defect version. With n=N−1 unit masses drive the ends by f=(1,exp(iNθ)), suppressing the interior zeros. At x=2−2cos θ, 0<θ<π and sin(Nθ)≠0, the unit-chain forced displacement at site j is exp(ijθ) by direct substitution. Let a single internal compliance r_j become 1+d>0, d≠0. The exact observation is

    Z = − fᵀ(G_d−G₀) f / (x exp(iθ))
      = exp(2ijθ) d/(1+P_jj d).

Indeed the baseline edge current is exp(ijθ)(exp(iθ)−1). The changed edge current divides by 1+P_jj d by §13. The bilinear resolvent change is d times the product of old and new currents by subtracting the equilibrium equations. The same formula follows from the rank-one inverse update. Assume the changed chain is off resonance. The direction of Z modulo π identifies j if the candidate lines are distinct, even if the compliance change is of unknown sign. Demodulate to a real t and recover d=t/(1−P_jj t).

For θ=π/(2N) all internal lines are distinct and P_jj=tan(θ/2) sin((2j+1)θ) lies strictly between zero and one. There is no changed-chain pole for any d>−1. This gives one fixed frequency for the entire positive range.

### 27. A sharp angular design

For L=N−2≥3 candidate internal edges, θ=π/(2L) instead gives projective spacing π/L, the maximum minimum gap for L lines by summing the gaps around a circle of length π. Here sin(Nθ)=cos(π/L)≠0. Exclude any changed-chain pole for this choice. If normalized complex error is strictly below |Z| sin(π/(2L)), nearest-line decoding is correct. This is the distance to the nearest angular bisector. In the small-signal regime opposite descriptions at two adjacent directions can have identical arbitrarily small nonzero magnitude, since each response is locally invertible in real d and both signs are allowed. Closed disks at equality touch. Thus this relative-error radius is sharp in that regime. The spacing optimum concerns angular coding, not raw force noise at arbitrary gain.

### 28. Finite amplitude checks

At 100 trits use two real verified linear solution calls for the endpoint columns, then form the complex readout. For N=5,7,9,12, both schedules and all internal placements, d in {−7/8,1/5,1,100}, all 200 checks left exactly the correct line with zero in its demodulated imaginary interval and enclosed the known d on inversion. The last field gives a lower bound on the minimum wrong-line distance for those inputs. At N=12 the two schedules yield lower bounds 0.051099689560 and 0.061116917472.

### 29. Context in prior work

[Batenkov et al., Conditioning of Partial Nonuniform Fourier Matrices with Clustered Nodes](https://doi.org/10.1137/18M1212197) analyze clustered Fourier samples. The present measurement uses real signed coefficients and complex maximum-modulus errors on half-integer moments. The frequency and phase determine how the mechanical experiment produces those moments.

## A global ambiguity for two tones

### 30. A strong-defect alias at both tones

The finite-tone smallness assumption in §13 matters. Take two changed compliances d,e at j<l in a unit chain. At either §12 tone θ for k=2 put a=(j+1/2)θ, b=(l+1/2)θ and T=tan(θ/2). The two-site restriction of P is

    P_jj=T sin(2a), P_ll=T sin(2b), P_jl=2T cos(a) sin(b).

Write c for the normalized baseline complex current vector for f. The response is cᵀ(diag(1/d,1/e)+P)⁻¹c/2 by the edge equations. Here c_i²/2=−iσ exp(2ia_i) and c_j c_l/2=−iσ exp(i(a+b)). Off poles and for nonzero changes the imaginary part vanishes exactly when

    cos(2a)/e+cos(2b)/d=T(sin(2b)−sin(2a)).

Indeed expand the two-by-two adjugate and use the double-angle identities. This is B=0, so reflection preserves the entire endpoint matrix. For d=e this reduces to

    cos((j+l+1)θ) [cos((l−j)θ)−d T sin((l−j)θ)]=0.

Set N=12, j=1,l=2, d=e=cot(π/24)/tan(π/48). The second factor vanishes at the first tone and the first factor vanishes at the second. Both responses are defined. To see it directly the determinant of I+dP is 1+dT(sin(2a)+sin(2b))−4d²T² cos(a)sin(b)sin(b−a). At the first tone substitute dT=cot θ and b−a=θ to obtain 1−2cos²θ (using 2cos a sin b=sin(a+b)+sin θ), strictly negative. At the second tone, a=3π/16,b=5π/16 and dT>10. The negative quadratic term exceeds 4(dT)²(1/2)(1/3), larger than 1+2dT. Thus exact two-tone ambiguity occurs despite local identifiability.

### 31. Finding the alias

For N=6…35, 1≤j<l≤N−2, j+l<N−1 and 2l≠N−1, solve the two linear conditions in reciprocal increments. At θ=π/(2N), set A=(2j+1)θ, B=(2l+1)θ, a=sin A,b=sin B and C=tan(3θ/2)(3−4(a²+ab+b²)). Triple angles give 1/e=[C−tan(θ/2)(1−4b²)]/[4cos A(a+b)] and 1/d by exchanging A,B and negating. Skip divisions unresolved at 140 trits. Require positive final compliance, zero containment of each residual and nonzero determinant intervals. The first returned case N=12 encloses both increments in [115.88881310,115.88881311]. The numerical table gives N, the number retained, and the example minimizing the larger of the two absolute increment upper bounds. Missing rows are searches with no retained example, not claims of impossibility.

## Interpreting the reconstruction threshold

For two changes with positive final compliances the five Taylor coefficients include an ordered interaction term. For k weak changes the quadrature design measures Fourier moments with no zero-sensitivity site. The convex reduction identifies the most difficult arrangement and the exact local cost of unequal precision. The explicit strong-defect alias shows why extrapolating that local guarantee to unrestricted changes would fail. Positive Laplace measurements address the latter question in the companion study *Fixed and Adaptive Laplace Measurements for Sparse Elastic Chains*.
