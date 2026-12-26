# Starlike networks with identical echoes

Sean Brady  
26 December 2026

## Abstract

We classify equal rooted responses on starlike trees, including pairs of different sizes. A calibrated loss at the unique junction turns one complex measurement into a full decoder. The drive boundary is sharp and the spacing of rooted types has a precise exponential dependence on the observation radius.

## I. What the unloaded network hides

### §1 | First collision

The first calculation asked whether a root pulse could identify its position on an unknown tree. Drive a rooted unweighted tree with a unit impulse and update every vertex synchronously by summing its neighbors. Observe only the root. The even-time generating series is E=1/(1−z Σ E_child) by cutting walks at each first return. Odd returns vanish by bipartiteness. Through nine vertices the numbers of rooted trees are 1,1,2,4,9,20,48,115,286. Only the last size has a collision among equal sizes, with exactly one pair

    (()(()((((()))))))    (((()))((()(()))))

where parentheses contain the children. Both give 1,2,6,21,78,298,1157,4538,17918,71061. Indeed E is the root cofactor divided by determinant of I−√z A for adjacency A. Only even powers of √z occur and cross products have degree at most n−1 in z. Agreement through z^n suffices forever, hence every linear input at this port gives identical output by superposition. Recursively enumerating multisets of smaller trees in size/index order visits each type once by unique root decomposition. 

### §2 | A nonlinear comparison

Change the update rule while retaining one readout. Give every vertex the same programmable response, with synchronous initial x=1 and x_v(t+1)=1/(b_t−Σ_{u~v} x_u(t)). Only root x is measured. These are dimensionless discrete network variables. Bias b_t>Δ+1 for maximum degree Δ keeps states in (0,1]. At tick one both roots have degree two. Their neighbor degrees are {1,3} and {2,2}. With first bias b>4 the difference of neighbor sums at tick one is 2/[(b−2)(b−1)(b−3)] by common denominators. Thus the second readout separates for every pair of biases above four, by strict monotonicity. At constant five it gives 4/17 versus 3/13. Independent additive readout errors bounded by ε permit certain discrimination exactly when ε<1/442 by disjointness of closed intervals. 

### §3 | One tree, two indistinguishable sensor locations

The §1 twins are the same unrooted tree. From its single degree-three center the arm lengths are 1,2,5. The two probes lie one edge down arm 2 or two edges down arm 5. Adding arbitrary diagonal load g at the probe leaves the characteristic polynomial identical between probes. Direct expansion at either port gives

    x^9−8x^7+20x^5−17x^3+4x − g(x^8−6x^6+10x^4−4x²).

The coefficient of −g is the vertex-deleted polynomial by expansion in the loaded entry. Its ratio to the unloaded polynomial is the diagonal resolvent. Thus a linear load sweep at the port cannot distinguish these positions. 

### §4 | Complete sensor ambiguity law for a starlike tree

Within any finite simple unweighted tree with exactly one vertex of degree ≥3, two root adjacency impulse responses agree only under an automorphism or for the §3 pair. Consequently a linear impulse supplemented by the §2 two-tick readout always identifies the port up to symmetry on a known such tree. [Lepović and Gutman](https://www.sciencedirect.com/science/article/pii/S0012365X01001698) addressed spectra of distinct starlike trees. Here the question concerns positions within one tree.

Let h be center degree. The center is identified by its two-step count. For other ports let distances to center be p≤q and distances to their own outer leaves A,B. Compare the two rays seen from each port to straight paths. The first degree discrepancy at distance d changes the count at time 2d+2 by the degree difference. Indeed the only affected walks then go straight to the discrepancy, traverse one outgoing edge and retrace the route. Identical shorter tails in the two observations cancel exactly. If p=q, unequal tails are detected at their first difference, and equal tails give symmetry. If p<q, a tail shorter than p must therefore be matched identically, in which case the center discrepancy at p remains. Otherwise equality requires h−2−[A=p]+[B=p]=0. Hence h=3, A=p and B>p. The ports cannot be on the same arm since that would give B<A.

The arms now have lengths 2p,q+B,c. Write P_j for the path polynomial on j vertices, P₀=1, P₁=x, P_{j+1}=xP_j−P_{j−1}. Site deletion leaves a tail and a central path with arm c attached. Expanding on the attachment edge gives for the first site

    P_p(P_{p+q+B}P_c−P_{p−1}P_{B+q} P_{c−1})

For the second site it gives P_B(P_{q+2p}P_c−P_{q−1}P_{2p}P_{c−1}). Subtract the first from the second. The path recurrence (or P_j(2cos θ)=sin((j+1)θ)/sin θ) gives the required identity uP_c=vP_{c−1} with

    u=P_{B−p−1}P_{p+q−1},
    v=P_B P_{q−1}P_{2p}−P_p P_{p−1}P_{B+q}.

At x=2, P_j=j+1, so u=(B−p)(p+q)>0 and v/u=1+1/c. Thus F=v−2u≤0, where

    F=B(2pq−p²−3p−q)+q(−p²+3p+1)+p²−p.

For p≥3 the B coefficient at q=p+1 is p²−2p−1>0 and increases with q. At B=p+1 the slope in q is p²+4p>0 and the value for q=p+1 is 2p². This excludes all p≥3. For p=2,q≥4 we have F=B(3q−10)+3q+2>0. For p=1,q≥4 we have F=B(q−4)+3q>0.

For (p,q)=(2,3) or (1,3), F=11−B or 9−B respectively, and F>−u/2. Thus c=1 and B=11 or 9. For (1,2), c=3−12/(B+3), yielding (B,c)=(3,1) or (9,2). Evaluation at x=3 leaves only (1,2,3,1) in p,q,B,c order. The other three residuals all equal −6600. Existence follows from §3. The exploratory integer sweep tested the same deletion equality through 65 vertices at x=2^68. Its early stop uses strict decrease of P_c/P_{c−1} by the recurrence for x>2. The all-size argument above bypasses enumeration.

### §5 | A hidden larger network can imitate a smaller one forever

Now even the tree is unknown. Write [p,A;B] for a root at distance p≥1 from the unique junction, with A edges remaining to the outer leaf and multiset B of other arm lengths. All edges have unit weight. Among all finite unweighted starlike trees, allowing arbitrary junction degree ≥3, the complete list of distinct rooted types with the same adjacency impulse response is

    [1,k;k,k]  ↔  [1,2k+1;k−1,k+1]    for k≥2
    [1,1;1,3]  ↔  [2,5;1,1]
    [1,1;1,5]  ↔  [2,3;1,2].

The first line has sizes 3k+2 and 4k+3. The second has sizes 7 and 10. The third gives two positions on the same nine-node tree. The first two lines show why knowledge of network size matters.

**Existence.** The sum of incident branch responses at the root is x−1/R_v. Set u=r_k using §8 notation. For the large tree r_{k−1}=x−1/u, r_{k+1}=1/(x−u) and r_{2k+1}=(1−u²)/(x−2u) by the path recurrence. Its incident sum is (1−u²)/(x−2u)+u(x−u)/(x−2u)=u+1/(x−2u), the small tree's sum. The two sporadic identities are checked by exact walks through the larger size using the determinant degree bound §1. 

**§6 | How the families appeared.** The numerical check enumerated noncentral ports via exact path messages. At x=3 through size 40 for h=3 there were 48060 different readings and ten repeated entries. The other sweeps (h,size bound,x)=(4,30,3),(5,30,4),(6,26,4) gave 30526,44541,19520 distinct readings and zero repeats. An independent check repeated the h=3 search through 20 at 3,4,5,10,17/6 with five repeats each. Reproduce by calling generate(3,20,x) in the calculation with the same dictionary loop. To distinguish these numerical observations from the full rational identities, the following derivation uses formal series at infinity.

### §7 | Exhaustion of all rooted starlike aliases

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

Thus p=1. The first line of §5 already supplies a partner with k=r+1. Any different partner would have to match that partner as well. For unequal larger tails this would require the smaller of those two partners to have two equal other arms, impossible since each has unequal arms. Equal tails fix the whole tree.

**Exceptional root p=A, g=1.** The remaining possible partner has visible order q=p+1. Write its tail as A′. An ordinary root with A′=q and g′≥2 is impossible because the exceptional next coefficient is at most 2 for n₁=0 and at most 1 for n₁=1, below g′²−g′ at the corresponding leading coefficient 2 or 1. These bounds follow by expanding W through z^{p+2}. Hence A′>q.

We use that equality of root rational functions entails equal largest eigenvalues. For a connected tree a positive top eigenvector contributes a pole at every port by the spectral theorem. Equivalently, above the individual path spectra the top eigenvalue solves x=Σ r_j at the center, with x−Σ r_j strictly increasing by the path recursion. At x>2 this test compares Σ (1−e_j) with 1+1/z.

If n₁=0 the proposed partner has g′=2 and a long arm L=q+A′≥2p+3≥5. At z=1/2 the original three-arm normalized sum is strictly below 3. Four arms including lengths at least 1,1,2,5 have sum above 3 there by substitution. Thus only (1,1,1,L) could work. Its largest eigenvalue corresponds to 1/2<z<3/5 since the normalized sum crosses 1+1/z between those endpoints. There e_L=(2z−1)/(z(1+z)). The original normalized sum is at most 3−e_{2p}, strictly below 1+1/z since e_{2p}/e_L>z^−3>1+z. This excludes n₁=0.

If n₁=1 write B=(1,c), c≥2. Now g′=1. Write a=A′−q and E=1−W/(z^q+s_q W), so W=F_q(1−E). The two expansions give

    E/(1−z) = (2[p=1]+[c=2])z + (1+2[p=2]−2[p=1]+[c=3])z² + O(z³)
            = (n′₁+[a=1])z + (n′₂+[a=2]−2[a=1])z² + O(z³).

For the first line substitute D=1/(1+z)−e_c. With e_c set to zero, 1−E=(1−z)(1+z−2z^p)/(1−z^{p+1})². Restoring e_c adds z^{c−1}(1+O(z²)) to E/(1−z). The second line follows by the same subtraction as for common p.

For p=1, c=2 forces n′₁=2,a=1 and fails the second coefficient. For c=3 the two coefficients force B′=(1,1), a>2. For c>3 they force B′=(1,2),a=1. In the first surviving case A′ is uniquely fixed by strict increase of r_j for x>2. In the second c is fixed by the same monotonicity at large x. The two verified sporadic pairs therefore exhaust p=1.

For p≥2 and c=2 the partner has at most one unit arm among B′, and its long arm is strictly longer than 2p. Its arm lengths sorted increasingly dominate (1,2,2p), contradicting equal top eigenvalues. For c=3 both other arms are at least two. The transfer from lengths (1,3) to (2,2) strictly increases the response sum by decreasing increments r_{j+1}−r_j=1/(P_j P_{j+1}) at x≥2. The original top eigenvalue is above 2 by substitution at 2. Thus again there is strict separation. For c≥4,p=2 the coefficients require B′=(2,2),a=2. At x=2 the incident sum of this partner has a pole since 4/3 propagates to 3/2,2,∞. The original has initial sum 1/2+c/(c+1)<3/2 and remains finite through two propagations.

Finally c≥4,p≥3 gives both other arms ≥2, at least one ≥3 by the second coefficient, and long arm ≥7. Set z=(√5−1)/2. At this value 1+1/z=2+1/(1+z), strictly above the original normalized sum. The partner's sum is at least (1−e₂)+(1−e₃)+(1−e₇)>1+1/z by substituting z²=1−z. This excludes the last possibility. Thus the three lines of §5 exhaust all cases.

### §8 | One linear drive suffices above a sharp threshold

Take a finite simple unweighted tree with one junction of degree h≥3 and arms of arbitrary positive integer lengths. Drive and read the same unknown vertex v. Measure the diagonal entry R_v of (xI−A)⁻¹ for adjacency A. The harmonic interpretation with units is in §10. Define

    z₀ = 1−√((h−2)/(h−1)),       x₀ = √z₀ + 1/√z₀.

For every x≥x₀, any two different ports have different exact readings unless related by symmetry or the exceptional pair of §3. Thus one may precompute a lookup table without optimizing over the arm lengths. A single reading within less than half the smallest distinct table gap suffices for nearest-value identification. The gap depends on the tree. §9 shows that lowering the threshold by any positive amount admits additional collisions somewhere in this class.

**Proof and readout algorithm.** Write x=t+1/t with 0<t<1 and z=t²≤z₀<3/10. The branch response of a path of length j is

    r_j=P_{j−1}/P_j=t(1−z^j)/(1−z^{j+1}),   r₀=0.

This follows by eliminating the terminal vertex repeatedly with r↦1/(x−r). Here P_j are path characteristic polynomials as in §4. Every nonempty arm gives 1/x≤r_j<t. Since (h−1)z<1 we have x>ht, so all pivots through junction elimination are positive and xI−A is positive definite. To compute R_v sum the incident branch responses and take the reciprocal of x minus that sum, propagating from the leaves. This is a linear resolvent calculation, distinct from the synchronous reciprocal protocol of §2.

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
* It remains to take p=A and h=3 with third arm length c. Here T strictly increases in q and decreases in B. This follows from the factors (1−z^{q−p})/(1−z^{p+q}), (1−z^q)/(1−z^{p+q}) and (1−z^{B+1})/(1−z^{B−p}). Also H=r_c increases with c. At q=p+1 and B→∞ the limiting T is (1−z^{p+1})²/[(1−z)(1−z^{2p+1})]. For p≥2 this exceeds 1+z because z²>2z^{p+1}. For p=1 and q≥3 the limit at q=3 exceeds 1+z by z(1−z−z²+z⁴)/(1−z⁴). Both exclude equality even at c=1. For p=1,q=2,c≥2 the limit is (1+z)²/(1+z+z²), greater than t/r₂=(1+z+z²)/(1+z) since z−z³−z⁴>0. Finally for p=1,q=2,c=1 the value B=3 gives equality by §3, unique by strict monotonicity.

This also independently recovers the within-tree classification in §4.

### §9 | Sharpness and the scale of the last collision

For any fixed h take arms 2p−1,3p and h−2 copies of p. Place ports at distances p and 2p on the first two arms. These have A=p−1 and B=p. For z near z₀ and w=z^p, the quantity (H/t)T above is exactly

    f(z,w)=(h−2)(1−w)/(1−zw) · z/(1−z)²
           · [(1−w)²(1−zw)+(1−z)(1−w)(1−w²)]/(1−w³).

At w=0 this is (h−2)[(1−z)^(−2)−1], equal to one at z₀ with derivative 2(h−2)/(1−z₀)³. Its w derivative there is −(h−2)z₀(5−3z₀+z₀²)/(1−z₀)². Since z^p and pz^{p−1} tend uniformly to zero on a compact neighborhood in (0,1/(h−1)), the composite converges with its derivative. It has exactly one root of f=1 in that neighborhood for large p. By the mean value theorem the collision obeys

    z_p = z₀ + (K+o(1)) z₀^p,    K=z₀(1−z₀)(5−3z₀+z₀²)/2.

Thus x_p approaches x₀ from below. These ports are inequivalent and their readings differ at x₀. The interval is free of spectral poles by the same pivot argument.

**Prediction check.** Independent elimination checks the prediction by recursively eliminating the two sides of each port with the normalized update r/t↦1/(1+z−z r/t). For each h=3,4,8,32 and p=16,32,64,128 it encloses both predicted points z₀+(K±10^−6)z₀^p. At every lower point the first minus second normalized response is strictly negative and at every upper point strictly positive. The calculation gives h,p,trits k,choice of sign, lower/upper z endpoints and lower/upper response difference endpoints, all four endpoints in units of 3^−k. Scale k=12p+96. Input constants are exact and square roots and recurrences rounded outward by the unchanged calculator. The bracket is an existence check by continuity. It does not rely on a sampled maximum.

### §10 | A smaller tree predicts when two sensors agree

A tree that hides the position of a pulse sensor also predicts the blind frequencies of three larger trees. At the first example the hidden sensor sits on a nine-node tree. Its nine adjacency eigenvalues specify the candidate frequencies on trees of sizes 16, 16 and 20. The surprising link came from the three cases rejected by §4. Their numerical residuals at 3 were identical. Computing every coefficient with interval arithmetic revealed the negative of the original nine-node polynomial in all three cases.

Use a dimensionless network equation (xI−A)y=e_v with unit coupling on each edge and drive at v. Read the same port y_v. For spectral parameter x off the spectrum this is χ_deleted/χ by Cramer's rule. This is a discrete linear model. In a harmonic realization with identical on-site frequency ω₀, mass-normalized coupling κ>0 and equation ü+ω₀²u−κAu=κ e_v cos(ωt), x=(ω₀²−ω²)/κ. Frequencies are angular in rad/s, κ in s^−2 and displacements normalized to unit drive length. Assume ω₀²>κ times the largest adjacency eigenvalue, no damping and read the forced component only. To include every listed x one may take ω₀²>3κ by the degree bound.

Write S(a,b,c) for three paths of edge lengths a,b,c attached at one center. Let F_m be the adjacency characteristic polynomial of S(1,2,m−4), m≥5. In each row place the first and second ports on the first and second arms respectively, at distances p,q from the center.

| family | arms | (p,q) | excluded roots of F_m |
|---|---|---|---|
| A | 2,m+2,2 | 1,2 | ±1 when 3 divides m |
| B | 2,m+3,1 | 1,3 | none |
| C | 4,m+5,1 | 2,3 | roots of x⁴−3x²+1 when m≡4 mod 5 |

In every row the second deleted polynomial minus the first is **−F_m**. Consequently the readouts coincide exactly at the m distinct roots of F_m except for the exclusions in the table, where the full system is singular. At m=9 the blind counts are 7,9,5. For a direct distinguishing drive, x=3 works for every row and every m, since the spectra lie strictly below 3 by connectedness, maximum degree three and the existence of leaves (propagate equality from a maximum absolute eigenvector entry).

**Derivation.** Use the path polynomials and deleted difference uP_c−vP_{c−1} of §4. In its (p,q,B,c) notation the rows are (1,2,m,2), (1,3,m,1), (2,3,m+2,1). Every term depends on m through just one path factor and hence satisfies H_{m+1}=xH_m−H_{m−1}. At m=3 and 4 direct substitution in all three gives x−x³ and −1+3x²−x⁴. These are −F₃ and −F₄ on extending F backward from F₅=P₅−x and F₄=P₄ by the path recurrence. Thus the identity holds throughout. F_m has simple roots. If the center value is nonzero then each arm is uniquely determined (a singular path block would contradict solvability since every eigenvector has nonzero endpoint). If the center vanishes, at most two arms can support a given eigenvalue since P₁,P₂ have no common root. One linear constraint at the center then leaves at most one dimension. Symmetry implies simplicity.

### §11 | Why the exceptions are periodic

Let G_m denote the full polynomial for a table row. It too obeys the same recurrence. Consecutive F have no common root by reducing to F₃,F₄. Hence at a zero of F_m we have G_m=0 exactly when W=F_m G_{m+1}−F_{m+1}G_m vanishes. W is independent of m by the recurrence. Put y=x². Expand at m=5 using χ(S(a,b,c))=P_{a+b+1}P_c−P_a P_b P_{c−1} to obtain

    W_A = (y−1)² (y⁴−8y³+18y²−9y+1)
    W_B = P₆(x) (y³−5y²+4y−1)
    W_C = P₄(x) (y⁶−11y⁵+43y⁴−72y³+51y²−14y+1).

The last factor of W_B is minus the invariant F_m²+F_{m+1}²−xF_m F_{m+1}, nonzero at each root of F_m. The last factors of A,C are irreducible over the rationals. Modulo two their reductions y⁴+y+1 and y⁶+y⁵+y⁴+y²+1 have no divisors among monic polynomials of degrees 1 through half their degree. Both are negative at y=41/10 (−21119/10000 and −4707569/1000000), hence have a larger real root. But every F_m root has square below 41/10. Indeed for x≥√(41/10), write r=(x−√(x²−4))/2. At the endpoint F₄/F₃=551/(310x)>r by squaring, and F₄/F₃=x−2/x−1/[x(x²−1)] increases while r decreases. The ratio recurrence t↦x−1/t preserves t>r. Thus no such x is a root, and bipartiteness covers negative x. A common squared root would force the irreducible polynomial to divide the polynomial in y obtained by removing any factor x from F_m according to parity. This contradicts its larger root.

It remains to check P₂,P₆,P₄ respectively. At x=2cos(kπ/(s+1)), a zero of P_s, advancing the recurrence s+1 places multiplies any solution by (−1)^k. A single period suffices. For reproducibility, the monic gcd of F_m with each path polynomial, computed from F₃=x³−x,F₄=P₄ by ordinary division, is

    s=2, m=5..7    1, P₂, 1
    s=6, m=5..11   1, 1, 1, 1, 1, 1, 1
    s=4, m=5..9    1, 1, 1, 1, P₄.

This gives the table. No spectral interpolation or discretization is involved.

## II. Practical single-reading decoders for one junction

### §12 | One complex datum, arbitrary arm lengths

Here a loss at the junction encodes the distance in the phase-sensitive response, then the arm lengths can be read in sequence.

**Model.** A finite simple unweighted tree has exactly one vertex c of degree h≥3. Only an upper bound D≥h is required. Let A be its adjacency matrix. Drive an unknown vertex v and measure the complex response at v. The junction alone carries unit loss in the normalized equation

    (xI−A−i e_c e_cᵀ)y=e_v,          R=y_v.

One realization uses displacement in units of drive length, time dependence exp(−iωt), identical on-site angular frequency ω₀, unitless adjacency weighted by κ>0 in s^−2 and junction damping coefficient γ in s^−1 in the mass-normalized equation. Set x=(ω₀²−ω²)/κ and γω/κ=1 at the chosen positive drive frequency ω in rad/s. Measure the forced harmonic component relative to the drive, including its phase. Initial free oscillations are excluded. This requires a junction-selective load, which could be installed by local degree, and calibrated coupling. The theorem concerns this discrete model.

**Result.** At every x≥(D+1)/√D the one complex number R identifies the entire rooted tree up to isomorphism. The sharpness statement concerns a uniform half-line of drives (§13). The following decoder uses no list of candidate trees.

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

**Independent construction check.** The forward calculation explicitly builds each graph and recursively eliminates all vertices toward the driven port using exact Gaussian rationals. The decoder receives only t and R and uses exact rational recurrences with checked integer square roots. The calculation includes six worked cases and three exhaustive sweeps over sorted positive arm lists and inequivalent ports. The triples (maximum order,D,number recovered) are (18,4,4232), (16,9,5426), (14,16,2555), with t=1/√D in each. The 12213 trials include overlap between sweeps.

### §13 | Sharp drive boundary

At the center compare D arms of length j+1 with one of length j and D−1 of length 2j+1. Equality is e_j+(D−1)e_{2j+1}=D e_{j+1}. Clearing positive denominators leaves

    1−Dz+(D−z)z^{j+1}=0.

At z₀=1/D the left side is positive. On a small closed neighborhood in (0,1) it tends with its derivative to 1−Dz. Hence for all sufficiently large j there is a root approaching from above with

    z_j=z₀+(1−z₀²+o(1))z₀^{j+1}.

This follows by the mean value theorem. Its drive x is below the cutoff and tends to it. Both measurements exist because the imaginary load keeps the center pivot nonzero. These trees even have the same degree. A center-only adjustment of the load cannot separate this pair at that drive since the real branch sums already coincide.

**Finite check.** The numerical check evaluates the path recurrences directly at normalized shifts 1−z₀²±10^−6. The calculation columns are D,j,trits k,sign and lower/upper integers for D r_{j+1}−r_j−(D−1)r_{2j+1} in units 3^−k. For D=3,4,9,16 both j=16 and j=64 had signs +,−. **§18.** All four j=4 cases gave +,+. The fixed narrow asymptotic bracket misses those early roots. The exact equation retains the dependence on z in z^{j+1}.

### §14 | The finite correction to §18

At j=4 the comparison polynomial is f(z)=1−Dz+(D−z)z^5. It decreases on [1/D,2/5] since f′≤D(−1+5(2/5)^4)<0. For D=3,4,9,16 it changes sign across that interval. This gives a unique root there and bypasses the missed early asymptotic bracket. The calculation contains D, each rational endpoint after 72 bisections, the lower and upper interval arithmetic integers for f in units of 3^−140 and the normalized displacement D⁵(z−1/D). For example at D=3 the z interval is [23885942442007125649861/70835497243044678205440,11942971221003562824931/35417748621522339102720].

### §15 | How much precision does the measurement need?

For fixed D and x as in §12, consider all rooted types of eccentricity at most L, meaning every vertex is within L edges of the sensor. Their minimum complex R spacing is Θ_{D,x}(z^L) as L grows. Thus at the threshold the error scale is D^−L. Worst-case additive error disks must have radius strictly less than half the minimum spacing. This is an information bound. Nearest candidate decoding in this finite class attains it. The exact floor decoder above assumes noiseless data.

To see the lower bound first compare S. A center and another port differ in imaginary part by at least 1−1/(1+t²). For distances p<q with p≥1, the gap in imaginary parts is at least 1/P_{p−1}² times the smaller of

    1/[1+(x−2/x)²]−1/x²,       1/[1+(x−3/x)²]−z.

Both are positive by §12 and 1/P_{p−1}²≥(1−z)² z^{p−1}. At fixed p (including zero), different H values have gap at least C z^{L−p} for a positive constant depending only on D,x. Indeed different counts have normalized gap at least 1/(D+1). For equal counts cancel common arms. If M remain on each side and j is the shortest remaining length, one normalized deficit sum exceeds the other by at least

    e_j+(M−1)e_{L−p}−M e_{j+1}.

For M≥2 this is ≥e_{L−p} and for M=1 at least (1−z)e_j. At p>0 the derivative of Im S with respect to H is ≥2t/[P_{p−1}²(1+x²)²]. At p=0 the real part gives H directly. With identical p and H, different tails are separated by path increments r_{a+1}−r_a=1/(P_a P_{a+1})≥t(1−z)²z^a. Finally |R−R′|=|S−S′||R R′| and |R|≥1/(2x+1) by the displayed formulas. For the upper bound use center-rooted (1,1,L−1) and (1,1,L). Their |R|≤1 and their difference in S is at most t z^{L−1}. This gives matching order.

### §16 | One real reading with junction stiffening

The complex method has a sharp drive threshold. A real-only protocol also works. It uses a larger detuning and replaces junction damping by an increase in local stiffness. In the same normalized units choose

    0<z=t²≤1/(8D),    x=t+1/t,    K=√(3D)−1,
    R=[(xI−A+(K/t)e_c e_cᵀ)⁻¹]_{vv}.

Here the physical mass-normalized stiffness increment is κK/t in s^−2. All assumptions on topology and the driven port are as in §12. One scalar R determines the entire rooted network. The key is to recover the sensor-side tail and the remote arm counts together, one distance at a time. The junction gain compresses each remote count into the gap between adjacent tail decisions.

**Separation equations.** Use a for the tail length, p for junction distance, m for the number of other arms and h′=H/t=Σ(1−e_b), summing over their lengths. Define E=2−(x−1/R)/t. At the center E=2+K/z−h′>2 and §12 applies directly to h′. Otherwise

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

### §17 | Certified real-data tolerance

If the eccentricity is at most L, an enclosing interval for E of width less than 3z^L/(32D) suffices. All digit decisions stop by p+j=L, and the initial tests have larger margins by z≤1/(8D) and 1/(K+1)−2z>3/(32D). With exact drive and load, a measured R with absolute error at most

    ε=t³ z^L/[128 D (1+K+z)²]

is sufficient. Indeed every true R≥1/(x+K/t) by the positive Schur complement. The box centered at the observation with radius ε is bounded below by half that lower bound. Mapping both endpoints to E yields width ≤8ε(1+K+z)²/t³, within the stated margin. A known radius bound only sets the precision budget. With exact R the procedure stops as soon as the lengths are recovered. Center-rooted trees differing by replacing length L−1 by L show the same order z^L is necessary by the path increment bound.

**Reproduction.** The numerical check uses outward trit arithmetic on the forward response. Exact rational interval decisions act on the box enlarged by ε on each side. Each decision accepts the unique branch whose interval intersects the uncertainty box. The gap bound ensures no second branch can intersect. The catalog runs recovered 1863 cases for D=3,t=1/5,K=2 through order 18 and 1662 cases for D=12,t=1/10,K=5 through order 13. The example [1,1;1,5] used ε=1/108300000000000. A separate example with tail 100 and two other arms 100 recovered at 552 trits. The input box test includes arithmetic width and an additive budget. The preceding inequality handles centering at an unknown perturbed observation.

**Prior work and scope.** [Inverse Problems for Trees](https://link.springer.com/chapter/10.1007/978-3-662-67872-5_20) describes boundary reconstruction on metric trees. The present derivations concern a finite adjacency model with a specified local junction change.
