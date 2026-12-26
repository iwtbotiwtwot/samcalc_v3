# ONE | Map a branching network through one sensor

One sensor can recover every junction, connecting length and ordinary arm of a finite unweighted tree, including the position of the sensor itself. The experiment needs a common stiffness control at junctions. For arbitrary branching it also uses a separate adjustment at every terminal junction except one. **Omitting two can hide an entire branch**, even if the experimenter sweeps every frequency and exterior control.

The smallest example found here that defeats all common junction stiffness sweeps has just **three junctions and 14 vertices**. On this tree the two sensor positions below give identical readings at every regular drive. Each dash is an edge. Each junction has two additional leaves and R has a third leaf.

    L — o — v — C — o — w — R
            ↑           ↑
         port v      port w

At normalized detuning 5/2 and common stiffness one, both readings equal 84410/133089. Replacing that common stiffness by degree minus two separates them. More generally one individually controlled end suffices for a junction chain of any length. The obstruction is sharp in the number of junctions. With at most two junctions common loading alone suffices.

**What is measured.** A driver acts at the same vertex where the displacement is read. Each experiment returns one diagonal entry of an inverse matrix. Its response to a local stiffness increment reveals how strongly the sensor couples to that location. Paired increments give the transfers between locations with no sensor there. This turns one observation port into a way to measure a whole boundary matrix, which can then be inverted by removing one terminal junction at a time.

**What was tested.** A seven-junction example recovered a missing path from 150 readings per port. A second placement forced the decoder to delay a removal when an unseen connection was present. On a 39-vertex example 945 settings sufficed to fill a table of 1395. All 435 withheld predictions agreed. The first operating point on this larger graph exposed a negative response. ONE-46 gives the corrected uniform operating range, and ONE-56 recovers the information from the original range by rational continuation. The experiments use exact discrete models. Noise tolerances below refer to the particular protocols for which they are derived.

| Question | Result | Where to look |
|---|---|---|
| How can one port map a whole tree? | Terminal transfers, hidden path detection and port location | ONE-33–36, 53 |
| How many settings are needed? | Linear number of pairs per load after calibration, or adaptive stopping without a junction ceiling | ONE-48, 55–57 |
| Can a single reading suffice? | Real and complex decoders for one junction, exact rational encoding for arbitrary bounded junction count | ONE-21–26, 37–39 |
| When does uniform control fail? | Two junctions recoverable, three can hide the port | ONE-27–32 |
| What does asymmetry buy? | Worst-case spacing improves from order z^(2L) to z^L for two junctions | ONE-40–45 |
| What if nothing in the network is changed? | Complete one-junction echo ambiguity list and sharp location threshold | ONE-01, 10–20 |
| What if every site can update nonlinearly? | One final scalar identifies arbitrary bounded-radius trees, but some biases give exact aliases | ONE-02–09 |

**Scope and prior work.** These results are outside SAM, in inverse graph dynamics. Run 104 ONE-04 and FOUR F61 (readings 05 and 08) addressed mixture distinguishability and Fourier placement. Run 105 investigates what can be determined from an unknown port on a branching network. [A Calderón type inverse problem for tree graphs](https://www.sciencedirect.com/science/article/pii/S0024379522001197) treats reconstruction from a boundary matrix. The protocol here derives its terminal data from controlled single-port measurements, including when one terminal is missing. 

**Most useful next question.** What is the sharp worst-case spacing of the many-junction tagged experiment at bounded drive and stiffness? ONE-40 settles the two-junction scaling. ONE-38 gives an exact one-reading construction for larger graphs with a very high precision cost. The paired terminal experiment provides a direct route to studying finite-resolution recovery. Its advantages are moderate settings and direct consistency checks. It requires individual access to terminal controls.

**Reproduction.** Run 105, duck_run_20261226T034032Z, peers/ONE. Start with python3 -B delay_safe.py for the hidden path, python3 -B triple.py for the obstruction and python3 -B loss.py for a direct one-reading decoder. Scripts use fixed enumerations or specified inputs, without random sampling. The byte-identical local samcalc_v3_0.py was copied from ../../reading/01_samcalc_v3_0.py. echoes.py checks the loaded absolute path against the peer file, compares the bytes and checks SHA-256 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. Calculation logs retain the resolved path and digest. Core operations include exact Gaussian rationals, scale-zero convolution, verified matrix solves, least-eigenvalue enclosures and scaled ternary arithmetic. Exact integer and Fraction algorithms handle the graph-specific recurrences, interpolation and decoding. No floating-point step is needed in these derivations. The four additional Duck 2.3.5 / core 0.11.3 native polynomial returns are named under ONE-10 and ONE-30. None was a declared control and no control_outcome was returned. Local comparison failures are recorded separately. The time or frequency variables are dimensionless unless units are given. The notation t in x=t+1/t is an attenuation parameter. In the discrete update sections t indexes time.

## I. One-port reconstruction and its boundary

### ONE-33 | One-port reconstruction theorem

Consider an unknown finite simple tree with unit edge weights, adjacency matrix A, maximum degree ≤D and between 2 and J vertices of degree at least three. Call these vertices junctions. The **junction tree** connects two junctions when their path has no other junction. Store each such edge's original length d≥1. All other paths from a junction to a leaf are ordinary arms. A terminal junction is a leaf of the junction tree. Mark m terminal junctions with distinct control labels, leaving zero or one unmarked. This assumes access to those actuators. Neither distances nor the rest of the topology are supplied.

Fix 0<t≤1/√D and x=t+1/t. Drive and observe an unknown vertex v. For each of 2J+1 distinct common stiffness increments u≥0 satisfying x+u≥2√(D−1) (ONE-46), measure the scalar

    R_v = [(xI−A+uΠ+Σ_i s_i e_i e_iᵀ)⁻¹]_{vv},

where Π is the indicator diagonal of all junctions and the sum runs over the marked terminals. Use one unloaded-tag setting, individual extras s_i=1 and 2, and simultaneous unit extras on each unordered pair. Thus (2J+1)[1+2m+binom(m,2)] exact readings suffice to reconstruct the tree and port up to label-preserving isomorphism. All inputs can be rational. The system is positive definite by path elimination from the leaves (ONE-46). For a harmonic interpretation use ONE-21's drive and multiply the dimensionless stiffness increments by κ, with no damping needed at this detuning. The reconstruction is exact and may be ill-conditioned at large distances. The noise bounds in ONE-23, ONE-26 and ONE-40 are for their respective smaller inverse problems.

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

### ONE-34 | Locating the observing vertex

The positive transfers G_vi recovered above are rational of type at most (J,J) by the minor formula, so the same samples determine their expansions. For a port at junction j or on its ordinary arm, the leading exponent of 1/u in G_vi minus one is dist(j,i) on the junction tree. For a port inside an edge jk it is min(dist(j,i),dist(k,i)). This follows by solving along the ordinary path from its boundary values, using the leading path products above.

There is a direct way to invert those vectors. For a junction projection on S they equal its distance vector. For a junction projection beyond S they equal the attachment vector plus a common integer distance. An edge in S has the componentwise minimum of its endpoint vectors. For a vector v_i in these cases compute min over all tagged i,j, allowing equality, of v_i+v_j−dist(i,j). It is −1 for an edge in S, zero for a vertex in S and twice the offset for a vertex beyond S. For the edge case adding 1/2 to every coordinate gives the true distances to its midpoint and hence identifies the edge. An edge outside S has the same vector as its nearer endpoint. That is the only unresolved choice of projection.

To finish, choose a terminal on the nearer side and divide out the leading transfer coefficient to that junction. The multiplier is one at the junction. At distance a along an ordinary arm of length l or along a gap with l internal vertices, it is P_{l−a}/P_l. As in ONE-31 this determines a,l. A gap and an ordinary arm with identical leading multiplier have different finite responses because the other end of the gap contributes positively. Identical ordinary arms are the same marked symmetry class. Equivalently compare the predicted transfers on the recovered graph at the sampled loads. An exact match at all loads implies equality of the rational functions by the degree bound.

### ONE-35 | Worked hidden-branch reconstruction

Run python3 -B hidden.py > hidden.log and python3 -B delay.py > delay.log. Both examples have 30 original vertices, seven junctions and three tagged terminals 0,1,2. In the locally positive pilot (ONE-54), at t=1/2, x=5/2, D=4 and J=7 there are 15 common loads 0…14 and ten settings each. The first example recovers seven port choices, including unmarked junctions, arms and connector interiors. The second puts the missing path where it actually interferes with the first available peel.

In delay.log the algorithm removes 0,1,2, reads 244/1445 at vertex 3 as the sum w₄+w₂, postpones 3, removes 4 across length four, then follows lengths two and one through 5 to the hidden terminal 6. It locates the sensor one step into the two-edge gap from 3 to 5. The seven-junction gap list is (0,3,3), (1,3,1), (2,4,2), (3,4,4), (3,5,2), (5,6,1) in endpoint,endpoint,length order. The ordinary arm lists at 0…6 are (1,2), (2,3), (1,1), (), (1), (1,2), (1,1). Neither the gap list nor the arms were given to the inversion routine.

Each file contains a case header, exact data by port and increasing u, independent samcalc BallMatrix.solve_verified boxes at u=0 (setting index, endpoints in units of 3^−96), then a result row with recovered port, lengths, arms and removal trace. The exact forward recurrence and independent dense solves agree in all 80 checked boxes. The scripts check the recovered graph and location against the generative input. The timing and branch order in this algorithm are incidental to the mathematical measurement count.

### ONE-36 | Why leaving two arbitrary terminals unmarked can fail

Use the three-junction family ONE-30. Attach the same exterior tree by a new edge at either of its indistinguishable ports, turning the chosen degree-two site into a junction. Its new common diagonal load is identical in both cases. By a rank-one update the two input responses remain equal after this change. Eliminating the hidden part presents exactly that same scalar to the attached exterior. Consequently every measurement in the exterior agrees for every x, common load and every setting of exterior tags. The two terminal junctions L,R inside the hidden part are left unmarked. The two attachments lie at inequivalent positions. For instance use a single marked exterior junction with two ordinary leaves. The distance from that marked junction to C, the sole degree-two vertex in the reduced junction tree, is 2 or k+1. In the reduced tree one can distinguish the two hidden directions by the different terminal arm lists. The example can be extended with arbitrarily many marked exterior terminals. Thus no guarantee covers arbitrary omission of two, even with degree bounded by four.

### ONE-53 | Moving the actuator exposes the hidden branch

For the grafted example of ONE-36 take the exterior to consist of a junction with two leaves, measuring at one leaf. At x=10/3 and u=1, adding s=1 to the exterior junction at k=2 yields the same 10320714183/32235989620 in both attachments. Moving that extra stiffness to L instead gives 1086375609489/3332663197360 versus 271722019566/833550620215. This shows how changing the location of an actuator can replace a sweep that would never distinguish the two sources. python3 -B exterior.py (exterior.log) tests k=2,3,4, both positions and s=0,1,2. Rows give k, tag index (0 for L, 3k+8 for the exterior), increment, and the two exact responses. All 36 BallMatrix.solve_verified calls have zero candidate error because 10/3 is exact on the 80-trit grid. All positive exterior increments tie and all positive increments at L separate for these examples.

### ONE-46 | Corrected load range for multiple junctions

The one-junction threshold x≥(D+1)/√D ensures that ordinary arm counts separate. By itself it is insufficient to keep a multi-junction matrix positive definite. The Cauchy data recovery in ONE-33 uses positivity. In all multi-junction protocols take the common loads u≥0 to satisfy

    x+u ≥ 2√(D−1),          x=t+1/t,  0<t≤1/√D.

This condition gives positive definiteness uniformly in order. Let b=√(D−1). Eliminate from the leaves toward any root. Ordinary nonroot vertices have at most one child, so their pivots are at least x−1/b>b. Here t<1/b implies x>b+1/b. A loaded nonroot junction has at most D−1 children and pivot at least 2b−(D−1)/b=b. The root has positive pivot at least x−2/b or 2b−D/b according to its type. The resulting inverse is entrywise positive by the positive path products. The earlier sufficient suggestion u≥(D−2)t in the peer notes also works, using 1/t in place of b.

For the entire class of finite degree-D trees without a fixed junction-count bound, this load envelope is sharp for uniform positive definiteness. In a complete (D−1)-ary subtree take N consecutive interior levels, including only vertices with a parent and D−1 children. Extend one level beyond the support at both ends. In the orthonormal basis of indicators of these levels divided by the square roots of their sizes, the compression has diagonal x+u and adjacent entries −b. The first sine mode has Rayleigh quotient x+u−2b cos(π/(N+1)), negative for sufficiently large N if the condition fails. This is a statement about positivity. Individual smaller matrices can work below the envelope.

### ONE-47 | Failure that exposed the missing condition

The initial sweep-reduction script sparse.py used D=4,x=5/2 and u=0…30 on a 39-vertex tree with 15 junctions. It failed a terminal-product assertion at zero load (sparse.log). sparse_diag.py (sparse_diag.log) also encountered the smaller-root branch check in hidden.py. sparse_diag2.py (sparse_diag2.log) compared the reconstructed diagonals to direct elimination and found two negative diagonal entries, including −58329960190/31554024777 at vertex 4. Thus the positive-transfer reconstruction was outside its domain. safety.py independently encloses the least eigenvalue and vertex-4 diagonal by 96-trit BallMatrix.lambda_min_bound(28) and solve_verified. safety.log evidence rows give x,u,lower/upper rational eigenvalue endpoints and integer diagonal endpoints at scale 96. The least eigenvalue lies in (−0.017,−0.016) for (5/2,0) and is positive for (5/2,1) and (17/4,0). Earlier finite cases that passed at x=5/2 remain recorded. The repaired protocol uses ONE-46. This correction applies to multi-junction positivity and leaves the one-junction derivations unchanged.

### ONE-54 | The smaller pilots meet the local positivity requirement

The first versions of ONE-27, ONE-31 and ONE-35 used x=5/2 even at u=0. This is below the sufficient envelope for arbitrary degree-four trees. python3 -B original_pivots.py reconstructs the 12 input cases from double.log, tag.log, hidden.log and delay.log. original_pivots.log gives source, order, minimum exact pivot and count of negative pivots when peeling to vertex zero. All 12 minima are positive. Thus those particular unloaded matrices are positive definite, and adding nonnegative diagonal stiffness preserves this property. Positive inverse entries follow by tree elimination. This accounts for their successful reconstruction before the larger 39-site failure.

### ONE-48 | Reducing the number of paired settings

For m≥2 use the full ONE-33 pair list only at the first common load. At every later load at most 2m−3 pairs suffice. The resulting count is at most

    1+2m+binom(m,2) + 2J(4m−2)

instead of a quadratic number of pairs per load. One tag alone needs no paired settings.

Root the junction tree at tag 0. For distinct nonanchor tags i,j with last common ancestor k, form Q_ij=G_ij G₀₀/(G₀ᵢ G₀ⱼ). On a tree, cutting at a separating vertex k gives G_ab=G_ak G_kb/G_kk for a,b on opposite sides by Schur elimination. Thus Q_ij=G_kk G₀₀/G₀k² depends only on k. It increases strictly down a ray since each additional edge multiplies it by the reciprocal squared normalized correlation, greater than one by the positive two-by-two principal minor. Write Q_ii by the same ratio with k=i. The descendants of k among nonanchor tags are therefore exactly the indices l with Q_il≥Q_ij. This recovers ancestor classes by comparing along the ray to i even when unrelated classes happen to have equal numerical values. Those classes are topological and persist across common loads.

The later pair list comprises m−1 anchor pairs and one representative for each branching ancestor. There are at most m−2 such ancestors in the pruned rooted tree with m−1 nonanchor leaves. Recompute Q on each representative and fill all omitted entries from the anchor products. Thus the original boundary reconstruction still applies.

### ONE-55 | Corrected sweep and withheld readings

The positive-definiteness repair in ONE-46 was tested with x=17/4,t=1/4,D=4 at common loads starting from zero. In the same directory run python3 -B with double_safe.py, matrix_safe.py, tag_safe.py, hidden_safe.py, delay_safe.py and sparse_safe.py in that order, redirecting each to its matching .log file. The second script reads double_safe.log. These versions retain the graph construction and decoder and import the corrected operating point. They preserve the seven ONE-27 examples, every one of the 48 ONE-31 ports and the eight ONE-35 trials. The postponed residual in delay_safe.log is 1060880/19088161. The corresponding unmodified pilot readings are retained under their earlier names.

**ONE-55b.** For the larger case sparse_safe.log records 39 vertices, 15 junctions, eight tags 0…7 and an unmarked terminal at index 14 which serves as the port. The tags sit two at a time on junctions 8 through 11, connected through junctions 12 and 13. At u=0 the full pair list yields six distinct branching ancestor classes. All 28 pairs at this first load are retained. For u=1…30 the decoder measures only the seven anchor pairs and six class representatives in addition to baseline and individual readings. The resulting 945 settings replace 1395. All inferred entries at u=0,30 agree with dense 96-trit verified inversions (72 upper triangle boxes). At the other 29 loads, each of the 15 withheld pairs was separately evaluated as a validation channel. All 435 agree exactly with the completed boundary block. The final distance matrix has within-sibling distance 2, distance 4 inside a half between other pairs, and 5 across halves.

The records are case, clusters, measured, box, heldout and terminal distances. The measured rows list u, baseline, individual settings in tag order (1 then 2), then pairs. At zero the pair order is lexicographic. Subsequent loads use anchor pairs followed by the first member of each listed class. Boxes give u,i,j and integer endpoints in units 3^−96. Held-out values are in increasing load then lexicographic pair order. They are omitted from the input to the completion algorithm.

### ONE-56 | Reuse the pilot even when the positive branch fails

There is an alternative to changing the experimental settings. Keep x fixed as in ONE-33. For each full tag pattern take any 2J+1 distinct common loads where the matrix is nonsingular. The scalar R_v itself has type at most (J,J) by the minor formula. Interpolate this scalar **before** applying the positive-transfer formulas. Evaluate the recovered rational functions at any safe common loads. Thus positivity is needed by that inversion step, while exact original readings need only be regular. If the number of junctions is bounded, this also permits an isolated missing load to be replaced by another regular value. This is an algebraic continuation claim. Under measurement noise rational extrapolation introduces a separate conditioning problem.

python3 -B continuation.py uses the case header of sparse.log and the original x=5/2. It generates all 45 patterns for u=0…30 on the same graph and predicts u=31 from the rational interpolants. All 45 predictions equal the direct fractions at 31. The degrees of reduced denominators are 9 for five patterns, 12 for 24, and 15 for 16. continuation.log gives row, pattern index, degree, prediction, then input fractions in load order. The recovered terminal-4 diagonal 7774828299750032021998417310/254001745620362990868860839937 is enclosed by an independent 96-trit solve in the terminal box row. This reuses the geometry and original operating points of the failed branch calculation. That first run stopped at the initial load and the complete source table was produced by this follow-up.

### ONE-57 | Stop without knowing the number of junctions

The full-pattern experiment in ONE-33 needs no junction-count ceiling if safe settings can be added adaptively. Assume D is bounded, m tags are supplied as specified and the data are exact. For each pattern start from a safe common load and parameterize further increases by y≥0. The matrix at y=0 is positive definite. Factoring out its square root writes each scalar response as a positive quadratic form of (I+yB)⁻¹ with B positive semidefinite of rank at most the number of junctions. Hence

    R(y)=c+Σ_{l=1}^q a_l/(y+λ_l),

where the λ_l are distinct and positive, a_l>0 and c≥0. Only modes visible at this sensor count. For two increasing disjoint lists of nonnegative values α_i,β_j of length r form

    L_ij=[R(α_i)−R(β_j)]/(β_j−α_i).

This equals the product of the Cauchy matrix 1/(α_i+λ_l), the positive residue diagonal and the transpose of its β analogue. With poles ordered increasingly, every square minor through order q is positive by the Cauchy determinant formula and Cauchy–Binet. Thus the rank is min(r,q). Use even and odd successive increments. At the first rank deficiency q=r−1 exactly, and the available 2q+2 scalar values suffice to interpolate R. The case q=0 terminates with the first pair.

Complete every pattern this way. The resulting rational functions supply all required evaluations of the terminal matrix by ONE-33. Each terminal entry is rational because the original network is finite. To compute it symbolically, the positive transfers are the positive square roots of rational squares on the safe interval, obtained by reducing numerator and denominator and taking polynomial square roots with sign selected there. The same applies to the pair quadratic discriminant. Alternatively each entry is determined by its values throughout that interval. The moment stripping then stops when the residual sum of coupling squares reaches zero. No relation equating the number of visible poles to the number of junctions is needed.

**ONE-57b.** Run python3 -B loewner.py after continuation.py. It takes the positive-range pilot samples u=1…30 and adds direct values at 31,32. Exact elimination on the nested 16-by-16 table gives leading rank drops matching all 45 reduced degrees above. loewner.log gives pattern index,q,required sample count and the two added readings. The resulting per-pattern stopping rule would use 5·20+24·26+16·32=1236 measurements instead of 1440 when assigning 32 to every pattern. This is a different design from the pair reduction in ONE-48.

## II. How much individual control is necessary?

### ONE-27 | Two junctions with identical tunable loads

A shared control works even when the unknown tree has two junctions of possibly different degrees and the port can lie anywhere. Assume a finite unweighted tree of maximum degree D≥3. Apply the same nonnegative stiffness u to each vertex of degree at least three (the junctions). Fix x=t+1/t with 0<t<1 and t²≤1/D. Read R(u), the port diagonal inverse of xI−A+uΠ where Π is the diagonal indicator of the junctions. Five distinct nonnegative u values satisfying x+u≥2√(D−1) suffice for exact reconstruction if the number of junctions is at most two. For zero junctions interpret the tree as a path. Positive definiteness follows from ONE-46.

Use S(u)=x−1/R(u). Its numerator and denominator have degree at most two by expansion in the loaded entries of the full and deleted determinants. Equality at five points implies identity by cross multiplication. Reconstruct by linear interpolation of numerator and monic denominator, trying smallest denominator degree first. With rational x an alternative is a single exact algebraic readout at u=2D+2^(1/5), provided the datum is given in the number field. The degree is five by Eisenstein after shifting by 2D and so no nonzero cross-difference can vanish. This is an exact representation statement. ONE-29 gives a rational alternative.

**Geometry of the readout.** Define w_j=1/P_{j−1}² for positive j using ONE-21. An unloaded path of d edges between retained vertices contributes r_{d−1} to each diagonal subtraction and coupling magnitude 1/P_{d−1} by elimination. Ordinary arms contribute their r_b. A junction's reduced diagonal is u+λ where λ=x minus all its incident subtractions. Every unknown ordinary arm sum H below decodes by ONE-21, taking zero to mean the empty list.

* At a junction S=−u+H with one junction. With another junction at distance d it is −u+H+r_{d−1}+w_d/(u+λ₂). The residue identifies d since w_j strictly decreases. Subtraction then gives both arm sums.
* At a nonjunction on an outer arm with tail a and distance p≥1 to the near junction,

      S=r_a+r_{p−1}+w_p/[u+λ₁−w_d/(u+λ₂)].

  Omit the inner fraction for a single junction. With two, λ₁=x−r_{p−1}−r_{d−1}−H₁ and λ₂=x−r_{d−1}−H₂. The mass (coefficient of 1/u at infinity) gives p, the constant gives a. Invert the remaining term and subtract u+λ₁, identified by its asymptote. The residual gives d and λ₂ or vanishes. Hence every arm length follows.
* Between the junctions, at distances p≤q, the two sides separate on port deletion. Then

      S=r_{p−1}+r_{q−1}+w_p/(u+λ₁)+w_q/(u+λ₂),

  where λ_i=x minus the corresponding r_{distance−1} and ordinary arm sum. The mass w_p+w_q identifies p,q even when the poles merge. Indeed w_{j+1}/w_j=r_j²<1/D. The intervals [w_p,2w_p] are disjoint and equality at the lower end means a single side. Subtracting w_p gives w_q. For distinct poles attach each by its residue, up to exchange when p=q. A lone pole here gives the common λ. Thus both remaining arm sums follow.
* Constant S means a path with no junction. The two path lengths on either side are recovered by ONE-21 from its positive terms, with missing sides of length zero. The zero function is a singleton.

**Worked merger (local positivity in ONE-54).** At x=5/2 with p=1,q=2, three unit arms on the first side and two on the second, λ₁=λ₂=13/10. Then S=2/5+(29/25)/(u+13/10). The five values R(0…4) are 130/157,230/367,330/577,430/787,530/997. The mass 29/25 recovers 1 and 2 directly. A pole count alone would undercount the junctions.

Run python3 -B double.py > double.log then python3 -B matrixcheck.py > matrixcheck.log. The seven nonpath cases include connector, junction and tail ports. C denotes connector distances and two external arm lists. T denotes p,a,near ordinary arms and optionally d,far arms, with p=a=0 at a junction. Forward recursion and rational interpolation recover all seven descriptions. A separate graph construction and BallMatrix.solve_verified at 96 trits enclose all 35 exact readings. Rows of matrixcheck.log give description, u, zero-based port index and integer endpoints in units 3^−96.

### ONE-28 | A chain of junctions from an end

Suppose suppressing all intervening degree-two paths gives a chain of J≥1 junctions, each with any number of ordinary arms compatible with its degree. Take the port on the first junction or on one of its ordinary arms. J may instead be an upper bound. The same load protocol reconstructs the chain from 2J+1 readings. Rational type is at most (J,J) by the same determinant expansion. After the initial port removal in ONE-27, the successive pivots are

    Z_j=u+λ_j−w_{d_j}/Z_{j+1},      Z_last=u+λ_last.

Invert each remaining term to find Z_j. Its constant at infinity after subtracting u gives λ_j. The negative coefficient of 1/u gives w_{d_j}, and zero terminates exactly because all connection weights are positive. Subtract the known path contributions to get the ordinary arm sum at each junction. The first junction as port is handled by S=x−Z₁. This recursion assumes an end location in the reduced chain. The arbitrary-port conclusion in ONE-27 covers chains up to two junctions.

### ONE-30 | The sharp obstruction at three junctions

Two junctions are the largest count for universal identification at an arbitrary port with a shared junction load, even if we sweep **both** frequency and load. The following family has maximum degree four. Take k≥2. Join three junctions L,C,R in order, each gap k+1 edges. Attach two leaves to each, plus one arm of length k−1 at R. The resulting 3k+8 vertices admit indistinguishable ports one edge from C toward L or k edges from C toward R. These ports are inequivalent by distance to the middle junction. This is a count threshold over the full class allowing degree four, with no claim of minimal order.

**Mechanism.** Let a=r_k, b=r_k−r_{k−1} and U=x+u−2r₁−2r_k. The edge coupling after elimination has square w_{k+1}=ab and w_k=b/a by the path determinant identity. On deleting either sensor the isolated junction has pivot U+a+b. The remaining pair has diagonals U+a,U+b with the first nearest the sensor for the left experiment and the second nearest for the right. The corresponding inverse diagonals are

    G_a=(U+b)/[U(U+a+b)],    G_b=(U+a)/[U(U+a+b)].

Their contributions to S, after subtracting the common r_{k−1}, are respectively G_a+w_k/(U+a+b) and w_k G_b+1/(U+a+b). Equality is exactly b=w_k a. As a rational identity it extends across intermediate elimination singularities wherever the original resolvents exist. Arbitrary identical replacement branches in place of the two leaves at every junction give the same identity if they contribute the same scalar subtraction and preserve junction status.

**Independent evidence.** At k=2, x=5/2,u=1, both diagonal readings are 84410/133089. **ONE-32.** Replacing unit load at junctions by degree minus two gives 4379430/7528247 and 4326630/7528247. This separates this example. python3 -B triple.py (triple.log) checks k=2,3,5,10 by 128-trit verified matrix solves. Rows give k, load mode, port, midpoint-system candidate and integer interval endpoints divided by 3^128. All half-integer entries are exactly at the midpoint between consecutive ternary grid points. Integer entries and right sides are exact. Hence the exact midpoint-system candidates solve the intended systems. The enclosing endpoints also certify disjointness.

For k=2 the script also creates two native GEN3_PARAMETRIC_CHARPOLY tasks. Submit ONE_TRIPLE_L.json and ONE_TRIPLE_R.json with ./native submit, using fresh keys on replay. Both returned COMPLETED. The deleted matrices keep loads at the original junctions. ONE_TRIPLE_L.return and ONE_TRIPLE_R.return, returned.characteristic_coefficients in ascending x then u, give identical arrays

    0,0,0,0,0,18,−21u,−57+8u²,49u−u³,41−13u²,−23u+u³,−11+3u²,3u,1.

The native CLI adds a final file-location line. Parse its first JSON object. The general identity and this exact coefficient check are independent of the interval solves.

### ONE-31 | Repair with one marked terminal junction

For a chain of at most J junctions as in ONE-28, allow **any** sensor. Mark one terminal junction L. At each of 2J+1 distinct nonnegative common loads u satisfying ONE-46 add extra stiffness s=0,1,2 at L. Write G=(xI−A+uΠ)⁻¹. The three readings at v give

    R_v(s)=G_vv−s G_vL²/(1+sG_LL).

This follows by a rank-one update. Put b=R_v(0)−R_v(1), c=R_v(0)−R_v(2). Then G_LL=(2b−c)/(2(c−b)), G_vL²=b(1+G_LL). The inverse entries are strictly positive by leaf elimination and connectedness. Thus c>b>0.

Interpolate G_LL and apply ONE-28 from the marked end to recover the entire chain. Each G_vL is a rational function of u of type at most (J,J) by minors. Its positive values at 2J+1 points determine it. For completeness, different marked positions are distinguished as follows. Index junctions from 1 at L. At junction j the leading term of G_vL as u grows is u^−j times the product of 1/P_{d−1} over the preceding gaps of lengths d. This follows by elimination from the far end, since each pivot is u+O(1). On an ordinary arm or in the following gap, divide this leading coefficient out. At distance a≥1 on an arm of length l, or in a gap with l internal vertices, the remaining multiplier is P_{l−a}/P_l. This is the response to unit boundary amplitude with zero at the far boundary. At a junction it is one. For a≥1 it lies in [(1−z)t^a,t^a), disjoint for successive a because t<1−z for z≤1/3. It increases strictly in l at fixed a by the explicit path formula. If both an ordinary arm and the following gap have the same l, the gap receives an additional strictly positive contribution from the next junction at every finite u. Only identical ordinary arms remain interchangeable.

Run python3 -B tag.py > tag.log. With x=5/2 and an upper bound one larger than the actual junction count, the decoder interpolated the terminal function by increasing denominator degree, reconstructed junctions and lengths, then compared predicted transfers on that recovered tree. All 48 ports on the 14-node obstruction, a 30-node five-junction chain and a four-node star returned their exact marked symmetry class. Each case header gives the ordinary arm lists, gaps and order. Rows give port index, true location, recovered possible indices, three independent 128-trit BallMatrix.solve_verified boxes at u=0 (integer endpoints), then all exact readings in increasing u with s=0,1,2 inside each u. This experiment uses rational path elimination for the sweep and a separate verified matrix check for the three initial readings per port.

### ONE-29 | Replace a whole load sweep by one fixed rational reading

For fixed maximum degree D≥3 and at most J≥1 junctions there are explicit positive integers u,M, independent of the order of the tree, such that **one rational readout** at x=M+1/M distinguishes every pair distinguishable by the entire bivariate function R(x,u). Consequently it reconstructs arbitrary rooted trees with up to two junctions, or longer chains under ONE-28's end condition. Enumerating candidates with the stated structural promise by increasing size terminates on the unique matching type. This choice prioritizes an existence bound over small detuning.

To see this let B=JD+2 and C=2^B[3(D+1)]^J. Normalize the full or vertex-deleted determinant on n remaining vertices by multiplying by t^n(1−t²)^B and substituting x=t+1/t. Its integer coefficient absolute sum in t,u is at most C. Indeed in a forest determinant only fixed vertices and matched edge transpositions contribute. Choose all matched edges incident to junctions first, at most (D+1)^J choices by recording the choice at every junction. Unpaired junctions contribute 1+t²+ut, each chosen edge contributes −t². Remaining nonjunctions form at most B paths because deleting the port and the junctions creates at most 2+JD components and matched nonjunction neighbors are endpoints. A path of l vertices contributes (1−t^{2l+2})/(1−t²). Clearing all denominators contributes coefficient norm at most 2^B. Deleted determinants retain the original load designations. The ratio of the two normalized determinants gives R after multiplying by t.

A cross-difference has integer coefficient norm at most H=2C² and u degree ≤2J. Set u=H+1. A nonzero coefficient polynomial in u cannot vanish there by domination of its highest term. The resulting t polynomial has norm at most H u^{2J}. Set M=1+D+H u^{2J}. At t=1/M its lowest nonzero term dominates the rest. Thus this evaluation preserves all distinctions. For orders at most N the integer matrix M(xI−A+uΠ) is positive definite with determinant at most (M²+1+Mu)^N by Hadamard's inequality. Cramer's rule therefore gives spacing at least (M²+1+Mu)^(−2N) between distinct rational readings. These bounds can be very conservative.

### ONE-37 | The entire tagged experiment in one rational reading

Under ONE-33 there is even a single, predetermined set of integer stiffnesses and integer x, depending only on D,J,m, which distinguishes every rooted marked tree in the class, regardless of original path lengths. This is a finite encoding result. For laboratory measurement the sweep in ONE-33 avoids the very small gap observed below.

**Why terms through degree two suffice.** As functions of the extra tags s at zero, the value and derivatives of the port inverse obey

    R(0)=G_vv,    ∂_i R=−G_vi²,     ∂_i∂_j R=2G_vi G_ij G_jv.

The inverse derivative follows by differentiating the matrix product with its inverse. Positivity at safe x,u gives the terminal data of ONE-33, including i=j. Consequently for any two inequivalent trees the cross-difference of the full and deleted determinants has a nonzero term of total tag degree at most two, as a polynomial in tags with coefficients depending on x,u. Indeed the denominator has nonzero constant term as a rational function of x,u.

**Encoding.** Use the normalization of ONE-29, with a formal variable τ in x=τ+1/τ. Each unpaired junction factor now has at most four terms. Put

    C=2^(JD+2)[4(D+1)]^J,   H=2C²,   U=H+1.

The integer coefficient norm of the normalized cross-difference in τ,u,s is at most H. For m≥2 index tags i=0,…,m−1, set b_i=i+2mi², L=1+2b_{m−1}, a_i=L+b_i. Use a₀=1 if m=1. All pair sums, including repetitions, are distinct since the residue modulo 2m gives i+j and the quotient after subtracting the common shift gives i²+j². Every pair sum exceeds all singles and is smaller than every sum of three or more. Put

    e_i=(2J+1)a_i,     u=U,     s_i=U^{e_i},
    x=D+2+U^{2J max(e_i)+1}.

A tag monomial of degree ≤2 and a common-load power through 2J occupy their own exponent of U. At least one coefficient in τ therefore survives as a nonzero polynomial in the base before evaluating at U, and highest-term dominance keeps it nonzero. Since total load degree is ≤2J, the remaining coefficient norm in τ is at most H U^{2J max(e_i)}. The positive smaller solution τ of τ+1/τ=x is below 1/(x−1), so the first nonzero term dominates all later ones. This establishes injectivity with integer inputs. A terminating decoder for exact data enumerates marked trees by increasing size until equality. No bound on the tree order enters the selected controls. For order ≤N the full determinant is at most (x+u+max s_i)^N by positive definiteness. Distinct readings thus differ by at least (x+u+max s_i)^(−2N).

### ONE-38 | Precision cost in the 14-site example

Run python3 -B coded.py > coded.log. Mark the left junction of ONE-30 at k=2. For D=4,J=3,m=1, common stiffness, tag increment and detuning have bit lengths 55,385,2363. The exact difference left port minus right is negative. Its absolute value is in [2^−13788,2^−13787) by a rational comparison. **ONE-39.** With the tag omitted the two readings are exactly equal. With the tag included the two rational readings converted separately to scaled intervals at 12,24,48 trits produced unresolved differences at all three scales. Taking the exact GaussianRational real components, subtracting as fractions first and converting the absolute difference at 48 trits instead gives

    [2.828056566495917, 2.828056566495918] × 10^−4151.

This change of arithmetic order resolves a computation. A sensor that had already lost the difference would still lack the necessary precision. The physical change that splits the ports is the terminal load.

### ONE-40 | The precision price of driving two junctions together

Take exactly two junctions, maximum degree D≥3, sensor eccentricity ≤L, and fixed x=t+1/t with z=t² in (0,1/(100D)]. At five fixed distinct nonnegative common stiffnesses, the smallest maximum-coordinate gap between distinct rooted networks is Θ(z^{2L}). With independently controlled junctions, using the Cartesian product of the same five settings, the minimum gap between distinct labeled rooted networks improves to Θ(z^L). Constants can depend on the settings,D,t. In the common experiment labels are ignored. This is a worst-case rate as L grows. Closed coordinate error boxes of radius strictly less than half the minimum gap give certain nearest-candidate recovery.

**Where the loss happens.** Put the sensor midway between two junctions two edges apart. Put ordinary arm lengths n=L−2,n+1 at each junction. Compare with two short arms at one and two long at the other. With δ=r_{n+1}−r_n and a=x−r_n−r_{n+1}, the mixed incident sum S=x−1/R at equal load u is 2/(a+u), whereas the other is 1/(a+u+δ)+1/(a+u−δ). The difference is 2δ²/[(a+u)((a+u)²−δ²)]. The first-order signature cancels exactly, so the gap is O(z^{2L}) since δ=Θ(z^L). Under separate bounded controls differences are O(z^L). This gives both upper bounds.

**Uniform extraction of low moments.** All comparisons below are up to positive constants independent of L. S and R differences are comparable for fixed bounded controls: pivots are bounded above by x plus the largest load and below by the positive root bounds of ONE-46. In the formulas of ONE-27, S has reduced-matrix denominators (before pole cancellation) monic in u, degree at most two with bounded coefficients, since r_j<t and w_j≤1. Multiplying a difference by both denominators yields a polynomial of degree at most four. Its five sampled values control all its coefficients by fixed interpolation, hence the Laurent coefficients of the difference at infinity through u^−4 by division by monic bounded polynomials. With separate loads use the same argument in both variables: denominators are principal determinants with one variable per remaining junction, multiaffine with leading product coefficient one. After replacing loads by reciprocal variables and clearing powers, the denominator constant is one. The sampled grid controls the finitely many expansion coefficients used below. This argument avoids any dependence on pole separation.

**Reduction to one geometry.** A linear term detects a junction port. At a nonjunction the total mass is w_p or w_p+w_q as in ONE-27. Since successive weights decrease by a factor <z, unequal one- or two-term masses have gap at least a constant times z^L by canceling common terms first. A missing zero-distance case is distinguished by the linear term. For a tail port the constant then fixes its tail with the same precision by path increments. For a junction port the mass fixes the connector length d. In the exterior case the first four Laurent coefficients beginning at u^−1 are

    w_p,  −w_p λ₁,  w_p(λ₁²+w_d),  −w_p(λ₁³+2λ₁w_d+w_d λ₂).

Polynomial subtraction with bounded λ_i,w_d thus controls differences in w_pλ₁,w_p w_d,w_p w_dλ₂ once preceding quantities agree. A discrepancy in λ₁ for fixed d is detected at scale ≥z^L by the arm-sum bound ONE-23. If d itself differs, either λ₁ already differs sufficiently or the third coefficient detects w_p w_d. Indeed its difference is bounded by a constant times the measurement gap after correcting by the second coefficient. Finally the far-arm sum has length bound L−p−d and weight w_p w_d, again giving ≥z^L. At a junction port the analogous quantities are the constant, w_d and w_dλ₂. Thus only a connector interior needs more work.

With separate controls the connector terms w_p/(u₁+λ₁) and w_q/(u₂+λ₂) give their moments independently. The distance and arm-sum bounds give ≥z^L, completing that case. Separate controls on a tail or junction port identify orientation via the variable carrying the leading or linear term. For common controls with p=q, the first two moments of the equal-weight pair give its sum and squared difference up to the weight. Two different unordered pairs of λ values must differ in at least one sorted entry by ≥constant times z^{L−p}, using ONE-23. Thus either sums differ on that scale or squared spreads differ by at least its square, giving ≥constant times z^{2L} after weighting.

### ONE-41 | Why unequal distances cannot produce a worse exponent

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

**ONE-45 | Exploratory route.** Before the parity argument, shiftcheck.py tested truncated coefficient-column independence by elimination modulo 1009 over 1≤r≤50, r<q≤floor(3r/2), q−floor(r/2)≤p≤r. It printed no rank failures (empty shiftcheck.log). The parity argument covers the entire required range.

### ONE-42 | Direct measurement and the recovered tiny gap

Run python3 -B rate_fixed.py. For t=1/20, D=3 the script uses L=4,16,64,256,1024. It sets one junction's extra u to 0 or 1 and the other to zero. The difference of incident sums for the two trees in ONE-40 is

    δ(u+δ)(2a+u)/[a(a−δ)(a+u)(a+u+δ)].

Multiply by both responses to get the port gap. **ONE-43.** The first script rate.py used u+2δ in place of u+δ. Its direct exact check failed immediately (rate.log), leading to the corrected common denominator. The corrected check uses independent exact fractions through L=64. All five sizes use 100-trit scaled intervals and the cancellation-free path increment δ=t(1−z)² z^n/[(1−z^{n+1})(1−z^{n+2})].

rate_fixed.log records L,u,whether direct interval subtraction contained zero, the positive gap and the gap divided by z^{(2−u)L} as scientific lower/upper mantissas and exponent. At L=1024 common loading gives [3.8396864326005740,3.8396864326005741]×10^−5328 and the single extra unit gives [1.4486887101526009,1.4486887101526010]×10^−2667. **ONE-44.** Both direct subtractions were unresolved there. The numerical benefit of changing representation and the physical benefit of breaking symmetry are separate effects.

## III. Practical single-reading decoders for one junction

### ONE-21 | One complex datum, arbitrary arm lengths

Here a loss at the junction encodes the distance in the phase-sensitive response, then the arm lengths can be read in sequence.

**Model.** A finite simple unweighted tree has exactly one vertex c of degree h≥3. Only an upper bound D≥h is required. Let A be its adjacency matrix. Drive an unknown vertex v and measure the complex response at v. The junction alone carries unit loss in the normalized equation

    (xI−A−i e_c e_cᵀ)y=e_v,          R=y_v.

One realization uses displacement in units of drive length, time dependence exp(−iωt), identical on-site angular frequency ω₀, unitless adjacency weighted by κ>0 in s^−2 and junction damping coefficient γ in s^−1 in the mass-normalized equation. Set x=(ω₀²−ω²)/κ and γω/κ=1 at the chosen positive drive frequency ω in rad/s. Measure the forced harmonic component relative to the drive, including its phase. Initial free oscillations are excluded. This requires a junction-selective load, which could be installed by local degree, and calibrated coupling. The theorem concerns this discrete model.

**Result.** At every x≥(D+1)/√D the one complex number R identifies the entire rooted tree up to isomorphism. The sharpness statement concerns a uniform half-line of drives (ONE-22). The following decoder uses no list of candidate trees.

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

**Independent construction check.** Run python3 -B loss.py. The forward calculation explicitly builds each graph and recursively eliminates all vertices toward the driven port using unchanged samcalc GaussianRational. The decoder receives only t and R and uses exact rational recurrences with checked integer square roots. loss.log includes six worked cases and three exhaustive sweeps over sorted positive arm lists and inequivalent ports. The triples (maximum order,D,number recovered) are (18,4,4232), (16,9,5426), (14,16,2555), with t=1/√D in each. The 12213 trials include overlap between sweeps.

### ONE-22 | Sharp drive boundary

At the center compare D arms of length j+1 with one of length j and D−1 of length 2j+1. Equality is e_j+(D−1)e_{2j+1}=D e_{j+1}. Clearing positive denominators leaves

    1−Dz+(D−z)z^{j+1}=0.

At z₀=1/D the left side is positive. On a small closed neighborhood in (0,1) it tends with its derivative to 1−Dz. Hence for all sufficiently large j there is a root approaching from above with

    z_j=z₀+(1−z₀²+o(1))z₀^{j+1}.

This follows by the mean value theorem. Its drive x is below the cutoff and tends to it. Both measurements exist because the imaginary load keeps the center pivot nonzero. These trees even have the same degree. A center-only adjustment of the load cannot separate this pair at that drive since the real branch sums already coincide.

**Finite check.** python3 -B boundary.py evaluates the path recurrences directly at normalized shifts 1−z₀²±10^−6. boundary.log columns are D,j,trits k,sign and lower/upper integers for D r_{j+1}−r_j−(D−1)r_{2j+1} in units 3^−k. For D=3,4,9,16 both j=16 and j=64 had signs +,−. **ONE-24.** All four j=4 cases gave +,+. The fixed narrow asymptotic bracket misses those early roots. The exact equation retains the dependence on z in z^{j+1}.

### ONE-52 | The finite correction to ONE-24

At j=4 the comparison polynomial is f(z)=1−Dz+(D−z)z^5. It decreases on [1/D,2/5] since f′≤D(−1+5(2/5)^4)<0. For D=3,4,9,16 it changes sign across that interval. This gives a unique root there and bypasses the missed early asymptotic bracket. Run python3 -B short_root.py. short_root.log contains D, each rational endpoint after 72 bisections, the lower and upper samcalc integers for f in units of 3^−140 and the normalized displacement D⁵(z−1/D). For example at D=3 the z interval is [23885942442007125649861/70835497243044678205440,11942971221003562824931/35417748621522339102720].

### ONE-23 | How much precision does the measurement need?

For fixed D and x as in ONE-21, consider all rooted types of eccentricity at most L, meaning every vertex is within L edges of the sensor. Their minimum complex R spacing is Θ_{D,x}(z^L) as L grows. Thus at the threshold the error scale is D^−L. Worst-case additive error disks must have radius strictly less than half the minimum spacing. This is an information bound. Nearest candidate decoding in this finite class attains it. The exact floor decoder above assumes noiseless data.

To see the lower bound first compare S. A center and another port differ in imaginary part by at least 1−1/(1+t²). For distances p<q with p≥1, the gap in imaginary parts is at least 1/P_{p−1}² times the smaller of

    1/[1+(x−2/x)²]−1/x²,       1/[1+(x−3/x)²]−z.

Both are positive by ONE-21 and 1/P_{p−1}²≥(1−z)² z^{p−1}. At fixed p (including zero), different H values have gap at least C z^{L−p} for a positive constant depending only on D,x. Indeed different counts have normalized gap at least 1/(D+1). For equal counts cancel common arms. If M remain on each side and j is the shortest remaining length, one normalized deficit sum exceeds the other by at least

    e_j+(M−1)e_{L−p}−M e_{j+1}.

For M≥2 this is ≥e_{L−p} and for M=1 at least (1−z)e_j. At p>0 the derivative of Im S with respect to H is ≥2t/[P_{p−1}²(1+x²)²]. At p=0 the real part gives H directly. With identical p and H, different tails are separated by path increments r_{a+1}−r_a=1/(P_a P_{a+1})≥t(1−z)²z^a. Finally |R−R′|=|S−S′||R R′| and |R|≥1/(2x+1) by the displayed formulas. For the upper bound use center-rooted (1,1,L−1) and (1,1,L). Their |R|≤1 and their difference in S is at most t z^{L−1}. This gives matching order.

### ONE-25 | One real reading with junction stiffening

The complex method has a sharp drive threshold. A real-only protocol also works. It uses a larger detuning and replaces junction damping by an increase in local stiffness. In the same normalized units choose

    0<z=t²≤1/(8D),    x=t+1/t,    K=√(3D)−1,
    R=[(xI−A+(K/t)e_c e_cᵀ)⁻¹]_{vv}.

Here the physical mass-normalized stiffness increment is κK/t in s^−2. All assumptions on topology and the driven port are as in ONE-21. One scalar R determines the entire rooted network. The key is to recover the sensor-side tail and the remote arm counts together, one distance at a time. The junction gain compresses each remote count into the gap between adjacent tail decisions.

**Separation equations.** Use a for the tail length, p for junction distance, m for the number of other arms and h′=H/t=Σ(1−e_b), summing over their lengths. Define E=2−(x−1/R)/t. At the center E=2+K/z−h′>2 and ONE-21 applies directly to h′. Otherwise

    E=e_a+C(h′),     C(u)=z^{p−1} U/(1+sU),
    U=K−z(u−1),     s=(1−z^p)/(1−z).

Indeed a normalized deficit d on an incident sum propagates one step as zd/(1+zd), starting with 1+K/z−h′ at the junction. On 1≤u≤D, we have K−1/8≤U≤K, 1≤s≤24/23, and √(2D)≤1+sU≤2√D. Consequently

    z^{p−1}/2<C(u)≤z^{p−1}K/(K+1),
    z^p/(4D)≤−C′(u)≤z^p/(2D).

Here m≥2 guarantees h′>1. The bound on C also gives E<2. These inequalities suffice for a sequential decoder.

* The unique r with E in [z^r/2,2z^r] is min(a,p−1). If a=r then E≥e_r≥(1−z)z^r. Otherwise E≤[K/(K+1)+z]z^r, strictly smaller since 2z<1/(K+1). In the first case subtract e_a and identify p from C lying in [z^{p−1}/2,z^{p−1}]. In the second case p=r+1 and a≥p.
* At stage j=0 the unknown remote digit is m, with h′ between m−m e₁ and m. For j≥1 it is the count of arms of length j. Given previous counts, subtract their exact deficits from m to set the current upper bound on h′. If l arms have length j and M were still unassigned, subtract l e_j and allow an additional deficit from 0 to (M−l)e_{j+1}. This is an explicit interval for each candidate digit.
* At every stage j≥0 with a still unknown first test a=p+j versus a>p+j. The remote contribution ranges over width ≤z^{p+j}/2 by the derivative bound and at most D remaining terms (at j=0 use e₀=1). The gap between the two tail options is ≥(1−2z)z^{p+j}. Thus these intervals separate. Subtract the tail once identified.
* For adjacent remote digits the h′ intervals are separated by at least (1−Dz)z^j. At j=0 this follows from m≤D−1. At j≥1 use e_j≥(1−z)z^j and M≤D−1. Thus C separates them by at least 7z^{p+j}/(32D). An unresolved tail contributes at most z^{p+j+1}. The remaining margin is at least 3z^{p+j}/(32D). Read the unique compatible digit. Stop when the tail and all m lengths are known. At a central port there is no tail to interleave and the count margins are larger.

### ONE-26 | Certified real-data tolerance

If the eccentricity is at most L, an enclosing interval for E of width less than 3z^L/(32D) suffices. All digit decisions stop by p+j=L, and the initial tests have larger margins by z≤1/(8D) and 1/(K+1)−2z>3/(32D). With exact drive and load, a measured R with absolute error at most

    ε=t³ z^L/[128 D (1+K+z)²]

is sufficient. Indeed every true R≥1/(x+K/t) by the positive Schur complement. The box centered at the observation with radius ε is bounded below by half that lower bound. Mapping both endpoints to E yields width ≤8ε(1+K+z)²/t³, within the stated margin. A known radius bound only sets the precision budget. With exact R the procedure stops as soon as the lengths are recovered. Center-rooted trees differing by replacing length L−1 by L show the same order z^L is necessary by the path increment bound.

**Reproduction.** python3 -B realprobe.py uses outward trit arithmetic on the forward response. Exact rational interval decisions act on the box enlarged by ε on each side. Each decision accepts the unique branch whose interval intersects the uncertainty box. The gap bound ensures no second branch can intersect. realprobe.log has two OK rows (D,t,K,maximum order,count), then six examples (rooted type,D,t,K,L,scale,lower and upper R integers,ε,decoded type). Divide integer endpoints by 3^scale. The catalog runs recovered 1863 cases for D=3,t=1/5,K=2 through order 18 and 1662 cases for D=12,t=1/10,K=5 through order 13. The example [1,1;1,5] used ε=1/108300000000000. A separate example with tail 100 and two other arms 100 recovered at 552 trits. The input box test includes arithmetic width and an additive budget. The preceding inequality handles centering at an unknown perturbed observation.

**Prior work and scope.** [Inverse Problems for Trees](https://link.springer.com/chapter/10.1007/978-3-662-67872-5_20) describes boundary reconstruction on metric trees. The present derivations concern a finite adjacency model with a specified local junction change.

## IV. What the unloaded network hides

### ONE-01 | First collision

The first calculation asked whether a root pulse could identify its position on an unknown tree. Drive a rooted unweighted tree with a unit impulse and update every vertex synchronously by summing its neighbors. Observe only the root. The even-time generating series is E=1/(1−z Σ E_child) by cutting walks at each first return. Odd returns vanish by bipartiteness. Through nine vertices the numbers of rooted trees are 1,1,2,4,9,20,48,115,286. Only the last size has a collision among equal sizes, with exactly one pair

    (()(()((((()))))))    (((()))((()(()))))

where parentheses contain the children. Both give 1,2,6,21,78,298,1157,4538,17918,71061. Indeed E is the root cofactor divided by determinant of I−√z A for adjacency A. Only even powers of √z occur and cross products have degree at most n−1 in z. Agreement through z^n suffices forever, hence every linear input at this port gives identical output by superposition. Recursively enumerating multisets of smaller trees in size/index order visits each type once by unique root decomposition. Run python3 -B echoes.py (echoes.log). Every series inverse was checked by samcalc convolution at scale zero. The script verifies the local module path, byte equality to reading 01 and preparation SHA-256.

### ONE-10 | One tree, two indistinguishable sensor locations

The ONE-01 twins are the same unrooted tree. From its single degree-three center the arm lengths are 1,2,5. The two probes lie one edge down arm 2 or two edges down arm 5. Adding arbitrary diagonal load g at the probe leaves the characteristic polynomial identical between probes. Run python3 -B spectral.py then submit ONE_TREE_A.json and ONE_TREE_B.json via ./native submit on a fresh run with fresh keys. Both GEN3_PARAMETRIC_CHARPOLY returns (ONE_TREE_A.return and ONE_TREE_B.return, returned.characteristic_coefficients in ascending x then g) give

    x^9−8x^7+20x^5−17x^3+4x − g(x^8−6x^6+10x^4−4x²).

The coefficient of −g is the vertex-deleted polynomial by expansion in the loaded entry. Its ratio to the unloaded polynomial is the diagonal resolvent. Thus a linear load sweep at the port cannot distinguish these positions. The saved ./native show --full text includes a trailing location line, so a whole-file JSON parse gave Extra data. Read the first JSON object only.

### ONE-11 | Complete sensor ambiguity law for a starlike tree

Within any finite simple unweighted tree with exactly one vertex of degree ≥3, two root adjacency impulse responses agree only under an automorphism or for the ONE-10 pair. Consequently a linear impulse supplemented by the ONE-02 two-tick readout always identifies the port up to symmetry on a known such tree. [Lepović and Gutman](https://www.sciencedirect.com/science/article/pii/S0012365X01001698) addressed spectra of distinct starlike trees. Here the question concerns positions within one tree.

Let h be center degree. The center is identified by its two-step count. For other ports let distances to center be p≤q and distances to their own outer leaves A,B. Compare the two rays seen from each port to straight paths. The first degree discrepancy at distance d changes the count at time 2d+2 by the degree difference. Indeed the only affected walks then go straight to the discrepancy, traverse one outgoing edge and retrace the route. Identical shorter tails in the two observations cancel exactly. If p=q, unequal tails are detected at their first difference, and equal tails give symmetry. If p<q, a tail shorter than p must therefore be matched identically, in which case the center discrepancy at p remains. Otherwise equality requires h−2−[A=p]+[B=p]=0. Hence h=3, A=p and B>p. The ports cannot be on the same arm since that would give B<A.

The arms now have lengths 2p,q+B,c. Write P_j for the path polynomial on j vertices, P₀=1, P₁=x, P_{j+1}=xP_j−P_{j−1}. Site deletion leaves a tail and a central path with arm c attached. Expanding on the attachment edge gives for the first site

    P_p(P_{p+q+B}P_c−P_{p−1}P_{B+q} P_{c−1})

For the second site it gives P_B(P_{q+2p}P_c−P_{q−1}P_{2p}P_{c−1}). Subtract the first from the second. The path recurrence (or P_j(2cos θ)=sin((j+1)θ)/sin θ) gives the required identity uP_c=vP_{c−1} with

    u=P_{B−p−1}P_{p+q−1},
    v=P_B P_{q−1}P_{2p}−P_p P_{p−1}P_{B+q}.

At x=2, P_j=j+1, so u=(B−p)(p+q)>0 and v/u=1+1/c. Thus F=v−2u≤0, where

    F=B(2pq−p²−3p−q)+q(−p²+3p+1)+p²−p.

For p≥3 the B coefficient at q=p+1 is p²−2p−1>0 and increases with q. At B=p+1 the slope in q is p²+4p>0 and the value for q=p+1 is 2p². This excludes all p≥3. For p=2,q≥4 we have F=B(3q−10)+3q+2>0. For p=1,q≥4 we have F=B(q−4)+3q>0.

For (p,q)=(2,3) or (1,3), F=11−B or 9−B respectively, and F>−u/2. Thus c=1 and B=11 or 9. For (1,2), c=3−12/(B+3), yielding (B,c)=(3,1) or (9,2). Evaluation at x=3 in atthree.py (atthree.log) leaves only (1,2,3,1) in p,q,B,c order. The other three residuals all equal −6600. Existence follows from ONE-10. The exploratory integer sweep python3 -B spider.py (spider.log) tested the same deletion equality through 65 vertices at x=2^68. Its early stop uses strict decrease of P_c/P_{c−1} by the recurrence for x>2. The all-size argument above bypasses enumeration.

### ONE-18 | A hidden larger network can imitate a smaller one forever

Now even the tree is unknown. Write [p,A;B] for a root at distance p≥1 from the unique junction, with A edges remaining to the outer leaf and multiset B of other arm lengths. All edges have unit weight. Among all finite unweighted starlike trees, allowing arbitrary junction degree ≥3, the complete list of distinct rooted types with the same adjacency impulse response is

    [1,k;k,k]  ↔  [1,2k+1;k−1,k+1]    for k≥2
    [1,1;1,3]  ↔  [2,5;1,1]
    [1,1;1,5]  ↔  [2,3;1,2].

The first line has sizes 3k+2 and 4k+3. The second has sizes 7 and 10. The third gives two positions on the same nine-node tree. The first two lines show why knowledge of network size matters.

**Existence.** The sum of incident branch responses at the root is x−1/R_v. Set u=r_k using ONE-16 notation. For the large tree r_{k−1}=x−1/u, r_{k+1}=1/(x−u) and r_{2k+1}=(1−u²)/(x−2u) by the path recurrence. Its incident sum is (1−u²)/(x−2u)+u(x−u)/(x−2u)=u+1/(x−2u), the small tree's sum. The two sporadic identities are checked by exact walks through the larger size using the determinant degree bound ONE-01. Run python3 -B twins.py (twins.log, first two data rows and k=2…15).

**ONE-20 | How the families appeared.** python3 -B unknown.py (unknown.log) enumerated noncentral ports via exact path messages. At x=3 through size 40 for h=3 there were 48060 different readings and ten repeated entries. The other sweeps (h,size bound,x)=(4,30,3),(5,30,4),(6,26,4) gave 30526,44541,19520 distinct readings and zero repeats. A console check retained in cross.log repeated the h=3 search through 20 at 3,4,5,10,17/6 with five repeats each. Reproduce by calling generate(3,20,x) in unknown.py with the same dictionary loop. To distinguish these numerical observations from the full rational identities, the following derivation uses formal series at infinity.

### ONE-19 | Exhaustion of all rooted starlike aliases

Use x=t+1/t, z=t² as formal variables near t=0. The leading term at order x^−3 of R_v gives root degree. A junction root immediately reveals the multiset of arm lengths by subtracting contributions in increasing length order, since r_j/t=1−e_j with

    e_j=(1−z)z^j/(1−z^{j+1}).

Each e_j starts with z^j. For a noncentral root set g=h−2, D=g−Σ_{b in B} e_b and s_p=z+⋯+z^p. The normalized observation is

    W=(x−1/R_v)/t−2 = F_p(D)−e_A,   F_p(D)=z^p D/(1−s_p D).

Indeed the normalized transfer of a branch sum 1+D is 1/(1−zD), giving this formula by iteration. Here F_p denotes a rational map local to this section. Once A is known, the leading order and coefficient of W+e_A give p and g. Inverting the map gives D, hence every length in B by successive lowest powers.

**First visible term.** If A<p the leading term is −z^A. If A>p it is g z^p. If A=p it is (g−1)z^p unless g=1. The two positive possibilities at the same leading order with different g cannot coincide. For A=p and g≥2 the next coefficient is g²+1−n₁≥g²−g, where n_j counts other arms of length j. With A>p and leading coefficient g−1 it is at most (g−1)². When A=p,g=1, the first coefficient after cancellation is 2−n₁ at order p+1. If n₁=2 then W=−2z^{2p+1}(1−z)/[(1+z^{p+1})(1−z^{p+1})], uniquely recognizable. If n₁=0, the leading 2 could also be mistaken for a higher-degree junction. This case is addressed below. Two exceptional roots of the same leading order and coefficient have the same p and A, hence agree in full.

**Common p and g, unequal tails.** Take A<A′, both larger than p. Let primes mark the second tree. Write r=A−p≥1. Subtraction gives

    Σ e_b′ − Σ e_b = z^−p(e_A−e_A′)(1−s_pD)(1−s_pD′).

Divide by 1−z. Coefficients below r give equal arm multiplicities there. At r and r+1 we get n′_r−n_r=1 and n′_{r+1}−n_{r+1}=−2g−[A′=A+1]. Each tree has g+1 other arms. Hence g=1, A′≥A+2, B=(r+1,r+1), B′=(r,s) with s≥r+2. At r+2, after canceling the common [r=1] contribution, one obtains

    [s=r+2] = 1−2[p≥2]−[A′=A+2].

Thus p=1. The first line of ONE-18 already supplies a partner with k=r+1. Any different partner would have to match that partner as well. For unequal larger tails this would require the smaller of those two partners to have two equal other arms, impossible since each has unequal arms. Equal tails fix the whole tree.

**Exceptional root p=A, g=1.** The remaining possible partner has visible order q=p+1. Write its tail as A′. An ordinary root with A′=q and g′≥2 is impossible because the exceptional next coefficient is at most 2 for n₁=0 and at most 1 for n₁=1, below g′²−g′ at the corresponding leading coefficient 2 or 1. These bounds follow by expanding W through z^{p+2}. Hence A′>q.

We use that equality of root rational functions entails equal largest eigenvalues. For a connected tree a positive top eigenvector contributes a pole at every port by the spectral theorem. Equivalently, above the individual path spectra the top eigenvalue solves x=Σ r_j at the center, with x−Σ r_j strictly increasing by the path recursion. At x>2 this test compares Σ (1−e_j) with 1+1/z.

If n₁=0 the proposed partner has g′=2 and a long arm L=q+A′≥2p+3≥5. At z=1/2 the original three-arm normalized sum is strictly below 3. Four arms including lengths at least 1,1,2,5 have sum above 3 there by substitution. Thus only (1,1,1,L) could work. Its largest eigenvalue corresponds to 1/2<z<3/5 since the normalized sum crosses 1+1/z between those endpoints. There e_L=(2z−1)/(z(1+z)). The original normalized sum is at most 3−e_{2p}, strictly below 1+1/z since e_{2p}/e_L>z^−3>1+z. This excludes n₁=0.

If n₁=1 write B=(1,c), c≥2. Now g′=1. Write a=A′−q and E=1−W/(z^q+s_q W), so W=F_q(1−E). The two expansions give

    E/(1−z) = (2[p=1]+[c=2])z + (1+2[p=2]−2[p=1]+[c=3])z² + O(z³)
            = (n′₁+[a=1])z + (n′₂+[a=2]−2[a=1])z² + O(z³).

For the first line substitute D=1/(1+z)−e_c. With e_c set to zero, 1−E=(1−z)(1+z−2z^p)/(1−z^{p+1})². Restoring e_c adds z^{c−1}(1+O(z²)) to E/(1−z). The second line follows by the same subtraction as for common p.

For p=1, c=2 forces n′₁=2,a=1 and fails the second coefficient. For c=3 the two coefficients force B′=(1,1), a>2. For c>3 they force B′=(1,2),a=1. In the first surviving case A′ is uniquely fixed by strict increase of r_j for x>2. In the second c is fixed by the same monotonicity at large x. The two verified sporadic pairs therefore exhaust p=1.

For p≥2 and c=2 the partner has at most one unit arm among B′, and its long arm is strictly longer than 2p. Its arm lengths sorted increasingly dominate (1,2,2p), contradicting equal top eigenvalues. For c=3 both other arms are at least two. The transfer from lengths (1,3) to (2,2) strictly increases the response sum by decreasing increments r_{j+1}−r_j=1/(P_j P_{j+1}) at x≥2. The original top eigenvalue is above 2 by substitution at 2. Thus again there is strict separation. For c≥4,p=2 the coefficients require B′=(2,2),a=2. At x=2 the incident sum of this partner has a pole since 4/3 propagates to 3/2,2,∞. The original has initial sum 1/2+c/(c+1)<3/2 and remains finite through two propagations.

Finally c≥4,p≥3 gives both other arms ≥2, at least one ≥3 by the second coefficient, and long arm ≥7. Set z=(√5−1)/2. At this value 1+1/z=2+1/(1+z), strictly above the original normalized sum. The partner's sum is at least (1−e₂)+(1−e₃)+(1−e₇)>1+1/z by substituting z²=1−z. This excludes the last possibility. Thus the three lines of ONE-18 exhaust all cases.

### ONE-16 | One linear drive suffices above a sharp threshold

Take a finite simple unweighted tree with one junction of degree h≥3 and arms of arbitrary positive integer lengths. Drive and read the same unknown vertex v. Measure the diagonal entry R_v of (xI−A)⁻¹ for adjacency A. The harmonic interpretation with units is in ONE-13. Define

    z₀ = 1−√((h−2)/(h−1)),       x₀ = √z₀ + 1/√z₀.

For every x≥x₀, any two different ports have different exact readings unless related by symmetry or the exceptional pair of ONE-10. Thus one may precompute a lookup table without optimizing over the arm lengths. A single reading within less than half the smallest distinct table gap suffices for nearest-value identification. The gap depends on the tree. ONE-17 shows that lowering the threshold by any positive amount admits additional collisions somewhere in this class.

**Proof and readout algorithm.** Write x=t+1/t with 0<t<1 and z=t²≤z₀<3/10. The branch response of a path of length j is

    r_j=P_{j−1}/P_j=t(1−z^j)/(1−z^{j+1}),   r₀=0.

This follows by eliminating the terminal vertex repeatedly with r↦1/(x−r). Here P_j are path characteristic polynomials as in ONE-11. Every nonempty arm gives 1/x≤r_j<t. Since (h−1)z<1 we have x>ht, so all pivots through junction elimination are positive and xI−A is positive definite. To compute R_v sum the incident branch responses and take the reciprocal of x minus that sum, propagating from the leaves. This is a linear resolvent calculation, distinct from the synchronous reciprocal protocol of ONE-02.

Along each arm the reading strictly decreases away from the center. Indeed cut an edge and compare the inverse pivots on its two sides. The side facing the leaf has response <t. For the junction side the sum from its other h−1 arms is at least (h−1)/x>t and the resulting inverse pivot exceeds t. Propagating this side toward the cut preserves >t. When rejoining, the two responses are divided by the same positive factor one minus their product. This also distinguishes the center.

On different arms write distances from the center p≤q and remaining distances to the outer leaves A,B respectively (A,B here are lengths). Let H be the sum of responses of the other h−2 arms. Then

    (h−2)/(1+z) ≤ H/t < h−2.

Eliminating these arms leaves a path with diagonal at the center reduced by H. Its second minus first deleted determinant equals

    U−HV,   U=P_{B−A−1}P_{p+q−1},
    V=P_A P_B P_{q−p−1} + P_{p−1}P_{q−1}P_{B−A−1}.

Extend P_{−1}=0 and P_{−j−2}=−P_j. To verify, the first deletion gives P_A(P_{p+q+B}−H P_{p−1}P_{B+q}) and the second P_B(P_{q+p+A}−H P_{q−1}P_{p+A}). Expand with P_{i+j}=P_iP_j−P_{i−1}P_{j−1} and the recurrence. Equality of readings means U=HV because the denominator is common. If A=B the criterion gives exactly p=q, which exchanges identical arms.

For A≠B set T=tV/U. Its second summand is

    J=z(1−z^p)(1−z^q)/[(1−z)(1−z^{p+q})] < z/(1−z).

When A>B the first summand is nonpositive, so (H/t)T<1 since (h−1)z<1. The same holds if p=q. For A<B and p<q the first summand is

    L=z^{p−A}(1−z^{A+1})(1−z^{B+1})(1−z^{q−p})
      /[(1−z)(1−z^{B−A})(1−z^{p+q})].

* For p>A, L<z/(1−z)². Hence (H/t)T<(h−2)[(1−z)^(−2)−1]≤1, the origin of the cutoff.
* For p<A, L≥(1−z)²/z, giving (H/t)T>1 since z<3/10 and (1−z)²>z(1+z). For p=A and h≥4 use L≥(1−z)² and z≤1−√(2/3)<1/5, so again (H/t)T>1.
* It remains to take p=A and h=3 with third arm length c. Here T strictly increases in q and decreases in B. This follows from the factors (1−z^{q−p})/(1−z^{p+q}), (1−z^q)/(1−z^{p+q}) and (1−z^{B+1})/(1−z^{B−p}). Also H=r_c increases with c. At q=p+1 and B→∞ the limiting T is (1−z^{p+1})²/[(1−z)(1−z^{2p+1})]. For p≥2 this exceeds 1+z because z²>2z^{p+1}. For p=1 and q≥3 the limit at q=3 exceeds 1+z by z(1−z−z²+z⁴)/(1−z⁴). Both exclude equality even at c=1. For p=1,q=2,c≥2 the limit is (1+z)²/(1+z+z²), greater than t/r₂=(1+z+z²)/(1+z) since z−z³−z⁴>0. Finally for p=1,q=2,c=1 the value B=3 gives equality by ONE-10, unique by strict monotonicity.

This also independently recovers the within-tree classification in ONE-11.

### ONE-17 | Sharpness and the scale of the last collision

For any fixed h take arms 2p−1,3p and h−2 copies of p. Place ports at distances p and 2p on the first two arms. These have A=p−1 and B=p. For z near z₀ and w=z^p, the quantity (H/t)T above is exactly

    f(z,w)=(h−2)(1−w)/(1−zw) · z/(1−z)²
           · [(1−w)²(1−zw)+(1−z)(1−w)(1−w²)]/(1−w³).

At w=0 this is (h−2)[(1−z)^(−2)−1], equal to one at z₀ with derivative 2(h−2)/(1−z₀)³. Its w derivative there is −(h−2)z₀(5−3z₀+z₀²)/(1−z₀)². Since z^p and pz^{p−1} tend uniformly to zero on a compact neighborhood in (0,1/(h−1)), the composite converges with its derivative. It has exactly one root of f=1 in that neighborhood for large p. By the mean value theorem the collision obeys

    z_p = z₀ + (K+o(1)) z₀^p,    K=z₀(1−z₀)(5−3z₀+z₀²)/2.

Thus x_p approaches x₀ from below. These ports are inequivalent and their readings differ at x₀. The interval is free of spectral poles by the same pivot argument.

**Prediction check.** Run python3 -B cutoff.py. It independently checks the prediction by recursively eliminating the two sides of each port with the normalized update r/t↦1/(1+z−z r/t). For each h=3,4,8,32 and p=16,32,64,128 it encloses both predicted points z₀+(K±10^−6)z₀^p. At every lower point the first minus second normalized response is strictly negative and at every upper point strictly positive. cutoff.log gives h,p,trits k,choice of sign, lower/upper z endpoints and lower/upper response difference endpoints, all four endpoints in units of 3^−k. Scale k=12p+96. Input constants are exact and square roots and recurrences rounded outward by the unchanged calculator. The bracket is an existence check by continuity. It does not rely on a sampled maximum.

### ONE-13 | A smaller tree predicts when two sensors agree

A tree that hides the position of a pulse sensor also predicts the blind frequencies of three larger trees. At the first example the hidden sensor sits on a nine-node tree. Its nine adjacency eigenvalues specify the candidate frequencies on trees of sizes 16, 16 and 20. The surprising link came from the three cases rejected by ONE-11. Their numerical residuals at 3 were identical. Computing every coefficient with samcalc revealed the negative of the original nine-node polynomial in all three cases.

Use a dimensionless network equation (xI−A)y=e_v with unit coupling on each edge and drive at v. Read the same port y_v. For spectral parameter x off the spectrum this is χ_deleted/χ by Cramer's rule. This is a discrete linear model. In a harmonic realization with identical on-site frequency ω₀, mass-normalized coupling κ>0 and equation ü+ω₀²u−κAu=κ e_v cos(ωt), x=(ω₀²−ω²)/κ. Frequencies are angular in rad/s, κ in s^−2 and displacements normalized to unit drive length. Assume ω₀²>κ times the largest adjacency eigenvalue, no damping and read the forced component only. To include every listed x one may take ω₀²>3κ by the degree bound.

Write S(a,b,c) for three paths of edge lengths a,b,c attached at one center. Let F_m be the adjacency characteristic polynomial of S(1,2,m−4), m≥5. In each row place the first and second ports on the first and second arms respectively, at distances p,q from the center.

| family | arms | (p,q) | excluded roots of F_m |
|---|---|---|---|
| A | 2,m+2,2 | 1,2 | ±1 when 3 divides m |
| B | 2,m+3,1 | 1,3 | none |
| C | 4,m+5,1 | 2,3 | roots of x⁴−3x²+1 when m≡4 mod 5 |

In every row the second deleted polynomial minus the first is **−F_m**. Consequently the readouts coincide exactly at the m distinct roots of F_m except for the exclusions in the table, where the full system is singular. At m=9 the blind counts are 7,9,5. For a direct distinguishing drive, x=3 works for every row and every m, since the spectra lie strictly below 3 by connectedness, maximum degree three and the existence of leaves (propagate equality from a maximum absolute eigenvector entry).

**Derivation.** Use the path polynomials and deleted difference uP_c−vP_{c−1} of ONE-11. In its (p,q,B,c) notation the rows are (1,2,m,2), (1,3,m,1), (2,3,m+2,1). Every term depends on m through just one path factor and hence satisfies H_{m+1}=xH_m−H_{m−1}. At m=3 and 4 direct substitution in all three gives x−x³ and −1+3x²−x⁴. These are −F₃ and −F₄ on extending F backward from F₅=P₅−x and F₄=P₄ by the path recurrence. Thus the identity holds throughout. F_m has simple roots. If the center value is nonzero then each arm is uniquely determined (a singular path block would contradict solvability since every eigenvector has nonzero endpoint). If the center vanishes, at most two arms can support a given eigenvalue since P₁,P₂ have no common root. One linear constraint at the center then leaves at most one dimension. Symmetry implies simplicity.

### ONE-14 | Why the exceptions are periodic

Let G_m denote the full polynomial for a table row. It too obeys the same recurrence. Consecutive F have no common root by reducing to F₃,F₄. Hence at a zero of F_m we have G_m=0 exactly when W=F_m G_{m+1}−F_{m+1}G_m vanishes. W is independent of m by the recurrence. Put y=x². Expand at m=5 using χ(S(a,b,c))=P_{a+b+1}P_c−P_a P_b P_{c−1} to obtain

    W_A = (y−1)² (y⁴−8y³+18y²−9y+1)
    W_B = P₆(x) (y³−5y²+4y−1)
    W_C = P₄(x) (y⁶−11y⁵+43y⁴−72y³+51y²−14y+1).

The last factor of W_B is minus the invariant F_m²+F_{m+1}²−xF_m F_{m+1}, nonzero at each root of F_m. The last factors of A,C are irreducible over the rationals. Modulo two their reductions y⁴+y+1 and y⁶+y⁵+y⁴+y²+1 have no divisors among monic polynomials of degrees 1 through half their degree (irreducible.py). Both are negative at y=41/10 (−21119/10000 and −4707569/1000000), hence have a larger real root. But every F_m root has square below 41/10. Indeed for x≥√(41/10), write r=(x−√(x²−4))/2. At the endpoint F₄/F₃=551/(310x)>r by squaring, and F₄/F₃=x−2/x−1/[x(x²−1)] increases while r decreases. The ratio recurrence t↦x−1/t preserves t>r. Thus no such x is a root, and bipartiteness covers negative x. A common squared root would force the irreducible polynomial to divide the polynomial in y obtained by removing any factor x from F_m according to parity. This contradicts its larger root.

It remains to check P₂,P₆,P₄ respectively. At x=2cos(kπ/(s+1)), a zero of P_s, advancing the recurrence s+1 places multiplies any solution by (−1)^k. A single period suffices. For reproducibility, the monic gcd of F_m with each path polynomial, computed from F₃=x³−x,F₄=P₄ by ordinary division, is

    s=2, m=5..7    1, P₂, 1
    s=6, m=5..11   1, 1, 1, 1, 1, 1, 1
    s=4, m=5..9    1, 1, 1, 1, P₄.

This gives the table. No spectral interpolation or discretization is involved.

**Reproduction.** Use python3 -B followed by each script name. defects.py (defects.log) computes the four sparse coefficient lists by scale-zero samcalc convolution. family.py (family.log) extends the calculation over m=2…10. poles.py (poles.log) independently compares F_m against P₆ and the full A,B,C polynomials by rational Euclidean division for m=5…25. wronskian.py (initial wronskian.log, extended norm.log) gives W coefficients, path divisors and invariant. **ONE-15.** The optional symbolic package sympy was unavailable. factors.py (factors.log) instead searches small integer factors in y by exact division. The displayed products can be checked by multiplication. irreducible.py (irreducible.log) checks both residual factors by finite enumeration. These checks complement the all-size recurrence. The native cross-check for the initial F₉ is in ONE-10.

## V. Programmable local updates

### ONE-02 | Two ticks separate the twins

Change the update rule while retaining one readout. Give every vertex the same programmable response, with synchronous initial x=1 and x_v(t+1)=1/(b_t−Σ_{u~v} x_u(t)). Only root x is measured. These are dimensionless discrete network variables. Bias b_t>Δ+1 for maximum degree Δ keeps states in (0,1]. At tick one both roots have degree two. Their neighbor degrees are {1,3} and {2,2}. With first bias b>4 the difference of neighbor sums at tick one is 2/[(b−2)(b−1)(b−3)] by common denominators. Thus the second readout separates for every pair of biases above four, by strict monotonicity. At constant five it gives 4/17 versus 3/13. Independent additive readout errors bounded by ε permit certain discrimination exactly when ε<1/442 by disjointness of closed intervals. Run python3 -B reciprocal.py (reciprocal.log), which checks every vertex through four updates with 96-trit intervals against exact fractions.

### ONE-03 | Universal one-port tree identification

Use independent global biases as indeterminates. Define C₀=* and C_{t+1}(v) as the multiset of neighboring C_t. Each color determines every earlier color by truncation. The rational state at tick t identifies C_t exactly. For induction, invert the state and subtract from the current bias. For t≥2 this recovers a sum of simple fractions in the preceding bias over the field of earlier biases. Distinct neighboring colors have distinct poles by induction, as their reciprocal responses have numerator one. Residues give multiplicities without cancellation. Tick one directly encodes degree.

For a tree C_t gives the rooted radius-t ball. At each child delete one copy of its parent's color at the appropriate earlier depth from its multiset, available by truncation. Repeat outward, deleting only the incoming edge. Equal copies are interchangeable and a tree has no further identifications. Conversely updates only depend on that ball. Thus for a finite family a single common bias schedule in any open safe box distinguishes all distinct radius-t balls using just the last root value. Indeed finitely many nonzero polynomial differences after clearing denominators cannot cover an open box by their zero sets. Rational choices suffice by density. For at most n vertices t=n−1 suffices and is necessary for n≥2 by comparing endpoint-rooted paths on n−1 and n vertices. This is an implementation of neighborhood refinement. It requires programmable local dynamics and exact readout for the generic statement.

### ONE-04 | Constructing a bias schedule

In a finite candidate catalog include all rerootings. Suppose the current neighbor sums distinguish the next colors. To keep this true one step later, avoid equalities between distinct multisets of next colors after applying the reciprocal with bias b and summing. Each difference is a sum of simple fractions with nonzero integer residues after cancellation. With maximum degree Δ, clearing denominators gives a nonzero polynomial of degree ≤2Δ−1. For M distinct future multisets at most (2Δ−1) binom(M,2) biases are forbidden. Starting with degree sums, successive trials of safe consecutive integers therefore suffice for Δ≥1, using exact comparisons. Outward boxes certify successful choices by separation. Overlap alone leaves that trial unresolved.

Run python3 -B schedule.py (schedule.log). For all 1205 rooted trees through ten vertices the schedule 18 then eight 11s separates 10,97,388,760,1026,1153,1195,1204,1205 colors respectively. At 128 trits the final minimum lower bound on spacing is 1202239671940374993458104678023689941277033 / 3^128, between paths of orders nine and ten rooted at an end. Each row records tick, bias, color count, lower gap in grid units and witness pair. The bound uses one representative per color since identical colors have identical exact states. A single final measurement within strictly half this gap of the true value can be decoded by nearest candidate using exact values. This provides a deterministic bias search for the neighborhood refinement related to universal covers in [Krebs and Verbitsky](https://arxiv.org/abs/1407.3175). The reciprocal implementation and schedule are derived here.

### ONE-05 | A dangerous bias can be very large

The first seven trials 11 through 17 in schedule.log had overlapping boxes. **ONE-06.** Restricting both trees to the same root degree would miss most of these ambiguities. The first exact search (python3 alias.py, alias.log) fixed degree and found only b=16 in that range. Removing this restriction (python3 allalias.py, allalias.log) found exact equal neighbor sums at all seven and none at 18. Any positive tuple of degrees with sum ≤9 is realized by attaching that many neighbors with their remaining edges going to fresh leaves, using one plus the degree sum vertices. At b=11 one degree-six neighbor equals two leaves in response.

At fixed root degree k≥2 compare k copies of d≥2 to one a=k(d−1) and k−1 ones. Their sums of degrees differ by one. Clearing denominators in 1/(b−a)+(k−1)/(b−1)=k/(b−d) leaves the unique candidate b=d[1+(k−1)a]−ka, valid when above the safe threshold. This gives 16 at k=2,d=4. With k and d both going to infinity the bias divided by (kd)² tends to one. Thus merely increasing the safe bias linearly with network size cannot exclude all larger resonances. These collisions concern the second observation only.

### ONE-07 | No polynomial safety threshold for a two-tick sensor

Two different trees with the same number of vertices and same root degree can give identical final readings even when the bias exceeds every prescribed polynomial in their size. This concerns a real programmable bias. In contrast, a finite search near the operating range always supplies a separating schedule (ONE-04). The observation behind this result was an exact tie at bias 16 in a ten-vertex catalog (ONE-05).

Start all nodes at one. At each tick replace each value simultaneously by the reciprocal of the global bias minus the sum of its neighbors' values. Bias above maximum degree plus one suffices. In two ticks the root reads 1/(b₁−S), where S=Σ 1/(b₀−j) over neighbor degrees j. Thus collisions persist for every safe second bias. Realize each list as a depth-two tree by attaching j−1 leaves per neighbor.

For integers r≥2 and m≥2 put x=b₀−1. Use signed lists D(k,h) with multiplicity (−1)^(k−i) binom(k,i) at degree 1+ih for i=0,…,k. Split D(r+1,m)−D(r,1) into positive and negative parts after combining equal degrees. These are distinct lists with equal lengths and degree sums because differences of order ≥2 kill affine functions. Their common vertex count n is at most 1+3·2^r[1+(r+1)m] by total absolute multiplicity.

Each list D(k,h) contributes k! h^k / ∏_{i=0}^k(x−ih) by matching residues at every simple pole and decay at infinity. Thus the ratio of the two positive difference expressions is

    R(x) = T/(x−(r+1)m) ∏_{i=1}^r (x−i)/(x−im),     T=(r+1)m^(r+1).

Above (r+1)m this decreases strictly from infinity to zero. The unique crossing R=1 gives the desired equality. At x=T the ratio exceeds one. At x=2T it is bounded above by (1−(r+1)m/(2T))^(−r−2)/2, tending to 1/2 for m=2^r as r grows (as an upper bound). The same estimate replacing 2 by 1+δ for any fixed δ>0 shows x/T→1. Since log n ≤ 2r log 2 + O(log r), log b₀ ≥ (1/(4 log 2)−o(1))(log n)². In particular b₀ is safe eventually. No claim of integer equality at this crossing is needed.

Run python3 -B resonance.py. The signed endpoint sums were independently evaluated directly as exact fractions and samcalc balls. resonance.log columns are r,m,n,b₀,trits,lower and upper integer endpoints (divide by three to the trit count), exact sign. All five brackets have opposite signs. At r=2,m=3 the 27-vertex trees tie between biases 82 and 163. At r=12,m=4096, n=109070337, the tie lies between 1+13·4096^13 and 1+26·4096^13. The experiment uses compressed multiplicities throughout. Doubling precision reconstructs each term from its integers until the interval excludes zero. There is no time discretization error in this discrete protocol. These endpoint calculations use exact input biases.

### ONE-08 | Read all neighbor degrees directly

There is a constructive alternative to searching for separating biases. Let the degree bound D≥2 be known. Take q the product of primes strictly less than D (empty product one), c=D+2, b₀=c+1/q and b₁=c. Write L_j=1+(c−j)q for j=1,…,D and P=∏ L_j. Each L_j>D because a prime divisor of q+1 is at least D. Each pair is coprime since a common prime would divide the difference of the indices and hence q, impossible. For m_j neighbors of degree j the second readout y yields

    N=(c−1/y)P/q = Σ m_j P/L_j.

Reduce modulo L_j and divide by the invertible P/L_j in that residue system. The representative from 0 to L_j−1 equals m_j since m_j≤D. This recovers the entire two-hop tree without a candidate catalog. In general simple graphs it recovers the neighbor degree histogram. Two distinct outputs are separated by at least q/(c²P) since y≥1/c. To implement direct rounding even with readout perturbation |e|≤q/(8c²P), observe that y+e≥1/(2c), so the error in N is ≤1/4. Bias and updates are assumed exact, with only final readout uncertainty.

Example D=3 gives q=2, L=(9,7,5), P=315. For one of each degree, N=35+45+63=143 and y=315/1289. Run python3 -B readout.py. For D=3,5,10,20,40,80 and histograms all ones or D leaves, readout.log records D,q,bit length of P, trit scale, lower and upper integer endpoints for y (divide by 3^scale), and decoded counts. Exact fractions check noiseless containment. The outward box then includes the entire stated error budget and must map to one rounded integer. The D=80 case required 8192 trits on the doubling schedule, illustrating the cost of this explicit guarantee. The calculator supports the arithmetic. The degree decoder is a new composition in this run.

### ONE-09 | Constant bias census

A fixed bias 17+1/30030 at all fifteen ticks distinguishes every rooted unweighted tree through sixteen vertices by the final reading alone. Run python3 -Bu deep.py 16 160 (deep16.log). Enumerate trees as in ONE-01. Moving the root to a child replaces its parent by the remaining tree as a branch, sorted in the same size/index order. At each tick group by sorted neighbor colors, use one interval evaluation per distinct color and compare adjacent boxes sorted by lower endpoint. Rows give tick, colors, least gap in units 3^−160, witness trees and number of unresolved adjacent pairs. All fifteen counts of unresolved pairs are zero. The last row separates 376464 trees with spacing at least 3883688391262375430293575649558616758578 / 3^160, attained as a box gap for the two endpoint paths. This improves the catalog scope of ONE-04. **ONE-12.** Whether the ONE-08 first bias repeated indefinitely is universally sufficient for fixed degree remains open.

## VI. Related constructions and remaining questions

### ONE-49 | Other readouts and their limits

Further observations from the exchanges with the other searches follow. These are separate from the terminal protocol.

* **Endpoint path recovery (ONE-49a).** The suggestion to FOUR concerns an endpoint diagonal Green function for a tridiagonal path with known off-diagonal −1 and diagonals 2−m_j y. Starting at the measured end, 1/G_j=2−m_j y−G_{j+1} with G_{last+1}=0. Positive masses give G_{j+1}=O(1/y) at infinity. The slope of 1/G_j determines m_j, then subtraction gives the next diagonal response. This uses the full rational function.
* **Rational detuning for the unloaded problem (ONE-49b).** The observation in outbox line 17 about avoiding accidental rational roots has a uniform bound. Under ONE-29 with u=0, the degree in τ of the normalized cross-difference can grow with order but its coefficient norm is at most H. Any rational 0<τ<1 with reduced numerator >H separates every distinct unloaded rational response at a regular x=τ+1/τ. Strip powers of τ. A rational root would have numerator dividing the nonzero integer constant term. The same applies to z=τ² since each normalized determinant at zero load is even in τ. This permits dense detuning choices in any open safe interval. Exact rational response equalities such as ONE-18 persist.
* **Cubic load for one junction (ONE-49c).** At rational x and one junction the dependence on load is fractional linear. Equality at the exact algebraic load 2D+∛2 forces identity because the cross-difference has degree ≤2. ONE-27 then recovers the tree. This exact-field observation preceded the real-data construction ONE-25.
* **Padded skeletons (ONE-49d).** For any pair of trees with identical ordinary rooted adjacency response, choose h≥3 at least their maximum degree and replace every edge by d≥2 edges. Add enough arms of length d−1 at each original vertex to give degree h. Under uniform junction loading the Schur complement is (x+u−h r_{d−1})I−A_original/P_{d−1}. Hence the new rooted responses coincide as rational functions, including with a load prescribed solely by junction degree. This larger construction preceded the smaller obstruction ONE-30.

### ONE-50 | A complementary chain design using repeated control classes

**ONE-51.** A periodic three-class assignment was considered in the notes. Its direct prefix test fails: looking out from a central junction in the repeating word 012, the two length-three outward prefixes have identical letter counts. This obstructs that coefficient test. Identifiability for that periodic rule is left open.

There is a finite-alphabet alternative. Assume the nonempty junction chain has a fixed assignment of classes such that any two equal-length adjacent blocks, or blocks separated by one junction, have different count vectors. Such assignments of arbitrary finite length exist using eight classes. Take a four-letter word containing no adjacent blocks of equal letter counts (the [Keränen construction](https://content.wolfram.com/sites/19/2010/02/Keranen.pdf)), double each letter, and distinguish the two positions in each doubled pair by a parity label. For adjacent blocks of odd length the parity counts differ. For even length restrict to one parity and use the original word. For a one-junction gap restrict to the parity opposite the gap. The resulting nonempty blocks are adjacent in that parity subsequence and of equal length, as required.

Under the degree and detuning conditions of ONE-33, measure at a full Cartesian grid of 2J+1 safe stiffnesses per class, J an upper bound on junction count. This determines S=x−1/R as a rational function by cross multiplication in each variable. The following argument requires any competing assignments to satisfy the block condition too. Suppress paths as in ONE-27, expand in inverse stiffnesses, and remove the sensor. A junction port has a negative linear load term, identifying that junction's class. Its constant gives the sum of the ordinary and connector subtractions. A port on an ordinary arm has a single degree-one inverse-load term w_p/u_i, identifying the junction distance and class. Subtract the constant to obtain the one-sided response, divide by w_p and invert to expose the adjacent junction pivot, as in ONE-28. A connector port has two degree-one terms with different class labels, identifying the two distances. These reductions leave at most two outward directions of a chain to recover. Known offsets at the port are restored when decoding ordinary arms.

At each stage subtract the response computed on the already exposed pieces, keeping the true diagonal entries of those pieces. For the first new junction at depth j on either direction, the shortest walk out and back contributes a monomial of degree 2j−1. Its exponent vector is twice the counts of the preceding j−1 junctions plus one unit in the new class. Its positive coefficient is the product of the squared couplings along that branch including the initial coupling from the sensor or pivot. This is the inverse-diagonal expansion of (diag(u)+K)⁻¹, where each visited vertex contributes its inverse stiffness. Distinct directions have different preceding counts for j>1 by the block property, and the odd coordinate identifies the new class. For j=1 the two classes differ by the same block property. Thus each new coupling, or termination, is determined. At degree 2j only one diagonal stay can be added to a shortest walk reaching depth j. Subtract stays at earlier known vertices. The stay at depth j contributes minus its diagonal times the known shortest coefficient, with exponent twice the counts through j. These exponent vectors differ across the two directions. This recovers the new diagonals and completes induction. The ordinary-arm decoder then applies. Chain-end tagging in ONE-31 uses fewer settings and a simpler inversion. This alternative allows repeated group assignments without unique terminal labels.

## Evidence and replay notes

The peer directory contains the full scripts and logs. Reading pointers are in READING_NOTES.md and all 44 technical handoffs are in outbox.jsonl. RESULTS_INDEX.md identifies the corresponding sections and records, including negative observations. The short .md section files alongside the report are working source extracts. Use this assembled report for the final conditions, especially ONE-46.

For an exact replay preserve the retained logs and reproduce their relative layout in a scratch copy. Unless otherwise specified the command is `python3 -B NAME.py > NAME.log 2>&1`. For the larger graph cases run the following groups in order within each row.

| Workload | Inputs and execution order |
|---|---|
| One and two junctions | double.py → matrixcheck.py, double_safe.py → matrix_safe.py |
| Calibrated chain and hidden-branch recovery | tag.py, hidden.py, delay.py, followed by original_pivots.py after double.log is present. Corrected versions use tag_safe.py, hidden_safe.py, delay_safe.py. |
| Negative pilot and recovery | sparse.py stops at the retained assertion. Keep sparse.log. Run sparse_diag.py (also stops), sparse_diag2.py and safety.py. Run continuation.py then loewner.py. |
| Corrected reduced pair experiment | sparse_safe.py uses hidden_safe.py, tag_safe.py and double_safe.py. Its heldout row contains validation values only. |
| Native polynomial inputs | spectral.py writes ONE_TREE_A.json and ONE_TREE_B.json. triple.py writes ONE_TRIPLE_L.json and ONE_TRIPLE_R.json. The exact submitted versions add .submitted before .json. Each .return contains the full native record followed by the CLI location line. |

EVIDENCE.sha256 inventories the fixed scientific evidence, excluding the editable report and index. The command `python3 -B reconcile.py` checks the inventory against report IDs, index paths, local imports, native keys and handoff line references without performing a scientific calculation. Its output is reconcile.log. The initial inventory check found its own newly created script missing from the index header. The completed inventory includes that reference, resolves the volume 01 path relative to ../../reading and recognizes the two NAME placeholders in the command template.
