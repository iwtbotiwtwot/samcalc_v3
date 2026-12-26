# Which junction controls distinguish every port on a chain?

Sean Brady

26 December 2026

## Abstract

We study a single diagonal entry of the inverse of a loaded adjacency pencil on an unknown finite tree. The vertices of degree at least three form a path after the intervening degree-two vertices are suppressed. The port may lie anywhere on the tree. Every fixed periodic rule for assigning load classes admits two inequivalent ports with identical responses, even for maximum degree three. In contrast, two independently variable loads suffice if the classes occupy nonempty contiguous blocks. The proof recovers the two interface pivots from the observable denominator and locates the port from the numerator. At known block sizes m,n, four intersecting sweeps use 4(m+n) distinct readings at generic settings. In an exact replay on 28 vertices, all 23 inequivalent placements are distinguished by 32 readings per port.

## 1. A single sensor and grouped controls

Let G be a finite simple unweighted tree with adjacency matrix A. A junction is a vertex of degree at least three. An ordinary arm is a path from a junction to a leaf with only degree-two interior vertices. A connector joins two junctions with only degree-two interior vertices. Count lengths in edges. Assume the junctions and connectors form a chain with at least two junctions. Lengths and arm multiplicities are unknown.

Place a sensor at an unknown vertex v. All measurements use this same port. For a drive x and diagonal load matrix U supported on the junctions the reading is

    R_v(x,U) = e_vᵀ (xI−A+U)⁻¹ e_v.

Junctions of the same class receive the same load. The desired output is the tree with its load classes and port, up to graph isomorphism preserving those data. In particular equal arms at the same junction may be permuted. We count exact scalar readings. A bound on their number does not fix the precision needed to distinguish nearby values.

### 1.1. The admissible drive

Let D≥3 bound the vertex degree. For reconstruction take

    x=t+1/t,      0<t≤1/√D,
    u≥0,          x+u≥2√(D−1) at each junction.                (1.1)

These inequalities keep the pencil positive definite. Root at a leaf and eliminate from the other leaves inward. Write r=√(D−1). A nonroot leaf has pivot x>r. A degree-two vertex retains pivot at least x−1/r≥r because t≤1/√D. A junction has at most D−1 children and retains pivot at least 2r−(D−1)/r=r. The root leaf then has positive pivot. This argument also permits the equality in (1.1).

The junction bound matters even with x>2. In the archived 39-vertex degree-four test [105.47], at x=5/2 and zero load the smallest eigenvalue lay in (−0.017,−0.016) and the port-four diagonal of the inverse was negative. Raising the load to one or increasing the drive to 17/4 restored positivity. We use (1.1) throughout the inverse construction.

### 1.2. Path elimination

Write P_j for the determinant of xI minus the adjacency matrix of a path on j vertices. Set P_{−1}=0 and P₀=1. Expansion at an end gives

    P_j=xP_{j−1}−P_{j−2}=t^(−j)(1−t^(2j+2))/(1−t²).

Put r_j=P_{j−1}/P_j for j≥0. Eliminating an ordinary arm of length l subtracts r_l from the junction diagonal. Eliminating the interior of a connector of length d subtracts r_{d−1} at each end and leaves off-diagonal −1/P_{d−1}. These identities follow by taking the diagonal and opposite-end cofactors of the interior path. They include d=1 with no interior. The squared coupling w_d=1/P_{d−1}² decreases strictly with d, so it determines d.

There is also a useful uniqueness property for ordinary arms [105.27–28]. Write q=t². The increments Δ_j=r_j−r_{j−1} are positive with

    Δ_{j+1}/Δ_j = q(1−q^j)/(1−q^(j+2)) < q.

If c_j counts the arms reaching distance j at a junction, the arm subtraction is Σ_{j≥1} c_j Δ_j. The chain uses at least one incident edge for a connector, so 0≤c_j≤D−1. If two finite sequences first differ at j, their difference at that place has magnitude at least Δ_j. The remaining difference has magnitude strictly less than (D−1)Δ_j q/(1−q)≤Δ_j. Thus the arm multiset is determined even with unbounded lengths. Successive integer parts after division by Δ_j recover the c_j. The exact remainder vanishes when the last arm ends.

## 2. Why periodic loads fail

### 2.1. Two ports on the same tree

Number the junctions from 0 through 7. Use the class word

    B A C B A C B A.

Place one degree-two vertex between each adjacent pair of junctions. Add leaves to complete each A junction to degree four and all B and C junctions to degree three. The resulting tree has eight junctions, seven subdividing vertices and thirteen leaves. Ports 2 and 5 are inequivalent. Any automorphism acts on the junction chain by identity or reversal, and the endpoint degrees are different.

Nevertheless the two ports have equal readings for every choice of the three class loads at every regular drive. For x≠0 eliminate the nonjunctions and multiply the remaining matrix by x. Each off-diagonal on the junction chain is −1. At a junction of class i the diagonal is x(x+u_i)−h_i, where h_i is the prescribed degree. Write P for the two-letter block BA in this paragraph. The full word is

    P C P C P.

Deleting either occurrence of C leaves two blocks, P and P C P, in opposite order. The two principal cofactors are therefore equal. The determinant in the denominator is common to both readings. The resulting rational identity extends to all regular settings. This argument does not depend on restricting the three loads to a single line.

### 2.2. Every fixed periodic assignment

Take an arbitrary periodic sequence of control labels and a multiple d≥3 of its period. Use the first 3d−1 labels. Its shape is again P C P C P with P of length d−1, where C denotes the label at position d in one-based indexing. The label C need not be distinct from the other labels.

Give every junction an ordinary arm. Its length is two at the first position of each P block and one elsewhere. Subdivide every connector once. At each endpoint add a leaf in place of the missing connector. All junctions now have degree three. The added leaf and the missing connector have identical diagonal subtraction 1/x. After elimination the reduced diagonal pattern repeats in the required blocks, and the off-diagonals agree. The same cofactor identity holds. Reversal exchanges an endpoint with arms of lengths one and two and an endpoint with two arms of length one, so the two marked positions cannot be equivalent. This resolves the periodic assignment question [105.51, M37].

In particular one common class cannot suffice for arbitrary chain lengths, even with free choice of drive. The next construction uses two classes with a single change along the chain.

## 3. Reconstruction across one boundary

**Theorem.** Suppose at most J junctions form a chain, with the nonempty first and second blocks assigned loads a and b respectively. Neither the block sizes nor the port location need be known. At a fixed drive satisfying (1.1), the readings on any Cartesian grid of 2J+1 distinct admissible values of each load determine the entire marked rooted tree.

### 3.1. Reduction to a tridiagonal pencil

Eliminate all nonjunctions. Write the reduced matrix as M, with diagonal blocks A=aI+H_A and B=bI+H_B of sizes m,n. Their only connection is an off-diagonal −√w between interface vertices i and j. Retain all connector diagonal corrections, including those of the boundary connector. Let P_A=det A, and Q_A be its cofactor at i. Define P_B,Q_B similarly at j. Then

    D(a,b)=det M=P_A P_B−w Q_A Q_B,
    R_v=c+v₀ᵀ M⁻¹ v₀.                                        (3.1)

Here c is zero for a junction port and otherwise the local inverse diagonal in the eliminated path. For a junction the vector v₀ is its unit vector. For an ordinary arm it has one positive entry at the attached junction. For a connector it has positive entries at its two neighboring junctions. These statements follow by block inversion. All the eliminated paths have x>2, so their inverse entries are positive. Neither c nor v₀ depends on the loads.

The degrees in each variable of numerator and denominator are at most J. If two candidate functions agree on the stated grid, their cross difference is a polynomial of degree at most 2J in each variable vanishing there. Interpolation in one variable and then the other makes this polynomial identically zero. We must still show that the function determines the full determinant.

### 3.2. Every factor is visible

The endpoint continuant recurrence, with nonzero couplings, shows that P_A and Q_A are coprime. Otherwise a common root would propagate to the empty determinant one. The same holds for B. By (3.1) there is no nonconstant factor of D in just a or just b. For example a common zero in a for every b would annihilate both coefficients P_A and wQ_A since P_B and Q_B have distinct degrees.

At any zero of D the kernel of M is one-dimensional: its first coordinate determines the rest by the chain recurrence. The adjugate is therefore a nonzero scalar times zzᵀ, where z is a kernel vector. This is the ordinary transpose, also at complex parameters. If an irreducible factor cancelled, v₀ᵀz would vanish identically along that factor. Normalize z at the outer A end to one, possible since a zero first coordinate would propagate along the path. Through the last A vertex the kernel coordinates are polynomials of strictly increasing degree in a. The equation at that last vertex gives the first B coordinate as a polynomial of one higher degree in a.

For support within A, or across the boundary, v₀ᵀz is consequently a nonzero polynomial in a alone. It cannot vanish along any factor of D. For support within B start at the other end. This exhausts the possibilities. No irreducibility assumption on D is needed, and a repeated factor could not lose even one copy. The reduced denominator normalized at its leading mixed term is precisely D.

### 3.3. Recovering the chain

The bidegree gives m,n. The coefficient of b^n is P_A and the coefficient of a^m is P_B. The coefficient of a^(m−1)b^(n−1) in P_A P_B−D is w because the endpoint cofactors are monic. Divide this difference by w and read its leading coefficients to recover both Q_A and Q_B.

Start at the interface on each side. The successive pivot ratios have the form

    Z(u)=u+λ−w_d/Z_next(u),       Z_next(u)=u+O(1).

Initially Z is P_A/Q_A or P_B/Q_B. The constant term at infinity after subtracting u gives λ. The coefficient of 1/u is −w_d, identifying the next connector and its length. Invert the remaining fraction to recover Z_next. At the outer end the remainder is identically zero. This determines every diagonal and squared coupling. Recover the boundary length from w as well. Subtracting each true diagonal and its known connector corrections from x leaves exactly the sum of the ordinary arm contributions. Section 1.2 recovers their lengths.

### 3.4. Locating the sensor

Let both loads tend to infinity to read c. Next let b alone tend to infinity and expand in 1/a. The coefficient of 1/a is the squared norm of the A part of v₀. Interchange the loads for its B part. If both are positive the port lies on the boundary connector, and those two norms determine the positive entries at i and j.

If the support lies wholly in A, the coefficient of 1/b at fixed a in (3.1) is

    w(v₀,Aᵀ A⁻¹ e_i)².

This follows by taking the Schur complement of B. Choose the positive square root at admissible a. Expanding at infinity recovers all moments v₀,Aᵀ H_A^k e_i with known alternating signs. The first m endpoint vectors H_A^k e_i, 0≤k<m, form a basis: the newly reached coordinate at each step is a product of nonzero off-diagonals. Thus the vector is recovered. The B case follows from its own interface.

An entry one at a single junction identifies that junction. At distance h on an ordinary arm of length l the entry is

    P_{l−h}/P_l = t^h(1−t^(2(l−h+1)))/(1−t^(2(l+1))).

It lies between t^h(1−t²) and t^h. The ranges for successive h are disjoint because 1−t²>t under (1.1). For fixed h the entry increases strictly with l. On a connector the ratio of endpoint entries P_{d−h−1}/P_{h−1} decreases strictly with offset h. Only permutations of identical arms remain. This completes the reconstruction and establishes that two classes are sharp in number among static assignments for unbounded chains.

## 4. Four intersecting sweeps

The Cartesian grid in §3 is sufficient even if a particular line loses a pole. Using the rank-one connection between the two blocks, four well-chosen lines suffice [M46–47].

### 4.1. Recovering both monic pivots

Write Z_A=P_A/Q_A and Z_B=P_B/Q_B. At fixed b₁,b₂ vary a, and at fixed a₁,a₂ vary b. Choose two distinct values on each axis and include all four intersections. Suppose first that no denominator loses degree under restriction to any of these lines. Let L_j(a) be the monic denominator at b_j, and K_i(b) the monic denominator at a_i. Equation (3.1) gives

    L_j=P_A−w Q_A/Z_B(b_j),       K_i=P_B−w Q_B/Z_A(a_i).

The reciprocal of a pivot is an inverse diagonal. Its derivative in the common load is the negative squared norm of an inverse column. Thus each pivot is strictly increasing on the admissible range. Normalizing the differences L₁−L₂ and K₁−K₂ to be monic recovers Q_A and Q_B.

Write P_A=L₁+s Q_A. At the intersections along b₁ the full determinant satisfies P_B(b₁)L₁(a_i)=P_A(a_i)K_i(b₁). Consequently

    P_A(a₁)/P_A(a₂)=L₁(a₁)K₂(b₁)/(L₁(a₂)K₁(b₁)).

Substitution determines s by a linear equation. Its coefficient cannot vanish because L₁/Q_A is a strictly increasing pivot minus a constant. Interchanging the roles of the two loads recovers P_B. Finally w=s Z_B(b₁). Section 3.3 now determines the tree. This calculation uses no pairing of poles between lines.

### 4.2. Recovering the port from the same lines

The lines supply the two values R(a_i,∞) and the two values R(∞,b_j) by rational evaluation at infinity. The first pair is constant precisely when the A component of v₀ is zero: the derivative of its quadratic form in A⁻¹ is strictly negative otherwise. The second pair tests the B component.

If both vary, the support straddles the interface. The first pair has the form c+v₀,i²/Z_A(a_i) and determines c and v₀,i². The second gives the remaining entry. If only A varies, write v_A for that component. Subtracting the two lines at fixed b gives

    R(a,b₁)−R(a,b₂)
      = w(v_Aᵀ A⁻¹e_i)²
        × [1/(Z_B(b₁)−w/Z_A(a)) − 1/(Z_B(b₂)−w/Z_A(a))].

The bracket is known, finite and nonzero at admissible settings. Its removal gives the square of the transfer from the interface. Selecting the positive root and expanding at infinity gives the endpoint moments of §3.4, which recover v_A. The calculation from the B side applies when only B varies.

### 4.3. How many settings are exceptional?

For fixed b, eliminating B replaces A by A−w e_i e_iᵀ/Z_B(b). This is a scalar translate of a real symmetric irreducible tridiagonal matrix. Its eigenvalues are simple by the endpoint recurrence. The effective sensor is

    v_A + √w e_i e_jᵀ B⁻¹ v_B.

If the support is purely in B, this vector is a positive multiple of the endpoint vector, so every pole is visible. Otherwise a missing pole α must be a root of the polynomial in the kernel argument of §3.2, including the first B coordinate when needed. That polynomial has degree at most m and is independent of b. At such a root Q_A(α) cannot vanish, since it is coprime to P_A. The equation Z_A(α)=w/Z_B(b) admits at most one safe b by strict monotonicity. Thus at most m admissible b values can lose a degree on an a sweep, and at most n admissible a values can do so on a b sweep.

When the drive is rational, the exceptional α have algebraic degree at most m. The equation for b has degree n over the field of α. Any admissible real b of algebraic degree greater than mn is therefore safe from this loss. The same holds on the other axis. For example, given J, choose two distinct large positive integer translates of the real root of z^(J²+1)=2. Its degree follows by Eisenstein's criterion at two. This is a deterministic option when algebraic inputs and exact outputs are available.

### 4.4. Reading counts and a stopping rule

For known sizes, interpolate each a line at 2m+1 points and each b line at 2n+1. Each rational function has degrees at most its block size in both numerator and denominator. The four intersections are shared. The total number of distinct readings is

    2(2m+1)+2(2n+1)−4=4(m+n).

A deficient degree can be detected and that line replaced. The count is for four nondeficient sweeps. Drawing fixed values independently from continuous distributions on the admissible range avoids all exceptional settings almost surely.

With no size bound, one can count the visible poles on each line [105.57, M30]. Start at an admissible load u₀. Congruence by the inverse square root of the starting matrix turns any further load increase y into the addition of y times a positive semidefinite matrix to the identity. By spectral decomposition the reading is

    f(y)=c₀+Σ_{l=1}^q c_l/(y+λ_l),

with distinct positive λ_l and strictly positive c_l. Use two disjoint increasing lists of nonnegative points s_i and t_j. The matrix with entries (f(s_i)−f(t_j))/(t_j−s_i) factors into two Cauchy matrices with the positive weights between them. For lists of size d its rank is min(d,q). To see the lower bound, take a minor of that size and expand over pole subsets. The Cauchy determinant formula gives the same sign for every nonzero summand. At the first deficient rank, q=d−1. The 2q+2 readings already collected suffice to interpolate the function.

On generic lines the pole counts give the actual block sizes. Include the two prescribed intersection points on each line in the first lists and extend the lists as needed. The four sweeps then cost at most 4(m+n)+4 distinct readings almost surely. This stopping rule uses exact rank. An error tolerance for approximate data would require additional information about the separation of the poles and the sizes of their residues.

## 5. The same tree under two protocols

### 5.1. Measuring the periodic equality

Use the tree of §2.1, with junction labels starting at zero. Along the periodic loading ray let A,B,C have slopes 1,2,3 respectively, multiplied by y. After deletion of port v write B_v for the incidence matrix from the surviving seven junctions to the twenty other vertices. The physical cofactor is

    x^13 det(x²I−B_v B_vᵀ+xy diag(slopes)).

The exponent thirteen results from eliminating twenty vertices and clearing seven factors of 1/x. A direct submission of each of four 27-dimensional deleted pencils returned REFUSED with the message “Invalid exact matrix”. The message gives no particular dimension limit. The seven-dimensional reduction above permitted the same comparison using exact parametric characteristic polynomials.

The full coefficient arrays at ports 2 and 5 agreed. In the stored order the first row in each case was

    [−3146, 13915, −24255, 21703, −10763, 2958, −420, 24].

As a control, add y at the leftmost junction alone. The second entries of the two rows become 15059 and 15070. The resulting rational functions differ. This control separates the exhibited ports at generic parameters. The all-load equality before adding the tag follows from §2 independently of the particular ray.

### 5.2. Moving to one boundary

Give the first four junctions load a and the last four load b. For this subdivided tree use reduced coordinates z=x²+xb and y=x(a−b). The deleted determinants differ already at z⁶y, with coefficients 3 and 4 at ports 2 and 5 respectively. Their columns at y=0 still coincide. In coordinates U=z+y and V=z the full determinant gives the following interface polynomials in increasing powers of their respective variables.

|Polynomial|Constant|Linear|Quadratic|Cubic|Quartic|
|---|---:|---:|---:|---:|---:|
|P_A|79|−116|60|−13|1|
|P_B|105|−146|70|−14|1|
|Q_A|−30|31|−10|1|—|
|Q_B|−29|31|−10|1|—|

The leading mixed coefficient of P_A P_B minus the full determinant is one in these rescaled coordinates. Successive pivot removals give the physical degree sequence 3,4,3,3,4,3,3,4. This first calculation used the determinant directly. To check recovery from scalar observations, separately sample the physical tree by leaf elimination at x=17/4 and a,b=0,…,8. For each of the two ports the 81 equations in 50 numerator and denominator coefficients of bidegree at most (4,4) have rank 49. Normalizing the leading denominator term recovers the same degree sequence and selects the correct port uniquely within the subdivided, leaf-padded model.

### 5.3. All sensors and a single-setting comparison

At x=17/4 fix each load in turn at zero and one and sweep the other from zero through eight. These are precisely 32 settings. No sweep lost degree at any of the 28 ports. The reconstruction recovered the boundary coupling and the eight degrees at every placement. Exactly 23 response rows were distinct. The only repeated rows corresponded to the following groups of leaves sharing a junction:

    {15,16},   {17,18},   {21,22},   {25,26,27}.

For each pair of distinct response rows normalize its absolute gap at a setting by its largest gap across the 32 settings. Among the 378 unordered physical pairs, six were identical at every setting and were omitted. Over the other 372, maximizing the least normalized gap selected (a,b)=(2,0). The limiting pair was (6,12), retaining 0.0920583813444531 of its sampled maximum. Only (0,0) and (1,1) had zero minimum. This selection uses the completed table and compares against sampled maxima. It describes a finite choice of setting once the candidate tree is known.

## 6. Alternative ways of sharing controls

### 6.1. One coded rational setting

With exact arithmetic one can encode the whole two-block experiment in a single reading [105.29, M44]. This construction fixes the drive as well as both loads. For degree bound D and junction bound J set

    B=JD+2,        C=2^B [3(D+1)]^J,        H=2C²,
    a=H+1,         b=a^(2J+1),               M=1+D+H b^(2J),
    x=M+1/M.

The numbers are independent of the lengths of the arms and connectors. We show that distinct marked rooted trees in §3 have distinct readings at this setting.

For a full or vertex-deleted determinant on n remaining vertices set x=t+1/t and multiply by t^n(1−t²)^B. Keep the original junction designations after deletion. The resulting polynomial in t,a,b has integer coefficients with absolute sum at most C. To see this, a permutation contributing to a forest determinant has only fixed points and disjoint edge transpositions. Record the chosen matched edges incident to junctions first, in at most (D+1)^J ways. Each such edge contributes −t² and each remaining unmatched junction contributes 1+t²+ut for u equal to a or b. Removing the junctions and possibly an extra port leaves at most B ordinary path components. The nonjunctions consumed by the chosen matched edges are at their ends. A residual path of l vertices contributes (1−t^(2l+2))/(1−t²). Clearing its denominator and the unused factors of (1−t²)^B costs at most 2^B in coefficient norm altogether.

The ratio of normalized deleted to full determinants times t is the reading. A cross difference of two such ratios has coefficient norm at most H after removing the common t, and total load degree at most 2J. It is nonzero by §3. The substitution b=a^(2J+1) encodes distinct load monomials by distinct exponents. A nonzero coefficient of a power of t cannot vanish at a=H+1 because its highest term dominates the others. The resulting polynomial in t has norm at most H b^(2J). At t=1/M the lowest nonzero term dominates all higher terms. The setting satisfies (1.1) and retains every distinction.

Enumerating candidate trees in increasing order will therefore reach a unique matching type in finite time for data in the stated class. Both the integer sizes and the precision needed for the reading can be substantial. The four-sweep construction instead gives a direct inversion at a chosen drive. The companion paper on branching trees treats a further alternative for selecting rational controls within a prescribed box [M67–70].

### 6.2. A nonperiodic class condition

Suppose that the junction classes have already been assigned, without a single boundary. Consider the following condition on every candidate chain. Equal-length nonempty blocks that are adjacent or separated by one junction have different vectors of class counts. This condition concerns the sequence of classes along the chain, without the intervening ordinary vertices.

Eight classes suffice for arbitrary finite lengths [105.50]. Use the four-letter word without abelian squares from the Keränen construction cited there. Double each letter and give its two copies distinct parity labels. For two adjacent blocks of odd length the parity counts differ. For adjacent blocks of even length, selecting one parity gives adjacent equal-length blocks in the original word. For a gap of one junction select the parity opposite that gap. The two selected blocks are again nonempty, adjacent and equal in length. In each case equality of class counts is excluded. The reconstruction below needs only the stated count condition and can be used with any assignment satisfying it.

Assign the eight classes distinct primes p_c from 2,3,5,7,11,13,17,19. On sweep r=0,1,2,3 load class c by p_c^r y. Use 2J+1 distinct nonnegative y values satisfying x+y≥2√(D−1) on each line. The largest slope is 6859. Determinant multilinearity gives numerator and denominator degrees at most J on each sweep, so the readings determine each rational function and its Laurent coefficients at infinity. The stopping rule of §4.4 can also be used, with separate visible pole counts q_r giving a total at most Σ_r(2q_r+2).

### 6.3. Decoding two directions

Form S=x−1/R_v and eliminate the sensor. If it is a junction, the linear term in y is −p_c^r y. The slope identifies the class and the constant gives the incident diagonal subtractions. If the sensor lies between a leaf and a junction at distance h from the junction, its first inverse-load term is w_h/(p_c^r y). The constant contains the path corrections on the two sides of the removed sensor. The first term identifies h, so removing r_{h−1} from the constant determines the length of the opposite tail. Subtract the constant from S and divide by w_h to expose the inverse pivot of the approached junction. Inverting that pivot and removing its known load gives the next two directions. If the port lies in a connector the two first terms have different classes by the count condition. They give the two distances and determine the connector. In these operations, a cut at a sensor temporarily changes a neighboring diagonal. Keep the path correction for that cut during decoding, then restore the physical connector or ordinary arm when reporting the lengths.

Here is the general step. On both directions subtract the contributions from already exposed sites, retaining their actual reduced diagonals in the cut problem. For a new site at depth j the first possible round trip has degree 2j−1 in inverse loads. This follows by expanding the inverse of the sum of a diagonal load matrix and a fixed tridiagonal matrix in powers of the inverse loads. Each visited junction contributes its inverse load. A shortest trip visits the preceding sites twice and the new site once. Its coefficient is the product of the squared couplings along the direction, including the first coupling. If v counts the preceding j−1 classes and i is the new class, the exponent vector is

    e=2v+e_i.

At the next degree 2j the trip has one extra diagonal stay. Subtract the stays at known sites. The remaining coefficient is the negative new diagonal times the shortest coefficient, with exponent vector 2(v+e_i). The count condition distinguishes the two direction prefixes at every positive length. For j=1 the two initial classes differ. For j>1 the unique odd component identifies i and the previous count vector identifies its direction. A missing shortest term means that the direction has ended. At each level these data give the new couplings and diagonals, and the ordinary arms follow by §1.2.

To recover the monomials from four sweeps, each layer has measurements of the form

    m_r=Σ_e a_e b_e^r,        b_e=∏_c p_c^(−e_c),        0≤r≤3.

There are at most two terms. Prime valuations distinguish every base. Two different lists could differ on at most four bases, and the first as many moments as distinct bases give an invertible Vandermonde matrix. This includes signed coefficients. For a genuine two-term list the determinant m₀m₂−m₁²=a₁a₂(b₁−b₂)² is nonzero even when m₀ vanishes. Zero stay coefficients are allowed because their support has already been recovered at the preceding degree. The same two-term calculation supplies the initial distinction between an arm and a connector [M29–30].

### 6.4. Two sweeps over a fixed number field

For rational t, use slopes √p_c and p_c√p_c on two sweeps with rational y. The readings belong to the field generated by the eight square roots. It has degree 256 independently of the number of junctions. Indeed, if a new square root belonged to the preceding field, every sign-change automorphism would take it to itself or its negative. It would therefore be a rational multiple of a single square-root basis monomial, contrary to prime valuations. Inductively the independent sign changes give the required basis.

Put d_v=∏ p_c^(−v_c). At the shortest layer the contributions from a given direction are

    a d_v/√p_i,        a d_v³/(p_i√p_i),

with rational positive a. Distinct i occupy independent square-root components. Within each component scale out the known factors. At most two directions remain and their earlier count vectors v,w distinguish them at j>1. The coefficient matrix has determinant d_v d_w(d_w²−d_v²)≠0. At j=1 the two classes already differ. For the stay layer the full count vectors are known and distinct, so the same two equations recover the diagonal contributions directly. This replaces the four rational sweeps by two field-valued sweeps [M36]. It assumes access to exact field coordinates.

## 7. Choosing a protocol

The periodic example and the single-boundary theorem use the same observation law. They differ in which junctions share a load. Periodic repetition allows two deletions to exchange identical determinant factors. One boundary instead exposes two endpoint pivots, from which the remainder of the tree and the sensor are recovered.

|Available information|Design|Exact readings sufficient|
|---|---|---:|
|Junction cap J, one boundary|Cartesian grid|(2J+1)²|
|Block sizes m,n, one boundary|Four nondeficient sweeps|4(m+n)|
|One boundary, no size bound|Generic sweeps with rank stopping|4(m+n)+4 almost surely|
|Junction cap J, drive selectable|Coded rational setting|1|
|Eight classes satisfying the count condition|Rational slopes|4(2J+1)|
|Same assignment and rational t|Square-root slopes|2(2J+1)|

The count of two independent classes in the boundary design is sharp for static assignments over chains of unbounded size. Which sampling schemes offer the best separation under a specified precision budget remains a separate question. The finite margin in §5.3 concerns the 28-vertex tree only.

## Reproduction and sources

Paths below start at the Run 109 directory `peers/ONE/`. The parent index records all request, admission and return paths and the native return digests.

* **105.n** refers to ONE-n in `../../../../Run_105/duck_run_20261226T034032Z/peers/ONE/RESULTS_INDEX.md` and the adjacent `REPORT.md`. Sections 27–31 cover path reduction and the rational encoding. Sections 46–47 give the corrected positivity condition and the negative example. Sections 49d–51 give the repeated-label construction, the reference to the four-letter word and the periodic question. Section 57 gives the stopping rule.
* **M numbers** refer to `MANUSCRIPT_INDEX.md` entries M29–30, M35–48 and M70. The Run 109 engine was Duck 2.3.5, core 0.11.3, IRONCLAD-R32. The native operation for the polynomial checks was GEN3_PARAMETRIC_CHARPOLY. The four ONE109_CHAIN jobs returned REFUSED. The four ONE109_RED jobs and three ONE109_CUT jobs returned COMPLETED. All eleven were ordinary submissions without a control_outcome field. The tagged comparison is a mathematical control.
* The physical tree is specified by `periodic.py` and `periodic_tree.json`. The reduction and its verification are in `reduced.py`, `verify_chain.py` and `chain.log`. The boundary comparison uses `cut.py`, `verify_cut.py` and `cut.log`.
* The independent scalar reconstruction uses `interpolate_cut.py`, `grid2.csv`, `grid5.csv` and `interpolate.log`. The all-port experiment uses `sweep.py`, `sweep.csv` and `sweep.log`. The sampled gap comparison is reproducible from `coverage.py`, `coverage.csv` and `coverage.log`. These scripts use exact rational arithmetic.
