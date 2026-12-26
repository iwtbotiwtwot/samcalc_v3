## ONE-30 | The sharp obstruction at three junctions

Two junctions are the largest count for universal identification at an arbitrary port with a shared junction load, even if we sweep **both** frequency and load. The following family has maximum degree four. Take k≥2. Join three junctions L,C,R in order, each gap k+1 edges. Attach two leaves to each, plus one arm of length k−1 at R. The resulting 3k+8 vertices admit indistinguishable ports one edge from C toward L or k edges from C toward R. These ports are inequivalent by distance to the middle junction. This is a count threshold over the full class allowing degree four, with no claim of minimal order.

**Mechanism.** Let a=r_k, b=r_k−r_{k−1} and U=x+u−2r₁−2r_k. The edge coupling after elimination has square w_{k+1}=ab and w_k=b/a by the path determinant identity. On deleting either sensor the isolated junction has pivot U+a+b. The remaining pair has diagonals U+a,U+b with the first nearest the sensor for the left experiment and the second nearest for the right. The corresponding inverse diagonals are

    G_a=(U+b)/[U(U+a+b)],    G_b=(U+a)/[U(U+a+b)].

Their contributions to S, after subtracting the common r_{k−1}, are respectively G_a+w_k/(U+a+b) and w_k G_b+1/(U+a+b). Equality is exactly b=w_k a. As a rational identity it extends across intermediate elimination singularities wherever the original resolvents exist. Arbitrary identical replacement branches in place of the two leaves at every junction give the same identity if they contribute the same scalar subtraction and preserve junction status.

**Independent evidence.** At k=2, x=5/2,u=1, both diagonal readings are 84410/133089. Replacing unit load at junctions by degree minus two gives 4379430/7528247 and 4326630/7528247. This separates this example. python3 -B triple.py (triple.log) checks k=2,3,5,10 by 128-trit verified matrix solves. Rows give k, load mode, port, midpoint-system candidate and integer interval endpoints divided by 3^128. All half-integer entries are exactly at the midpoint between consecutive ternary grid points. Integer entries and right sides are exact. Hence the exact midpoint-system candidates solve the intended systems. The enclosing endpoints also certify disjointness.

For k=2 the script also creates two native GEN3_PARAMETRIC_CHARPOLY tasks. Submit ONE_TRIPLE_L.json and ONE_TRIPLE_R.json with ./native submit, using fresh keys on replay. Both returned COMPLETED. The deleted matrices keep loads at the original junctions. ONE_TRIPLE_L.return and ONE_TRIPLE_R.return, returned.characteristic_coefficients in ascending x then u, give identical arrays

    0,0,0,0,0,18,−21u,−57+8u²,49u−u³,41−13u²,−23u+u³,−11+3u²,3u,1.

The native CLI adds a final file-location line. Parse its first JSON object. The general identity and this exact coefficient check are independent of the interval solves.

## ONE-31 | Repair with one marked terminal junction

For a chain of at most J junctions as in ONE-28, allow **any** sensor. Mark one terminal junction L. At each of 2J+1 distinct nonnegative common loads u satisfying ONE-46 add extra stiffness s=0,1,2 at L. Write G=(xI−A+uΠ)⁻¹. The three readings at v give

    R_v(s)=G_vv−s G_vL²/(1+sG_LL).

This follows by a rank-one update. Put b=R_v(0)−R_v(1), c=R_v(0)−R_v(2). Then G_LL=(2b−c)/(2(c−b)), G_vL²=b(1+G_LL). The inverse entries are strictly positive by leaf elimination and connectedness. Thus c>b>0.

Interpolate G_LL and apply ONE-28 from the marked end to recover the entire chain. Each G_vL is a rational function of u of type at most (J,J) by minors. Its positive values at 2J+1 points determine it. For completeness, different marked positions are distinguished as follows. Index junctions from 1 at L. At junction j the leading term of G_vL as u grows is u^−j times the product of 1/P_{d−1} over the preceding gaps of lengths d. This follows by elimination from the far end, since each pivot is u+O(1). On an ordinary arm or in the following gap, divide this leading coefficient out. At distance a≥1 on an arm of length l, or in a gap with l internal vertices, the remaining multiplier is P_{l−a}/P_l. This is the response to unit boundary amplitude with zero at the far boundary. At a junction it is one. For a≥1 it lies in [(1−z)t^a,t^a), disjoint for successive a because t<1−z for z≤1/3. It increases strictly in l at fixed a by the explicit path formula. If both an ordinary arm and the following gap have the same l, the gap receives an additional strictly positive contribution from the next junction at every finite u. Only identical ordinary arms remain interchangeable.

Run python3 -B tag.py > tag.log. With x=5/2 and an upper bound one larger than the actual junction count, the decoder interpolated the terminal function by increasing denominator degree, reconstructed junctions and lengths, then compared predicted transfers on that recovered tree. All 48 ports on the 14-node obstruction, a 30-node five-junction chain and a four-node star returned their exact marked symmetry class. Each case header gives the ordinary arm lists, gaps and order. Rows give port index, true location, recovered possible indices, three independent 128-trit BallMatrix.solve_verified boxes at u=0 (integer endpoints), then all exact readings in increasing u with s=0,1,2 inside each u. This experiment uses rational path elimination for the sweep and a separate verified matrix check for the three initial readings per port.
