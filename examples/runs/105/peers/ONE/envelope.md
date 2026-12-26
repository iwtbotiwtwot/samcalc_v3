## ONE-46 | Corrected load range for multiple junctions

The one-junction threshold x≥(D+1)/√D ensures that ordinary arm counts separate. By itself it is insufficient to keep a multi-junction matrix positive definite. The Cauchy data recovery in ONE-33 uses positivity. In all multi-junction protocols take the common loads u≥0 to satisfy

    x+u ≥ 2√(D−1),          x=t+1/t,  0<t≤1/√D.

This condition gives positive definiteness uniformly in order. Let b=√(D−1). Eliminate from the leaves toward any root. Ordinary nonroot vertices have at most one child, so their pivots are at least x−1/b>b. Here t<1/b implies x>b+1/b. A loaded nonroot junction has at most D−1 children and pivot at least 2b−(D−1)/b=b. The root has positive pivot at least x−2/b or 2b−D/b according to its type. The resulting inverse is entrywise positive by the positive path products. The earlier sufficient suggestion u≥(D−2)t in the peer notes also works, using 1/t in place of b.

For the entire class of finite degree-D trees without a fixed junction-count bound, this load envelope is sharp for uniform positive definiteness. In a complete (D−1)-ary subtree take N consecutive interior levels, including only vertices with a parent and D−1 children. Extend one level beyond the support at both ends. In the orthonormal basis of indicators of these levels divided by the square roots of their sizes, the compression has diagonal x+u and adjacent entries −b. The first sine mode has Rayleigh quotient x+u−2b cos(π/(N+1)), negative for sufficiently large N if the condition fails. This is a statement about positivity. Individual smaller matrices can work below the envelope.

## ONE-47 | Failure that exposed the missing condition

The initial sweep-reduction script sparse.py used D=4,x=5/2 and u=0…30 on a 39-vertex tree with 15 junctions. It failed a terminal-product assertion at zero load (sparse.log). sparse_diag.py (sparse_diag.log) also encountered the smaller-root branch check in hidden.py. sparse_diag2.py (sparse_diag2.log) compared the reconstructed diagonals to direct elimination and found two negative diagonal entries, including −58329960190/31554024777 at vertex 4. Thus the positive-transfer reconstruction was outside its domain. safety.py independently encloses the least eigenvalue and vertex-4 diagonal by 96-trit BallMatrix.lambda_min_bound(28) and solve_verified. safety.log evidence rows give x,u,lower/upper rational eigenvalue endpoints and integer diagonal endpoints at scale 96. The least eigenvalue lies in (−0.017,−0.016) for (5/2,0) and is positive for (5/2,1) and (17/4,0). Earlier finite cases that passed at x=5/2 remain recorded. The repaired protocol uses ONE-46. This correction applies to multi-junction positivity and leaves the one-junction derivations unchanged.

## ONE-48 | Reducing the number of paired settings

For m≥2 use the full ONE-33 pair list only at the first common load. At every later load at most 2m−3 pairs suffice. The resulting count is at most

    1+2m+binom(m,2) + 2J(4m−2)

instead of a quadratic number of pairs per load. One tag alone needs no paired settings.

Root the junction tree at tag 0. For distinct nonanchor tags i,j with last common ancestor k, form Q_ij=G_ij G₀₀/(G₀ᵢ G₀ⱼ). On a tree, cutting at a separating vertex k gives G_ab=G_ak G_kb/G_kk for a,b on opposite sides by Schur elimination. Thus Q_ij=G_kk G₀₀/G₀k² depends only on k. It increases strictly down a ray since each additional edge multiplies it by the reciprocal squared normalized correlation, greater than one by the positive two-by-two principal minor. Write Q_ii by the same ratio with k=i. The descendants of k among nonanchor tags are therefore exactly the indices l with Q_il≥Q_ij. This recovers ancestor classes by comparing along the ray to i even when unrelated classes happen to have equal numerical values. Those classes are topological and persist across common loads.

The later pair list comprises m−1 anchor pairs and one representative for each branching ancestor. There are at most m−2 such ancestors in the pruned rooted tree with m−1 nonanchor leaves. Recompute Q on each representative and fill all omitted entries from the anchor products. Thus the original boundary reconstruction still applies.
