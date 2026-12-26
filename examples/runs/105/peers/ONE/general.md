# ONE | Reconstructing a whole branching network through one port

A single sensor can map a finite tree even when its own location is unknown. The experiment changes stiffness at junctions and records only the response at the sensor. For a tree with two or more junctions it suffices to control all but one terminal junction individually, in addition to a common load. Leaving two arbitrary terminal junctions uncontrolled can hide a branch from every such measurement. The result includes hidden junctions, long connecting paths, ordinary arms and the sensor's position up to symmetry.

For a single junction, ONE-21 and ONE-25 recover the whole tree from one complex or one real reading with explicit precision bounds. For two junctions no individual control is needed. At three junctions the first universal obstruction appears, already on 14 vertices (ONE-30). A marked end repairs chains of any length (ONE-31). ONE-33 through ONE-36 below extend that repair to arbitrary branching. All results concern inverse graph dynamics outside SAM.

## ONE-33 | One-port reconstruction theorem

Consider an unknown finite simple tree with unit edge weights, adjacency matrix A, maximum degree ≤D and between 2 and J vertices of degree at least three. Call these vertices junctions. The **junction tree** connects two junctions when their path has no other junction. Store each such edge's original length d≥1. All other paths from a junction to a leaf are ordinary arms. A terminal junction is a leaf of the junction tree. Mark m terminal junctions with distinct control labels, leaving zero or one unmarked. This assumes access to those actuators. Neither distances nor the rest of the topology are supplied.

Fix 0<t≤1/√D and x=t+1/t. Drive and observe an unknown vertex v. For each of 2J+1 distinct common stiffness increments u≥0 satisfying x+u≥2√(D−1) (ONE-46), measure the scalar

    R_v = [(xI−A+uΠ+Σ_i s_i e_i e_iᵀ)⁻¹]_{vv},

where Π is the indicator diagonal of all junctions and the sum runs over the marked terminals. Use one unloaded-tag setting, individual extras s_i=1 and 2, and simultaneous unit extras on each unordered pair. Thus (2J+1)[1+2m+binom(m,2)] exact readings suffice to reconstruct the tree and port up to label-preserving isomorphism. All inputs can be rational. The system is positive definite by path elimination from the leaves (ONE-27). For a harmonic interpretation use ONE-21's drive and multiply the dimensionless stiffness increments by κ, with no damping needed at this detuning. The reconstruction is exact and may be ill-conditioned at large distances. The single-junction noise bounds do not assume this larger inverse problem.

### Recover the response between the unobserved terminals

At fixed u let G be the inverse before extras. ONE-31's rank-one formula gives G_ii and b_i=G_vi>0 from the two individual settings and baseline. With a=1+G_ii, d=1+G_jj and c=G_ij, the response decrease from a pair is

    Δ=(d b_i²+a b_j²−2c b_i b_j)/(ad−c²).

This is the two-dimensional inverse update. Its derivative in c is −2(db_i−cb_j)(ab_j−cb_i)/(ad−c²)². The two factors in parentheses are positive by positivity of transfers after one extra load, so take the smaller quadratic root. This gives the entire tagged principal submatrix using scalar readings. The only square roots used here recover positive rational numbers for rational experiments.

### Recover the junction tree

Eliminate ordinary arms and path interiors. Write P₀=1, P₁=x, P_{j+1}=xP_j−P_{j−1}, r_j=P_{j−1}/P_j with r₀=0. The inverse block on junctions is (uI+K)⁻¹ where K has

    K_ii = λ_i = x−Σ_ordinary arms r_length−Σ_incident gaps r_{d−1},
    K_ij = −1/P_{d−1} on a gap of length d, zero otherwise.

This follows by the two endpoint cofactors of a path. Every measured terminal entry is rational of numerator degree ≤J−1 and denominator degree ≤J in u, hence determined by the sampled values. Use reduced denominators, allowing common factors to cancel.

For terminals i,j at junction-tree distance l, the first nonzero term at infinity is u^(−l−1) times the product of positive edge couplings on the unique shortest path. This follows by expanding the inverse in powers of −K/u. Thus we know the integer distances. Construct the minimal subtree S spanning the labels. For each pair i,j place points at all integer distances a along that path. The vector of their distances to labels b has coordinates

    max(dist(i,b)−a, dist(j,b)−dist(i,j)+a).

Projection onto the path gives the formula. Merge identical vectors and join pairs at maximum coordinate difference one. The maximum difference equals tree distance because the path between any two vertices of S extends to a marked leaf at either end. A single label gives one vertex. Outside S there is at most one path attached at a single vertex, since any additional branch would require two unmarked terminal junctions.

### Detect the missing path while removing leaves

Maintain the inverse block on the current observed boundary, initially the tags. Whenever i is a leaf of the remaining S, read from its diagonal expansion

    1/u − λ_i/u² + (λ_i² + Σ_j w_{d_ij})/u³ + … ,    w_d=1/P_{d−1}².

There is either one remaining neighbor or a second one leading out to the unmarked terminal. The two cases are distinguishable because w_{d+1}/w_d=r_d²<1/D. A two-term sum with shortest length d is strictly larger than w_d and at most 2w_d, below w_{d−1} when d>1. If two edges remain, leave i in place and peel a different leaf. At most one leaf can be obstructed. A single edge gives its length directly.

For an actual leaf with parent j and coupling b=√w_d, the inverse row equation gives

    G_jk=((u+λ_i)G_ik−[i=k])/b.

Use it for every current boundary k including i, then again for k=j by symmetry. Now include j and remove i by replacing remaining entries with G_kl−G_ki G_il/G_ii. This is the inverse of the principal matrix with i deleted. Hence subsequent moments use the same original λ values. Continue down the unmarked path once S has shrunk to a singleton. Zero residual sum of squares ends the reconstruction. This algorithm requires at most J removals.

Finally subtract all known gap contributions from x−λ_i. The remainder H is a sum of r_j over ordinary arms. If H=0 take no arms. Otherwise floor(H/t)+1 gives their number m_i. The deficit m_i−H/t is the sum of e_j=(1−t²)t^{2j}/(1−t^{2j+2}). In increasing j read the integer part of remaining deficit divided by e_j and subtract that many e_j. All longer arms sum to strictly less than e_j since e_{j+1}/e_j<t²≤1/D. Thus every original vertex is accounted for.

## ONE-34 | Locating the observing vertex

The positive transfers G_vi recovered above are rational of type at most (J,J) by the minor formula, so the same samples determine their expansions. For a port at junction j or on its ordinary arm, the leading exponent of 1/u in G_vi minus one is dist(j,i) on the junction tree. For a port inside an edge jk it is min(dist(j,i),dist(k,i)). This follows by solving along the ordinary path from its boundary values, using the leading path products above.

There is a direct way to invert those vectors. For a junction projection on S they equal its distance vector. For a junction projection beyond S they equal the attachment vector plus a common integer distance. An edge in S has the componentwise minimum of its endpoint vectors. For a vector v_i in these cases compute min over all tagged i,j, allowing equality, of v_i+v_j−dist(i,j). It is −1 for an edge in S, zero for a vertex in S and twice the offset for a vertex beyond S. For the edge case adding 1/2 to every coordinate gives the true distances to its midpoint and hence identifies the edge. An edge outside S has the same vector as its nearer endpoint. That is the only unresolved choice of projection.

To finish, choose a terminal on the nearer side and divide out the leading transfer coefficient to that junction. The multiplier is one at the junction. At distance a along an ordinary arm of length l or along a gap with l internal vertices, it is P_{l−a}/P_l. As in ONE-31 this determines a,l. A gap and an ordinary arm with identical leading multiplier have different finite responses because the other end of the gap contributes positively. Identical ordinary arms are the same marked symmetry class. Equivalently compare the predicted transfers on the recovered graph at the sampled loads. An exact match at all loads implies equality of the rational functions by the degree bound.

## ONE-35 | Worked hidden-branch reconstruction

Run python3 -B hidden.py > hidden.log and python3 -B delay.py > delay.log. Both examples have 30 original vertices, seven junctions and three tagged terminals 0,1,2. At t=1/2, x=5/2, D=4 and J=7 there are 15 common loads 0…14 and ten settings each. The first example recovers seven port choices, including unmarked junctions, arms and connector interiors. The second puts the missing path where it actually interferes with the first available peel.

In delay.log the algorithm removes 0,1,2, reads 244/1445 at vertex 3 as the sum w₄+w₂, postpones 3, removes 4 across length four, then follows lengths two and one through 5 to the hidden terminal 6. It locates the sensor one step into the two-edge gap from 3 to 5. The seven-junction gap list is (0,3,3), (1,3,1), (2,4,2), (3,4,4), (3,5,2), (5,6,1) in endpoint,endpoint,length order. The ordinary arm lists at 0…6 are (1,2), (2,3), (1,1), (), (1), (1,2), (1,1). Neither the gap list nor the arms were given to the inversion routine.

Each file contains a case header, exact data by port and increasing u, independent samcalc BallMatrix.solve_verified boxes at u=0 (setting index, endpoints in units of 3^−96), then a result row with recovered port, lengths, arms and removal trace. The exact forward recurrence and independent dense solves agree in all 80 checked boxes. The scripts check the recovered graph and location against the generative input. The timing and branch order in this algorithm are incidental to the mathematical measurement count.

## ONE-36 | Why leaving two arbitrary terminals unmarked can fail

Use the three-junction family ONE-30. Attach the same exterior tree by a new edge at either of its indistinguishable ports, turning the chosen degree-two site into a junction. Its new common diagonal load is identical in both cases. By a rank-one update the two input responses remain equal after this change. Eliminating the hidden part presents exactly that same scalar to the attached exterior. Consequently every measurement in the exterior agrees for every x, common load and every setting of exterior tags. The two terminal junctions L,R inside the hidden part are left unmarked. The two attachments lie at inequivalent positions. For instance use a single marked exterior junction with two ordinary leaves. The distance from that marked junction to C, the sole degree-two vertex in the reduced junction tree, is 2 or k+1. In the reduced tree one can distinguish the two hidden directions by the different terminal arm lists. The example can be extended with arbitrarily many marked exterior terminals. Thus no guarantee covers arbitrary omission of two, even with degree bounded by four.
