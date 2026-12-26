# Recovering a branching tree from repeated path loads

Sean Brady

26 December 2026

## Abstract

A single unknown sensor records one inverse diagonal of a loaded tree. We consider two placements of the controls. In the first, individually marked terminal junctions determine the whole tree if at most one terminal is unmarked. Two omissions can conceal a branch from every exterior measurement. In the second, each directed path of junctions shares a load and a reference junction receives an additional scalar tag. Two background settings and one-path perturbations recover the path ancestry, connector lengths, ordinary arms and sensor position. We examine how the reference can be calibrated and compare exact rational and algebraic readings on a tree with 36 vertices.

## 1. What the sensor measures

Let a finite simple unweighted tree have adjacency matrix A, maximum degree at most D≥3 and between two and J vertices of degree at least three. Call those vertices junctions. Contract each path between successive junctions to a connector, recording its original length in edges. The resulting junction tree can branch arbitrarily. The remaining paths from junctions to leaves are ordinary arms. A terminal junction is a leaf of the junction tree.

With diagonal loads U on the junctions, the measurement at vertex v is

    R_v=e_vᵀ G e_v,       G=(xI−A+U)⁻¹.

We assume exact readings and seek the tree and the port up to isomorphism preserving the prescribed controls. Fix x=t+1/t with 0<t≤1/√D. At every junction take u≥0 with x+u≥2√(D−1). Rooting at a leaf and eliminating the other leaves inward keeps all nonroot pivots at least √(D−1): a junction has at most D−1 children, and an ordinary interior vertex has one. The inequality x≥√(D−1)+1/√(D−1) gives the latter step. The last pivot is positive. Since the pencil is positive definite with negative edge entries on a connected graph, its inverse is strictly positive. For example, scale by its positive diagonal to write the inverse by a convergent series of nonnegative walks.

### 1.1. Information preserved by path elimination

Set P_{−1}=0, P₀=1 and P_j=xP_{j−1}−P_{j−2}. This is the determinant recurrence for an unloaded path. For j≥0,

    P_j=t^(−j)(1−t^(2j+2))/(1−t²),        r_j=P_{j−1}/P_j.

The reduced junction matrix has diagonal u_i+λ_i and off-diagonal −b_d on a connector of length d, where

    λ_i=x−Σ_{arms at i} r_l − Σ_{connectors at i} r_{d−1},
    b_d=1/P_{d−1},             w_d=b_d².

These formulas follow by taking the endpoint diagonal and opposite-end cofactors of each eliminated path. The diagonal correction stays in place if a junction is subsequently removed by taking a principal submatrix. Since w_{d+1}/w_d=r_d²<t²≤1/D, the squared coupling determines d.

Once all incident connectors are known, the arm subtraction at i is known. The increments Δ_j=r_j−r_{j−1} have ratio Δ_{j+1}/Δ_j<t², directly from the formula for P_j. The subtraction equals Σ c_j Δ_j, where c_j counts arms of length at least j. There are at most D−1 since every junction has an incident connector. The tail after j is strictly less than Δ_j. Taking successive integer parts after division by Δ_j recovers every c_j. Exact termination occurs at zero remainder. These identities are shared with the chain reconstruction [ONE-A, §1].

### 1.2. Recovering an unobserved reference entry

At a fixed load configuration add s to a single junction i. The rank-one inverse update gives

    R_v(s)=G_vv−s G_vi²/(1+sG_ii).

Let B and C be the decreases at s=1 and 2 from the baseline s=0. Then C>B>0 and

    G_ii=(2B−C)/(2(C−B)),           G_vi=√(B(1+G_ii)).

The positive root is fixed by the preceding positivity argument. Both entries are recovered without moving the sensor. Later we return to how many tag values are needed when the baseline is unknown.

## 2. All but one terminal

**Terminal reconstruction theorem [105.33–34].** Mark m terminal junctions individually, leaving at most one unmarked. At each of 2J+1 distinct admissible common loads measure a baseline, extras one and two at each marked terminal and a simultaneous extra one on each unordered pair. The resulting

    (2J+1)[1+2m+binom(m,2)]

readings suffice for reconstruction. For m≥2 the count can be reduced to

    1+2m+binom(m,2)+2J(4m−2).                                 (2.1)

The assignment assumes access to those terminals. No junction distances, path lengths or location of the sensor are supplied.

### 2.1. From one diagonal to a boundary matrix

Let b_i=G_vi, known from §1.2. For two tagged sites i,j set a=1+G_ii, d=1+G_jj and c=G_ij. The decrease under the joint unit tag is

    Δ=(d b_i²+a b_j²−2c b_i b_j)/(ad−c²).

This follows from the two-column inverse update. Its derivative in c equals

    −2(d b_i−c b_j)(a b_j−c b_i)/(ad−c²)².

Both factors in parentheses are positive because they are positive multiples of transfers after the other single tag. Thus the physically allowed value is the smaller quadratic root. This recovers the tagged boundary matrix at each common load u. After path elimination its entries are entries of (uI+K)⁻¹, with K the unloaded reduced junction matrix. They are rational with numerator degree at most J−1 and denominator degree at most J. The port transfers are of type at most (J,J) by expansion in the loaded diagonal positions of the original minors. Cross multiplication at 2J+1 points determines all these functions even with cancellation.

The smaller measurement list in (2.1) follows from a tree identity [105.48]. At the first load recover the full boundary matrix. Root at tag 0. For nonanchor tags form

    Q_ij=G_ij G₀₀/(G₀ᵢ G₀ⱼ).

If k is the last common ancestor of i and j, then Q_ij=G_kk G₀₀/G₀k². Indeed G_ab=G_ak G_kb/G_kk whenever k separates a and b, as follows by eliminating both sides at k. This ratio increases strictly down each root path: each edge multiplies it by the reciprocal of a squared normalized correlation, greater than one by positivity of the two-by-two principal minor.

Consequently the nonanchor descendants of k are exactly the tags l with Q_il≥Q_ij, using Q_ii for the endpoint. The comparisons all occur on the path to i, so a numerical tie between unrelated ancestors cannot merge them. These descendant sets persist across common loads. At each later load use the m−1 anchor pairs and one representative for each branching ancestor, of which there are at most m−2. Their ratios fill the omitted entries. Adding the baseline and 2m individual readings gives (2.1).

### 2.2. The subtree spanned by the labels

At junction-tree distance l, the first nonzero term of G_ij at infinity is u^(−l−1) times the product of positive couplings along the unique shortest path. This follows by expanding in powers of −K/u. Hence the terminal distance matrix is known in numbers of junction edges.

Construct the minimal subtree S spanning the labels. For each pair i,j place points at all integer positions a along their path. The distance of such a point to tag b is

    max(dist(i,b)−a, dist(j,b)−dist(i,j)+a).

Projection of b onto the path gives the formula. Merge identical distance vectors and join vectors at maximum coordinate difference one. The maximum coordinate difference equals tree distance because the path between any two vertices of S extends at both ends to tags. For one label S consists of that vertex. Outside S there is at most one attached path: a second attachment or an exterior branch would require two unmarked terminals.

### 2.3. Removing leaves without losing the missing path

Maintain the inverse on the current observed boundary. For a leaf i of the remaining S read

    G_ii = 1/u − λ_i/u² + (λ_i²+Σ_j w_{d_ij})/u³ + O(u^(−4)).

There is either one neighbor or a second neighbor on the missing path. A sum of two weights whose larger member is w_d is strictly above w_d and at most 2w_d. This is below w_{d−1} when d>1. Thus the sum cannot be mistaken for a single connector. If two neighbors remain, postpone i and remove another leaf. At most one leaf can be blocked. For a single neighbor the weight gives the length.

For an actual leaf i with parent j the row equation at i gives

    G_jk=((u+λ_i)G_ik−1_{i=k})/b_d.

Apply it to all current boundary indices including i. Symmetry then supplies G_ij, allowing the same equation with k=j. Add j to the observed set. Remove i by replacing the remaining entries with

    G_kl−G_ki G_il/G_ii.

This is the inverse on the principal matrix with i deleted. The original λ values are therefore retained. When S shrinks to a singleton, a positive remaining weight continues along the missing path and zero ends the procedure. The arm calculation of §1.1 now completes the graph.

### 2.4. Locating the port

From each G_vi take the leading inverse-load exponent minus one, called h_i. For a junction or an arm attached there it is the distance from the junction to i. For an interior point of a connector it is the smaller endpoint distance to i. Compute the minimum over all i,j, allowing equality, of

    h_i+h_j−dist(i,j).

It equals −1 for a connector in S, zero for a projection onto a vertex of S and twice the offset for a junction projection beyond S. For a connector in S add one half to all coordinates to recover its midpoint distances. Beyond S there is a unique additional path, and the nearer endpoint of a connector gives the same vector as the connector interior.

Choose a tag on the nearer side and divide the leading transfer coefficient by the corresponding coefficient at the projected junction. The multiplier equals one at the junction. At distance h on an arm of length l, or on a connector with l internal sites, the multiplier is P_{l−h}/P_l. This lies between (1−t²)t^h and t^h. Successive ranges are disjoint since 1−t²>t. At fixed h the multiplier increases strictly with l. To distinguish an arm from an outward connector having the same leading term, subtract the predicted near-end transfer. A connector retains a positive contribution from its other endpoint. Equal arms at the same junction are interchangeable.

### 2.5. A branch that delays removal

In a 30-vertex example with seven junctions the tagged terminals were 0,1,2. The recovered connectors, in endpoint and length order, were

    (0,3,3), (1,3,1), (2,4,2), (3,4,4), (3,5,2), (5,6,1).

After removing 0,1,2 the residual sum of squares at 3 was w₄+w₂. At x=17/4 it equals 1060880/19088161. The procedure postponed 3, removed 4 and followed lengths two and one to unmarked terminal 6. The sensor lay one edge into the connector from 3 to 5. The earlier locally positive pilot at x=5/2 gave 244/1445 for the same test. The larger drive implements the uniform degree-four condition [105.35,54–55].

In a separate 39-vertex experiment with 15 junctions and eight tags the first load exposed six branching ancestor classes. For each of 30 subsequent loads, seven anchor pairs and six representatives replaced 28 pair readings. The experiment used 945 settings in place of 1395. Independent dense interval inversions covered 72 upper-triangle entries at the first and last loads, with the remaining withheld comparisons documented in [105.55b].

## 3. Two unmarked terminals can conceal a branch

For any k≥2 form a chain of three junctions L,C,R with both connector lengths k+1. Give each junction two leaves and give R one additional arm of length k−1. This tree has 3k+8 vertices and maximum degree four. Compare the port one edge from C toward L with the port k edges from C toward R. They are inequivalent by distance to the middle junction.

Let a=r_k, b=r_k−r_{k−1} and U=x+u−2r₁−2r_k for a common junction load u. The path determinant recurrence gives w_{k+1}=ab and w_k=b/a. After either port is removed, the isolated junction has pivot U+a+b. The remaining two junctions have diagonal entries U+a,U+b and squared coupling ab. Their inverse diagonals are

    G_a=(U+b)/[U(U+a+b)],        G_b=(U+a)/[U(U+a+b)].

In x−1/R_v the common term r_{k−1} may be subtracted. The two remainders are then

    G_a + w_k/(U+a+b),           w_k G_b + 1/(U+a+b).

Equality follows from b=w_k a. Since it is a rational identity, it holds at all regular drives and common loads. At k=2, x=5/2 and u=1 both readings are 84410/133089. The archived native deleted characteristic polynomials agree coefficient by coefficient. Changing the load rule to degree minus two yields the distinct values 4379430/7528247 and 4326630/7528247 [105.30,32].

Now attach the same exterior tree by one edge at either of the two ports. The attachment turns that port into a junction. Its new common load changes the two equal input responses by the same rank-one transformation. Eliminating the hidden part therefore presents the same scalar to the exterior, even when the exterior tags are varied independently. Leave L and R unmarked. For an exterior consisting of a marked junction with two leaves, its physical distance to C is either 2 or k+1. The junction C is recognizable as the unique vertex of degree two in the junction tree. Thus two different marked trees have identical readings at every exterior port [105.36].

A control isolates the role of actuator location [105.53]. Measure at an exterior leaf with x=10/3, u=1 and k=2. Adding one unit at the exterior junction gives 10320714183/32235989620 for both trees. Moving that increment to L gives

    1086375609489/3332663197360   and   271722019566/833550620215.

For k=2,3,4 all positive tested exterior increments tied, and the same positive increments at L separated the attachments. The experiment recorded 36 verified solves including the zero settings. The obstruction concerns arbitrary omission of two terminal tags. The next design changes how controls are assigned throughout the tree.

## 4. One load per directed path

Select a reference junction r, orient the junction tree away from it and partition all other junctions into directed paths. Give each path a separate label and one shared load. A path may contain several branching junctions, and any number of side paths may begin at its vertices. The experimenter supplies the label set and the assignment rule. Recovering the incidence, lengths and within-path ordering is part of the problem. If one child continues the parent's path at each nonleaf other than r, each resulting path ends at a different outward leaf. This uses exactly as many path labels as outward leaves.

Keep the reference load fixed at an admissible baseline u and temporarily use its three extra settings 0,1,2. Section 1.2 recovers G_rr and the positive G_vr. We first describe the information in the multivariate rational functions, then recover it from a small set of lines.

### 4.1. Reading the ancestor relation

For a path label d with load u_d the derivative is

    ∂G_rr/∂u_d = −Σ_{j in d} G_rj² < 0.

Send the load of a different path c to infinity. The remaining inverse on the reference component is that of the principal matrix after deleting c, with the original diagonal corrections retained. The derivative for d vanishes in this limit exactly when c separates d from r. Thus the strict ancestry relation among paths is observable. These are operations on rational functions. No derivatives need to be measured.

Sending all path loads to infinity in S=1/G_rr gives the reference pivot λ=u+λ_r. Hold only one path load finite. A change from λ occurs precisely for a path starting at a child of r. It equals the negative of the incoming squared coupling times the endpoint inverse of the isolated tridiagonal block. Its first inverse-load coefficient gives the coupling and the pivot recursion recovers the entire block. In detail, for an endpoint pivot Z the expansion

    Z(y)=y+λ_i−w_d/Z_next(y),      Z_next(y)=y+O(1)

gives both the diagonal and the next squared coupling. Invert the remainder after their removal and continue until it vanishes.

An immediate descendant path appearing at position i along an isolated block changes that site's diagonal by −w times its own endpoint inverse. If G^c denotes the isolated block inverse, the coefficient of the first inverse power of the descendant load in the change of the block's endpoint reading is w(G^c_{1i})². The leading order in the parent load is −2i, with coefficient w times the product of the preceding squared couplings. Thus one locates the attachment and obtains its incoming coupling. Retain the loads in the chosen branch, suppress the others, and undo the known pivots along the parent to isolate its contribution. The ancestor test tells which labels to retain. This gives one recursive reconstruction from a full grid [M49–50]. A grid of 2J+1 admissible points per variable suffices by successive cross multiplication. The following method reduces the measurement count to order JL for L path labels.

### 4.2. Two backgrounds and individual doublings

**Path reconstruction theorem [M51].** For each of two positive slope vectors b, sweep the path loads as u_c=b_c s. Use the all-one vector and then a vector of distinct primes indexed by the labels. Repeat each sweep with each individual coordinate doubled, one at a time. With the three reference tags this uses at most

    6(L+1)(2J−1)

scalar readings. The same protocol with the two-tag calibration of §5 uses at most 4(L+1)(2J−1).

Use 2J−1 admissible s values per sweep. Only the nonreference junctions vary. Minors have degree at most J−1 in s, so these values determine the needed rational functions by cross multiplication. We work with their exact expansions as s tends to infinity.

A junction i at depth d has d junction edges between r and i. Let W_i be the product of squared couplings along this path and put W_r=1. Write b_i for the slope assigned to i by its label. If c starts at i, doubling its slope changes S by a quantity with first term

    (W_i/2) b_i^(−1) ∏_{j strictly between r and i} b_j^(−2) s^(−(2d−1)).    (4.1)

Indeed, after deleting r the inverse expansion in the remaining diagonal loads consists of weighted walks. The first walk visiting the new label follows the unique shortest path and returns. Each earlier nonreference vertex is visited twice and i once. The minus sign in the root pivot and the halving of the last inverse slope give the positive factor 1/2. No other vertex of c occurs at this depth.

On the unit background (4.1) determines the depth and W_i. Comparing the prime background gives the number of visits to every preceding label by unique factorization of a rational number supported on the known primes. These labels are exactly the ancestral paths. Their starting depths order them. The last label and its count locate the parent along its path. An empty list means attachment at r.

### 4.3. Continuing and terminating a path

Now work depth by depth. At depth d subtract the response of the already exposed tree, keeping every true reduced diagonal at smaller depth. At order s^(−(2d−1)) the difference in S consists of the negative shortest contributions

    −W_i b_i^(−1) ∏_{j strictly between r and i} b_j^(−2)

over vertices at depth d. All new path starts there are known. Every other possible vertex continues a label present at depth d−1, with at most one continuing vertex per label. Include a candidate of weight zero for termination.

Compare the coefficients on the unit background and its individual doublings. Index a row by the label doubled and a column by a candidate final label. The entry multiplying W_i is 1−2^(−e), where e counts two visits per preceding occurrence of the row label and one at the new site if it carries that label. An entry vanishes unless its row label is ancestral to or equal to the column label. In starting-depth order the system is triangular with a positive diagonal. It gives every continuation weight. For a positive weight the ratio to the known parent weight gives the new squared coupling.

Retain the new vertices and edges but provisionally set their reduced diagonals to zero. Subtract the resulting model. At order s^(−2d) the difference is

    Σ_i W_i λ_i ∏_{j on the path excluding r, including i} b_j^(−2).

A walk reaching depth d can now add one diagonal stay. Earlier stays cancel against the model. A visit deeper than d would require another order. Taking background minus doubled coefficients gives the same triangular structure, now with twice the total label counts. This determines each λ_i, including a possible zero. Continue until the frontier is empty or the junction bound is reached. The path and arm calculations of §1.1 then recover the physical tree.

### 4.4. The unknown sensor

Consider the normalized transfer G_vr/G_rr. For a sensor at a junction i it has leading term

    √W_i s^(−d) ∏_{j on the path excluding r, including i} b_j^(−1).

This follows successively from the outward pivot equations. The ratio of the two background coefficients gives the path counts with single exponents. The deepest label in the known ancestor order and its multiplicity locate the endpoint. The empty count vector gives r.

On an ordinary arm or in a connector the leading term is the nearer junction's term times P_{l−h}/P_l, using the notation of §2.4. In a connector the farther endpoint has an extra inverse-load factor. Decode the distance and path size and subtract the predicted near-end transfer as an entire rational function on both backgrounds. A zero residual identifies an ordinary arm. Otherwise the leading label counts of the positive remainder identify the farther junction. This distinguishes even several outgoing connectors of equal length at the same parent. No perturbation of the reference beyond the original measurements is required.

## 5. Calibrating the reference from two tags

The triple of §1.2 provides the absolute reference diagonal point by point. Dropping the third value leaves the measured difference

    R₀(s)−R₁(s) = G_vr(s)²/(1+G_rr(s)).                       (5.1)

We show that the two entire sweeps recover the missing scale on the unweighted tree class [M62–64, F76–81].

### 5.1. Cancellations and parity

At the beginning of a safe sweep, conjugate the increasing load by the inverse square root of the positive starting matrix. Spectral decomposition expresses G_rr as a constant plus simple fractions with positive residues and real poles strictly to the left of the safe starting point. Its limit is 1/λ. The function 1+G_rr has simple interlacing poles and zeros. From right to left the first event is a pole, followed by a zero, continuing alternately. This follows from strict decrease between poles, the one-sided limits and the positive constant at infinity.

In (5.1) the square of a nonzero rational function changes every order of vanishing or pole order by an even number. Exactly the zeros and poles of 1+G_rr have odd signed order in the reduced difference. List their positions, assign alternating types from the right and normalize the resulting function to tend to one. This recovers

    F(s)=(1+G_rr(s))/(1+1/λ).

The argument tolerates cancellation in either measured denominator, including a zero of the transfer at a reference pole. It uses the difference of the two interpolated rational functions.

### 5.2. Two or more immediate children

Write F=1+A/s+B/s²+O(s^(−3)) and use A_c,B_c for the corresponding coefficients after doubling label c. Put a_c=2(A−A_c). Expanding the root pivot gives

    S=λ−Σ_i w_i/(b_i s)+Σ_i w_i λ_i/(b_i²s²)+O(s^(−3)),

where i runs over immediate children, with incoming squared couplings w_i. Each child has its own starting label. Thus a_c=w_i/[b_i λ(λ+1)] for an immediate label and zero otherwise. In particular A=Σ a_c. The next coefficient satisfies

    B=(λ+1)A²−Σ_i w_i λ_i/[b_i² λ(λ+1)].

Each summand in the last sum scales by one quarter on doubling its label. Subtraction and summation eliminate the unknown child diagonals:

    Σ_c (B_c−B)+3B/4 = (λ+1)(Σ_c a_c²−A²)/4.                   (5.2)

With two or more children the coefficient of λ+1 is strictly negative. Equation (5.2) fixes λ from the measured coefficients alone. The argument uses the tree structure and does not require discrete coupling values in this case.

### 5.3. One immediate child

A single positive a_c makes (5.2) degenerate. Here the reference has at least two ordinary arms, each subtracting at least 1/x. All incident subtractions are at most t. Consequently

    L₀=x+u−Dt ≤ λ ≤ U₀=x+u−2/x.

The squared coupling w_d=b_c a_c λ(λ+1) must lie between the values obtained by substituting L₀ and U₀. This interval contains only one admissible coupling. To verify that assertion, for v=0,1 use

    (U₀+v)/(L₀+v) ≤ 1+(Dt−2t/(1+t²))/(2√(D−1)−Dt+v).

The fraction on the right increases with t, so use t=1/√D. For D=3 the product of the two bounds is below 2.54 by direct substitution. For D=4,5 each factor is bounded by 1+(2/3)/(√3−1)<2. For D≥6 each is below 1+1/(2√(5/6)−1)<2.22. The product is therefore strictly below D≤1/t². Since successive squared couplings have ratio below t², their intervals cannot overlap. The unique w_d gives λ by the positive quadratic root.

This determines the scale at every admissible baseline. Once λ is known, recover G_rr from F, then G_vr by the positive square root in (5.1). All steps of §4 apply. A single conventional reference triple at any one sample would also determine the scale, but the tree calculation eliminates that extra reading.

### 5.4. Why general positive pencils behave differently

For any λ>0 consider a two-site positive pencil with diagonal entries λ+u and s+λ+3 and off-diagonal −√(λ(λ+1)). Observe the child, with s,u≥0. Its Schur pivot is at least s+2. Yet the child readings at u=0 and 1 are 1/(s+2) and 1/(s+3) for every λ. The third reading is 1/(s+4−2/(λ+2)), which distinguishes every λ. This example [F81] permits free diagonal and coupling variation. The spacing of the path couplings is the information used in §5.3.

## 6. Reconstructing a 36-vertex tree

The replay [M52, M61–64, F77, F80] uses ten junctions and five path labels A through E. Each connector has one internal vertex and each ordinary arm is a leaf. Set x=17/4 and the reference baseline to zero. Use the unit slope vector and (2,3,5,7,11), each unchanged and with each of its five coordinates doubled in turn. At the 19 integer values s=1,…,19 this gives 228 operating points. The generating calculation eliminates the physical tree from its leaves. The reconstruction uses the measured fractions and the declared model and bounds.

### 6.1. Reading the attachments and sensor

Describe a junction by the sequence of labels encountered from r, retaining repeats. The leading differences of (4.1) located the starts of the five paths at A, E, AB, ABC and AAD. At depth three the triangular solve distinguished the continuations AAA and ABB from the new starts AAD and ABC. It also detected that EE did not continue. The recovered degrees were

|Depth|Junctions and degrees|
|---|---|
|0|r (3)|
|1|A (4), E (3)|
|2|AA (4), AB (3), EE (4)|
|3|AAA (3), AAD (4), ABB (3), ABC (4)|

Every connector had squared coupling 16/289. The first term in the normalized sensor transfer selected AB with multiplier 4/17. Subtracting this near-end transfer left the contribution of ABC, also with multiplier 4/17. The sensor therefore lay at the unique interior vertex of the connector AB–ABC.

### 6.2. Three rational protocols

The full data consist of 684 rational readings. Both rational functions for tags zero and one on each of the twelve sweeps had reduced denominator degree nine. In this case the ratio of their monic denominators, tag one over tag zero, equals the normalized F. The first reference triple supplied the calibration 309/241. With these 457 measurements all 227 withheld tag-two readings were recovered exactly.

For the unanchored reconstruction the unit background yielded A=512/74469 and B=−139648/5982343 in the notation of §5.2. Only labels A and E had nonzero a_c, each equal to 256/74469. Equation (5.2) gives λ=241/68, so 1+1/λ=309/241. Independently, the broader bounds x−Dt≤λ≤x already separate the allowed coupling values at this drive and degree. They select w=16/289 from the first-coefficient data and give the same λ. Both calculations reproduce all 228 tag-two values from the 456 readings at tags zero and one. The check with full denominator degrees tests the calibration formula. The parity argument in §5.1 handles cases where those degrees fall.

### 6.3. A cubic field in place of the reference sweep

For rational drive and rational background loads, the response to an extra reference stiffness z has the form

    R(z)=(a+bz)/(1+gz),     g=G_rr,      b−ag=−G_vr²<0.

Take z=∛2 and record the exact rational coordinates α,β,γ of R(z)=α+βz+γz². Multiplying by 1+gz and using z³=2 gives

    g=−γ/β,        a=α+2γg,        b=β+αg.

The denominator is safe since b−ag=β(1+2g³) is nonzero. Thus one algebraic value at each operating point specifies the entire fractional linear response. The exact cubic replay recovered the full set of 684 rational controls from 228 readings. The largest numerator or denominator among the rational field coordinates had 368 bits.

|Measurement model|Readings|Independent comparison|
|---|---:|---|
|Rational triples|684|Reconstructed tree and port|
|Two rational tags with one calibration|457|227 withheld readings|
|Two rational tags with internal calibration|456|228 withheld readings|
|One cubic value per operating point|228|684 rational controls|

The last row records three rational coordinates per value. Its count measures the number of settings, while the coordinate sizes describe a separate cost of the representation.

## 7. Reducing the number of backgrounds

The two backgrounds of §4 reveal a path's label counts by taking a ratio. We can recover those counts from one background if the slopes separate the possible leading amplitudes. With the calibrated tags of §5 this reduces the count to 2(L+1)(2J−1). All three designs below include the L individual doublings. Once the counts are known, a nonunit background multiplies each column of the triangular systems by a known positive number. Removing it after solving leaves the rest of the reconstruction unchanged.

### 7.1. Algebraic slopes

Take rational t and baseline. For distinct primes p_c choose b_c=p_c^(1/k) with k=2J+1. In (4.1), after removing the known last slope and factor one half, the measured coefficient is a positive rational number times the inverse product of the preceding slopes squared. Two different count vectors would require a rational kth power of the form ∏ p_c^(2Δn_c). Each exponent has absolute value less than k. Hence all are zero. The same reasoning with single exponents applies to the normalized sensor transfer, including the residual after subtraction of the near endpoint. Exact algebraic representation replaces the second background [M65].

### 7.2. Integer slopes with a selectable drive

Alternatively, put b_c=p_c, B=max p_c and choose t=1/M with an integer

    M ≥ 16(J+D+1)B^(2J+1).

The two building blocks for leading coefficients are

    b_d = t^(d−1)(1−t²)/(1−t^(2d)),
    P_{l−h}/P_l = t^h(1−t^(2(l−h+1)))/(1−t^(2(l+1))).

Here b_d denotes the physical coupling across d edges, distinct from the slope assigned to a class. After the leading power of t each residual factor lies in [1−t²,1]. After removing the known one half where appropriate, each positive coefficient to decode has the form

    M^(−e) η/N,       1≤N≤B^(2J),       1−2J/M²≤η≤1.

The integer e is nonnegative and N contains the slope primes with their visit multiplicities. The ranges for different e are disjoint because M>2B^(2J). For fixed e the ranges for consecutive N are disjoint because 2J/M²<1/(B^(2J)+1). Recovering N recovers the required labels and counts [M66]. This argument needs no length bound but can require a large drive.

### 7.3. Rational slopes at a fixed drive

There is also a rational slope vector in (1,2)^L for any fixed rational t satisfying §1 [F83]. Ratios of competing amplitudes in the start and sensor calculations have the form

    t^j ∏_{i=1}^k (1−t^(2d_i))^(ε_i),   k≤8J+8,   ε_i=±1,

with j integral and d_i positive integers. This follows directly from the two building blocks of §7.2. If two different exponent vectors produced the same coefficient, b^e would equal such a ratio for a nonzero integer vector e of absolute coordinate sum at most 4J.

On the slope box, b^e lies between 2^(−4J) and 2^(4J). The product of residual factors is between (1−t²)^(8J+8) and its reciprocal. Only finitely many j can matter. For each remaining choice keep d_i≤n individually and enclose larger factors by [1−t^(2n+2),1] or its reciprocal. There are O((n+1)^(8J+8)) intervals of width O(t^(2n)), with constants depending on the fixed bounds and t.

Set Q=⌈t^(−n)⌉ and search the grid b_c=1+j_c/Q, 1≤j_c<Q. Along a coordinate with e_c nonzero, the derivative of b^e has magnitude at least 2^(−4J−1). For large n each forbidden interval excludes at most one point per line parallel to that coordinate. Eventually the number of intervals is less than Q−1, so the grid cannot be covered. This yields a terminating rational search. The enclosures include the limiting factor one for arbitrarily long paths. Different count vectors therefore have disjoint compact amplitude sets at the chosen slopes, and further refinement decodes each positive measurement. This construction controls the range of background slopes. The preprocessing and the denominators of the chosen rationals may still be large.

## 8. A single load vector preserving every distinction

A different question is whether the full response of the family can be replaced by one reading when enumeration of all admissible trees is allowed. At fixed rational t the number of junctions can be bounded while the physical order is unbounded. Avoiding a finite set of accidental equalities would then be insufficient.

**Uniform relative separation [M67].** Fix D, J and the number of independent load coordinates. Let K be a bounded rectangular box with nonempty interior strictly inside the admissible range. There is a subbox K′ with nonempty interior and a constant c>0 such that, simultaneously for every pair of admissible tree, label and port choices,

    |R₁(u)−R₂(u)| ≥ c max_{v∈K}|R₁(v)−R₂(v)|     for every u∈K′.             (8.1)

For rational endpoints the construction gives rational endpoints for K′. Rational inner and outer bounds with a known safety margin also suffice. No restriction is placed on the ordinary path lengths. The assertion concerns distinctions already present in the full response function. It applies in particular to the directed paths with the reference included as an independent load coordinate, and to the two contiguous classes of ONE-A.

### 8.1. Reducing infinitely many lengths to a finite alphabet

Multiply each full or deleted determinant on n remaining vertices by t^n(1−t²)^(JD+2). The matching expansion of a forest, as in ONE-A §6.1, gives integer coefficient norm at most

    C=2^(JD+2)[3(D+1)]^J.

Indeed the choices of matched edges incident to junctions number at most (D+1)^J. Each unmatched junction contributes 1+t²+ut, where u is its assigned coordinate. Each residual path contributes a numerator 1−t^(2l+2) after its denominator is cleared. The number of residual paths is at most JD+2, even when deletion splits a path.

The common factor t in the ratio converting normalized determinants into a response cancels from the comparison. A cross difference of two ratios has the form Σ_e t^e V_e(u), with total coefficient norm at most H=2C² and load degree at most 2J. At the specified rational t discard identically vanishing polynomial subsums until no nonempty such subsum remains. Ignore a cross difference vanishing identically. Divide each remaining polynomial by its smallest power of t. There are now at most H terms, one with exponent zero. The possible V_e belong to a finite set of integer polynomials. This reduction handles cancellations specific to the fixed rational drive.

### 8.2. A box common to all lengths

Let U bound every alphabet polynomial on K. For a single term avoid the zero sets of the finitely many nonzero polynomials in the interior of K. On a smaller rational closed box all their absolute values exceed some common δ₁>0. Suppose a box and a floor δ_{k−1} work for all normalized sums having at most k−1 terms. Choose n so that Ut^n≤δ_{k−1}/2. If the largest exponent is at least n, removing its term leaves a normalized shorter sum, so the original has magnitude at least δ_{k−1}/2 throughout the preceding box. In the remaining cases the exponents are bounded. Avoid the zero sets of the finitely many remaining nonzero polynomials by shrinking the box and update the floor.

For a finite set, rational identity tests followed by enumeration of rational boxes with interval bounds certify a positive floor in finite time. The induction ends at k=H and gives a common floor δ_H. Every normalized sum has supremum at most HU.

To convert the estimate to actual readings, eliminate the nonjunction paths. Each full determinant factors into a load-independent part and a reduced determinant of size at most J. Take η>0 small enough that every admissible load in K can be decreased by η while retaining positivity. The reduced matrices on K dominate ηI. Between two settings the difference has norm at most W, the largest coordinate width. Congruence by the inverse square root of one matrix bounds the determinant ratio in either direction by (1+W/η)^J. Thus (8.1) holds with

    c=δ_H (HU)^(−1) (1+W/η)^(−2J).

With the reference treated as a separate control, equality throughout K implies equality of rational functions, hence equality of the reconstructed marked trees by §4. Enumerating the allowed rooted types in increasing size therefore terminates at a single matching type for an exact reading at a rational point of K′. The uniform margin is relative. Absolute gaps can still shrink along increasingly long connectors.

### 8.3. Why the subbox matters

On the eight-junction example of ONE-A §5 the two ports agree along the diagonal a=b. Their deleted polynomials differ in the coefficient of z⁶y, with z=x²+xb and y=x(a−b). The coordinate change is invertible at fixed positive x. Thus a box containing a diagonal segment has strictly positive maximum gap and rational points with gap zero. Even away from the diagonal, rational points can approach it. This control excludes a positive fraction valid for every rational point of an arbitrary such box [M68].

## 9. Grid selection and sensitivity

### 9.1. A random rational setting

On each of the l load axes choose independently from Q≥2 equally spaced values including the endpoints of K. Suppose at most m junctions share any one label, and put d=2m. For 0<ε<1/2 write Z=1+log(1/ε). The probability that even one pair of distinct response functions has gap less than ε times its own continuous maximum on K is bounded by

    O( Z^(H−1) [Q^(−1) + ε^(1/d) Z^(l−1)] ).                   (9.1)

There is also the total-degree version

    O( Z^(H−1) [Q^(−1) + ε^(1/(2J))] ).                       (9.2)

Constants depend on the fixed family bounds, drive and box. They are independent of how many physical lengths have been examined. For one junction per coordinate the exponent in (9.1) is 1/2 for any total junction count [M69, F84–86].

For the reduction to a finite union, truncate each normalized polynomial of §8 at an exponent n of order Z such that HUt^n≤εδ_H/2. Every retained polynomial has supremum at least δ_H/2. Since one exponent is zero, the finite alphabet permits at most O((1+n)^(H−1)) truncations. This saves one power compared with counting all H exponents freely. The determinant comparison and the truncation error show that an offending measurement forces one retained polynomial to be within O(ε) times its own supremum of zero.

For (9.1), normalize a univariate polynomial of degree at most d to have supremum one. If k>2d grid points have magnitude at most τ, choose d+1 evenly spaced ranks among them. Their spacing is at least k/(2dQ) times the interval length. Lagrange interpolation gives 1≤(d+1)(2dQ/k)^d τ. Including k≤2d yields a fraction O_d(1/Q+τ^(1/d)). In several variables freeze the last coordinate at its value at a maximizer. The resulting polynomial still has supremum one. Let Y denote its absolute value at the random first l−1 coordinates. The last-axis supremum is at least Y. Apply induction on Y≤τ. On 2^jτ<Y≤2^(j+1)τ the one-dimensional conditional bound is O(1/Q+2^(−j/d)). Sum the grid term once over the disjoint bins and use induction on Y≤min(1,2^(j+1)τ) for the other term. The geometric weights sum the earlier grid errors to O(1/Q) and the main term gains at most one logarithmic factor. The finite union gives (9.1).

For (9.2), rescale to the unit cube and put d₀=2J. For every polynomial of total degree at most d₀ with supremum one and every point, some directional derivative of order 0 through d₀ along a vector in {0,…,d₀}^l has magnitude at least a common positive constant. Otherwise compactness would yield a limiting normalized polynomial and a point at which all such derivatives vanish. Interpolation in the direction coordinates would annihilate every homogeneous Taylor term there. Equicontinuity gives a bounded partition into small boxes each with a single derivative bounded away from zero.

Order zero excludes sufficiently small values. For positive derivative order k use the primitive integer direction on that line. There are O(Q^(l−1)) grid lines, by counting their first nodes near a boundary. If h≥k+1 small values occur in a box on one line, choose k+1 at equal rank steps ⌊(h−1)/k⌋. The kth divided difference is bounded below in magnitude by the derivative floor divided by k!, and above by (k+1)τ times the inverse minimum spacing to power k. Hence h=O(1+Qτ^(1/k)). Summation over lines and boxes gives O(Q^(−1)+τ^(1/d₀)) before the union bound.

A polynomial control explains the counting loss. At t=1/2 take x−Σ_{e∈S}2^(−e) for sets S of H−1 distinct positive integers. On the grid j/2^n the union of exact zeros has binom(n,H−1) points. The largest exponent is the exponent of the reduced denominator and the finite binary representations are unique. This example concerns the polynomial family used in the estimate. It does not assert that all its elements arise from physical trees.

### 9.2. Sensitivity of reference calibration

For the two-child formula (5.2) put C=A²−Σ a_i²>0. Suppose the fitted coefficients A,B and each of their doubled versions have absolute errors at most ε. Then each a_i changes by at most 4ε. Since the true a_i are nonnegative and sum to A, the change in Σa_i² is at most 8Aε+16Lε². Including the change in A² gives the bound η=10Aε+(1+16L)ε² on the denominator error. When η<C, the estimated pivot satisfies

    |λ_est−λ| ≤ [(8L+3)ε+(λ+1)η]/(C−η).

Indeed after multiplying (5.2) by four, the numerator error is at most (8L+3)ε. Subtract the two fractions and use the lower bound C−η on the fitted denominator [F82]. As all but one child contribution vanish, C decreases to zero. The bound begins at the fitted coefficients. Propagation from errors in the raw readings through rational interpolation and odd-order detection remains open.

For a concrete test of the latter operation [F78], take sites r,a,b,c with diagonal (2+u,s+2,s+3,s+7/2), edges ra,ab,rc of weight −1 and sensor a. For s≥0 and u=0,1 positivity follows from irreducible diagonal dominance. Write y=s+3. The twice determinants are D₀=y(4y²−6y−5) and D₁=6y³−7y²−8y−1, and the twice sensor cofactors are 4y² and y+6y². The untagged sensor loses a determinant pole at y=0. Yet

    R₀−R₁=y²(1+2y)²/(D₀D₁)

has a simple zero there. Its odd order recovers the missing location. This checks the exact mechanism under cancellation in a symmetric pencil.

## 10. Conclusions

There are two distinct ways to expose the hidden branches. Terminal tags recover distances and allow successive removal of leaves. Directed-path controls recover ancestry and successive continuations, even when multiple branching junctions share a control. Both methods locate the observing vertex from transfer coefficients. Two unmarked terminals can defeat the first placement, while one-child calibration in the second depends on information supplied by the physical path lengths.

The number of settings can fall substantially when the measurement returns exact algebraic coordinates or when a rational setting is selected by a finite avoidance construction. For a direct experiment at moderate loads, the two-background protocol has the advantage of an explicit reconstruction by rational interpolation and triangular solves. The 36-vertex calculation supplies a finite comparison of the measurement models.

## Source and reproduction guide

All paths start at Run 109 `peers/ONE/`. The index supplies the complete artifact register.

* **105.n** refers to ONE-n in `../../../../Run_105/duck_run_20261226T034032Z/peers/ONE/RESULTS_INDEX.md` and its adjacent `REPORT.md`. Sections 27–31 give the path formulas and three-junction example. Sections 33–36,46–48 and 53–57 give terminal inversion, positivity and the corrected tests. The relevant scripts include `triple.py`, `exterior.py`, `hidden_safe.py`, `delay_safe.py` and `sparse_safe.py` in that directory. The archived native returns `ONE_TRIPLE_L.return` and `ONE_TRIPLE_R.return` contain the equal deleted polynomials.
* **M numbers** refer to `MANUSCRIPT_INDEX.md` entries M5, M49–52 and M61–70. The directed-path replay uses `branch.py`, `branch_tree.json`, `branch.csv` and `branch.log`. The unanchored and cubic checks use `no_anchor.py`, `no_anchor.log`, `cubic_tag.py`, `cubic_tag.csv` and `cubic_tag.log`. They implement exact arithmetic on the supplied tree.
* **F numbers** refer to M4.76–86 in `../FOUR/REPORT.md`. The corresponding calibration records are `../FOUR/tags.md`, `../FOUR/two_tag.py`, `../FOUR/two_tag.csv`, `../FOUR/two_tag.log`, `../FOUR/self_tag.py`, `../FOUR/self_tag.csv`, `../FOUR/self_tag.log`, `../FOUR/tag_cancellation.py` and `../FOUR/tag_cancellation.log`.
* The chain companion is `manuscripts/ONE-A.md`. Its §§1 and 6 detail the arm decoder and the determinant normalization. Its §5 supplies the diagonal control used in §8.3 here.
