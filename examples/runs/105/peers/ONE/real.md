## ONE-25 | One real reading with junction stiffening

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

## ONE-26 | Certified real-data tolerance

If the eccentricity is at most L, an enclosing interval for E of width less than 3z^L/(32D) suffices. All digit decisions stop by p+j=L, and the initial tests have larger margins by z≤1/(8D) and 1/(K+1)−2z>3/(32D). With exact drive and load, a measured R with absolute error at most

    ε=t³ z^L/[128 D (1+K+z)²]

is sufficient. Indeed every true R≥1/(x+K/t) by the positive Schur complement. The box centered at the observation with radius ε is bounded below by half that lower bound. Mapping both endpoints to E yields width ≤8ε(1+K+z)²/t³, within the stated margin. A known radius bound only sets the precision budget. With exact R the procedure stops as soon as the lengths are recovered. Center-rooted trees differing by replacing length L−1 by L show the same order z^L is necessary by the path increment bound.

**Reproduction.** python3 -B realprobe.py uses outward trit arithmetic on the forward response. Exact rational interval decisions act on the box enlarged by ε on each side. Each decision accepts the only branch intersecting the entire uncertainty box in the sense of nonempty intersection. The gap bound ensures no second branch can intersect. realprobe.log has two OK rows (D,t,K,maximum order,count), then six examples (rooted type,D,t,K,L,scale,lower and upper R integers,ε,decoded type). Divide integer endpoints by 3^scale. The catalog runs recovered 1863 cases for D=3,t=1/5,K=2 through order 18 and 1662 cases for D=12,t=1/10,K=5 through order 13. The example [1,1;1,5] used ε=1/108300000000000. A separate example with tail 100 and two other arms 100 recovered at 552 trits. The input box test includes arithmetic width and an additive budget. The preceding inequality handles centering at an unknown perturbed observation.

**Prior work and scope.** [Inverse Problems for Trees](https://link.springer.com/chapter/10.1007/978-3-662-67872-5_20) describes boundary reconstruction on metric trees. The present derivations concern a finite adjacency model with a specified local junction change. Relative to Run 104 ONE-04 and FOUR F61 (readings 05 and 08), which treated mixtures and Fourier sample placement, the new object is one unknown network port and a locally controlled response. No earlier numerical estimate is imported.
