# When identical echoes separate under a change of drive

Sean Brady

26 December 2026

## Abstract

A unit impulse at a vertex records the closed walks returning to that vertex. Two inequivalent placements on a nine-vertex tree agree at every time, even when one varies a diagonal load at the observing vertex. We classify this ambiguity on trees with one junction, distinguishing the case of a known tree from the case of an unknown tree. We then change the measurement. A synchronous reciprocal update distinguishes the nine-vertex placements after two ticks. Tunable junction loads give a second route, with a precision cost that depends on whether the junctions are driven together or independently.

## 1. A collision at nine vertices

Let A be the adjacency matrix of a finite simple unweighted tree with distinguished vertex v. Apply a unit impulse there, then synchronously replace the value at each vertex by the sum of the neighboring values. The reading at time k is (A^k)_{vv}. Odd readings vanish by bipartiteness. The generating function of the even readings satisfies

    E_v(z)=Σ_{k≥0}(A^(2k))_{vv} z^k=1/(1−z Σ_i E_i(z)),

where the summands correspond to the rooted components after deleting v. Each first-return excursion chooses one of these components and crosses the incident edge twice. Equivalently E_v is the diagonal entry of (I−√z A)⁻¹. Both the determinant and the diagonal cofactor are polynomials in z, and a cross difference for two trees of order at most n has degree at most n−1. Agreement through degree n therefore determines the entire sequence.

Enumeration by multisets of rooted child trees visits each rooted type once. The counts through order nine are 1, 1, 2, 4, 9, 20, 48, 115 and 286. There are no equal-order collisions through eight vertices. At nine vertices the 286 types give 285 distinct sequences [105.01]. The repeated sequence begins

    1, 2, 6, 21, 78, 298, 1157, 4538, 17918, 71061.

The two rooted trees are the same unrooted tree. From its unique vertex of degree three the arms have lengths 1, 2 and 5. One port lies one edge down the arm of length two. The other lies two edges down the arm of length five. Their distances to the unique junction differ, so no automorphism exchanges them.

For either port the polynomial of xI−A−g e_v e_vᵀ is

    x⁹−8x⁷+20x⁵−17x³+4x − g(x⁸−6x⁶+10x⁴−4x²).

The coefficient of −g is the determinant after deleting the port. Dividing by the unloaded polynomial gives the same diagonal resolvent in both cases. This exact coefficient comparison [105.10] explains why even a port-load sweep leaves the ambiguity in place. Superposition gives equality for every linear input at that port under the original evolution.

## 2. Classifying the ambiguity with one junction

An arm length is its number of edges from the junction to the leaf. A noncentral port is described by [p,A;B], with p≥1 its distance to the junction, A≥0 its remaining distance to the leaf on the same arm, and B the multiset of lengths of all other arms. In this notation A denotes a length. The junction degree is h=1+|B|≥3.

**Classification [105.18–19].** Among all finite rooted trees with exactly one junction, the following are all equal-echo pairs of distinct rooted types, up to exchange:

    [1,k;k,k]   ↔ [1,2k+1;k−1,k+1],     k≥2,
    [1,1;1,3]   ↔ [2,5;1,1],
    [1,1;1,5]   ↔ [2,3;1,2].

The orders on the first line are 3k+2 and 4k+3. On the second they are seven and ten. Only the third gives two inequivalent placements on a known tree. Thus the nine-vertex example exhausts the within-tree ambiguity [105.11].

### 2.1. Existence and the inverse variables

Write R for the diagonal entry of (xI−A_graph)⁻¹. The change of variable R=x^(−1)E_v(x^(−2)) makes equality of echoes equivalent to equality of these rational functions. Write P₀=1, P₁=x and P_{j+1}=xP_j−P_{j−1}, with P_{−1}=0. The response of an arm of length j at its first site is r_j=P_{j−1}/P_j. Eliminating the neighbors of the port expresses x−1/R as the sum of the incident branch responses.

For the first line put u=r_k. The recurrence gives

    r_{k−1}=x−1/u,     r_{k+1}=1/(x−u),     r_{2k+1}=(1−u²)/(x−2u).

The larger tree therefore has incident sum (1−u²)/(x−2u)+u(x−u)/(x−2u)=u+1/(x−2u), the sum in the smaller tree. The two remaining identities follow by substituting the displayed lengths in the same recurrence, or by the finite walk check of §1 [105.18].

For the converse, work with formal series near t=0, where x=t+1/t and z=t². Put

    e_j=(1−z)z^j/(1−z^(j+1)),     r_j=t(1−e_j).

The coefficient of x^(−3) in R is the port degree, so a central port is recognized immediately. At the center all arm lengths follow by subtracting the lowest powers of Σ e_j successively. For a noncentral port let g=h−2, D=g−Σ_{b∈B}e_b and s_p=z+…+z^p. Elimination along the p inward edges gives

    W=(x−1/R)/t−2 = F_p(D)−e_A,       F_p(D)=z^p D/(1−s_p D).

Indeed a normalized branch sum 1+D gives the next normalized response 1/(1−zD). Iteration gives the formula. If A is known, the leading order and coefficient of W+e_A recover p and g. Inverting F_p then gives D, hence the entire multiset B.

### 2.2. Leading terms and unequal tails

Let n_j be the multiplicity of length j in B. If A<p the leading term of W is −z^A. If A>p it is g z^p. If A=p it is (g−1)z^p unless g=1. For A=p and g≥2 the next coefficient is g²+1−n₁≥g²−g. A longer tail with the same leading order and coefficient would have the smaller junction parameter g−1, so the next coefficient would be at most (g−1)². These possibilities cannot coincide.

For A=p and g=1 the coefficient at p+1 is 2−n₁. When n₁=2 the whole series is

    −2z^(2p+1)(1−z)/[(1+z^(p+1))(1−z^(p+1))],

which is recognizable by its leading coefficient and order. When n₁ is zero or one, two exceptional ports having the same leading term already agree in p and A. We treat a possible ordinary partner in §2.3.

The remaining ordinary comparison has common p and g with p<A<A′. Denote the second tree by primes and put r=A−p. Subtraction gives

    Σ_{b′∈B′}e_b′−Σ_{b∈B}e_b
      = z^(−p)(e_A−e_A′)(1−s_p D)(1−s_p D′).

Divide by 1−z. The coefficients below degree r give equal arm counts there. At degrees r and r+1 they give

    n′_r−n_r=1,      n′_{r+1}−n_{r+1}=−2g−[A′=A+1],

where brackets denote indicators. Each side has g+1 other arms, forcing g=1, A′≥A+2, B=(r+1,r+1) and B′=(r,s) with s≥r+2. At the next degree the common contribution for r=1 cancels and

    [s=r+2]=1−2[p≥2]−[A′=A+2].

Thus p=1. The first line of the classification gives a partner with k=r+1. Another partner would have to match that one as well. With unequal tails, the smaller of the two partners would then have two identical other arms, whereas both have unequal arms. Equal tails determine everything by §2.1.

### 2.3. The exceptional case

Take p=A and g=1. An ordinary partner has visible order q=p+1. A partner with tail A′=q and g′≥2 is excluded by the next coefficient. Expansion through degree p+2 gives an upper bound of two when n₁=0 and one when n₁=1, below g′²−g′ for the corresponding leading coefficients two and one. Hence A′>q.

We use the largest eigenvalue to distinguish some remaining cases. The positive top eigenvector of a connected tree gives a pole at every port. Above all individual path spectra the top eigenvalue satisfies x=Σ r_j at the junction, and x−Σ r_j increases strictly there. At x>2 the comparison is between 1+1/z and the sum of 1−e_j over all arms.

If n₁=0 the partner has four arms and a long arm of length L=q+A′≥2p+3≥5. At z=1/2 the original normalized sum is below three. Four arms of lengths at least 1,1,2,5 have sum above three by substitution. Only lengths 1,1,1,L remain possible. Their top eigenvalue corresponds to 1/2<z<3/5 by comparison at the two endpoints. There e_L=(2z−1)/(z(1+z)). The original sum is at most 3−e_{2p}, strictly below 1+1/z since e_{2p}/e_L>z^(−3)>1+z. This excludes n₁=0.

For n₁=1 put B=(1,c), c≥2. Now g′=1. Let a=A′−q and E=1−W/(z^q+s_q W). The two descriptions of E give

    E/(1−z) = (2[p=1]+[c=2])z + (1+2[p=2]−2[p=1]+[c=3])z² + O(z³),
    E/(1−z) = (n′₁+[a=1])z + (n′₂+[a=2]−2[a=1])z² + O(z³).

For the first expansion substitute D=1/(1+z)−e_c. With e_c omitted, 1−E=(1−z)(1+z−2z^p)/(1−z^(p+1))². Restoring e_c adds z^(c−1)(1+O(z²)) to E/(1−z). The second expansion follows by subtracting the branch functions as in §2.2.

For p=1 the case c=2 forces two unit arms and a=1, inconsistent at second order. For c=3 the coefficients force B′=(1,1) and a>2. For c>3 they force B′=(1,2) and a=1. In the former case strict increase of r_j in length at x>2 fixes the longer tail uniquely. In the latter it fixes c by evaluating at sufficiently large x. The two verified sporadic pairs therefore exhaust p=1.

For p≥2 and c=2 the partner has at most one unit arm among its two other arms, and its long arm is strictly longer than 2p. Its sorted lengths dominate (1,2,2p), giving a strictly larger top eigenvalue. For c=3 the other arms are both at least two. Replacing (1,3) by (2,2) strictly increases the response sum because the increments 1/(P_j P_{j+1}) decrease at x≥2. The original top eigenvalue exceeds two by substitution at two. This again excludes equality.

For c≥4 and p=2 the coefficients require B′=(2,2) and a=2. At x=2 the partner's two-arm sum 4/3 propagates through 3/2 and 2 to a pole, while the original sum 1/2+c/(c+1)<3/2 remains finite through two propagations. Finally for c≥4 and p≥3 the partner has both other arms at least two, one at least three, and a long arm at least seven. With z=(√5−1)/2, the original normalized sum lies strictly below 1+1/z=2+1/(1+z). The partner sum is at least (1−e₂)+(1−e₃)+(1−e₇)>1+1/z using z²=1−z. This closes the classification.

## 3. Programmable reciprocal updates

### 3.1. A two-tick experiment

A change of dynamics makes a difference at the first tick that can see the neighbors' degrees. Initialize all states to one and use a common bias at each time,

    x_v(t+1)=1/(b_t−Σ_{u∼v} x_u(t)).

The updates are synchronous. For maximum degree Δ, any b_t>Δ+1 keeps the states in (0,1]. Only the final state of the distinguished vertex is read. In the nine-vertex pair both roots have degree two. Their neighboring degrees are {1,3} and {2,2}. The difference in the input sums for tick two is

    1/(b₀−1)+1/(b₀−3)−2/(b₀−2)=2/[(b₀−2)(b₀−1)(b₀−3)].

Both biases may be chosen arbitrarily above four. At five throughout, the two readings are 4/17 and 3/13. Closed intervals of radius ε about these values are disjoint exactly for ε<1/442. The same conclusion holds if the error is chosen adversarially within the bound [105.02].

### 3.2. What the final reading contains

**Theorem.** For any finite family of rooted trees and any t≥1 a single common rational schedule in any open box of safe biases distinguishes every distinct rooted radius-t ball by the last reading alone. For orders at most n≥2 the least universal number of ticks is n−1.

Start with the same color at every vertex. Form C_{s+1}(v) as the multiset of neighboring C_s colors. Truncating all entries recursively recovers each earlier color. Over the field of rational functions in independent biases, the state at time s specifies the color exactly. This holds at time one because the state gives the degree. For the induction step take the reciprocal of the final state and subtract it from the last bias. The resulting sum in the penultimate bias has simple fractions with numerator one per incident edge. Distinct previous colors give distinct poles by induction, since each previous state has the form 1/(b−a) with a independent of b. Residues therefore give every multiplicity.

On a tree the multiset recovers the full ball. On entering each child remove one copy of the parent's truncated color from the child's list before continuing outward. Equal copies give the same result and no two outward branches meet. Conversely, local propagation for t steps depends only on this ball. Clearing denominators now gives finitely many nonzero polynomial differences for the distinct balls. Their zero sets together have empty interior, and rational points occur in the open complement. At n−1 ticks every ball contains its entire tree. At n−2 ticks paths of orders n and n−1 rooted at an end still have equal balls [105.03].

A finite construction includes every rerooting in the catalog. Suppose the current neighbor sums already distinguish the next colors, as degree sums do initially. For two different future multisets, the difference of sums of the ensuing reciprocal states is a sum of simple fractions in the new bias. After cancellation at least one nonzero residue remains. With at most 2Δ poles, its numerator has degree at most 2Δ−1. For M future multisets and Δ≥1, trying (2Δ−1) binom(M,2)+1 distinct safe integers suffices. At the final step the reciprocal is injective on the separated sums. Interval evaluation can certify a trial by disjoint boxes. Overlap calls for further investigation.

For all 1,205 rooted trees through order ten, bias 18 followed by eight repetitions of 11 gave successive color counts

    10, 97, 388, 760, 1026, 1153, 1195, 1204, 1205.

The certified lower bound on final spacing was 1202239671940374993458104678023689941277033 / 3^128. The smallest box gap was between the paths of orders nine and ten rooted at an end [105.04].

### 3.3. Why increasing the bias can fail

The first seven trials from 11 through 17 all produced overlaps. An exact search confined to pairs with the same root degree found only 16. Allowing the root degree to vary found exact equalities at every one of the seven biases and none at 18. At 11, for instance, a degree-six neighbor contributes as much as two leaves. Every tested degree list with sum at most nine can be realized in at most ten vertices by attaching j−1 leaves to each neighbor of degree j [105.05–06].

Even with k≥2 neighbors fixed, compare k copies of d≥2 to one a=k(d−1) and k−1 ones. The equality

    1/(b−a)+(k−1)/(b−1)=k/(b−d)

has candidate b=d[1+(k−1)a]−ka, usable whenever safe. This gives 16 for k=2 and d=4. As both parameters diverge the ratio b/(kd)² tends to one.

**Theorem.** No polynomial in tree order bounds all safe real first biases at which two distinct radius-two trees of equal order and equal root degree give identical second readings [105.07].

For k,h positive integers let D(k,h) have signed multiplicity (−1)^(k−i) binom(k,i) at degree 1+ih for 0≤i≤k. Combine equal degrees in D(r+1,m)−D(r,1) for r,m≥2 and use its positive and negative parts as separate lists. Finite differences of order at least two annihilate affine functions. Thus both lengths and degree sums agree. The lists differ at the largest degree. Their common tree order satisfies

    n≤1+3·2^r[1+(r+1)m].

Writing x=b₀−1, the sum associated with D(k,h) equals k!h^k/∏_{i=0}^k(x−ih), by equality of residues and decay at infinity. The ratio for D(r+1,m) and D(r,1) is

    R(x)=T/(x−(r+1)m) ∏_{i=1}^r (x−i)/(x−im),    T=(r+1)m^(r+1).

Above (r+1)m all factors are positive and decreasing. The ratio falls from infinity to zero, with R(T)>1. For m=2^r and any fixed δ>0,

    R((1+δ)T)≤[1−(r+1)m/((1+δ)T)]^(−r−2)/(1+δ) → 1/(1+δ).

Consequently the unique crossing satisfies x/T→1. Since log n≤2r log 2+O(log r), the first bias satisfies log b₀≥(1/(4 log 2)−o(1))(log n)² and is eventually safe. Equal neighbor sums persist through every safe choice of second bias. The crossing may be nonintegral.

Direct summation with compressed multiplicities gave opposite endpoint signs in all five retained brackets. For r=2,m=3 the 27-vertex example crosses between 82 and 163. For r=12,m=4096 the order is 109,070,337 and the bracket runs from 1+13·4096^13 to 1+26·4096^13.

### 3.4. An explicit degree decoder

Known maximum degree D≥2 permits a catalog-free two-tick design. Let q be the product of primes strictly below D, using one for the empty product. Set c=D+2, b₀=c+1/q, b₁=c and

    L_j=1+(c−j)q,    P=∏_{j=1}^D L_j.

Each L_j>D since every prime divisor of q+1 is at least D and c−j≥2. A common prime divisor of two L_j would divide their index difference and hence q, which is impossible. For neighbor multiplicities m_j the final value y gives the integer

    N=(c−1/y)P/q=Σ_j m_j P/L_j.

Reduce modulo L_j and multiply by the inverse of P/L_j. The least nonnegative representative equals m_j because m_j≤D. This recovers the two-hop tree, or the neighbor degree histogram for a general simple graph. For D=3 one obtains q=2 and L=(9,7,5). One neighbor of each degree gives N=143 and y=315/1289 [105.08].

The bound y≥1/c gives a minimum spacing q/(c²P) between distinct outputs. With exact updates and final error |e|≤q/(8c²P), one has y+e≥1/(2c). Substitution into the reciprocal changes N by at most 1/4, permitting direct rounding. Trials at D=3,5,10,20,40,80 used both one neighbor of each degree and D leaves. At D=80 the doubling schedule reached 8192 trits for the interval calculation including the error allowance.

A simpler protocol repeats a single bias. At 17+1/30030, fifteen ticks distinguished all 376,464 rooted trees through order sixteen. The interval census had zero unresolved adjacent pairs among distinct colors at each tick. The final spacing was at least 3883688391262375430293575649558616758578 / 3^160, again with the smallest box gap between consecutive endpoint paths [105.09]. Whether repeating the first bias of the degree decoder suffices at arbitrary depths for fixed D remains open [105.12].

## 4. One linear drive on a known tree

In a linear experiment solve (xI−A)y=e_v and read R_v=y_v at the driven port. The branch elimination rule resembles the update in §3. Here the branches are eliminated from their tips in a single linear system. A harmonic realization with angular frequencies in rad/s and mass-normalized coupling κ in s⁻² has equation

    ü+ω₀²u−κAu=κ e_v cos(ωt),    x=(ω₀²−ω²)/κ.

Use unit drive length, assume ω₀²>κλ_max(A), and take the forced component without damping at a nonsingular drive. The analysis below uses dimensionless x. The relation to ω requires a nonnegative squared frequency.

### 4.1. A sharp uniform threshold

**Theorem [105.16–17].** For a known tree with h≥3 arms of arbitrary positive integer lengths at one center, put

    z₀=1−√((h−2)/(h−1)),    x₀=√z₀+1/√z₀.

Every x≥x₀ distinguishes all port positions up to symmetry and the nine-vertex exception. No smaller threshold works uniformly over the lengths. On a given tree a lookup table tolerates absolute readout error strictly below half its smallest distinct gap.

Write x=t+1/t with 0<t<1 and z=t². For x≥x₀ we have z≤z₀<3/10. The inverse pivot from an arm of length j is

    r_j=P_{j−1}/P_j=t(1−z^j)/(1−z^{j+1}),    r₀=0.

Eliminating a vertex applies r↦1/(x−r). Thus 1/x≤r_j<t for nonempty arms. Since (h−1)z<1, x>ht and eliminating all arms leaves a positive center pivot. The matrix is positive definite. At any edge cut the outward side has response below t. The center side starts with sum at least (h−1)/x>t from the other arms, so its inverse pivot exceeds t. This inequality persists along the arm. Rejoining divides the two responses by the same positive factor one minus their product. Hence readings strictly decrease toward each tip.

Compare different arms at center distances p≤q with remaining lengths A,B respectively. Write H for the sum of the other h−2 arm responses. Then (h−2)/(1+z)≤H/t<h−2. Eliminating those arms leaves a path with center diagonal x−H. Its two deleted determinants in order are

    P_A(P_{p+q+B}−H P_{p−1}P_{B+q}),
    P_B(P_{q+p+A}−H P_{q−1}P_{p+A}).

By P_{i+j}=P_iP_j−P_{i−1}P_{j−1}, the second minus the first is U−HV, where

    U=P_{B−A−1}P_{p+q−1},
    V=P_A P_B P_{q−p−1}+P_{p−1}P_{q−1}P_{B−A−1}.

Use P_{−1}=0 and P_{−j−2}=−P_j. The common denominator reduces equality to U=HV. For A=B this forces p=q, an exchange symmetry. Otherwise put T=tV/U. Its second summand is

    J=z(1−z^p)(1−z^q)/[(1−z)(1−z^{p+q})]<z/(1−z).

For A>B or p=q the first summand is nonpositive, so (H/t)T<1. For A<B and p<q that summand is

    L=z^{p−A}(1−z^{A+1})(1−z^{B+1})(1−z^{q−p})
        /[(1−z)(1−z^{B−A})(1−z^{p+q})].

If p>A, we have L<z/(1−z)². Adding the bound for J gives (H/t)T<(h−2)[(1−z)^(−2)−1]≤1. This last inequality selects the threshold. If p<A then L≥(1−z)²/z and (1−z)²>z(1+z), giving (H/t)T>1. For p=A and h≥4 use L≥(1−z)² with z≤1−√(2/3)<1/5 to obtain the same strict lower conclusion.

Take p=A and h=3, with remaining arm length c. The displayed factors show that T strictly increases with q and decreases with B. Also H=r_c increases with c. The lower limit at q=p+1 and B→∞ is

    (1−z^{p+1})²/[(1−z)(1−z^{2p+1})].

For p≥2 this exceeds 1+z because z²>2z^{p+1}. For p=1 and q≥3 the limiting value at q=3 exceeds 1+z by z(1−z−z²+z⁴)/(1−z⁴). Both bounds exceed or meet the required comparison with t/r₁=1+z, strictly excluding equality. For p=1,q=2,c≥2 the limit is (1+z)²/(1+z+z²), greater than t/r₂=(1+z+z²)/(1+z) since z−z³−z⁴>0. This leaves p=1,q=2,c=1. The nine-vertex identity gives B=3 and strict monotonicity excludes every other B.

### 4.2. Approach to the threshold

Take arms of lengths 2p−1, 3p and h−2 copies of p, and compare positions at p and 2p on the first two arms. Thus A=p−1,B=p. Substitution with w=z^p gives (H/t)T as

    f(z,w)=(h−2)(1−w)/(1−zw) · z/(1−z)²
           · [(1−w)²(1−zw)+(1−z)(1−w)(1−w²)]/(1−w³).

At w=0 this equals (h−2)[(1−z)^(−2)−1]. At (z₀,0) its value is one and the derivatives in z and w respectively are

    2(h−2)/(1−z₀)³,    −(h−2)z₀(5−3z₀+z₀²)/(1−z₀)².

On a compact neighborhood inside (0,1/(h−1)), both z^p and pz^{p−1} vanish uniformly in the limit. Thus the composite converges with its derivative and has exactly one crossing of one there for large p. Applying the mean value theorem from z₀ yields

    z_p=z₀+(K+o(1))z₀^p,    K=z₀(1−z₀)(5−3z₀+z₀²)/2.

These collisions approach x₀ from below in a region of positive pivots. Direct recursive elimination with normalized response u↦1/(1+z−zu) independently bracketed the crossings. For every h in {3,4,8,32} and p in {16,32,64,128}, first minus second normalized response had negative sign at z₀+(K−10⁻⁶)z₀^p and positive sign at z₀+(K+10⁻⁶)z₀^p using outward rounding at 12p+96 trits.

### 4.3. Blind frequencies inherited from a smaller tree

Three cases excluded from the identical-echo classification had the same nonzero residual at x=3. Comparing the entire polynomials identifies an infinite family of exact single-drive coincidences [105.13–15]. Write S(a,b,c) for a three-arm tree and F_m for the characteristic polynomial of S(1,2,m−4), m≥5. With ports at distances p,q on the first two arms the second deleted polynomial minus the first is −F_m in every row.

| Arms | (p,q) | Roots of F_m excluded by singularity |
|---|---|---|
| 2,m+2,2 | 1,2 | ±1 when 3 divides m |
| 2,m+3,1 | 1,3 | none |
| 4,m+5,1 | 2,3 | roots of x⁴−3x²+1 when m≡4 mod 5 |

At m=9 the original nine-vertex spectrum thus yields 7, 9 and 5 blind values on trees of orders 16, 16 and 20. Each admits x=3 as a distinguishing drive. A connected tree of maximum degree three with leaves has spectral radius strictly below three, by propagating equality from a maximal absolute eigenvector entry.

To derive the identity, substitute H=P_{c−1}/P_c into the deleted difference of §4.1 and multiply by P_c. Each term depends on m via a single path factor. The difference obeys the recurrence H_{m+1}=xH_m−H_{m−1} with values x−x³ and −1+3x²−x⁴ at m=3,4 in all three rows. These are −F₃ and −F₄ by backward extension from F₅=P₅−x and F₄=P₄. Each F_m has simple roots. A nonzero center value uniquely determines the arms since a singular path block would require its eigenvector to vanish at an endpoint. For zero center value at most two arms can support the given eigenvalue, since P₁ and P₂ are coprime. The center equation removes one dimension. Real symmetry gives simplicity.

For the full polynomial G_m of each row the same recurrence makes W=F_m G_{m+1}−F_{m+1}G_m independent of m. Consecutive F are coprime by reduction to F₃,F₄. Thus at a root of F_m, singularity is equivalent to W=0. Expanding at m=5 with χ(S(a,b,c))=P_{a+b+1}P_c−P_a P_b P_{c−1} gives, with y=x², in row order,

    (y−1)²(y⁴−8y³+18y²−9y+1),
    P₆(x)(y³−5y²+4y−1),
    P₄(x)(y⁶−11y⁵+43y⁴−72y³+51y²−14y+1).

The middle cubic is minus the invariant F_m²+F_{m+1}²−xF_m F_{m+1} and cannot vanish at a zero of F_m. The remaining quartic and sextic are irreducible over the rationals. Modulo two the reductions y⁴+y+1 and y⁶+y⁵+y⁴+y²+1 have no monic divisors of positive degree up to half their degree. Both are negative at 41/10, hence each has a larger real root. Every squared root of F_m lies below 41/10. Indeed for x≥√(41/10) the ratio F₄/F₃=x−2/x−1/[x(x²−1)] increases and already exceeds r=(x−√(x²−4))/2 at the endpoint, where the ratio is 551/(310x). The recurrence u↦x−1/u preserves u>r. Bipartiteness covers negative x. Removing a possible factor x by parity therefore gives a polynomial in y divisible by neither irreducible factor.

At a root x=2cos(kπ/(s+1)) of P_s, advancing by s+1 multiplies any recurrence solution by (−1)^k. The monic gcds with F_m over one period starting at m=5 are

    s=2    1, P₂, 1
    s=6    1, 1, 1, 1, 1, 1, 1
    s=4    1, 1, 1, 1, P₄.

These give precisely the exclusions in the table.

## 5. Reconstructing unknown arms from a loaded junction

We now assume only one junction c of degree 3≤h≤D with known upper bound D. The port and tree are both unknown. Loading c requires a selective element, which may be installed locally by degree. Two designs recover the rooted tree from one drive without enumerating candidates. In both, set z=t² and x=t+1/t as before.

### 5.1. A complex reading with loss

**Theorem [105.21].** At any x≥(D+1)/√D, the complex reading R=y_v in

    (xI−A−i e_c e_cᵀ)y=e_v

determines the rooted tree. With time dependence exp(−iωt), this corresponds to junction damping γ in s⁻¹ calibrated by γω/κ=1 at the chosen positive angular frequency. Phase is measured relative to the drive.

Put S=x−1/R. At a center port S=H+i with H the sum of r_j over all arms. Otherwise write p≥1 for center distance, a≥0 for distance to the outer tip and H for the sum over all other arms. The path recurrence with f(u)=1/(x−u) gives

    S=r_a+f^p(H+i)
     =r_a+r_{p−1}+1/[P_{p−1}²(λ−i)],    λ=x−r_{p−1}−H.

Here f^p denotes iteration. The second equality follows from P_j²−P_{j−1}P_{j+1}=1. Since z≤1/D, x−Dt≥t>0, so λ≥t.

**Distance.** A center port gives Im S=1. Otherwise

    1/P_p² < Im S=1/[P_{p−1}²(1+λ²)] < 1/P_{p−1}².

For p=1 use λ≤x−2/x and 1+(x−2/x)²<x². For p≥2 use λ≤x−3/x and 1+(x−3/x)²<1/z<(P_p/P_{p−1})². The first strict inequality here reduces to 3z−4z²+z³−z⁴>0 for 0<z≤1/3. Thus take the first positive p with P_p² Im S>1.

**Tail.** Away from the center recover

    λ=√(1/(P_{p−1}² Im S)−1),
    H=x−r_{p−1}−λ,    r_a=Re S−r_{p−1}−λ Im S.

The strictly increasing sequence r_a identifies the tail, hence the full length p+a. At the center take H=Re S.

**Remaining arms.** If H has m summands, m−1<m/(1+z)≤H/t<m gives m=⌊H/t⌋+1. Put d=m−H/t. For j=1,2,… define

    e_j=1−r_j/t=(1−z)z^j/(1−z^{j+1}).

Read ⌊d/e_j⌋ arms of length j and subtract their total deficit from d. The remaining contribution of longer arms is strictly below e_j since e_{j+1}/e_j<z≤1/D. Stop once m arms have been assigned.

At t=1/2 and D=4 the two ports of §1 give

    7726430/13122403 + i·1690000/16871661,
    25727290/39367209 + i·462400/16871661.

The decoded triples (p,a,other lengths) are (1,1,(1,5)) and (2,3,(1,2)). Independent elimination on explicitly built graphs followed by exact decoding at t=1/√D recovered 4,232 cases through order 18 at D=4, 5,426 through order 16 at D=9 and 2,555 through order 14 at D=16. These 12,213 trials include overlap between sweeps.

### 5.2. Sharpness and a missed finite bracket

At a center port compare D arms of length j+1 with one of length j and D−1 of length 2j+1. Equal sums require e_j+(D−1)e_{2j+1}=D e_{j+1}, which simplifies to

    1−Dz+(D−z)z^{j+1}=0.

At z₀=1/D the expression is positive. It converges with its derivative to 1−Dz near z₀, giving a root z_j=z₀+(1−z₀²+o(1))z₀^{j+1} by the mean value theorem. The corresponding drives approach the threshold from below. The center load keeps both readings finite and any common change of that load preserves equal branch sums [105.22].

At D=3,4,9,16, testing normalized displacements 1−z₀²±10⁻⁶ gave signs +,− for D r_{j+1}−r_j−(D−1)r_{2j+1} at j=16 and 64. All four j=4 tests gave +,+ [105.24]. Retaining the z dependence of the fifth power resolves the missed brackets. On [1/D,2/5] the derivative is bounded above by D(−1+5(2/5)^4)<0 and the endpoints have opposite signs. After 72 bisections the D=3 root lay in

    [23885942442007125649861/70835497243044678205440,
     11942971221003562824931/35417748621522339102720].

The same procedure enclosed the other three early roots [105.52].

### 5.3. Complex precision

For fixed D,x in the theorem, bound the distance of every vertex from the port by L. The smallest spacing of distinct rooted types is Θ_{D,x}(z^L) [105.23]. In particular at the cutoff the error scale is D^−L. Closed error disks must have radius below half the smallest gap, which nearest-candidate decoding attains in this finite class.

To bound S, the center is separated from other ports in imaginary part by at least 1−1/(1+t²). For 1≤p<q the imaginary gap is at least 1/P_{p−1}² times the smaller of

    1/[1+(x−2/x)²]−1/x²,    1/[1+(x−3/x)²]−z.

Both are positive and 1/P_{p−1}²≥(1−z)²z^{p−1}. At fixed p, distinct values of H differ by at least a positive constant times z^{L−p}. Different counts have normalized gap at least 1/(D+1). For equal counts cancel common arms. With M arms left on each side and j the shortest remaining length, the normalized deficit gap is at least

    e_j+(M−1)e_{L−p}−M e_{j+1}.

This is at least e_{L−p} for M≥2 and at least (1−z)e_j for M=1. At p>0 the derivative of Im S in H is at least 2t/[P_{p−1}²(1+x²)²]. At p=0 the real part reads H directly. For equal p,H the path increments r_{a+1}−r_a=1/(P_a P_{a+1})≥t(1−z)²z^a separate tails. Finally |R−R′|=|S−S′||RR′| with |R|≥1/(2x+1) from the formulas above. Center-rooted arms (1,1,L−1) and (1,1,L) attain the matching upper order since |R|≤1 and the change in S is at most t z^{L−1}.

### 5.4. One real reading with increased stiffness

A second protocol uses a real increase κK/t in mass-normalized junction stiffness. Choose

    0<z≤1/(8D),    K=√(3D)−1,
    R=[(xI−A+(K/t)e_c e_cᵀ)⁻¹]_{vv}.

This scalar determines the rooted tree [105.25–26]. Put E=2−(x−1/R)/t and u=H/t. At the center E=2+K/z−u>2, so the preceding arm decoder applies. Otherwise

    E=e_a+C(u),    C(u)=z^{p−1} U/(1+sU),
    U=K−z(u−1),    s=(1−z^p)/(1−z).

Indeed the normalized deficit propagates by d↦zd/(1+zd) from initial value 1+K/z−u. On 1≤u≤D one has K−1/8≤U≤K, 1≤s≤24/23 and √(2D)≤1+sU≤2√D. Therefore

    z^{p−1}/2<C(u)≤z^{p−1}K/(K+1),
    z^p/(4D)≤−C′(u)≤z^p/(2D).

The noncentral reading has E<2. Locate the unique r with z^r/2≤E≤2z^r. It is min(a,p−1). If a=r then E≥(1−z)z^r. Otherwise E≤[K/(K+1)+z]z^r, smaller since 2z<1/(K+1). In the first case subtract the tail and locate p from the interval for C. In the second case p=r+1 and a≥p.

Read the total remote count m at stage j=0 from candidate intervals m−m e₁≤u≤m. Subsequently subtract known deficits from m to obtain the current upper bound on u. If M arms are unassigned and l of them have length j≥1, deduct l e_j and allow a further deficit between zero and (M−l)e_{j+1}. At each stage j≥0 with tail unresolved, first distinguish a=p+j from a>p+j. The remote range has width at most z^{p+j}/2 by the derivative bound, taking e₀=1. Tail options differ by at least (1−2z)z^{p+j}. Subtract the tail when identified.

Adjacent remote digits have u intervals separated by at least (1−Dz)z^j since M≤D−1 and e_j≥(1−z)z^j, with the count case following from m≤D−1. The corresponding C gap is at least 7z^{p+j}/(32D). Any still unresolved tail contributes at most z^{p+j+1}, leaving at least 3z^{p+j}/(32D). Select the unique compatible digit and stop when all lengths are assigned.

For eccentricity at most L, an interval for E narrower than 3z^L/(32D) suffices. The last test has p+j≤L and the initial margins are larger since 1/(K+1)−2z>3/(32D). With exact drive and load, sufficient absolute readout accuracy is

    ε=t³ z^L/[128 D (1+K+z)²].

The positive Schur complement gives R≥1/(x+K/t). A radius-ε interval around the observed reading stays above half this bound. Mapping its endpoints to E gives width at most 8ε(1+K+z)²/t³. Center arms differing at lengths L−1 and L again require order z^L.

Outward interval trials recovered 1,863 cases through order 18 at (D,t,K)=(3,1/5,2) and 1,662 through order 13 at (12,1/10,5). The example (1,1,(1,5)) used ε=1/108300000000000. A tail of 100 with two remote arms of length 100 was recovered at 552 trits.

## 6. Two junctions and the cost of a shared setting

### 6.1. Exact reconstruction

Let Π indicate the vertices of degree at least three. With at most two such vertices, measure the diagonal inverse R(u) of xI−A+uΠ at the unknown port. Use 0<t≤1/√D and five distinct nonnegative loads with x+u≥2√(D−1). For b=√(D−1), elimination toward the port keeps nonroot pivots at least b. Ordinary vertices have at most one child and x−1/b>b. Junctions have at most D−1 children and 2b−(D−1)/b=b. The final pivot is bounded below by x−2/b or 2b−D/b, both positive [105.46]. The arm-decoding bound alone would allow a larger class of drives. The 39-vertex failure and recovery under this positivity condition are treated in the accompanying study of multiple junctions [105.47].

Write S=x−1/R. By expansion in the loaded diagonal entries both numerator and denominator have degree at most two in u. Five values determine the function since cross differences have degree at most four. One may interpolate with a monic denominator starting at the smallest possible degree. At rational x the single exact field value at u=2D+2^(1/5) also suffices by the degree-five minimal polynomial. For only one junction, degree three suffices and u=2D+∛2 works [105.27,105.49c].

Set w_j=1/P_{j−1}² for j≥1. Eliminating a path of d edges between retained endpoints subtracts r_{d−1} at both endpoints and leaves coupling magnitude 1/P_{d−1}. Write λ_i for x less all the incident path and arm subtractions at junction i after retaining the port. The resulting formulas give the following reconstruction.

* At a junction S=−u+H for one junction and S=−u+H+r_{d−1}+w_d/(u+λ₂) for two junctions separated by d. The residue identifies d, leaving both ordinary arm sums known.
* On an exterior arm at distance p from the near junction with remaining tail a,

      S=r_a+r_{p−1}+w_p/[u+λ₁−w_d/(u+λ₂)].

  Omit the innermost fraction if there is no second junction. The coefficient of 1/u at infinity identifies p and the constant identifies a. Divide w_p by the nonconstant remainder, remove the linear and constant terms and read off d and λ₂ if present. Here λ₁=x−r_{p−1}−r_{d−1}−H₁ and λ₂=x−r_{d−1}−H₂ in the two-junction case.
* Between junctions at distances p≤q the reading gives

      S=r_{p−1}+r_{q−1}+w_p/(u+λ₁)+w_q/(u+λ₂).

  The coefficient w_p+w_q identifies both distances even when the poles coincide. Indeed w_{j+1}/w_j=r_j²<1/D. The intervals [w_p,2w_p] are disjoint, and the lower endpoint indicates a single side. Distinct residues attach the poles to their sides, with an exchange allowed at equal distances. A single pole with the two-side mass gives a common λ.
* A constant S indicates a path. Decode its positive side lengths by §5.1 and fill missing sides by zeros. This includes a singleton.

Ordinary arm sums in all cases decode as in §5.1, with zero for an empty sum. For a merged example take x=5/2, p=1,q=2 and three unit arms on the first side and two on the second. Here λ₁=λ₂=13/10 and S=2/5+(29/25)/(u+13/10). The readings at u=0,…,4 are 130/157, 230/367, 330/577, 430/787 and 530/997. Counting poles would lose one junction. The mass 29/25 recovers both distances. This example uses local positivity below the general envelope. Exact elimination verified positive minimum pivots in all twelve retained smaller pilots [105.54]. Seven nonpath reconstructions also had independent matrix enclosures of all 35 readings at 96 trits.

### 6.2. Common and separate controls

**Theorem [105.40–41].** Assume exactly two junctions, port eccentricity at most L and 0<z≤1/(100D). At five fixed distinct nonnegative common loads the least maximum-coordinate gap between distinct rooted trees is Θ(z^{2L}). At the Cartesian product of the same five loads controlled independently the gap between distinct junction-labeled rooted trees is Θ(z^L). Constants may depend on D,t and the settings.

For the upper bounds place the port midway between junctions two edges apart. Give each junction arms n=L−2 and n+1. Compare against grouping both short arms together and both long arms together. With δ=r_{n+1}−r_n and a=x−r_n−r_{n+1}, the two incident sums at common load are

    2/(a+u),    1/(a+u+δ)+1/(a+u−δ).

Their difference in magnitude is 2δ²/[(a+u)((a+u)²−δ²)]. Since δ has order z^L the common response loses the entire linear term. Independent bounded settings give differences at most of order z^L.

For the lower bounds let g be the maximum observed gap. The pivot bounds make the S and R gaps comparable uniformly in L. The determinants in §6.1 before pole cancellation give monic denominators of degree at most two with uniformly bounded coefficients. Multiply a difference by both denominators. Its five samples bound the coefficients of the resulting degree-four polynomial by a constant times g, by fixed interpolation. Monic division then controls differences of Laurent coefficients through u^−4 by the same order. For separate loads the denominators are multiaffine principal determinants with coefficient one on the product of the variables present. Substitution of reciprocal variables and clearing powers gives denominator constant one. Interpolation on the grid controls the fixed expansion coefficients in both variables. Neither extraction requires a lower bound on pole separation.

The linear term detects a junction port. Unequal masses comprising one or two w terms have gap at least a constant times z^L by canceling common terms and using w_{j+1}/w_j<z. The constant fixes the exterior tail once p is known. At a junction the constant and the coefficients w_d,−w_dλ₂ suffice by the arm separation bound. On an exterior arm the first four coefficients from order u^−1 are

    w_p,    −w_pλ₁,    w_p(λ₁²+w_d),    −w_p(λ₁³+2λ₁w_d+w_dλ₂).

For fixed p, the second coefficient controls the correction w_pλ₁² in the third since λ₁ is bounded. Thus differing d give a detectable difference of order at least z^L in w_p w_d. At fixed d the near arm lengths are at most L−p and the far lengths at most L−p−d. The weighted changes of λ₁ and λ₂ are therefore detectable at the same scale by §5.3. With separate controls the leading variable identifies orientation and each connector term is read independently, completing the independent lower bound.

For a common setting and p=q on the connector, the first two moments divided by the common weight give the sum and squared spread of the two λ values. A distinct sorted pair differs in at least one coordinate by order at least z^{L−p}. Either the sum changes on that scale or the nonnegative spread does. Squaring the latter retains at least the square of that scale. Restoring w_p gives a lower bound of order z^{2L}.

### 6.3. Unequal connector distances

For p<q the controlled moments are w_pλ₁^j+w_qλ₂^j for j=1,2,3. If just one λ changes, the first suffices. Otherwise pad the ordinary arm lists to D with zero lengths. Let α,β be the first differing length indices on the respective sides, bounded by L−p,L−q. After a common factor t(1−z), the changes are

    A(z)=Σ a_j z^j/(1−z^{j+1}),    B(z)=Σ b_j z^j/(1−z^{j+1}),

with signed count differences of absolute sum at most 2D on each side. Their coefficients are integers bounded by 2D, so the first nonzero term dominates and their sizes are comparable to z^α,z^β. Up to the factor t(1−z)³z^{p−1}/[(1−z^p)²(1−z^q)²], the first moment change is

    E(z)=(1−z^q)²A(z)+z^{q−p}(1−z^p)²B(z).

The coefficient bound 16D gives relative tail at most 16Dz/(1−z)<1/2. Unless p+α=q+β the leading term suffices. Write their common value as M and r=L−M.

Normalize by total mass and put c=w_p/(w_p+w_q). The mean μ=λ₂+c(λ₁−λ₂) and third central moment c(1−c)(1−2c)(λ₁−λ₂)³ are polynomial combinations of bounded normalized moments. If the mean changes by at least half the second-side change it suffices. Otherwise the signed spread changes by at least half that change. Using |s³−t³|≥|s−t|³/4 and w_q/w_p<z gives g bounded below by a positive constant times w_q z^{3β}. This suffices when q+3β≤2L.

In the remaining range β>q+2r. Through degree β the series E/z^α agrees with

    f=(1−z^q)²A₀+(1−z^p)²B₀,
    A₀=Σ a_{α+i}z^i,    B₀=Σ b_{β+i}z^i.

Both polynomials A₀,B₀ have degree at most r and nonzero constants. The first additional harmonic occurs at β+1 with coefficient b_β because α>β. If q≤r then deg f≤2q+r≤q+2r. Even if f vanishes identically, the surviving harmonic gives weighted exponent M+β≤2L.

For q>r suppose f vanishes through q+2r. If 2p≤r then retaining degrees through q+r forces the identity (1−2z^q)A₀+(1−z^p)²B₀=0. The two multipliers are coprime by the moduli of their roots. Thus 1−2z^q divides B₀, impossible by degree. If p>r the coefficient at p is already −2B₀(0). In the remaining case 2p>r and p≤r, divide all coefficients of both polynomials by their largest common power of two and reduce modulo two. Vanishing through r forces A₀=B₀ modulo two. Their common reduction is nonzero. The remaining sum (z^{2p}+z^{2q})A₀ has a surviving term no later than 2p+r≤q+2r. This contradiction completes the bound. A preliminary rank search modulo 1009 found no failures through r=50 in its restricted range [105.45].

### 6.4. Measuring a small gap

In the upper-bound construction add u to the first junction alone. The incident-sum gap for u=0 or 1 is

    δ(u+δ)(2a+u)/[a(a−δ)(a+u)(a+u+δ)].

Multiplying by both responses converts this to the port gap. The first implementation used u+2δ and failed its direct fraction check immediately [105.43]. The corrected expression passed independent exact comparisons through L=64. At t=1/20,D=3 the interval calculation used L=4,16,64,256,1024 with 100 trits and

    δ=t(1−z)²z^n/[(1−z^{n+1})(1−z^{n+2})].

At L=1024 the common zero-load gap was enclosed in [3.8396864326005740,3.8396864326005741]×10^−5328. With one extra unit the enclosure was [1.4486887101526009,1.4486887101526010]×10^−2667. Both direct interval subtractions included zero [105.42,105.44]. Changing the representation recovered the gaps numerically. Changing one load increased the actual separation.

## 7. Choosing the experiment

Three different design questions emerge. For a known tree, the threshold of §4 excludes accidental equalities uniformly in the arm lengths. For an unknown one-junction tree, a junction-specific load in §5 recovers the arm lengths as well as the port. With two junctions a common sweep still suffices, while independent settings improve the worst-case precision exponent. The synchronous experiment in §3 works at arbitrary branching depth provided one can program the biases and has a finite catalog. A single repeated bias at arbitrary depth remains an open alternative.

There is also a way to avoid accidental unloaded coincidences for bounded branching without classifying the rooted trees [105.29,105.49b]. With at most J junctions put B=JD+2, C=2^B[3(D+1)]^J and H=2C². Multiply each full or deleted determinant of order n at x=t+1/t by t^n(1−t²)^B. Its coefficient absolute sum is at most C. Indeed the forest expansion uses only fixed vertices and edge transpositions. Choose the edges matched to junctions in at most (D+1)^J ways. Each such edge contributes −t² and each unmatched junction gives 1+t². At most B path components remain after deleting the junctions and possibly the port, since matched ordinary neighbors truncate these paths at their ends. A path of length l in vertices contributes (1−t^{2l+2})/(1−t²). Clearing all denominators costs at most 2^B in coefficient norm. Cross differences thus have norm at most H. Remove any initial powers of t. The rational root test excludes every reduced rational t in (0,1) whose numerator exceeds H, since the nonzero constant coefficient would have to be divisible by that numerator. Such choices are dense in any safe interval. Exact rational-function coincidences persist.

Uniform junction loading can preserve whole families of these identities [105.49d]. Replace each original edge by d≥2 edges and pad every original vertex to a common degree h≥3 at least the original maximum by adding arms of length d−1. Eliminating the intervening paths gives

    (x+u−h r_{d−1})I−A_original/P_{d−1}.

Thus equal original rooted responses remain equal under the new common load. Even three junctions admit a smaller obstruction [105.30]. Join L,C,R in sequence with k+1 edges in each gap, k≥2. Attach two leaves at each junction and a further arm of length k−1 at R. Ports one edge from C toward L and k edges from C toward R agree under the common sweep. The companion study of junction controls gives the derivation. In the k=2 example a separate left tag at the coded settings of [105.37–39] splits the ports. Converting the readings separately at 12, 24 and 48 trits left their difference unresolved. Subtracting exact fractions first gave magnitude in [2.828056566495917,2.828056566495918]×10^−4151 at 48 trits. A numerical change of order preserves an exact difference that would be unavailable from already rounded observations.

## Source and reproduction guide

References [105.nn] denote ONE-nn in the Run 105 register. The source directory relative to this run's ONE report is `../../../../Run_105/duck_run_20261226T034032Z/peers/ONE/`. Consult `RESULTS_INDEX.md` and `REPORT.md` §§II–VI there, with the positivity correction in §I. These are discrete network inverse problems. All numerical examples here use the retained Run 105 evidence.

* §§1–2 use `echoes.py`, `twins.py`, `spider.py`, `atthree.py`, `unknown.py` and their same-stem logs, with `cross.log`. The generator `spectral.py` produced `ONE_TREE_A.json` and `ONE_TREE_B.json`. The exact submissions and records are `ONE_TREE_A.submitted.json`, `ONE_TREE_B.submitted.json`, `ONE_TREE_A.return` and `ONE_TREE_B.return`. The native operation was GEN3_PARAMETRIC_CHARPOLY.
* §3 uses `reciprocal.py`, `schedule.py`, `alias.py`, `allalias.py`, `resonance.py`, `readout.py` and their same-stem logs. The larger fixed-bias command was `python3 -Bu deep.py 16 160` with output `deep16.log`.
* §4 uses `cutoff.py`, `defects.py`, `family.py`, `poles.py`, `wronskian.py`, `factors.py` and `irreducible.py` with same-stem logs and the extended `norm.log`. The unavailable optional symbolic package led to enumeration by exact polynomial division.
* §5 uses `loss.py`, `boundary.py`, `short_root.py` and `realprobe.py` with same-stem logs. §6 uses `double.py`, `matrixcheck.py`, `original_pivots.py`, `shiftcheck.py`, `rate.py` and `rate_fixed.py` with same-stem logs. The empty `shiftcheck.log` records no rank failures in the tested range. The first rate script retains the failed check. §7 uses `coded.py` and `coded.log`.

Unless arguments are specified the retained Python entry points run with `python3 -B` and the script name in the source environment. Outward integer endpoints at scale k are divided by 3^k, except where the record explicitly reports scientific notation.
