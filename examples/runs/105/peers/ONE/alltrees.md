## ONE-18 | A hidden larger network can imitate a smaller one forever

Now even the tree is unknown. Write [p,A;B] for a root at distance p≥1 from the unique junction, with A edges remaining to the outer leaf and multiset B of other arm lengths. All edges have unit weight. Among all finite unweighted starlike trees, allowing arbitrary junction degree ≥3, the complete list of distinct rooted types with the same adjacency impulse response is

    [1,k;k,k]  ↔  [1,2k+1;k−1,k+1]    for k≥2
    [1,1;1,3]  ↔  [2,5;1,1]
    [1,1;1,5]  ↔  [2,3;1,2].

The first line has sizes 3k+2 and 4k+3. The second has sizes 7 and 10. The third gives two positions on the same nine-node tree. The first two lines show why knowledge of network size matters.

**Existence.** The sum of incident branch responses at the root is x−1/R_v. Set u=r_k using ONE-16 notation. For the large tree r_{k−1}=x−1/u, r_{k+1}=1/(x−u) and r_{2k+1}=(1−u²)/(x−2u) by the path recurrence. Its incident sum is (1−u²)/(x−2u)+u(x−u)/(x−2u)=u+1/(x−2u), the small tree's sum. The two sporadic identities are checked by exact walks through the larger size using the determinant degree bound ONE-01. Run python3 -B twins.py (twins.log, first two data rows and k=2…15).

**How the families appeared.** python3 -B unknown.py (unknown.log) enumerated noncentral ports via exact path messages. At x=3 through size 40 for h=3 there were 48060 different readings and ten repeated entries. The other sweeps (h,size bound,x)=(4,30,3),(5,30,4),(6,26,4) gave 30526,44541,19520 distinct readings and zero repeats. A console check retained in cross.log repeated the h=3 search through 20 at 3,4,5,10,17/6 with five repeats each. Reproduce by calling generate(3,20,x) in unknown.py with the same dictionary loop. To distinguish these numerical observations from the full rational identities, the following derivation uses formal series at infinity.

## ONE-19 | Exhaustion of all rooted starlike aliases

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
