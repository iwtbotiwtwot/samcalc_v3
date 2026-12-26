# Fixed and Adaptive Laplace Measurements for Sparse Elastic Chains

Sean Brady  
December 26, 2026

## Abstract

We recover unknown internal compliances by integrating two endpoint impulse responses against positive exponential weights. A single geometric schedule of q rates distinguishes chains differing on at most 2q+1 links when a positive compliance floor is known. This support count is sharp. For k≥2 changes from a known baseline, a finite-list step and one adaptive scalar reduce the total to at most floor(k/2)+1 rates. Isolated changes permit the same count without a floor on their final values. We also distinguish the behavior of arbitrary prescribed rates from that of designed schedules. Any two distinct rates suffice for two changes. For every k≥4 a suitable symmetric baseline defeats any prescribed k rates. For three rates we derive short-span uniqueness theorems and isolate the remaining case.

## Measurements and unknowns

The unknowns are the positive final internal compliances of a finite lossless path with known positive masses and wall links. A rate is an exponential weight applied to the response records. Several rates can use the same two endpoint impulse experiments. The statements concern exact integrals over the full time axis from zero onward. A finite observation horizon would require a separate tail estimate. We write t=s² for squared Laplace rate throughout the transfer calculations.

## Rate selection by available information

**A fixed baseline and a bound on stiffness.** If every final compliance is at least r₀, use the geometric schedule in §16. For k changes, k fixed settings suffice. Section 24 adds one identifiable site to the comparison of two candidate chains. Section 25 then cuts the number of measured rates by using a final setting chosen from a finite list of predicted responses.

**A fixed baseline without a stiffness bound.** For unrestricted changes, §23 gives k−1 adaptive rates for k≥3. For isolated changes, §26 needs only the minimum baseline compliance and gives the shorter adaptive count. Isolation means no two altered links are adjacent within any candidate.

**Rates prescribed independently of the baseline.** Section 1 settles two changes globally. Sections 5–9 construct collisions for every prescribed list of k≥4 rates on a suitable chain. The short spans in §§13–15 concern the remaining three-rate problem. In this discussion the support of one candidate is measured from the baseline. The span used in the coincidence bound covers the differences between two candidates, including any unchanged links between them.

## Endpoint reduction

### 1. Two arbitrary Laplace rates work globally

Apply independent endpoint impulses to a chain initially at rest and record both endpoint displacements. For each positive rate s form the integral of each impulse response times exp(−s τ) over physical time τ≥0. In a finite lossless chain with positive masses, internal stiffnesses and wall links these integrals are exactly the two-port entries of (K+s²M)⁻¹ by the equations of motion. Here K is static stiffness and M diagonal mass. Rates have units of inverse time. Both rates use the same two histories. The theorem assumes exact integrated data and known masses and wall links.

**Theorem.** If two chains differ on at most four internal links, identical two-port matrices at any two distinct positive rates imply equal compliances. Hence a known baseline with at most two altered internal springs admits global recovery, with no restriction on defect strength beyond positivity.

**Transfer formulation.** Write t=s² in the algebra below. Let F_j=(u_{j+1}−u_j)/r_j be the oriented force. Start at the left endpoint with (F₁,t u₁)=((tm₁+1/r₀)u₁−f₁,t u₁). Across link j, t u increases by t r_j F_j; across an unloaded interior mass i, F increases by m_i(t u_i). The right terminal state is (f_n−(tm_n+1/r_n)u_n,t u_n). Thus a compliance contributes a lower shear J(t r_j)=[[1,0],[t r_j,1]], and a mass an upper shear. Two endpoint load columns determine the full transfer: the starting matrix has determinant −t times the positive cross compliance by the path cofactor formula. For implementation let the measured matrix have rows (a,b),(b,c), put p=tm₁+1/r₀ and q=tm_n+1/r_n, and form

    T = [[−qb, 1−qc],[tb,tc]] · [[pa−1,pb],[ta,tb]]⁻¹.

All known exterior factors are invertible and can be stripped.

**Four positions.** Pad the difference set to four in order. Regard the force as the new potential. The upper shear is a series resistance m_i and the lower shear is a shunt t r_j to ground. This follows directly from the two increments above. Between successive retained positions eliminate all common interior sites by Schur complement. Each gap is a two-terminal stiffness with diagonal terms nondecreasing in t and off-diagonal −c(t), where c>0 is nonincreasing. Indeed for fixed terminal values the minimized quadratic energy is nondecreasing when shunts increase. And c is the product of intervening series conductances divided by the interior determinant by the corner cofactor formula. The interior matrix is positive definite and increases with t. Empty interiors use determinant one. The endpoint stiffness and gap transfer determine one another because the off-diagonal is nonzero.

Denote the three couplings by c₁,c₂,c₃. The middle two positions have diagonal entries h₂,h₃ including their own shunts. Both are positive and strictly increasing, so D=h₂h₃−c₂²>0 strictly increases. Eliminating them gives outer coupling c₁c₂c₃/D. Equality of two-port data forces the same D in both candidates at each sampled rate. The outer diagonal at position 1 contains t r₁−c₁² h₃/D plus the common gap diagonal, using local numbering. Accordingly

    δr₁ = (c₁²/D) δr₃,       δr₄ = (c₃²/D) δr₂.

The plus sign follows by moving the Schur term across the equality. Both factors strictly decrease. Comparing the two rates forces every difference to vanish. If only three positions are available the middle diagonal is fixed by the outer coupling, then both outer diagonals determine the remaining changes. One and two positions are immediate from the stripped shears.

### 2. Finite inversion and an adaptive scalar

For any proposed two locations i<j strip all exterior factors. The remaining transfer is J(t r_j) H J(t r_i) with known H between them and H₁₂>0. From the top-left and bottom-right entries subtract H₁₁,H₂₂ respectively and divide by t H₁₂ to get r_i,r_j. Check positivity and full equality and remove duplicates. This covers smaller supports by padding, or direct stripping when there is only one link. The second matrix selects the unique candidate by §1. Even one scalar at the second rate suffices adaptively: for any pair of remaining candidates their distinct symmetric two-port matrices differ in the quadratic form on (1,z) except at most two real z. Avoid the finite union of those roots. If only one rate is available, the next example gives ambiguity.

### 3. One measurement can leave two positive answers

With five unit masses, unit baseline and changes (−1/11,+1) at links (1,2), the reflection is the only other candidate at s=1. Both have matrix [[844,11],[11,844]]/2205. At s=2 the diagonal entries 1883/11076 and 20905/121836 differ. More generally for any t=s²>0, change link 2 by u>0 and link 1 by −u/[(2+t(1+u))(2+t)−1]. This is admissible for sufficiently small u and gives the same mirror alias by §1. Thus one fixed rate cannot guarantee recovery, even near zero changes.

A second example uses seven masses with unequal known masses and baseline links, with changes −5/7 and 23/4 on links 2 and 6. It had one candidate already at rate 1 and retained it at 2. All four rate/model matrices were obtained by exact rational continuants and checked against independent 128-trit verified linear solution columns. The calculation compared recovered transfers with direct balanced multiplication of shears. This checks the port conversion independently of the decoding step.

## Constructing exact failures at four or more rates

### 4. A failed extension by positive determinants

Can k arbitrary positive Laplace rates locate k altered links for any positive baseline? First try a matrix with 2k columns at the differing positions. For each of two arrays propagate force and slope from (1,0) through shunts t r then gaps m by the two shears of §1. Multiply corresponding forces. Take rows propagated from the right for rates t=k,…,1 then from the left for t=1,…,k. This is a possible testing matrix since the boundary Wronskian of two solutions changes at site i by t times the compliance difference times the force product. Equal transfers give zero total Wronskian difference. Nonsingular testing matrices would suffice.

With seed 105 and independent powers of ten from 1…10^6 as gaps and shunts, the integer determinant is positive in 1000 trials per k=2…6 for both identical and independent profiles. Scaling t down by 10^10 (clearing denominators with positive row factors) gave negative determinants in all ten categories before their 200-trial limits. The sign test used fraction-free elimination. By continuity this particular test matrix can be singular. It samples only selected columns of the available solution space. The failure at k=2 is consistent with §1 using more information.

### 5. A change of sign with physical meaning

Turn to a symmetric baseline and ask when a change on the left has the same response as the reflected change. Order half-path factors outward from the center. Start with identity. Each step advances by an upper shear U(m)=[[1,m],[0,1]] and then a lower shear J(t r). The first m is half the center mass, subsequent gaps are masses. On an odd chain of 2h+1 beads this gives h internal links per half; the two outside masses and wall links are common and symmetric. Write (u_i,v_i) for the top row just before shunt i. The sensitivity of the diagonal difference of the full transfer to a change on the left at i is

    2t u_i(t)v_i(t).

Indeed * exchanges diagonals, fixes the off-diagonals, and reverses matrix order. With half transfers H_R,H_L the full transfer is H_R H_L*. If H=P J Q around the chosen shunt, differentiating gives P J Q Q* J' P*. Taking the diagonal difference cancels P and P* because det P=1. The upper-right entry of Q Q* is 2u_i v_i. Since reflection swaps the transfer diagonals, their equality is exactly equality of the full two-port with its reflection at positive t.

Seed 91, gaps and compliances drawn from powers 10^0…10^6, t=l/10^9 for l=1…k. The sensitivity determinant for k consecutive positions starting at the first was positive through 4000 trials each for k=2,3,4 but negative examples appeared for 5,6,7. Seed 107, k selected positions among 2k, powers through 10^9, t=l/10^15. There were 10000 positive k=3 trials. Negative examples appeared for k=4,5. Positive column scalings clear denominators in these tests.

### 6. Reducing the sign change

For small rates the sign is governed by the first four coefficient columns of u_i v_i. With seed 119 and alphabet {1,2,5,10,50,200}, 20000 four-site profiles gave no negative determinant. Five and six sites yielded negative minors. Evaluate the determinant for each X and all binary assignments from {1,X} of five gaps and first four shunts (last shunt does not affect its own sensitivity). The first tested X yielding a negative determinant was 15. Use

    m=(1,X,1,1,1),     r=(X,X,1,X,1),     selected shunts 2,3,4,5.

The matrix with these four rows and coefficient columns 0,1,2,3 has determinant

    X²(96+1804X+9654X²+21591X³+26497X⁴+20127X⁵+9833X⁶
        +3011X⁷+482X⁸+2X⁹−4X¹⁰).

For reproduction, truncate each shear product at t³, multiply the two top-row series and take the alternating determinant with balanced multiplication. Forward interpolation at X=0…20 is exact: each term of degree q in t uses q shunt weights and at most one X gap per top-row factor, so product coefficients have X degree ≤q+2 and the determinant has degree ≤14. The values at 1 and 15 are 93093 and −79028898428025. Dividing the bracket by X¹⁰ gives a strictly decreasing function on positive X with nonzero derivative, so the positive crossing is unique and simple. The four minors formed by deleting one row and the last column have nonnegative coefficients and are strictly positive there.

### 7. Four arbitrary rates can fail

For any four distinct positive rates there is a positive symmetric baseline on 11 masses and a nontrivial change at four links on one side whose reflection has exactly the same entire two-port matrix at every prescribed rate. The fractional changes can be arbitrarily small, with the baseline chosen as part of the construction.

Write the squared rates as t_l and multiply all baseline interior compliances by a common ε>0, making the shear parameter λ_l=ε t_l. In unscaled units change the four selected left shunts by h(z₁,z₂,z₃,1). Divide the diagonal difference in §5 by 2λh. This is polynomial after removing factors, since at zero perturbation or zero parameter the difference vanishes. At h=0 it equals the sum of the four sensitivity products weighted by (z₁,z₂,z₃,1).

Use successive Newton divided differences of orders 0…3 at λ₁,…,λ₄. For ε>0 this invertible linear operation preserves simultaneous vanishing. The divided differences extend polynomially to ε=0: on each power λ^j they are zero below the difference order, one at that order, and homogeneous of positive degree above it, by the recursive subtraction formula. At ε=h=0 the equations are exactly the transposed coefficient matrix times (z₁,z₂,z₃,1). At the simple root in §6 the first three equations uniquely solve for the first three weights. None is zero by the other minors. Substitution into the fourth gives the determinant divided by a nonvanishing minor. Thus the four-equation Jacobian in z₁,z₂,z₃,X is invertible. The implicit function theorem continues this solution to all sufficiently small ε>0 and h≠0. Positivity persists and the two arrays are distinct because their changes are on opposite halves. This quantifier allows the baseline to depend on the chosen rates. It does not exclude tuning rates for an already specified chain.

### 8. A verified 11-mass example

Take the shape of §6 with outside masses and wall compliances one. Use unscaled shunts and squared rates (1,2,3,4)×10^−6. The left changes are 10^−3(z₁,z₂,z₃,1). The direct transfer diagonal differences are polynomials, and the calculation propagates their four first derivatives by the product rule. Initialize by 70 exact bisections of the coefficient determinant and signed minor ratios. Nine Newton proposals with verified linear solves at 360 trits give a box center. Use a radius floor(3^360/10^55) in endpoint units and interval contraction on the four raw polynomial equations. Two steps establish local uniqueness by rational interval contraction, with all four residuals enclosing zero. The local solution begins

    X   = 14.0295546470163754819…
    z₁  = −6.9932076223631586690…
    z₂  = 14.8734231189552049932…
    z₃  = −8.8868505571155407265…

This uniqueness assertion concerns the local solution box. The two reflected systems it specifies are indistinguishable at all four rates.

### 9. Extending the obstruction

The existence statement of §7 extends to every k≥4 with a sufficiently long positive symmetric chain. Inductively retain a k-row subsystem with a simple determinant zero in X. Append k further outward unit gaps and shunts of common magnitude R to each half, enlarging the previous last shunt to R too. Its own earlier top row is unchanged. Select the newly reached outermost position as one additional row. Its coefficient of order j≤k in u v grows at most as R^j. After division by R^k the limiting row in columns 0…k has only its last entry nonzero, strictly positive: passing through k large shunts followed by unit gaps admits the product of all k shunt factors times a positive constant top entry and the other top entry at zero. All shear coefficients are nonnegative. Thus the enlarged determinant divided by R^k tends polynomially in 1/R to a positive multiple of the old determinant. Its simple root persists at large finite R. At a simple determinant zero the matrix has rank one below full and some component of its null vector is nonzero. Normalize that component to one, and apply the divided-difference argument of §7 with any k prescribed distinct positive rates. This yields a reflection ambiguity with at most k changes per candidate. The number of sites used in this construction is a sufficient size.

## What three rates determine

### 10. Why the mirror construction changes at four

For any fixed symmetric positive baseline of §5 and any three distinct positive rates, the first variation of the diagonal difference has independent columns at **any three distinct radial positions**. Thus sufficiently small changes on up to three positions cannot mimic their own reflection unless already symmetric. The neighborhood may depend on the baseline and rates. Here positions are the pairs of internal links related by reflection.

Use distance x along the dual path measured in units of the gaps m. Write u,v for the two solutions from the midpoint with data (1,0),(0,1) in value and slope. They are linear in the gaps and their slopes jump by t r_i times the value at a shunt. The sampled product is p=uv. Write a=u_x/u, b=v_x/v for x>0. The spatial Wronskian gives g=b−a=1/(uv)>0. In each gap

    p_x/p=a+b,     p_xx/p=2ab.

Fix x beyond the first shunt. Primes now denote derivatives in the squared rate t. Differentiating the Wronskian of u and its parameter derivative across each jump gives

    a′=Σ r_i (u(x_i)/u(x))²,    b′=Σ r_i (v(x_i)/v(x))²

over preceding sites, including a jump at x only for right limits. Both are positive. The ratios in the sums decrease weakly with t because ∂_t log u and ∂_t log v increase weakly in x by the same identities at all earlier points. Thus a″,b″≤0. More precisely, a″≥−2a′∂_t log u(x). Integrating a′ over space and using (v/u)_x=1/u² gives

    ∂_t log u(x) ≤ (Σ r_i u(x_i)²) v(x)/u(x) = a′/g.

Consequently ab is strictly convex as a function of a+b. Indeed the t derivative of its slope is

    2a′b′/(a′+b′) + g(a″b′−a′b″)/(a′+b′)² ≥ 2a′(b′)²/(a′+b′)² >0.

Take t₁<t₂<t₃. For the vector P=(p(x,t_i)) with i indexing columns, the determinant with rows P,P_x,P_xx is positive in every gap past the first shunt by this convexity. At a shunt after the first, P_x jumps by 2r_i(t_j p_j)_j. The determinant with rows P,P_x(left),P_x(right) is nonnegative because a+b is increasing concave in t, so its inverse is convex. Equivalently the plane curve (p₂/p₁,p₃/p₁) moves strictly to the right past the first site and has strictly increasing slope in each gap, with no downward slope jumps. Here p_i=p(x,t_i). Three ordered sites therefore give a positive determinant. Two sites follow from strict increase and one from positivity.

In a fixed set of up to three reflected position pairs, absorb the symmetric part of any changes into the baseline. The diagonal-difference map vanishes identically at zero antisymmetric part. Its derivative in antisymmetric coordinates has full column rank by the preceding result and §5. Local uniqueness with the symmetric coordinates as parameters follows by the implicit function theorem, and there are only finitely many support choices. Thus the sensitivity sign change used in §7 first becomes possible at four within this symmetric construction. General global identification of three unknown changed links by three arbitrary rates remains open for general spans.

### 11. Finite asymmetry probe

For unequal halves with common gaps, let p_i be the upper-right entry of the transfer strictly inside the ith pair, including the central gap. It is u_L v_R+u_R v_L from the two partial products. Appending a gap on both sides preserves the diagonal difference. Flanking a transfer by two lower shears adds t(r_left−r_right)p_i to that difference. Thus at three unequal pairs, mirror ambiguity would require a singular three-by-three matrix of p_i at three rates. At half lengths 3,4,6,10 with seed 505, the calculation draws 20000 profiles per length (powers of ten 0…7), selects three outward positions, and retains opposite-sign first two differences. Rates squared are (1,2,3) divided by a sampled power 10^1…10^16. No nonpositive determinant was found among evaluated profiles. This motivated a result without a smallness assumption.

### 12. Three unequal pairs reaching the center

In §11 suppose the first unequal pair touches the central gap, so p₁ is constant. Number the three unequal pairs from within outward, allowing symmetric pairs between them. For all positive gaps and shunts, three distinct positive rates distinguish the network from its reflection.

To see this, p_i is the product of the enclosed gaps times the Dirichlet determinant on the strictly enclosed sites: the unit initial slope solution propagated from zero satisfies the tridiagonal determinant recurrence. Hence after positive constant scalings p₁=1, p₂=F=det H, p₃=F T, where H is the middle Dirichlet matrix and T=det L for the Schur complement of H in the largest matrix. The middle matrix has dimension ≥2 and H′ is a positive diagonal. All derivatives here are in t=s². The largest matrix has the block form [[H,B],[Bᵀ,C]] with B constant and C′ positive diagonal. Then

    L′=C′+BᵀH⁻¹H′H⁻¹B>0,
    L″=−2 BᵀH⁻¹H′H⁻¹H′H⁻¹B ≥ −2a L′,

where a is the largest eigenvalue of Q=H^(−1/2)H′H^(−1/2). Differentiating det L twice gives T″≥−2aT′, since the squared trace minus trace of square of the positive normalized first derivative is nonnegative. Write u=tr Q. Then F′/F=u and F″/F′=u−tr(Q²)/u. Consequently

    2F′/F + T″/T′ − F″/F′ ≥ u−2a+tr(Q²)/u > 0,

the last numerator after multiplication by u being (u−a)² plus the other squared eigenvalues. This is precisely strict convexity of F T as a function of F, by differentiating T+F T′/F′. Three rows at ordered t values are independent. For two unequal pairs anywhere the same nested determinant argument gives a strictly increasing ratio by T′>0. These claims concern comparison with reflection and leave the general three-rate uniqueness question open.

### 13. Three arbitrary positive rates suffice on five consecutive possible links

Consider two chains with identical known positive masses and wall links, positive internal compliances and exact full endpoint Laplace readings. If the differences are confined to a block of at most five consecutive internal links, equality at any three distinct positive rates forces equality everywhere. The block need not be specified in the data. For example this covers every chain of at most six masses without a sparsity condition. For the general question of two three-change candidates the support union can extend further. The support span is the additional hypothesis here.

Use §1 to strip common exterior factors and put t=s². A block shorter than five or with fewer than five actual differences already follows from §1. Label five positions 1 through 5. In the dual path put g_j equal to the reciprocal of the intervening mass in gap j for j=1,…,4. Let D be the three by three tridiagonal Dirichlet stiffness on positions 2,3,4 with diagonal g_{i−1}+g_i and adjacent entries −g_i. Write R=diag(r₂,r₃,r₄), H=D+tR. The two-port stiffness of this block has entries
L=g₁+t r₁−g₁²(H⁻¹)₁₁, U=g₄+t r₅−g₄²(H⁻¹)₃₃, C=−g₁g₂g₃g₄/det H.
These are direct Schur complements, equivalent to the transfer since C≠0. They agree at each measured t, and at zero by the common gaps. Hence the cubic det H agrees identically. Its three roots are simple and strictly negative since R⁻¹ᐟ² D R⁻¹ᐟ² is positive definite and irreducible tridiagonal (the eigenvector is determined by its first entry).

Write primes for the second chain, f=(H⁻¹)₁₁ and h=(H⁻¹)₃₃. Multiplying L−L′ and U−U′ by the common determinant gives degree-four polynomials with the same four distinct roots and nonzero leading coefficients since both outer links differ. Thus they are proportional. At each pole the residue differences of f and h satisfy Δf_res=λ Δh_res with the same nonzero λ. Neither difference vanishes there by the degree-four factorization. In each chain the residue matrix of H⁻¹ has rank one and positive endpoint diagonal entries. The cross entry is g₂g₃/det H in both, so at every pole the positive diagonal residues A,B and A′,B′ obey AB=A′B′. Consequently λ=(A−A′)/(B−B′)=−A/B′. All poles therefore give f=−λ h′, since both functions vanish at infinity.

After normalizing by the leading behavior at infinity, this identifies the left diagonal resolvent of R⁻¹ᐟ² D R⁻¹ᐟ² with the right diagonal resolvent for the second normalized matrix. These Jacobi matrices must be reversals. Indeed for an end resolvent m(t), 1/m=t+a−b²m_tail, so the constant and 1/t coefficient at infinity recover a and −b², the off-diagonal sign is fixed negative, and recursion gives the remaining matrix. The center diagonals therefore agree, (g₂+g₃)/r₃=(g₂+g₃)/r′₃, contradicting five actual differences. This establishes the assertion, including asymmetric common masses.

### 14. A general bound on the number of common rates

For two distinct positive chains let ℓ be the inclusive span from the first to the last unequal internal link, retaining equal links inside. There are at most max(0,ℓ−3) common positive Laplace rates for the full two-port matrix. For ℓ≤2 strip all outside factors and use the single-link shear or §2. For ℓ≥3 suppose p=ℓ−2 positive rates coincide. Repeat the Schur description of the five-link argument with p interior sites. The cross entry forces det H to agree at these p points and at zero, hence identically. Multiplying the difference of left entries by the common determinant gives t(r₁−r′₁)det H plus a polynomial of degree ≤p−1. Its two highest coefficients have the same strict sign since det H has positive coefficients. But this degree p+1 polynomial vanishes at zero and the p distinct positive points, which requires opposite signs. This shortens the five-position argument. We next use the pole calculation for an extra interior site.

In particular for L candidates already matching q≥1 full rates, any 1+Σ_pairs(ℓ−3−q) distinct fresh positive squared rate choices contain a rate at which every predicted full pair differs. At that rate testing the scalar on vectors (1,h) excludes at most two values of h per pair by a nonzero real quadratic. Choose the separating rate and h before the single final measurement. This variant needs coherent endpoint access.

### 15. Six consecutive positions with an equal interior product

Continue the five-link argument with six positions and any three distinct positive squared rates t_i. If the four strictly interior final compliances have the same product in both candidates, identical readings imply equality. In particular this eliminates every six-position reflection with common symmetric exterior, and applies also to asymmetric gaps. Shorter spans are covered by the common-rate bound. Write D for the interior stiffness, R for its compliance diagonal, H=D+tR and P=det H. The common leading coefficient and equality at zero and the three points imply identical P. Normalize by the fixed diagonal of D so the interior has diagonal h_j=1+t y_j, y_j=r_{j+1}/D_{jj}, j=1,…,4, and neighboring entries −a,−b,−c. Let F denote the normalized determinant.

The differences of trailing and leading size-three minors are nonzero constant multiples of t I(t), where I is the quadratic interpolant to F at the three t_i. Indeed the differences vanish at zero and equal a constant times t_i F(t_i) by the two measured diagonal entries and the differing outer compliances. If F has leading coefficient A and roots −λ_j, then
F−I=A(t+Σ λ_j+Σ t_i)∏(t−t_i).
Thus I never vanishes at a root of F. As in the five-link argument the equal cross residues and fixed proportionality of diagonal residue differences imply the two normalized Jacobi matrices are reversals. Consequently the y lists are reversals and a=c, by matching their normalized negative off-diagonals.

In one chain the trailing minus leading minor now equals
t[(y₄−y₁)G−a²(y₂−y₃)], where G=h₂h₃−b².
Hence at all three points F is affine in G. This is impossible by the nested determinant convexity in §12: G is the central positive two-site determinant and F/G the determinant of the positive Schur complement. For completeness put u=G′/G and let λ be the larger eigenvalue of the central block's normalized derivative. Then (F/G)″≥−2λ(F/G)′ by the Schur derivative bound, and 2u−G″/G′−2λ>0 since the second eigenvalue is positive. Therefore the derivative of F′/G′ is positive. No line in G can meet F at all three points. A possible six-position exception would have unequal interior products. Longer spans remain open for arbitrary triples of rates.

## Choosing rates that distinguish all candidates

### 16. A universally separating schedule from a stiffness ceiling

**The main design result.** An upper bound on link stiffness changes the rate-selection problem. Suppose the positive masses and the two wall links are known. Let m₀>0 be a lower bound on bead masses and r₀>0 a lower bound on final internal compliance (in this section the subscript 0 denotes a bound). A defect may stiffen or soften a link. Choose k positive Laplace rates by

    s_l² = 2·6^(l−1)/(m₀ r₀),   1≤l≤k.

Full two-port measurements as in §1 distinguish any two allowed chains differing at most at 2k links. Consequently the data uniquely identify any k or fewer changes relative to the known baseline. The result is independent of chain length and requires no upper bound on compliance. This explains how to avoid the §7 obstruction. With masses in kg and compliance in m/N, s_l is in inverse seconds. These are k weightings of the same two impulse-response records. Rate count and impulse count are different.

**Proof by force products.** Use the dual transfer of §1. For a fixed t=s² propagate (F,b) with b=t u from (1,0) on the left. In a second candidate propagate with the same starting state. At a shunt the oriented area of the two column states increases by t times the compliance difference times the force product. A common mass preserves area by determinant one. If the endpoint matrices coincide so do the transfers. Initial and final areas are zero. Dividing by t gives a homogeneous equation for compliance differences with strictly positive force products as coefficients. Reverse the two paths to obtain another equation at the same rate.

For one propagation the multiplier from site i to i+1 with mass gap m and compliance r_i is

    F_{i+1}/F_i = 1 + m(t r_i + b_i/F_i),

where b_i is the incoming slope. It is nonnegative, and b_i/F_i≤1/m₀ by the preceding gap, starting from zero. Thus the multiplier lies between mt r_i and mt r_i(1+2/(t m₀r₀)). At the next higher squared rate the multiplier increases by a factor at least 6/2=3. A single forward step at even the lowest rate has multiplier at least 3. Both facts hold in either direction and for both profiles.

List the right-start rows in order of decreasing rate and then the left-start rows in order of increasing rate. Keep columns of nonzero differences in physical order. For any two adjacent rows and columns, the positive matrix W satisfies

    W_{i,j+1} W_{i+1,j} / (W_{i,j} W_{i+1,j+1}) ≤ 1/9.

Indeed on a common side each step contributes two factors ≤1/3. Across the center of the row order the right-start row decreases and the left-start row increases, each by at least nine in its direction. Larger column gaps only strengthen these inequalities.

With d≤2k differences choose d consecutive rows. Scale columns successively by positive factors so the ratio of columns i+1 to i is at most 1/3 in row i and at least 3 in row i+1. To do this, multiply the next column relative to the current one by the reciprocal geometric mean of those two unscaled ratios. The displayed cross ratio then gives both bounds. All rows farther above or below satisfy the same respective bounds. Hence every row entry at distance h from its diagonal is at most 3^−h times its diagonal. The finite off-diagonal sum is strictly below the diagonal since 2Σ_{h≥1}3^−h=1. The square matrix is invertible by strict diagonal dominance, so no nonzero difference vector can remain. This resolves the failure of the unscaled test in §4 by changing the rates. The geometric choice gives the simple adjacent ratio estimate directly.

### 17. The number of rate samples is sharp

For n≥2k+1 no fixed list of k−1 positive Laplace rates suffices uniformly. Take the unit chain and the k links immediately to the left of center. With p=e₁+e_n, q=e₁−e_n and G=(K+tM)⁻¹, reflection negates B=pᵀGq and interchanges the two diagonal measurements while preserving the cross entry. Put t=2 cosh u−2. At baseline the two endpoint Green columns are sinh((n+1−i)u)/sinh((n+1)u) and sinh(iu)/sinh((n+1)u) at mass i. Differentiating in the compliance of link j gives the product of the p and q edge differences, a nonzero row factor times sinh((2j−n)u) by the difference of squares. The matrix on k−1 distinct rates and the first k−1 chosen links is invertible. For increasing positive arguments the kernel sinh(xy) has strictly positive minors by its positive odd-power series and Cauchy–Binet with generalized Vandermonde determinants. Apply the implicit function theorem to B=0 at the rates, varying the last link freely near the unit profile. Reflection gives a distinct partner with identical full data and final compliance at least 1/2. Repeated rates can be padded to distinct rates. This lower bound concerns nonadaptive lists.

### 18. Arbitrarily narrow relative rate bands

Even t_l=T c^(l−1) for **any** fixed c>1 suffices once T is sufficiently large depending only on c,k,m₀,r₀. Here are details for a uniform bound, including very long paths. Write Q=T m₀ r₀. Use square consecutive rows as above and denote their adjacent cross ratios by z_ij. With a gap of g≥1 physical links between two columns, same-direction ratios lie in

    [c^(−2g)(1+2/Q)^(−2g), c^(−2g)(1+2/Q)^(2g)].

Cross-center ratios are at most (1+Q)^(−4g). This converges uniformly in g to the model ratios c^(−2g) within each side and zero across sides. To see uniformity, for Q large the two same-side geometric bases are ≤1/c, so their gth powers vary by at most (1−1/c)^−2 times their base difference, using the geometric series derivative.

The determinant divided by the main diagonal product is a polynomial in z_ij. In a permutation term the exponent on z_ij is min(i,j) minus the number of selected cells in the first i rows and j columns, nonnegative by counting. This follows by telescoping adjacent log differences, with indices starting at one. In the model with zero cross-center ratios all permutations crossing that row split disappear (the split ratio at i=j has positive exponent). Each remaining diagonal block is a normalized Vandermonde determinant: after column scaling the rows are consecutive powers of c^(2j_site) on the left-start side, or of c^(−2j_site) in reverse row order on the right-start side. The normalized product is ∏_{a<b}(1−c^(−2g_ab)) within each block, g_ab the site distances. Therefore the model determinant is ≥(1−c^−2)^(d(d−1)/2)>0. For d≤2k the polynomial is uniformly continuous on the closed unit cube. This gives the claimed uniform threshold. One explicit implementation can bound the polynomial change by d! d³ times maximum ratio error, by telescoping monomials. This construction permits an arbitrarily small relative bandwidth at the cost of increasing the starting rate.

### 19. A direct test on the previously hidden pair

Seed 105, 25 positive integer trials at each k=1…8, with 2k through 2k+4 available internal sites and 2k selected columns. The cross-ratio inequalities and positive integer determinants held in all 200 trials. The independent 160-trit dynamic solve uses boxes containing the §8 solution. Here m₀=1 and r₀=2/3 suffice, giving squared rates 3,18,108,648. Every rate now separates the pair. Left minus right endpoint compliance lies in [0.00002504741142505345,0.00002504741142505346] at 3 and [0.00000000235723738657,0.00000000235723738658] at 648. These are inverse stiffness in normalized units. The shrinkage matters in practice. Neither high-rate theorem supplies a chain-length-independent sensor tolerance.

### 20. A finite stopping bound for the high-rate inverse

Work with the transfer matrices for §16. Let H≥1 bound every entry at each rate for two candidates, and let E bound their maximum absolute entrywise discrepancy. Reflection swaps diagonals, so the bounds work both ways. For d nonzero differences,

    ‖δr‖∞ ≤ 2·3^(d−1) H^(2d−1) E / t_min,    t_min=min s_l².

Indeed each Wronskian residual is bounded by 2HE/t_min by taking the determinant of the two first transfer columns and subtracting one from the other. Each force product is between 1 and H² by monotone propagation. Thus successive column scaling factors in §16 have ratios between H^−2 and H². Normalize by the resulting diagonal. The diagonal dominance margin is ≥3^(1−d) because even two full geometric tails through distance d−1 sum to 1−3^(1−d). The maximum-component inequality for a diagonally dominant solve gives the bound after restoring scales.

For exact known data the (2,1) entry of any one transfer is at least t Σ r_i over internal links, since the first column starts at (1,0) and all forces stay ≥1. Thus every trial support has a compact search box with explicit upper and lower compliance bounds. A dense refinement grid or interval subdivision on the finitely many supports with positive links can attain any positive transfer tolerance by continuity. Accept once the displayed bound meets the desired link error, using the actual trial and measured transfers for H. For noisy data one must include the error of the port-to-transfer inversion, especially division by a small cross response. This is a finite accuracy guarantee and can be conservative.

### 21. Three changes from two adaptively chosen rates

At any first positive rate, pick three proposed locations i<j<l. Strip known factors to obtain J(t r_l) R J(t r_j) L J(t r_i) with R,L known. Its upper-right entry is

    (RL)₁₂ + t R₁₂ L₁₂ r_j.

Both off-diagonals are positive. Solve for the middle change then use §2 for the two outside ones. Pad smaller supports or use the smaller decoder. Thus at most one candidate per triple survives. To choose the second rate, use the left endpoint alone. Its rational response g₁(t) distinguishes all distinct chains as functions. For known masses and left wall stiffness, letting κ_i=1/r_i gives

    1/g_i=t m_i + κ_{i−1}+κ_i − κ_i² g_{i+1},    g_{n+1}=0,

where g_i is the first diagonal inverse of the trailing principal block. The large-t constant after removing t m_i recovers κ_i since g_{i+1} tends to zero. Recover g_{i+1} and iterate. Hence any two distinct candidate responses coincide at only finitely many t. Test positive integers until all first-rate candidates separate. This gives an adaptive scalar second probe without a compliance floor. The rate depends on the observed first matrix. §17 concerns fixed schedules.

### 22. Twenty exact survivors

Seven unit masses, unit baseline, changes (1,−1,2)×10^−5 at links (1,3,6). At t=1 every one of the 20 possible triples gave a distinct admissible candidate. The first trial t=2 separated all left scalars, minimum difference greater than 8×10^−10. The observed left response was 18193992124564991/67900806622794973. Exact fractions were obtained with the continued fraction and independent endpoint determinants with 128-trit verified matrix checks on the planted chain.

**Decision sequence for the example.** Write G(t) for the measured two-port matrix and g(t) for its left diagonal entry. All seven masses are one, the wall and baseline compliances are one, and the altered links are indexed from the left.

    First measurement        G(1), full matrix
    Support list             All 20 triples from six internal links
    Second measurement       g(2) = 18193992124564991 / 67900806622794973
    Minimum predicted gap    Greater than 8 × 10^−10
    Selected links           1, 3, 6

The first reading suffices to assign one parameter vector to each triple. Only the last scalar separates the surviving predictions in this procedure.

### 23. Strict advantage of adaptive rate choice

For k≥3, one exact full two-port measurement followed by at most k−2 adaptively selected left scalars identifies ≤k defects on any finite known positive chain. In particular k−1 rates suffice without specifying a stiffness ceiling. With n≥2k+1 this is strictly fewer than the nonadaptive lower bound of §17.

For each proposed support fix all but three of its variable compliances as free parameters. §21 expresses the last three rationally in those parameters and the first measurement. All denominators are nonzero on the positive admissible domain. The first candidate set thus has algebraic dimension ≤k−3, including closure. Equivalently each rational graph lies on a variety with function field contained in a rational function field of at most k−3 variables. Supports with at most three entries contribute finitely many points.

After every observation take the complex Zariski closure of the remaining real admissible candidates. It has finitely many irreducible components. On every positive-dimensional component choose two distinct admissible points away from the other components, possible by density. By §21 select one common new positive t avoiding equality on all these finitely many pairs. For any returned scalar the cleared response equation then cuts each positive-dimensional component by a proper closed subset. Thus maximum positive dimension drops by at least one, while old isolated points either remain or disappear. After at most k−3 such probes there are finitely many candidates. A final scalar separates them as in §21. The dimension argument uses standard facts on [dimension of finite-type algebras](https://stacks.math.columbia.edu/tag/00OO) and [chains of irreducible closed subsets](https://stacks.math.columbia.edu/tag/04MS). For general k this is an exact-data existence bound with algebraic candidate selection. The k=3 implementation uses only finite support enumeration.

## A mixed force product and shorter schedules

### 24. One more identifiable link at the same probe budget

Retain the known mass floor m₀, known positive walls and compliance floor r₀. Full endpoint matrices at q≥1 positive Laplace rates with s_l²=2·6^(l−1)/(m₀r₀) distinguish every pair of chains differing at most at **2q+1** internal links. This is sharp for predetermined rates over sufficiently long chains. In §17 take k=q+1 and n≥2k+1. Arbitrarily small reflected changes on disjoint opposite supports give a pair differing at most at 2q+2 sites with equal data at any q fixed rates. Use a floor strictly below the unit baseline. The usual fixed count for k unknown changes remains k because their union can have 2k sites.

**Derivation.** At any measured t=s² propagate two force and slope solutions in the two candidate chains. The determinant of these columns increases at site j by t times the compliance difference times the product of the two forces. Common gaps preserve determinant. Equal complete transfers imply equal initial and final determinants for **any** pair of starting columns, since the same determinant-one map acts on both. Thus any pair gives a homogeneous equation in the differences, including one solution started at each end. The earlier right-start rows in decreasing rate order and left-start rows in increasing order each use the product of both candidates' forces. Insert between them at the lowest rate a row using a left-start force from the first chain and a right-start force from the second. Starts are unit force and zero slope, with slope sign reversed for backward propagation.

At an adjacent site step let f_A,f_B denote forward multipliers and b_A,b_B backward multipliers. All are ≥3 at the lowest rate since each is at least 1+tm₀r₀. Across the three central rows the rightward ratios are 1/(b_A b_B), f_A/b_B, f_A f_B. Their successive quotients are ≥9. Same-direction comparisons follow from the §16 bound mt r_j ≤ multiplier ≤ mt r_j(1+2/(tm₀r₀)) for a gap of mass m, giving at least threefold growth per factor between rates. Multiplying over skipped sites preserves the bound. For h≤2q+1 discrepant links take any h consecutive rows. Scale each next column relative to its predecessor by the reciprocal geometric mean of their ratios on the two adjacent diagonal rows. Off-diagonal entries at distance j are then at most 3^(−j) times their row diagonal. Finite geometric tails give strict diagonal dominance. Hence no nonzero discrepancy survives.

### 25. A shorter adaptive schedule and a list-size bound

For k≥2 known-baseline changes with the compliance floor, use q=floor(k/2) full rates as above. Each trial support of size ≤k now admits at most one positive candidate; this follows from k≤2q+1 for comparisons on the same support. Enumerating supports gives a finite list. A final adaptive left scalar separates the list because distinct chains have different rational left-end resolvent functions by §21. Thus **floor(k/2)+1** rates suffice, improving k−1 for k≥5 under the stated floor. For k=1 one full rate suffices. In particular testing 1+(2n−2) binom(L,2) distinct positive squared rates for L candidates suffices since each nonzero cross-multiplied scalar difference has degree at most 2n−1 and already vanishes at one initial rate. The menu is searched on predictions. Only the selected scalar is measured.

More generally if q<k and k≤2q+1, any two distinct survivors with change sets S,T must satisfy |S∪T|≥2q+2. If n−1≥k, pad each support to size k. Then any subset of size j=2k−2q−1 occurs in at most one padded support. Thus L≤binom(n−1,j)/binom(k,j). For q=k−1 distinct survivors must have full disjoint k-supports and L≤floor((n−1)/k). This connects fixed schedules to the scalar selection cost. The optimal adaptive count for general k remains open.

### 26. Isolated defects with no final stiffness ceiling

Suppose the known finite baseline has minimum internal compliance r_b>0, and each candidate's actual change set contains no neighboring links. Final compliances need only be positive. Then the adaptive bound floor(k/2)+1 in §25 holds using r_b in place of the unknown final floor. Within a fixed trial support any two distinct discrepant positions have a strictly intervening unaltered link. In both directions the multiplier comparison at this intervening site supplies the same factors as the mixed-row argument. All other multipliers are ≥1 and nondecreasing in t, since the incoming slope ratio evolves by z↦(z+t r)/(1+m(z+t r)), starting at zero. Thus the mixed-row argument over the selected positions and the finite-list argument apply. For k=1 one full rate suffices by §1's stripping argument on a pair of possible positions.

In fact **k fixed rates** t_l=s_l²=4·18^(l−1)/(m₀r_b) distinguish the whole isolated class. Use just the original 2k pure rows of §16. At an unaltered link in one chain the multiplier across a same-direction rate step grows by at least 18/(1+2/4)=12. From one discrepancy to the next in either direction, at least one multiplier traverses a baseline site. Indeed if the starting discrepancy is changed in both chains the next physical site is unchanged in both, and cannot be a discrepancy. Otherwise the starting site itself is unchanged in at least one. The central row comparison uses a forward and backward factor each ≥5, one per direction. Thus adjacent cross ratios improve on the required factor nine. The same fixed design rules out any pair with disjoint change sets even if neighboring sites can change. For n≥4k+1 the fixed count is sharp on unit chains by §17 using every other position to the left of center and its reflection. For any increasing positive distances and positive rates the sinh kernel is strictly totally positive by its positive odd-power series and Cauchy–Binet. Thus k−1 fixed rates admit an arbitrarily small nonzero mirrored alias by the implicit function theorem. There are enough strictly left positions since floor((n−1)/2)≥2k.

## A finite menu for the last scalar

Let d be the first differing link for a pair of survivors, numbered from one at the left. The rational left compliance is a ratio of polynomials of degrees at most n−1 and n. The continued fraction shows that the pair difference starts with a nonzero multiple of t^(−2d) as t grows. At the first changed link the difference in the constant term of the reciprocal compliance gives a t^(−2) difference of the compliances. At each preceding common link the two denominators introduce another factor of t^(−2). Thus clearing the two degree-n denominators leaves degree at most 2n−2d. The q initial rates are already roots. Consequently any list of 1+Σ_pairs(2n−2d−q) fresh positive squared rates contains a scalar separator. Among these predictions choose the setting with largest minimum pairwise distance Δ. For exact first-stage data and a finite list with at least two candidates, a last-scalar error strictly below Δ/2 permits nearest-value decoding. At equality the closest midpoint is ambiguous.

When a coherent combination of endpoints is available the common-rate bound above gives a second menu depending on span. These are choices among computed predictions. Each requires only one additional scalar acquisition.

## Distinguishing prescribed rates from designed rates

The four-rate construction chooses the positive baseline after the rates have been prescribed. The geometric schedule uses the available bounds before selecting the rates. The two results are therefore compatible. With a floor on final compliance the mixed equation supplies an extra identifiable site, and with isolated defects a known intervening baseline link supplies the needed growth. For three arbitrary rates the short-span results reduce a possible counterexample to six positions with unequal interior products or a still wider span.
