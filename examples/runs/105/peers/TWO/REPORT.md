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
