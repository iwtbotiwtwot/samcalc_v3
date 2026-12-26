# Reading a rooted neighborhood through reciprocal feedback

Sean Brady  
26 December 2026

## Abstract

A common sequence of scalar biases and one terminal observation recover a rooted ball in a finite tree. The depth bound is sharp. We give deterministic schedules, a histogram decoder with an explicit error margin, and collisions at biases larger than every polynomial in tree size.

## §1 | First collision

The first calculation asked whether a root pulse could identify its position on an unknown tree. Drive a rooted unweighted tree with a unit impulse and update every vertex synchronously by summing its neighbors. Observe only the root. The even-time generating series is E=1/(1−z Σ E_child) by cutting walks at each first return. Odd returns vanish by bipartiteness. Through nine vertices the numbers of rooted trees are 1,1,2,4,9,20,48,115,286. Only the last size has a collision among equal sizes, with exactly one pair

    (()(()((((()))))))    (((()))((()(()))))

where parentheses contain the children. Both give 1,2,6,21,78,298,1157,4538,17918,71061. Indeed E is the root cofactor divided by determinant of I−√z A for adjacency A. Only even powers of √z occur and cross products have degree at most n−1 in z. Agreement through z^n suffices forever, hence every linear input at this port gives identical output by superposition. Recursively enumerating multisets of smaller trees in size/index order visits each type once by unique root decomposition. 

## §2 | Two ticks separate the twins

Change the update rule while retaining one readout. Give every vertex the same programmable response, with synchronous initial x=1 and x_v(t+1)=1/(b_t−Σ_{u~v} x_u(t)). Only root x is measured. These are dimensionless discrete network variables. Bias b_t>Δ+1 for maximum degree Δ keeps states in (0,1]. At tick one both roots have degree two. Their neighbor degrees are {1,3} and {2,2}. With first bias b>4 the difference of neighbor sums at tick one is 2/[(b−2)(b−1)(b−3)] by common denominators. Thus the second readout separates for every pair of biases above four, by strict monotonicity. At constant five it gives 4/17 versus 3/13. Independent additive readout errors bounded by ε permit certain discrimination exactly when ε<1/442 by disjointness of closed intervals. We checked every vertex through four updates with 96-trit intervals against exact fractions.

## §3 | Universal one-port tree identification

Use independent global biases as indeterminates. Define C₀=* and C_{t+1}(v) as the multiset of neighboring C_t. Each color determines every earlier color by truncation. The rational state at tick t identifies C_t exactly. For induction, invert the state and subtract from the current bias. For t≥2 this recovers a sum of simple fractions in the preceding bias over the field of earlier biases. Distinct neighboring colors have distinct poles by induction, as their reciprocal responses have numerator one. Residues give multiplicities without cancellation. Tick one directly encodes degree.

For a tree C_t gives the rooted radius-t ball. At each child delete one copy of its parent's color at the appropriate earlier depth from its multiset, available by truncation. Repeat outward, deleting only the incoming edge. Equal copies are interchangeable and a tree has no further identifications. Conversely updates only depend on that ball. Thus for a finite family a single common bias schedule in any open safe box distinguishes all distinct radius-t balls using just the last root value. Indeed finitely many nonzero polynomial differences after clearing denominators cannot cover an open box by their zero sets. Rational choices suffice by density. For at most n vertices t=n−1 suffices and is necessary for n≥2 by comparing endpoint-rooted paths on n−1 and n vertices. This is an implementation of neighborhood refinement. It requires programmable local dynamics and exact readout for the generic statement.

## §4 | Constructing a bias schedule

In a finite candidate catalog include all rerootings. Suppose the current neighbor sums distinguish the next colors. To keep this true one step later, avoid equalities between distinct multisets of next colors after applying the reciprocal with bias b and summing. Each difference is a sum of simple fractions with nonzero integer residues after cancellation. With maximum degree Δ, clearing denominators gives a nonzero polynomial of degree ≤2Δ−1. For M distinct future multisets at most (2Δ−1) binom(M,2) biases are forbidden. Starting with degree sums, successive trials of safe consecutive integers therefore suffice for Δ≥1, using exact comparisons. Outward boxes certify successful choices by separation. Overlap alone leaves that trial unresolved.

For all 1205 rooted trees through ten vertices the schedule 18 then eight 11s separates 10,97,388,760,1026,1153,1195,1204,1205 colors respectively. At 128 trits the final minimum lower bound on spacing is 1202239671940374993458104678023689941277033 / 3^128, between paths of orders nine and ten rooted at an end. Each row records tick, bias, color count, lower gap in grid units and witness pair. The bound uses one representative per color since identical colors have identical exact states. A single final measurement within strictly half this gap of the true value can be decoded by nearest candidate using exact values. This provides a deterministic bias search for the neighborhood refinement related to universal covers in [Krebs and Verbitsky](https://arxiv.org/abs/1407.3175). The reciprocal implementation and schedule are derived here.

## §5 | A dangerous bias can be very large

The first seven trials 11 through 17 in the calculation had overlapping boxes. **§9.** Restricting both trees to the same root degree would miss most of these ambiguities. The first exact search fixed degree and found only b=16 in that range. Removing this restriction found exact equal neighbor sums at all seven and none at 18. Any positive tuple of degrees with sum ≤9 is realized by attaching that many neighbors with their remaining edges going to fresh leaves, using one plus the degree sum vertices. At b=11 one degree-six neighbor equals two leaves in response.

At fixed root degree k≥2 compare k copies of d≥2 to one a=k(d−1) and k−1 ones. Their sums of degrees differ by one. Clearing denominators in 1/(b−a)+(k−1)/(b−1)=k/(b−d) leaves the unique candidate b=d[1+(k−1)a]−ka, valid when above the safe threshold. This gives 16 at k=2,d=4. With k and d both going to infinity the bias divided by (kd)² tends to one. Thus merely increasing the safe bias linearly with network size cannot exclude all larger resonances. These collisions concern the second observation only.

## §6 | No polynomial safety threshold for a two-tick sensor

Two different trees with the same number of vertices and same root degree can give identical final readings even when the bias exceeds every prescribed polynomial in their size. This concerns a real programmable bias. In contrast, a finite search near the operating range always supplies a separating schedule (§4). The observation behind this result was an exact tie at bias 16 in a ten-vertex catalog (§5).

Start all nodes at one. At each tick replace each value simultaneously by the reciprocal of the global bias minus the sum of its neighbors' values. Bias above maximum degree plus one suffices. In two ticks the root reads 1/(b₁−S), where S=Σ 1/(b₀−j) over neighbor degrees j. Thus collisions persist for every safe second bias. Realize each list as a depth-two tree by attaching j−1 leaves per neighbor.

For integers r≥2 and m≥2 put x=b₀−1. Use signed lists D(k,h) with multiplicity (−1)^(k−i) binom(k,i) at degree 1+ih for i=0,…,k. Split D(r+1,m)−D(r,1) into positive and negative parts after combining equal degrees. These are distinct lists with equal lengths and degree sums because differences of order ≥2 kill affine functions. Their common vertex count n is at most 1+3·2^r[1+(r+1)m] by total absolute multiplicity.

Each list D(k,h) contributes k! h^k / ∏_{i=0}^k(x−ih) by matching residues at every simple pole and decay at infinity. Thus the ratio of the two positive difference expressions is

    R(x) = T/(x−(r+1)m) ∏_{i=1}^r (x−i)/(x−im),     T=(r+1)m^(r+1).

Above (r+1)m this decreases strictly from infinity to zero. The unique crossing R=1 gives the desired equality. At x=T the ratio exceeds one. At x=2T it is bounded above by (1−(r+1)m/(2T))^(−r−2)/2, tending to 1/2 for m=2^r as r grows (as an upper bound). The same estimate replacing 2 by 1+δ for any fixed δ>0 shows x/T→1. Since log n ≤ 2r log 2 + O(log r), log b₀ ≥ (1/(4 log 2)−o(1))(log n)². In particular b₀ is safe eventually. No claim of integer equality at this crossing is needed.

The signed endpoint sums were independently evaluated directly as exact fractions and interval arithmetic balls. All five brackets have opposite signs. At r=2,m=3 the 27-vertex trees tie between biases 82 and 163. At r=12,m=4096, n=109070337, the tie lies between 1+13·4096^13 and 1+26·4096^13. The experiment uses compressed multiplicities throughout. Doubling precision reconstructs each term from its integers until the interval excludes zero. There is no time discretization error in this discrete protocol. These endpoint calculations use exact input biases.

## §7 | Read all neighbor degrees directly

There is a constructive alternative to searching for separating biases. Let the degree bound D≥2 be known. Take q the product of primes strictly less than D (empty product one), c=D+2, b₀=c+1/q and b₁=c. Write L_j=1+(c−j)q for j=1,…,D and P=∏ L_j. Each L_j>D because a prime divisor of q+1 is at least D. Each pair is coprime since a common prime would divide the difference of the indices and hence q, impossible. For m_j neighbors of degree j the second readout y yields

    N=(c−1/y)P/q = Σ m_j P/L_j.

Reduce modulo L_j and divide by the invertible P/L_j in that residue system. The representative from 0 to L_j−1 equals m_j since m_j≤D. This recovers the entire two-hop tree without a candidate catalog. In general simple graphs it recovers the neighbor degree histogram. Two distinct outputs are separated by at least q/(c²P) since y≥1/c. To implement direct rounding even with readout perturbation |e|≤q/(8c²P), observe that y+e≥1/(2c), so the error in N is ≤1/4. Bias and updates are assumed exact, with only final readout uncertainty.

Example D=3 gives q=2, L=(9,7,5), P=315. For one of each degree, N=35+45+63=143 and y=315/1289. For D=3,5,10,20,40,80 and histograms all ones or D leaves, the calculation records D,q,bit length of P, trit scale, lower and upper integer endpoints for y (divide by 3^scale), and decoded counts. Exact fractions check noiseless containment. The outward box then includes the entire stated error budget and must map to one rounded integer. The D=80 case required 8192 trits on the doubling schedule, illustrating the cost of this explicit guarantee. The calculator supports the arithmetic. The degree decoder is a new composition in this run.

## §8 | Constant bias census

A fixed bias 17+1/30030 at all fifteen ticks distinguishes every rooted unweighted tree through sixteen vertices by the final reading alone. Enumerate trees as in §1. Moving the root to a child replaces its parent by the remaining tree as a branch, sorted in the same size/index order. At each tick group by sorted neighbor colors, use one interval evaluation per distinct color and compare adjacent boxes sorted by lower endpoint. Rows give tick, colors, least gap in units 3^−160, witness trees and number of unresolved adjacent pairs. All fifteen counts of unresolved pairs are zero. The last row separates 376464 trees with spacing at least 3883688391262375430293575649558616758578 / 3^160, attained as a box gap for the two endpoint paths. This improves the catalog scope of §4. **§10.** Whether the §7 first bias repeated indefinitely is universally sufficient for fixed degree remains open.
