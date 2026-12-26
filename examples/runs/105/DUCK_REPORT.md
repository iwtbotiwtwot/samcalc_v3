# Duck report 20261226T034032Z

---

## Peer ONE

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

---

## Peer TWO

# TWO | Programming common factors in surviving walks

On a nine-site ring, a walk can lose almost half its paths at each step while the greatest common divisor of the surviving endpoint counts gains four factors of three per step starting at step five. Changing the survival probabilities by less than one part per million can change that schedule to three factors every four steps. The construction controls the entire sequence. It works on rings of 9, 27, 81, … sites.

The first clue came from a single leak on nine sites. In exact samcalc counts, changing how many labels escaped moved the spacing of common factors from three steps to four, or stopped them entirely. The key was to track the integer factors shared by all endpoints before converting counts to probabilities. A site-dependent filter can control those factors even when the distributions of observed paths remain close.

| Question | Result and location |
|---|---|
| Can a fixed filter prescribe a schedule? | T105-O and R1–R6 give the construction, inverse, sharp precision and frequency. T105-S through T105-T3 give minimum label counts for nine sites. |
| What changes with a moving or distributed leak? | T105-A through I give exact thresholds. T105-X and Y locate a single starting site maximizing the delay at all thresholds, including asymmetric filters. |
| Can the filter change the schedule on demand? | T105-Z characterizes the attainable bounded schedules. T105-AA2 supplies 24 masks grouped into 12 command pairs. |
| How many choices are needed? | Under the common reset rule of T105-AA, 1927 labels are necessary and sufficient for gains 1–3 on nine sites. T105-AB gives the optimum for every gain limit. T105-AC and AD treat larger rings. |
| Why three? | T105-U through W give a sharp ceiling for the corresponding fixed filters at larger odd primes. |

**Notation.** A count vector has one integer per endpoint. Its common valuation V(n) is the exponent of three in the gcd after n steps, including zero entries in the vector. A gain is a positive increase of V. For k≥0, L(k) is the last n with V(n)≤k, or infinity. This describes the same schedule because integral transitions preserve divisibility. A label is one distinguishable copy of a jump. Each site's filter either keeps or discards each arriving copy. The observed path records sites and escape, with labels hidden. All calculations below concern probability and combinatorics outside SAM.

Write e_i for the point at site i. Identify it with x^i modulo x^m−1. Thus translating the position by one multiplies its polynomial by x. A unit at three means a rational number with numerator and denominator prime to three. Dividing all counts by such a common factor leaves V unchanged. A coefficient at drop j is the coefficient of t^(N−j) in a monic degree-N characteristic polynomial, equivalently the coefficient of z^j in det(I−zT).

### T105-O | Prescribing a clock

Put m=3^a≥9 and r=(m−1)/2. Start at site zero, jumping by −1,0,1 with d equally likely labels per jump, 3∤d. At each arrival at site i keep w_i of the d labels for each direction, with w_i=w_(−i)≡1 mod 3 and d≡1 mod 3. Kill the other histories. For any positive B and 1≤J≤r, both integers, one can choose these counts so that the common ternary valuation of the endpoint counts is exactly

    V(n) = B max(0,ceil((n−r)/J))   for every n≥0.

At the same time every w_i/d can approximate any specified reflection-symmetric survival profile in [0,1] as closely as desired. The denominator d is allowed to grow. The residual power of three in the common probability denominator is max(0,n−V(n)). For V(n)>n the remaining factors occur in the numerators.

On nine sites choose d=258280326000001 and w at distances 0 to 4 equal to 129140267190694, 129140281962757, 129140194366969, 129140166759985, 129140163000001. Each survival chance is within 1/2000000 of one half. The sequence from step one is 0,0,0,0,4,8,12,16,… . Taking J=4,B=3 instead keeps the same tolerance yet yields 0,0,0,0,3,3,3,3,6,… .

#### Coefficient control

Let A be the free count transition for one copy per jump and T=diag(w)A. Restrict to reflection-even vectors. Modulo three this space has the orbit basis e₀,Ae₀,…,A^r e₀ since in Y=x−1 the successive lowest degrees are 0,2,…,2r (A=Y²/x mod 3 and Y^m=0). Thus the first r+1 orbit vectors for T also give an integral basis at three. Write det(I−zT)=1+Σ c_j z^j. The last coefficient c_(r+1) vanishes exactly, since the free even eigenvector with values 2,−1,−1 repeated is killed by A. All coefficients of positive degree vanish mod 3.

In fact c₁,…,c_r can be prescribed independently to any finite ternary precision subject only to those first digits. Change w by 3^k u for symmetric u, k≥1. Modulo 3^(k+1) the changes in c_j divided by 3^k are

    −tr_even(diag(u)A^j) = −Σ_i u_i ((A^j)₀₀+(A^j)₀,₂ᵢ)/2  mod 3.

Expand the determinant to first order, using the free inverse series and the reflection projector. The r rows are independent. Indeed the vectors A^j e₀ for j=1,…,r are independent by their lowest degrees. The map f↦(f(0)+f(2i))_i is invertible since doubling permutes sites and the value at zero recovers f(0) by division by two. The pairing on even vectors is nondegenerate since paired sites have multiplicity two. Thus a single fixed right inverse over the field of three elements sets one new digit at every round.

Set K=B ceil(r/J)+1. Prescribe c_J=−3^B and all other c_j zero modulo 3^K. Reduce t^n by the characteristic polynomial of T. A drop J costs exactly B powers, every other nonzero drop j costs strictly more than B ceil(j/J). For n>r the total drop must reach n−r, hence cost at least B ceil((n−r)/J). Repeated J drops attain this uniquely. The nonzero leading residue survives in the orbit basis. To fit probabilities take any sufficiently large d≡1 mod 3^K and choose representatives of the w_i modulo 3^K in [1,d] nearest to the desired targets times d. The maximum probability error is at most 3^K/d.

T105-P | Coupling gives an observation limit. For a target profile with some killing, its mean lifetime Eτ is finite since every site can reach positive killing in a bounded number of steps with uniformly positive chance. Use identical jumps and a shared independent uniform survival draw each step for the target and designed walk. The probability of any difference up to target death is at most Eτ times the maximum per-site probability error by summing over steps reached. Thus even the total variation distance of entire stopped site histories can be made arbitrarily small. With no target killing the same bound uses a fixed observation horizon in place of Eτ. Labels are unobserved. This separates counting from physical escape while retaining the same transition geometry.

T105-Q | Run python3 -B design.py > design.log 2>design.err. Six constructions use the exact tridiagonal characteristic recurrence in larger.py, modular Gaussian elimination, direct counts through 3m and unchanged samcalc integer-grid circulant products for the first ten steps each. The local engine file is checked against reading 01 and SHA-256 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a on import. All trials are reproducible from fixed inputs or recorded seeds. The core uses integer and rational arithmetic, with samcalc balls at zero fractional trits for integer products.

## How the design arose


A single escape site can stop all common factors of three, slow their arrival, or leave their entire schedule unchanged. The deciding quantity is the power of three in the number of escape choices.

### T105-A | Three clocks (probability and combinatorics outside SAM)

On m=3^a ≥9 cyclic sites start at zero. Take jumps −1,0,1 with d labelled copies each, 3∤d. On arrival at zero discard h of the d labels per jump (0≤h≤d). Let V(n) be the largest exponent of three dividing every surviving endpoint count, r=(m−1)/2, q=m/3. For n≥1 the answer is

* 3∤h gives V=0.
* 3∣h and 9∤h gives V=floor((n−1)/r).
* 9∣h gives V=max(0,ceil((n−r)/q)).

On nine sites d=10 and h=1,3,0 give V(100)=0,24,32. The first calculation used samcalc circulant products on exact integers (probe.log, c=d−h). The free clock is Run 104 TWO T2-C. The escape classification and its renewal argument are the additions here.

### Derivation

Divide out d per step in rationals with denominator prime to three. Write A for the free count matrix and g=h/d. Modulo three, A is multiplication by (x−1)^2/x in the cyclic polynomial ring with (x−1)^m=0. Thus A^r is all ones modulo three and later powers vanish there. For unit g, put F=Σ(A^n)₀₀ z^n modulo three, of degree r. The return series after escape is F/(1+g(F−1)) by expanding each arrival multiplier as 1−g and marking selected positive return times. For g=1 this simplifies to 1, so instead use the pre-filter series (F−1)/(1+g(F−1)) of positive returns before the last filter. This latter fraction for every unit g is reduced with nonconstant denominator. Eventual vanishing is impossible. A zero count vector modulo three at any step would force eventual vanishing.

For nonunit g expand the full endpoint vector with j marked arrivals. Each mark contributes −g and splits the history into free segments, the last possibly empty. A segment of valuation cost b (free vector common valuation) has length ≤r+qb by T2-C. Return entries have at least this valuation. With total cost ≤k, lengths therefore sum to at most (j+1)r+q(k−j v₃(g)). For valuation one the unique maximum is (k+1)r, attained by k marks and all segments of length r. After division by 3^k this term is a unit at each endpoint modulo three. For valuation ≥2 the unique maximum is r+qk since r<2q, attained without marks and sharp by T2-C. Zero escape is free. These last times of cost ≤k determine all steps since integer transitions preserve divisibility.

### T105-B | Movement and multiplicity

Any single starting site y works. In the unit case replace F−1 in the numerator of the pre-filter fraction by Σ_{n≥1}(A^n)₀ᵧ z^n. It has degree r and zero constant, so the denominator of degree r with constant one cannot divide it. In the nonunit cases the free column is simply translated.

More generally at time t let site i discard h(t,i) labels with all h divisible by three. When every h is divisible by nine the free clock holds unchanged. When the sum over sites has valuation one at each positive multiple of r the middle clock holds. Indeed expand marks with diagonal weights −h(t,i)/d. At maximal length the free blocks modulo three are all-ones matrices, so after stripping 3^k the endpoint residue is exactly the product over t=r,2r,…,kr of −Σᵢh(t,i)/(3d) modulo three. This is also necessary for that maximal length. Thus a single trap of valuation one can move arbitrarily. Site schedules are fixed externally, independent of the path. If the total cancels at a multiple of r the middle formula fails at the corresponding maximal length.

### T105-C | A physical clock independent of the arithmetic classes

Choose each labelled jump uniformly. For a fixed trap with g=h/d>0, from zero the mean lifetime in steps is m/g. To see this, the mean first hit from y=1,…,m−1 is 3y(m−y)/2 by second differences with zero endpoints (finite by a uniform positive chance to hit in m steps). Averaging after one jump from zero gives mean first positive return m. Each failed kill renews at zero. From y≠0 add (1−g)m/g to the first hit mean. For fixed G>0 take h=1,3,9 and d=3 floor(hm/(3G))+1 for sufficiently large m. All three means from zero divided by m² tend to 1/G. Yet the first common factor appears at r+1 or never, and at floor(tm²) steps for fixed t>0 the valuation divided by m tends respectively to 0,2t,3t. This separates the time scales even at matched leading mean.

### T105-D | Checks and reproduction

Run python3 -B probe.py > probe.log and python3 -B verify.py > verify.log with the local byte copy samcalc_v3_0.py from reading 01. Both check loaded path and digest. The direct independent integer recurrence uses every h for d=10,28, every starting distance and n=1 through 4m, also checking native walk_scale for the free case d=10 at zero. No random seeds or rounding. The repository capabilities launcher lacked capability_menu.py, so reading 00b and the installed MATHEMATICAL.md supplied the menu and contract.

T105-R: submit.py generated ring.json with precision_bits instead of name. TWO_RING9 returned REFUSED. retry.py generated ringB.json with name, submitted by ./native submit ringB.json. The saved ./native show TWO_RING9B characteristic coefficients for (I−gE₀₀)A at m=9 give x⁹+g(x⁸+x⁶+x⁵) modulo three. Thus unit g breaks nilpotence independently of the time sweep. Keys are immutable. No control_outcome was returned for either task. All other local checks have no engine control_outcome. Commands below use python3 -B in the peer folder unless indicated otherwise. The local engine was copied from ../../reading/01_samcalc_v3_0.py without changes. Run 104 references use session duck_run_20261226T015207Z, reading 06. The present run is duck_run_20261226T034032Z, peer TWO.

### T105-E | Two traps measure the ternary part of their separation

Two individually clock-changing traps can restore the free clock together. Start at zero. At distinct sites 0,b discard h₀,h_b labels respectively on each arrival, both divisible by three exactly once and their sum divisible by nine. Other sites keep every label. Keep the same m,d,r,q as above. Set s=gcd(b,m). The last n for which V(n)≤k is exactly

    L(k) = r + max(kq, floor(k(r−s/2)))    (k=0,1,…).

Thus the gap sequence recovers s from its first two gaps. When s=q the free clock wins. Otherwise gaps alternate r−(s+1)/2 and r−(s−1)/2. On 27 sites with d=10 and losses 3,6 at separations 1,3,9 the first four last times are respectively (13,25,38,50), (13,24,36,47), (13,22,31,40). Run python3 -B pair.py > pair.log for the exact circulant sweep. Each pair in the output gives the last time before a jump and the new valuation.

#### Weighted reduction

Work over rationals with denominators prime to three. Set Y=x−1 and assign a term cY^i weight 2q v₃(c)+i. Reducing by (1+Y)^m=1 never decreases weight. Indeed v₃(binomial(m,i))=a−v₃(i) for 0<i<m by extracting m/i and using (1+Y)^(m−1)≡Σ_{i<m}(−Y)^i modulo three. Only i=q gives equality in i+2q(a−v₃(i))≥m. The free step A=(Y²+3Y+3)/x has unique lowest term Y², since x⁻¹=x^(m−1). Thus at n=r+qk the leading term Y^(m−1+2qk) reduces uniquely by k equal-weight substitutions to a coefficient of valuation k at Y^(m−1). All other terms have higher weight. Later times have valuation >k. The triangular change to site coefficients is integral and invertible. This also derives the free clock independently.

#### Reflection channels

Reflect i↦b−i and write u±=e₀±e_b. Free propagation preserves parity. Expanding marked arrivals as before, each mark receives the pair values projected onto ± by (e₀ᵀ±e_bᵀ)/2 and emits one u±. Its coefficient for unchanged sign is −(h₀+h_b)/(2d), costing at least two powers of three. A flip costs exactly one, with coefficient −(h₀−h_b)/(2d). Start with e₀=(u+ + u−)/2.

A free internal block of n steps between projections is scalar (A^n)₀₀±(A^n)₀ᵦ. The minus scalar is the constant site coefficient of A^n(1−x^b)(1−x^(−b))/2. Each difference has weight ≥s since its reduction modulo three starts at degree s. Thus with valuation cost c the internal length is at most r+qc for plus and r−s+qc for minus. At c=0 both maxima are sharp: the plus scalar is 2 modulo three, and the minus product at n=r−s starts at Y^(m−1) with unit coefficient modulo three, whose constant site coefficient is a unit. The final vector uses just one difference for minus, giving maxima r+qc and r−(s+1)/2+qc. At c=0 the latter starts at degree m−2 modulo three and is nonzero. The first block also has internal bounds because the initial vector was split at the trap sites.

With f flips and j unchanged marks, there are f+j+1 blocks. Relative to all plus blocks, sign alternation costs at least ceil(fs/2) steps: delete duplicate signs, then count minus blocks, charging s internally and (s+1)/2 finally. Hence at total cost ≤k,

    n ≤ r+qk + f(r−q)−ceil(fs/2) + j(r−2q).

For s=q every nonempty marking falls strictly short of r+qk, leaving the free column. For s<q we have s≤q/3 and r−q>(s+1)/2 (here q≥9). The maximum requires f=k and j=0. In the final parity reached from plus by k flips only the all-flip sequence starting plus can attain it. Every block must attain its cost-zero maximum. The internal maxima are positive, so this is a legal unique marking schedule. Its stripped product is nonzero modulo three. The opposite parity cannot cancel it since two is invertible. This yields L(k), including k=0.

### T105-F | A moment law for every fixed array of weak arithmetic defects

Take any fixed losses 0≤h_i≤d, all divisible by three. Start at any site. In the field of three elements form C(x)=Σ h_i/(3d) x^i. Let l be its order at 1 (infinite for zero), c its first nonzero coefficient in Y=x−1. Put W=max(2q,m−1−l).

* Unless l=q−1 and c=1, the exact last time V≤k is r+floor(kW/2).
* In that exceptional case L(0)=r and L(k)≤r+kq−1 for every k≥1.

Only the first nonzero binomial moment matters away from resonance. This includes T105-E because 1−x^b has order gcd(b,m). The classification uses residues of label losses modulo nine, even when d is large.

#### Why only one moment survives

Increase the weight of three in Weighted reduction to W. Free propagation raises weight by at least two. Its equal-weight moves advance degree by two, wrapping at m by subtracting 2q at the price of a factor of three with unit multiplier −1 only when W=2q. Here binomial(m,q)/3≡1 mod 3 by the same binomial identity.

Write D for sitewise multiplication by h_i/(3d), so the filtered step is (I−3D)A. In the Y basis the coefficient at site i of Y^(m−1−u) modulo three is (−1)^u binomial(i+u,u), by the negative binomial series for (1+z)^(m−1−u) through degree m−1. Thus the coefficient of Y^v in its image under D pairs C with (−1)^u binomial(i+u,u)binomial(i,v). For u+v≤l<m this is a linear combination of binomial(i,j), j≤u+v, with top coefficient (−1)^u binomial(u+v,u). Indeed expand the first factor by Vandermonde and count two subsets by union size. Consequently terms below v=l−u vanish modulo three, and at equality the coefficient is (−1)^u binomial(l,u)c. For C=0 all vanish modulo three.

Hence −3D never lowers weight (two threes already cost more than m−1). Its only equal-weight moves require W=m−1−l and an incoming degree m−1−u, 0≤u≤l. They subtract W from the degree and extract a three with unit-scale coefficient −c(−1)^u binomial(l,u). The initial point starts with constant 1 and higher weights. At time n all terms therefore weigh at least 2n, giving the upper bound.

At n=r+floor(kW/2) track degree 2n−kW (m−1 or m−2) after extracting k threes. Only equal-weight moves contribute modulo three. Each extraction offers a fresh independent choice: before the first, degree runs upward by twos from zero. After a defect it restarts at degree ≤l, after a wrap at q or q+1. These restart degrees lie below m−1−l whenever defects are active. Thus every allowed defect degree of the current parity is reached before wrapping. The terminal degree is the largest in its parity, so every sequence of k choices fits, with remaining steps uniquely filled by straight advances. The parity before extraction number j+1 is jW modulo two. A wrap and a defect cannot occur in the same step at equal weight.

For l<q−1, l>0, the binomial sum for either parity of u is ±2^(l−1), nonzero modulo three. For l=0 only even parity occurs and its sum is one. For l>q−1 only wrapping contributes. For l=q−1 only even parity occurs and the combined multiplier is −1−c·2^(l−1)=c−1 modulo three. This gives sharpness in all stated cases. In the resonant case the only possible degree at n=r+kq and cost k cancels.

### T105-G | The exceptional class remembers where the walk began

Run python3 -B moment.py > moment.log. For m=9,27,81 test every C=uY^l, u=1,2 and 0≤l<m with canonical losses 0,3,6 and d=10, up to 6m steps from zero. Only l=q−1,u=1 departed from the uncorrected schedule. Run python3 -B reson.py > reson.log for offsets r+kq−L(k) across six variants and three starts. At m=9 discard three at each of sites 0,1,2 of ten. From 0 the first four offsets are 0,1,1,1. From 1 they are 0,1,4,3. A single universal one-step correction fails. These scripts are independent integer checks using the digest guard from probe.py.

### T105-H | A resonant block and a delayed switch between two exact clocks

For m≥27 discard h labels on the centered q consecutive sites −(q−1)/2,…,(q−1)/2, none elsewhere, h/(3d)≡1 mod 3. Start at y. Then

    L(k)=r+kq−min(k,(gcd(y,m)+1)/2)  for y nonzero,
    L(k)=r+k(q−1)                   for y zero.

In particular a displacement of q hides its effect for (q+1)/2 successive factors. Reflection separates an even mode with constant spacing q−1 and an odd mode with spacing q and a delayed onset. The finite switch records the divisibility of the starting displacement.

#### Odd mode

Project by reflection around zero, an integral splitting at three. The odd initial vector (x^y−x^(−y))/2 has leading weight s=gcd(y,m) for nonzero y. Indeed s≤q and the first unit binomial coefficient occurs there. In T105-F the centered block has C=x^(−(q−1)/2)Y^(q−1) modulo three. Starting at degree s leaves every odd choice available. At each extraction the odd-parity sum gives multiplier −1+2^(q−2)≡1 modulo three. The last attainable degree is m−2, so the odd last time is (m−2−s)/2+kq.

#### Even mode

Write N=r+1 and P(t) for the monic characteristic polynomial on the even space. Modulo three the orbit of the even initial vector through step r is a basis: successive lowest degrees are 0,2,…,2r. Consequently the orbit is an integral basis over rationals with denominators prime to three. Time evolution can be computed by reducing t^n modulo P. We show that the coefficient at drop q−1 (degree N−q+1) has valuation one, with every larger drop divisible by nine. All positive drops are divisible by three by nilpotence.

For the free matrix the polynomial is
    (t−3) Θ_q(x) (1+x^q+x^(−q)),  t=1+x+x^(−1),
where Θ_q=Σ_{|i|≤(q−1)/2} x^i. Indeed Θ_m factors this way and the even eigenvalues take one per inverse pair of mth roots, plus the constant mode. The first two factors together reduce to t^((q+1)/2) modulo three. The last is monic of degree q and reduces to t^q. It has constant 3 and derivative zero at t=0 by taking x a primitive cube root. Thus modulo nine at drops ≥q−1 only drop q contributes, with coefficient 3 (the first factor group has degree <q−1).

To first order modulo nine the correction at drop j is
    3 Σ_{i in block} ((A^j)₀₀+(A^j)₀,₂ᵢ)/2.
This follows by expanding det(I−zA+3zDA) to first order using (I−zA)⁻¹, the free determinant being 1 modulo three, and taking the trace against the even projector. The diagonal sum vanishes modulo three inside the multiplier. For j>q the remaining sum vanishes since A^j mod 3 is divisible by Y^(2j), and summing against the doubled block multiplies by a polynomial of order q−1, reaching degree ≥m. At j=q the three jumps 0,±q of A^q meet only the central doubled site. At j=q−1 the doubled block captures precisely the even offsets of the ordinary Laurent power, summing to (3^(q−1)+(−1)^(q−1))/2. Hence the correction cancels drop q and leaves a unit times three at q−1.

Since N<2(q−1), assigning weight q−1 to three makes the sole equal-weight polynomial reduction the drop q−1. Reducing t^(r+k(q−1)) reaches degree r with exact cost k, and later times exceed cost k. Taking the later of the two parity times finishes the argument.

#### Context

The free weight reduction is related to Weisman's congruence for alternating binomial sums on residue classes, described in [Sun and Davis, p. 2](https://www.lehigh.edu/~dmd1/SunDavis.pdf#page=2). The Run 104 TWO T2-A and T2-C schedules concern translation menus. Here the losses are spatial and destroy translation invariance. The new calculation tracks the binomial moments of that spatial filter and the competing parity channels.

Run python3 -B symmetric.py > symmetric.log. Direct integer walks at m=27,81,243 through 12m using (d,h)=(10,3),(14,6) and the starting sites listed in the script matched 500,564,560 threshold crossings respectively.

### T105-I | Odd prime family

Let p be any odd prime, m=p^a with a≥2, q=m/p, Q=(m−q)/2, r=(m−1)/2. Use one left, one right and p−2 stay choices, each with d copies, p∤d. Discard h_i of the d copies of each choice on arrival at i, p∣h_i, 0≤h_i≤d. Measure common p-divisibility from any point start. T105-F holds with C=Σ(h_i/(pd))x^i mod p, W=max(2Q,m−1−l), and exception l=q−1, c=−2. The strict bound there is L(k)<r+kQ for k>0. The centered block T105-H holds with q **sites**, spacing Q in place of q, and h/(pd)≡−2, provided r+1<2(Q−1). In particular the offset for y≠0 is still min(k,(gcd(y,m)+1)/2).

For the general moment formula, the weight proof is unchanged after replacing three by p, the free numerator by Y²+px, and wrap loss by 2Q. Indeed i+2Q(a−v_p(i))≥m, with equality only for i=q, and binomial(m,q)/p≡1. For resonance the even sum is 2^(q−2)≡1/2 by Frobenius, giving −1−c/2 and opposite parity −1+c/2. The latter equals −2 at resonance, so odd propagation survives.

For the even calculation put t=p+x+x⁻¹−2. The free even polynomial factors as (t−p)Θ_q(x)Θ_p(x^q). The last factor reduces to t^Q modulo p. Its constant and linear coefficients are p and zero modulo p²: at t=p its value is p and its derivative is q²Σ_{j=1}^{(p−1)/2} j² by expansion around x=1. Translation to zero preserves these congruences since the quadratic coefficient vanishes mod p and Q>2. The remaining monic group of degree (q+1)/2<Q−1 reduces to a pure power. Thus only drop Q contributes modulo p² among drops ≥Q−1 before filtering.

The same first-order trace computation now multiplies the doubled-block sum by pc/2. Above Q the sum vanishes by degree. At Q the free Laurent power modulo p is Σ_{|j|≤(p−1)/2} x^(jq), giving doubled-block sum one. At Q−1 denote the Laurent coefficients by b_i. They satisfy b_(i−1)−2b_i+b_(i+1)=1 at those multiples of q and zero elsewhere, by multiplication by the free step mod p. Starting with zero on the far left gives b_0=Σ_{j=1}^{(p−1)/2} jq=0 mod p and by symmetry b_i=|i|/2 for |i|<q modulo p. Thus the doubled-block sum is (q²−1)/4≡−1/4. The first correction cancels drop Q and the second leaves p/4 modulo p² at drop Q−1. The same cyclic basis and weight argument apply because r+1<2(Q−1).

T105-J | First harness correction. The initial monomial sweep applied the generic prediction to p=3,l=q−1,c=1 and stopped at m=243,y=121,k=1 with 201 versus 202. This is the translated resonant block, since Y^(q−1)=1+x+…+x^(q−1) modulo three. Its displacement is q. The corrected prediction in primes2.py subtracts min(k,(q+1)/2) there. Run python3 -B primes2.py > primes2.log 2>primes2.err. The independent recurrence retains residues modulo p^(K+1), divides by p on every crossing, and removes one digit of precision each time. This suffices through threshold K inclusive.

The corrected check matched 2,472 crossings on m=25,49,121,169,125,343,243,625,729, including 126 thresholds per block start on 729 sites.

### T105-K | Infinite schedules by finite arithmetic

A general certificate applies to integer transitions. Given a monic annihilator with coefficients c_j at drops j≥1, let α=a/b=min v₃(c_j)/j over nonzero coefficients in lowest terms. Use the first N vectors for a degree N relation. Choose C=min(V(n)−floor(nα)) over these vectors and w(n)=floor(nα)+C. Divide vector n by 3^w(n). In the scaled recurrence the multiplier from lag j is −c_j/3^(w(n)−w(n−j)), integral since the exponent is at most ceil(jα). Thus a window of N scaled vectors modulo 3^R and the phase n mod b evolve deterministically. A repeated state certifies all future valuations if no vector vanishes at this precision along the prefix and cycle. For a repeated state T steps later, V gains Tα. Precision exhaustion requires more digits or a sharper annihilator.

T105-L | Nine sites, complete resonant census. Set d=10, h_i in {0,3,6}, y=0. Of 729 resonant profiles (three independent binomial constraints on nine trits), all 702 lacking reflection about zero have eventual increment 1 every 3 steps. Of 27 symmetric ones, 25 have slope 1/2, one has 2/3 and one has 3/4. The last is h/3=001200210 in cyclic order. It has V(n+36)=V(n)+27 from n=1. The other outlier 012211221 has V(n+9)=V(n)+6 from n=2.

Run python3 -B census.py > census.log for direct thresholds through k=60 (24 patterns grouped with symmetry), then python3 -B certify.py > certify.log 2>certify.err. Newton identities from power traces give the characteristic recurrence, restricted to even vectors when symmetric. certificates.jsonl records each h/3 under h, coefficients, scaling, precision, repeated state indices, prefix and repeating valuations with gain. At most four trits and 325 advances sufficed. Reduction to a shorter period tests every phase of the repeated part, then extends backwards while the relation holds.

### T105-M | Larger symmetric census

On the even space with point start at zero, the asymptotic slope equals the minimum coefficient ratio used above. Indeed the Krylov basis modulo three is triangular as in T105-H. In this basis V(n) measures the remainder of t^n modulo P. The recurrence gives a lower bound nα+O(1). For an upper bound use a root of valuation α in an algebraic closure of the 3-adics. Every nonzero root has valuation ≥α by comparing the leading term against the others. If all had strictly larger valuation, every elementary symmetric coefficient would exceed its defining lower bound at an attaining drop. Evaluating the remainder at such a root gives V(n)≤nα.

For m=27, d=10 and the same loss alphabet, the 19683 centered symmetric resonant profiles have slope frequencies

| slope | 1/8 | 1/7 | 2/13 | 1/6 | 2/11 | 1/5 | 2/9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| count |13122|4374|1458|648|54|23|4|

The largest is twice the free slope. Run python3 -B larger.py > larger.log. even27.jsonl contains profiles from center through distance r, descending coefficients and slope. The even transition is tridiagonal with doubled first outward edge and doubled last diagonal. Expanding successive principal determinants yields char in larger.py. Profiles use the symmetric basis x^(−j)Y^(2j), fixing the first nonzero coefficient at j=(q−1)/2 to 1, leaving q free trits. T105-N | In larger.py each row has an extra sign (−1)^j, harmless on free rows and positive at j=4, but negative at j=1. Thus even9.jsonl is the opposite leading coefficient, all 27 slopes 1/3. Run python3 -B largerB.py > largerB.log for corrected nine-site data evenB9.jsonl, matching T105-L.

## Exact inverse and frequency of designed clocks

### T105-R1 | A bijection at every precision

Use T105-O throughout. Divide w by w₀ modulo 3^K, an overall unit that leaves valuations unchanged and scales c_j by w₀^(−j). The normalized r weights at distances 1,…,r are in bijection with all r coefficients c₁,…,c_r modulo 3^K that vanish modulo three. Indeed the full derivative in Coefficient control has rank r and its kernel contains the constant direction: scaling all weights changes no zero coefficient mod 3. Fixing the center removes that one dimension. At each lift there is exactly one solution. This gives both existence and uniqueness digit by digit, including inversion at any lower precision.

T105-R6 | Consequently uniform independent normalized weights in 1+3Z modulo 3^K give independent uniform coefficients in 3Z modulo 3^K. For 0<s≤K/r the probability of asymptotic slope ≥s is

    3^(−Σ_{j=1}^r (ceil(js)−1)).

Use T105-M and count the necessary initial zero digits. The choice of positive representatives is irrelevant within the stated precision.

### T105-R2 | Necessary and sufficient staircase test

Write b_j=v₃(c_j), infinite at zero. The entire T105-O sequence occurs if and only if

1. b_j≥B ceil(j/J) at every j=1,…,r,
2. b_J=B,
3. b_j>B(j/J) at every multiple j of J greater than J.

For a proof, let F(z)=1/(1+Σ c_j z^j)=Σ f_i z^i. For each k≥0,

    L(k)=r+max{i : v₃(f_i)≤k}.

Indeed the matrix resolvent acting on the starting vector is F times an integral polynomial vector of degree at most r by the adjugate formula. In the orbit basis its top coordinate is exactly z^r F: the numerator is determined through degree r by the initial orbit vectors. The maximum is finite since the c_j vanish mod 3. This yields the identity in both directions.

The desired last times are r+J floor(k/B). They are equivalent to v₃(f_i)≥B ceil(i/J) with equality at every positive multiple of J. The lower bounds pass in either direction through inversion of constant-one series by subadditivity of the ceiling. Under those bounds, retain just the coefficients at i=lJ, divide by 3^(lB), and reduce modulo three. This operation respects multiplication because any pair of nonmultiples summing to a multiple incurs an extra B. The two resulting series are reciprocal over the field of three elements. The one from F must have no zero coefficients. A constant denominator fails immediately. For denominator degree D≥2 the order-D recurrence on D consecutive terms is invertible since its last coefficient is nonzero. The initial state padded with D−1 zeros followed by 1 therefore returns in finite time. A zero must occur. Exactly degree one works, giving the claimed conditions. This resolves cancellations that a slope test alone misses.

### T105-R3 | Optimal precision and exact probability

The smallest common trit precision that decides the staircase for every input is

    K* = B ceil(r/J) + 1_{J divides r}.

This suffices by R2. At one digit less, start with only c_J=−3^B nonzero. If r>J change c_r by 3^(K*−1), breaking the last constraint without changing lower digits. If r=J erase c_J instead. R1 realizes both profiles congruently to the lower precision. Under the uniform normalized model of R1 for K≥K*, the exact probability is

    2 · 3^(−floor(r/J) − Σ_{j=1}^r (B ceil(j/J)−1)).

Each lower bound forces initial zeros. At J the next digit has two choices, at every larger multiple only zero. Thus the design precision in T105-O saves one trit whenever J does not divide r.

T105-R4 | Run python3 -B density.py > density.log 2>density.err. The script enumerated all 6561 and 531441 normalized nine-site inputs at K=3 and 4 and found that many distinct coefficient tuples. For all (J,B) with K*≤K, independent direct trajectories through step 45, stopping on mismatch, selected exactly the predicted counts. T105-R5 | At four trits J=2,B=1 there were 13122 exact matches and 21870 other profiles agreeing through step seven before failing. For w=(1,79,79,76,67), V(10)=4 instead of 3. The initial recurrence experiment reciprocal.py supplied the state argument in R2, replacing an exhaustive denominator search. Its helper good was not needed in the census.

### T105-S | Shrinking a design to its least number of labels

Fix nine sites, centered symmetric w_i≡1 mod 3, 0<w_i≤d, d≡1 mod 3, J=1. Here we minimize d without a target survival constraint. The best d for any vector is its largest weight. For B=4 the minimum is 17107 with w=(9949,9493,12676,17098,17107). This has the same count clock as the near-half example at the start. Its spatial escape law differs.

T105-S0 | First implementation. compact.py treated the free weight as the first coordinate, but design.make leaves the last coordinate equal to one. This invalidated pruning and the empty searches for B=2,3,4. compactB.py multiplies all five coordinates and checks the four coefficient residues. Run python3 -B compact.py and python3 -B compactB.py with stdout and stderr retained in the matching .log and .err files. The second yields minima 22,160,1951,17107 for B=1 through 4.

#### Reduction to one scale and one coefficient

T105-R2 requires v(c₁)=B, v(c_j)≥jB+1 for j=2,3,4. Let M=3^(2B+1). Normalize the last coordinate to one modulo M (any one coordinate can fix the constant derivative kernel). Only c₁ remains to choose modulo M. Thus rows.py and rows89.py produce exactly 2·3^B normalized rows R by lifting c₁, with other coefficients set to zero modulo M. Each positive vector with entries below M is obtained by multiplying a row by e=1 mod 3 in [1,M) and taking least residues. For larger entries one adds multiples of M independently. Pruning a vector as soon as a weight reaches the current best cannot remove a strict improvement. The direct independent sweep uses the quartic

    F(a,b,c,d',e)=−c₄=(2b+a)cd'e + abd'e + abc(4e+d')

from the five principal minors. Check c₃ by continuant on survivors. The four internal weight names a,b,c,d' here are coordinates, distinct from the site exponent and label count.

#### T105-T | Carry splitting

Put N=M/3. Then c₄ must vanish modulo MN. Write w=eR−Mf with f_i=floor(eR_i/M), and D_i=∂_i F(R). The quadratic remainder is divisible by M². Since e is a unit, the condition is

    key(e)=e F(R)/M − Σ f_i D_i ≡ 0 mod N.

Split e into a low part 1 mod 3 and a high multiple of a power of three. Adding the two floor vectors misses only a binary carry at each of the first four positions. So for each high part look up the low keys that sum with its key to a subset sum of the four derivatives. Verify the actual quartic and remaining coefficients on matches. For entries below 2M allow an added M at each of the five sites and subtract the corresponding derivative sum from the lookup target. This covers all lifts including the last site. No assumption of uniform keys enters completeness. With base near √M this requires O(√M) table entries and probes per row plus collision processing.

#### Compact search results and reproduction

T105-S1 | Minima for B=1,…,9 respectively are 22, 160, 1951, 17107, 145180, 1013812, 17234665, 110811652, 1240138651. All lie below M except B=7,9 which lie between M and 2M. At B=7 the full first box checked 20,920,706,406 scale and row combinations. The split search in the same box had 70,121 quartic checks including repeated carry matches. Both found 4,375 successful quartic checks but no full solution there. T105-T1 | The second box supplied the missing minima. extend9 groups the first carry with the low key and merges the carry and additional lift at each of the first four positions into a signed digit −1,0,1. It reconstructs and bounds the five actual weights before testing. The cross-check on B=7 reproduced the optimum. T105-T2 | winners.py replays the nine winners by exact samcalc products for 100 steps each and prints the four coefficient valuations.

Reproduce in the peer folder with these commands, redirecting outputs to fresh names on replay. Scripts use standard integer arithmetic. The C++ loops enumerate scale and carry combinations, which have no dedicated operation in the supplied menu. The largest quartic bound in extend9 is 9(2·3^19)^4<2^128, evaluated unsigned. Its signed continuant stops at degree three. The direct sweep through B=7 has products of at most five weights below 3^15 each, with every intermediate bounded by 6^5·3^75 for a crude expansion. More sharply at degree five the two terms cancel and each has magnitude at most 4·3^75, below 2^127. At degrees ≤4 the crude 6^5·3^60 suffices. The executable sweep was initially compiled at /tmp/two105_sweep and moved to the peer root.

    python3 -B rows.py > rows.log
    python3 -B rows89.py > rows89.log
    for x in sweep split extend extend9; do g++ -O3 -std=c++17 "$x.cpp" -o "$x"; done
    for b in {1..7}; do ./sweep "$b" > "sweep$b.log"; done
    for b in {1..9}; do ./split "$b" > "split$b.log"; done
    ./extend 7 > extend7.log
    ./extend9 7 > extend9test.log
    ./extend9 9 > extend9.log
    python3 -B winners.py > winners.log

### T105-T3 | Native certificate of the fixed B=4 example

Run python3 -B native_price.py for the input. The recorded ./native submit price.json followed by ./native show TWO_PRICE4 returned COMPLETED. With zero parameter matrix the even characteristic polynomial has descending coefficients 1,−83430,1755467721,3004182828900,−237297856761363294,0. These agree exactly with compactB.log, giving nonconstant drop valuations 4,10,14,19 in the sense of R2. This is a direct certificate of the infinite clock for the 17107-label example. The exhaustive search supplies minimality.

### T105-U | Why three is special among odd primes

Let p≥5 be prime, m=p^a, a≥1, r=(m−1)/2, N=r+1. From the center use one left, one right and p−2 stay choices with positive symmetric retention counts w_i≡1 mod p per choice. The sharp largest long-run rate V_p(n)/n is (a+1)/N. It can be attained with the exact staircase V_p(n)=(a+1)floor(n/N). At p=3 there is no such upper bound as labels increase.

As before the orbit basis works modulo p since the free multiplier is Y²/x mod p. Coefficients at drops 1 through r remain freely liftable by the same derivative. But the determinant coefficient at drop N now has valuation a+1. To see this, put Z=x+x⁻¹−2 and Θ_m=Σ_{|j|≤r}x^j, a monic polynomial in Z. The free even characteristic polynomial is (t−p) Θ_m evaluated at Z=t−p, by inverse pairing of the roots of unity. Factor Θ_m=∏_{j=0}^{a−1} Θ_p(x^(p^j)). At Z=−p each Z_j=x^(p^j)+x^(−p^j)−2 vanishes mod p, being an integral polynomial in Z with zero constant. In its own variable Z_j the factor Θ_p has constant p and reduces modulo p to Z_j^((p−1)/2). Thus each factor equals p modulo p² since (p−1)/2≥2. Multiplying by the retention determinant only changes the unit. The minimum coefficient ratio bound in T105-M gives the ceiling. Set c₁ through c_r zero modulo p^(a+1). Every reduction costs at least a+1, and only the full drop N can reach degree N−1 after k reductions from (k+1)N−1. The resulting last times and monotonicity give the staircase.

T105-V | More generally, for positive integers B,J a staircase B max(0,ceil((n−r)/J)) is realizable precisely for J=N,B=a+1, or 1≤J<N with B ceil(N/J)+1_{J divides N}≤a+1. Indeed R2 applies over any prime with the last coefficient included at N. A degree-one compressed denominator requires an available drop J and enforces the indicated bound on the fixed determinant valuation. The remaining drops are free by lifting. Representatives can again approximate prescribed symmetric survival probabilities.

T105-W | Run python3 -B ceiling.py > ceiling.log 2>ceiling.err. Exact construction and direct checks through 4N for m=5,25,49,121,125,343 matched the ceiling schedule. Each case uses samcalc circulant products through N+1, followed by direct integer propagation. At five sites choose weights (1,21,21) and d=21. The common exponent of five rises by two every three steps.

## T105-X | One best starting site at every threshold

Return to the ternary resonance of T105-F. No spatial symmetry is needed. Write L_y(k) for the last time at cost ≤k from site y, Δ_y(k)=r+kq−L_y(k), and D(k)=max_y Δ_y(k). There is a **single** center b for which, simultaneously for every k,

    Δ_y(k)=min(D(k), (gcd(y−b,m)+1)/2)     for y≠b,
    Δ_b(k)=D(k).

Thus each threshold selects a congruence class of best sites. All these classes intersect, even though the delays can decrease. In particular at most one start can have asymptotic rate above 1/q. The center can be selected by a finite transfer calculation described below.

### T105-X1 | Contrasts

For two distinct starts y,z put s=gcd(y−z,m). The difference of the two count columns has initial weight s and odd leading degree s≤q. In the proof of T105-F every odd extraction choice is available and each combined factor is one modulo three. Thus its last time is exactly r+kq−(s+1)/2. If two columns have unequal last times the difference has the later one. If equal, the difference cannot persist longer. Comparing to a maximizing site yields the displayed formula at each fixed k. It remains to make the choice simultaneous.

### T105-X2 | Truncated transfer

Work in the basis 1,U,…,U^(m−1), where U=x^((m+1)/2)−x^(−(m+1)/2). It is invertible modulo three since U starts with Y in the truncated ring. Weigh three by 2q as before. The free step is U²+3. In tracking weight increases up to q **in excess** of the baseline two per step, replace the free step by U² and the relation by U^m=−3U^q. Indeed if S_j(U)=t^j−t^(−j) for t=x^((m+1)/2), odd j, then S_3j=S_j³+3S_j and S_q=U^q+3P(U) with P integral and no constant. In S_m=0 all omitted terms have weight ≥4q+1. The +3 in the step costs 2q−2>q. All reductions and filters preserve the lower weight bound. For the filter, the argument of T105-F works in U by the triangular basis change modulo three. Terms with an extra three in −3D cost excess ≥4q−(m−1)=q+1.

Let D be site multiplication by h_i/(3d), reduced modulo three in this basis. Use a formal variable Z marking excess, modulo Z^(q+1). Form a two by two polynomial matrix H, rows and columns indexed by parity. Begin with −I for a free wrap. For each u,v≥0 with 0≤e=u+v−(q−1)≤q add

    −D[v,m−1−u] Z^e  to H[v mod 2,u mod 2].

Here u records the incoming degree m−1−u after free propagation and v the degree after a marked loss. Smaller e has zero coefficient. By T105-F, H(0)=diag(0,1). Form a vector b_y by splitting the U coefficients of x^y by parity, retaining degree i as Z^i. The initial term and every matrix term preserve the rule that each output exponent has its channel parity.

At n=r+kq−d₀ with k≥1 and 1≤d₀≤(q+1)/2, the coefficient of degree m−1−2d₀+e in the count column divided by 3^k modulo three is the coefficient of Z^e in H^k b_y for 0≤e≤min(q,2d₀). Here the overall factor d^n has been divided out. The remaining column is integral at three since n exceeds the free upper bound for k−1.

To verify the formula, advancing a degree by two between successive extractions fixes every free length by the selected degrees and parities. A marked loss sends degree m−1−u to v and uses one factor of three. A wrap sends m or m+1 to q or q+1. All sequences through excess q fit. For consecutive losses, the next incoming degree exceeds the previous output by at least m−1−2(q−1)−q=1, hence at least two by parity. The first loss similarly has positive length since initial degree counts toward excess. A loss after a wrap has incoming degree ≥q, and equality to the restarted degree is allowed because the filter follows the free step. Wraps remain reachable after losses since v≤2q−1. At the end, the required degree m−1−2d₀+e is at least 2q−2+e, enough to follow either a loss (v≤q−1+e) or a wrap. Thus each product represents one legal sequence, including a wrap immediately followed by a mark. Higher-weight paths cannot affect these digits. This gives the formula.

### T105-X3 | Synchronization and finite selection

For s=gcd(y−z,m), if Δ_y(k)>(s+1)/2 then H^k b_y vanishes through degree s by taking d₀=(s+1)/2. That vanishing persists under further powers. But b_y−b_z has leading degree s in the odd channel, which H(0) preserves. Hence two distinct sites cannot both beat their pairwise delay, even at different thresholds. The maximizing classes from X1 are balls in the ternary congruence hierarchy. Two disjoint ones would have representatives whose pairwise delay is strictly smaller than both maxima, impossible. Intersecting classes are nested and the underlying set is finite, giving one common center.

For an explicit selection compute H^(q+1)b_y for every site. Choose a site with the largest order in Z, counting the zero vector as infinite. To justify this rule, the images of successive powers of H on the truncated module stabilize by q+1: its characteristic quadratic has distinct roots 0,1 at Z=0, lifted uniquely digit by digit in Z because the derivatives are units. The corresponding complementary projectors are (H−λ₂I)/(λ₁−λ₂) and its complement. The zero-root part dies after q+1 steps, and the unit part preserves order. If any site beats pairwise delay (s+1)/2 at any time, its unit part vanishes through degree s, so the chosen site also vanishes there. The preserved contrast forces these two sites to agree modulo a higher power of three than s. Thus the chosen site belongs to every maximizing class. For any site whose surviving order is finite e≤q, it is odd and Δ_y(k)=(e+1)/2 for k≥q+1: the transfer gives a unit at that delay, and at the next time all possible coefficients vanish by the weight bound and the transfer through e−1. For delay one the latter follows from resonance directly.

### T105-X4 | Observations and transfer checks

T105-X0 | The first tree.py invocation stopped at a missing gcd import (tree.err). treeB.py adds that import. Run python3 -B treeB.py > treeB.log 2>treeB.err. Every resonant nine-site profile from T105-L and 200 seed-105 profiles at m=27 shared a center across k=0,…,15. Among nine-site profiles 207 had a decrease in D(k), including the consecutive block with delays 0,1,4,3. The random profiles start with the q-block and add independent multiples of x^(i+q)−x^i modulo three to preserve resonance. Losses are lifted as 0,3,6 of 10.

T105-X5 | Run python3 -B transfer.py > transfer.log 2>transfer.err. sample.py contains the sampler from treeB.py. At the widest offset d₀=(q+1)/2 every retained coefficient matched direct counts across 39366,64800,24300 site and threshold pairs for m=9,27,81 respectively (all 729, then 200 and 10 profiles with a continuing seed-105 generator). At k=q+3 the maximum order, encoding infinity as q+2, was 5 for all nine-site cases. At m=27 the counts at 5,7,infinity were 137,37,26. At m=81 the counts at 5,7,11 were 5,4,1.

## T105-Y | Locating the center without evolving the walk

This is a shorter operational version of T105-X3. Use its resonance assumptions. At start y rotate the loss polynomial to C_y=x^(−y)C in the cyclic ring mod 3. Find the first odd e=1,3,…,q at which

    [Y^(q−1+e)] (C_y(x)−C_y(x⁻¹)) ≠ 0.

Call it e_y, infinite if none. Each coefficient is a binomial moment. Any maximizer of e_y is a simultaneous center. Next let β_y be the first j=1,…,(q−1)/2 with

    Σ_i (h_(i+y)/(3d)) (A^(q−j))₀,₂ᵢ ≠ 0  mod 3,

again using infinity when absent. Then for k≥1

    min(Δ_y(k),(q+1)/2) = min(kβ_y,(e_y+1)/2,(q+1)/2).

When e_y is finite the clipping on both sides can be removed. Thus for most arrays there is a two-parameter formula for every start and every threshold.

### Proof via the transfer

Rotate so that y=0. Reflection sends U to −U. Only the antisymmetric part of D contributes to H_odd,even. Its first nonzero moment at order l'=q−1+e gives leading transfer degree e by the triangular argument in T105-F: summing over even u gives a nonzero multiple of 2^(l'−1). Earlier contributions vanish. If no moment is present this entry vanishes through q. For the even-even entry the coefficient at 2j>0 is minus the trace on the even block of D times multiplication by U^(2q−2j) (project back to even). Indeed the diagonal sum runs exactly over even u,v with u+v=q−1+2j. This equals minus one half the trace-test sum above by reflection, since Σ_i h_i/(3d)=0 modulo three. Thus its order is 2β_y through the truncation.

Starting with (1,0), the odd component after k≥1 has exact order e_y when finite: entering odd immediately and staying there uniquely attains that order since H_odd,odd has constant one. The even component agrees through order e_y with the k-th power of the even-even entry, because any excursion to odd also pays a positive cost on return. The lowest order through q is therefore min(2kβ_y,e_y). A leading even order 2j produces a unit at delay j, an odd order 2j−1 at delay j. All smaller delays vanish by X2. Absence of either through q forces delay at least (q+1)/2. This establishes the schedule.

For two sites the identity
    C_z(x)−C_z(x⁻¹) = x^(y−z)(C_y(x)−C_y(x⁻¹)) + (x^(y−z)−x^(z−y)) C_y(x⁻¹)
shows that unequal e-values have minimum gcd(y−z,m) and equal ones cannot exceed that gcd unless both sites coincide. To see why maximizing e suffices even in the clipped cases, suppose Δ_z(k) exceeds Δ_y(k) for an e-maximizer y. By X1 the latter delay must equal (s+1)/2, s=gcd(y−z,m). By the finite-order formula the former forces e_z>s. The identity then forces e_y=s, a contradiction.

### T105-Y1 | Distribution for uniform resonant profiles

Choose C uniformly among all residues satisfying resonance (realized by d=10 and losses 0,3,6). Write E=max e_y. For 1≤j≤q,

    Pr(E>j) = 3^( #{1,3,9,…≤j} − ceil(j/2) ).

In effect the center can remove every obstruction at a power of three. Each other odd order independently costs a factor of three in the tail. In particular E=5 with probability 2/3 when q≥9. The probability any start beats rate 1/q is at most 3^(a−(q+1)/2).

Indeed at one site the uniform higher coefficients of C_y in U are independent, since multiplication by a site shift and the change of basis are invertible triangular operations preserving the assigned leading term. The condition e_y>j sets ceil(j/2) odd coefficients to zero. By the two-site identity the site events coincide within residue classes modulo the first ternary power strictly above j and are disjoint across them. Counting gives the formula. Also the finite-order schedule implies that an improved rate requires E infinite. In terms of site values, e_y infinite means the antisymmetric difference is q-periodic mod 3: its polynomial must be divisible by Y^(2q)=1+x^q+x^(2q), equivalently three repeated blocks. Here the missing even order 2q term causes no ambiguity since the first antisymmetric degree in U must be odd.

T105-Y2 | For the least nonnegative maximizing y, β_y is independent of E, with Pr(β_y>j)=3^(−j) for 0≤j≤(q−1)/2. Indeed finite maximal E cannot be a power of three by the tail formula. When e_y is such a nonpower, the identity ensures no site can exceed it, and the maximizing sites are exactly its class modulo the first power above e_y. When e_y is infinite its class is a singleton. For a specified representative this selection therefore depends only on the odd coefficients at that site. The even trace tests are triangular in successive higher even coefficients, with nonzero diagonal by the same binomial sum as in T105-F. This gives independence and the stated tail.

T105-Y3 | Run python3 -B moments2.py > moments2.log 2>moments2.err. All sites and k from zero through 15 at m=9 (all 729 profiles), and through 12 for 500 and 50 seed-105 profiles at m=27,81 matched the clipped law and the full law where finite. Every maximizing e gave a simultaneous center. At 27 sites E=5,7,infinity had counts 337,107,56. At 81 sites E=5,7,11,13 had counts 32,12,5,1. The script encodes absent e by q+2 and absent β by q, used only after clipping.

## T105-Z | Programming every jump, with a finite controller

A static array programs a regular clock. If the retention counts may change from step to step, even irregular schedules have a complete local rule.

Let p be odd prime, m=p^a, a≥1 (m≥9 for p=3), r=(m−1)/2, N=r+1. Start at zero and take one left, one right and p−2 stay choices. Each has d copies. At time n and arrival i retain w_i(n) positive copies per choice with w_i(n)≡1 mod p and w_i(n)≤d, d≡1 mod p. The masks are externally scheduled and common to all histories. Write a jump as (B,g) if the common p-valuation increases by B at this step and the next increase is g steps later.

The first jump is at N. For an infinite schedule with bounded positive integer gains the necessary and sufficient rules are

| prime | gain | permitted next gap |
|---|---:|---:|
| 3 | any B≥1 | 1,…,r |
| p≥5 | 1,…,a | 1,…,r |
| p≥5 | a+1 | N only |

No other gain is possible at larger primes. No symmetry is required. One finite d suffices for every schedule with a common gain bound and any requested uniform positive error tolerance on all site and time survival probabilities, even when their targets are chosen separately. With a finite (potentially large) lookup table the controller only needs bounded memory.

### T105-Z1 | Necessity and rate

Strip the common power after each step. Mod p the masks are the identity and the free step A multiplies by Y²/x. A primitive vector with lowest Y degree l therefore takes ceil((m−l)/2) steps until the next jump. Nonzero total mod p is exactly l=0 and gives gap N, including the first wait. At p=3 the free image has zero sums against nontrivial cube-root characters. More directly the three residue-class totals after a free step are equal, and remain equal after exact division before masking. Thus the stripped total is zero mod 3.

For p≥5 project before and after a gain onto even and odd vectors. The free determinants have valuations a+1 and a respectively (the odd polynomial omits the constant-mode factor in T105-U). If Ax=p^B f, x and f primitive, apply the adjugate in each channel. No gain above a+1 is possible. Mod p the even block has nullity one by cyclicity. Its adjugate is rank one with kernel precisely the vectors of total zero, since this hyperplane is the mod p image in that block. For B≤a the even adjugate kills f modulo p. For B=a+1 the odd part of x vanishes mod p and its even part must be nonzero, so the even adjugate does not kill f. This gives the gap rules. In particular the greatest long-run rate at p≥5 for varying masks is a: the ratio (a+1)/N is smaller, and gain a every step after onset is attainable.

### T105-Z2 | Construction and tracking

Choose an even integer vector u by u_r=1, u_(r−1)=1−p and u_(i−1)=−(p−2)u_i−u_(i+1) back to 0. Then u≡1 mod p and Au vanishes away from zero. Its central value is zero for p=3 and has valuation a+1 otherwise: this is the even tridiagonal determinant up to sign by elimination from the last row, whose successive inward coefficients are one.

Immediately before a desired jump the unmasked column after removing previous factors will be a constant nonzero residue λ mod p. For gain B with gap g≤r choose the preceding mask to bring that column to

    λ (u + p^B A^(r−g) e₀) mod p^(B+1).

For the largest gain a+1 at larger primes use λu alone. These targets have every entry equal to λ modulo p. Thus the coordinatewise ratios are available mask residues ≡1 mod p. After the next free step and stripping, the vector is a nonzero scalar times A^(N−g)e₀ mod p, also for g=N. It has the prescribed next wait, and one step before that jump it again has constant nonzero residue because A^r e₀ is all ones mod p. The initial free evolution supplies the same starting condition. Consecutive jumps work because the mask follows the free step. Choose ordinary masks ≡1 mod p elsewhere. Taking d large enough permits every residue to approximate every desired survival probability to the requested error by choosing the nearest positive representative in [1,d].

### T105-Z3 | Finite-memory version

This step avoids retaining an ever longer exact history. Given tolerance ε, choose a small η>0 with 5η<ε and η<1/8. Round the target probabilities to a finite grid in [2η,1−2η] within 3η. Keep all implemented probabilities in [η,1−η]. At every steering instant the unmasked column normalized to sum one has each component ≥c=(η/p)^r: during the last r steps at least one path joins every pair, and the total mass cannot increase. This estimate includes the initial steering instant at r.

Write a for the primitive positive integer column there (in this paragraph a denotes the column), A₀ for its sum, t_i the rounded targets. With H a fixed sufficiently large integer choose positive template entries v_i nearest H t_i a_i/A₀ in the preceding required congruence class without λ. Their error divided by H is below cη/2, uniformly since the gain bound is fixed. There are finitely many such integer templates. The ideal ratios A₀ v_i/(H a_i) then differ from t_i by less than η/2. To map a exactly onto a scalar multiple of v choose masks w_i=L v_i/a_i. Take L a multiple of all a_i and congruent to their common unit residue modulo p, so w_i≡1. Approximate d A₀/H by such an L. For sufficiently large d this changes all ratios by less than η/2.

There is no circular dependence on d. First fix small ordinary nonsteering masks with a common denominator d₀≡1 mod p and weights ≡1 mod p approximating the grid within η. Later multiply them by d/d₀≡1 mod p. Up to a scalar, the column at each steering instant comes from the initial point or one of finitely many templates followed by at most N ordinary free advances with those fixed ordinary masks (the last advance is unmasked). Stripping the entire common gcd leaves a finite list independent of d, with common unit residue before steering. Take d a large enough allowed multiple for the worst rounding on this list. Exact ratios reset the projective state to v. This gives a finite table using the next (B,g) at the preceding step and the current quantized target, with no dependence on observed random paths.

### T105-Z4 | Executed schedules and finite controllers

Run python3 -B dynamic.py > dynamic.log 2>dynamic.err. On m=9,5,7,25,27,49 the script exercised respectively 400,9,16,625,4225,2401 ordered command pairs (ternary gains capped at five). It checked every step from initialization through the last gap excluding the next jump instant. The site targets were ((7 min(i,m−i)+n²) mod 11)/10, the absolute survival error below 1/1000. Independent seed-105 plans of 25 commands per ring were compiled from modular counts and replayed with full samcalc integer-grid circulant products. The dynamic files record labels, plans, retained weights from center to radius and V. Full replay agreed in every case.

T105-Z5 | Run python3 -B controller.py > controller.log 2>controller.err. This implements the finite reset without a prescribed target. A positive constant multiple of p^(B+1) shifts each template. At steering, row zero is the initial state after r free advances, later rows are indexed by the preceding command in symbol order plus one. Select the column of the next command. At other times retain all d. Every table entry was checked for its exact output ray and every template for the valuation throughout its gap, using the same native products. The nine-site controller realizes every word on the 12 symbols (gains 1–3, gaps 1–4) by 156 transitions. Five and 25 sites have 12 and 650 transitions. The table denominators are large, particularly for 25 sites. Reducing the common label count while retaining arbitrary switching is a useful next optimization.

## T105-AA | A single reset state and a sharp 1927-label controller

For three choices, one fixed count ratio can serve every command. On nine sites, with gains 1,2,3 and gaps 1,2,3,4 in any order, **1927 labels per direction suffice and are necessary** in the following architecture. The start is zero. Weights are positive symmetric integers ≡1 mod 3 at most d≡1 mod 3. Only the step immediately before a jump uses a spatial mask. Ordinary steps use all labels. For each command there is an initial mask acting at step four or a continuing mask acting on one common reset ray. A ray means fixed positive coordinate ratios. The unmasked vector g steps after applying the mask must return to the same ray for every command (B,g). The first of these g steps gains B and the others gain zero. The next mask may operate on the final arrival immediately.

### T105-AA1 | One-ray construction in general

For any ternary size above and bounded command alphabet choose positive symmetric integer f with total prime to three. Put X=A^r f and u the kernel vector of Z2. Templates

    v = 3^B A^(r−g) f + h u

are positive for h=1. Their coordinates are all 1 mod 3. Then A^g v=3^B X and the first free step gains B because A^j f is primitive through j=r. The initial unmasked ray A^r e₀ and X each have a common nonzero residue across sites. Clear ratios as in Z3 by unit scalars to map either to v. A common d suffices over the finite list. No previous command must be remembered after initialization.

### T105-AA2 | Winning table

Use center-to-radius order on nine sites, u=(−2,1,1,−2,1). The winning seed is f=(1,0,1,1,0), with initial ray S₀=(19,16,10,4,1) and continuing ray X=(47,47,47,44,41). For each row retain these counts per choice immediately before the jump. The repeated use of the continuing column makes every infinite command sequence possible.

| B | g | initial | continuing |
|---:|---:|---|---|
|1|1|268 70 112 1273 652|1804 136 136 1927 4|
|1|2|184 82 172 874 904|616 142 202 658 94|
|1|3|10 10 16 73 58|124 178 178 235 94|
|1|4|16 7 64 76 112|220 82 466 235 94|
|2|1|136 25 40 646 184|1804 133 133 1927 1|
|2|2|100 25 58 475 220|1144 1318 1570 1222 1222|
|2|3|10 25 40 97 202|25 145 145 94 94|
|2|4|52 4 118 247 64|88 82 334 94 94|
|3|1|124 85 136 589 1036|1804 178 178 1927 46|
|3|2|88 49 100 418 568|748 436 544 799 376|
|3|3|100 160 256 826 1156|397 679 679 799 376|
|3|4|40 10 124 190 160|616 205 1231 658 235|

### T105-AA3 | Exhaustive lower bound

Assume d<1927. Take the masked vector v of any gap-four command. Subtract h u with h=min(v₁,v₂,v₄), then divide by its positive gcd c to obtain primitive nonnegative f. This fixes the kernel ambiguity: f₀,f₃>0 and min(f₁,f₂,f₄)=0. On symmetric vectors modulo three, A has kernel spanned by u. Since one of the positive-sign coordinates is zero and f primitive, Af is primitive at three. Thus the first gain is v₃(c). The gap-four rule implies A⁴ f is primitive at three, which forces the total s=f₀+2Σ_{i=1}^4 f_i to be a unit. In fact X=A⁴ f is primitive over the integers: modulo any prime other than three, x⁹−1 is squarefree, so A⁴ has the same kernel as A. That symmetric kernel consists of multiples of u by the three-term recurrence, incompatible with a primitive f having a zero positive-sign coordinate. Use the same argument for every A^j f through j=4.

For either input S=S₀ or X, every admissible output has

    S_i w_i = μ (A^(4−g)f)_i + h u_i,   μ=3^B t,   t positive prime to three.

Indeed A^g sends the left side to an integer multiple μ of primitive X, and its symmetric kernel over the rationals is the line through u. A unit entry of u makes h integral. Primitivity after one step fixes the valuation of μ. For the initial (3,1) command the total gives 27·27·s≤81d, so s≤214.

The finite enumeration has two independent implementations. The first intersects congruences for (μ,h). At each coordinate write μ=m t, h=h₀ t+L k and impose divisibility by S_i. Solving the resulting linear congruence restricts t to multiples of a known integer and leaves one new residue for k. Positivity and the current upper bound restrict h to an interval. On the allowed progression the maximum of the five affine weights is convex. The second implementation below checks feasibility directly.

| filter at d<1927 | remaining |
|---|---:|
| primitive canonical seeds, s≤214, 3∤s | 20066071 |
| initial (3,1) | 14582 |
| continuing (3,1) | 6 |
| continuing (2,1), then (1,1) | 4 |
| required (3,2), initial or continuing | 0 |

In the direct search choose t by the mass bound and w₄ by 1≤w₄<1927, w₄≡1 mod 3. This fixes h. In the first filter, w₄≡μ(P₄−P₁) mod 16 and 2w₄≡μ(P₀+2P₄) mod 19 for P=A³f, so only one residue modulo 304 is needed. The last four seeds and missing commands are in bound3.log (source 0 initial, 1 continuing). All integer ranges are small: s≤214, μ≤5778 in the C++ loops, and entries of P are at most 27s. The independent bounded search exactreset.py reached the same lower bound.

### T105-AA4 | Discovery and replay

The initial low-lcm screen reset.py ranked candidates through s=60. optimize.py instead minimized the actual largest label over 391736 seeds through s=80, improving 8578 to 1927. witness.py verifies every transition by samcalc circulant products, printing the five weights followed by the output multiplier. The implementation uses integer congruence and enumeration for the discrete design problem. Reproduction commands follow.

    for s in reset optimize exactreset witness; do python3 -B "$s.py" > "$s.log"; done
    g++ -O3 -std=c++17 bound.cpp -o bound
    ./bound > bound.txt 2>bound.log
    g++ -O3 -std=c++17 bound2.cpp -o bound2
    ./bound2 < bound.txt > bound2.txt 2>bound2.log
    python3 -B bound3.py > bound3.log 2>bound3.err

## T105-AB | Exact controller cost for every gain limit

Keep the nine-site common-ray architecture of AA, now allowing **all** commands with gain b=1,…,B and gap 1,…,4. Write d_B for the least label budget. For B=1,…,9 the values are

    1120, 1927, 1927, 2527, 6631, 17386, 35074, 103702, 309586.

For every B≥10, let t be the unique integer in [0,4560) with

    t ≡ 1 (mod 3),       t ≡ 4064·3^(B−1) (mod 1520).

Then

    d_B = 28·3^(B−1) + min(t,(4560−t)/2).

The correction has least period 36 and ranges from 16 to 1504. Thus the long-run constant is set by the first command, and the exact finite price depends on a congruence.

### T105-AB1 | Finite reduction

AA3 works for every B by using a gap-four command. For a seed f, input S∈{S₀,X}, and P=A^(4−g)f, write the necessary divisibility conditions as S_i dividing μP_i+h u_i. They define a lattice μ=m₀ t, h=h₀ t+L k. Start with (m₀,h₀,L)=(1,0,1). For a new coordinate put n=m₀P_i+h₀u_i and G=gcd(Lu_i,S_i). Then t must be a multiple of c=G/gcd(G,n). Solve (Lu_i/G)k₀≡−nc/G modulo S_i/G. Update to (c m₀,c h₀+L k₀,L S_i/G) and reduce the middle component modulo the last. All S_i are units at three. For gain b take t=3^b t' with 3∤t' and impose h≡S[0] mod 3, where S[0] denotes the central entry of the current input. This leaves spacing 3L. The integer weights are positive exactly on the open interval

    −μ min_{i∈I} P_i < h < μ min_{j∈J} P_j/2,   I={1,2,4}, J={0,3}.

A finite interval search minimizing the maximum of affine functions finds the best h. With h real, the infimum of the price divided by μ is the maximum of

    (P_i−min_I P)/S_i, (P_j−min_J P)/S_j, (2P_i+P_j)/(2S_i+S_j)

over i∈I,j∈J, by intersecting all upper and lower bounds on h. Multiply this by m₀ and maximize across inputs and gaps to get a seed bound C(f). It lower-bounds d_B/3^B and permits early termination in t'. For the initial gap-one command the mass bound gives C(f)≥s/3. Hence every design costing ≤32·3^B lies in the same finite list s≤96. asym.py enumerates it and keeps the 1325 seeds with C≤32. The unique minimum is 28/3 at f*=(2,0,0,1,0), and the next value is 32/3. allgains.py minimizes over this list for B=4 through 14, each time attaining a price below 32·3^B. For B=4,…,9 it gives the six values above. For 10,…,14 it gives 551788,1653844,4960324,14880796,44641396, all with f*.

T105-AB1b | For B=1,2 the wider searches init.cpp use the trial prices 1120 and 1927. In addition to s≤(cap−1)/3^(B−1), the outer coordinate of the initial gap-one equation gives X₄≤2(cap−1)/3^(B−1) because (AS₀)₄=6 and X₄=f₀+5f₁+14f₂+26f₃+35f₄. The canonical seed counts are 474516733 and 50656956. Requiring all four initial commands at the highest gain leaves 594606 and 265995. first.cpp requires the highest gain at continuing gap one. With z=w₄, solve X₄ z≡μ(P₄−P₁) mod X₁, z≡1 mod 3, then test the remaining coordinates. Only 31 and 27 seeds survive respectively. tinyfast.py applies the exact optimizer and excludes every strict improvement. B=3 was handled in AA.

### T105-AB2 | Periodic correction

For f* the ray X is (46,43,37,31,28). At initial gap one P=(16,15,12,10,9). The lattice triple is (2,1346,1520). Write T=3^B. For μ=2T the decreasing third-distance and increasing fourth-distance weights cross at h*=−26T/3 with common value 28T/3. The displacement h−h* lies in the stated residue class t modulo 4560. Rounding on either side costs respectively (4560−t)/2 or t. At B≥10 the other three weights are strictly positive and below the crossing price even for displacements up to 4560, by substitution. Larger μ cost at least twice the continuous price, and every other seed costs at least 32T/3. This establishes the lower bound. Since 4064 and 1520 have gcd 16 and 3^36≡1 mod 95, the correction repeats after 36. The 36 residues in ripple.log exclude every shorter cyclic shift and give the range.

For the upper bound the cases through 14 already supply all lower-gain masks for f* at B=14. For each new b≥15 put T=3^b. The initial gap-one optimum above is increasing, so earlier gains fit. For initial gaps 2,3,4 the lattice triples are (4,924,1520), (4,536,1520), (4,80,1520). Set μ=4T. Choose the first allowed h above −6T at gap two and above zero at the other two. Spacing 4560 ensures positive weights below 28T/3 by substitution. For every continuing gap the lattice has m₀=1 and L=31762724. Take μ=14T and the smallest positive allowed h, at most 3L<7T. Since the negative-sign coordinates of P are ≥1 and all entries ≤16, the weights are positive and at most (224T+7T)/28<28T/3. This completes the construction for all B.

### T105-AB3 | Initialization cannot be omitted

For ternary m≥9, on the image of A, the map A^g W is injective for every positive diagonal mask W and g≥1. If Wv lies in ker A^g=ker A, then v in im A implies vᵀWv=0 by symmetry, so v=0. Sharing even one identical initial and continuing mask for the same command would force X parallel to A^r e₀. But a gap-r command returning there would need a positive vector in μe₀+ker A. Kernel vectors repeat a zero-sum triple, and all three residues occur away from zero. This is impossible.

### T105-AB4 | Reproduction

All commands run in this peer folder. tiny.py found the trial prices 1120 and 1927 through mass 90. tinyfinal.py used the full initial lists and tinyfast.py used the additional continuing filter. Both returned the same 31 and 27 continuing candidates and the same minima. T105-AB0 | masks.py initially stopped at a missing import (masks.err). masksB.py supplies that import. Each of 840 transitions at caps 1 through 14 passed exact samcalc replay. After the digest header masksB.log contains [gain limit, seed, input index, gain, gap, five weights, multiplier, kernel adjustment]. Input 0 means initial and 1 means continuing.

    python3 -B asym.py > asym.log
    python3 -B allgains.py > allgains.log
    python3 -B ripple.py > ripple.log
    python3 -B tiny.py > tiny.log
    g++ -O3 -std=c++17 init.cpp -o init
    ./init 1120 3 > init1.txt 2>init1.log
    ./init 1927 9 > init2.txt 2>init2.log
    g++ -O3 -std=c++17 first.cpp -o first
    ./first 1120 3 < init1.txt > first1.txt
    ./first 1927 9 < init2.txt > first2.txt
    python3 -B tinyfinal.py > tinyfinal.log
    python3 -B tinyfast.py > tinyfast.log
    python3 -B masksB.py > masksB.log

## T105-AC | Every ternary ring has an eventual price cycle

For each m=3^a≥9 fix the same architecture (AA, all gains 1 through B, all gaps 1 through r). Its exact minimum d_B has the form

    d_B = C_m · 3^B + R_m(B)   for all sufficiently large B,

where C_m is a positive rational given by a finite minimization and R_m is bounded, nonnegative and periodic. The price grows at least exponentially with ring radius:

    C_m ≥ (3^(r−1)+1)/(r+2).

### Reduction and proof

Use radius coordinates. Here u_i=−2 at multiples of three and 1 elsewhere. The AA3 reduction works without change: use a gap-r command, subtract the smallest coordinate with u_i=1 times u and remove the gcd. The canonical seed f is primitive, nonnegative, positive on multiples of three, zero somewhere off them, and has total s prime to three. Modulo three the symmetric kernel is exactly the line through u by the recurrence; away from three the group polynomial is squarefree. Thus X=A^r f is primitive as before. Conversely every such seed works: the templates for gap r are positive after adding u to 3^b f, and the same holds for each earlier power because Af is positive. Clearing the ratios by a unit implements each template.

For every input S and gap g the lattice and continuous minimization of AB1 apply with I the nonmultiples and J the multiples of three. The resulting C(f) bounds d_B/3^B from below for that ray. The mass of initial S is 3^r, and the mass of P=A^(r−1)f is 3^(r−1)s. Hence C(f)≥s/3. Evaluate C on any admissible seed (for instance, the indicator of multiples of three plus e₀). Searching through mass three times that value suffices to find C_m=min C(f).

For one fixed seed/input/gap, let ρ be the minimum over the closed positivity interval of the piecewise linear cost divided by μ, so ρ>0. Its unique minimizer z=h/μ is rational: on either side of the crossing the maximum strictly decreases or increases, or one endpoint is optimal. At gain b the least allowed μ is m₀·3^b. Rounding h to the nearest allowed progression point on either feasible side costs O(1), uniform in b, since the lattice spacing is fixed and the open interval expands linearly. All larger μ are at least twice the least and eventually cost strictly more. The additive rounding error depends only on the position of μz relative to the progression h≡h₀·3^b mod L, h≡S[0] mod 3, including the strict endpoint rule. It is therefore a function of 3^b modulo a fixed integer: one can use 3L times the denominator of z. Powers of three are eventually periodic modulo every positive integer, by finiteness and deterministic iteration.

For each input and gap, the highest gain eventually dominates all earlier ones. Taking the maximum across those finitely many pairs retains only the largest leading coefficient and a periodic tie correction. A fixed trial seed gives a bounded price divided by 3^B for large B, so the mass bound leaves only finitely many possible winning seeds. Taking their minimum gives the claimed law. For the spatial lower bound, f dominates the indicator of multiples of three and must exceed it somewhere since q is divisible by three. Applying A^r sends the indicator to 3^(r−1) everywhere and the extra unit contributes at least one everywhere. In the initial gap-one command the extreme coordinate of AS₀ is r+2 (one zero jump in r steps gives the adjacent site count r). Positivity yields 3^B X_r≤d_B(r+2).

### T105-AC1 | Larger examples

Run python3 -B general.py > general.log 2>general.err. The free initial columns use samcalc. Start from the indicator of multiples of three and add one bit per radius coordinate. Among canonical seeds this gives 20 cases at nine sites and 10900 at 27. The best coefficients in those sets were 28/3 and 166072478/15. The simple indicator plus e₀ at 27 gave 2127893768/15. At 81 sites the same single trial gave 63876565753625832754618015864330449448800 against the spatial lower bound 289468225215641162/3. The full minimum is open for m≥27. In the 27-site initial vector, coordinates 1 through 12 are all divisible by 13. This forces a simultaneous congruence in the initial price lattice. gtools.py retains the functions used for this inspection.

T105-AC2 | Allowing increments 0,1,2 instead of a single bit (python3 -B general3.py > general3.log 2>general3.err) gave 3105360 canonical seeds at m=27. The smallest C(f) in this box is 23685662/3 at (3,2,2,1,2,2,2,1,1,2,0,0,1,0). This is an upper bound for C₂₇.

## T105-AD | A prime radius forces extra factors in the initial masks

Let r=(3^a−1)/2 be prime, r≥13. In the common-ray controller, the initial multiplier μ in AA3 must be divisible by r at all but at most two gap lengths. If two lengths admit any exceptions, they can only be 1 and r. Thus the controller can be forced to pay for a prime other than the one being programmed. In particular

    C_m ≥ 2r (3^(r−1)+1) / ((r+2)(r+5)).

Indeed at least one of gaps one and two needs that factor, and the extreme entry after two more free steps from S₀ is (r+2)(r+5)/2, by counting two stays, one opposite step, or one stay to reach the other representative of that site. This exceeds the entry after one more step. Use the same positive-coordinate bound as AC with μ≥r·3^B.

### Modulo the radius

In this proof alone reduce modulo r. Write E for the initial point and R for the sum of the two outer point vectors at ±r. Frobenius gives S₀=A^r E=E+R. If r∤μ at gap g, then A^(r−g)f lies in the span of E,R,u. Project away the line through u. The projected vector is nonzero: f is primitive with a zero at a positive-sign coordinate, and A is invertible on the complement since r∤m. Hence an exceptional gap gives a nonzero vector in the plane generated by projected E and A^r E.

Take two such gaps separated by k with 1≤k<r. On nonzero even modes the eigenvalues t=1+x+x⁻¹, x^m=1, are distinct after identifying inverse pairs. There are r such values and E has nonzero component on each by the expansion of a point into cyclic modes. Put z=t^r. These z permute the same set by Frobenius, and t=z(z−2) since x^(2r)=x⁻¹. Thus for some nonzero polynomials L,H of degree at most one,

    t^k L(z)=H(z)   at all r values.

For k≤(r−1)/2 use the polynomial t^k L−H. For k larger use t^(r−k) H−zL. The first cannot vanish identically by degree. The second can only vanish identically when r−k=1, the announced pair. Away from k=(r±1)/2 the selected polynomial has degree <r, so no other pair is possible by root counting.

### The middle exponents

For k=(r±1)/2 the smaller power is j=(r−1)/2. In either case the polynomial has degree at most r+1 and must be a multiple of

    P(z)=(z−3) Θ_m / z,    z=1+x+x⁻¹,

the monic polynomial of the r nonzero modes. Consequently R₁(z)P(z)≡D(z) mod z^j for a nonzero R₁ of degree ≤1 and D of degree ≤2 (the low terms). In this expression x is the Laurent variable for the polynomial Θ_m. In characteristic r,

    2Θ_m = z^r−1 + G(z),     G=(z+1)^((r+1)/2)(z−3)^((r−1)/2).

To verify, write twice the symmetric sum as x^r+x^(−r)+(x+1)(x^r−x^(−r))/(x−1) and use Frobenius. Now G²≡−3(z+1)/(z−3) modulo z^(j+1). Hence

    (R₁(z)(z−3)+2zD(z))² ≡ −3(z+1)(z−3)R₁(z)² mod z^(j+1).

Both sides have degree at most six and j+1≥7. Equality is impossible because the right side has odd multiplicities at −1 and 3. This removes both middle cases.

T105-AD1 | Run python3 -B exclusion.py > exclusion.log. At r=13 the two-dimensional projected plane has 14 projective directions. A representative supported at the center and outer sites with coefficients a,b is made orthogonal to u by adding (a−b)u. Direct propagation through every separation k=1,…,12 returned no possibilities until k=12 and then only (a,b)=(1,12). This is a necessary plane condition.

T105-AD2 | Simultaneous realizability of both exceptions by a cost-minimizing seed is open.

## What to try next

T105-AA5 | The most useful remaining design question is whether the 1927-label requirement falls if two distinct reset rays are allowed. The exact price argument identifies where the single-ray restriction enters: the initial and continuing masks must reach the same X for every command. With two rays, that equality becomes a finite set of allowed transitions. The records in witness.log and masksB.log give concrete starting points. For larger rings the outstanding problem within the existing architecture is T105-AD2.

---

## Peer THREE

# THREE | How many particles reveal a hidden ring?

**Choosing the observation time after a pilot measurement saves particles.** In the weak-trap regime below, even the best schedule fixed in advance requires **6.17% to 6.30% more particles** for the same limiting chance of identifying the circumference. The calculation also gives a practical rule for the main observation time and a way to tell when feedback stops helping.

Start each particle at the only trap on a ring. It jumps left and right at rate 1/2 in each direction and can disappear at rate k while at the trap. The size is any integer from 3 through M+1. The trap strength is constant across trials and known only within [K,2K]. For each fresh particle choose a rate, draw an independent exponential observation time, and keep just one bit indicating whether it survived. Only the rate and bit enter the decoder. Take M large with d=KM tending to zero. Costs count particles. The time unit is the reciprocal of the total jump rate.

The main setting after a pilot is q≈3.7579518667 divided by the estimated circumference. The exponential rate is cosh q−1. For a large ring of size N this means an average wait of about 0.142 N² time units. The pilot measures an approximate size and a combination of size and trap strength. The main reading distinguishes neighboring sizes. T3-65 gives the complete procedure, including how to handle sizes much smaller than the upper bound.

### T3-82 | Worked decision

For n independent particles with nd/M² tending to B, the best worst-case error tends to 2Φ(−√(BC)/2), where Φ is the standard normal distribution function. The constants below come from a direct rate optimization and a separate pair of finite lists enclosing the best passive design over every positive rate. Passive here includes randomized schedules independent of the observed bits.

| Schedule | C | limiting error at B=64 |
|---|---:|---:|
| Pilot followed by a tuned rate | 0.189561061597… | 0.08158819… |
| Best preselected rates | [0.17833911,0.17854262] | [0.09099502,0.09117946] |

The distinction is between two information models. If a sensor supplies log odds with a fixed bounded error, two extreme settings already do as well as any adaptive protocol (T3-40 and T3-46). If a sensor supplies individual survival bits, precise odds near zero or one cost particles. With a factor-two trap uncertainty the adaptive advantage above follows. With much tighter calibration a second transition appears, and preselected rates attain the adaptive limit (T3-55 to T3-61).

Run python3 -B example.py > example.log for the table and ratio. The 120-trit normal integral uses the series in T3-62. Evaluating separately at the two endpoints by monotonicity sharpens direct interval propagation. At B=9 the corresponding errors are 0.51370525 and between 0.52620185 and 0.52643771. All these are enclosures of limiting predictions. Finite binomial checks on two specified sources appear in T3-62.

### How the question changed

The first sweep found that a small ring can decay either faster or slower than a large one after rescaling time. Each pair reverses exactly once. Alongside Run 105 TWO's arrival-loss counts, the physical clock led to a different question. If a count law changes sharply while the decay barely changes, which survival reading actually reveals the underlying ring? In the tick model two different walks can agree for four observations even with a modulated trap. The fifth resolves the local walk, but the first signal of a large circumference can be exponentially small. Replacing a fixed tick by a random horizon made a large contrast possible. The final step was to price that measurement in individual particles.

| To reproduce or use | Sections |
|---|---|
| Invert the readings and choose a sensor band | T3-39 to T3-47 |
| Count particles, compare feedback with fixed schedules | T3-51 to T3-72, T3-74 and T3-75 |
| Track the calibration transition | T3-55 to T3-61, T3-73, T3-76 to T3-80 |
| Distinguish a ring from an infinite line, even near a timing singularity | T3-10 to T3-38 |
| Compare ring sizes and the arithmetic of surviving counts | T3-1 to T3-9, T3-48 to T3-50 and T3-81 |

All findings are outside SAM, in stochastic processes, inverse problems and experimental design. Subsections define their local symbols. In particular k is a continuous killing rate and p in the discrete walk is an arrival-loss probability. In the statistical derivations p denotes a Bernoulli death probability.

### Evidence and context

Run 105 session duck_run_20261226T034032Z, peers/THREE. All script and evidence paths are relative to that directory. The unchanged local samcalc_v3_0.py is a byte copy of ../../reading/01_samcalc_v3_0.py. ring.py checks its loaded path and SHA-256 against both source and preparation value 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. Calculations are deterministic with no random seeds. Core enclosures use ternary intervals, including scaled exponents, and exact counts use integers and rational arithmetic. The native symbolic denominator check is THREE_FOLD6 in T3-31. No native task here was a declared control. Local diagnostics are identified separately.

For a short reproduction run calibrate.py, envelope.py, example.py and risks.py with python3 -B in that order. The first gives the optimal adaptive constant. The second evaluates the retained design and adverse weights. The third turns both constants into limiting error bounds. The fourth checks finite simple hypotheses by binomial probabilities. No optimizer run is required to verify the design bounds. Further commands accompany the results. Use fresh output names to preserve the retained logs. RESULTS_INDEX.md locates all findings and evidence.

[Random walks with imperfect trapping in the decoupled-ring approximation](https://arxiv.org/abs/cond-mat/0107434) studies single-trap ring survival perturbatively. The present work uses an exact single-site resolvent to design measurements with unknown size and killing rate. Run 104 TWO T2-A covers uniform translation menus. Arrival-specific filtering changes the transition and calls for the separate argument in T3-5 to T3-9. Run 104 THREE TH3-11 and TH3-14 motivate resolving the critical timing difference in log coordinates. Earlier measurement design and residual calculations in Run 104 ONE-04/05 and FOUR F47/F61 concerned different data models.


[Controlled Sensing for Multihypothesis Testing](https://arxiv.org/abs/1205.0858) studies controlled tests at fixed sample sizes and sequentially, including optimal binary error exponents. T3-59 and T3-63 address a growing set of ring sizes with a common unknown nuisance parameter and a nonvanishing limiting error. Their constants come from the specific survival law derived below.

## T3-39 | Two readings recover circumference with an uncalibrated trap

Take continuous rates exp(±b)/2, known b≥0, unknown k>0 at zero. Start there, draw an independent exponential observation time with rate cosh q−cosh b, q>b. Measure survival S. Units are those of T3-23. The allowed error ε here is absolute in **log odds**, hence multiplicative in death-to-survival odds, independently bounded in each reading. This models bounded calibration error. Sampling design must separately supply the required precision.

From the same free resolvent as T3-24, the adjusted reading is

    Z(q)=log[(1/S−1)sinh q]=log k+log R_N(q),
    R_N(q)=sinh(Nq)/(cosh(Nq)−cosh(Nb)).

Indeed the Laplace transform of the absorption density is kG/(1+kG), which is the probability of death before the exponential readout. With zero bias, R_N=coth(Nq/2). Thus exp(Z(2q)−Z(q))=cosh(Nq)/(1+cosh(Nq)). This gives an explicit inverse for N, then k. The symmetry b↔−b cannot be resolved from survival alone.

## T3-40 | Sharp adaptive impossibility boundary

Allow any number of probes in the band l≤q≤h with b<l<h, including adaptive choices. Candidate sizes are integers n,…,M+1 with n≥3. Write

    F_j=log R_j(l)−log R_j(h),     G_j=F_j−F_{j+1}.

Every size is identifiable uniformly over k>0 **if and only if** ε<min_{n≤j≤M} G_j/4. Two endpoint readings attain the optimum. One reading cannot identify size, because for any candidate k can be chosen to match it.

For i<j the function log(R_i/R_j) decreases strictly in q. To see this write cosh(Nq)−cosh(Nb)=2 sinh(N(q−b)/2)sinh(N(q+b)/2). The negative derivative is

    H(q)−[H((q−b)/2)+H((q+b)/2)]/2,    H(x)=j coth(jx)−i coth(ix).

It is positive since H increases, by decrease of x/sinh x. Endpoint differencing removes log k with error ≤2ε. Hence G_j>0 and adjacent pairs set the minimum separation. For necessity take a minimizing pair. Shift the two log trap strengths relative to one another so the maximum and minimum of their reading differences are opposite. Now their curves differ everywhere by ≤G_j/2. The pointwise midpoint can answer **every** query for either source at error G_j/4, even along an adaptive transcript. In the unlimited-band limit l↓b,h→∞ the supremal radius is log(1+1/M)/4, from the limiting ratio (j+1)/j at the low end.

## T3-41 | A pair constrained to q and 2q

For b=0 let f(x)=log(cosh x/(1+cosh x)). The gap is G_j=f((j+1)q)−f(jq). Since f'=tanh(x/2)/cosh x has strictly concave log, the integrals over sliding intervals of fixed width first rise then fall. Explicitly the derivative with respect to the left endpoint has sign f'(x+q)/f'(x)−1, which decreases through zero in sign. Thus only j=n and M can limit tolerance. In q each gap has a unique maximum since x f''/f'=x/sinh x−x tanh x decreases strictly, so f'((j+1)q)/f'(jq) decreases from one to zero. At an intersection where G_n increases and G_M decreases, the lower envelope has its unique global maximum.

For fixed n and large M this happens with

    Mq ~ W₀(8M/(2n+1)),     ε_opt ~ (2n+1)q²/16,

where W₀ solves W exp W equal to its argument. In the range (log M)/2≤Mq≤2 log M, the short gap is (2n+1)q²/4 times 1+o(1), the long gap 2q exp(−Mq) times 1+o(1), uniformly by the derivative formula. The short gap increases there while the long decreases by the elasticity bound above. Opposite order at the endpoints gives the intersection and the stated balance. This quantifies the loss from constraining the two settings.

T3-42. Run python3 -B design.py > design.log. It brackets equality of exponentiated gaps with 160 trits and 32 decimal root digits and checks both derivative signs. For sizes 6,…,243 the optimal q is in [0.01509799809270827974,0.01509799809270827975], allowing log-odds error strictly below 0.0001841668513750566729. The slower mean is about 8773.705 time units. The unrestricted supremum is about 0.0010309293. Other maxima in the log cover size caps 27,2187,100001,10000000001.

## T3-43 | Which end of the size range limits precision?

Take l=b+a/M and h²=l²+c/M with fixed a,c>0. Suppose b→0 and Mb→B∈[0,∞]. Then the optimal tolerance radius times 4M tends to

    min{ (2n+1)c/12,  φ(a)+φ(a+2B)−φ(2a+2B) },   φ(s)=s/(exp s−1), φ(∞)=0.

For fixed b>0 instead, put d=a+c/(2b). The two entries in the minimum become

    (d−a)[(n+1)coth((n+1)b)−n coth(nb)]/2,    φ(a)−φ(d).

Thus measuring for times of order M² and M suffices for order 1/M resolution at zero drift. At fixed nonzero drift both means are of order M. These statements refer to log-odds errors and exponential observation times.

**Derivation.** For fixed j and vanishing drift expand log(sinh x/x)=x²/6+O(x⁴) in the factorization of T3-40. After removing terms independent of j and q-only differences, the first mixed term is j²(q²−b²)/12. The derivative of the remainder is O_j(q³) uniformly for b≤q, so M G_j→(2j+1)c/12. At fixed positive drift the continuous limit H(0)=0 in T3-40 gives the first displayed fixed-b entry with j in place of n. Both limits increase with j by strict convexity of x coth x.

For j/M→θ∈(0,1], integrate −∂_j log R_j across the unit interval. Its exact expression is

    (q−b)/expm1(j(q−b))+(q+b)/expm1(j(q+b))−2q/expm1(2jq).

For b→0 the h terms vanish after multiplication by M since M(h−b)→∞. At l this gives the second entry with φ(s) replaced by s/expm1(θs). For fixed b only the first term survives at either endpoint. These functions decrease strictly in θ because the absolute θ derivative [s/(2 sinh(θs/2))]² decreases in s. Thus the limiting large-size minimum occurs at θ=1.

For j→∞ with j/M→0, use T3-40 with i=j and upper index j+1. Here H(x)=∫_j^(j+1) F'(tx)dt with F(x)=x coth x. For fixed b, H(q),H((q+b)/2) tend uniformly to one, H((q−b)/2) to zero, giving (d−a)/2 after integration and scaling. This exceeds the fixed-n limit. For vanishing b and j(q−b)≤1 the integrand in T3-40 is at least a positive constant times min(jq,1). Indeed discard half the positive difference involving (q+b)/2, and in the other half use F'(tx) increasing from zero to one with positive slope on bounded intervals, comparing arguments tq and t(q−b)/2≤min(tq/2,1). If h≤b+1/j integrate this bound over the band, using min(jq,1)≥q min(j,1/h). Multiplication by M then gives divergence. Otherwise use b+1/(2j)≤q≤b+1/j, eventually inside the band, to get order at least M/j. The three subsequence cases exhaust possible minimizing indices.

## T3-44 and T3-45 | Stable finite checks

T3-44. The direct hyperbolic calculation band.py (partial band.log) stalled on fixed b=1/10, M=10^10, when positive exponentials would require very large integer parts. Execution was interrupted. Do not replay the large positive-exponent case. The bounded form in T3-45 completes the same inputs.

T3-45. Run python3 -B stable.py > stable.log, with 130 trits. The identity

    R_N(q)=(1−exp(−2Nq))/[(1−exp(−N(q−b)))(1−exp(−N(q+b)))]

uses only negative exponents. Beyond argument 200 the bound [0,3^−130] includes the exponential. Scans use n=6,a=1 and c=1/2 or 1, b=0,1/M,1/10. At M=100,1000 all adjacent gaps were checked. For larger M=10^4,10^6,10^10 only the two ends were computed. At M=10^10 and c=1/2 the two scaled gaps are about (0.541667,0.850918) for zero drift, (0.541667,0.664534) for b=1/M, and (0.512748,0.472995) for b=1/10. The limiting sensor constraint changes ends. This is the finite check of the preceding asymptotic prediction.

## T3-46 | Two settings and two pairs suffice at every size

The asymptotic end competition in T3-43 has an exact counterpart. **For every b≥0, every b<l<h and every size range in T3-40, the sharp radius is min(G_n,G_M)/4.** Thus even a range of billions of unknown sizes needs just four evaluations of the endpoint statistic F_j. T3-45's large-range endpoint checks now give the global tolerance without an interior scan.

Extend F_j to F(x) on positive real sizes. Put K(t)=(t/(2 sinh(t/2)))² and define

    w(s)=1_[l−b,h−b](s)+1_[l+b,h+b](s)−1_[2l,2h](s).

Twice differentiating log R_x in x by its hyperbolic factorization gives

    x² (−F''(x)) = x ∫ w(s) K'(xs) ds.

Both positive intervals begin at or before 2l and end before 2h. Thus w is nonnegative before 2l and nonincreasing thereafter until 2h. It has one change from positive to negative ignoring zeros. By T3-47, for x₂>x₁ the ratio (−K'(x₂s))/(−K'(x₁s)) strictly decreases in s. So once the integral against −K' is nonnegative it stays strictly positive, by comparing this ratio with its value at the sign change. Near x=0, −F''(x)→(h²−l²)/6>0. For large x the smallest argument (l−b)x dominates the exponential tails and −F'' is negative. Hence −F' first increases then decreases, strictly. Its integral over [j,j+1] is G_j and is likewise unimodal. The sliding integral derivative compares the values at its right and left ends and decreases through zero while the ends straddle the peak. This gives the claimed minimum, with ties permitted at the ends.

### T3-47 | A self-contained kernel argument

For positive f write E_f(u)=u f'(u)/f(u). Put g(u)=u coth u−1. Then E_g has strictly negative derivative on (0,∞). Indeed g=u²/3−u⁴/45+O(u⁶), so this holds near zero. Suppose a first zero of that derivative occurs at a>0. Since g''=2g/sinh²u, E_{g''}=E_g−2u coth u is strictly decreasing through a. Integration from zero preserves a strictly negative elasticity derivative in this case. To see this for H(u)=∫₀ᵘf, integration by parts with lim_{v↓0} v f(v)=0 gives E_H=1+∫₀ᵘ E_f f/H(u) (the integral is divided by H(u)). Equivalently E_H'(u) = [f(u)/H(u)] [E_f(u) − (E_H(u)−1)]. This is strictly negative for decreasing E_f. Apply successively to g'' and g', using g(0)=g'(0)=0 and positivity on the open interval. This contradicts the putative zero at a.

Finally E_K(t)=−2g(t/2), and −K'=2K g(t/2)/t. Its elasticity is strictly decreasing as the sum E_K+E_g(t/2)−1. Differentiating the log ratio in T3-46 with respect to log s now gives its strict sign.

## T3-51 | Counting individual particles changes the optimal trap

Under a concrete sampling model the best trap is neither very strong nor very weak. For an unknown ring size between 3 and M+1 with M≥6, jump rates 1/2 in each direction, trap at the start and unknown killing rate k∈[K,2K], the minimax particle budget for exact size recovery with error probability ≤α, 0<α≤1/4, is

    Θ((K M³ + M/K) log(1/α)).

Each fresh particle yields just one bit, alive at an independent exponential readout of chosen rate cosh q−1 or dead by then. The observer records only the rate and the binary outcome. The budget counts independent particles, with no charge for elapsed time. Even adaptive rate selection cannot improve the order. In particular a trap calibrated to within a factor two should be made of order 1/M in these time units, giving order M² particles at fixed confidence. For a fully calibrated weak trap the cost remains of order M² even below that scale.

More precisely, allow k∈[K,K exp η], 0≤η≤log 2, and define

    d=KM,   λ=max(0,1−η/log(1+1/M)).

Then the budget up to universal constants is

    M² log(1/α) × { d                    for d≥1,
                    1/(d+λ²)            for d≤1. }

The formulas agree up to a factor two at one. A calibration error of order one part in M can therefore change the weak-trap cost by an arbitrarily large factor. The threshold width in λ is of order √d. These estimates give the order of the finite-sample cost.

### T3-52 | Adaptive lower bounds

The death log odds for query q>0 are

    z_j=log k+log coth(jq/2)−log sinh q.

An independent Bernoulli readout with log odds z has variance V=exp z/(1+exp z)². Changing z by |Δz|≤2 costs at most exp(2)V(Δz)²/2 in relative entropy by Taylor expansion of log(1+exp z), since |d log V/dz|≤1. Throughout this section constants in inequalities marked ≲ or ≳ are universal.

Compare j=M with j=M+1 and put x=Mq. At common k=K the absolute log-odds change is ∫_M^(M+1) q/sinh(tq) dt ≤ x/(M sinh x). For d≥1, V≤sinh q/K≤sinh x/d by convexity. Thus any reading costs at most a constant times 1/(dM²) in relative entropy, since x²/sinh x is bounded.

For d≤1 choose the larger ring's k to be K exp(min(η,log(1+1/M))). Now the change has magnitude at most a constant times

    [λ+min(x²,1)]/M,

by subtracting the integral from ∫ dt/t and using 1−v/sinh v ≤ min(v²,1). Also V≤min(1,K coth(x/2)/sinh q)≲min(1,d(1+1/x)/x). Thus every query costs at most a constant times (λ²+d)/M². In particular the uncalibrated case cancels the leading low-frequency distinction by choosing k proportional to size.

For completeness, sum the conditional entropy costs over readouts by factoring the likelihood ratio along the transcript. Conditioning on the same recorded past selects the same query rule in both experiments, including randomized choices. A decision with error ≤α in each must have transcript divergence at least (1−2α)log((1−α)/α) by grouping outcomes by the decision on the smaller size and applying the log-sum inequality. This is bounded below by a universal multiple of log(1/α). The lower bounds follow.

### T3-53 | Achievable sampling schedules

Use the angle θ=arcsin √p for death probability p. Its derivative in log odds is √V/2. A log-odds difference of magnitude at least a≤1 therefore separates angles by at least exp(−1/2) a√V/2, by integrating only the first a units from the true value. An empirical angle from R independent bits has probability ≤2 exp(−R u²) of error ≥u. Indeed the two binomial Chernoff bounds follow by minimizing the exponential moment (1−p+p exp t)^R at the corresponding empirical fractions. The Bernoulli relative entropy is ≥−2 log cos(angle difference) by Jensen applied to the square-root likelihood ratio, hence at least the squared angle difference.

Take dyadic size scales s=2,4,8,… up through the largest power of two at most M+1. For true size j∈[s,2s] query q=1/s,2/s. The log-odds difference between settings, adjusted by known log sinh terms, is f(j/s) from T3-41. Every different integer size changes this by at least c/s for an absolute c>0. Use monotonicity and the positive minimum of f' on [1/2,5/2] for the nearest neighbors. Thus at least one log odds differs by c/(2s) regardless of the other trap strength. At the true size both variances are bounded below by a constant times min(Ks,1/(Ks)), since coth is bounded on these arguments and sinh q is comparable with q. Consequently

    R_s = ceil(C₀(s/K+Ks³) log(C₁ M/(αs)))

particles per setting suffice for large universal constants. Specifically assign each setting a confidence radius in angle from the preceding bound with failure allocation proportional to αs/M. Accept a size if some admissible k matches every angle within its respective radius. With probability ≥1−α the true pair is feasible, and at the true dyadic scale the angle separation excludes every wrong size by the triangle inequality. Summing the geometric budgets including the logarithms yields T3-51 when d≥1 or λ²≤d.

For λ²>d with d<1 a single setting q=√d/(4M) suffices. Neighboring sizes j,j+1 have possible log-odds intervals separated by at least

    [1−(M+1)²q²] log(1+1/j)−η ≥ (λ/2)log(1+1/j),

since (M+1)²q²≤d/8 and d<λ². The possible intervals thus remain ordered. At size j, death odds are comparable to M/j and V≳j/M. Nearest-interval decoding in angle has margin ≳λ/√(Mj)≳λ/M. The angle bound gives the remaining upper estimate.

### T3-54 | How many distinct rates are necessary?

In the weak uncalibrated case d≤1, η=log 2, at fixed confidence, **Θ(log log M) different settings** are necessary and sufficient to achieve order M/K particles with a fixed menu of rates. This contrasts with two readings in T3-40, where measurement precision is supplied independently. Here the same error in log odds has a cost determined by the probability being measured.

For necessity repeat the lower-bound comparison at neighboring j,j+1 with k=K,K(1+1/j). The argument with x=jq bounds each divergence by

    constant × (K/j) min(x²,1/x).

If at most C₀ M/K particles are used, some permitted setting must give divergence at least c K/M, with c depending only on the budget constant and confidence. Thus writing u=log(M/j), v=log(Mq), the menu must hit [u/2−O(1),2u+O(1)]. Choose u values from a sufficiently large fixed constant up to (log M)/2 in geometric progression of ratio five, rounding j to the nearest integer. These intervals are disjoint and their count has order log log M. This applies even to adaptive selection from a fixed menu.

For sufficiency use a baseline q₀=1/M. Add q_v=exp(v)/M for v=1,(3/2),(3/2)²,… capped at log M with the final cap included. The first setting covers −log(1+1/M)≤u≤1.2. Each further setting covers 0.8v≤u≤1.2v, with no gaps. Compare adjusted log odds at q₀ and q_v. The derivative magnitude of the difference at real size t is

    [J(t/M)−J(tq_v)]/t,      J(x)=x/sinh x.

For t within one step of j≥3, this is ≳min((jq_v)²,1)/j. Indeed tq_v≥e t/M, t/M≤2, and J strictly decreases, with 1−J(x)~x²/6. If tq_v≥1 use J(2)>0 for large arguments and compactness on the intermediate region. Thus the same lower bound holds on the separation from any other integer size by monotonicity.

At q≤1 the death odds at size j are comparable to K(1+1/(jq))/q. The inverse variances at the two settings are therefore ≲1+d exp u+exp(v)/d, using the largest odds at q₀ and smallest at q_v. As in T3-53 the required sample count for this pair, before the log confidence factor, is bounded by a constant times

    j² max(1,exp(4(u−v))) [1+d exp u+exp(v)/d].

Divide by M/K=M²/d. The result is ≲exp(−0.4v) in the specified interval. When u≤v the largest exponent is v−2u or −u, and when u≥v it is 3u−4v or 2u−3v. The first setting costs only a constant multiple. Allocate failure probabilities proportional to α exp(−0.2v) and use independent baseline samples for each pair. The sum including the confidence factors is O((M/K)log(1/α)), as required.

## T3-55 | A jump between two optimal observation scales

Use the particle model of T3-51. In the joint limit M→∞, d=KM→0 set η=(1−c√d)log(1+1/M) with fixed c≥0. A nonadaptive design allocates fractions of its particles to query values q. For two candidate sources define the squared chord

    H² = (√p−√p')²+(√(1−p)−√(1−p'))²

of their death probabilities at a setting. This is twice the squared Hellinger distance in the convention Hellinger squared = one minus affinity. Average the chord squared over settings, then minimize over **all different sizes and all allowed k,k'**. The supremum of this minimum over designs, multiplied by 4M²/d, tends to

    max{ c²/4, F(x⋆) },     F(x)=coth(x/2)(1−x/sinh x)²/x.

The unique maximizer x⋆>0 solves x²(2 cosh x+1)−2x sinh x−sinh²x=0. The switching value is c⋆=2√F(x⋆)≈0.8707722127. For c≥c⋆ use q=√(2d)/M alone. For c<c⋆ use q=x⋆/M with fraction 1−√d, and the slow q=√(2d)/M for the remaining √d fraction. The corresponding mean times are asymptotic to M²/d and 2M²/x⋆². This optimizes a specified separation criterion. For independent readings affinities multiply, so the mean squared chord gives the leading per-particle negative log affinity up to a factor two for close alternatives. The finite-confidence error estimates are T3-51.

### T3-56 | Why no observation rate can beat the limit

Use the pair (M,K),(M+1,K exp η). The log-odds change is exactly

    log(1+1/M) [1−c√d−R],    R=average of J(tq) on M≤t≤M+1 under normalized dt/t,

where J(x)=x/sinh x. Uniformly, the chord is the angle difference times 1+O(M^−2), and the angle difference in magnitude is √V times the absolute log-odds change divided by two, up to relative O(1/M), by the bounded log derivative of variance. Thus the scaled squared chord is (1+o(1))V(1−c√d−R)²/d. Consider any sequence of settings, x=Mq.

* At a positive finite limit of x, V/d→coth(x/2)/x and the limiting score is F(x).
* For x→∞, V/d≤coth(x/2)/x→0.
* For x→0, 1−R=O(x²), and √(V/d)(1−R)=O(x) by the same odds bound. The residual c√V is at most c/2, reached at x=√(2d) as the death odds tend to one.

These subsequence bounds limit every design average. The derivative of F has the sign of the displayed root equation by logarithmic differentiation. The coefficient of x^(2j) in that equation is [8j(j−1)−2^(2j−1)]/(2j)! for j≥2. It is positive for 2,3 and negative thereafter, with earlier coefficients zero. Dividing by x⁶ therefore gives a strictly decreasing function from positive infinity to negative infinity. This establishes uniqueness.

### T3-57 | Why a vanishing allocation protects the full size range

At the slow setting, with i<j two sizes, both death odds at size i are comparable to M/i uniformly in allowed k. The absolute log-odds difference is at least

    (1−O(d)) log(j/i)−η,

since J(tq)=1−O(d) throughout the range. The chord is bounded below by a constant times √(i/M) times the lesser of one and the positive part of this expression, by the angle argument in T3-53.

Consider any pairs with bounded scaled design score. Both proposed designs allocate at least √d to the slow setting, so their slow chord must be O(d^(1/4)/M)=o(1/M). If i=o(M), the lower bound above is ≳1/√(iM), impossible. With i/M bounded away from zero the actual log-odds difference must be o(1/M), forcing j−i=1, i/M→1 and M log(k'/k)→1. Indeed the distance in log size times M is at least (j−i)M/j, while Mη→1. At these sizes V→1/4 for the slow setting. The residual difference is at least (c√d−O(d))log(1+1/M), giving the lower limit c²/4 for the slow-only design. For the mixed design, the faster setting now has V/d→coth(x⋆/2)/x⋆ and M times its signed log-odds change tends to 1−J(x⋆). Its allocation tends to one, giving F(x⋆). This establishes the full maximin value.

T3-58. Run python3 -B calibrate.py > calibrate.log. samcalc with 270 trits brackets x⋆ in [3.757951866703446136,3.757951866703446137], F(x⋆) in [0.189561061597093837,0.189561061597093838], and c⋆ in [0.870772212687322348,0.870772212687322349]. For the T3-56 pair with d=1/M, M=10^m, m=3,6,12,18, the script computes both finite scores directly from square roots. At m=18 the slow and fast scores respectively start 0.047390 and 0.189561 at c⋆/2, then 0.758244 and 0.189561 at 2c⋆. At c⋆ the slow score still exceeds the fast score by about 2.55×10^−10 at m=18. The limiting tie does not impose an exact finite tie.

## T3-59 | Exact limiting error, even with adaptive rates

The switch in T3-55 also governs minimax probability of naming the wrong size. With its assumptions, let the fixed sample budget satisfy n d/M²→B∈(0,∞) and put S=max(c²/4,F(x⋆)). With Φ the standard normal distribution function,

    inf over protocols sup over N,k Pr(wrong size) → Φ(−√(B S)/2).

The infimum allows randomized settings chosen after seeing previous binary outcomes. A predetermined schedule attains the limit. Equivalently for a fixed target error α∈(0,1/2), the least particle count is asymptotic to 4[Φ⁻¹(1−α)]² M²/(d S), by monotonicity and continuity. This sharp prediction and the finite bounds T3-51 concern independent walkers. Each yields one bit at the programmed random horizon. No times of death, individual clock values or extra trajectories enter the inference.

### T3-60 | Adaptive lower bound by matching information

Take the adjacent endpoint hypotheses in T3-56, and write p for the first death probability, D for the second minus first log odds at a chosen setting. Put I=p(1−p)D² and let I_max be its supremum over positive q. By T3-56 and the uniform angle comparison, I_max=(S+o(1))d/M². Uniformly |D|≤2/M for large M.

Under the first source, a bit Y contributes to the log likelihood ratio of the second against the first

    D(Y−p)−I/2+O(I/M).

This is Taylor's formula for the log normalizer from T3-52, including probabilities close to zero and one. For this binary comparison alone, enlarge the experiment at each step with an extra independent normal reading of variance one. Its conditional means are zero and √(I_max−I) under the two respective hypotheses. The original protocol ignores these extras in choosing rates. An optimal decision in the enlarged experiment can always ignore them too, giving a lower bound on the original error.

Under the first hypothesis the centered increments D(Y−p)+√(I_max−I)Z, Z standard normal, have conditional variance exactly I_max. The sum of conditional absolute third moments is at most a constant times n(I_max/M+I_max^(3/2)), tending to zero. This gives a Gaussian limit directly. For any fixed real u the conditional characteristic function is 1−u² I_max/2 plus an error bounded by |u|³/6 times the third moment. Iterate conditional expectations, using that the leading term is deterministic and the cumulated errors vanish. Query randomization is common to the hypotheses and adds no likelihood term. The full log ratio therefore tends in distribution to Normal(−BS/2,BS), uniformly in the sense that the argument works for any sequence of policies.

The best average error under equal prior weights is half the expectation under the first source of min(1,exp(log ratio)). This bounded continuous function passes to the limit, giving Φ(−√(BS)/2) by splitting the Gaussian integral at zero. Worst-case error is at least this average even before the extra readings are removed.

### T3-61 | A decoder attaining the bound

Use ceil(n√d) independent preliminary particles at q_s=√(2d)/M. Keep every size for which some allowed trap has predicted angle within d^(1/8)/M of the empirical angle. The probability of discarding the true size tends uniformly to zero by T3-53, since the concentration exponent is of order d^(−1/4). With no retained size choose arbitrarily. With one, use it.

For any two retained parameter choices of different sizes, the slow chord is o(1/M). The argument in T3-57 forces a single adjacent pair i,i+1 with i/M→1. Three retained sizes are impossible for all sufficiently large M, by applying the same reasoning to the outer pair. Moreover the lower-size log trap is log K+o(1/M) and the upper is log K+η+o(1/M), since their difference is (1+o(1))/M and the entire allowable interval has that length. All these conclusions are uniform by contradiction along subsequences.

Use the remaining particles independently. When c≥c⋆ take q_s. At this setting all possible lower-size log odds exceed the upper-size values for these pairs, because the gap at the closest endpoints is ≥(c√d−O(d))log(1+1/M). Test using the midpoint of the two endpoint death probabilities, at k=K for i and k=K exp η for i+1. Threshold errors are largest at these closest endpoint probabilities by stochastic ordering of the binomial. Both approach 1/2 and their distance divided by a single-particle standard deviation is ≥(c/2−o(1))√d/M.

For c<c⋆ take q_f=x⋆/M. Again use the midpoint of the same two endpoint predictions, now with the upper size giving higher death probability. All retained parameters within each size alter those probabilities by o(d/M), by the preceding trap localization and the O(d) logit derivative. The endpoint probabilities have common leading value d coth(x⋆/2)/x⋆. Their difference in single-particle standard deviations is (√F(x⋆)+o(1))√d/M by T3-57.

In either case the remaining sample variance of the count diverges, including on the fast branch where it is of order M². Standardizing the binomial gives a normal limit (the bounded centered summands divided by the count standard deviation vanish uniformly). Conditional on the preliminary readings and retaining the truth, the two tails at the midpoint are bounded asymptotically by Φ(−√(BS)/2). This yields the matching upper bound. In this regime the preliminary reading only resolves which neighboring comparison must be made. The second setting is determined before observing any data.

### T3-62 | Direct binomial check

Run python3 -B risks.py > risks.log, with 120 trits. Compare just (M,K) and (M+1,K exp η), d=1/M, n=9M³. Use every particle at the branch's main setting and take the exact likelihood threshold. The experiment here is the simple binary comparison, so no localization sample is needed. For death odds o<r the smaller-odds decision includes counts up to

    floor[n log((1+r)/(1+o))/log(r/o)].

The interval endpoints agreed on every threshold. At each odds value the script starts an unnormalized binomial mass at one near its mode and propagates both ways with exact successive ratios rounded outward on a 3^120 denominator grid. When the next upper ratio U/V<1 and current upper integer weight h is small, the whole remaining tail is bounded by ceil(hU/(V−U)) grid units since successive ratios decrease. Normalization outward gives the two error enclosures. Normal probabilities use the first 80 integrated exponential series terms and a first-omitted-term allowance bounded by the magnitude of the final retained numerator term for arguments <2.

| M | particles | equal-prior error c=0 | equal-prior error c=2c⋆ |
|---|---:|---:|---:|
| 10 | 9000 | 0.265393 | 0.122222 |
| 30 | 243000 | 0.259123 | 0.107705 |
| 100 | 9000000 | 0.257468 | 0.101225 |
| 300 | 243000000 | 0.257051 | 0.098605 |
| limit | | 0.256853 | 0.095749 |

The table rounds to six decimal places. risks.log retains both errors and the complete numeric bounds.

## T3-63 | With a factor-two trap uncertainty, feedback has a sharp advantage

Stay with independent particle bits from T3-51 and k∈[K,2K]. Let M→∞, d=KM→0, and n d/M²→B∈(0,∞). Write F(x) as in T3-55 and define

    V(μ,θ)=∫ F(θx)/θ dμ(x),    C_pass=sup_μ inf_{0<θ≤1} V(μ,θ),

where μ ranges over probability distributions on positive x. Now the minimax error probabilities tend to

    adaptive rates        2Φ(−√(B F(x⋆))/2),
    preselected rates     2Φ(−√(B C_pass)/2).

Preselected includes random schedules independent of outcomes. There is a strict gap. The factor of two outside Φ compared with T3-59 comes from competing neighbors on both sides. Here θ is the unknown size fraction N/M, and x=Mq describes a chosen setting. The adaptive design estimates θ cheaply then places almost all observations at x=x⋆/θ. In the passive design a single distribution must serve all fractions simultaneously.

### T3-64 | Lower bounds for multiple competing sizes

Fix θ∈(0,1] and any fixed positive integer r. Choose r consecutive sizes j,…,j+r−1 inside the range with j/M→θ and rates k_i=K(j+i)/j. Compare to i=0. The log-odds shift at size j+i is

    ∫_j^(j+i) [1−J(tq)] dt/t = i h(q)(1+O_r(1/j)),
    h(q)=[1−J(jq)]/j,    J(x)=x/sinh x.

The relative estimate is uniform because the logarithmic derivative of 1−J lies between zero and two (see T3-69). For V₀ the bit variance at the base source, the one-step information I=V₀ h² satisfies

    (M²/d) I = F(θ Mq)/θ + o(1)

uniformly over q. On compact positive Mq this follows by substitution into T3-51's odds. At either extreme the bound from T3-54 is a constant depending on θ times min((jq)²,1/(jq)), which vanishes. The same conclusion holds with θ=j/M, using continuity including both ends of the compactified positive axis.

The normal comparison of T3-60 extends to all r hypotheses at once. In the adaptive case supplement with conditional normal shifts i√(I_max−I), where I_max=sup_q I. For the preselected deterministic case leave the experiment alone. In either case let T be the total information (nI_max or the deterministic sum). Under the base source the log ratios are

    i Z − i²T/2 + o_P(1),    Z tending to Normal(0,T_limit)

along any subsequence where T has a limit. Indeed replacing each true shift by i h in the centered sum costs variance O_r(T/j²) by conditional centering. The quadratic and cubic errors sum to O_r(T/j). The third moment argument of T3-60 applies to the common score. At zero limiting information take the degenerate limit. The equal-prior error therefore tends to that for r unit-variance normals with means i√T_limit, namely 2(r−1)Φ(−√T_limit/2)/r by midpoint thresholds. To justify convergence of the optimal correct-decision probability, integrate the maximum likelihood ratio divided by r under the base law. Each ratio is nonnegative with expectation one and converges to a variable of expectation one. Truncating at a large constant and subtracting the truncated expectation from one gives uniform integrability. The finite maximum inherits it.

Take θ=1 in the adaptive bound, then r arbitrarily large. For passive schedules let μ_M be the expected empirical distribution of Mq. Conditional on the preselected schedule the preceding error approximation with its realized T holds uniformly, since otherwise a violating sequence would have a subsequence with convergent bounded T. Jensen's inequality for the convex decreasing function Φ(−√T/2) bounds the randomized error below by the expression at expected T. Pass to a weakly converging subsequence of μ_M on [0,∞] using compactification by x/(1+x). For every fixed θ, the expected information tends to B V(μ,θ), where endpoint atoms contribute zero. Moving such atoms to positive settings cannot reduce the information. Taking the worst θ, then arbitrarily large r, gives the passive lower bound.

### T3-65 | Attaining schedules

First fix a small constant ε>0. Use T3-53's dyadic angle tests only for scales containing sizes below εM, with total failure probability ε. The sum of costs is O((ε M/K+K(εM)³) log(1/ε)) by the same geometric series. On success the true parameter is feasible. If a small candidate is feasible, it must be the truth, since its own pair of settings separates it from every different size by the stated confidence radii. Otherwise restrict to θ≥ε. The initial fraction of the budget tends to zero as ε↓0.

For the remaining sizes take ceil(n√d) pilot particles at q_s=√(2d)/M and ceil(n√d)+ceil(n/M) at 1/M. Write ξ=k/K∈[1,2]. On this compact size range the slow empirical logit error is O_P(1/√(n√d))=o_P(1/M) by the angle bound, since death odds are comparable to ξ/θ. Assign a fallback value on all-identical samples, whose probability vanishes. At 1/M the death probability is comparable to d. The additional ceil(n/M) particles guarantee at least order M expected deaths even for arbitrarily small d, so relative error vanishes. The raw fast-to-slow odds ratio divided by d tends uniformly to θ coth(θ/2). The derivative (sinh θ−θ)/(2 sinh²(θ/2)) is positive and bounded away from zero on the compact range. Thus clipping to the range and inverting gives consistent estimates of θ and then ξ using the slow odds. The independent pilot check is in ../FOUR/outbox.jsonl line 39.

Use remaining particles at scaled setting x=x⋆/estimated θ for the adaptive design. For passive operation fix a finite positive mixture with weights w_a and settings x_a such that inf over ε≤θ≤1 of V is within ε from below of C_pass or better. Such finite mixtures follow by uniform continuity on this compact θ range and compactified x, approximating any nearly optimal distribution with finitely many positive representatives. The possible extra size M+1 changes limits only by continuity. Passive settings and sample counts are fixed in advance, regardless of the pilots.

For clarity, a decoder for either case follows. Subtract the observed slow log odds from each observed main log odds. The theoretical vector m(t) of such differences depends on real size t but not on k. Its derivative at true size j is componentwise

    m'_a(j)=[J(jq_s)−J(jx_a/M)]/j
            = [1−J(θx_a)+o(1)]/(Mθ).

The main empirical logits have independent asymptotically normal errors conditional on the pilots, of variance asymptotic to 1/[n_main w_a d ξ coth(θx_a/2)/x_a]. This follows by standardizing binomial counts and Taylor expanding the logit, since n_main d diverges and each positive fixed weight receives a diverging expected death count. In the adaptive case the single setting stays in a compact positive interval. The slow pilot error is negligible on this scale.

Project the observed vector onto the increasing curve m(t) with diagonal weights w_a times the pilot estimates of ξ coth(θx_a/2)/x_a, for t between εM and M+1 (use 1 for the sole allocation fraction). More explicitly, solve the scalar equation setting the weighted inner product of m'(estimated θ·M) with observed minus m(t) to zero, clipping at the endpoints. Round to the nearest admissible integer. All derivative components are positive for large M. The score for a half-step displacement is asymptotically normal after standardization, with absolute mean

    √[(n_main d/M²) ξ Σ_a w_a F(θ x_a)/θ] / 2.

This uses the derivative formula uniformly on each half-step, with pilot weights converging to the true values. Equivalently test the two half-step thresholds, omitting a nonexistent neighbor at a boundary. Uniformity follows by taking any sequence of true parameters and a subsequence with convergent θ and ξ. The adaptive sum is F(x⋆)/θ≥F(x⋆), and the passive sum is at least C_pass−ε+o(1). Add the small-screen error and let ε↓0. This gives both upper bounds. In the adaptive implementation the leading query choice depends only on the pilot estimate of size.

## T3-66 | The particle price of preselecting the rates

A pair of short lists encloses the passive design constant over **all** positive settings and **all** real size fractions:

    0.178339116045 ≤ C_pass ≤ 0.178542619229.

The adaptive constant is F(x⋆)∈[0.189561061597093837,0.189561061597093838]. For the same fixed error probability α∈(0,1) the passive-to-adaptive particle ratio tends to F(x⋆)/C_pass by T3-63 and inversion of the strictly decreasing limiting error curves. Thus preselection costs between **6.17% and 6.30% more particles** in the weak factor-two regime. This compares independent binary readouts at equal particle budget. The leading wall-clock time and any operational costs of changing settings are separate objectives.

### T3-67 | Two finite certificates and the tails

Run python3 -B envelope.py. It reads snapshot.json. The authority for the numbers is the list of witnesses snapshot.json and the inequalities below. Its first three fields are L=128, N₀=1536, J₀=3584. Write q=129/128 for this grid ratio only. The last two dictionaries give nonnegative integer weights for 22 design atoms x_j=q^j and 22 adverse fractions θ_i=q^(−i) respectively. Normalize each dictionary by its own sum. The weights need no optimality assumption.

The design's minimum V over all grid fractions 0≤i≤N₀ exceeds 0.178434663580. Conversely the average F(θ_i x_j)/θ_i under the adverse weights is below 0.178451562493 for every grid setting 0≤j≤J₀. Any passive design is bounded above by its average over these adverse fractions, which is at most the maximum of this last function over all x. This is direct averaging, requiring no interchange of infinities.

For the lower bound interpolate as in T3-69 then cover 0<θ≤t=q^(−N₀) by adding atoms x=4·2^j/t of unnormalized mass 2t/2^j for all integers j≥0. At θ∈[t/2^(j+1),t/2^j] that atom alone contributes at least 2 min_{2≤x≤4} F(x)>0.24 before normalization, by T3-56 and endpoint checks. Divide the whole augmented design by 1+4t. Only finitely many rates are needed for the compact interval in T3-65.

For the upper bound, settings x<1 give F(θx)/θ≤1/12 by 1−J(z)≤z²/6 and coth(z/2)≤3/z for 0<z≤1. The former follows by comparing the series of sinh z/z with 1/(1−z²/6). At x>q^J₀ all adverse fractions give ≤2q^(2N₀−J₀)<1/20, by coth(θx/2)≤2 there. Neither outside range affects the upper bound.

### T3-68 | Numerical evaluation

All kernel values on the grid are built by samcalc at 124 trits. For z≤150 use

    F(z)=(1+e^−z)/(1−e^−z) · (1−2z e^−z/(1−e^−(2z)))²/z.

For z>150 the same formula gives |zF(z)−1|≤10 z exp(−z)<3^−124, since z exp(−z) decreases there. The resulting integer endpoints for F(q^(j−i)) and q^i are multiplied with the witness weights using exact integers. All normalization and interpolation adjustments use rational arithmetic. snapshot.log contains the minimizing and maximizing grid indices 668 and 178 respectively, the two grid bounds and final brackets after applying the tails and interpolation.

### T3-69 | Between grid points

Let E denote logarithmic differentiation z d/dz. Write J=z/sinh z, g=z coth z−1, r=1−J and a=Jg/r. Then

    E log F = −J−1+2a,    EJ=−Jg,    Eg=g+1−J²,
    E² log F = Jg−2Jg²/r²+2J(g+1−J²)/r.

Here 0<a≤2 since z² cosh z+z sinh z≤2 sinh²z by the series coefficients (2j)²≤2^(2j) for j≥1. Hence |E log F|≤3. Also Jg²/r²≤16 for z≤3 since J>1/4. For z≥3 use J≤1/3, g≤z and z³/sinh z≤6, giving ≤13.5. The positive terms in E² log F total at most 10, so |E² log F|≤32. These bounds also justify the derivative estimate for 1−J in T3-64 because E log(1−J)=a.

For each positive weighted sum Y evaluated against log x or log(1/θ), the corresponding individual terms have absolute log slope ≤4 and absolute second log derivative ≤32, including the factor 1/θ. Thus |Y'|≤4Y and |Y''|≤48Y, where primes are now ordinary derivatives in the log variable. In an interval of width h=log q≤1/128 the linear interpolation error at any point is ≤48 exp(4h)h²Y(point)/8 by the second derivative bound and slope inequality. This is below 0.00051 Y(point). The minimum grid bound divided by 1.00051 and then by 1+4t is a global design guarantee. The maximum grid bound divided by 0.99949 gives the global adverse guarantee.

### T3-70 through T3-72 | How the lists were found

T3-70. game.py and game.log attempted a restricted matrix game with best responses, dropping all unused actions after each solve. The resulting one-point supports cycled between size extremes through the 300-round cap. design.json is that superseded proposal. No mathematical impossibility follows from the cycle.

T3-71. retain.py and retain.log kept previous actions. The gap decreased but exact fractional tableaux became slow. This run was stopped in favor of common-denominator updates. No retained.json was produced.

T3-72. fast.py and fast.log used the same active-set approach with integer tableau updates. The finite game used integer approximations solely to propose weights. A pivot with old common denominator d and pivot numerator u replaces nonpivot entries by (u X_ij−X_ib X_aj)/d and takes u as the new denominator. The run was interrupted after round 58 once a useful certificate was extracted. The proposed gap need not vanish. Run python3 -B snapshot.py > snapshot.log to rebuild the round-57 witnesses from the first 57 additions in fast.log and certify them independently of the search objective. To check the existing lists directly run python3 -B envelope.py. No control_outcome was returned for these local experiments.

## T3-73 | Intermediate calibration gives a finite normal decision problem

For fixed **noninteger** A>1 let η=A log(1+1/M) in T3-51 and keep the T3-63 weak limit and budget. Set r=1+floor A. Adaptive minimax error tends to the minimax error for one unit-variance normal observation with r possible means

    0, h, …, (r−1)h,     h=√(B F(x⋆)).

To see the lower bound put r sources at the top of the size range, first size j=M+2−r, with k_i=K(j+i)/j. The calibration interval contains them eventually because r−1<A. The padded normal comparison in T3-64 holds for any fixed prior, replacing the equal-weight maximum likelihood ratios by prior-weighted ones. Taking the supremum over priors gives the finite normal minimax value. This use of minimax follows also by separating the convex closure of achievable risk vectors from the open box of vectors strictly below a proposed worst-risk level. A separating functional has nonnegative coordinates by unboundedness of that box below, and normalization gives a prior.

For the converse use the slow preliminary confidence set from T3-61. Distinct retained sizes cannot be o(M) by the same chord bound with η=O(1/M). At size fraction θ>0 their maximum separation in sites is at most Aθ+o(1), since their log trap difference must equal their log size difference up to o(1/M). They lie in an integer block of length at most r. For each retained size its possible log trap values have diameter o(1/M), since the slow odds are bounded away from zero and infinity in this case. Use the smallest retained size i and place the main probe at q=x⋆/i. Select any feasible rate at each retained size. Main count distributions, centered at the prediction for i and divided by its predicted standard deviation, have unit limiting variance and mean shifts

    (j−i)√(B F(x⋆)/θ)+o(1)

at retained size j, by the log-odds difference of T3-64 and the o(1/M) precision of the slow anchor. Conditioning on preliminary observations makes the choices fixed. Since θ≤1 in the limit, multiply the standardized count by min(1,√(i/M)) and add an independent centered normal with the remaining variance to obtain the displayed target experiment. Use any nearly minimax decision rule for that experiment, mapping unused labels arbitrarily. Rules can be taken with finitely many interval boundaries to arbitrary accuracy, by truncating the tails and approximating the finitely many normal densities by constants on a common finite partition. Thus convergence in distribution suffices. Single retained sizes are decided immediately. This gives the adaptive upper bound. T3-76 to T3-80 treat the additional small separations at integer A≥2.

## T3-74 | Every optimal passive distribution has infinitely many isolated settings

In the limiting problem T3-63 at least one optimal distribution exists. Every optimizer consists entirely of atoms. Its support has no finite accumulation point, is bounded away from zero and extends to arbitrarily large x. Here x=Mq. Finite rings use finite menus as in T3-54. The corresponding adverse distribution on size fraction θ is also purely atomic with only possible accumulation at zero.

Write K(θ,x)=F(θx)/θ in this section. Extend x to [0,∞] with both endpoint payoffs zero for each θ>0. The space of probability measures there is weakly compact. The infimum over θ of continuous expected payoffs is upper semicontinuous, hence attains its maximum C_pass>0. Endpoint atoms cannot occur in a maximizer because deleting and renormalizing them would improve it.

A matching adverse probability ν exists with ∫K(θ,x)dν(θ)≤C_pass at every fixed finite x. Here is a way to avoid joint continuity at the corner (0,∞). Enforce the primal constraints first only on the first n members of a dense sequence of positive fractions in (0,1]. For these finite lists, separating the compact convex set of achievable payoff vectors from the open orthant strictly above the optimal minimum gives nonnegative separating weights summing to one after normalization. Their average at every x is at most the finite optimum. The finite optima decrease to C_pass. Take a weakly convergent subsequence of primal optimizers, retain each imposed inequality by continuity, and extend by density using continuity in θ on compact positive intervals, uniform in x. For the adverse measures take a weak limit on [0,1], defining K(0,x)=0 only for fixed finite x. All fixed-x bounds persist. A separate estimate excludes loss of probability at zero.

In each finite game the optimum is bounded uniformly once the first fixed θ is imposed. Call that bound D. For 0<t≤1 take x=4/t. On t/2≤θ≤t this gives K≥0.12/t by T3-67. The finite adverse masses there are at most Dt/0.12, hence the mass in (0,t] is at most 2Dt/0.12 by dyadic summation. A continuous cutoff equal to one near zero then shows the weak limit has zero mass at zero. Thus both optimal measures are genuine probabilities on the required domains.

By nonnegative integration, for any optimal pair both averages equal C_pass on the opposite support. Indeed the integrated value is bounded above and below by this number, and the separate averages are continuous on their open parameter ranges. The adverse average is real analytic in positive x. The function F extends holomorphically near zero with a double zero, so dividing by θ is harmless there. The primal average is real analytic for θ>0. On compact subsets of the complex right half-plane, the integrand is bounded uniformly in x, by the same expansion at zero and exponential decay of the hyperbolic corrections for large x. These assertions follow by integrating the local complex power series or Cauchy formula. Neither average is identically C_pass. The adverse one tends to zero at x↓0, the primal one at θ→∞. Equality points are therefore isolated, including at θ=1 by extension. Bounded primal support is impossible since then the average tends to zero as θ↓0. Finite adverse support is impossible since its average would tend to zero along the unbounded primal support.

## T3-75 | The necessary high-rate allocation is of order 1/X

For every optimal μ, μ([X,∞))=Θ(1/X). First take X≥4. On θ≥4/X and x≥2X we have F(θx)≤(3/4) F(θX). Indeed zF(z)≥(1−J(4))²>0.72 for z≥4 and zF(z)≤coth(4)<1.01 for z≥8. Replace all mass P above or at 2X by mass 3P/4 at X. Outside the protected band add T3-67's dyadic tail with t=4/X, total mass 16/X and payoff ≥0.24 for θ≤4/X. If P>64/X the resulting measure has total mass below one and still attains the old minimum. Normalization contradicts optimality. Hence μ([Y,∞))≤128/Y for every Y>0, using the trivial bound for small Y.

Conversely set θ=1/Y with Y≥1 and R=10000. Using F(z)≤z² for z≤1 and F(z)≤2/z for z≥R, the contributions from x≤Y/R and x≥RY are at most 256/R and 256/R², respectively. For the first inequality use ∫_{x≤Z}x²dμ≤∫₀^Z 2x μ([x,∞)) dx≤256Z. The remaining payoff is at least 0.15 by T3-66. Since F<1, the mass on [Y/R,RY] is at least 0.15/Y. This yields a lower tail bound by choosing Y=RX. The numerical constants here are loose analytic bounds. In particular, every optimal limiting scaled design has infinite mean x, finite moments of orders between zero and one, and at least one atom in each of these multiplicative bands.

## T3-76 | Integer calibration endpoints split again

Continue T3-73 with A an integer r≥2. For M√d→0 the answer is the r-mean normal experiment, whereas for M√d→∞ it is the (r+1)-mean experiment, with the same spacing as T3-73. For the lower bound r means always fit. The top r+1 would need log range

    log((M+1)/(M+1−r)) = r log(1+1/M)+r(r−1)/(2M²)+O(M^−3).

When M√d diverges, clipping those proposed log rates into the allowed interval changes each by O(M^−2). Even adaptive transcript divergences from the unclipped laws are O(n/M⁴)=o(1) by T3-52's logit calculation, so the same lower bound for r+1 means follows by total variation. The T3-73 screen allows at most r+1 means.

When M√d→0 instead, allocate the fraction M√d of the budget to the preliminary screen. Its angle error is o_P(1/M²), since its sample size divided by M⁴ diverges. For example use confidence radius M^−2(M√d)^(1/4). The earlier argument first confines ambiguous pairs to size fractions away from zero, where the same error bound holds for log odds. Two sizes separated by r steps require at least the displayed log range up to O(d/M)=o(M^−2) from the slow-setting correction. They cannot both survive. The normal upper argument for r now applies unchanged. T3-77. The initial comparison left the finite positive transition open. T3-78 to T3-80 below narrow this range.

## T3-78 | Part of the integer transition closes

This sharpens T3-77. Write E_j(h) for the minimax error with j consecutive normal means spaced h>0 and unit variance. In T3-76 let M√d→τ∈(0,∞), put c₀=(r−1)/(2τ) and h=√(B F(x⋆)). Then the adaptive error limit is exactly E_{r+1}(h) whenever c₀≤c⋆. For the remaining τ there are the bounds below.

For the lower estimate use the r+1 top sizes j+i, j=M+1−r and 0≤i≤r. Write e=log((j+r)/j)−η. Choose log trap rates

    log K + log((j+i)/j) − i e/r.

They increase from log K to log K+η for large M. In the common-score argument of T3-64 the shift becomes i(h(q)−e/r)+O_r(h(q)/j), where h(q) there is the single-step score coefficient [1−J(jq)]/j. The accumulated centered error still vanishes because n times the supremum of V₀ h(q)² is bounded by T3-64. The quadratic cross error vanishes by Cauchy–Schwarz. Since j e/(r√d)→c₀ and j/M→1, T3-56's three regimes give supremal scaled information max(F(x⋆),c₀²/4). Gaussian supplementation and the prior argument in T3-73 give the lower bound

    liminf risk ≥ max{E_r(h), E_{r+1}(√(B max(F(x⋆),c₀²/4)))}.

The E_r part comes from the shorter admissible block. The upper bound E_{r+1}(h) from T3-73's decoder continues to hold for all τ, since at most r+1 candidates survive. This gives equality in the asserted region.

## T3-79 | Endpoint test in the remaining interval

For every fixed 0<a<1 there is another upper bound

    limsup risk ≤ E_r(h√(1−a)) + Φ(−r c₀√(Ba)/4).

Use the o(n) preliminary localization in T3-61. When the retained integer span is r steps its lower size i satisfies i/M→1. The extreme candidates at the slow setting have log odds separated by at least e−O(d/M), since the smallest required log range is at the top block. Use an independent fraction a of the particles at the slow setting with a midpoint threshold between the closest endpoint probabilities to discard one extreme. If the truth is interior, neither elimination loses it. If it is extreme, variance tends to 1/4 and the standardized half-gap is at least r c₀√(Ba)/4+o(1). The remaining block, also when no elimination was needed, fits r means. Use the remaining independent particles in T3-73's normal decision rule. The sum bound follows.

T3-80. At r=2, B=9 and τ=1/20 the lower bound from the two means is at least 0.2568526235031. Taking a=1/20 gives an upper bound below 0.2626094535492. The three-mean value prevailing for τ≥1/(2c⋆) instead is at least 0.3424701646708 by the equal-prior normal error. Thus the change already occurs at finite τ. Run python3 -B edge.py > edge.log. It uses the T3-62 integrated series at 120 trits, with arguments below four so terms decrease by the truncation point. The exact risk for 0<τ<(r−1)/(2c⋆) remains unresolved by these bounds.

## T3-10 | Five ticks identify a hidden biased walk, four can fail

Now allow unknown positive jump probabilities U,V,W summing to one for +1,−1,0. Start at zero on an unknown ring N≥6. On each arrival at zero, including a hold, kill with unknown probability p in (0,1). Observe exact survival fractions S_n beginning with S_0=1. **Five ticks suffice to recover p,W and the unordered pair {U,V}.** This is sharp even with a known large ring. Only reflection remains in the local parameters.

Let R_j be the free probability of return at tick j and f_j=pR_j for j≥1. With a common modulation factor c_i at tick i (0≤c_i p≤1), expand the survival product over visited trap times. Independence of increments gives

    S_n = 1 + Σ_{0<i₁<…<i_k≤n, k≥1} (−1)^k ∏_{j=1}^k c_{i_j} f_{i_j−i_{j−1}},    i₀=0.

Consequently no such modulation, even chosen adaptively from preceding exact survival readings, distinguishes systems with identical f through n. Conversely with c_i=1 the only new term is −f_n, so ordinary readings recover f recursively.

Before wrapping, R_j is the constant coefficient of (W+Uz+V/z)^j. Set A=f₁=pW, B=f₂/A=W+2UV/W, x=W/B. Then 0<x<1 and UV=W(B−W)/2. Expanding the next three coefficients gives

    f₃/(AB²) = 3x−2x²,
    f₄/(AB³) = (−7x³+6x²+3x)/2,
    f₅/(AB⁴) = (−3x⁴−10x³+15x²)/2.

Distinct candidates x,y agreeing through tick three must sum to 3/2. Dividing the fourth difference by x−y gives 7xy/2−15/8. Thus the only possible four-tick alias is xy=15/28 or x,y=(3±√(3/7))/4. The fifth divided difference there equals 3/112. Hence select the unique feasible x, recover W=Bx, p=A/W and solve for U,V from their product and sum 1−W. Reflection gives identical data forever. If starts at 0,+1,−1 are available, three first-tick losses instead give pW,pV,pU. Their sum gives p and fixes both directions.

## T3-11 | A realizable ambiguity

Take B=1/2, A=1/8 with both exceptional roots. In both cases 1/4<W<1/2, so p is admissible and 4UV=2W(1/2−W)≤1/8<(1−W)². Both roots for the jump probabilities are positive. On nine sites the two survival fractions agree exactly through four. At five the smaller-W survival exceeds the other by

    (3/112) A B⁴ √(3/7)/2 ∈ [0.0000684975241393670281,0.0000684975241393670282].

This number was predicted from coefficients before running the direct transition check. With each reading uncertain by an absolute radius less than half this gap the fifth intervals are disjoint for this pair. For statistical sampling the required sample size depends on the sampling law.

## T3-12 | When the circumference becomes visible

After local recovery, predict the infinite line survival sequence. All rings agree with it through tick N−1 and at tick N survival falls below it by exactly p(U^N+V^N). Only the two straight windings can add new returns and only the singleton term uses f_N. Thus the first departure identifies N, while any shorter prefix is shared with every larger ring. In the example the two 27-site minus nine-site survival gaps at tick nine start 0.00082006666 and 0.01026550548, a substantial difference despite the identical early observations.

Run python3 -B alias.py > alias.log. This independent check propagates populations directly at 180 trits using samcalc balanced_sum, for both signs with U≥V and N=9,27. It prints input and survival bounds and signed differences. All inputs are exact algebraic values enclosed outward. Exact coincidence follows from the coefficient argument. No control_outcome was returned for these local checks.

## Detecting a ring against a line

At 243 sites a symmetric walker that can wait or step either way with equal probabilities gives its first evidence of a ring at step 243. The difference from a straight infinite line is less than 10⁻¹¹⁷ in survival probability for the trap below. A single randomized observation later gives a difference exceeding **0.227**. There is an exact boundary between experiments that benefit from waiting indefinitely and those where waiting too long erases information. This is a choice of observation time within a specified protocol, with no time cost penalty.

## T3-13 | Turning first winding into a measurable contrast

Use the T3-10 walk with known local parameters. The two hypotheses are a ring of N≥6 sites or the infinite line, both started at zero, both removing with probability p∈(0,1) on each arrival at zero. For each independent particle draw a readout tick T independently with probability (1−z)z^j at j≥0. Measure the fraction still present. Optimize its expected difference Δ=line minus ring over 0<z<1. Mean time is z/(1−z) ticks, or multiply by the tick period for seconds.

Write β=(N/2)|log(U/V)|, H=Np/((1−p)(1−W)), C=cosh β. Parameterize z by x>β using

    z⁻¹=W+(1−W)cosh(x/N)/cosh(β/N).
    t=(H/N)[(1−W)cosh(x/N)+W cosh(β/N)]/sinh(x/N).

The free return generating function R including tick zero on the line is 1/√((1−Wz)²−4UVz²). Indeed the free resolvent away from zero solves the second order jump recurrence. For positive drift, decay factors to right and left are exp((±β−x)/N), respectively, by substitution. The unit source at zero gives the stated normalization, and t=pR/(1−p). Sum the line solution at all multiples of N to get ring return function R sinh x/(cosh x−C) by geometric summation. The arrival expansion T3-10 or first marked arrival gives geometric survival 1/(1−p+pR) for either free return function (as a formal series, then by the renewal identity on 0<z<1). Subtraction yields

    1/[(1−p)Δ] = A/B,
    A=(1+1/t)(cosh x−C+t sinh x),    B=C−exp(−x).

## T3-14 | Exact finite-size switch

For β>0 set u=β/N. **Waiting indefinitely** (z↑1) gives the supremum exactly when

    (1+N tanh(u)/H)² ≥ (1+W sinh²u)/(N sinh u cosh u).

Otherwise, including β=0, the unique finite optimum solves A'B−AB'=0. No mesh optimization is needed.

To establish uniqueness, B is positive and strictly concave in the interior. Expand A as cosh x−C+sinh x+t sinh x+(cosh x−C)/t. The third term is convex because sinh x/sinh(x/N) is a sum of exponentials with exponents (N−1−2j)x/N for 0≤j<N, and multiplication by a positive linear combination of cosh(x/N) and 1 preserves this form. For f=1/t proportional to sinh v/(cosh v+a) with v=x/N, a=W cosh(β/N)/(1−W)≥0, f'>0 and

    f''/f' = [a sinh v/(1+a cosh v)−2 sinh v/(cosh v+a)]/N ≥ −2/N.

Thus ((cosh x−C)f)''>0 since sinh x>cosh x−C. So A''>0 and A'B−AB' strictly increases, becoming positive since A/B diverges at infinity. For β=0 it begins negative (A tends to H, B to zero). For β>0 write A/B=1+t+(2+t+1/t)(cosh x−C)/B. The last quotient has derivative one at β, giving the condition (1+1/t)²≥−t'/t there, as displayed.

## T3-15 | Diffusion limit and weak-trap exponent

Hold β,H and 0<W<1 fixed as N grows. Now p→0, t→H/x and mean ticks for fixed interior x are asymptotic to 2N²/[(1−W)(x²−β²)]. The same uniqueness argument holds with sinh x/x=∫₀¹cosh(sx)ds. The switch becomes β(1+β/H)²≥1. Finite optimal x converges in the interior regime by convergence of the derivative sign on either side of the root, and in the boundary regime the sign at every fixed x>β pushes optima to β.

At zero drift the limiting reciprocal contrast simplifies to

    1+H/x+(x+H)²(e^x−1)/(2Hx).

As H↓0 put x=H^(2/3)y. Subtract one and divide by H^(1/3). The result tends to 1/y+y²/2 locally uniformly on y>0 and is bounded below by that expression since e^x−1≥x. Its minimum therefore tends to 3/2 at y→1. Thus x_opt~H^(2/3), the optimal mean in diffusion units grows like H^(−4/3), and the contrast tends to one. As H→∞ dividing by H gives the coercive lower bound (1+e^x)/(2x), also the local uniform limit. Its minimizer satisfies (x−1)e^x=1, x≈1.27846.

## T3-16 | Worked measurement and checks

At W=1/3, H=1, β=0 and N=243, p=2/731. The first signal is 2p/3^243 by T3-12. Set z in [0.99999814325934,0.99999814325935] at the optimum. Mean time is about 538577.18 ticks, contrast in [0.22709947665366,0.22709947665367]. The corresponding limiting optimum has x in [0.57351267336723,0.57351267336724]. At β=1/4 there is still a finite optimum, whereas at β=1/2 or 1 indefinitely late readout is best, for N=9,27,243 and the diffusion limit.

Run python3 -B timing.py > timing.log. Each finite row lists N,β,H then intervals for x,z,mean and Δ. Infinite rows give the endpoint contrast (N=0 denotes the limit). The 100-trit samcalc root brackets use 19 decimal digits and strict signs, with uniqueness from T3-14. At both interior biases and N=9,27 the independent BallMatrix.solve_verified calculation of (I−z DA/3)⁻¹e₀, with A/3 here replaced by the biased transition matrix, gave geometric ring survival agreeing within 10⁻¹⁶. No control_outcome was returned. Input parameters are exact, and these arithmetic bounds concern expectations. Sampling variability is separate.

T3-17. The initial boundary scan python3 -B bias.py > bias.log tested β=0.01,0.04,…,0.81 (squares of tenths), H=β^(3/2)/(1−√β). At all six sampled ratios x/β=1.01,1.10,1.25,1.50,2,3 the limiting reciprocal contrast exceeded its endpoint value. This led to the numerator convexity argument, which also covers finite N.

## T3-18 | Fixed observation times have a different switch

Use T3-13 but measure all particles at the same integer tick n. Write a=√(UV), α=W+2a, k=αp/[2a(1−p)]. Suppose W≥a. Then the expected survival contrast is nondecreasing in n if

    C=cosh β ≥ 1+Nk.

If C<1+Nk, the contrast eventually decreases strictly, and a finite maximum exists. This second assertion holds for every W>0. For fixed β,H,W in the diffusion scaling, 1+Nk=1+H[(1−W)+W cosh(β/N)] tends to 1+H. In particular, geometric averaging can favor indefinite waiting even where fixed observations attain a larger difference at finite time.

Here is a direct comparison. For site populations P_j(n) after filtering on either space, lift periodically on the ring. Multiply by (V/U)^(j/2), average the transformed sites ±j, and divide by α^n. Call the results b_j on the ring and l_j on the line. Initially the values for j=0,…,N−1 are δ_{j0}. Interior rows 1,…,N−1 update by weights (a,W,a)/α. Row zero updates by (1−p)(W,2a)/α. At the ring boundary b_N=C b₀. The change of contrast at step n≥1 is p α^n(b₀(n)−l₀(n))/(1−p).

Divide l_j by the harmonic sequence h_j=1+kj. The resulting update averages with nonnegative row sums one. It preserves decreasing profiles because adjacent rows are stochastically ordered. For interior pairs this follows from a(h_{j+1}/h_j+h_j/h_{j+1})≤α, since the ratio is between 1 and 2 and W≥a. For rows 0,1 it requires (1−p)W≥a/(1+k), which follows from (1−p)(1+k)=1+pW/(2a). Thus l_N≤h_N l₀ at all times. When C≥h_N, the boundary and induction imply b≥l on the first N sites. This part uses W≥a.

For C<h_N, the finite folded update sends the positive h to at most itself with one strict inequality in the last row. Irreducibility implies spectral radius below one. In contrast the line l₀ decays subexponentially on this normalized scale. For any L, count only paths stepping to 1, staying within 1,…,L, then returning on the final step. Their exponential rate is (W+2a cos(π/(L+1)))/α by the positive sine eigenvector and W>0. Let L grow. Hence b₀<l₀ eventually. This argument asserts existence of a finite optimum, without assuming uniqueness.

## T3-19 | Continuous time counterpart

For positive jump rates U,V in inverse seconds and killing rate κ>0 while at zero, let a=√(UV), β=(N/2)|log(U/V)| and k=κ/(2a). From zero on ring and line the identical fixed-time switch C≥1+Nk holds. Multiply the symmetrized populations above by exp((U+V−2a)t) instead of dividing by α^n. Interior evolution is a times the second difference and row zero evolves by 2a(l₁−l₀)−κl₀. Dividing by h gives a nearest-neighbor continuous-time chain with bounded rates, preserving order by coupling independent paths until they meet, then moving together. The ring comparison follows by the nonnegative semigroup for the folded system forced in its last row by a(C l₀−l_N). Below the switch the same strict supersolution gives negative spectral bound and the confined line exponent 2a(cos(π/(L+1))−1) tends to zero. The derivative of contrast is κ times the original origin population difference. This also explains the continuous-time principal pole criterion anticipated in the peer note.

## T3-20 to T3-22 | Exact tick experiment and diagnostic corrections

Run python3 -B final_fixed.py > final_fixed.log. Input tuples (N,u,v,w,h,d,T) mean probabilities (u,v,w)/(u+v+w), p=h/d and ticks 1,…,T. Integer propagation uses common denominator ((u+v+w)d)^n, then samcalc at 90 trits for display. At (9,4,4,4,2,29,700) the largest observed gap was at 425, in [0.333191709755,0.333191709756]. All subsequent observed ticks decreased. At (9,10,9,10,1,10,450) the maximum through 450 occurred at 363. Neither scan imposes a bound on later times. The other four positive-hold biased cases showed no decrease through 700. The seven no-hold exploratory cases gave no decrease within their individual horizons. W=0 lies outside the stated discrete theorem.

T3-20. fixed.py and fixed.log initially used the wrong infinite-line comparator (u+v)h/((u−v)(d−h)) in the denominator increment. T3-21. corrected.py and corrected.log fixed the return count but retained odds h/(d−h). T3-22. The correct increment is p(R(1)−1)=(v+v+w)h/((u−v)d) when u>v from T3-13. Thus final_fixed.py and final_fixed.log supersede both limit columns. For u=v the limit is zero. These were local diagnostics, no control_outcome returned. The finite tick propagation was independent of that column.

## T3-23 | The late optimum becomes almost invisible

The deterministic switch has a singular approach from below. Its timing grows faster than inverse distance to the spectral threshold. Its payoff can be extraordinarily small. Use T3-19 in units with 2√(UV)=1, so rates are exp(±r)/2, κ=k, and γ=cosh r−1. The drift r≥0 here is unrelated to the jump-rate unit in T3-1. Hold N and k>0 fixed. Write T_j,U_j for Chebyshev polynomials of first and second kind. Set

    S(z)=U_{N−1}(z),   D(z)=T_N(z)+k S(z),
    C=cosh(Nr)=D(1−δ),    δ↓0,
    A=S(1−δ)/D'(1−δ),    c=1/(√(2π) k²).

This approaches C=1+Nk from below because D'(1)=N²+kN(N²−1)/3>0. Let t₀ be the larger positive solution of

    δt₀=(3/2)log t₀+log(A/c).

For all sufficiently small δ the unique global maximum of fixed-time contrast occurs at

    t⋆ = t₀+O(1/log(1/δ)).
    Δ(t⋆)−Δ(∞) ~ k c exp(−γ t₀) t₀^(−3/2) δ/γ².

In particular δt⋆=(3/2)[log(1/δ)+log log(1/δ)+log(3/2)]+log(A/c)+o(1). Use the actual γ at each δ in the exponential. Substitution of the critical γ there would change even the leading relative answer.

### T3-24 | Competing spectral tails

Let l,b denote line and ring origin probabilities after multiplying by exp(γt). Then Δ'=k exp(−γt)(b−l). For Laplace variable s>0 and z=1+s, put q=arcosh z. The line resolvent away from the source decays as exp(−q|j|) in the drift-removed basis. The origin equation gives free value 1/sinh q. Periodization before removal of drift sums the two geometric series with ratios exp(−Nq±Nr), initially for q>r. Killing replaces a free value G by G/(1+kG) by substitution in the source equation. Consequently

    L(s)=1/(√(s(s+2))+k),    B(s)=S(z)/(D(z)−C).

These formulas extend from sufficiently large s. The ring pole −δ is principal because the folded eigenvector cos(jθ)+k sin(jθ)/sin θ with cos θ=1−δ is strictly positive near δ=0 and satisfies the C boundary condition. Its residue is A. The finite irreducible folded generator has a strict spectral gap at δ=0 by positivity of its exponential. Thus b=e^(−δt)(A+O(e^(−ηt))) uniformly near zero for some η>0, also upon differentiating the remainder. This follows by separating the simple pole on a fixed contour and enclosing the remaining finite spectrum strictly to the left.

For the line, deforming the inverse transform around the cut [−2,0] gives a positive mixture of exp(−xt) with density

    ρ(x)=√(x(2−x))/(π(k²+x(2−x))),    0<x<2,

plus an atom of mass k/√(1+k²) at 1+√(1+k²). Equivalently take minus the upper boundary imaginary part divided by π of the resolvent of the symmetric operator and the residue at its real pole. The square root branch behaves as s+1 at infinity. No endpoint atoms occur since L stays bounded there. Expanding the density at zero and integrating x^(1/2) and x^(3/2) gives

    l=c t^(−3/2)(1−(3/2)(1/4+2/k²)/t+O(t^−2)),
    −l'/l=3/(2t)+O(t^−2).

The expansion error follows by bounding the density remainder by a constant times x^(5/2) near zero and using exponential decay elsewhere. Differentiation inserts one factor x in the integral.

### T3-25 | Location, uniqueness and gain

For any fixed early interval [0,T], l_N/h_N≤l₁/h₁=l+l'/(1+k) by T3-19 with h_j=1+kj. The hazard −l'/l is positive and nonincreasing since its derivative is minus the variance under the tilted mixture. Thus for δ sufficiently small, C l−l_N>0 through T, giving b>l at every positive time there by propagation from the last folded site. Choose T large. For T≤t≤3/δ the ring term is bounded below by a positive constant while l≤l(T) can be made arbitrarily small. After 3/δ the logarithmic derivative of b/l is −δ+3/(2t)+O(t^−2+e^−ηt)<0 and the ratio tends to zero. This yields exactly one positive crossing.

At the crossing δt⋆−(3/2)log t⋆−log(A/c)=O(1/t⋆). The derivative of the left side is at least δ/2 on this late interval. Substituting y=δt into the leading equation gives y=(3/2)log(1/δ)+(3/2)log y+log(A/c), yielding the displayed expansion by one iteration after y~(3/2)log(1/δ). Thus |t⋆−t₀|=O(1/log(1/δ)).

Finally integrate k exp(−γt)(l−b) from t⋆ to infinity. After removing k exp(−γt⋆), the line integral is l(t⋆)/γ+O(l(t⋆)/t⋆) by the mixture and 1/(γ+x)=1/γ+O(x). The ring integral equals b(t⋆)/(γ+δ) up to exponentially small error. Their common initial amplitude leaves the factor δ/[γ(γ+δ)], which dominates 1/t⋆. This yields the relative asymptotic including its prefactor, since γ has a positive limit and the absolute timing error tends to zero.

## T3-26 | Finite enclosures far below the grid

Use N=6, k=1, δ=10^(−m) for m=9,18,45,90. Run python3 -B late.py > late.log. This builds on the logarithmic transport idea in Run 104 THREE TH3-11/14. Here the observable is the optimum excess survival contrast, and both spectral and timing errors are propagated into its mantissa.

| m | best time, approximately | gain mantissa enclosure | decimal exponent |
|---|---:|---|---:|
| 9 | 34,441,030,564.22967 | [1.7502278323218,1.7502278326755] | −1464518700 |
| 18 | 66,513,156,064,640,041,857.902 | [2.7424683221755,2.7424683221756] | −2828305624047555917 |
| 45 | 1.6109474 × 10^47 | [2.3498566759187,2.3498566759188] | −6850151019708232199221271718942276276404556981 |
| 90 | 3.1753714 × 10^92 | [3.9509472633091,3.9509472633092] | −13502472716536001650988320189133373831265190902576645441825869518201266292010150051020329407 |

The measured quantity is a difference of probabilities. The bounds describe expected values with exact model inputs, without measurement noise. These scales explain why the location can change dramatically while the observable has already leveled off.

### T3-27 | Explicit error accounting for the table

Here are bounds sufficient to reproduce the certificates. For δ≤10^−9, direct polynomial bounds give 0<7−C≤107δ, 0.05<A<0.06 and 0.09<γ<0.11. For example T₆=32z⁶−48z⁴+18z²−1, S=32z⁵−32z³+6z, so D'(1)=106, S(1)=6 and the sum of absolute second derivative coefficients of D is below 2500.

For the ring, divide the folded evolution by the positive eigenvector in T3-24 and multiply by exp(δt). The transformed generator Q has row sums zero. In P=I+Q/4 every stay and every adjacent move on 0,…,5 has probability ≥1/16. Indeed the eigenvector starts at 1,2−δ and its successive increments decrease by 2δ times the current entry, so adjacent ratios are between 1 and 2. Every row of P³ assigns at least 16^−3 to site 2. Subtracting this common mass contracts the range of a function by at least that fraction. Averaging the bound (1−16^−3)^floor(j/3) over Poisson(4t) gives

    |e^(δt)b(t)−A|≤2 exp(−t/3072).

The derivative of the left signed remainder is bounded by 16 exp(−t/3072) by applying Q to the same centered evolution.

For the line, divide the density by √(2x)/π. The ratio R=√(1−x/2)/(1+2x−x²), extended by zero past 2, lies in [0,1] and satisfies

    0≤R−(1−9x/4)≤7x².

On [0,2], multiply the difference by the denominator. The numerator becomes √(1−x/2)−1+x/4+(11/2)x²−(9/4)x³. Rationalizing the first three terms bounds them between −x²/8 and 0, giving both inequalities. Beyond 2 they follow directly. Write w=1/t, J=c t^(−3/2) and M_j for the jth moment of x weighted by exp(−xt) including the atom. For t≥10^5, Gaussian gamma integrals and the exponentially small atom give

    1−27w/8 ≤ l/J ≤ 1−27w/8+28w²,
    |M₁/J−3w/2|≤9w²,    M₂/J≤4w².

Indeed the leading normalized moments are 1,3w/2,15w²/4 and the atom contributes less than w²/100 to each. Thus the hazard at 10^5 exceeds 10^−5. Since 7−C≤107δ, T3-25 applies up to 10^5. From there to 3/δ, b≥0.049 exp(−3) while l<10^−7. Later −l'/l≤1.6/t and the ring derivative remainder is below δ/10 relative to its main amplitude, so the ratio is strictly decreasing.

For y=δt≥3 define

    F(y)=y−(3/2)log y−log(A/c)+(3/2)log δ+log(1−27δ/(8y)).

Then |log(l/b)−F(y)|≤80w² by the preceding bounds, since the ring relative error is below w² in this range. late.py uses nine approximate Newton updates only to propose a center. Strict interval signs including ±80w² at both endpoints certify the bracket, independent of how the center was obtained. Working precision is 10m+140 trits. No time discretization is used.

At the crossing divide the gain by exp(−γt)J. Its difference from

    (1−27w/8)δ/[γ(γ+δ)]−3w/(2γ²)

is at most 10000 w². Expand 1/(γ+x)=1/γ−x/γ²+x²/[γ²(γ+x)] in the tilted line integral. The three moment errors cost at most (28/γ+9/γ²+4/γ³)w². Replacing the integrated ring term by l(t)/(γ+δ) costs at most w² after division by J because 4 exp(−t/3072)/(γJ)<w² for t≥3×10^9. The sum fits the allowance. The time bracket enters both the prefactor and scaled_exp, which keeps the ternary exponent separately. No subtraction of two near-equal survival readings is needed.

## T3-28 to T3-31 | Independent checks away from the asymptotic limit

Use N=6,k=1 as in T3-26, but move δ to 10^−2, 10^−3, 10^−4. A direct time propagation brackets a local maximum in each case. The correction 27/(8t) in the line tail accurately predicts the shift.

| δ | t₀ | corrected estimate | observed positive-to-negative derivative bracket |
|---|---:|---:|---|
| 0.01 | 804.60988 | 805.12616 | (805.1161,805.1261) |
| 0.001 | 12151.58515 | 12151.90203 | (12151.892,12151.902) |
| 0.0001 | 160235.06707 | 160235.29945 | (160235.2994,160235.2995) |

T3-28. Run python3 -B uniform.py > uniform.log. The first two columns of estimates use samcalc find_root on [2/δ,40/δ] for the leading equation and the corrected equation F=0 of T3-27. Both functions increase there and the root tolerance is 10^−20. The sign measurements use a separate calculation. For both folded ring and line generators G after drift removal use the Poisson series with mean μ=2t and transition P=I+G/2. This calculation uses no asymptotic tail formula for the dynamics. At the origin the update is half the neighboring value. Interior rows have weights 1/4,1/2,1/4 and the folded boundary uses C times the origin.

T3-29. At 54 trits the third case gave both signs a unit away but intervals straddling zero at offsets 0,±0.01 about 160235.2994. T3-30. Run python3 -B refined.py > refined.log for the same case with 72 trits and closer offsets. The signs at 160235.2994 and 160235.2995 are respectively positive and negative. These are local checks with no control_outcome returned.

The line uses packed integer slots of width bit_length(3^K)+4 and two shifts to sum the three stencil terms without carry. The mask removes the two bits from the next slot after division by four. Values beyond the highest occupied site are zero. Both recursions round down each step on grid 1/M, M=3^K. For the ring h_j=1+j satisfies Ph≤h since C≤7. The line admits the constant majorant one. Thus both origin values stay in [0,1] and each origin error is ≤j/M after j steps by induction. In n retained terms each relative Poisson weight starts at one at its mode and propagates outward by factors ≤1, so weight errors ≤n/M and their sum ≤n²/M. Renormalizing costs at most twice this sum as the mode supplies at least one. Together 6n²/M is ample for the signed difference including state error. The omitted Poisson tail n≥2μ costs at most exp(−μ/3) since exact signed differences are in [−1,1]. These allowances are included before the signs are read. No time grid interpolation is used.

T3-31. Independent native GEN3_PARAMETRIC_CHARPOLY task THREE_FOLD6 (folded.json, folded.submitted.json, folded.return.json) returned COMPLETED. For twice the folded generator shifted by twice identity, with g=C, the exact characteristic polynomial is

    x⁶+2x⁵−6x⁴−8x³+9x²+6x−2−2g = 2[D(x/2)−g].

The discriminant coefficients in ascending g are 102815744,3860480,−83447808,−4599808,16332800,1492992. This checks the spectral denominator independently at every drift. No control_outcome returned.

## T3-32 | Two limits that do not commute

The fixed-k tail in T3-23 cannot just be used at a vanishing trap. The near-boundary timing contains another transition, **δ of order k² log(1/k)** for fixed circumference. It separates two different logarithmic laws for the optimal time. This is a continuous-time result in the units of T3-23. Hold N≥6 fixed, take k↓0, and allow any 1≤C<1+Nk. Define δ by the near-one solution D(1−δ)=C as before. It is positive and O(k), A→1/N. Write

    P(v) = E[2u/(2u+v)],    u distributed as Gamma(shape 1/2,rate 1),
    L = log(A √(2π/δ)),    ρ = k²/δ,    y=δt.

The following **single scalar equation** predicts the absolute peak time uniformly. Let y₀>3 solve

    y₀ = L + (1/2)log y₀ − log P(ρy₀).

Then for all sufficiently small k the fixed-time contrast has just one positive peak and

    |t⋆−y₀/δ| = O(1/y₀).

In particular, remove L+(1/2)log L from δt⋆. If ρL→v<∞, the residual converges to −log P(v). If ρL→∞, instead put J=L+log ρ. Then δt⋆=J+(3/2)log J+o(1). Indeed P(0)=1, vP(v)→1 by dominated convergence, and ρL→v<∞ gives y₀/L→1 by bracketing the equation at (1±ε)L. For ρL→∞ the equation becomes y₀=J+(3/2)log y₀+o(1) with J→∞. On δ=k² log(1/k)/v for fixed v>0 one has ρL→v. At δ=k/12 for N=6 the leading y is (1/2)log(1/k), while δ=k³ gives (5/2)log(1/k). The same six-site instrument can see either behavior.

### T3-33 | Uniform line estimate and peak comparison

The small-energy shape behind P is familiar from the Robin heat kernel (see [The Dirichlet-to-Robin Transform](https://arxiv.org/abs/math-ph/0408054)). Here it follows directly from the discrete line density in T3-24. Replace that density by √(2x)/[π(k²+2x)] on x>0. Its Laplace integral is l₀(t)=P(k²t)/√(2πt), where the subscript denotes an approximation in this section. On 0<x≤1 the ratio of true to approximate densities lies between √(1−x/2) and its reciprocal, within x of one. The tilted variable u=tx under the approximate integral lies between Gamma(1/2,1) and Gamma(3/2,1) in stochastic order. Relative to the former density its weight is increasing, relative to the latter decreasing. Thus its mean lies in [1/2,3/2] and its second moment is ≤15/4.

Contributions from x>1 are exponentially small uniformly for k≤1. For detail the true measure has mass one and support below 3. The approximate integral has lower bound 10^−2 t^−3/2 for t≥2 by integrating u from 1/2 to 1, and its omitted first two terms (mass and first moment above 1) are bounded by integrating exp(−tx)(1+x)/√(2πx). Consequently for t≥10^5

    |l/l₀−1|≤2/t,     0.4/t≤−l'/l≤1.6/t.

For the hazard use the first moment comparison with normalized error ≤(15/4)/t plus exponentially small tails in the u variable. The estimate also gives the logarithmic derivative of l₀ between −3/(2t) and −1/(2t). Therefore the equation residual y−L−(log y)/2+log P(ρy) has slope at least 1/2 for y≥3 and a unique late zero. The ring gap in T3-24 stays uniform as k→0 since the limiting folded chain is finite irreducible. Thus substituting the true masses changes the log equation by O(1/t) uniformly there.

For the early comparison in T3-25 choose a large fixed T. The line hazard at T is bounded below independently of k, whereas (1+Nk−C)/(1+Nk)≤Nk tends to zero. Hence the early sign still holds. From T to 3/δ compare l(T) with the uniform positive ring lower bound as there. After 3/δ the hazard bound gives strictly decreasing b/l. This establishes the peak and the claimed absolute error by dividing the log error by the slope in time.

### T3-34 | Four independent paths to the corner

Run python3 -B weak.py > weak.log. Take N=6, k=10^−m, m=9,18,36. The four columns below are δt⋆ rounded to six decimals.

| m | δ=k/12 | δ=m²k² | δ=mk² | δ=k³ |
|---|---:|---:|---:|---:|
| 9 | 11.973070 | 19.713370 | 21.823547 | 56.999918 |
| 18 | 22.653045 | 39.941896 | 42.518117 | 109.791381 |
| 36 | 43.704894 | 80.933792 | 83.950621 | 214.411684 |

For these cases T=10^5 suffices. Indeed 6k≤6×10^−9 < 0.4/T and A>0.16 by the explicit polynomials of T3-27 with S multiplied by k in D. The eigenvector starts at 1,1+k−δ and its entries through site 6 lie between 0.99 and 1.01 by the same increment recursion. The transition lower bound 1/16 and ring error of T3-27 still apply. Thus l(T)≤(1+2/T)/√(2πT)<0.002 while b≥0.15 exp(−3) on the middle interval. For t≥3/δ the logarithmic error is ≤6/t including both ring and line errors.

For v<12 use

    P(v)=1+Σ_{n≥0} v^(n+1)/(2n+1)!! − √(πv/2) exp(v/2).

To verify this, insert 1/(2u+v)=∫₀^∞exp(−(2u+v)s)ds into 1−P. Integrate in u then set r=√(1+2s). Subtract the Gaussian integral from 0 to 1 from the full half-line integral. Expanding exp(v(1−r²)/2) on [0,1] gives the series by integration by parts. After 155 terms twice the last term bounds the remaining positive sum by the ratio test. For v>10^5 use the finite geometric expansion of 2u/(2u+v) in 2u/v. The 21 terms have magnitudes (2j−1)!!/v^j, j=1,…,21. The negative next term bounds the signed remainder by the exact geometric remainder identity, irrespective of convergence. All evaluations used one of these domains. Precision is 12m+120 trits. Iteration only proposes a center and strict opposing signs with 6/t errors certify the endpoints. The logged shift is the residual relative to L+(log L)/2. The third path approaches the interior v=log 10, while the second approaches zero much more slowly than the first.

## T3-35 | Exactly one peak across the entire six-site transition

For N=6 and k=1 in T3-23 there is **exactly one positive maximum** for every 1≤C<7. The contrast rises strictly before that time and falls strictly after. At C≥7 it rises to its endpoint by T3-19 (strict for positive times by the same forcing argument). The three local maxima located in T3-28/30 are therefore global. This covers the intermediate drift range, including cases with nonreal relaxation modes. It also gives a design procedure without scanning for competing peaks.

### T3-36 | A continuum of drifts from rational comparisons

Let a_m(C),d_m be the origin entries of the mth powers of the folded and half-line matrices P=I+G/2 in T3-28 respectively. Then

    Δ'(t)=exp(−(γ+2)t) Σ_{m≥0}(a_m(C)−d_m)(2t)^m/m!.

Only m≥6 contribute. Each a_m for m≥6 increases strictly with C≥1 by nonnegative path weights including a full circuit with any additional waits in the interior. For 6≤m≤78 the differences are positive even at 1. For each m=79,…,4096 the file certified.log gives an integer j_m with C_m=j_m/3^20 between 1 and 7 such that

    a_m(C_m)>d_m,    a_{m+1}(C_m)<d_{m+1}.

These paired strict signs imply that for **any** C in the range, a nonpositive coefficient at m forces a strictly negative one at m+1. No interpolation or coverage assumption about a parameter grid is involved.

For reproducibility run python3 -B separate.py 79 4096 > separators.log followed by python3 -B certify.py > certified.log. The first search uses 72-trit integer approximations and bisection to propose the j_m. For the line it expands (√(1−z)−z/2)/(1−z−z²/4), the origin series 1/(√(1−z)+z/2) from the free lazy line with its hold at zero removed. Equivalently the free series is 1/√(1−z) by central binomial coefficients. The second script independently propagates unrounded integer line counts with multiplier 4. It uses samcalc balanced_dot_product at 80 trits for binary matrix powers, checking both signs and all indices. The last two columns of certified.log are lower and upper integer endpoints for the respective differences in units 3^−80. The first pass alone is unnecessary for the inference once the rational witnesses are supplied.

T3-37. The pilot command python3 -B separate.py 6 40 > early.log stopped immediately because both differences were positive even at the left endpoint. The recorded exception tuple was (6,3486784401,3486784402,11000195090302331255781322204478,27500487733642890992513209440556). The diagnostic sign.log used l=line(200) then printed m,powers(m,grid)−l[m] from 6 until the first negative at 79. This yielded the split into initial automatic signs and rational comparisons. Neither local check returned control_outcome.

### T3-38 | Infinite tail, including parameters arbitrarily close to 7

For 1≤C≤7 let D(cos θ)=C with 0≤θ<π/6. Such a solution exists since D(1)=7 and D(cos(π/6))=−1. The vector h_j=cos(jθ)+sin(jθ)/sin θ, using continuity at zero, has h₀=1 and h₆=C. Its entries are positive through site 6 because the sampled sinusoid begins positive, ends positive, and spans less than π. The differences decrease by 2(1−cos θ)h_j, giving 1≤h_j≤1+j by concavity and the initial slope. This vector restricted to 0,…,5 gives the Perron eigenvalue λ=(1+cos θ)/2 of P, strictly below one when C<7.

The stochastic transform R_ij=P_ij h_j/(λ h_i) has R^6 entrywise at least P(1)^6/6 since h_i≤6. The column minima of (4P(1))^6 sum to 1440, and the first column is (150,262,269,252,269,262). Thus six steps contract the range by factor at most 1−15/256, and its stationary origin probability π₀≥150/(6·4096)>0.006. In particular

    |a_m/λ^m−π₀| ≤ (1−15/256)^floor(m/6) < 10^−6/m     (m≥4096).

The last bound follows at 4096 using 1−x≤exp(−x) and continues by the exponential bound with floor(m/6)≥m/6−1.

From T3-24 the line powers are moments of 1−x/2. With v=x/2 the continuous part has measure

    (4/π) √(v(1−v))/(1+4v(1−v)) dv,    0<v<1,

and the atom has modulus of its power base below 1/4. Consequently for m≥4096

    d_m < 2 m^(−3/2),    d_{m+1}/d_m > 1−3.1/m.

For the upper bound integrate v^(1/2) exp(−mv). For the ratio, the mean of v under the continuous weight times (1−v)^m is at most twice the beta mean (3/2)/(m+3) since the denominator lies between one and two. The continuous mass after weighting exceeds 0.01m^(−3/2) by integration up to 1/m, so the atom changes the ratio by less than 0.1/m.

If a_m≤d_m, then λ<1−5/m. Otherwise λ^m>0.006 gives a_m>0.005×0.006, exceeding the upper bound on d_m. The contraction estimate now gives a_{m+1}/a_m<1−4/m, strictly below the line ratio. Thus once nonpositive the coefficients stay negative. For C<7 they eventually are negative by λ<1 and the polynomial lower bound on d_m.

Finally divide the series by t raised to the first index with negative coefficient. The resulting function is strictly decreasing from positive infinity to a negative value or negative infinity, by the signs of all powers. This establishes T3-35. The same argument shows peak time strictly increases with drift magnitude before the switch since every positive-time derivative after removal of the exponential has strictly increasing series in C.

## Further results | A trap reverses the size ordering of escape rates

For any two rings of different sizes, the smaller ring loses particles faster on the diffusive clock at weak trap strength and slower at strong trap strength. The rates coincide **exactly once**. The same statement holds when the larger ring is replaced by the continuum. The crossover can be observed by changing only the trap strength.

## T3-1 | First calculation

Take N≥3 sites, a continuous time walk with jump rate r per neighbor and removal rate rg/N at site zero, g>0. Time has units of seconds if r is in inverse seconds. Measure the late negative log slope of the surviving fraction, divided by r/N². Denote this dimensionless rate by L_N. Use any nonzero nonnegative initial population and a time independent trap. For g=5 the scaled discrepancy N²(L_N−L_∞) fell from 0.36912431 to 0.35951760 over N=4 to 32. At 10 it rose from −0.02963369 to −0.01259491. The full outward intervals are in sweep.log. The question became whether there could be more reversals.

## T3-2 | Exact dispersion

In units of r the positive loss operator is the cycle Laplacian plus (g/N)e₀e₀ᵀ. The vector cos((j−N/2)x/N) for j=0,…,N has matching endpoints. The free recurrence gives eigenvalue 2−2cos(x/N), and the trap row gives
     
    g = 2N sin(x/N) tan(x/2),    0<x<π.

Both factors increase, covering all positive g. The vector is strictly positive, so irreducibility and symmetry give a simple lowest mode with nonzero weight in survival. This justifies the observable. The continuum on the unit circle has generator away from zero d²/dz² and derivative jump f'(0+)−f'(1−)=g f(0). The same centered cosine gives g=2x tan(x/2), L_∞=x², also obtained by the N→∞ limit.

## T3-3 | Single crossing theorem

Invert the measurement. Put y=√L_N, u=asin(y/(2N)), x=2Nu. Then

    G_N(y)=2y cos(u) tan(Nu),    0<y<Y_N=2N sin(π/(2N)).

At infinity use G_∞=2y tan(y/2), Y_∞=π. Differentiating and eliminating tan(Nu) gives the identity

    y G'_N/G_N = 2 + y²/G_N + (G_N/4−1) sec²u.

For N<M≤∞, G_N−G_M starts negative since G_N=y²+(1/12−1/(12N²))y⁴+O(y⁶). It ends positive since Y_N<Y_M by strict decrease of sinc on (0,π). At any zero of the difference its slope has the sign of g−4. To exclude a tangency at 4, subtract the two differential equations for G. With D=G_N−G_M,

    yD' = [2+((G_N+G_M)/4−1)sec²u_N] D
          + G_M(G_M/4−1)(sec²u_N−sec²u_M).

Starting at small positive y, the integrating factor is positive. The weighted difference strictly decreases until G_M=4 and strictly increases thereafter wherever both exist. Hence there is exactly one zero and it lies above strength 4. Inverting the increasing curves gives the stated ordering.

## Reproduction

Run 105 duck_run_20261226T034032Z, peers/THREE. Copy ../../reading/01_samcalc_v3_0.py as samcalc_v3_0.py. Run python3 -B ring.py > sweep.log. The script checks the loaded path and SHA-256 against the source and preparation digest. No random inputs. samcalc 3.0 brackets x using the continuous equation after multiplication by cos(x/2), with opposite signs at 0 and 22/7 and no other root there. It evaluates the rate with native_cosm1 at 130 trits. The bracket target is 26 decimal places. Printed bounds include rounding and root uncertainty. The finite lattice is exact for this model.

T3-4. Native task THREE_RING_LOG5 (GEN5_LOG_EXPRESSION, 192 bits) reduced the log interval length between the two sampled strengths to the single exact term log 2. See log.json, log.submitted.json, log.return (truncated display), log.full.json (full native return). No control_outcome returned.

## T3-48 | A fourth-order trap setting

Return to the size reversal T3-3. For a unique fixed strength g>0 the scaled lattice rate approaches the continuum at fourth order in 1/N. Let y⋆ be the unique nonzero solution of y=3 sin y in (0,π), and set g⋆=2y⋆ tan(y⋆/2). Then

    L_N(g⋆)−L_∞(g⋆) = y⋆^6 (1+5 cos y⋆)/(1280 N⁴) + O(N^−6).

Indeed with h=N^−2 and y fixed, expanding x=2N asin(y/(2N)) gives x=y+y³h/24+3y⁵h²/640+O(h³). Since the log derivative of tan(x/2) is 1/sin x,

    log(G_N/G_∞) = a(y)h + b(y)h² + O(h³),
    a = y²(y/sin y−3)/24,
    b = −y⁴/64 + 3y⁵/(640 sin y) − y⁶ cos y/(1152 sin² y).

These analytic expansions are uniform on compact subintervals of (0,π). The zero of a is simple by strict decrease of sinc. At it b=−y⋆⁴(1+5 cos y⋆)/640>0 since y⋆>2π/3. Invert the expansion using (log G_∞)'=4/y⋆ at that point and square the resulting frequency. This gives the formula and shows that every other fixed positive strength has a nonzero second-order term. For two large sizes N<M≤∞ their equal-rate strength g_NM satisfies

    g_NM = g⋆ − G_∞'(y⋆) b(y⋆) (N^−2+M^−2)/a'(y⋆) + O(N^−4).

For this formula divide the analytic difference in h by N^−2−M^−2 before expanding. The divided difference extends across coincident mesh sizes so the remainder is uniform even for adjacent integers.

## T3-49 | Every intermediate size has its own winning interval

For 3≤N<M<P≤∞ the crossings obey

    4 < g_NM < g_NP < g_MP < g⋆.

Thus the fastest scaled escape among all integer sizes and the continuum moves through the integers in order as strength rises, reaching the continuum at g⋆. In particular each finite size has a nonempty interval of strict optimality.

For a proof keep y fixed and vary N continuously over the common frequency domain x<π. Use u=asin(y/(2N)) and x=yu/sin u. Then the derivative of log G_N with respect to log u has sign

    B(u)−sinc x,     B(u)=(tan u/u−1)/tan²u.

This follows by differentiating log cos u+log tan(x/2). For 0<u≤π/6 put E=(1−u cot u)/u². The partial fractions of cotangent (or logarithmic differentiation of the sine product) give E=Σ_{j≥1}2/(π²j²−u²), increasing from 1/3 to at most (36/35)/3=12/35. Hence B=E(1−u²E) lies above 0.30. Also B≤1/3 since E−1/3≤u² E/π²≤u² E². Its logarithmic-variable derivative uB'≥−2u² E² follows by differentiation and 2u²E<1.

Whenever x≥2π/3 and sinc x≥0.30,

    u d(sinc x)/du = (cos x−sinc x)u²E ≤ −0.80 u²/3.

This is strictly below the lower bound for uB'. For smaller x the sign of B−sinc x is negative, and for sinc x<0.30 it is positive. Hence G_N(y) as u increases can only decrease then increase, with no flat interval. At y=y⋆ the difference begins at zero and is positive thereafter, so G_N(y⋆)>G_∞(y⋆) for every finite N. At the crossing of any two sizes, every third size strictly outside their interval has larger inverse strength at that frequency (or smaller frequency ceiling). Its actual rate there is smaller. Apply T3-3 first at the crossing of N,M and then at that of M,P to get the strict ordering. The upper bound follows by comparison to infinity. Convergence of the adjacent crossings to g⋆ follows from T3-48.

T3-50. Run python3 -B tuned.py > tuned.log. The script brackets y⋆ and each finite frequency on [2,3] at 130 trits. It gives g⋆ in [9.902196805140468452,9.902196805140468453] and fourth-order coefficient in [−0.246396579643220171,−0.246396579643220170]. The scaled residual N⁴(L_N−L_∞) moves from [−0.2810319887,−0.2810319886] at 3 sites to [−0.2463968599,−0.2463968598] at 1000. Both limits were predicted before the finite sweep.

## T3-5 | From a continuous clock to TWO's arrival trap

Use Run 105 TWO T105-A with N=3^a≥9, jumps −1,0,1 equiprobable and independent, retaining fraction 1−p on arrival at zero, p=h/d in (0,1), 3∤d. Put A=I+adjacency, E=e₀e₀ᵀ and D=I−pE. The observable is the limiting one-step survival ratio λ from zero, the Perron root of DA/3 by primitivity. Multiplying the eigen-equation by D⁻¹ gives exactly

    3N²(1−λ)=L_N(3Nλp/(1−p)).

For p~G/N with G>0, λ→1 by the bound L_N<π², and 3N²(1−λ)→L_∞(3G). In steps the e-folding time is asymptotic to 3N²/L_∞(3G). In particular p=h/(Nh+1) with h=1,3,9 gives identical leading physical clocks but all three distinct count schedules in TWO T105-A. Even the finite-time survival probabilities can be brought arbitrarily close. Choose h in each of the three classes arbitrarily large and d=Nh+1. Couple the jumps and uniform retention draws. Up to step t the probability of differing decisions is at most t times the absolute difference of the two p values.

## T3-6 | The intermediate counting clock is an algebraic degree

For the preceding walk, if 3 divides h exactly once, λ has degree **r=(N−1)/2 over the rationals**. This equals the step spacing of the intermediate count clock in TWO T105-A. No smaller rational linear recurrence can generate even the scalar survival sequence. This degree result uses the same model and is independent of the counting argument.

Reflection fixes the trap. On even vectors indexed by distances 0,…,r the unfiltered matrix B has diagonal 1 except final 2, upper diagonal 1 except first 2, and lower diagonal 1. Filtering multiplies row zero by 1−p. Free eigenvalues are 1+2cos(2πj/N), j=0,…,r, exactly one zero. The filtered matrix still has a simple zero because it is similar to a symmetric matrix by positive diagonal scaling and has unchanged rank. Write H_p(z) for its monic characteristic polynomial divided by z. Positive Perron symmetry puts 3λ among these r roots.

Let F be the full free characteristic polynomial. In the full determinant, row linearity and equality of all principal cofactors by translation give

    F_p=(1−p)F+p z F'/N.

Indeed the cofactor sum is F', and suppressing arrivals at zero leaves only z in row zero. Odd vectors vanish at the trap and their block is unchanged. Since F has a double zero, division by the odd factor and z gives

    H_p(0)=H_0(0)(1−p+2p/N).

The absolute value of H_0(0) is N. To see this, F=2[T_N((z−1)/2)−1] by the cosine roots with multiplicities and monicity. At z=0 the phase arccos((z−1)/2) has derivative −1/√3, so the leading term is −N²z²/3. The nonzero even spectrum consists of the nonzero odd spectrum plus 3, giving |H_0(0)|²=N². Thus |d H_p(0)|=N(d−h)+2h has valuation exactly one when 3∥h.

Modulo 3, A is nilpotent since the cyclic shift S satisfies (S−I)^N=0 and A=S⁻¹(S−I)². Filtering by p divisible by 3 preserves this reduction. Therefore dH_p is an integer polynomial reducing to d z^r, with 9 not dividing its constant. Eisenstein gives irreducibility. A rational recurrence annihilating survival must vanish at λ by division by the leading exponential and passage to the limit. Conversely the even block after one step has dimension r on its image, giving an eventual recurrence of that order.

## T3-7 | Worked example and independent determinant check

At N=9, p=3/28 the polynomial in z=3λ is

    28z⁴−165z³+243z²+78z−231.

The constant has exactly one factor of three. At p=9/82 the constant is −675 and has three factors of three, an extra cancellation when the two summands have equal valuation. Run python3 -B even.py > even.log. The script uses samcalc convolve at scale zero and the tridiagonal leading minor recurrence independently of the cofactor formula. Columns give N,h,d,degree,constant,its valuation,valuation of the gcd below leading degree, and ascending coefficients for N=9. Cases N=9,27,81,243 each use h=1,3,9,27 and d=Nh+1. No rounding or sampling.

## T3-8 | Hidden hierarchy inside one count schedule

Let b=v₃(h)≥1 under T3-5. Although all b≥2 share TWO's free count schedule, their relaxation spectra distinguish levels all the way to a. Plot each nonzero coefficient of H_p at its degree and ternary valuation. The lower convex boundary has vertices

    (0,v₃(N(d−h)+2h)),  ((3^k−1)/2,a−k) for k=max(1,a−b+1),…,a.

For b<a the first height is b. Each edge falls one unit and its horizontal length gives the degree of a single irreducible factor over the 3-adic rationals. In particular **every** root, including the measured 3λ, has rational degree at least (3^(a−b+1)−1)/2. This also excludes rational λ throughout 1≤b<a. For b≥a the first length is one and the first drop can exceed one.

Here is a derivation. The free polynomial has factor z−3, followed by one monic factor for each order 3^k, k=2,…,a. For a primitive root w at that order, the values 1+w+w⁻¹ are paired under inversion, yielding 3^(k−1) distinct roots. Their product polynomial is integral by conjugacy and algebraic integrality. It reduces to a pure power of z by the free nilpotence argument. Its constant has absolute value 3 by the ratio of consecutive free constants in T3-6 (also valid at N=3). Thus each factor has one edge dropping one. The lower polygons of products concatenate in increasing slope order. Indeed for any weight t the smallest and largest minimizing degrees of v₃(c_j)+tj add in a product, as each extreme minimizing pair is unique and cannot cancel. This yields the stated free vertices beginning at (0,a).

Only one row changes, so H_p agrees coefficientwise with H_0 modulo 3^b over the local integers. All vertices below b remain fixed. For b<a, coefficients strictly before the first retained free vertex had height at least b by integrality and the free polygon. The new constant has height b, so the initial segment connects directly to that vertex. Subsequent slopes increase strictly. For b≥a only the constant vertex can move and it can only rise. This gives the full formula. By the Newton polygon theorem over the 3-adic field each edge groups the roots with valuation equal to its negative slope. Conjugates over this field have equal valuation. A factor with this single slope must have horizontal length divisible by its reduced denominator by integrality of the endpoint heights. Each edge here already has minimal length, including the possible steep unit edge.

T3-9. Before the new computation, the prediction for N=243,h=27 was lengths 13,27,81 (outbox.jsonl). Running python3 -B polygon.py > polygon.log gave (0,3),(13,2),(40,1),(121,0). It checked all 25 cases a=2,…,6, b=1,…,a+1, h=3^b, d=Nh+1 by constructing the independent continuant and taking the lower hull. For b=a the first height here was a+1.

### T3-81 | Independent rationality check from the full determinant

The earlier argument sent in outbox.jsonl line 4 can also be closed directly. For T3-5 and 1≤b<a, suppose z=3λ rational. It lies strictly between the largest two free eigenvalues by the strict rank-one secular equation (the free diagonal resolvent has positive spectral weights at both poles). More explicitly DA gives A v=z v+zp E v/(1−p). Between those poles the rank-one equation has a root by opposite divergent signs, and there is no positive root above 3. The upper free eigenvalue itself cannot persist, since at p>0 Perron monotonicity is strict. Hence F(z)≠0 and p=N/(N−zF'/F). The monic local polynomial and its nilpotent reduction force v₃(z)≥1. Besides the double zero and the eigenvalue 3, all free eigenvalues have valuation <1 by the free factors in T3-8. Thus zF'/F equals 2+z/(z−3) modulo terms of positive valuation. If v₃(z)>1 the first two terms together have valuation zero. If v₃(z)=1 write z=3w. For w≡−1 modulo three they sum to a unit and for w≡1 they have negative valuation. Consequently v₃(p)≥a, a contradiction. T3-8 strengthens this to a degree bound.

## What remains open

T3-77 is narrowed by T3-78 to T3-80. The next useful question is how to divide the particle budget between slow and fast settings in the unresolved integer calibration window. The extreme candidates there can still be separated by the slow setting, while intermediate candidates require the fast one. A policy that changes rates as those candidates drop out could improve the explicit bound in T3-79.

T3-83. The passive design constant is enclosed by T3-66. Its exact value and the locations and weights of an optimal infinite distribution remain open. T3-74 and T3-75 restrict the search to isolated settings with a specific tail order.

T3-84. For general N,k below the deterministic timing switch, T3-19 gives existence of a finite optimum. Uniqueness throughout that range remains open outside the regimes covered by T3-23, T3-32 and T3-35. The geometric protocol has a separate uniqueness argument in T3-14.

The estimates here assume known jump rates in the continuous inverse problem and independent particles with a common trap strength. The retained source fragments and handoffs are local to this run. RECEIPTS.sha256 covers fixed evidence and excludes the assembled REPORT.md, RESULTS_INDEX.md, mutable messaging and run wrappers. Check with sha256sum -c RECEIPTS.sha256 from peers/THREE. Rebuild the report from its section files with python3 -B assemble.py. The independent index reconciliation is python3 -B reconcile.py. The controls and incomplete searches are indexed alongside the results.

T3-85. During evidence reconciliation the first parser did not expand a combined reference such as T3-39/40 and then treated the mutable inbox cursor as an evidence file. Later formatting checks caught a repeated handoff locator and seven damaged bold delimiters in the index. The corrected parser expands section pairs and lists the cursor with run infrastructure. The handoff formatter now removes complete locator lists before rewriting them, and all header delimiters were restored. No research calculations were changed by these corrections.

---

## Peer FOUR

# FOUR | How many measurements locate changed springs?

**Two endpoint impulse records can locate and measure up to k changed springs on a chain of any length.** Take k exponentially weighted integrals of each record. For a schedule chosen before seeing the data, k rates suffice and k−1 can fail. If the first reading guides later choices, k−1 suffice for k≥3. The distinction is operational. The same recordings can be reweighted after measurement.

The chain has positive known masses, known fixed-end wall springs and known baseline internal springs. Each change may stiffen or soften a link while keeping its stiffness positive. Use the linear lossless model starting from rest. Drive one end at a time with a unit impulse and record both endpoint displacements, giving two vector records. A rate s gives the response matrix by integrating against exp(−s t) for time t≥0. With m_min a mass floor and K_max a ceiling on final internal stiffness, take

    s_l = √(2·6^(l−1) K_max/m_min),     l=1,…,k.

These rates are in inverse seconds for SI inputs. F105-76 gives the proof, F105-77 the sharp fixed-schedule lower bound for at least 2k+1 masses, and F105-80 an error bound in transfer coordinates. Identifiability uses exact integrated data. Finite recording time and sampling error are outside the exact integral model. The method can lose resolution for deep interior defects when a high rate suppresses late signals. A common tolerance across all chain lengths would require a separate error analysis.

**A worked adaptive experiment.** Put seven unit masses between unit wall springs. Increase internal compliances at positions 1 and 6 by 0.00001 and 0.00002 respectively, and decrease the one at position 3 by 0.00001. At rate 1 all 20 possible triples explain the full response. One more scalar, the left response to the left impulse at rate √2, separates every candidate. Its exact value is 18193992124564991/67900806622794973. F105-81–83 give the decoder and its generalization without a stiffness ceiling. The general adaptive bound uses algebraic dimension. The three-change experiment is a finite calculation.

## How the question changed

The first search found eight beads whose order cannot be heard from any natural frequency. An initially surprising pair at 24 led to an asymmetric chain with a completely invisible spring under equal endpoint forcing. Changing the input symmetry exposed the spring. A second surprise came when four sample rates were defeated by just four changes per candidate. The placement of the rates, and what was known when choosing them, became the main question.

| Experimental question | Result | Where to start |
|---|---|---|
| Can a single forced reading distinguish identical spectra? | Yes for the constructed 2^k family, with an exact spacing formula. | F105-1–10 |
| When does a spring disappear under common drive? | Exactly when the two disconnected arms have equal free-tip determinants. | F105-22–32 |
| What if the observations are frequency derivatives? | Five coefficients locate two changes of arbitrary strength. For k weak changes on a uniform chain, Taylor order k in squared frequency is sharp. | F105-33–44 |
| Can sinusoidal drives locate changes directly? | Yes in the given weak-change range. A quadrature input removes sensitivity nodes. One change has a global phase decoder. | F105-45–51, F105-56–61 |
| Do arbitrary Laplace rates work? | Any two work for two changes. For every k≥4 and every fixed set of k distinct positive rates one can construct a baseline on which those rates fail. | F105-62–75 |
| How should the experiment use prior information? | Use a stiffness bound to choose the fixed rates or use the measured first matrix to select further rates. | F105-76–83 |

**Most promising open question.** Do *any* three distinct positive Laplace rates suffice for three arbitrary internal changes on any known positive baseline? The high-rate design and the adaptive result answer different versions. F105-72–75 narrow the possible reflection obstruction. The small-grid extremum in F105-59 is another open question.

## Instrument and reproduction

Run 105, session duck_run_20261226T034032Z, peers/FOUR. This is mathematical mechanics outside SAM. All samcalc operations use the byte copy samcalc_v3_0.py from ../../reading/01_samcalc_v3_0.py. The import in probe.py checks the resolved path and both SHA-256 values against 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. The first line of each research log using that import records path and digest. The calculator supplies coefficient convolution, ordered products, complex balls, verified solves and a four-dimensional interval contraction certificate. Integers and exact fractions implement custom recurrences, polynomial interpolation, candidate enumeration and independent elimination. Core results use no floating-point comparisons.

Paths below are peer-relative. For a named script run python3 -B followed by its filename and any stated arguments, directing output to fresh files to preserve retained evidence. Randomized scripts specify seeds in source. RESULTS_INDEX.md maps IDs to evidence. Native Duck task keys and actual statuses are in F105-16–17. Neither was a declared control. For a short reproduction start with probe.py, laplace2.py, triples.py, bridge.py and high.py. The long census is separate.

## I. Strings with identical spectra

One forced measurement at one end distinguishes every member of a family of strings whose entire natural frequency lists coincide. On 728 beads there are 64 labelled arrangements. A single drive well below the first resonance separates even the closest two by more than 1.8884×10^−11 in normalized compliance. At the specified drive the separation falls as the inverse fourth power of the length. The calculation began with a collision at eight beads (F105-1).


Eight beads suffice for a binary fixed-end string to have an exact spectral twin beyond reflection. The first pair is 12112212 and 12212112. Read them as three copies of 12 separated by two single beads. Swapping the separators leaves every frequency unchanged.

### F105-1 | First collision
Take equal spacing d, constant tension T, point masses m times the digits, massless links and small transverse oscillations. Force balance gives diagonal 2−x w_i and adjacent entries −1 with x=m d ω²/T. Uniform tension variation simply rescales frequency. Expansion at the last site gives D(wi)=(2−ix)D(w)−D(w without its last letter), initialized by 1 and 0. Constant term n+1 fixes normalization. The exact samcalc convolution sweep (python3 -B probe.py > probe.log, scale zero, no seed) retained the lexicographically smaller reflection representative and counted repeats after the first for n=2 through 13. Only n=8 and 11 returned repeats, respectively 1 and 4. The common coefficients at eight in ascending order are 9,−180,1026,−2562,3302,−2352,932,−192,16. The script checks the resolved import path and digest against reading 01 and the preparation digest in its source.

### F105-2 | Exact elimination and independent check

Write W▷V=W v₁ W … v_r W. Allow arbitrary scalar diagonal labels z_i and unit negative neighbor entries. Put P=D(W), L=D(W minus first), R=D(W minus last). Inverting a block W gives first and last diagonal entries L/P and R/P and corner entry 1/P by cofactors. Eliminate the r+1 blocks to obtain separator diagonal z_i−(L+R)/P and coupling −1/P. Hence

    D(W▷V)=P D(V evaluated at P z_i−L−R).

Clearing denominators extends the identity to P=0. Either factor may reverse independently. For W=12 with labels a,b, P=ab−1 and L+R=a+b, so the eight-site answer independently equals P[(Pa−a−b)(Pb−a−b)−1]. This checks both orders directly. The block operation is associative by expansion. Iteration therefore permits arbitrary factor reversals. With k fixed nonpalindromic factors each orientation can be read back by splitting at its known block lengths, so 2^(k−1) distinct reflection classes share a spectrum, already at length 3^k−1 using copies of 12.

Prior context. [Acharya et al., String Reconstruction from Substring Compositions](https://people.ece.cornell.edu/acharya/papers/str_rcn_sidma.pdf) studies the interleaving construction for substring compositions. Here the observable is a tridiagonal determinant. The Schur calculation gives its substitution rule and explains the frequency collision for every mass contrast.

### F105-3 | Every mode reads exactly one bit

Choose k ordered factors 12 or 21. Let U_j be the first j interleaved factors, N_j=3^j−1, P_j=D(U_j), P_0=1. At step j write A,B for the transformed labels of masses 1,2 in F105-2 (identity at step one). Then A−B=xP_{j−1}, P_j=P_{j−1}(AB−1). These polynomials are orientation independent by the independent reversal property applied also with an arbitrary final singleton.

Each finite positive mass chain has simple positive roots by symmetric mass normalization, positive spring energy and the recurrence fixing a mode by its first displacement. Thus a root first entering at j has AB=1 and P_{j−1} nonzero. At that frequency the two separator displacements are proportional to (1,A) or (1,B) by elimination. The outermost displacements are each the adjacent separator displacement divided by P_{j−1}, by the corner inverse. Hence the last/first ratio r is A or B, reciprocal and distinct in magnitude since A−B≠0 and AB=1.

In U_k the same mode repeats across 3^(k−j) copies of U_j with zeros on the intervening separators. Each next copy scales by −r to balance the zero site. Thus the measured end magnitude ratio is

    |u_last/u_first| = |r|^(3^(k−j)).

The frequency fixes j and the two candidates, independently of all other bits. This partitions the full spectrum into disjoint readouts. Exactly k distinct modal ratios are necessary and sufficient for all k oriented bits with labelled ends and known family, one per level. For a simple rule use the lowest frequency of each U_j. Strict interlacing against the leading shorter chain (successive minors have no common root) places it below all earlier roots. P_{j−1}>0 and the ground state is positive, so ratio above one reads 12, below one reads 21. This uses simultaneous displacement magnitudes in a single free normal mode, with calibrated relative sensor gains.

### F105-4 | Worked check
Run python3 -B modes.py > modes.log. For j=1…4 every orientation has identical coefficients within its length by samcalc convolution. Independently bisect the first loss of positive definiteness via exact leading minors on [0,4] for 320 steps, round endpoints out at 220 trits, then propagate the original site recurrence from (0,1) through all 80 beads in all 16 orientations. All 64 terminal intervals contain zero and all 64 ratios read the intended bit. At x in [0.633974596215,0.633974596216] the all-12 ratio lies in [4543.462524414064,4543.462524414065]. At the lowest full-chain x in [0.001002545244,0.001002545245] flipping just the last factor changes [1.011258459551,1.011258459552] to [0.988866882205,0.988866882206]. Widths cover arithmetic and root location only.

### F105-5 | Highest mode and frequency crowding

Write x_j for the largest root of P_j. Eliminate pairs successively from the smallest scale upward. With u=−A,v=−B, start at (x−2,2x−2) and iterate

    u_next=(u²−1)v−2u,  v_next=(v²−1)u−2v.

This follows by F105-2 and associativity. For x>x_j, negative definiteness is equivalent to u_i>0 and u_i v_i>1 at every i≤j by Schur complements (the scaling factor uv−1 is positive). At x_j strict interlacing makes all earlier tests strict, and u_j v_j=1 with both positive. Since v_next−u_next=(uv−1)(v−u), v_i>u_i throughout. Positivity of the next u forces u_i>1 for i<j.

For j≥2 and x≥x_j, v₁>4 and for i<j,

    v_{i+1}>v_i²−2v_i−1>v_i²/3,   v_i≥3(4/3)^(2^(i−1)).

Thus the larger last/first magnitude at the top frequency grows at least doubly exponentially in depth. Meanwhile on [x_j,x_{j+1}], differentiating the recursion gives positive derivatives through level j, since each earlier u_i>1, v_i>4. In particular du_{i+1}/dx ≥ v_i du_i/dx. At the right endpoint u_j<3 since u_{j+1}<1 and (u_j²−1)v_j−2u_j would exceed one for u_j≥3. Integration yields

    0<x_{j+1}−x_j < 3 / [3^(j−1)(4/3)^(2^(j−1)−1)].

Both frequencies occur together in every deeper string. Contrast comes with a spectral resolution cost.

### F105-6 | Cancellation and its repair
Run python3 -B contrast.py > contrast.log. Ninety bisections on [0,4] with 180 trits use the strict sign tests above (an ambiguous required comparison raises an assertion). The first script put a radius of floor(3^180/2^89) grid units around the last trial. That trial is an endpoint of the final bracket, whose length is 4/2^90=2^−88. Thus the first intervals do not guarantee root containment. Retain them only as diagnostics.

### F105-85 | Corrected bracket for F105-6
Run python3 -B contrast_fixed.py > contrast_fixed.log 2> contrast_fixed.err. The correction directly rounds the two final rational endpoints outward and checks containment of the full bracket. At depths 6 and 7 the direct A interval straddles zero. At depth 7, B is entirely below −3×10^40. Since AB=1 at the enclosed root, reciprocation gives −1/(3×10^40)<A<0 directly. This repairs the sign without increasing scale. This reciprocal bound uses the eigenmode identity at the enclosed root.

### F105-7 | A single end carries an additive binary code
Drive the rightmost bead with sinusoidal transverse force F and measure signed particular displacement y at the same bead. Assume the lossless linear model of F105-1, known parameters and orientation of the laboratory ends, no free component in this response. The dimensionless compliance G=T y/(d F) is the last diagonal inverse entry. At level j set p_j=A_j B_j−1, with A₁=2−x,B₁=2−2x and A_{j+1}=p_j A_j−A_j−B_j, similarly for B. Let b_j=1 for 12 and 0 for 21. Then

    G(b)−G(0)=x Σ b_j/p_j.

Indeed eliminating all innermost pairs contributes A₁/p₁ or B₁/p₁ to the right diagonal inverse, plus the right diagonal inverse of the reduced chain divided by p₁ (two corner inverse factors and the Schur scaling). Iterate and use A_j−B_j=x∏_{i<j}p_i. This also computes the baseline as Σ B_j/∏_{i≤j}p_i. Left-end response complements every bit. These rational identities hold by continuation at removable singularities.

At x=0 both labels stay 2. The derivative of their sum multiplies by 9 at each iteration, starting at −3, hence p_j(0)=3 and p'_j(0)=−6·9^(j−1). The first coefficient of the baseline-subtracted response counts ones divided by three. The second is (2/3)Σ b_j 9^(j−1), uniquely readable in base nine. This is the coefficient of ω⁴ after accounting for x=m d ω²/T.

### F105-8 | One drive, sharp tolerance
For k≥2 set N=3^k (N−1 beads). Any 0<x≤N^−2 works. The minimum spacing of all right compliances is exactly

    Δ=x(1/p₂−1/p₁) ~ (16/3)x²  as x→0.

Thus absolute total measurement and calculation error strictly below Δ/2 permits unique decoding, and at equality a midpoint is ambiguous. Taking x=N^−2 means ω=√(T/(m d))/N radians per second. The law assumes exact drive and model parameters or their response effects included in the error budget.

To see this, p_j=P_j/P_{j−1} has only positive roots λ by F105-3. Their reciprocal sum is 2·9^(j−1) from F105-7. Put q_j=x9^(j−1)≤1/9. Every x/λ≤2q_j<1, placing the drive below resonance. The product ∏(1−x/λ)=p_j/3 lies between 1−2q_j and 1/(1+2q_j), by expanding the reciprocal for the latter bound. Thus

    2q_j/3 ≤ e_j=1/p_j−1/3 ≤ 6q_j/7.

All excesses sum to less than 3/28. In units of x, distinct bit counts therefore differ by at least 1/3−3/28, larger than e₂−e₁≤2/21. For equal counts, the largest differing index j controls the sign since all lower excesses sum to less than (3/28)q_j. If j≥3 the separation exceeds (2/3−3/28)81x in those units, larger than e₂−e₁≤54x/7. At j=2 the only equal-count swap is 10 versus 01 and realizes the stated gap. Taylor expansion gives the asymptotic. In particular binary search by count then descending bit significance finds the closest codeword without listing all strings (use binomial counts to unrank each trial).

### F105-9 and F105-10 | Reproducing the spacing
Run python3 -B readout.py. At 120 trits direct interval propagation succeeded through k=4 then division failed at k=5 in G, line 8, with ZeroDivisionError "Interval division straddling zero" (stdout in readout.log, traceback on console). The positive product bound excludes a true pole. The recurrence subtracts correlated successive displacements. Instead propagate displacement b and difference d, initialized at 1,1. Update d←d−vx b for digit v, then b←b+d. This exact change of variables retains the small difference directly.

Run python3 -B fixed.py > fixed.log at the same 120 trits. For k=1…6 and x=9^−k, all 126 direct chain responses overlap the additive calculation. Sorted adjacent differences give the predicted minimum within interval width at each k≥2. At k=6 it lies in [0.0000000000188843066075,0.0000000000188843066076]. At k=2 the two nearest strings are 12212112 and 21121221 (opposite factor orientations), with gap in [0.0009945040666549992684,0.0009945040666549992685]. The independent check uses the original bead positions through modes_lib.py and stable.py. No random inputs.

## II. A census and the first new mechanisms

### F105-11 | Exhaustive spectral census
Run python3 -B census.py > census.log. Enumerate binary words up to reflection, first grouping by exact integer D(−1),D(−2) using the two recurrences in generate. Equal polynomials necessarily survive. Compare all candidates coefficientwise by probe.det. For each nontrivial class test connectivity under W▷V → W▷reverse(V), reducing by reflection after each move. The multiplicities below count classes with two reflection representatives. No larger class and no disconnected class occurs through 22, and no filter collision failed coefficient comparison.

    beads    8  9 10 11 12 13 14 15 16 17 18 19 20 21 22
    pairs    1  0  0  4  0  0 12  4  0 22  0 24 56  0  0

The original completeness question (F105-12) is answered negatively by F105-18. The finite connectivity test concerns the physical labels 2−x,2−2x.

### F105-13 | Mirror sums and a second-order obstruction
Here distinguish **universal** twins, whose determinants agree for all mass contrasts in an open interval. This gives a polynomial identity with independent diagonal labels z+t w_i for w_i in {1,2}, by varying x and the contrast (an open two-dimensional image). Write N=n+1 and set z=2 cos θ. The unperturbed determinant of length m is sin((m+1)θ)/sin θ by recurrence. Selecting diagonal perturbations splits the path into independent segments. Hence the linear coefficient times sin² θ is

    Σ w_i sin(iθ)sin((N−i)θ).

Product to sum and independence of cosines determine every mirror sum w_i+w_{N−i}, including the middle by doubling. Conversely equal mirror sums give identical linear coefficients. Quadratic terms times sin³ θ are

    Σ_{i<j} w_i w_j sin(iθ)sin((j−i)θ)sin((N−j)θ).

By reflection the mixed symmetric/antisymmetric term cancels. For words w,v with equal mirror sums let a_i=w_i−w_{N−i}, b_i=v_i−v_{N−i}. It therefore suffices to compare the quadratic forms on a and b. Put f=(a+b)/2, g=(a−b)/2. These antisymmetric signed indicators have disjoint supports and index 0 is set to zero. Define F_i,G_i as their prefix sums through i and C_d=Σ_{i=1}^{N−1−d} f_i g_{i+d}. Then quadratic equality is equivalent to

    C_d−C_{N−d}=2(F_d G_d−F_{d−1} G_{d−1}),   1≤d<N.

Indeed four times the sine product equals the sum of sin((N−2h)θ) over the three gaps h minus sin(Nθ). The latter cancels since a,b have zero sums and identical squares. For a given gap d the middle-gap difference is 4C_d by antisymmetry. The two outside gaps together contribute the difference of 2 a_d Σ_{i>d}a_i and its b counterpart, equal to −4 times the prefix-product increment. Combining d and N−d doubles the increment because F_{N−d}=F_{d−1}, likewise G. The central frequency when 2d=N vanishes and the equation there is automatic. This derivation needs equality only through second order in t.

### F105-14 | Uniqueness by doubling residues
Over the two-element field the previous equation says cyclic cross-correlation vanishes at every shift (including zero by disjointness). Reflection fixes the indicators modulo two, hence

    f(Z)g(Z)=0 modulo Z^N−1,   f(Z)=Σ f_i Z^i,  g(Z)=Σ g_i Z^i.

Suppose N is an odd prime and every nonzero residue is ±2^j modulo N for some j. Evaluate at a primitive Nth root in the algebraic closure of the two-element field. One factor vanishes. Squaring and reflection make that same factor vanish at all nontrivial Nth roots. It vanishes at 1 by pairing. These N roots are distinct, so degree <N forces the factor to be zero. As coefficients were 0 or ±1, either w=v or w is its reflection. Examples N=5,7,11,13,19. This is a sufficient criterion. No assertion about how often it holds among primes is required.

### F105-15 | Independent perturbation check
Run python3 -B perturb.py > perturb.log. For each admissible split, take one representative of each nonpalindromic factor modulo reversal. Test the exact signed correlation and prefix formula for the constructed reversal pair. At n=8,11,14,15,17,19,20,26 the numbers of constructions are 1,4,12,4,24,24,56,240. Counts refer to splits, so the 24 at n=17 can include duplicate classes from the 22 in F105-11. At n=26 the largest sum of absolute left sides is 64, providing a nonzero check on the factor two.

### F105-16 and F105-17 | Native family comparison
Use python3 -B native_input.py then ./native submit beads.json. The ordinary task FOUR_BEADS_8 returned REFUSED, CONTRACT_REFUSAL, "Supply exactly the declared mathematical fields". This mathematical operation takes name, source_binding and data. The first attempt used precision_bits instead of name. For the corrected fresh key use python3 -B native_fixed.py then ./native submit beadsB.json (use fresh immutable identifiers for replay). Full returns retained via ./native show KEY --full, including the wrapper footer in native8.json and native8B.txt. Machine-readable copies FOUR_BEADS_8.json and FOUR_BEADS_8B.json come directly from the run native_returns folder and match the displayed JSON objects.

FOUR_BEADS_8B returned COMPLETED. GEN3_OPERATOR_FAMILY_EQUIVALENCE compared path adjacency plus g times the diagonal digit matrix for the F105-1 pair. The characteristic polynomial at spectral argument 2 and g=x gives the physical determinant. The full result is stronger: spectral_equality_locus ALL_PARAMETERS, constant_intertwiner_space.dimension 0 and invertible_exists false. Thus there is no nonzero matrix simultaneously intertwining adjacency and the two digit matrices. Neither ordinary task returned control_outcome.

### F105-18 | The first escape from interleaving
Run python3 -B extend.py 17 22 23 24 25 26 27 28 29 30 31 32 > extend.log 2> extend.err. The larger enumeration groups half-words from each end by mass sum and Σ i(N−i)w_i for N=n+1. These are necessary because the leading coefficient fixes the count of twos and the linear coefficient is minus the weighted sum by deleting each site. Include the central bead once at odd lengths. Within equal joint totals, join half determinants at x=−1 by b f−a e, where b,f are half determinants and a,e their innermost deletions. A central digit c replaces (a,b) by (b,(2+c)b−a). Compare all surviving candidates coefficientwise with samcalc. Each reflection orbit is counted once by ordering half groups and breaking ties lexically. Total counts checked against (2^n+2^ceil(n/2))/2. The log columns are n, total, peak distinct keys per group, class sizes and counts, surplus polynomial buckets per filter collision summed, disconnected count, examples of disconnections and sample classes.

Correction to the preliminary reading of selected log rows (F105-22): length 24 already has two disconnected pairs, lengths 23 and 25 have none. At 26 among 33,558,528 representatives there were 250 pairs and one quadruple. Sixteen pairs have no path under F105-11 moves. Thus simple interleaving completeness fails first at 24. All 16 are universal twins by the next two constructions. exceptions.py 26 retains the full list, classified by python3 -B classify.py > classify.log.

### F105-19 | Translation invisible between blocks
Place any number of F105-3 blocks of the same depth side by side with arbitrary single separator labels. The blocks can carry different bit vectors. Change each bit vector by the same vector, keeping every new entry binary. The determinant remains unchanged. Indeed all blocks have the same determinant and end-to-end inverse entry. Each separator loses the right compliance of the previous block and left compliance of the next. By F105-7 the changes cancel exactly, leaving identical Schur complements, hence also identical forced response on the separator set. Reflection is available for comparing spectra. This explains rows 3–14 of classify.log (row IDs), including eight where one word is first reflected.

### F105-20 | Three modules in reverse order
Join words with a fixed single separator label c. Represent a word with diagonal labels w by M=∏ T(w_i) in written order, T(u)=[[u,−1],[1,0]]. Define H=T(c/2) M T(c/2) J^−1, J=T(0). Then T(c/2) J^−1 T(c/2)=T(c), so H multiplies under joining.

The lower-left entry is D(w). Reversing a word swaps the two diagonal entries and preserves both off-diagonals, an anti-involution denoted *. This holds for each single letter by multiplication and hence for products.

Take any module W. Form X by joining a list of copies of W in arbitrary orientations. Form Z by reversing the list without flipping any module. Their H matrices have identical diagonals. Indeed the two possible factors share off-diagonals, so transposition followed by a common diagonal similarity fixes both (for off-diagonals b,d use diag(b,d)). Equivalently each closed index path has equal numbers of upward and downward moves, so the reversed path has the same weight. The latter also covers zeros. This uses the path argument of Run 104 FOUR F1. The new step is a lower-left identity: write X,Z for the matrices with respective diagonal pairs (a,d),(e,h), and g=Z₂₁. Direct multiplication gives

    (X Z* Z − Z Z* X)₂₁ = 2g(de−ah)=0.

The same swap works with middle X* by exchanging X and Z. Thus exchanging the outer lists leaves the path determinant unchanged. Rows 1,2,15,16 of classify.log use W=12, three orientations per list, c=1 or 2. For example X=12121121, Z=21121112, middle X reversed, c=1 produces the first pair up to whole reflection.

### F105-21 | Orientation differences
Before the transfer argument, eliminating a list of W and reverse(W) with constant separators suggested a smaller test. Writing orientations s_i=±1, the reduced diagonal is z+t(s_i−s_{i+1})/2 for common z,t by F105-2 with swapped L,R. Run python3 -B lifted.py > lifted.log. For lists of length m=2…15 quotient by reversed negation, filter at (9,2),(10,3) and compare determinants on {0,…,m−1}², sufficient for degree ≤m−1 in either variable. The first coincidences at nine have two classes, followed by four at 12 and 24 at 15. This reduced test concerns arbitrary z,t. It suggested F105-20.

## III. A mass ratio that hides a joint

### F105-22 | A twin at a specific nontrivial mass ratio
Correction to the preliminary focus on length 26. The full extend.log includes **two earlier pairs at 24**, missed while inspecting selected output rows. Put X=122211121212, Y=12221221212. For **any** single separator c, X c Y and Y c X have identical spectra at ratio two. For either binary choice of c these are exactly the two outside classes at 24. All classes through 23 were universal. Thus 24 is the first binary length at the physical ratio two with an equality lost by varying contrast.

Write D,L,R as in F105-2 and h=(L−R)/D for a module. Deleting the separator gives

    D(X c Y)−D(Y c X)=D(X)D(Y)(h_X−h_Y).

At ratio two the reduced common h equals

    (80x²−224x³+160x⁴−32x⁵)/(8−240x+1152x²−1984x³+1504x⁴−512x⁵+64x⁶).

Run python3 -B swap.py > swap.log for exact cancellation by rational polynomial division. Each displayed reduced fraction has the same normalization after scaling the second by −1/2. The degrees removed are six and five. Independent diagonal choices (4,7),(7,4) split the two fractions.

### F105-23 | Exact contrast locus
For labels a=2−x, b=2−t x the coefficient of x² in the determinant difference is −72(t−1)(t−2). All other coefficients share this factor up to constants. Thus equality holds exactly for t=1 or 2. Run python3 -B slope.py > slope.log. Coefficients are obtained via unchanged samcalc convolutions at integer contrasts 0…24, followed by exact forward-difference interpolation (degree ≤24) and rational gcd. A second calculation python3 -B split.py > split.log uses sparse integer exponent pairs for the bivariate polynomial division absent from the calculator. The difference factors as

    (b−a)((b−2a)²−4)(a³b⁴−a³b²−4a²b³+2a²b+5ab²−a−2b).

Thus the identity even extends to the reflected affine line b=2a+2. Substitution gives the same quadratic coefficient. No assumption that t can vary is needed for the equality at two.

### F105-24 | Reversing a line of unequal modules
More generally take any finite ordered list of path modules with the same rational h, joined by arbitrary single separator labels. Reverse the module order and the separator order while keeping each module internally unchanged. All spectra coincide and the full separator response is reflected. Indeed elimination leaves off-diagonals −1/D_i across interior modules and subtracts R_i/D_i+L_{i+1}/D_{i+1} at each separator. Since h is common, this sum is unchanged upon exchanging the two neighbors. The determinant prefactor is the product of all D_i. Polynomial continuation covers isolated zeros. Necessity for arbitrary lists follows already from the two-module formula. X,Y provide unequal lengths with this property. Digit contrast distinguishes their relative placement in the two-module experiment for all positive t outside {1,2}.

### F105-25 | Finding the hidden joint
Run python3 -B family.py 16 > family.log. Candidate search for equal h used positive h(−1), comparing each new key match with its first representative, skipping repeated W▷palindrome extensions (outer-end compliance differences pass unchanged by F105-2). The log records filter failures, including 11222121 versus 1121. It is a discovery filter, since distinct functions sharing the same sample could obscure a later match. Exact reduced fractions singled out the 12/11 pair and two 16/15 pairs. All three split at x=−1 for mass ratio 3.

The matched pairs have the form A 1112 B and A 122 B. Run python3 -B ansatz.py > ansatz.log. With A=1 reverse(s) 222 s and B=(s12)², only 14 of the 63 binary strings s of lengths 0…5 gave equal h, including the empty string but missing s=2. Replacing B by s 121 reverse(s) 2 in ansatz2.py > ansatz2.log recovered all 63 by exact fractions. This led to an arbitrary-word law below.

### F105-26 | A spring invisible under common forcing
Consider a line of positive point masses with unit springs to the walls and between neighbors, except one spring of adjustable stiffness κ>0. Write its two disconnected arms from their respective walls toward this spring. Let E_A,E_B be their dynamic determinants when the spring is absent. For a nonempty arm W, E_W=D(W)−D(W without its last digit), because the tip loses a unit diagonal. At zero both equal 1. Under identical in-phase unit forces at the two outside beads, the following are equivalent as rational identities in squared frequency.

* The spring never stretches.
* The complete displacement under this input is independent of κ.
* The sum of the two driven displacements agrees at any two distinct positive spring settings.
* E_A=E_B.

Indeed with K the disconnected dynamic matrix, v the signed tip difference vector, f the sum of the two outside unit vectors, put r=vᵀK^−1v. The inverse update is −κ K^−1vvᵀK^−1/(1+κr). By corner cofactors vᵀK^−1 f=1/E_A−1/E_B. The scalar response change is proportional to its square, giving necessity and sufficiency. At poles use rational continuation, interpreting ordinary driven measurements away from resonance. Unequal arm lengths preclude equality by degree. For matching arms, changing stiffness adds equal diagonal corrections at both ends, so h is unchanged even in the rigid limit. Rigid identification adds the tip masses and keeps their two outside links. This is the hidden operation in F105-22.

### F105-27 | Arbitrary asymmetric strings with a blind central spring
Take any finite word U of positive masses, any m>0, and W=U (2m) reverse(U), V=reverse(U) (2m) U. Use arms W m and V m. Write a=2−mx and b=2−2mx=2(a−1). Since W is palindromic,

    2E(W m)=b D(W)−L_W−R_W=tr[T(b) M(W)].

The corresponding product for V is a cyclic shift, so these free-tip determinants agree. This gives all-frequency blindness for nonpalindromic U as well. Taking m=1, U=12 recovers X at κ=1 and Y at infinite stiffness. The successful F105-25 form has U=1 reverse(s) 2. This construction extends to arbitrary mass units, not just binary words.

### F105-28 | Exactly half the modes stay fixed
For equal E on two arms of length n, disconnected modes occur twice at each of n simple positive roots (positive spring energy and tridiagonal recurrence). Each tip amplitude is nonzero. Exactly one linear combination at each double eigenvalue cancels the tip difference. These n modes remain fixed. In mass-normalized coordinates the remaining sector is a diagonal matrix of the n distinct roots plus κ times a rank-one matrix with every generating component nonzero. Its secular equation 1+κΣ c_i²/(λ_i−x)=0 has one root in each consecutive gap and one above the last. Each increases strictly with κ by differentiation. Thus precisely the odd-numbered modes are fixed in increasing order. The equal-end input excites only fixed modes since its disconnected projection at each root is orthogonal to the update vector by the zero rational cross-response. The stationary spectrum and the moving spectrum coexist in the same connected system.

### F105-29 | Other blind springs
Run python3 -B arms.py 17 > arms.log. Enumerate binary arms at fixed ratio two, retain matches at −1 and −2 and compare all candidates by full samcalc coefficients. Nonempty pair counts at n=6,8,9,10,12,14,15,16 are respectively 1,2,2,6,21,28,24,66. All other lengths through 17 have none. No triples or false filter buckets. The cycle family first appears at six and misses the two nine-site pairs, e.g. 212212121 and 122212211. These yield an asymmetric 18-bead blind joint by F105-26. No even-length construction can directly give that odd arm.

### F105-30 | Reversed module order for free tips
Join arbitrary orientations of a fixed nonempty U by single masses 2m, then append m. Reverse module order while keeping each orientation. The F105-20 matrix H at c=2−2mx has H₂₂=(1−mx)D−R, precisely the free-tip determinant after appending m. The two possible module orientations have common off-diagonals, so reversal preserves both diagonals by the closed-path argument. This extends the two-copy cycle law to the nine-site examples: 21,21,12 and 12,21,21 joined by 2 with final 1.

### F105-31 | Where a single reversal stops
Run python3 -B arm_moves.py 18 > arm_moves.log. Every pair through 17 is related by F105-30 with m=1. The first duplicate description appears at 12, where module spacings 3 and 6 can give the same mate. At 18 there are 165 pairs and one class of four. Three pairwise comparisons lack a direct move. The quadruple is connected by successive moves but one two-member class is disconnected (arm_ext.log row 18). Thus the first failure of move connectivity is 18.

### F105-32 | A recursion that produces prime arm lengths
Let A,B be any equal-E arms of length n as in F105-26. Join their free tips with a unit spring to form X=A reverse(B) and denote the disconnected wall-side compliances by g_A,g_B. Then h_X=g_A−g_B by the equal diagonal correction. For any single positive mass c,

    X c A   and   reverse(X) c B

are equal-E arms of length 3n+1. Indeed the two Schur diagonals at c subtract R_X/D_X+g_A and L_X/D_X+g_B, which agree. The prefactors D_X E_A and D_X E_B agree too. This is a rational identity so extends through canceled poles. The same argument works with a rigid join replacing the two tip masses by their sum, producing length 3n. For binary arms with both tips 1, fusion stays binary. Starting with A=122211,B=212121, the rigid join generates the exceptional 18-site pair, and the ordinary join with c=1,2 gives two 19-site pairs. Distinct equal-E arms can thus occur at prime lengths. Appending these structures can be repeated, since the final tip is inherited.

## IV. Inverting the low-frequency response

### F105-33 | From a blind spring to its location
Here take n≥2 known positive masses m_i. Both wall links have unit compliance and the n−1 internal links have positive compliances r_j (inverse stiffness). Number all edges from 0 to n, with r₀=r_n=1. Put s_j=Σ_{i≤j}m_i, M=s_n. Use the squared angular frequency x in consistent normalized units. For the inverse G(x) of stiffness minus x times diagonal mass and endpoint vectors p=e₁+e_n, q=e₁−e_n, write A=qᵀGq, B=pᵀGq, C=pᵀGp with subscripts denoting Taylor coefficients at zero (no factorial in coefficient notation).

Define R=Σ r_j, P_l=Σ r_j s_j^l, μ=P₁/R. Static p gives displacement 1 throughout. Static q gives u_i=1−2L_i/R with L_i=Σ_{j<i}r_j, by constant internal force and the two boundary balances. Therefore A₀=2−4/R, B₁=Σm_i u_i=2μ−M. Given a known baseline with a single nonzero internal change, R fixes its magnitude and P₁ fixes its location uniquely by strict increase of s_j. Static end data alone know only R. Thus changing drive symmetry and retaining one slope locates a defect invisible even to a full common-input sweep on F105-26 arms.

### F105-34 | Five measurements for two defects
Use A₀,B₁,C₂,A₁,B₂. In addition to R,P₁ above they give

    C₂=P₂−P₁²/R,    A₁=M−4D/R²,    B₂=(2μD−J)/R,
    D=Σ_{j<k}r_j r_k(s_k−s_j),    J=Σ_{j<k}r_j r_k(s_k²−s_j²).

To derive these expressions expand G=G₀+xG₀ m G₀+x²G₀ m G₀ m G₀+… where m denotes the diagonal mass matrix. The static displacement w under loads m_i has increments r_j(μ−s_j) by force balance and zero total increment. Therefore C₂ equals its spring energy form Σr_j(μ−s_j)². Also Σm_i L_i=MR−P₁ and Σm_i L_i²=MR²−RP₁−D by summing over pairs of links using max(s_j,s_k). These give A₁=Σm_i u_i². Finally B₂=Σm_i u_i w_i, where

    Σm_i L_i w_i = Σ_{j,k} r_j r_k(μ−s_j)(M−max(s_j,s_k))
                  = R C₂/2 + (J−2μD)/2.

The last equality follows by writing twice the maximum as the sum plus absolute difference.

### F105-35 | Arbitrary known masses and baseline, either sign of change
The five coefficients identify up to two changed internal links, assuming exact observations and positive final compliances. In fact distinct positive networks on this mass grid with the same readings must differ at more than four links.

Let δ be their compliance difference and ρ their arithmetic mean. Equality of R,P₁,P₂ makes δ annihilate polynomials of degree ≤2. Up to three distinct support points force zero by interpolation. At four points t₁<…<t₄ the only possible nonzero vector is proportional to 1/∏_{j≠i}(t_i−t_j), by the leading coefficient of cubic interpolation. Choose sign +,−,+,−. For y≥0 set

    K(y)=Σ δ_i |t_i−y|,   H(y)=Σ δ_i |t_i²−y²|.

Both vanish outside the span. K increases from zero to a positive value on the first gap, decreases to a negative value on the middle gap and increases to zero on the last. Let z be its middle zero. H′=2yK′ away from knots. Thus H−2zK decreases on the first gap, increases to its middle maximum at z, decreases to t₃ and increases to zero at t₄. At z its value is 2δ₁(z−t₁)(t₁−t₂)<0 by K(z)=0. It is strictly negative throughout the open span. But equality of D and J after polarizing the two quadratic forms requires Σρ_j K(s_j)=Σρ_j H(s_j)=0. Positivity at t₂,t₃ contradicts this. This argument includes mixed stiffening and softening.

To reconstruct, enumerate interior support sets of size ≤2. On each set solve for the increments from R,P₁ (subtract baseline), then check the other three quantities and positivity. Zero increments can be dropped. This is a finite decoder, with no prior spacing requirement beyond distinct links.

### F105-36 | Direct decoder on a uniform chain
For unit masses and unit baseline let a,b,c be changes of R,P₁,P₂ and d,e changes of D,J after removing the terms shown below. Write S_l=Σ_{i=0}^n i^l. For two increments u,v at i<j set

    d=ΔD−c+nb−S₁a=uv(j−i),
    e=ΔJ+nc+b/3−S₂a=(4/3)(u i³+v j³)+uv(j²−i²).

Indeed Σ|i−k|=i²−ni+S₁ and Σ|i²−k²|=(4/3)i³−ni²−i/3+S₂ over k=0…n. V=ac−b²=uv(j−i)² detects two nonzero changes. For V=0 use F105-33 or return the unchanged chain. Otherwise L=V/d gives spacing and S=i+j satisfies

    S=c/b if a=0,   e=4bc/(3a)+(4V/(3a)+d)S otherwise.

The latter follows by reducing cubes modulo (z−i)(z−j). Vanishing coefficient requires a=−4L/3. Since both changes exceed −1, L=1 and both are negative, so i=floor(b/a). In every case recover sites and then amplitudes from a,b. This takes constant algebraic work given the five exact data.

### F105-37 | Why the second-order cross term matters
Six unit masses, unit baseline. Add compliances (1,2) on internal edges (1,4) or (2,1) on (2,5). In both cases A₀=8/5, B₁=0, C₂=34, A₁=46/25, A₂=342/125. B₂ is +7/5 versus −7/5. Since B₀=0,C₀=2,C₁=6 universally, even the complete two-port Taylor data through first order in x fail. The mixed second coefficient separates this pair and F105-35 establishes sufficiency through second order.

### F105-38 and F105-39 | Error and correction
Run python3 -B inverse.py > inverse.log 2> inverse.err. The initial decoder used n+1 in place of n in e and failed its reconstructed-site assertion. The missing +i² arises in expanding 2Σ_{k<i}(i²−k²). Corrected inverse2.py > inverse2.log 2> inverse2.err uses the F105-36 formula. The rational recurrence computes truncated tridiagonal determinants and series quotients, with samcalc balanced_product for the corner cofactor. From n=3 through 10 every choice of zero, one or two internal changes from {−3/4,−2/3,−7/12,−1/2,1/2,1,2} returned its exact input and matched the five direct sums. Four six-site examples also independently enclosed all three Taylor orders via samcalc BallMatrix.solve_verified at 120 trits (repeated solves for unit mass). The corrected script is deterministic. Finite load and frequency error are outside this exact-data inversion.

### F105-40 | A position transform for any number of weak defects
Consider n unit masses and N=n+1 unit baseline links, wall links unchanged. Write d_j=r_j−1 on internal links, δA and δB for the changes from the unit baseline in F105-33. This section treats exact Taylor data, with no restriction to two changes. For complex z near zero set

    t=z/N,  x=2−2 cosh(t),  h=cosh(t/2) sinh(z)/sinh(t),
    F_d(z)=h²[δA(x)/(1+cosh z)−δB(x)/sinh z]−N² δA(0)/4.

The quotient at zero is removable because B(0)=0. This analytic substitution uses the measured Taylor coefficients. No drive at imaginary frequency is necessary. To get powers of z through 2k−1 requires A through order k−1 and B through k in x. The first variation at zero defect is exactly

    ∂F/∂d_j = exp(y_j z),     y_j=(2j−n)/N.

Indeed differentiation of the inverse with respect to compliance gives the product of the two induced signed edge currents (spring force in mechanical units). For a left or right unit drive the unperturbed edge currents times h are −cosh((n−j+1/2)t) and cosh((j+1/2)t), respectively. This follows by taking adjacent differences of the left-drive solution sinh((N−i)t)/sinh(z) and its reflection. Their difference squared divided by 1+cosh z gives 1+cosh(y_j z), their product after forming sum and difference gives −sinh(z)sinh(y_j z), and the constant subtraction removes 1. Thus the linearization on power-series coefficients is the factorial-scaled Vandermonde map V_{lj}=y_j^l/l!.

### F105-41 | Uniform nonlinear bound
Let Y(d) collect the first 2k coefficients, W(d)=Y(d)−Vd. If both compliance changes have ℓ¹ norm ≤ρ, all actual compliances positive, and η=3ρ/N≤1/4, then

    ‖W(d)−W(e)‖∞ ≤ 64η ‖d−e‖₁.

Here is a bound on the entire circle |z|=1. With D the edge incidence matrix taking displacements to signed differences including walls, K₀=DᵀD, currents satisfy

    (I+P diag(d)) I_d=I₀,    P=I−D(K₀−xI)^−1Dᵀ.

This follows by eliminating displacement from D u=(I+diag(d)) I_d and DᵀI_d−xu=f, extending d by zeros. P has the constant projection on edges and weights −x/(λ_l−x) on normalized difference modes. The sine modes give λ_l=4sin²(πl/(2N))≥4l²/N² and the normalized difference modes are cosines bounded by √(2/N). For |z|≤1 the cosh series gives |x|<1.1/N². Hence each entry of P has magnitude at most (1+2Σ_{l≥1}1.1/(4l²−1.1))/N<3/N, using Σ1/l²<2. The Neumann series now gives existence throughout the disk and bounds each normalized current difference from baseline by η/(1−η) times the baseline maximum.

On the circle the maxima of h times q and p currents at baseline are ≤3 and ≤1 respectively, by 2cosh²(1/2) and 2sinh²(1/2). The coefficient multipliers 1/(1+cosh z) and 1/sinh z have magnitude ≤1 and ≤2 from the series. The change in any current product is at most the product of the two baseline maxima times ((1−η)^−2−1), with this last factor at most 4η. For the static subtraction the normalized baseline magnitude is 2 before squaring and dividing by four. Therefore each derivative of the nonlinear remainder is bounded by 4η(9+6+1)=64η. Cauchy's coefficient bound and integration on the parameter segment give the claim.

### F105-42 | Recovery and stability for k changes
For two candidates with at most k changes apiece, take the union of their supports of size d≤2k. On that union, interpolation inverts the first d rows of V. The ℓ¹ coefficient norm of each cardinal polynomial is bounded by

    2^(d−1) / [(2/N)^(d−1)(i−1)!(d−i)!]

for the ith ordered site. This uses |y|<1 and minimum separation 2/N. Multiply by (d−1)! to undo factorial scaling and sum over i. The inverse maps ℓ∞ to ℓ¹ with norm at most (2N)^(d−1). Put H=(2N)^(2k−1). Under F105-41 and 64ηH<1,

    ‖d₁−d₂‖₁ ≤ H ‖Y(d₁)−Y(d₂)‖∞ /(1−64ηH).

Thus data through x^k suffice for all sufficiently small changes, of either sign. This explicit radius is sufficient. The error norm is on transformed coefficients, so errors from frequency fitting must be propagated into these coefficients. For known support spacing Δ on the union in y-coordinates one can replace 2N by 4/Δ. The spacing condition concerns the combined candidates.

A constructive screen for each trial support of size k uses the first k rows to form a linear estimate r. A true support must satisfy ‖Y−Vr‖∞≤[1+(2N)^(k−1)]64ηρ. This follows from F105-41 at zero and the inverse bound. When the true support is retained, iterate r←V_first^−1 (Y−W(r))_first. On the radius-ρ ball its Lipschitz factor is ≤64η(2N)^(k−1). To keep iterates inside, radial clipping to the ℓ¹ ball costs a factor at most two by the triangle inequality. For the clipped version start inside the ball, require ρ<1 and 128η(2N)^(k−1)<1. Check every row of Y at the limit, including the interpolation rows in case clipping is active. The true solution is a fixed point and F105-42 excludes other passing candidates.

### F105-43 | Why k cannot be reduced
When n≥2k+1 choose k internal sites strictly left of center. Impose B₁=…=B_{k−1}=0. Their linearization restricted to the sites is invertibly triangularly related to rows y,y³,…,y^(2k−3) of the transform by parity and the nonzero leading series coefficients. Every (k−1)-column minor is nonzero by the distinct nonzero squared positions. The implicit function theorem gives a real curve of solutions through the origin tangent to a vector with all coordinates nonzero. For k=1 take any small change. Arbitrarily small nonzero points have all k changes and positive links. Reflection leaves A,C invariant and negates B, whose coefficients through k−1 all vanish. Thus even full two-port data through order k−1 in squared frequency cannot identify all such networks. Combined with F105-42, k is sharp in the small-defect regime.

### F105-44 | A worked three-defect inversion
Run python3 -B jets.py > jets.log 2> jets.err. Eight masses, changes (1,−2,3)×10^−10 at edges (1,4,6), ρ=6×10^−10. Exact rational series use common-denominator lifting and scale-zero samcalc convolve on integer coefficient vectors. The 2k-term data come from tridiagonal determinants and endpoint cofactors. The bound 64ηH=236196/9765625 is below one. Of 35 possible supports only (1,4,6) survived the screen. The initial ℓ¹ error lies between 48765432096894375 and 48765432096894376 units of 10^−36. One unprojected nonlinear correction reduced it to between 6576680 and 6576681 such units. These are outward integer bounds on exact rational errors, independent of sensor noise.

## V. Direct sinusoidal measurements

### F105-45 | Direct measurement at k tones
The Taylor inverse suggested a simpler experiment. Use the unit undamped chain of F105-40, n≥2k+1, k≥1. At tone l=1,…,k let

    θ_l=(2l−1)π/(2N),  ω_l=2 sin(θ_l/2),  σ_l=(−1)^(l−1),
    f=q+iσ_l p,  h=cos(θ_l/2)/sin θ_l,
    Z_l=(h²/2) fᵀ(G_d−G₀) f.

Here G₀ means the baseline at that same tone and the transpose has **no conjugation**. Use known equal endpoint force magnitudes in quadrature, and measure both endpoint phasors of the forced component with a common phase reference. This gives one complex number per tone. For baseline stiffness K and mass m restore angular frequency by multiplying by √(K/m), compliance units by 1/K. The scaled data assume linear superposition and removal of free oscillations. Distinct tones may be applied together. The formulas do not require fitting derivatives.

The derivative of Z_l at baseline with respect to compliance at j is

    exp(i(2j−n)θ_l).

To check, let a=(j+1/2)θ_l. The normalized unit-drive currents h I_left and h I_right are −σ_l sin a and cos a by F105-40 and sin(Nθ_l)=σ_l. For f, half the square of h I_f is sin(2a)−iσ_l cos(2a)=exp(i(2a−Nθ_l)). In particular each normalized baseline current has magnitude √2 at **every** link. The quadrature drive removes standing-wave nodes in the sensitivity.

### F105-46 | Nonlinear guarantee at finite frequencies
Set ρ an upper bound on total absolute compliance change, τ=2 tan(θ_k/2)ρ. The projection P of F105-41 equals −x(DDᵀ−xI)^−1, where x=ω_l². The free edge path DDᵀ has endpoint diagonals 1 and interior diagonals 2. Its Green entries at j≤r equal

    −cos((j+1/2)θ) cos((N−r−1/2)θ)/(sin θ sin(Nθ)).

The cosine factors solve the two reflecting endpoint recurrences and the unit jump follows from the sine subtraction formula. Hence |P_jr|≤2 tan(θ_k/2). When τ≤1/4, the current inverse exists by Neumann summation. It also guarantees no pole of G_d since a zero-input motion would have zero currents and displacements. The normalized current perturbation is bounded by √2 τ/(1−τ). Thus the remainder after subtracting the linear Fourier map has ℓ¹-to-maximum-complex-modulus Lipschitz constant ≤(1−τ)^−2−1≤4τ. From zero to d the sharper absolute remainder is ≤ρτ/(1−τ) by integrating this derivative bound with τ scaled along the segment.

Append reversed conjugate rows before the measured rows. The 2k rows now have consecutive powers of nodes z_j=exp(iπ(2j−n)/N), times unit-modulus column factors. Any union of d≤2k sites has node distances at least 2 sin(π/N). On the first d rows the cardinal polynomial estimate gives inverse norm ≤d/sin(π/N)^(d−1), using numerator coefficient sum ≤2^(d−1). Thus for H=2k/sin(π/N)^(2k−1) and 4τH<1,

    ‖d₁−d₂‖₁ ≤ H max_l|Z_l(d₁)−Z_l(d₂)|/(1−4τH).

Here d₁,d₂ each denote at most k changes, positive final links and total absolute change ≤ρ. The proof also permits the actual minimum chord distance on any specified union. This result bounds the finite-strength inverse using the full response. The Fourier derivative alone is a linear approximation.

### F105-47 | Fewer tones can miss reflected defects
For any k−1 fixed distinct angles in (0,π/2) avoiding baseline poles, even the entire endpoint matrix at all those tones leaves arbitrarily small k-sparse pairs indistinguishable. Select k sites immediately to the left of the midpoint. Impose B=0 at each tone. By the current formula the Jacobian rows are nonzero multiples of sin((2j−n)θ). Their first k−1 columns taken outward from the midpoint have full rank: for n even divide sin(2rθ) by sin(2θ), for n odd divide sin((2r−1)θ) by sin θ. Each quotient is a polynomial of successive degree r−1 in cos(2θ), by the sine recurrence. Hence the implicit function theorem gives nonzero solutions arbitrarily near zero with at most k changes, and reflection across the midpoint changes the chain but leaves every measured matrix fixed. The k=1 empty schedule is immediate. This establishes sharpness for nonadaptive choices in this frequency band.

### F105-48 | Eight masses, three tones, explicit noise
Run python3 -B tones.py > tones.log 2> tones.err. This uses native_pi, native_sin_cos, GaussianBall and solve_verified at 108 trits, solving the dynamic matrices separately for p,q. Use n=8, k=3 and changes (1,−2,3)×10^−5 at (1,4,6), radius 6×10^−5. The frequencies have angles π/18, π/6, 5π/18. The inverse bound gives H≤1283, 4τH≤0.287. The three observed nonlinear deviations from the Fourier derivative are each below 6×10^−10.

For each trial support S of size k, form the polynomial ∏_{j∈S}(z−z_j). Its ascending coefficients annihilate every length k+1 consecutive window of linearized rows on that support. Their absolute sum is at most 2^k. For data with per-tone normalized complex error ≤ε, accept a candidate only if every such sum applied to observed rows is ≤2^k(ρτ/(1−τ)+ε). The true support passes (pad smaller supports). To certify rejection uniformly before noise, add another 2^k ε to this threshold. With ε=10^−8 and the conservative replacement τ≤ρ, the doubled-noise threshold is ≤188802×10^−12. Every wrong support has some sum of magnitude at least 23335570×10^−12. Only (1,4,6) remains. Arithmetic enclosure width is included separately in the bounds in tones.log. Sensor errors are assumed to apply after normalization and baseline subtraction.

### F105-49 | Where the quadrature inverse is most sensitive
Let d=2k. Consider the exact worst ℓ∞ complex input to ℓ¹ real coefficient inverse norm for the linearized k-tone map on differences of k-sparse signals. Equivalently minimize signal size over real vectors of ℓ¹ norm one on ≤d sites, then reciprocate. Every such vector splits into two signed k-sparse signals. Pad supports to d. For N≥4d² the exact norm is

    L(N,d)= Σ_{i=1}^d ∏_{j≠i} cos(α_j/2) / ∏_{j≠i}|sin((i−j)π/N)|,
    α_j=(2j−d−1)π/N.

It is attained on d consecutive links, with alternating signs. At fixed k this is asymptotic to (2N/π)^(d−1)/(d−1)!. Thus close defects have a quantitative resolution cost. The sharp linear constant can replace H in F105-46 since the differences and remainder are real signals or conjugate-paired observations.

**Upper bound away from a consecutive block.** The inverse cardinal bound on any support is U=Σ_i ∏_{j≠i} |sin((θ_i−θ_j)/2)|^−1 for node arguments θ_j. This is convex in cyclic grid gaps. For each pair use the forward distance, a linear form in the gaps in units of 2π/N. Negative log sine is convex on (0,π), and exponentiating each summed log preserves convexity. All integer gap vectors have sum N and coordinates ≥1. Their continuous simplex has vertices with only one gap above one, hence U≤U_block, the displayed L formula with cosines replaced by ones. For nonconsecutive supports impose in addition each gap ≤N−d. Every vertex then has one gap N−d, one gap 2 and the rest ones, since at most one coordinate can be strictly between bounds. This creates a single internal hole in a linear block of span d. For each site at least one distance increases from l to l+1, others do not decrease, with l≤d−1. The sine ratio is at most q=sin((d−1)π/N)/sin(dπ/N) by monotonicity. Thus U≤q U_block. But 1−q≥cos(dπ/N)/d>1/(2d) by the mean value theorem and L/U_block≥cos((d−1)π/(2N))^(d−1)≥1−π²(d−1)³/(8N²)>1−1/(2d). Hence no such support is extremal.

**Exact value on the block.** Center the node angles at α_j by rotating the measured phases. Let z_j=exp(iα_j) and r=(d−1)/2. The augmented data are moments of powers m−r, m=0,…,d−1, with half powers defined by these angles. The inverse row i consists of the coefficients of

    z_i^r ∏_{j≠i}(z−z_j)/(z_i−z_j).

The ℓ¹ norm of a real output is the maximum over real row signs. For fixed signs the maximum over unit conjugate-paired data is the coefficient absolute sum of the signed row combination, since its coefficients are conjugate paired. In any column m, after applying alternating row signs and removing the common column phase, every summand in each coefficient has positive magnitude and argument α_i/2+Σ_{j∈S}α_j, where S omits i. This follows by factoring each denominator as 2i sin((α_i−α_j)/2) times exp(i(α_i+α_j)/2), and using Σα_j=0. The angle is half a signed sum of the remaining angles, bounded in magnitude by (d−1)²π/(2N)≤π/8. All pairwise real scalar products are positive. Consequently alternating signs simultaneously maximize every column magnitude. Reflection pairs the angles, making each centered sum positive real. The removed column phase is a fixed factor times (−1)^m from the numerator expansion. Evaluating at z=−1 therefore attains the absolute sum. Equivalently take the conjugate-paired data exp(i(m−r)π). The output row magnitudes are the terms in L by the chord formula, with alternating signs. Expanding sine and cosine at zero and summing reciprocal factorials yields the asymptotic.

### F105-50 and F105-51 | Small-grid check and square-root repair
Run python3 -B sharp.py > sharp.log 2> sharp.err. A Gaussian norm square near cancellation had a negative lower endpoint from enclosing a product of dependent intervals. The square-root guard correctly raised ValueError at d=4,N=6. In sharp2.py intersect the known nonnegative norm square with [0,∞) before the root. Run python3 -B sharp2.py > sharp2.log 2> sharp2.err. For d=2,4,6 and N=d+2,d+3,d+4, exhaustive support and row-sign maxima at 108 trits give ratios to L in [0.999999999999,1.000000000001]. In particular d=6,N=9 gives norm [30.4688447668,30.4688447669] versus the simple upper bound 1283. For each d the three larger rows N=4d²,40d²,400d² use the theorem and check the nonconsecutive bound. At d=6,N=14400 the ratio to the asymptotic lies in [0.999999811597,0.999999811598]. The exact finite threshold in the theorem is sufficient, and its extension to every smaller grid is open here.

## VI. Census completion and design checks

### F105-52 | Completion of both censuses
The F105-18 enumeration finished through 32. The fixed-end pair counts from 23 through 32 are 152,38,0,250,112,0,600,0,216,996. Only n=26 has an additional quadruple. The disconnected counts from 23 through 32 are 0,2,0,16,0,0,0,0,0,4. At 32 the four pairs are predicted by F105-24 and F105-27 with U=112 or 122 and separator 1 or 2. These produce four distinct pairs. To verify coverage without repeating the large census, it suffices to check these four belong to distinct disconnected classes (see F105-54). The largest run counted 2,147,516,416 reflection representatives. At n=32 the first filter produced 243 surplus coefficient buckets, removed by exact checking.

### F105-53 | Extended arm census
Run python3 -B arm_ext.py 25 > arm_ext.log 2> arm_ext.err. For each n=18…25 enumerate halves as for F105-18 but keep labelled ends. Necessary conditions are the count of twos (leading coefficient) and Σ i w_i from the linear coefficient −Σ i w_i, since the static inverse has diagonal i counted from the wall. At −1 the free end starts its recurrence with 1+w instead of 2+w. Compare all surviving candidates by full coefficients. The log fields are length, size counts, surplus filter buckets, number disconnected under F105-30, examples and sample classes. Pair counts are 165,2,294,112,496,0,1311,76. Quadruple counts are 1 at 18, 4 at 24, zero otherwise. Disconnected counts are 1,2,0,0,0,0,2,4. The large number of surplus buckets (101147 at 25) made the final coefficient checks more expensive. F105-32 with opposite 8-site arms from F105-27 supplies the new 24/25 exceptions.

### F105-54 | Which families overlap?
The first comparison python3 -B coverage.py > coverage.log 2> coverage.err assumed every F105-32 construction with c=1 or 2 lies outside F105-30. This failed on the rigid 18-site case c=2. Run python3 -B coverage2.py > coverage2.log 2> coverage2.err. Separating coefficient equality from connectivity recovers all 18 equalities for U=12,112,122 with two choices each in three constructions. All six fixed-end pairs and all six ordinary free joins are outside the earlier moves. The three rigid c=1 pairs are outside, the three rigid c=2 pairs are connected. Indeed for the rigid join with c=2, writing P=U and Q=reverse(U), the free arms read P Q Q P P Q and Q P P Q Q P with 2 between modules and 1 appended. These lists reverse one another. Thus the overlap holds in general. Together with F105-19 and F105-20 every exceptional class in these finite censuses now has a construction.

### F105-55 | Column bounds below the asymptotic regime
Run python3 -B column.py 4 12 > column.log and python3 -B column.py 13 17 > columnB.log 2> columnB.err. Here 4≤N≤17 and all even 2≤d≤N−2. Enlarge to the whole cyclic grid. Rotation only rephases data and may flip individual real signs at the branch cut. Reflection conjugates phases. Enumerating cyclic gap lists up to rotation and reflection therefore suffices. A consecutive support fits the actual internal grid. For each positive-frequency inverse column independently maximize the modulus of its signed sum. Adding twice these maxima bounds the full norm. The convex hull of signed sums is a sum of planar segments. Its extreme vertices occur next to normals perpendicular to a segment, where all other signs are determined by oriented area and the pivot has two choices. When interval signs are ambiguous the script enumerates all signs instead. Counts are 56 size pairs and 4649 support representatives. Log fields are N,d,number of supports, number of nonconsecutive column upper estimates exceeding their consecutive counterpart by disjoint intervals, then ratios to L for the consecutive upper estimate and greatest nonconsecutive one. All fourth fields are zero. The maximum nonconsecutive ratio is bounded by 0.667675. Consecutive upper estimates agree within 0.000001 relative to the alternating lower bound across these grids. This tests a stronger column-by-column comparison than F105-49 needs. The all-grid conjecture remains open (F105-59).

### F105-56 | A single arbitrarily large defect
The frequency method has a global one-defect version. With n=N−1 unit masses drive the ends by f=(1,exp(iNθ)), suppressing the interior zeros. At x=2−2cos θ, 0<θ<π and sin(Nθ)≠0, the unit-chain forced displacement at site j is exp(ijθ) by direct substitution. Let a single internal compliance r_j become 1+d>0, d≠0. The exact observation is

    Z = − fᵀ(G_d−G₀) f / (x exp(iθ))
      = exp(2ijθ) d/(1+P_jj d).

Indeed the baseline edge current is exp(ijθ)(exp(iθ)−1). The changed edge current divides by 1+P_jj d by F105-46. The bilinear resolvent change is d times the product of old and new currents by subtracting the equilibrium equations. The same formula follows from the rank-one inverse update. Assume the changed chain is off resonance. The direction of Z modulo π identifies j if the candidate lines are distinct, even if the compliance change is of unknown sign. Demodulate to a real t and recover d=t/(1−P_jj t).

For θ=π/(2N) all internal lines are distinct and P_jj=tan(θ/2) sin((2j+1)θ) lies strictly between zero and one. There is no changed-chain pole for any d>−1. This gives one fixed frequency for the entire positive range.

### F105-57 | A sharp angular design
For L=N−2≥3 candidate internal edges, θ=π/(2L) instead gives projective spacing π/L, the maximum minimum gap for L lines by summing the gaps around a circle of length π. Here sin(Nθ)=cos(π/L)≠0. Exclude any changed-chain pole for this choice. If normalized complex error is strictly below |Z| sin(π/(2L)), nearest-line decoding is correct. This is the distance to the nearest angular bisector. In the small-signal regime opposite descriptions at two adjacent directions can have identical arbitrarily small nonzero magnitude, since each response is locally invertible in real d and both signs are allowed. Closed disks at equality touch. Thus this relative-error radius is sharp in that regime. The spacing optimum concerns angular coding, not raw force noise at arbitrary gain.

### F105-58 | Finite amplitude checks
Run python3 -B traveling.py > traveling.log 2> traveling.err. At 100 trits use two real solve_verified calls for the endpoint columns, then form the complex readout. For N=5,7,9,12, both schedules and all internal placements, d in {−7/8,1/5,1,100}, all 200 checks left exactly the correct line with zero in its demodulated imaginary interval and enclosed the known d on inversion. The last field gives a lower bound on the minimum wrong-line distance for those inputs. At N=12 the two schedules yield lower bounds 0.051099689560 and 0.061116917472.

### Context in prior work
[Gladwell, On isospectral spring-mass systems](https://doi.org/10.1088/0266-5611/11/3/007) treats constructions for isospectral in-line systems. [Batenkov et al., Conditioning of Partial Nonuniform Fourier Matrices with Clustered Nodes](https://doi.org/10.1137/18M1212197) studies singular-value and superresolution bounds for clustered Fourier samples. The run starts with fixed unit links and discrete mass order, then varies a joint and finally solves for sparse link changes. The inverse norm in F105-49 uses real signed coefficients and complex maximum-modulus errors on half-integer moments. Run 104 FOUR F61–F64 optimized extra rows for a smallest singular value. Here frequency and phase determine how a mechanical experiment produces the Fourier rows in the first place.

## VII. Where two tones fail and two rates work

### F105-60 | A strong-defect alias at both tones
The finite-tone smallness assumption in F105-46 matters. Take two changed compliances d,e at j<l in a unit chain. At either F105-45 tone θ for k=2 put a=(j+1/2)θ, b=(l+1/2)θ and T=tan(θ/2). The two-site restriction of P is

    P_jj=T sin(2a), P_ll=T sin(2b), P_jl=2T cos(a) sin(b).

Write c for the normalized baseline complex current vector for f. The response is cᵀ(diag(1/d,1/e)+P)⁻¹c/2 by the edge equations. Here c_i²/2=−iσ exp(2ia_i) and c_j c_l/2=−iσ exp(i(a+b)). Off poles and for nonzero changes the imaginary part vanishes exactly when

    cos(2a)/e+cos(2b)/d=T(sin(2b)−sin(2a)).

Indeed expand the two-by-two adjugate and use the double-angle identities. This is B=0, so reflection preserves the entire endpoint matrix. For d=e this reduces to

    cos((j+l+1)θ) [cos((l−j)θ)−d T sin((l−j)θ)]=0.

Set N=12, j=1,l=2, d=e=cot(π/24)/tan(π/48). The second factor vanishes at the first tone and the first factor vanishes at the second. Both responses are defined. To see it directly the determinant of I+dP is 1+dT(sin(2a)+sin(2b))−4d²T² cos(a)sin(b)sin(b−a). At the first tone substitute dT=cot θ and b−a=θ to obtain 1−2cos²θ (using 2cos a sin b=sin(a+b)+sin θ), strictly negative. At the second tone, a=3π/16,b=5π/16 and dT>10. The negative quadratic term exceeds 4(dT)²(1/2)(1/3), larger than 1+2dT. Thus exact two-tone ambiguity occurs despite local identifiability.

### F105-61 | Finding the alias
Run python3 -B mirror.py > mirror.log 2> mirror.err. For N=6…35, 1≤j<l≤N−2, j+l<N−1 and 2l≠N−1, solve the two linear conditions in reciprocal increments. At θ=π/(2N), set A=(2j+1)θ, B=(2l+1)θ, a=sin A,b=sin B and C=tan(3θ/2)(3−4(a²+ab+b²)). Triple angles give 1/e=[C−tan(θ/2)(1−4b²)]/[4cos A(a+b)] and 1/d by exchanging A,B and negating. Skip divisions unresolved at 140 trits. Require positive final compliance, zero containment of each residual and nonzero determinant intervals. The first returned case N=12 encloses both increments in [115.88881310,115.88881311]. The log gives N, the number retained, and the example minimizing the larger of the two absolute increment upper bounds. Missing rows are searches with no retained example, not claims of impossibility.

### F105-62 | Two arbitrary Laplace rates work globally
A different observation avoids the aliases. Apply independent endpoint impulses to a chain initially at rest and record both endpoint displacements. For each positive rate s form the integral of each impulse response times exp(−s t) over t≥0. In a finite lossless chain with positive masses, internal stiffnesses and wall links these integrals are exactly the two-port entries of (K+s²M)⁻¹ by the equations of motion. Here K is static stiffness and M diagonal mass. Rates have units of inverse time. Both rates use the same two histories. The theorem assumes exact integrated data and known masses and wall links.

**Theorem.** If two chains differ on at most four internal links, identical two-port matrices at any two distinct positive rates imply equal compliances. Hence a known baseline with at most two altered internal springs admits global recovery, with no restriction on defect strength beyond positivity.

**Transfer formulation.** Write t=s² in the algebra below. Let F_j=(u_{j+1}−u_j)/r_j be the oriented force. Start at the left endpoint with (F₁,t u₁)=((tm₁+1/r₀)u₁−f₁,t u₁). Across link j, t u increases by t r_j F_j; across an unloaded interior mass i, F increases by m_i(t u_i). The right terminal state is (f_n−(tm_n+1/r_n)u_n,t u_n). Thus a compliance contributes a lower shear J(t r_j)=[[1,0],[t r_j,1]], and a mass an upper shear. Two endpoint load columns determine the full transfer: the starting matrix has determinant −t times the positive cross compliance by the path cofactor formula. For implementation let the measured matrix have rows (a,b),(b,c), put p=tm₁+1/r₀ and q=tm_n+1/r_n, and form

    T = [[−qb, 1−qc],[tb,tc]] · [[pa−1,pb],[ta,tb]]⁻¹.

All known exterior factors are invertible and can be stripped.

**Four positions.** Pad the difference set to four in order. Regard the force as the new potential. The upper shear is a series resistance m_i and the lower shear is a shunt t r_j to ground. This follows directly from the two increments above. Between successive retained positions eliminate all common interior sites by Schur complement. Each gap is a two-terminal stiffness with diagonal terms nondecreasing in t and off-diagonal −c(t), where c>0 is nonincreasing. Indeed for fixed terminal values the minimized quadratic energy is nondecreasing when shunts increase. And c is the product of intervening series conductances divided by the interior determinant by the corner cofactor formula. The interior matrix is positive definite and increases with t. Empty interiors use determinant one. The endpoint stiffness and gap transfer determine one another because the off-diagonal is nonzero.

Denote the three couplings by c₁,c₂,c₃. The middle two positions have diagonal entries h₂,h₃ including their own shunts. Both are positive and strictly increasing, so D=h₂h₃−c₂²>0 strictly increases. Eliminating them gives outer coupling c₁c₂c₃/D. Equality of two-port data forces the same D in both candidates at each sampled rate. The outer diagonal at position 1 contains t r₁−c₁² h₃/D plus the common gap diagonal, using local numbering. Accordingly

    δr₁ = (c₁²/D) δr₃,       δr₄ = (c₃²/D) δr₂.

The plus sign follows by moving the Schur term across the equality. Both factors strictly decrease. Comparing the two rates forces every difference to vanish. If only three positions are available the middle diagonal is fixed by the outer coupling, then both outer diagonals determine the remaining changes. One and two positions are immediate from the stripped shears.

### F105-63 | Finite inversion and an adaptive scalar
For any proposed two locations i<j strip all exterior factors. The remaining transfer is J(t r_j) H J(t r_i) with known H between them and H₁₂>0. From the top-left and bottom-right entries subtract H₁₁,H₂₂ respectively and divide by t H₁₂ to get r_i,r_j. Check positivity and full equality and remove duplicates. This covers smaller supports by padding, or direct stripping when there is only one link. The second matrix selects the unique candidate by F105-62. Even one scalar at the second rate suffices adaptively: for any pair of remaining candidates their distinct symmetric two-port matrices differ in the quadratic form on (1,z) except at at most two real z. Avoid the finite union of those roots. If only one rate is available, the next example gives ambiguity.

### F105-64 and F105-65 | Correcting the sign and checking sharpness
The first message used a negative sign on the right of the Schur identity. The corresponding trial python3 -B laplace.py > laplace.log 2> laplace.err returned just one candidate and failed the two-candidate assertion. F105-62 gives the corrected sign. Run python3 -B laplace2.py > laplace2.log 2> laplace2.err. With five unit masses, unit baseline and changes (−1/11,+1) at links (1,2), the reflection is the only other candidate at s=1. Both have matrix [[844,11],[11,844]]/2205. At s=2 the diagonal entries 1883/11076 and 20905/121836 differ. More generally for any t=s²>0, change link 2 by u>0 and link 1 by −u/[(2+t(1+u))(2+t)−1]. This is admissible for sufficiently small u and gives the same mirror alias by F105-62. Thus one fixed rate cannot guarantee recovery, even near zero changes.

The seven-mass example in laplace2.py uses unequal known masses and baseline links, with changes −5/7 and 23/4 on links 2 and 6. It had one candidate already at rate 1 and retained it at 2. All four rate/model matrices were obtained by exact rational continuants and checked against independent 128-trit solve_verified columns. The script compared recovered transfers with direct samcalc balanced_product of shears. This checks the port conversion independently of the decoding step.

## VIII. Constructing exact failures at four or more rates

### F105-66 | A failed extension by positive determinants
Can k arbitrary positive Laplace rates locate k altered links for any positive baseline? First try a matrix with 2k columns at the differing positions. For each of two arrays propagate force and slope from (1,0) through shunts t r then gaps m by the two shears of F105-62. Multiply corresponding forces. Take rows propagated from the right for rates t=k,…,1 then from the left for t=1,…,k. This is a possible testing matrix since the boundary Wronskian of two solutions changes at site i by t times the compliance difference times the force product. Equal transfers give zero total Wronskian difference. Nonsingular testing matrices would suffice.

Run python3 -B positive.py > positive.log. With seed 105 and independent powers of ten from 1…10^6 as gaps and shunts, the integer determinant is positive in 1000 trials per k=2…6 for both identical and independent profiles. Run python3 -B slow.py > slow.log. Scaling t down by 10^10 (clearing denominators with positive row factors) gave negative determinants in all ten categories before their 200-trial limits. The sign test used fraction-free elimination. By continuity this particular test matrix can be singular. It samples only selected columns of the available solution space. The failure at k=2 is consistent with F105-62 using more information.

### F105-67 | A change of sign with physical meaning
Turn to a symmetric baseline and ask when a change on the left has the same response as the reflected change. Order half-path factors outward from the center. Start with identity. Each step advances by an upper shear U(m)=[[1,m],[0,1]] and then a lower shear J(t r). The first m is half the center mass, subsequent gaps are masses. On an odd chain of 2h+1 beads this gives h internal links per half; the two outside masses and wall links are common and symmetric. Write (u_i,v_i) for the top row just before shunt i. The sensitivity of the diagonal difference of the full transfer to a change on the left at i is

    2t u_i(t)v_i(t).

Indeed * exchanges diagonals, fixes the off-diagonals, and reverses matrix order. With half transfers H_R,H_L the full transfer is H_R H_L*. If H=P J Q around the chosen shunt, differentiating gives P J Q Q* J' P*. Taking the diagonal difference cancels P and P* because det P=1. The upper-right entry of Q Q* is 2u_i v_i. Since reflection swaps the transfer diagonals, their equality is exactly equality of the full two-port with its reflection at positive t.

Run python3 -B sym.py > sym.log. Seed 91, gaps and compliances drawn from powers 10^0…10^6, t=l/10^9 for l=1…k. The sensitivity determinant for k consecutive positions starting at the first was positive through 4000 trials each for k=2,3,4 but negative examples appeared for 5,6,7. Run python3 -B sub.py > sub.log. Seed 107, k selected positions among 2k, powers through 10^9, t=l/10^15. There were 10000 positive k=3 trials. Negative examples appeared for k=4,5. Positive column scalings clear denominators in these tests.

### F105-68 | Reducing the sign change
For small rates the sign is governed by the first four coefficient columns of u_i v_i. Run python3 -B small.py > small.log. With seed 119 and alphabet {1,2,5,10,50,200}, 20000 four-site profiles gave no negative determinant. Five and six sites yielded negative minors. Run python3 -B reduce.py > reduce.log for each listed X and all nine binary choices from {1,X} of five gaps and first four shunts (last shunt does not affect its own sensitivity). The first tested X yielding negativity was 15. Use

    m=(1,X,1,1,1),     r=(X,X,1,X,1),     selected shunts 2,3,4,5.

Run python3 -B jac.py > jac.log. The matrix with these four rows and coefficient columns 0,1,2,3 has determinant

    X²(96+1804X+9654X²+21591X³+26497X⁴+20127X⁵+9833X⁶
        +3011X⁷+482X⁸+2X⁹−4X¹⁰).

For reproduction, truncate each shear product at t³, multiply the two top-row series and take the alternating determinant with samcalc balanced_product. Forward interpolation at X=0…20 is exact: each term of degree q in t uses q shunt weights and at most one X gap per top-row factor, so product coefficients have X degree ≤q+2 and the determinant has degree ≤14. The values at 1 and 15 are 93093 and −79028898428025. Dividing the bracket by X¹⁰ gives a strictly decreasing function on positive X with nonzero derivative, so the positive crossing is unique and simple. The four minors formed by deleting one row and the last column have nonnegative coefficients and are strictly positive there (jac.log last four records).

### F105-69 | Four arbitrary rates can fail
For any four distinct positive rates there is a positive symmetric baseline on 11 masses and a nontrivial change at four links on one side whose reflection has exactly the same entire two-port matrix at every prescribed rate. The fractional changes can be arbitrarily small, with the baseline chosen as part of the construction.

Write the squared rates as t_l and multiply all baseline interior compliances by a common ε>0, making the shear parameter λ_l=ε t_l. In unscaled units change the four selected left shunts by h(z₁,z₂,z₃,1). Divide the diagonal difference in F105-67 by 2λh. This is polynomial after removing factors, since at zero perturbation or zero parameter the difference vanishes. At h=0 it equals the sum of the four sensitivity products weighted by (z₁,z₂,z₃,1).

Use successive Newton divided differences of orders 0…3 at λ₁,…,λ₄. For ε>0 this invertible linear operation preserves simultaneous vanishing. The divided differences extend polynomially to ε=0: on each power λ^j they are zero below the difference order, one at that order, and homogeneous of positive degree above it, by the recursive subtraction formula. At ε=h=0 the equations are exactly the transposed coefficient matrix times (z₁,z₂,z₃,1). At the simple root in F105-68 the first three equations uniquely solve for the first three weights. None is zero by the other minors. Substitution into the fourth gives the determinant divided by a nonvanishing minor. Thus the four-equation Jacobian in z₁,z₂,z₃,X is invertible. The implicit function theorem continues this solution to all sufficiently small ε>0 and h≠0. Positivity persists and the two arrays are distinct because their changes are on opposite halves. This quantifier allows the baseline to depend on the chosen rates. It does not exclude tuning rates for an already specified chain.

### F105-70 | A verified 11-mass example
Run python3 -B bridge.py > bridge.log 2> bridge.err. Take the shape of F105-68 with outside masses and wall compliances one. Use unscaled shunts and squared rates (1,2,3,4)×10^−6. The left changes are 10^−3(z₁,z₂,z₃,1). The direct transfer diagonal differences are polynomials, and bridge.py propagates their four first derivatives by the product rule. Initialize by 70 exact bisections of the coefficient determinant and signed minor ratios. Nine Newton proposals with solve_verified at 360 trits give a box center. Use a radius floor(3^360/10^55) in endpoint units and solve_system on the four raw polynomial equations. The return has unique=True, steps=2, exact rational contraction in bridge.log and all four residuals enclosing zero. The local solution begins

    X   = 14.0295546470163754819…
    z₁  = −6.9932076223631586690…
    z₂  = 14.8734231189552049932…
    z₃  = −8.8868505571155407265…

The 32-decimal outward bounds are on the solution line of bridge.log. The uniqueness assertion refers to that local solution box. The two reflected mass-spring systems it specifies are indistinguishable at all four rates.

### F105-71 | Extending the obstruction
The existence statement of F105-69 extends to every k≥4 with a sufficiently long positive symmetric chain. Inductively retain a k-row subsystem with a simple determinant zero in X. Append k further outward unit gaps and shunts of common magnitude R to each half, enlarging the previous last shunt to R too. Its own earlier top row is unchanged. Select the newly reached outermost position as one additional row. Its coefficient of order j≤k in u v grows at most as R^j. After division by R^k the limiting row in columns 0…k has only its last entry nonzero, strictly positive: passing through k large shunts followed by unit gaps admits the product of all k shunt factors times a positive constant top entry and the other top entry at zero. All shear coefficients are nonnegative. Thus the enlarged determinant divided by R^k tends polynomially in 1/R to a positive multiple of the old determinant. Its simple root persists at large finite R. At a simple determinant zero the matrix has rank one below full and some component of its null vector is nonzero. Normalize that component to one, and apply the divided-difference argument of F105-69 with any k prescribed distinct positive rates. This yields a reflection ambiguity with at most k changes per candidate. The number of sites used in this construction is a sufficient size.

### F105-72 | Why the mirror construction changes at four
For any fixed symmetric positive baseline of F105-67 and any three distinct positive rates, the first variation of the diagonal difference has independent columns at **any three distinct radial positions**. Thus sufficiently small changes on up to three positions cannot mimic their own reflection unless already symmetric. The neighborhood may depend on the baseline and rates. Here positions are the pairs of internal links related by reflection.

Use distance x along the dual path measured in units of the gaps m. Write u,v for the two solutions from the midpoint with data (1,0),(0,1) in value and slope. They are linear in the gaps and their slopes jump by t r_i times the value at a shunt. The sampled product is p=uv. Write a=u_x/u, b=v_x/v for x>0. The spatial Wronskian gives g=b−a=1/(uv)>0. In each gap

    p_x/p=a+b,     p_xx/p=2ab.

Fix x beyond the first shunt. Primes now denote derivatives in the squared rate t. Differentiating the Wronskian of u and its parameter derivative across each jump gives

    a′=Σ r_i (u(x_i)/u(x))²,    b′=Σ r_i (v(x_i)/v(x))²

over preceding sites, including a jump at x only for right limits. Both are positive. The ratios in the sums decrease weakly with t because ∂_t log u and ∂_t log v increase weakly in x by the same identities at all earlier points. Thus a″,b″≤0. More precisely, a″≥−2a′∂_t log u(x). Integrating a′ over space and using (v/u)_x=1/u² gives

    ∂_t log u(x) ≤ (Σ r_i u(x_i)²) v(x)/u(x) = a′/g.

Consequently ab is strictly convex as a function of a+b. Indeed the t derivative of its slope is

    2a′b′/(a′+b′) + g(a″b′−a′b″)/(a′+b′)² ≥ 2a′(b′)²/(a′+b′)² >0.

Take t₁<t₂<t₃. For the vector P=(p(x,t_i)) with i indexing columns, the determinant with rows P,P_x,P_xx is positive in every gap past the first shunt by this convexity. At a shunt after the first, P_x jumps by 2r_i(t_j p_j)_j. The determinant with rows P,P_x(left),P_x(right) is nonnegative because a+b is increasing concave in t, so its inverse is convex. Equivalently the plane curve (p₂/p₁,p₃/p₁) moves strictly to the right past the first site and has strictly increasing slope in each gap, with no downward slope jumps. Here p_i=p(x,t_i). Three ordered sites therefore give a positive determinant. Two sites follow from strict increase and one from positivity.

In a fixed set of up to three reflected position pairs, absorb the symmetric part of any changes into the baseline. The diagonal-difference map vanishes identically at zero antisymmetric part. Its derivative in antisymmetric coordinates has full column rank by the preceding result and F105-67. Local uniqueness with the symmetric coordinates as parameters follows by the implicit function theorem, and there are only finitely many support choices. Thus the sensitivity sign change used in F105-69 first becomes possible at four within this symmetric construction. General global identification of three unknown changed links by three arbitrary rates remains open here (F105-73).

### F105-74 | Finite asymmetry probe
For unequal halves with common gaps, let p_i be the upper-right entry of the transfer strictly inside the ith pair, including the central gap. It is u_L v_R+u_R v_L from the two partial products. Appending a gap on both sides preserves the diagonal difference. Flanking a transfer by two lower shears adds t(r_left−r_right)p_i to that difference. Thus at three unequal pairs, mirror ambiguity would require a singular three-by-three matrix of p_i at three rates. Run python3 -B mix.py > mix.log. At half lengths 3,4,6,10 with seed 505, the script draws 20000 profiles per length (powers of ten 0…7), selects three outward positions, and retains opposite-sign first two differences. Rates squared are (1,2,3) divided by a sampled power 10^1…10^16. No nonpositive determinant was found among evaluated profiles. This motivated a result without a smallness assumption.

### F105-75 | Three unequal pairs reaching the center
In F105-74 suppose the first unequal pair touches the central gap, so p₁ is constant. Number the three unequal pairs from within outward, allowing symmetric pairs between them. For all positive gaps and shunts, three distinct positive rates distinguish the network from its reflection.

To see this, p_i is the product of the enclosed gaps times the Dirichlet determinant on the strictly enclosed sites: the unit initial slope solution propagated from zero satisfies the tridiagonal determinant recurrence. Hence after positive constant scalings p₁=1, p₂=F=det H, p₃=F T, where H is the middle Dirichlet matrix and T=det L for the Schur complement of H in the largest matrix. The middle matrix has dimension ≥2 and H′ is a positive diagonal. All derivatives here are in t=s². The largest matrix has the block form [[H,B],[Bᵀ,C]] with B constant and C′ positive diagonal. Then

    L′=C′+BᵀH⁻¹H′H⁻¹B>0,
    L″=−2 BᵀH⁻¹H′H⁻¹H′H⁻¹B ≥ −2a L′,

where a is the largest eigenvalue of Q=H^(−1/2)H′H^(−1/2). Differentiating det L twice gives T″≥−2aT′, since the squared trace minus trace of square of the positive normalized first derivative is nonnegative. Write u=tr Q. Then F′/F=u and F″/F′=u−tr(Q²)/u. Consequently

    2F′/F + T″/T′ − F″/F′ ≥ u−2a+tr(Q²)/u > 0,

the last numerator after multiplication by u being (u−a)² plus the other squared eigenvalues. This is precisely strict convexity of F T as a function of F, by differentiating T+F T′/F′. Three rows at ordered t values are independent. For two unequal pairs anywhere the same nested determinant argument gives a strictly increasing ratio by T′>0. These claims concern comparison with reflection and leave the general F105-73 question open.

## IX. Choosing rates that distinguish all candidates

### F105-76 | A universally separating schedule from a stiffness ceiling
**The main design result.** An upper bound on link stiffness changes the rate-selection problem. Suppose the positive masses and the two wall links are known. Let m₀>0 be a lower bound on bead masses and r₀>0 a lower bound on final internal compliance (in this section the subscript 0 denotes a bound). A defect may stiffen or soften a link. Choose k positive Laplace rates by

    s_l² = 2·6^(l−1)/(m₀ r₀),   1≤l≤k.

Full two-port measurements as in F105-62 distinguish any two allowed chains differing at most at 2k links. Consequently the data uniquely identify any k or fewer changes relative to the known baseline. The result is independent of chain length and requires no upper bound on compliance. This explains how to avoid the F105-69 obstruction. With masses in kg and compliance in m/N, s_l is in inverse seconds. These are k weightings of the same two impulse-response records. Rate count and impulse count are different.

**Proof by force products.** Use the dual transfer of F105-62. For a fixed t=s² propagate (F,b) with b=t u from (1,0) on the left. In a second candidate propagate with the same starting state. At a shunt the oriented area of the two column states increases by t times the compliance difference times the force product. A common mass preserves area by determinant one. If the endpoint matrices coincide so do the transfers. Initial and final areas are zero. Dividing by t gives a homogeneous equation for compliance differences with strictly positive force products as coefficients. Reverse the two paths to obtain another equation at the same rate.

For one propagation the multiplier from site i to i+1 with mass gap m and compliance r_i is

    F_{i+1}/F_i = 1 + m(t r_i + b_i/F_i),

where b_i is the incoming slope. It is nonnegative, and b_i/F_i≤1/m₀ by the preceding gap, starting from zero. Thus the multiplier lies between mt r_i and mt r_i(1+2/(t m₀r₀)). At the next higher squared rate the multiplier increases by a factor at least 6/2=3. A single forward step at even the lowest rate has multiplier at least 3. Both facts hold in either direction and for both profiles.

List the right-start rows in order of decreasing rate and then the left-start rows in order of increasing rate. Keep columns of nonzero differences in physical order. For any two adjacent rows and columns, the positive matrix W satisfies

    W_{i,j+1} W_{i+1,j} / (W_{i,j} W_{i+1,j+1}) ≤ 1/9.

Indeed on a common side each step contributes two factors ≤1/3. Across the center of the row order the right-start row decreases and the left-start row increases, each by at least nine in its direction. Larger column gaps only strengthen these inequalities.

With d≤2k differences choose d consecutive rows. Scale columns successively by positive factors so the ratio of columns i+1 to i is at most 1/3 in row i and at least 3 in row i+1. To do this, multiply the next column relative to the current one by the reciprocal geometric mean of those two unscaled ratios. The displayed cross ratio then gives both bounds. All rows farther above or below satisfy the same respective bounds. Hence every row entry at distance h from its diagonal is at most 3^−h times its diagonal. The finite off-diagonal sum is strictly below the diagonal since 2Σ_{h≥1}3^−h=1. The square matrix is invertible by strict diagonal dominance, so no nonzero difference vector can remain. This resolves the failure of the unscaled test in F105-66 by changing the rates. The preliminary handoff suggested consecutive integer multiples of the first squared rate. The geometric choice gives the simple adjacent ratio estimate directly.

### F105-77 | The number of rate samples is sharp
For n≥2k+1 no fixed list of k−1 positive Laplace rates suffices uniformly, even with full endpoint matrices. Take a unit chain and use k links just left of center as in F105-47. At squared rate t>0 use x=−t and t=2cosh u−2. The baseline derivative of B at link j is a nonzero row factor times sinh((2j−n)u) by the current computation in F105-40. For distinct rates the first k−1 columns outward from the center have full rank by the hyperbolic sine recurrence, dividing by sinh u or sinh(2u) according to parity. Solve B=0 at these rates by the implicit function theorem. The resulting small nonzero changes have identical endpoint data to their reflections, and satisfy for example the common lower compliance bound 1/2. Repeated rates give less information. Thus k is necessary already on a bounded positive class, and sufficient by F105-76. This concerns nonadaptive rate lists.

### F105-78 | Arbitrarily narrow relative rate bands
Even t_l=T c^(l−1) for **any** fixed c>1 suffices once T is sufficiently large depending only on c,k,m₀,r₀. Here are details for a uniform bound, including very long paths. Write Q=T m₀ r₀. Use square consecutive rows as above and denote their adjacent cross ratios by z_ij. With a gap of g≥1 physical links between two columns, same-direction ratios lie in

    [c^(−2g)(1+2/Q)^(−2g), c^(−2g)(1+2/Q)^(2g)].

Cross-center ratios are at most (1+Q)^(−4g). This converges uniformly in g to the model ratios c^(−2g) within each side and zero across sides. To see uniformity, for Q large the two same-side geometric bases are ≤1/c, so their gth powers vary by at most (1−1/c)^−2 times their base difference, using the geometric series derivative.

The determinant divided by the main diagonal product is a polynomial in z_ij. In a permutation term the exponent on z_ij is min(i,j) minus the number of selected cells in the first i rows and j columns, nonnegative by counting. This follows by telescoping adjacent log differences, with indices starting at one. In the model with zero cross-center ratios all permutations crossing that row split disappear (the split ratio at i=j has positive exponent). Each remaining diagonal block is a normalized Vandermonde determinant: after column scaling the rows are consecutive powers of c^(2j_site) on the left-start side, or of c^(−2j_site) in reverse row order on the right-start side. The normalized product is ∏_{a<b}(1−c^(−2g_ab)) within each block, g_ab the site distances. Therefore the model determinant is ≥(1−c^−2)^(d(d−1)/2)>0. For d≤2k the polynomial is uniformly continuous on the closed unit cube. This gives the claimed uniform threshold. One explicit implementation can bound the polynomial change by d! d³ times maximum ratio error, by telescoping monomials. This construction permits an arbitrarily small relative bandwidth at the cost of increasing the starting rate.

### F105-79 | A direct test on the previously hidden pair
Run python3 -B high.py > high.log 2> high.err. Seed 105, 25 positive integer trials at each k=1…8, with 2k through 2k+4 available internal sites and 2k selected columns. The cross-ratio inequalities and positive integer determinants held in all 200 trials. The independent 160-trit dynamic solve uses boxes containing the F105-70 solution. Here m₀=1 and r₀=2/3 suffice, giving squared rates 3,18,108,648. Every rate now separates the pair. Left minus right endpoint compliance lies in [0.00002504741142505345,0.00002504741142505346] at 3 and [0.00000000235723738657,0.00000000235723738658] at 648. These are inverse stiffness in normalized units. The shrinkage matters in practice. Neither high-rate theorem supplies a chain-length-independent sensor tolerance.

### F105-80 | A finite stopping bound for the high-rate inverse
Work with the transfer matrices for F105-76. Let H≥1 bound every entry at each rate for two candidates, and let E bound their maximum absolute entrywise discrepancy. Reflection swaps diagonals, so the bounds work both ways. For d nonzero differences,

    ‖δr‖∞ ≤ 2·3^(d−1) H^(2d−1) E / t_min,    t_min=min s_l².

Indeed each Wronskian residual is bounded by 2HE/t_min by taking the determinant of the two first transfer columns and subtracting one from the other. Each force product is between 1 and H² by monotone propagation. Thus successive column scaling factors in F105-76 have ratios between H^−2 and H². Normalize by the resulting diagonal. The diagonal dominance margin is ≥3^(1−d) because even two full geometric tails through distance d−1 sum to 1−3^(1−d). The maximum-component inequality for a diagonally dominant solve gives the bound after restoring scales.

For exact known data the (2,1) entry of any one transfer is at least t Σ r_i over internal links, since the first column starts at (1,0) and all forces stay ≥1. Thus every trial support has a compact search box with explicit upper and lower compliance bounds. A dense refinement grid or interval subdivision on the finitely many supports with positive links can attain any positive transfer tolerance by continuity. Accept once the displayed bound meets the desired link error, using the actual trial and measured transfers for H. For noisy data one must include the error of the port-to-transfer inversion, especially division by a small cross response. This is a finite accuracy guarantee and can be conservative.

### F105-81 | Three changes from two adaptively chosen rates
At any first positive rate, pick three proposed locations i<j<l. Strip known factors to obtain J(t r_l) R J(t r_j) L J(t r_i) with R,L known. Its upper-right entry is

    (RL)₁₂ + t R₁₂ L₁₂ r_j.

Both off-diagonals are positive. Solve for the middle change then use F105-63 for the two outside ones. Pad smaller supports or use the smaller decoder. Thus at most one candidate per triple survives. To choose the second rate, use the left endpoint alone. Its rational response g₁(t) distinguishes all distinct chains as functions. For known masses and left wall stiffness, letting κ_i=1/r_i gives

    1/g_i=t m_i + κ_{i−1}+κ_i − κ_i² g_{i+1},    g_{n+1}=0,

where g_i is the first diagonal inverse of the trailing principal block. The large-t constant after removing t m_i recovers κ_i since g_{i+1} tends to zero. Recover g_{i+1} and iterate. Hence any two distinct candidate responses coincide at only finitely many t. Test positive integers until all first-rate candidates separate. This gives an adaptive scalar second probe without a compliance floor. The rate depends on the observed first matrix. F105-77 concerns fixed schedules.

### F105-82 | Twenty exact survivors
Run python3 -B triples.py > triples.log 2> triples.err. Seven unit masses, unit baseline, changes (1,−1,2)×10^−5 at links (1,3,6). At t=1 every one of the 20 possible triples gave a distinct admissible candidate. The first trial t=2 separated all left scalars, minimum difference greater than 8×10^−10. The observed left response was 18193992124564991/67900806622794973. Exact fractions in the log use the continued fraction and independent endpoint determinants with 128-trit verified matrix checks on the planted chain.

### F105-83 | Strict advantage of adaptive rate choice
For k≥3, one exact full two-port measurement followed by at most k−2 adaptively selected left scalars identifies ≤k defects on any finite known positive chain. In particular k−1 rates suffice without specifying a stiffness ceiling. With n≥2k+1 this is strictly fewer than the nonadaptive lower bound of F105-77.

For each proposed support fix all but three of its variable compliances as free parameters. F105-81 expresses the last three rationally in those parameters and the first measurement. All denominators are nonzero on the positive admissible domain. The first candidate set thus has algebraic dimension ≤k−3, including closure. Equivalently each rational graph lies on a variety with function field contained in a rational function field of at most k−3 variables. Supports with at most three entries contribute finitely many points.

After every observation take the complex Zariski closure of the remaining real admissible candidates. It has finitely many irreducible components. On every positive-dimensional component choose two distinct admissible points away from the other components, possible by density. By F105-81 select one common new positive t avoiding equality on all these finitely many pairs. For any returned scalar the cleared response equation then cuts each positive-dimensional component by a proper closed subset. Thus maximum positive dimension drops by at least one, while old isolated points either remain or disappear. After at most k−3 such probes there are finitely many candidates. A final scalar separates them as in F105-81. The dimension argument uses standard facts on [dimension of finite-type algebras](https://stacks.math.columbia.edu/tag/00OO) and [chains of irreducible closed subsets](https://stacks.math.columbia.edu/tag/04MS). For general k this is an exact-data existence bound with algebraic candidate selection. The k=3 implementation uses only finite support enumeration.

### F105-84 | Peer connection on adaptive rate selection
A check of THREE T3-65 concerns a different observation, Bernoulli survival on an unbiased ring. Under its assumptions θ=N/M≥ε>0, d=KM→0, ξ=k/K in [1,2] and nd/M²→B>0, slow odds at √(2d)/M approach ξ/θ while fast odds at 1/M are asymptotic to ξ d coth(θ/2). Thus their ratio divided by d tends to θ coth(θ/2), whose derivative (sinh θ−θ)/(2 sinh²(θ/2)) is positive and bounded away from zero on the compact size range. The n/M fast supplement gives order M expected deaths. The slow logit error with n√d pilots is O_P(d^(1/4)/M). This confirms the pilot inversion in THREE T3-65. That experiment counts particles, whereas F105-83 counts chosen Laplace weights.
