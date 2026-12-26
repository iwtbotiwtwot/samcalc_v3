# Mapping a branching network through one sensor

Sean Brady  
26 December 2026

## Abstract

One sensor can recover every junction, connecting length and ordinary arm of a finite unweighted tree, including the position of the sensor itself. The experiment needs a common stiffness control at junctions. For arbitrary branching it also uses a separate adjustment at every terminal junction except one. **Omitting two can hide an entire branch**, even if the experimenter sweeps every frequency and exterior control.

The smallest example found here that defeats all common junction stiffness sweeps has just **three junctions and 14 vertices**. On this tree the two sensor positions below give identical readings at every regular drive. Each dash is an edge. Each junction has two additional leaves and R has a third leaf.

    L — o — v — C — o — w — R
            ↑           ↑
         port v      port w

At normalized detuning 5/2 and common stiffness one, both readings equal 84410/133089. Replacing that common stiffness by degree minus two separates them. More generally one individually controlled end suffices for a junction chain of any length. The obstruction is sharp in the number of junctions. With at most two junctions common loading alone suffices.

**What is measured.** A driver acts at the same vertex where the displacement is read. Each experiment returns one diagonal entry of an inverse matrix. Its response to a local stiffness increment reveals how strongly the sensor couples to that location. Paired increments give the transfers between locations with no sensor there. This turns one observation port into a way to measure a whole boundary matrix, which can then be inverted by removing one terminal junction at a time.

**What was tested.** A seven-junction example recovered a missing path from 150 readings per port. A second placement forced the decoder to delay a removal when an unseen connection was present. On a 39-vertex example 945 settings sufficed to fill a table of 1395. All 435 withheld predictions agreed. The first operating point on this larger graph exposed a negative response. §8 gives the corrected uniform operating range, and §14 recovers the information from the original range by rational continuation. The experiments use exact discrete models. Noise tolerances below refer to the particular protocols for which they are derived.

[A Calderón type inverse problem for tree graphs](https://www.sciencedirect.com/science/article/pii/S0024379522001197) treats reconstruction from a boundary matrix. The protocol here derives its terminal data from controlled single-port measurements, including when one terminal is missing. 

### §1 | Recovering ordinary arm lengths

Consider a tree of maximum degree D≥3 with unit edges. First isolate the contribution of the ordinary arms meeting a junction. For this preliminary calculation only, place unit imaginary loss there, so R is the diagonal of the inverse of xI−A−i e_c e_cᵀ at the observation port and c denotes the junction.

Take x=t+1/t, 0<t<1, z=t²≤1/D. Define P₀=1,P₁=x,P_{j+1}=xP_j−P_{j−1} and r_j=P_{j−1}/P_j with r₀=0. Elimination from a free endpoint gives

    r_j=t(1−z^j)/(1−z^{j+1}),     P_j=t^−j(1−z^{j+1})/(1−z).

Let S=x−1/R. At a center port S=H+i where H sums r_j over all arms. Otherwise let p≥1 be the distance to the center, a≥0 the remaining tail on the sensor arm, and H the sum of r_j for the other arms. Propagating the loaded junction to the port gives

    S=r_a+f^p(H+i),          f(u)=1/(x−u)
     =r_a+r_{p−1}+1/[P_{p−1}²(λ−i)],     λ=x−r_{p−1}−H.

The second line follows from the path recurrence and P_j²−P_{j−1}P_{j+1}=1. All unloaded pivots are positive since x−Dt≥t>0. In particular λ≥t and all these measurements are finite.

1. **Locate the junction.** If Im S=1 the port is central. Otherwise p is the first positive integer with P_p² Im S>1. Indeed Im S=1/[P_{p−1}²(1+λ²)] lies strictly between 1/P_p² and 1/P_{p−1}². At p=1 use λ≤x−2/x and 1+(x−2/x)²<x². At p≥2 use λ≤x−3/x, 1+(x−3/x)²<1/z and P_p/P_{p−1}>1/t. The middle inequality reduces to 3z−4z²+z³−z⁴>0 for 0<z≤1/3.
2. **Separate the two sides.** For a noncentral port take the positive square root λ=√(1/(P_{p−1}² Im S)−1). Then H=x−r_{p−1}−λ and r_a=Re S−r_{p−1}−λ Im S. The strictly increasing path sequence identifies a, including zero. This arm has length p+a. At the center use H=Re S.
3. **Decode all remaining lengths.** The number m of terms in H is floor(H/t)+1 since m−1<m/(1+z)≤H/t<m. Start with deficit d=m−H/t. For j=1,2,… set e_j=1−r_j/t=(1−z)z^j/(1−z^{j+1}). Read floor(d/e_j) arms of length j and subtract their contribution to d, stopping when m arms have been read. The total from longer arms is strictly less than e_j since e_{j+1}/e_j<z≤1/D. Thus each digit is unique.

**Worked example.** At t=1/2, x=5/2 and D=4, the nine-vertex tree with arms 1,2,5 has two ports giving identical undamped readings at every regular drive. At distance one on arm two the loaded R is 7726430/13122403 + i·1690000/16871661. At distance two on arm five it is 25727290/39367209 + i·462400/16871661. The decoder returns (p,a,other lengths)=(1,1,(1,5)) and (2,3,(1,2)). Thus the single complex reading resolves even this ambiguity.

### §2 | Separation of arm sums

For the two-junction comparison take z≤1/(100D). At most D ordinary arms of length ≤M contribute. Different counts m give disjoint intervals [m/(1+z),m] for H/t, with a uniform gap. For equal counts cancel common lengths. If the first unequal length is j≤M, one side has deficit at least e_j and the other at most D e_(j+1)<D z e_j. The resulting gap is at least (1−Dz)(1−z) z^M. This lower bound only uses ordinary arms.

## I. One-port reconstruction and its boundary

### §3 | One-port reconstruction theorem

Consider an unknown finite simple tree with unit edge weights, adjacency matrix A, maximum degree ≤D and between 2 and J vertices of degree at least three. Call these vertices junctions. The **junction tree** connects two junctions when their path has no other junction. Store each such edge's original length d≥1. All other paths from a junction to a leaf are ordinary arms. A terminal junction is a leaf of the junction tree. Mark m terminal junctions with distinct control labels, leaving zero or one unmarked. This assumes access to those actuators. Neither distances nor the rest of the topology are supplied.

Fix 0<t≤1/√D and x=t+1/t. Drive and observe an unknown vertex v. For each of 2J+1 distinct common stiffness increments u≥0 satisfying x+u≥2√(D−1) (§8), measure the scalar

    R_v = [(xI−A+uΠ+Σ_i s_i e_i e_iᵀ)⁻¹]_{vv},

where Π is the indicator diagonal of all junctions and the sum runs over the marked terminals. Use one unloaded-tag setting, individual extras s_i=1 and 2, and simultaneous unit extras on each unordered pair. Thus (2J+1)[1+2m+binom(m,2)] exact readings suffice to reconstruct the tree and port up to label-preserving isomorphism. All inputs can be rational. The system is positive definite by path elimination from the leaves (§8). For a harmonic interpretation use §1's drive and multiply the dimensionless stiffness increments by κ, with no damping needed at this detuning. The reconstruction is exact and may be ill-conditioned at large distances. The noise bounds in §2 and §24 are for their respective smaller inverse problems.

#### Recover the response between the unobserved terminals

At fixed u let G be the inverse before extras. Let B and C be the decreases from baseline after adding one or two units at i, respectively. The rank-one inverse update gives B=G_vi²/(1+G_ii) and C=2G_vi²/(1+2G_ii). Thus G_ii=(2B−C)/(2(C−B)) and b_i=G_vi=√(B(1+G_ii))>0. With a=1+G_ii, d=1+G_jj and c=G_ij, the response decrease from a pair is

    Δ=(d b_i²+a b_j²−2c b_i b_j)/(ad−c²).

This is the two-dimensional inverse update. Its derivative in c is −2(db_i−cb_j)(ab_j−cb_i)/(ad−c²)². The two factors in parentheses are positive by positivity of transfers after one extra load, so take the smaller quadratic root. This gives the entire tagged principal submatrix using scalar readings. The only square roots used here recover positive rational numbers for rational experiments.

#### Recover the junction tree

Eliminate ordinary arms and path interiors. Write P₀=1, P₁=x, P_{j+1}=xP_j−P_{j−1}, r_j=P_{j−1}/P_j with r₀=0. Write P₀=1, P₁=x, P_{j+1}=xP_j−P_{j−1} and r_j=P_{j−1}/P_j with r₀=0. The inverse block on junctions is (uI+K)⁻¹ where K has

    K_ii = λ_i = x−Σ_ordinary arms r_length−Σ_incident gaps r_{d−1},
    K_ij = −1/P_{d−1} on a gap of length d, zero otherwise.

For a path on d−1 internal vertices the tridiagonal determinant is P_{d−1} by expansion along the first row. Its endpoint diagonal cofactor is P_{d−2}, and the endpoint-to-endpoint cofactor is one by triangularity. Taking the Schur complement gives the two displayed contributions, including direct coupling one when d=1. Every measured terminal entry is rational of numerator degree ≤J−1 and denominator degree ≤J in u, hence determined by the sampled values. Use reduced denominators, allowing common factors to cancel.

For terminals i,j at junction-tree distance l, the first nonzero term at infinity is u^(−l−1) times the product of positive edge couplings on the unique shortest path. This follows by expanding the inverse in powers of −K/u. Thus we know the integer distances. Construct the minimal subtree S spanning the labels. For each pair i,j place points at all integer distances a along that path. The vector of their distances to labels b has coordinates

    max(dist(i,b)−a, dist(j,b)−dist(i,j)+a).

Projection onto the path gives the formula. Merge identical vectors and join pairs at maximum coordinate difference one. The maximum difference equals tree distance because the path between any two vertices of S extends to a marked leaf at either end. A single label gives one vertex. Outside S there is at most one path attached at a single vertex, since any additional branch would require two unmarked terminal junctions.

#### Detect the missing path while removing leaves

Maintain the inverse block on the current observed boundary, initially the tags. Whenever i is a leaf of the remaining S, read from its diagonal expansion

    1/u − λ_i/u² + (λ_i² + Σ_j w_{d_ij})/u³ + … ,    w_d=1/P_{d−1}².

There is either one remaining neighbor or a second one leading out to the unmarked terminal. The two cases are distinguishable because w_{d+1}/w_d=r_d²<1/D. A two-term sum with shortest length d is strictly larger than w_d and at most 2w_d, below w_{d−1} when d>1. If two edges remain, leave i in place and peel a different leaf. At most one leaf can be obstructed. A single edge gives its length directly.

For an actual leaf with parent j and coupling b=√w_d, the inverse row equation gives

    G_jk=((u+λ_i)G_ik−[i=k])/b.

Use it for every current boundary k including i, then again for k=j by symmetry. Now include j and remove i by replacing remaining entries with G_kl−G_ki G_il/G_ii. This is the inverse of the principal matrix with i deleted. Hence subsequent moments use the same original λ values. Continue down the unmarked path once S has shrunk to a singleton. Zero residual sum of squares ends the reconstruction. This algorithm requires at most J removals.

Finally subtract all known gap contributions from x−λ_i. The remainder H is a sum of r_j over ordinary arms. If H=0 take no arms. Otherwise floor(H/t)+1 gives their number m_i. The deficit m_i−H/t is the sum of e_j=(1−t²)t^{2j}/(1−t^{2j+2}). In increasing j read the integer part of remaining deficit divided by e_j and subtract that many e_j. All longer arms sum to strictly less than e_j since e_{j+1}/e_j<t²≤1/D. Thus every original vertex is accounted for.

### §4 | Locating the observing vertex

The positive transfers G_vi recovered above are rational of type at most (J,J) by the minor formula, so the same samples determine their expansions. For a port at junction j or on its ordinary arm, the leading exponent of 1/u in G_vi minus one is dist(j,i) on the junction tree. For a port inside an edge jk it is min(dist(j,i),dist(k,i)). This follows by solving along the ordinary path from its boundary values, using the leading path products above.

There is a direct way to invert those vectors. For a junction projection on S they equal its distance vector. For a junction projection beyond S they equal the attachment vector plus a common integer distance. An edge in S has the componentwise minimum of its endpoint vectors. For a vector v_i in these cases compute min over all tagged i,j, allowing equality, of v_i+v_j−dist(i,j). It is −1 for an edge in S, zero for a vertex in S and twice the offset for a vertex beyond S. For the edge case adding 1/2 to every coordinate gives the true distances to its midpoint and hence identifies the edge. An edge outside S has the same vector as its nearer endpoint. That is the only unresolved choice of projection.

To finish, choose a terminal on the nearer side and divide out the leading transfer coefficient to that junction. The multiplier is one at the junction. At distance a along an ordinary arm of length l or along a gap with l internal vertices, it is P_{l−a}/P_l. As in §20 this determines a,l. A gap and an ordinary arm with identical leading multiplier have different finite responses because the other end of the gap contributes positively. Identical ordinary arms are the same marked symmetry class. Equivalently compare the predicted transfers on the recovered graph at the sampled loads. An exact match at all loads implies equality of the rational functions by the degree bound.

### §5 | Worked hidden-branch reconstruction

Both examples have 30 original vertices, seven junctions and three tagged terminals 0,1,2. In the locally positive pilot (§10), at t=1/2, x=5/2, D=4 and J=7 there are 15 common loads 0…14 and ten settings each. The first example recovers seven port choices, including unmarked junctions, arms and connector interiors. The second puts the missing path where it actually interferes with the first available peel.

In the calculation the algorithm removes 0,1,2, reads 244/1445 at vertex 3 as the sum w₄+w₂, postpones 3, removes 4 across length four, then follows lengths two and one through 5 to the hidden terminal 6. It locates the sensor one step into the two-edge gap from 3 to 5. The seven-junction gap list is (0,3,3), (1,3,1), (2,4,2), (3,4,4), (3,5,2), (5,6,1) in endpoint,endpoint,length order. The ordinary arm lists at 0…6 are (1,2), (2,3), (1,1), (), (1), (1,2), (1,1). Neither the gap list nor the arms were given to the inversion routine.

Forward elimination and independent interval solves agree on the measured response.

### §6 | Why leaving two arbitrary terminals unmarked can fail

Use the three-junction family §19. Attach the same exterior tree by a new edge at either of its indistinguishable ports, turning the chosen degree-two site into a junction. Its new common diagonal load is identical in both cases. By a rank-one update the two input responses remain equal after this change. Eliminating the hidden part presents exactly that same scalar to the attached exterior. Consequently every measurement in the exterior agrees for every x, common load and every setting of exterior tags. The two terminal junctions L,R inside the hidden part are left unmarked. The two attachments lie at inequivalent positions. For instance use a single marked exterior junction with two ordinary leaves. The distance from that marked junction to C, the sole degree-two vertex in the reduced junction tree, is 2 or k+1. In the reduced tree one can distinguish the two hidden directions by the different terminal arm lists. The example can be extended with arbitrarily many marked exterior terminals. Thus no guarantee covers arbitrary omission of two, even with degree bounded by four.

### §7 | Moving the actuator exposes the hidden branch

For the grafted example of §6 take the exterior to consist of a junction with two leaves, measuring at one leaf. At x=10/3 and u=1, adding s=1 to the exterior junction at k=2 yields the same 10320714183/32235989620 in both attachments. Moving that extra stiffness to L instead gives 1086375609489/3332663197360 versus 271722019566/833550620215. This shows how changing the location of an actuator can replace a sweep that would never distinguish the two sources. The numerical check tests k=2,3,4, both positions and s=0,1,2. All 36 verified linear solves have zero candidate error because 10/3 is exact on the 80-trit grid. All positive exterior increments tie and all positive increments at L separate for these examples.

### §8 | Corrected load range for multiple junctions

The one-junction threshold x≥(D+1)/√D ensures that ordinary arm counts separate. By itself it is insufficient to keep a multi-junction matrix positive definite. The Cauchy data recovery in §3 uses positivity. In all multi-junction protocols take the common loads u≥0 to satisfy

    x+u ≥ 2√(D−1),          x=t+1/t,  0<t≤1/√D.

This condition gives positive definiteness uniformly in order. Let b=√(D−1). Eliminate from the leaves toward any root. Ordinary nonroot vertices have at most one child, so their pivots are at least x−1/b>b. Here t<1/b implies x>b+1/b. A loaded nonroot junction has at most D−1 children and pivot at least 2b−(D−1)/b=b. The root has positive pivot at least x−2/b or 2b−D/b according to its type. The resulting inverse is entrywise positive by the positive path products. The earlier sufficient suggestion u≥(D−2)t also works, using 1/t in place of b.

For the entire class of finite degree-D trees without a fixed junction-count bound, this load envelope is sharp for uniform positive definiteness. In a complete (D−1)-ary subtree take N consecutive interior levels, including only vertices with a parent and D−1 children. Extend one level beyond the support at both ends. In the orthonormal basis of indicators of these levels divided by the square roots of their sizes, the compression has diagonal x+u and adjacent entries −b. The first sine mode has Rayleigh quotient x+u−2b cos(π/(N+1)), negative for sufficiently large N if the condition fails. This is a statement about positivity. Individual smaller matrices can work below the envelope.

### §9 | Failure that exposed the missing condition

The initial sweep-reduction experiment used D=4,x=5/2 and u=0…30 on a 39-vertex tree with 15 junctions. It failed a terminal-product assertion at zero load. The calculation compared the reconstructed diagonals to direct elimination and found two negative diagonal entries, including −58329960190/31554024777 at vertex 4. Thus the positive-transfer reconstruction was outside its domain. Independent 96-trit interval solves enclose the least eigenvalue and vertex-4 diagonal. The least eigenvalue lies in (−0.017,−0.016) for (5/2,0) and is positive for (5/2,1) and (17/4,0). Earlier finite cases that passed at x=5/2 remain recorded. The repaired protocol uses §8. This correction applies to multi-junction positivity and leaves the one-junction derivations unchanged.

### §10 | The smaller pilots meet the local positivity requirement

The first versions of §17, §20 and §5 used x=5/2 even at u=0. This is below the sufficient envelope for arbitrary degree-four trees. We checked every pivot when peeling toward vertex zero. All 12 minima are positive. Thus those particular unloaded matrices are positive definite, and adding nonnegative diagonal stiffness preserves this property. Positive inverse entries follow by tree elimination. This accounts for their successful reconstruction before the larger 39-site failure.

### §11 | Reducing the number of paired settings

For m≥2 use the full §3 pair list only at the first common load. At every later load at most 2m−3 pairs suffice. The resulting count is at most

    1+2m+binom(m,2) + 2J(4m−2)

instead of a quadratic number of pairs per load. One tag alone needs no paired settings.

Root the junction tree at tag 0. For distinct nonanchor tags i,j with last common ancestor k, form Q_ij=G_ij G₀₀/(G₀ᵢ G₀ⱼ). On a tree, cutting at a separating vertex k gives G_ab=G_ak G_kb/G_kk for a,b on opposite sides by Schur elimination. Thus Q_ij=G_kk G₀₀/G₀k² depends only on k. It increases strictly down a ray since each additional edge multiplies it by the reciprocal squared normalized correlation, greater than one by the positive two-by-two principal minor. Write Q_ii by the same ratio with k=i. The descendants of k among nonanchor tags are therefore exactly the indices l with Q_il≥Q_ij. This recovers ancestor classes by comparing along the ray to i even when unrelated classes happen to have equal numerical values. Those classes are topological and persist across common loads.

The later pair list comprises m−1 anchor pairs and one representative for each branching ancestor. There are at most m−2 such ancestors in the pruned rooted tree with m−1 nonanchor leaves. Recompute Q on each representative and fill all omitted entries from the anchor products. Thus the original boundary reconstruction still applies.

### §12 | Corrected sweep and withheld readings

The positive-definiteness repair in §8 was tested with x=17/4,t=1/4,D=4 at common loads starting from zero. The corrected measurements preserve the seven cases of §17, all 48 ports of §20 and all eight trials of §5. The postponed residual is 1060880/19088161.

**§13.** For the larger case the calculation records 39 vertices, 15 junctions, eight tags 0…7 and an unmarked terminal at index 14 which serves as the port. The tags sit two at a time on junctions 8 through 11, connected through junctions 12 and 13. At u=0 the full pair list yields six distinct branching ancestor classes. All 28 pairs at this first load are retained. For u=1…30 the decoder measures only the seven anchor pairs and six class representatives in addition to baseline and individual readings. The resulting 945 settings replace 1395. All inferred entries at u=0,30 agree with dense 96-trit verified inversions (72 upper triangle boxes). At the other 29 loads, each of the 15 withheld pairs was separately evaluated as a validation channel. All 435 agree exactly with the completed boundary block. The final distance matrix has within-sibling distance 2, distance 4 inside a half between other pairs, and 5 across halves.

The records are case, clusters, measured, box, heldout and terminal distances. The measured rows list u, baseline, individual settings in tag order (1 then 2), then pairs. At zero the pair order is lexicographic. Subsequent loads use anchor pairs followed by the first member of each listed class. Boxes give u,i,j and integer endpoints in units 3^−96. Held-out values are in increasing load then lexicographic pair order. They are omitted from the input to the completion algorithm.

### §14 | Reuse the pilot even when the positive branch fails

There is an alternative to changing the experimental settings. Keep x fixed as in §3. For each full tag pattern take any 2J+1 distinct common loads where the matrix is nonsingular. The scalar R_v itself has type at most (J,J) by the minor formula. Interpolate this scalar **before** applying the positive-transfer formulas. Evaluate the recovered rational functions at any safe common loads. Thus positivity is needed by that inversion step, while exact original readings need only be regular. If the number of junctions is bounded, this also permits an isolated missing load to be replaced by another regular value. This is an algebraic continuation claim. Under measurement noise rational extrapolation introduces a separate conditioning problem.

The numerical check uses the original tree and the original x=5/2. It generates all 45 patterns for u=0…30 on the same graph and predicts u=31 from the rational interpolants. All 45 predictions equal the direct fractions at 31. The degrees of reduced denominators are 9 for five patterns, 12 for 24, and 15 for 16. The recovered terminal-4 diagonal 7774828299750032021998417310/254001745620362990868860839937 is enclosed by an independent 96-trit solve in the terminal box row. This reuses the geometry and original operating points of the failed branch calculation. That first run stopped at the initial load and the complete source table was produced by this follow-up.

### §15 | Stop without knowing the number of junctions

The full-pattern experiment in §3 needs no junction-count ceiling if safe settings can be added adaptively. Assume D is bounded, m tags are supplied as specified and the data are exact. For each pattern start from a safe common load and parameterize further increases by y≥0. The matrix at y=0 is positive definite. Factoring out its square root writes each scalar response as a positive quadratic form of (I+yB)⁻¹ with B positive semidefinite of rank at most the number of junctions. Hence

    R(y)=c+Σ_{l=1}^q a_l/(y+λ_l),

where the λ_l are distinct and positive, a_l>0 and c≥0. Only modes visible at this sensor count. For two increasing disjoint lists of nonnegative values α_i,β_j of length r form

    L_ij=[R(α_i)−R(β_j)]/(β_j−α_i).

This equals the product of the Cauchy matrix 1/(α_i+λ_l), the positive residue diagonal and the transpose of its β analogue. With poles ordered increasingly, every square minor through order q is positive by the Cauchy determinant formula and Cauchy–Binet. Thus the rank is min(r,q). Use even and odd successive increments. At the first rank deficiency q=r−1 exactly, and the available 2q+2 scalar values suffice to interpolate R. The case q=0 terminates with the first pair.

Complete every pattern this way. The resulting rational functions supply all required evaluations of the terminal matrix by §3. Each terminal entry is rational because the original network is finite. To compute it symbolically, the positive transfers are the positive square roots of rational squares on the safe interval, obtained by reducing numerator and denominator and taking polynomial square roots with sign selected there. The same applies to the pair quadratic discriminant. Alternatively each entry is determined by its values throughout that interval. The moment stripping then stops when the residual sum of coupling squares reaches zero. No relation equating the number of visible poles to the number of junctions is needed.

**§16.** It takes the positive-range pilot samples u=1…30 and adds direct values at 31,32. Exact elimination on the nested 16-by-16 table gives leading rank drops matching all 45 reduced degrees above. The resulting per-pattern stopping rule would use 5·20+24·26+16·32=1236 measurements instead of 1440 when assigning 32 to every pattern. This is a different design from the pair reduction in §11.

## II. How much individual control is necessary?

### §17 | Two junctions with identical tunable loads

A shared control works even when the unknown tree has two junctions of possibly different degrees and the port can lie anywhere. Assume a finite unweighted tree of maximum degree D≥3. Apply the same nonnegative stiffness u to each vertex of degree at least three (the junctions). Fix x=t+1/t with 0<t<1 and t²≤1/D. Read R(u), the port diagonal inverse of xI−A+uΠ where Π is the diagonal indicator of the junctions. Five distinct nonnegative u values satisfying x+u≥2√(D−1) suffice for exact reconstruction if the number of junctions is at most two. For zero junctions interpret the tree as a path. Positive definiteness follows from §8.

Use S(u)=x−1/R(u). Its numerator and denominator have degree at most two by expansion in the loaded entries of the full and deleted determinants. Equality at five points implies identity by cross multiplication. Reconstruct by linear interpolation of numerator and monic denominator, trying smallest denominator degree first. With rational x an alternative is a single exact algebraic readout at u=2D+2^(1/5), provided the datum is given in the number field. The degree is five by Eisenstein after shifting by 2D and so no nonzero cross-difference can vanish. This is an exact representation statement. §21 gives a rational alternative.

**Geometry of the readout.** Define w_j=1/P_{j−1}² for positive j using §1. An unloaded path of d edges between retained vertices contributes r_{d−1} to each diagonal subtraction and coupling magnitude 1/P_{d−1} by elimination. Ordinary arms contribute their r_b. A junction's reduced diagonal is u+λ where λ=x minus all its incident subtractions. Every unknown ordinary arm sum H below decodes by §1, taking zero to mean the empty list.

* At a junction S=−u+H with one junction. With another junction at distance d it is −u+H+r_{d−1}+w_d/(u+λ₂). The residue identifies d since w_j strictly decreases. Subtraction then gives both arm sums.
* At a nonjunction on an outer arm with tail a and distance p≥1 to the near junction,

      S=r_a+r_{p−1}+w_p/[u+λ₁−w_d/(u+λ₂)].

  Omit the inner fraction for a single junction. With two, λ₁=x−r_{p−1}−r_{d−1}−H₁ and λ₂=x−r_{d−1}−H₂. The mass (coefficient of 1/u at infinity) gives p, the constant gives a. Invert the remaining term and subtract u+λ₁, identified by its asymptote. The residual gives d and λ₂ or vanishes. Hence every arm length follows.
* Between the junctions, at distances p≤q, the two sides separate on port deletion. Then

      S=r_{p−1}+r_{q−1}+w_p/(u+λ₁)+w_q/(u+λ₂),

  where λ_i=x minus the corresponding r_{distance−1} and ordinary arm sum. The mass w_p+w_q identifies p,q even when the poles merge. Indeed w_{j+1}/w_j=r_j²<1/D. The intervals [w_p,2w_p] are disjoint and equality at the lower end means a single side. Subtracting w_p gives w_q. For distinct poles attach each by its residue, up to exchange when p=q. A lone pole here gives the common λ. Thus both remaining arm sums follow.
* Constant S means a path with no junction. The two path lengths on either side are recovered by §1 from its positive terms, with missing sides of length zero. The zero function is a singleton.

**Worked merger (local positivity in §10).** At x=5/2 with p=1,q=2, three unit arms on the first side and two on the second, λ₁=λ₂=13/10. Then S=2/5+(29/25)/(u+13/10). The five values R(0…4) are 130/157,230/367,330/577,430/787,530/997. The mass 29/25 recovers 1 and 2 directly. A pole count alone would undercount the junctions.

The seven nonpath cases include connector, junction and tail ports. C denotes connector distances and two external arm lists. T denotes p,a,near ordinary arms and optionally d,far arms, with p=a=0 at a junction. Forward recursion and rational interpolation recover all seven descriptions. A separate graph construction and BallMatrix.solve_verified at 96 trits enclose all 35 exact readings. Rows of the calculation give description, u, zero-based port index and integer endpoints in units 3^−96.

### §18 | A chain of junctions from an end

Suppose suppressing all intervening degree-two paths gives a chain of J≥1 junctions, each with any number of ordinary arms compatible with its degree. Take the port on the first junction or on one of its ordinary arms. J may instead be an upper bound. The same load protocol reconstructs the chain from 2J+1 readings. Rational type is at most (J,J) by the same determinant expansion. After the initial port removal in §17, the successive pivots are

    Z_j=u+λ_j−w_{d_j}/Z_{j+1},      Z_last=u+λ_last.

Invert each remaining term to find Z_j. Its constant at infinity after subtracting u gives λ_j. The negative coefficient of 1/u gives w_{d_j}, and zero terminates exactly because all connection weights are positive. Subtract the known path contributions to get the ordinary arm sum at each junction. The first junction as port is handled by S=x−Z₁. This recursion assumes an end location in the reduced chain. The arbitrary-port conclusion in §17 covers chains up to two junctions.

### §19 | The sharp obstruction at three junctions

Two junctions are the largest count for universal identification at an arbitrary port with a shared junction load, even if we sweep **both** frequency and load. The following family has maximum degree four. Take k≥2. Join three junctions L,C,R in order, each gap k+1 edges. Attach two leaves to each, plus one arm of length k−1 at R. The resulting 3k+8 vertices admit indistinguishable ports one edge from C toward L or k edges from C toward R. These ports are inequivalent by distance to the middle junction. This is a count threshold over the full class allowing degree four, with no claim of minimal order.

**Mechanism.** Let a=r_k, b=r_k−r_{k−1} and U=x+u−2r₁−2r_k. The edge coupling after elimination has square w_{k+1}=ab and w_k=b/a by the path determinant identity. On deleting either sensor the isolated junction has pivot U+a+b. The remaining pair has diagonals U+a,U+b with the first nearest the sensor for the left experiment and the second nearest for the right. The corresponding inverse diagonals are

    G_a=(U+b)/[U(U+a+b)],    G_b=(U+a)/[U(U+a+b)].

Their contributions to S, after subtracting the common r_{k−1}, are respectively G_a+w_k/(U+a+b) and w_k G_b+1/(U+a+b). Equality is exactly b=w_k a. As a rational identity it extends across intermediate elimination singularities wherever the original resolvents exist. Arbitrary identical replacement branches in place of the two leaves at every junction give the same identity if they contribute the same scalar subtraction and preserve junction status.

**Independent evidence.** At k=2, x=5/2,u=1, both diagonal readings are 84410/133089. **§30.** Replacing unit load at junctions by degree minus two gives 4379430/7528247 and 4326630/7528247. This separates this example. We verified k=2,3,5,10 by 128-trit verified matrix solves. Rows give k, load mode, port, midpoint-system candidate and integer interval endpoints divided by 3^128. All half-integer entries are exactly at the midpoint between consecutive ternary grid points. Integer entries and right sides are exact. Hence the exact midpoint-system candidates solve the intended systems. The enclosing endpoints also certify disjointness.

For k=2, deletion of either observation vertex while retaining loads at the original junctions gives identical characteristic coefficients in ascending powers of x

    0,0,0,0,0,18,−21u,−57+8u²,49u−u³,41−13u²,−23u+u³,−11+3u²,3u,1.

The polynomial identity provides an independent check of the interval solves.

### §20 | Repair with one marked terminal junction

For a chain of at most J junctions as in §18, allow **any** sensor. Mark one terminal junction L. At each of 2J+1 distinct nonnegative common loads u satisfying §8 add extra stiffness s=0,1,2 at L. Write G=(xI−A+uΠ)⁻¹. The three readings at v give

    R_v(s)=G_vv−s G_vL²/(1+sG_LL).

This follows by a rank-one update. Put b=R_v(0)−R_v(1), c=R_v(0)−R_v(2). Then G_LL=(2b−c)/(2(c−b)), G_vL²=b(1+G_LL). The inverse entries are strictly positive by leaf elimination and connectedness. Thus c>b>0.

Interpolate G_LL and apply §18 from the marked end to recover the entire chain. Each G_vL is a rational function of u of type at most (J,J) by minors. Its positive values at 2J+1 points determine it. For completeness, different marked positions are distinguished as follows. Index junctions from 1 at L. At junction j the leading term of G_vL as u grows is u^−j times the product of 1/P_{d−1} over the preceding gaps of lengths d. This follows by elimination from the far end, since each pivot is u+O(1). On an ordinary arm or in the following gap, divide this leading coefficient out. At distance a≥1 on an arm of length l, or in a gap with l internal vertices, the remaining multiplier is P_{l−a}/P_l. This is the response to unit boundary amplitude with zero at the far boundary. At a junction it is one. For a≥1 it lies in [(1−z)t^a,t^a), disjoint for successive a because t<1−z for z≤1/3. It increases strictly in l at fixed a by the explicit path formula. If both an ordinary arm and the following gap have the same l, the gap receives an additional strictly positive contribution from the next junction at every finite u. Only identical ordinary arms remain interchangeable.

With x=5/2 and an upper bound one larger than the actual junction count, the decoder interpolated the terminal function by increasing denominator degree, reconstructed junctions and lengths, then compared predicted transfers on that recovered tree. All 48 ports on the 14-node obstruction, a 30-node five-junction chain and a four-node star returned their exact marked symmetry class. This experiment uses rational path elimination for the sweep and a separate verified matrix check for the three initial readings per port.

### §21 | Replace a whole load sweep by one fixed rational reading

For fixed maximum degree D≥3 and at most J≥1 junctions there are explicit positive integers u,M, independent of the order of the tree, such that **one rational readout** at x=M+1/M distinguishes every pair distinguishable by the entire bivariate function R(x,u). Consequently it reconstructs arbitrary rooted trees with up to two junctions, or longer chains under §18's end condition. Enumerating candidates with the stated structural promise by increasing size terminates on the unique matching type. This choice prioritizes an existence bound over small detuning.

To see this let B=JD+2 and C=2^B[3(D+1)]^J. Normalize the full or vertex-deleted determinant on n remaining vertices by multiplying by t^n(1−t²)^B and substituting x=t+1/t. Its integer coefficient absolute sum in t,u is at most C. Indeed in a forest determinant only fixed vertices and matched edge transpositions contribute. Choose all matched edges incident to junctions first, at most (D+1)^J choices by recording the choice at every junction. Unpaired junctions contribute 1+t²+ut, each chosen edge contributes −t². Remaining nonjunctions form at most B paths because deleting the port and the junctions creates at most 2+JD components and matched nonjunction neighbors are endpoints. A path of l vertices contributes (1−t^{2l+2})/(1−t²). Clearing all denominators contributes coefficient norm at most 2^B. Deleted determinants retain the original load designations. The ratio of the two normalized determinants gives R after multiplying by t.

A cross-difference has integer coefficient norm at most H=2C² and u degree ≤2J. Set u=H+1. A nonzero coefficient polynomial in u cannot vanish there by domination of its highest term. The resulting t polynomial has norm at most H u^{2J}. Set M=1+D+H u^{2J}. At t=1/M its lowest nonzero term dominates the rest. Thus this evaluation preserves all distinctions. For orders at most N the integer matrix M(xI−A+uΠ) is positive definite with determinant at most (M²+1+Mu)^N by Hadamard's inequality. Cramer's rule therefore gives spacing at least (M²+1+Mu)^(−2N) between distinct rational readings. These bounds can be very conservative.

### §22 | The entire tagged experiment in one rational reading

Under §3 there is even a single, predetermined set of integer stiffnesses and integer x, depending only on D,J,m, which distinguishes every rooted marked tree in the class, regardless of original path lengths. This is a finite encoding result. For laboratory measurement the sweep in §3 avoids the very small gap observed below.

**Why terms through degree two suffice.** As functions of the extra tags s at zero, the value and derivatives of the port inverse obey

    R(0)=G_vv,    ∂_i R=−G_vi²,     ∂_i∂_j R=2G_vi G_ij G_jv.

The inverse derivative follows by differentiating the matrix product with its inverse. Positivity at safe x,u gives the terminal data of §3, including i=j. Consequently for any two inequivalent trees the cross-difference of the full and deleted determinants has a nonzero term of total tag degree at most two, as a polynomial in tags with coefficients depending on x,u. Indeed the denominator has nonzero constant term as a rational function of x,u.

**Encoding.** Use the normalization of §21, with a formal variable τ in x=τ+1/τ. Each unpaired junction factor now has at most four terms. Put

    C=2^(JD+2)[4(D+1)]^J,   H=2C²,   U=H+1.

The integer coefficient norm of the normalized cross-difference in τ,u,s is at most H. For m≥2 index tags i=0,…,m−1, set b_i=i+2mi², L=1+2b_{m−1}, a_i=L+b_i. Use a₀=1 if m=1. All pair sums, including repetitions, are distinct since the residue modulo 2m gives i+j and the quotient after subtracting the common shift gives i²+j². Every pair sum exceeds all singles and is smaller than every sum of three or more. Put

    e_i=(2J+1)a_i,     u=U,     s_i=U^{e_i},
    x=D+2+U^{2J max(e_i)+1}.

A tag monomial of degree ≤2 and a common-load power through 2J occupy their own exponent of U. At least one coefficient in τ therefore survives as a nonzero polynomial in the base before evaluating at U, and highest-term dominance keeps it nonzero. Since total load degree is ≤2J, the remaining coefficient norm in τ is at most H U^{2J max(e_i)}. The positive smaller solution τ of τ+1/τ=x is below 1/(x−1), so the first nonzero term dominates all later ones. This establishes injectivity with integer inputs. A terminating decoder for exact data enumerates marked trees by increasing size until equality. No bound on the tree order enters the selected controls. For order ≤N the full determinant is at most (x+u+max s_i)^N by positive definiteness. Distinct readings thus differ by at least (x+u+max s_i)^(−2N).

### §23 | Precision cost in the 14-site example

Mark the left junction of §19 at k=2. For D=4,J=3,m=1, common stiffness, tag increment and detuning have bit lengths 55,385,2363. The exact difference left port minus right is negative. Its absolute value is in [2^−13788,2^−13787) by a rational comparison. **§31.** With the tag omitted the two readings are exactly equal. With the tag included the two rational readings converted separately to scaled intervals at 12,24,48 trits produced unresolved differences at all three scales. Taking the exact GaussianRational real components, subtracting as fractions first and converting the absolute difference at 48 trits instead gives

    [2.828056566495917, 2.828056566495918] × 10^−4151.

This change of arithmetic order resolves a computation. A sensor that had already lost the difference would still lack the necessary precision. The physical change that splits the ports is the terminal load.

### §24 | The precision price of driving two junctions together

Take exactly two junctions, maximum degree D≥3, sensor eccentricity ≤L, and fixed x=t+1/t with z=t² in (0,1/(100D)]. At five fixed distinct nonnegative common stiffnesses, the smallest maximum-coordinate gap between distinct rooted networks is Θ(z^{2L}). With independently controlled junctions, using the Cartesian product of the same five settings, the minimum gap between distinct labeled rooted networks improves to Θ(z^L). Constants can depend on the settings,D,t. In the common experiment labels are ignored. This is a worst-case rate as L grows. Closed coordinate error boxes of radius strictly less than half the minimum gap give certain nearest-candidate recovery.

**Where the loss happens.** Put the sensor midway between two junctions two edges apart. Put ordinary arm lengths n=L−2,n+1 at each junction. Compare with two short arms at one and two long at the other. With δ=r_{n+1}−r_n and a=x−r_n−r_{n+1}, the mixed incident sum S=x−1/R at equal load u is 2/(a+u), whereas the other is 1/(a+u+δ)+1/(a+u−δ). The difference is 2δ²/[(a+u)((a+u)²−δ²)]. The first-order signature cancels exactly, so the gap is O(z^{2L}) since δ=Θ(z^L). Under separate bounded controls differences are O(z^L). This gives both upper bounds.

**Uniform extraction of low moments.** All comparisons below are up to positive constants independent of L. S and R differences are comparable for fixed bounded controls: pivots are bounded above by x plus the largest load and below by the positive root bounds of §8. In the formulas of §17, S has reduced-matrix denominators (before pole cancellation) monic in u, degree at most two with bounded coefficients, since r_j<t and w_j≤1. Multiplying a difference by both denominators yields a polynomial of degree at most four. Its five sampled values control all its coefficients by fixed interpolation, hence the Laurent coefficients of the difference at infinity through u^−4 by division by monic bounded polynomials. With separate loads use the same argument in both variables: denominators are principal determinants with one variable per remaining junction, multiaffine with leading product coefficient one. After replacing loads by reciprocal variables and clearing powers, the denominator constant is one. The sampled grid controls the finitely many expansion coefficients used below. This argument avoids any dependence on pole separation.

**Reduction to one geometry.** A linear term detects a junction port. At a nonjunction the total mass is w_p or w_p+w_q as in §17. Since successive weights decrease by a factor <z, unequal one- or two-term masses have gap at least a constant times z^L by canceling common terms first. A missing zero-distance case is distinguished by the linear term. For a tail port the constant then fixes its tail with the same precision by path increments. For a junction port the mass fixes the connector length d. In the exterior case the first four Laurent coefficients beginning at u^−1 are

    w_p,  −w_p λ₁,  w_p(λ₁²+w_d),  −w_p(λ₁³+2λ₁w_d+w_d λ₂).

Polynomial subtraction with bounded λ_i,w_d thus controls differences in w_pλ₁,w_p w_d,w_p w_dλ₂ once preceding quantities agree. A discrepancy in λ₁ for fixed d is detected at scale ≥z^L by the arm-sum bound §2. If d itself differs, either λ₁ already differs sufficiently or the third coefficient detects w_p w_d. Indeed its difference is bounded by a constant times the measurement gap after correcting by the second coefficient. Finally the far-arm sum has length bound L−p−d and weight w_p w_d, again giving ≥z^L. At a junction port the analogous quantities are the constant, w_d and w_dλ₂. Thus only a connector interior needs more work.

With separate controls the connector terms w_p/(u₁+λ₁) and w_q/(u₂+λ₂) give their moments independently. The distance and arm-sum bounds give ≥z^L, completing that case. Separate controls on a tail or junction port identify orientation via the variable carrying the leading or linear term. For common controls with p=q, the first two moments of the equal-weight pair give its sum and squared difference up to the weight. Two different unordered pairs of λ values must differ in at least one sorted entry by ≥constant times z^{L−p}, using §2. Thus either sums differ on that scale or squared spreads differ by at least its square, giving ≥constant times z^{2L} after weighting.

### §25 | Why unequal distances cannot produce a worse exponent

Take p<q fixed within a comparison, varying freely with L. With w_p,w_q known, write each connector moment as w_p λ₁^j+w_q λ₂^j for j=1,2,3. Differences are controlled by the data gap. If only one λ changes, the first moment suffices. Otherwise let α,β be the first differing ordinary length indices on the two sides after padding to D entries with length-zero arms. Thus 0≤α≤L−p and 0≤β≤L−q. A change in λ corresponds, up to the common factor t(1−z), to a series

    A(z)=Σ a_j z^j/(1−z^{j+1}),      Σ |a_j|≤2D,

with a_j signed multiplicity differences and first nonzero a_α. Use B(z),b_β on the second side. A first nonzero coefficient dominates the tail at this z because all coefficients are integers bounded by 2D. In particular the changes have magnitudes comparable to z^α and z^β.

Put k=q−p. The first moment difference after removing the factor t(1−z)³ z^{p−1}/[(1−z^p)²(1−z^q)²] is

    E(z)=(1−z^q)² A(z)+z^k(1−z^p)² B(z).

Its coefficients have magnitude ≤16D, so any first nonzero coefficient dominates with tail relative to a unit leading term at most 16Dz/(1−z)<1/2. Unless p+α=q+β the first term already suffices. Hence write M=p+α=q+β and r=L−M≥0.

**Cubic moment range.** Put c=w_p/(w_p+w_q). Normalize by the total mass. The mean μ and third central moment c(1−c)(1−2c)(λ₁−λ₂)³ are bounded polynomial combinations of normalized raw moments. If the mean difference is at least half the second-side change, the first moment suffices. Otherwise the difference of the two signed spreads λ₁−λ₂ is at least half the second-side change by μ=λ₂+c(λ₁−λ₂). Since |s³−t³|≥|s−t|³/4 and w_q/w_p<z, the data gap is at least a constant times w_q z^{3β}. This suffices if q+3β≤2L.

**Remaining range.** Now β>q+2r. Strip off z^α from E. Through degree β its coefficients are those of

    f=(1−z^q)² A₀+(1−z^p)² B₀,

where A₀=Σ a_{α+i}z^i, B₀=Σ b_{β+i}z^i have degree ≤r and nonzero constants. Indeed the next harmonic from B first occurs at degree β+1 with coefficient b_β, and that from A occurs strictly later. If q≤r then deg f≤2q+r≤q+2r. Either f has a nonzero term there or the next harmonic survives. Even in the latter case the total exponent in the weighted moment is p−1+α+β+1=M+β≤2L.

If q>r, f cannot vanish through degree q+2r. For 2p≤r, that vanishing would force the polynomial identity (1−2z^q)A₀+(1−z^p)²B₀=0 by keeping degrees only through q+r, since 2p+r≤q+r and 2q>q+r. Coprimality then forces B₀ divisible by 1−2z^q, impossible. For 2p>r divide out the largest common power of two of all coefficients of A₀,B₀ and reduce modulo two. Vanishing through r forces A₀=B₀ modulo two, since the first shifts occur at 2p and 2q. The sum reduces to (z^{2p}+z^{2q})A₀. For p≤r its first surviving term is at most 2p+r≤q+2r. For p>r the original integer coefficient at degree p is simply −2B₀(0) before reduction, also impossible. This settles the lower bound without any generic separation hypothesis.

**§26 | Exploratory route.** Before the parity argument, we tested truncated coefficient-column independence by elimination modulo 1009 over 1≤r≤50, r<q≤floor(3r/2), q−floor(r/2)≤p≤r. It printed no rank failures. The parity argument covers the entire required range.

### §27 | Direct measurement and the recovered tiny gap

For t=1/20, D=3 the calculation uses L=4,16,64,256,1024. It sets one junction's extra u to 0 or 1 and the other to zero. The difference of incident sums for the two trees in §24 is

    δ(u+δ)(2a+u)/[a(a−δ)(a+u)(a+u+δ)].

Multiply by both responses to get the port gap. **§32.** The initial calculation used u+2δ in place of u+δ. Its direct exact check failed immediately, leading to the corrected common denominator. The corrected check uses independent exact fractions through L=64. All five sizes use 100-trit scaled intervals and the cancellation-free path increment δ=t(1−z)² z^n/[(1−z^{n+1})(1−z^{n+2})].

At L=1024 common loading gives [3.8396864326005740,3.8396864326005741]×10^−5328 and the single extra unit gives [1.4486887101526009,1.4486887101526010]×10^−2667. **§33.** Both direct subtractions were unresolved there. The numerical benefit of changing representation and the physical benefit of breaking symmetry are separate effects.

## Additional exact constructions

* **Endpoint path recovery (§34).** Consider an endpoint diagonal Green function for a tridiagonal path with known off-diagonal −1 and diagonals 2−m_j y. Starting at the measured end, 1/G_j=2−m_j y−G_{j+1} with G_{last+1}=0. Positive masses give G_{j+1}=O(1/y) at infinity. The slope of 1/G_j determines m_j, then subtraction gives the next diagonal response. This uses the full rational function.
* **Rational detuning for the unloaded problem (§35).** A uniform bound excludes accidental rational roots. Under §21 with u=0, the degree in τ of the normalized cross-difference can grow with order but its coefficient norm is at most H. Any rational 0<τ<1 with reduced numerator >H separates every distinct unloaded rational response at a regular x=τ+1/τ. Strip powers of τ. A rational root would have numerator dividing the nonzero integer constant term. The same applies to z=τ² since each normalized determinant at zero load is even in τ. This permits dense detuning choices in any open safe interval. Exact rational response equalities persist.
* **Cubic load for one junction (§36).** At rational x and one junction the dependence on load is fractional linear. Equality at the exact algebraic load 2D+∛2 forces identity because the cross-difference has degree ≤2. §17 then recovers the tree. This construction assumes exact access to an algebraic reading.
* **Padded skeletons (§37).** For any pair of trees with identical ordinary rooted adjacency response, choose h≥3 at least their maximum degree and replace every edge by d≥2 edges. Add enough arms of length d−1 at each original vertex to give degree h. Under uniform junction loading the Schur complement is (x+u−h r_{d−1})I−A_original/P_{d−1}. Hence the new rooted responses coincide as rational functions, including with a load prescribed solely by junction degree. This larger construction preceded the smaller obstruction §19.

### §28 | A complementary chain design using repeated control classes

**§29.** A periodic three-class assignment was considered initially. Its direct prefix test fails: looking out from a central junction in the repeating word 012, the two length-three outward prefixes have identical letter counts. This obstructs that coefficient test. Identifiability for that periodic rule is left open.

There is a finite-alphabet alternative. Assume the nonempty junction chain has a fixed assignment of classes such that any two equal-length adjacent blocks, or blocks separated by one junction, have different count vectors. Such assignments of arbitrary finite length exist using eight classes. Take a four-letter word containing no adjacent blocks of equal letter counts (the [Keränen construction](https://content.wolfram.com/sites/19/2010/02/Keranen.pdf)), double each letter, and distinguish the two positions in each doubled pair by a parity label. For adjacent blocks of odd length the parity counts differ. For even length restrict to one parity and use the original word. For a one-junction gap restrict to the parity opposite the gap. The resulting nonempty blocks are adjacent in that parity subsequence and of equal length, as required.

Under the degree and detuning conditions of §3, measure at a full Cartesian grid of 2J+1 safe stiffnesses per class, J an upper bound on junction count. This determines S=x−1/R as a rational function by cross multiplication in each variable. The following argument requires any competing assignments to satisfy the block condition too. Suppress paths as in §17, expand in inverse stiffnesses, and remove the sensor. A junction port has a negative linear load term, identifying that junction's class. Its constant gives the sum of the ordinary and connector subtractions. A port on an ordinary arm has a single degree-one inverse-load term w_p/u_i, identifying the junction distance and class. Subtract the constant to obtain the one-sided response, divide by w_p and invert to expose the adjacent junction pivot, as in §18. A connector port has two degree-one terms with different class labels, identifying the two distances. These reductions leave at most two outward directions of a chain to recover. Known offsets at the port are restored when decoding ordinary arms.

At each stage subtract the response computed on the already exposed pieces, keeping the true diagonal entries of those pieces. For the first new junction at depth j on either direction, the shortest walk out and back contributes a monomial of degree 2j−1. Its exponent vector is twice the counts of the preceding j−1 junctions plus one unit in the new class. Its positive coefficient is the product of the squared couplings along that branch including the initial coupling from the sensor or pivot. This is the inverse-diagonal expansion of (diag(u)+K)⁻¹, where each visited vertex contributes its inverse stiffness. Distinct directions have different preceding counts for j>1 by the block property, and the odd coordinate identifies the new class. For j=1 the two classes differ by the same block property. Thus each new coupling, or termination, is determined. At degree 2j only one diagonal stay can be added to a shortest walk reaching depth j. Subtract stays at earlier known vertices. The stay at depth j contributes minus its diagonal times the known shortest coefficient, with exponent twice the counts through j. These exponent vectors differ across the two directions. This recovers the new diagonals and completes induction. The ordinary-arm decoder then applies. Chain-end tagging in §20 uses fewer settings and a simpler inversion. This alternative allows repeated group assignments without unique terminal labels.

**Most useful next question.** What is the sharp worst-case spacing of the many-junction tagged experiment at bounded drive and stiffness? §24 settles the two-junction scaling. §23 gives an exact one-reading construction for larger graphs with a very high precision cost. The paired terminal experiment provides a direct route to studying finite-resolution recovery. Its advantages are moderate settings and direct consistency checks. It requires individual access to terminal controls.
