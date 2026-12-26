## ONE-27 | Two junctions with identical tunable loads

A shared control works even when the unknown tree has two junctions of possibly different degrees and the port can lie anywhere. Assume a finite unweighted tree of maximum degree D≥3. Apply the same nonnegative stiffness u to each vertex of degree at least three (the junctions). Fix x=t+1/t with 0<t<1 and t²≤1/D. Read R(u), the port diagonal inverse of xI−A+uΠ where Π is the diagonal indicator of the junctions. Five distinct nonnegative u values satisfying x+u≥2√(D−1) suffice for exact reconstruction if the number of junctions is at most two. For zero junctions interpret the tree as a path. Positive definiteness follows from ONE-46.

Use S(u)=x−1/R(u). Its numerator and denominator have degree at most two by expansion in the loaded entries of the full and deleted determinants. Equality at five points implies identity by cross multiplication. Reconstruct by linear interpolation of numerator and monic denominator, trying smallest denominator degree first. With rational x an alternative is a single exact algebraic readout at u=2D+2^(1/5), provided the datum is given in the number field. The degree is five by Eisenstein and so no nonzero cross-difference can vanish. This is an exact representation statement. ONE-29 gives a rational alternative.

**Geometry of the readout.** Define w_j=1/P_{j−1}² for positive j using ONE-21. An unloaded path of d edges between retained vertices contributes r_{d−1} to each diagonal subtraction and coupling magnitude 1/P_{d−1} by elimination. Ordinary arms contribute their r_b. A junction's reduced diagonal is u+λ where λ=x minus all its incident subtractions. Every unknown ordinary arm sum H below decodes by ONE-21, taking zero to mean the empty list.

* At a junction S=−u+H with one junction. With another junction at distance d it is −u+H+r_{d−1}+w_d/(u+λ₂). The residue identifies d since w_j strictly decreases. Subtraction then gives both arm sums.
* At a nonjunction on an outer arm with tail a and distance p≥1 to the near junction,

      S=r_a+r_{p−1}+w_p/[u+λ₁−w_d/(u+λ₂)].

  Omit the inner fraction for a single junction. With two, λ₁=x−r_{p−1}−r_{d−1}−H₁ and λ₂=x−r_{d−1}−H₂. The mass (coefficient of 1/u at infinity) gives p, the constant gives a. Invert the remaining term and subtract u+λ₁, identified by its asymptote. The residual gives d and λ₂ or vanishes. Hence every arm length follows.
* Between the junctions, at distances p≤q, the two sides separate on port deletion. Then

      S=r_{p−1}+r_{q−1}+w_p/(u+λ₁)+w_q/(u+λ₂),

  where λ_i=x minus the corresponding r_{distance−1} and ordinary arm sum. The mass w_p+w_q identifies p,q even when the poles merge. Indeed w_{j+1}/w_j=r_j²<1/D. The intervals [w_p,2w_p] are disjoint and equality at the lower end means a single side. Subtracting w_p gives w_q. For distinct poles attach each by its residue, up to exchange when p=q. A lone pole here gives the common λ. Thus both remaining arm sums follow.
* Constant S means a path with no junction. The two path lengths on either side are recovered by ONE-21 from its positive terms, with missing sides of length zero. The zero function is a singleton.

**Worked merger.** At x=5/2 with p=1,q=2, three unit arms on the first side and two on the second, λ₁=λ₂=13/10. Then S=2/5+(29/25)/(u+13/10). The five values R(0…4) are 130/157,230/367,330/577,430/787,530/997. The mass 29/25 recovers 1 and 2 directly. A pole count alone would undercount the junctions.

Run python3 -B double.py > double.log then python3 -B matrixcheck.py > matrixcheck.log. The seven nonpath cases include connector, junction and tail ports. C denotes connector distances and two external arm lists. T denotes p,a,near ordinary arms and optionally d,far arms, with p=a=0 at a junction. Forward recursion and rational interpolation recover all seven descriptions. A separate graph construction and BallMatrix.solve_verified at 96 trits enclose all 35 exact readings. Rows of matrixcheck.log give description, u, zero-based port index and integer endpoints in units 3^−96.

## ONE-28 | A chain of junctions from an end

Suppose suppressing all intervening degree-two paths gives a chain of J≥1 junctions, each with any number of ordinary arms compatible with its degree. Take the port on the first junction or on one of its ordinary arms. J may instead be an upper bound. The same load protocol reconstructs the chain from 2J+1 readings. Rational type is at most (J,J) by the same determinant expansion. After the initial port removal in ONE-27, the successive pivots are

    Z_j=u+λ_j−w_{d_j}/Z_{j+1},      Z_last=u+λ_last.

Invert each remaining term to find Z_j. Its constant at infinity after subtracting u gives λ_j. The negative coefficient of 1/u gives w_{d_j}, and zero terminates exactly because all connection weights are positive. Subtract the known path contributions to get the ordinary arm sum at each junction. The first junction as port is handled by S=x−Z₁. This recursion assumes an end location in the reduced chain. The arbitrary-port conclusion in ONE-27 covers chains up to two junctions.

## ONE-29 | Replace a whole load sweep by one fixed rational reading

For fixed maximum degree D≥3 and at most J≥1 junctions there are explicit positive integers u,M, independent of the order of the tree, such that **one rational readout** at x=M+1/M distinguishes every pair distinguishable by the entire bivariate function R(x,u). Consequently it reconstructs arbitrary rooted trees with up to two junctions, or longer chains under ONE-28's end condition. Enumerating candidates with the stated structural promise by increasing size terminates on the unique matching type. This choice prioritizes an existence bound over small detuning.

To see this let B=JD+2 and C=2^B[3(D+1)]^J. Normalize the full or vertex-deleted determinant on n remaining vertices by multiplying by t^n(1−t²)^B and substituting x=t+1/t. Its integer coefficient absolute sum in t,u is at most C. Indeed in a forest determinant only fixed vertices and matched edge transpositions contribute. Choose all matched edges incident to junctions first, at most (D+1)^J choices by recording the choice at every junction. Unpaired junctions contribute 1+t²+ut, each chosen edge contributes −t². Remaining nonjunctions form at most B paths because deleting the port and the junctions creates at most 2+JD components and matched nonjunction neighbors are endpoints. A path of l vertices contributes (1−t^{2l+2})/(1−t²). Clearing all denominators contributes coefficient norm at most 2^B. Deleted determinants retain the original load designations. The ratio of the two normalized determinants gives R after multiplying by t.

A cross-difference has integer coefficient norm at most H=2C² and u degree ≤2J. Set u=H+1. A nonzero coefficient polynomial in u cannot vanish there by domination of its highest term. The resulting t polynomial has norm at most H u^{2J}. Set M=1+D+H u^{2J}. At t=1/M its lowest nonzero term dominates the rest. Thus this evaluation preserves all distinctions. For orders at most N the integer matrix M(xI−A+uΠ) is positive definite with determinant at most (M²+1+Mu)^N by Hadamard's inequality. Cramer's rule therefore gives spacing at least (M²+1+Mu)^(−2N) between distinct rational readings. These bounds can be very conservative.
