# THREE — A stationary wave, a fourth-order transport switch, and a 44-tick test

**Can the local exchange history determine whether a particle travels around the channel?** Two 104-row channels have the same complex wave at every tick and identical spatially averaged exchange correlations through third order for arbitrary times and spatial shifts. In one, every isolated particle remains bounded in the unwrapped coordinate. In the other, every particle winds ballistically. With a checkerboard of occupations, one aggregate measurement after just 44 ticks distinguishes them. A symbolic calculation locates the entire difference in a single four-marker pattern. A second measurement at tick 5 uses three Fourier channels to identify every antipodal layout in a family of arbitrarily large rings from a single real output.

**How many measurements does transport prediction require?** For 54 antipodal marker slots at spacing 192 rows, the exact answer in the Fourier product model is three adaptive readings or four fixed ones. Eight explicit layouts force this distinction. The larger-ring construction extends the gap to **six adaptive versus sixteen fixed readings** at 1,458 slots. The corresponding layout reconstruction costs on 2p^e slots are e and e+(e−1)(e−2)/2 for every odd prime p.

## Transport and its measurement

**Reading guide.** The first experiment gives the switch and a short test. The next results distinguish three measurement protocols. A spatial motif counts one selected pattern, a Fourier product combines several frequency channels into one reading, and a quaternion reader uses a full circuit at each starting point. Their measurement counts have different meanings. The sections on the single register and the winding channel give the dynamics behind the reduction. Later experiments change the initial state, feedback or phase port as specified in each preparation.

**Reproduction environment.** All artifact paths are relative to `peers/THREE` in Duck Run 103, campaign `20261226T001407Z`, unless specified otherwise. The Python loader `prepare.py` binds the following sources and checks that the application uses the loaded engine. SHA-256 values are shown in source order.

    ../../reading/05_samcalc_v2_1.py
    d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480
    ../../reading/06_sam_arith_v_2d_brickwall.py
    8ef92d7f0ef86213730d079f6d5cb9687679b83ac484812c94699623f7251cff

Use Python 3 and the supplied scripts from that directory. The calculator evolves directed complex amplitudes, writable registers and occupation bits. In this report a tracer is one occupied site tracked through the enabled exchanges. Bounded and winding refer to displacement before reduction modulo the circumference. A mixed layout has both types of trajectory. The measurements are predictions for this discrete model.

### Preparation and prediction

Use the supplied 06 brick wall with 05 samcalc 2.1, R=104 rows, C=4 columns, gear 3 PROJ3, feedback none. On the 208-site seam cycle, take row 0 columns 3,0 then row 1 columns 0,3 then repeat this pattern down the rows. Index from zero. Give even chain positions byte 69, odd positions byte 168. Initialize B=2 on the channel except B=70 at each marker; all e and H zero. These custom B values use an experimental initialization hook. Use symmetric +1 on seam horizontal links and −1 on the vertical links of these two columns. Every other amplitude is zero. For the aggregate measurement set W,M to one exactly on even channel indices. For the winding measurement follow one arbitrary isolated initial occupation.

Place the first marker at chain index 0 and use successive cyclic gaps in **rows** (multiply by two for chain indices).

    A   4 16 4 4 8 4 4 4 12 4 4 16 20
    B  20 16 4 4 12 4 4 4 8 4 4 16 4

Only the gaps reverse. The matching order and the orientation of each marker's internal updates stay fixed. The wave remains exactly its initial value times (−1)^T after T ticks, with total norm 416. Every enabled exchange swaps occupations; equal endpoints produce no actual hop.

|Observable|A|B|
|---|---:|---:|
|Total tile changes after 44 ticks|5785|5785|
|Gate openings after 44 ticks|3016|3016|
|Actual cumulative hops after 43 ticks|2056|2056|
|Actual cumulative hops after 44 ticks|2112|2114|
|Post-transient permutation cycles (length, signed winding)|(1,0), (1,0), (11,0), (12,0), (21,0), (162,0)|(23,5), (185,−5)|

The last row uses the 277-round period after 552 settling rounds, derived in the single-marker section. One round is three ticks. A cycle (d,w) contains d starting sites and gives mean velocity 208w/(277d) chain edges per round. Both classifications were predicted from a compressed contact calculation, then checked by recording every enabled exchange from the full 2D simulator through round 829. Both runs returned 325923 writes, 172432 openings and 163774 enabled exchanges. The short-hop timing was identified by replaying the contact masks and then tested with the actual simulator's occupancy branch. The 44-tick count identifies this pair under this preparation; a general transport inference from a count alone is open.

### Why even triple measurements agree

At each of 26 coarse positions spaced eight chain sites apart record a marker bit X_j. Each configuration has exactly one marker in every antipodal pair j,j+13. Hence Y_j=X_j−1/2 changes sign under translation by 13. All odd spatial correlations of Y vanish by pairing opposite starts. The two gap words reflect into one another, preserving every pair correlation. Upon expanding X=Y+1/2 their triple counts therefore agree. The isolated marker calculation below gives each marker the same four-edge profile of blocked exchanges. These profiles have disjoint support and translate by multiples of eight, preserving matching orientation. A blocked-exchange movie is a linear convolution of X with this fixed time-dependent profile. Consequently even products of samples at three independently chosen times and offsets, summed over all spatial starts, agree. The same holds for enabled exchanges by subtraction from the matching mask. This conclusion concerns gates capable of moving inventory; actual hops depend on the transported occupations.

### Why a count first separates at tick 44

For exchange indicator E and incoming binary occupations a,b, the actual hop indicator is E(a+b−2ab). The new occupations are a+E(b−a), b+E(a−b). Compute these updates as multilinear polynomials with X_j²=X_j. The enabled field E is affine in X, and alternating initial occupation is translation invariant on the coarse grid. The total hop polynomial has degree at most three through active-layer index 26, counting from zero and omitting idle M0. Degree four first appears at index 27 but gives equal totals. At index 28 (zero-based tick 43) the totals are 56 and 58. Among translated monomial families in this polynomial the only differing one is

    2 Σ_j X_j X_(j+1) X_(j+2) X_(j+5).

Its two motif counts are 2 and 3. The coefficient and counts account exactly for the two extra hops. In an experiment, a programmable ring with a counter for successful transfers could distinguish these preparations without following the particle around the full period.

### Sharp observation order on the full 26-position grid

**Order four is necessary and sufficient** to predict bounded, mixed or ballistic transport for every subset of the 26 allowed marker positions. The data here are spatially summed products with individually chosen offsets, including all orders up to the given one. At active layer 3 (zero-based tick 5) the single-marker profile blocks only the edge two chain positions before each marker. All earlier matching exchanges were enabled. Therefore a checkerboard occupation gives exactly the shifted marker indicator as the missing-hop image on that horizontal matching. This supplies an experimental way to form the correlations. The opposite transport example above establishes necessity even with all times of the occupancy-independent exchange field.

For sufficiency write F(k) for the finite Fourier transform of a binary marker word on Z/(2p), p=13. The argument also explains the reduction on any odd prime p. Compare two words with identical counts through order three. They have equal Fourier magnitudes by the pair counts. At nonzero coefficients let z(k) be the ratio of transforms. Then |z|=1 and z(k+l)=z(k)z(l) whenever all three indices are supported, by transforming the triple counts. The empty and full cases are immediate. This is the standard correlation reconstruction framework; see [Keleti and Kolountzakis](https://arxiv.org/abs/math/0603415) and [the finite abelian reconstruction problem](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/reconstructibility-of-finite-abelian-groups/AC34CE37E4EADC905C023A24E93C9951).

If the antipodal sums X_j+X_(j+p) are nonconstant, every even nonzero frequency is supported. Indeed a vanishing coefficient would annihilate a rational polynomial of degree at most p−1 at a primitive p-th root, forcing constant coefficients. On the even subgroup z is a character. Translate the second word so z is 1 there. Every two supported odd indices differ by an even index, so their ratios have one common value. By conjugacy this value is ±1. A translation by p handles the negative case. Thus triples already determine these words up to translation. Translation by one coarse site preserves the schedule and the entire local exchange rule.

The remaining nontrivial case is exactly one marker of each antipodal pair. The odd coefficients are the transform of X_j−X_(j+p) evaluated at odd frequencies. At p the signed sum of p numbers ±1 cannot vanish. At any other odd index a zero requires the alternating polynomial of degree p−1 by the primitive 2p-th root relation. This gives the alternating word, determined up to translation from its spectrum alone. Otherwise all odd indices are supported. The fourth-order identity for (k+2,l,−k,−l−2) shows z(k+2)/z(k) is independent of odd k. Its p-th power is 1. Translate to remove that common multiplier and use conjugacy as above. This determines the whole layout. The argument here uses standard Fourier identities; the sharpness for this particular transport observable comes from the working samcalc counterexample.

**How many fourth-order measurements?** For the antipodal family at p=13, enumerate the 8192 selectors up to cyclic translations. There are 316 layouts, 187 pair signatures, and no extra triple information. The compiled contact calculation gives 41 wholly winding, 266 mixed and 9 wholly bounded layouts. A fourth-order query (a,b,c) returns Σ X_j X_(j+a) X_(j+b) X_(j+c). Repeated offsets only reproduce lower orders.

|Target beyond the pair signature|Minimum fixed queries|Minimum adaptive worst case|
|---|---:|---:|
|Three transport classes|3|1|
|Complete sorted (d,w) spectrum|6|2|
|Layout up to translation|6|2|

For the three-way decision, (2,4,8), (1,3,8), (1,4,7) suffice. A single adaptive query suffices because 150 pair signatures determine the class directly and each of the other 37 admits a separating pattern. For the full spectrum use (1,2,5), (1,3,8), (1,3,10), (1,5,7), (1,4,8), (2,4,7). These also recover the layout. Within a pair signature the spectral data distinguish every remaining pair.

Run python3 -B with decks.py, cover.py, validatecover.py and adaptive.py. decks.json retains the compiled spectra. cover.py enumerates all 578 four-site patterns modulo translation and forms their separation sets on the unresolved pairs. Branch on an uncovered pair, trying every distinct separation set containing it. Exhausting smaller depths gives the fixed lower bounds. validatecover.txt checks the selected signatures on the entire family. adaptive.py minimizes worst remaining depth within each pair class. tree0.json and tree1.json retain the class and spectrum decisions. These optima count single pattern sums after the lower orders, with exact integer readings.


### One real Fourier reading suffices for every antipodal layout of twice prime length

Instead of selecting individual spatial motifs, form a coherent sum of them. This eliminates the need to supply any pair counts. On the missing-hop image from tick 5, numbered by coarse slots, take the unnormalized transform F(k)=Σ X_j exp(2πijk/(2p)). Assume p is an odd prime and X_j+X_(j+p)=1. Define

    Q = F(1)² conjugate(F(2−p) F(p)).

**Re Q + Im Q determines the layout up to translation.** This is one real output requiring three Fourier channels, signed phase calibration and exact arithmetic in the general theorem. The four factors have net frequency zero, so the output does not require registering an origin. The antipodal markers produce four-point information directly, even in the case where all triple correlations fail.

Here are the details.

1. Q lies in K=Q(exp(2πi/p)). Equal real outputs imply equal complex Q. Otherwise a nonzero difference would have ratio to its conjugate equal to −i, impossible since i is outside K (adjoining i doubles the degree by the cyclotomic degree formula). The same argument works for any nonzero rational weight on Im Q.
2. F(p) is an odd integer. Shift each layout one site if necessary to make it positive. The DC component is p, the other even frequencies vanish, and the primitive odd frequencies form one Galois orbit. Thus Q=0 forces the alternating layout. For Q nonzero, each odd unit u supplies the conjugate identity for F(u)² conjugate(F(2u−p) F(p)) by applying the automorphism sending the primitive root to its u-th power.
3. Compare two layouts with equal Q, writing a,b for their positive F(p). Let r_u be the second-to-first modulus ratio at primitive u. Then r_u² r_(2u−p)=a/b. Since u→2u−p permutes these units, iterating around each cycle in logarithms gives r_u=(a/b)^(1/3). By Parseval the sums of primitive powers are p²−a² and p²−b², so a²(p²−a²)³=b²(p²−b²)³. If a<b, coprimality after reducing b/a gives a=d s³, b=d r³ with integers r>s≥1. Substitution gives p²=d²(r²+s²)(r⁴+s⁴). Both factors in parentheses exceed one and the second is strictly larger, impossible for the square of a prime. Hence a=b.
4. The complex ratios now have unit modulus, with z_(2u−p)=z_u². Following the cycle from 1 shows that z₁ is an odd-order root of unity in K. Its order divides p by the cyclotomic degree formula. Every conjugate z_u therefore equals z₁^u. These are precisely the phases of an even shift, preserving F(p). Fourier inversion completes the reconstruction.

**A small extension handles any binary layout on 2p slots.** Read the marker count and the two complex bispectrum coefficients F(2)² conjugate(F(4)) and F(1)² conjugate(F(2)), again compressing each to real plus imaginary. If F(2) vanishes the antipodal sums are constant, so the count identifies empty, full or the case above requiring Q. Otherwise the first coefficient, under all conjugations, gives modulus ratios r_u² r_(2u)=1 on the nonzero frequencies modulo p. The same doubling argument aligns all even modes by translation. The second coefficient then fixes F(1) up to sign, removable by a shift of p, aligning every primitive odd frequency. The only possible residual discrepancy is at p, an alternating offset in space. Some antipodal pair has sum zero or two because the pair sums are nonconstant. Both entries there are fixed and the offset must vanish. Thus at most three real readings with branching suffice including the count. The count matters, for instance adding an entire empty parity sublattice changes only frequencies 0 and p.

**Resolution with 26 slots.** Enumerating the 316 layouts gives the following worst separations in unnormalized Fourier units for unit projections of (Re Q, Im Q).

|Projection|Smallest gap|
|---|---:|
|Real part alone|0|
|(1,1)/√2|0.0001632991…|
|Optimal, approximately (0.77174849523, 0.63592787336)|0.01729743792…|

For the lead bounded layout A and winding layout B the optimal readings are respectively 37.2997817167… and −77.7654435888…. More generally an absolute scalar error below 0.0086487 suffices for the entire family at the specified optimal axis. This is a tolerance on the combined output. It assumes the marker image is acquired correctly.

**How the continuum optimum was certified.** Use the order of words in optimal.json. Regard Q as a planar vector. Set g=Q₈−Q₈₈ and h=Q₁₃₉−Q₃₀₈. The optimal unit vector v is the first-quadrant normal to g−h. These two projected differences agree identically. Sort the projected readings and check every adjacent gap. For the converse it suffices to cover the first quadrant by symmetry under reversal and axis negation. For each of 181 successive angular intervals a named pair has absolute projected difference no greater than |g·v| throughout. Consecutive pair vectors are oriented to positive real part and the common endpoint is normal to their sum, with positive imaginary coordinate. At the two extremes use the coordinate axes. Check determinants for angular order. For each pair difference d the determinants with both endpoint directions have the same strict sign, so its signed projection is monotone through the interval. Both endpoint magnitudes lie below the bound except the exact common equality at v. This certifies all directions without an angular grid assumption.

After optimal.py run `python3 onefour.py`, `python3 projection.py`, `python3 projectedcheck.py`. onefour.json stores exact coefficients modulo Φ₂₆. projection.json supplies only the pair order for certification, selected by a floating angular sweep. projectedcheck.txt records the independent 05 GaussianBall/TernaryBall check at scale 96. It isolates cos(π/13) by bisecting the sole root in (0.9,1) of Φ₂₆(t)/t⁶ as a polynomial in (t+1/t)/2 and uses the positive square root for sine. The first checker (projected_first.py) unnecessarily demanded a strict sign for a zero endpoint projection. The corrected bound takes the maximum of both signed upper endpoints, including zero.

For comparison, the [selective bispectrum construction](https://www.proceedings.com/content/079/079017-3674open.pdf) treats reconstruction from selected coefficients with nonvanishing transform hypotheses. Here half the nonconstant modes vanish, and the binary antipodal constraint and field of definition permit a single fourth-order output. A [broader four-deck reconstruction claim](https://vibemathed.com/problem/pebody-s-even-cyclic-four-deck-reconstruction-conjecture) is listed as awaiting review. The calculation above uses only the stated prime-length argument. Priority for this specific sparse Fourier measurement has not been established.


### The exact cost of adaptivity on larger rings

For **every odd prime p and e≥1** let m=p^e. On the full family of binary antipodal layouts on 2m slots, the minimum worst-case number of observations for reconstruction up to translation is

|Protocol|Real readings|
|---|---:|
|Adaptive|e|
|Fixed list|e + (e−1)(e−2)/2|

A query is a single translation-invariant Fourier monomial, read through a fixed real projection. It may use conjugates. The constructions use four factors each. The lower bounds allow the full complex response and arbitrary degrees, keeping the restriction to one monomial per query. Products that are sums of distinct monomials are outside this cost model. The theorem concerns full layout recovery, which suffices to predict transport for any chosen spacing. The number needed solely to predict winding can be smaller.

**Notation.** F uses length 2m. Label odd frequencies by their residue in Z/m, always taking the unique odd lift. Call the order-p^j residues shell j. Shell 0 consists of physical frequency m. Its Fourier value is odd, made positive by a one-site shift. Shell j>0 is either entirely present or entirely absent by cyclotomic conjugacy. The other nonconstant even modes vanish. As before a real-plus-imaginary projection retains the full exact complex response because i is outside the odd cyclotomic field.

For x=p^(e−j), use the query

    Q_j = F(x)² conjugate(F(2x−m) F(m)).

For k>l≥1, x=p^(e−k), z=p^(e−l), also define

    L_kl = F(x) F(z−x+m) conjugate(F(z) F(m)).

Here the displayed arguments are actual odd frequencies modulo 2m. The first two arguments in L are both on shell k. Thus, if k is present, the link detects shell l's presence as well as relating its phases.

**Adaptive construction.** Ask Q_j in descending order until the first nonzero shell k. Then ask L_kl for every l<k down to 1. With no nonzero shell the layout is alternating. Otherwise compare two layouts yielding identical observations. Let a,b be their positive shell-0 values. On shell k the doubling argument above gives a common modulus ratio r=(a/b)^(1/3). On each present lower shell the link forces the same ratio because r² r_l b/a=1, using all Galois conjugates. Parseval gives the previous identity with m replacing p. In the putative case a<b, the reduced ratio b/a=r₀³/s₀³ has **both r₀ and s₀ odd**. Thus m²=d²(r₀²+s₀²)(r₀⁴+s₀⁴) is impossible by parity. No primality of m is needed at this step.

On shell k, z(2x)=z(x)² in residue notation for the phase ratio. Iteration makes z(x) an odd-order root of unity in the p^k-th cyclotomic field, hence a p^k-th root. Its conjugates are therefore a translation on that shell. Align by an even shift. Every link now gives equality on its lower shell, completing the adaptive upper bound.

**Why exactly e queries are necessary even adaptively.** In CRT coordinates (parity, residue modulo m), a layout selects one parity for each residue. Let S be the residues selecting even. Its signed indicator 2·1_S−1 has transform on Z/m equal to the physical odd spectrum under a fixed relabeling (the character on the odd factor uses frequency divided by 2 modulo m). Translations act by cyclic shift and possible complementation.

For each k≥2 put n=p^k, b=n/p. Periodically repeat either set

    {0,…,b−1}   or   ({0,…,b−1} minus {1}) union {1+b}

from Z/n to Z/m. They have one point per column modulo b. Thus all nonconstant Fourier support lies on shell k. They are inequivalent since only the first is a cyclic interval on Z/n and complementation changes size. The common absolute F(m) is m(1−2/p). For shell 1 when p≥5 use {0,1} and {0,2} on Z/p. These have a different shell-0 magnitude, so the following detail matters.

Follow a transcript returning zero on every query involving a positive shell and the value for magnitude m(1−2/p) on queries involving none. Translation invariance makes the sign of F(m) immaterial on the latter. If fewer than e queries are asked and at least one is shell-free, some shell k≥2 has not been queried in isolation. Both of its witnesses fit that transcript. If there is no shell-free query, some positive shell is missed in isolation. The same argument works there, including shell 1 with the two-element examples for p≥5. For p=3 and a missed shell 1 use the alternating layout and a single selected residue modulo 3. This also handles e=1 with no readings. All mixed-shell queries vanish on these tests. A query with a nonconstant even factor vanishes identically.

**Fixed construction.** Ask all e queries Q_j and all links L_kl with k>l≥2. The individual queries give common modulus ratios as above. Use the highest present shell to align everything down through shell 2. If shell 1 alone is present, align it directly. Otherwise only shell 1 remains. Its phase ratio taken separately is a translation. In parity coordinates this means the p column means of 1_S modulo p are shifted cyclically. But the difference of the two indicators is constant on each column since it has only order-p frequencies. Each mixed column must have zero difference because its entries already include both 0 and 1. At least one mixed column exists when any higher shell is present. If the cyclic shift of the means were nonzero, this one mixed mean would propagate unchanged around all p columns, so the two mean arrays would be identical anyway. Hence no link to shell 1 is needed.

**Every other link is necessary in a fixed protocol.** For each k>l≥2 work first modulo n=p^k and repeat to m. In residue class 0 modulo p take the multiples of p from 0 up to but excluding p^(k−1). In residue class 1 take all points equal to 1 modulo p^l in the first layout, and all equal to 1+p^(l−1) modulo p^l in the second. No other points belong to S.

The first part has one selected point in each column modulo p^(k−1) within residue 0 modulo p. Its Fourier support is confined to shells 0,1,k. The second part has support through l and changes only on shell l. These layouts cannot be translates. The two occupied residue classes force shift zero modulo p, and the first part is a proper interval on the multiples of p, forcing shift zero modulo n. Complementation is excluded by size. On shells through l the second layout is a translate of the first because the first part's low modes are unchanged by the shift p^(l−1). Thus a distinguishing invariant monomial must involve both k and l. Any factor above k or strictly between k and l makes it vanish. Its two highest distinct positive shell orders must therefore be exactly k,l. Each such pair requires its own query, in addition to the e readings forced on the single-shell examples. This matches the construction.

**Checks.** `python3 powershell.py` uses exact integral polynomial reduction modulo Φ_(2p^e). It recovers all 30 length-18 antipodal necklaces with the two adaptive readings, including 28 with top shell present. powershell.txt also records full smaller prime checks and single-shell and missing-link witnesses up to length 250. The argument for all lengths is algebraic. How the attainable noise margin scales when each product is a measured amplitude is a separate question.


### Predicting transport alone costs three adaptive readings or four fixed ones

Does the extra measurement matter if only bounded, mixed or wholly winding behavior is requested? **Yes, even for a single specified spacing.** Set p=3, e=3. Use 54 marker slots at spacing 192 rows, so R=10,368 and there are 20,736 channel sites. Keep the 104-row preparation with this changed size and marker grid. For each slot j in 0,…,53 put a marker there exactly when

    (j is even) equals (j modulo n belongs to S).

Here are eight layouts in four pairs. The last column counts initial sites lying on winding cycles. The transient is a permutation and hence preserves that number.

|Test|n|S|Transport|Winding sites|
|---|---:|---|---|---:|
|1a|1|empty|wholly winding|20,736|
|1b|3|0|mixed|2,583|
|2a|9|0,1,2|mixed|20,370|
|2b|9|0,2,4|wholly winding|20,736|
|3a|27|0 through 8|bounded|0|
|3b|27|0 through 8 except 1, plus 10|mixed|20,144|
|4a|27|0,3,6,1,10,19|bounded|0|
|4b|27|0,3,6,4,13,22|mixed|15,119|

Tests 1–3 instantiate exactly the adaptive lower-bound transcript above, now with different transport classes on every unresolved pair. Test 4 forces an extra fixed link between shells 3 and 2. In fact the two layouts in test 4 have identical Q₁,Q₂,Q₃ including phases. Their difference is a relative translation between frequency groups. The upper bounds follow from layout recovery. This gives exact minima **3 adaptive and 4 fixed** for this three-way transport decision across the full 54-slot antipodal family. The same conclusion holds for predicting the full cycle spectrum or the exact fraction of winding sites. Since adding 554 rows to the slot spacing preserves every inter-marker delay modulo 277, all four pairs retain their transport classifications at every spacing 192+554t for integers t≥0. The tabulated site counts apply at t=0.

Run `python3 shelltransport.py` (shelltransport.txt, transportwin.json). This searches even spacings beginning at four until all four pairs separate at once. The full-site replay `python3 checkwin.py` (checkwin.txt) independently reconstructs all eight unwrapped permutations from 277 rounds of the single-marker masks and verifies all cycle lengths and signed windings, bypassing the compressed flight calculation. It uses the derived masks, while the smaller 104-row example also has a direct 2D simulator check.

### Extension of the transport cost gap to 1,458 marker slots

**At spacing 192 rows the exact transport costs reach 6 adaptive versus 16 fixed Fourier products.** The same formula as for layout reconstruction holds for p=3 and every e from 1 through 6. Thus the 54-slot example above starts a sequence of cost gaps 1, 3, 6 and 10 at e=3,4,5,6. A small-ring witness lifts to every larger ring in this sequence by repeating the layout. The exchange movie repeats spatially, so the unwrapped trajectories starting in each copy differ only by a translation. Bounded, winding and mixed classes are unchanged.

For the additional single-shell tests at level k=4,5,6 use two selections of one point per column modulo b=3^(k−1) in Z/(3^k). For the additional link tests (k,l), 2≤l<k, keep the second part of the fixed-link construction above and vary the first part by placing each selected multiple of three anywhere in its column modulo b. This preserves all required frequency exclusions and the shift relation on lower shells. Inequivalence follows directly from the different transport outcomes. The new witnesses all separate mixed from wholly bounded. Thus every required single-shell and link obstruction persists for the transport target. At e=1 test 1 suffices, and at e=2 use tests 1 and 2.

Run `g++ -O3 higher.cpp -o higher` then `python3 higher.py` with scattering.tsv. higher.json stores the two exact bit strings per test, k, l (zero denotes a single-shell test) and the cycle classifications (2 bounded, 3 mixed). higher.txt records the zero-based trial number, using Python Random seed 301. The compiler uses the same complete marker-phase contact map as the small-ring calculation, terminating a mixed classification once cycles of both types have been found. The large rings were evaluated by that reduction. The derivation requires the prescribed marker spacings and a phase-preserving spatial repeat. The open question is whether this growing transport cost gap persists at all e.

The larger.py extension (larger.txt) found no separated pair in 100 trials per level-seven test at spacing 192. This limits the witness search at that spacing. A better search would first identify other spacings that separate the three lowest levels, then vary the common spacing and higher-level column choices together. The layout cost formula itself holds for every exponent.

### Reproducing the 104-row experiment

The 104-row witness was found by searching one-of-each-antipodal-pair marker words with even spacing at least four rows in the compiled contact model. Use g++ -O3 -std=c++17 smallthird.cpp -o smallthird and ./smallthird < scattering.tsv (generated by kernels.py). smallthird.txt records improving witnesses. No global minimality claim is needed. Run python3 -B third104.py, python3 -B direct104.py 0 and python3 -B direct104.py 1, then use python3 -B with confirm104.py, physical.py, count104.py, mobius.py and motif.py. Text receipts use the same stems, with direct104_0.txt and direct104_1.txt for the two engine runs. eventsthird0.json and eventsthird1.json retain the enabled exchanges. confirm104.py checks all 829 rounds against the predicted marker profiles. count104.py checks all 29 active-layer hop masks against the occupied run, including the emitted public hops_W count. The symbolic polynomial check uses exact integer arithmetic on those profiles. All simulator hooks and module bindings are in the peer folder.

The next sections develop an independent quaternion reader, give the smaller two-point example and a one-bond inverse method, derive the single-marker transport law, and develop complementary wave and memory experiments. The main computational improvement is to retain a local contact cycle and compose exact flight delays instead of evolving empty space. For samcalc 3.0 I recommend exposing the tested contact-map reduction as a reusable operation on isolated periodic scatterers. A general implementation would need to verify disjoint interaction regions and compatible clocks before composing the flights. The highest-value open question is which observable orders can determine transport across the full family of marker layouts.

## Quaternion measurements of cyclic layouts

### An optimal cubic measurement with unknown starting point and known direction

**One scalar recovers all 316 antipodal layouts up to translation**, including which way round each asymmetric layout goes. This gives a different route from measuring four-point spatial correlations. Send a coherent quaternion through a complete circuit for each cyclic cut and average the cube of one fixed projection. The cube acts on the *whole ordered product*, so its degree is unrelated to the order of a local spatial correlation. The measurement requires calibrated axes and a signed quaternion amplitude (including a phase reference). It is an added reader for the layout, independent of the torus evolution.

The motivation comes from a second transport prediction. Use the 24-bit inputs of the repeated quaternion experiment (../TWO/repeat.py)

    U 000001000010111110111101
    V 000000010100111111101011

Put markers at ones, spacing adjacent grid positions by 238 rows and keeping the same seam preparation. U, reversed U, V, reversed V have identical triple counts. Their transport is respectively wholly winding, wholly bounded, wholly bounded and mixed. U and V also give wholly winding versus wholly bounded at 248 and 536 rows per grid position. Reversal preserves the real component of every two-letter quaternion product, so that measurement alone misses the U switch for every choice of its two rotations. Reflection fixing the plane of the two vector parts is an anti-automorphism by the cross-product formula and preserves the real part. See `python3 cross.py`, cross.json and cross.txt for the 277 distinct even spacings beginning at 4. Output A,B,M denote winding, bounded and mixed.

**Reader and lower bound.** Use samcalc U345 as X=(3−4i)/5 and Y=(3−4j)/5 for bits zero and one. For each cut multiply in written order, yielding coordinates (w,x,y,z). Write angle brackets for the mean over cuts. Reversing the layout changes z to −z up to a permutation of cuts. In the antipodal family, exchanging the letters equals a shift, so the distribution is unchanged by (x,y,z)→(y,x,−z). In particular ⟨z⟩=⟨z³⟩=⟨xyz⟩=0 and ⟨x²z⟩=−⟨y²z⟩.

There is another constraint from propagation. Let h=Im(X⁻¹Y), h′=Im(YX⁻¹). Either letter g gives ghg⁻¹=h′. The next vector part is g⁻¹vg, so h·v at the next cut equals h′·v at the present cut. Here h,h′ have components (12,−12,∓16)/25. Equal second moments imply ⟨xz⟩=⟨yz⟩, hence both vanish by letter exchange. Also w is constant over cuts. Thus **all cut averages of coordinate polynomials of degree at most two** coincide for a layout and its reversal. This is an obstruction for simultaneous access to the entire collection of those means.

**Sharp projection.** For any unit coefficient vector (a,b,c,d) the difference between ⟨(aw+bx+cy+dz)³⟩ and its reverse is exactly

    6d(b²−c²) ⟨x²z⟩.

Its absolute coefficient is at most 6|d|(1−d²), maximized at |d|=1/√3. Use the same maximizing axis for all pairs,

    S = ⟨(√(2/3)x + z/√3)³⟩.

For length 26, exactly 64 layouts are equal to their reversal up to translation. The smallest nonzero mirror difference occurs for

    00000000010001111111110111
    00000000011101111111110001

and equals

    22453610064066887330661187389190423511040000000000 / (26 · 5^78 · 3√3).

Every other pair is farther apart on this same axis. Thus S attains the **global maximum of the minimum separation** over all normalized linear projections followed by cubing and averaging. The minimum is about 5.02308593 × 10⁻⁸. A total scalar error below half that gap suffices for nearest-value identification. This optimum concerns fixed X,Y and this measurement family.

**Exact reproduction.** Run `python3 orientation.py`, `python3 mixed.py`, `python3 cube.py`, then `python3 optimal.py`. The first diagnostic print once used a noncanonical key (orientation_first.txt), now corrected. orientation.json records 189 real-component values across 316 words and mixed.txt records that the pair (w,⟨x²z⟩) already distinguishes all. Even the rational projection x+z works (cube.txt). optimal.json represents S by integers (A,B) with common denominator 26 · 5^78 · 3√3 and numerator A+B√2. optimal.py compares all 49,770 pairs by exact integer signs and squares, retaining the unique limiting pair in optimal.txt. Independent `python3 intervalcube.py 48` uses 05 QuaternionBall, balanced_product, TernaryBall square roots and direct cubing of all 8,216 products. Every component encloses its exact fraction. The intervals for S are disjoint with nearest gap at least 4006736982065671/3^48. Scales 32 and 28 also separate all layouts (ic.txt and ic*.json, endpoints in units 3^−scale).

### How much resolution can repetition buy?

**For this fixed cubic reader the supremum of the smallest separation over all positive repetition counts is 0.000557420759719553…**, about 11,097 times the single-pass gap. No finite repetition count attains it. The mechanism combines equidistribution of circuit phases with an exact packing constraint. Of the 316 layouts just eleven enforce the optimum. Two of those eleven are mirrors and must move together under repetition.

For a concrete tradeoff between pass count and resolution, 9 passes yield a minimum separation of about 1.54335 × 10⁻⁷, 194 yield 1.75535 × 10⁻⁶, and 72,941 yield 2.54658 × 10⁻⁶. These counts were selected by a binary64 search through 100,000, then independently certified at ternary scale 96. The much larger supremum gives no short waiting-time guarantee.

**Reduction to a geometric problem.** For layout i let wᵢ=cos θᵢ be its real component, θᵢ in (0,π), and define Zᵢ=Sᵢ/(1−wᵢ²)^(3/2). Each cyclic product has the same θᵢ. Taking its k-th power multiplies every imaginary component by sin(kθᵢ)/sin θᵢ. The new reading is therefore

    Sᵢ(k) = Zᵢ sin³(kθᵢ).

There are 189 distinct w values, each shared by one, two or three layouts. The closure of the readings as k varies consists of **all** vectors Zᵢ t_g where one independent multiplier −1 ≤ t_g ≤ 1 applies to each group g of equal w.

Here are the arithmetic details for this finite instance. Write w=a/m, m=5^26. The 189 numerators are coprime to 5, so 2w cannot be an algebraic integer. Hence none of the phases exp(iθ) are roots of unity. For every two distinct a,b, the integer (m²−a²)(m²−b²) is nonsquare by direct integer square-root check. Thus each phase lies in a different imaginary quadratic field. In the compositum each field gives a distinct nontrivial sign character, taking its phase to itself or its inverse. Apply every automorphism to any multiplicative relation and multiply the resulting relations with exponents given by one chosen character. By character orthogonality this isolates just the chosen phase raised to its exponent times the group order. Its exponent must be zero. This works even when the square classes have dependencies. Every nonconstant Fourier mode on the 189-dimensional torus now averages to zero by geometric summation, giving equidistribution and hence the stated closure. In particular every strictly suboptimal positive gap threshold is exceeded with positive asymptotic density.

**Upper bound from eleven points.** Indices in this paragraph are zero-based in optimal.json insertion order, with the corresponding bit strings printed in sup.txt. Select, in this order,

    66 115 209 307 217 6 259 39 120 310 100.

Write C=Z₁₀₀, f=Z₆₆/(Z₆₆−Z₁₁₅) and D=C/(5+f). All eleven readings are in [−C,C], where C≈0.00290287605. Layouts 66 and 115 share one multiplier with Z₆₆ positive and Z₁₁₅ negative. If the gap is δ then layout 66 has absolute reading at least fδ, with f≈0.207692752. Suppose δ≥D. In sorted order layout 66 must be the middle of these eleven. Otherwise six gaps must fit on one side, but 6D>C+|Z₆₆|. On the side toward the nearer endpoint five gaps must fit, forcing

    5δ + fδ ≤ C.

This gives δ≤D. Equality requires an endpoint at absolute C. Only layout 100 has that radius among the eleven. Its multiplier would have to be ±1, impossible for any finite k since its phase is not a root of unity.

**Attaining the bound in the closure.** Place the eleven selected readings at (j+f)D, respectively for

    j = 0, −1, 1, −2, 2, −3, 3, −4, 4, −5, 5.

The first two require exactly the same multiplier by definition of f, and the last requires 1. Use each selected multiplier on its entire group. All other multipliers are the explicit rational decimals in repaired.txt, one row per group in first-occurrence order, ignoring those rows already fixed by the eleven. Every multiplier has absolute value at most one. Every pair involving at least one layout outside the eleven has separation above D by at least 1.67219 × 10⁻⁹. The remaining gaps follow exactly from the displayed grid. Continuity and the phase closure finish the argument.

**How to check or reuse it.** After optimal.py, run `python3 sup.py` with repaired.txt. This uses 05 TernaryBall at scale 96 to bound the constants, verify the inequalities and enclose the separations. sup.json stores radii with sign and target readings in units of 3^−96. sup.txt includes field checks. For finite counts run `python3 repeatcube.py` then `python3 powercheck.py` (repeatcube.txt, powercheck.txt, powercheck.json). The latter evaluates sine ratios by balanced addition and cosines by the product-to-sum identity, keeping the angular denominator implicit.

To regenerate the packing, run `python3 instance.py`, `g++ -O3 repairpack.cpp -o repairpack` then `./repairpack < instance.txt > repaired.txt`. The initial greedy search in pack.py reached 0.00045 (pack.txt) and stalled when previously placed readings blocked later groups even after fixing the eleven (dense.py, dense.txt). The successful search projects the forbidden distances from occupied readings back to intervals on the new group's multiplier. Sweep the interval endpoints for a position of minimum weighted conflict, evict conflicting groups and reinsert them with growing priority. Fixed groups stay put. The recorded run with mt19937 seed 297 needed 450 insertions including repairs (repairpack.txt). Floating point selects the candidate. Only the separate certificate depends on it.

**Size test.** `python3 extendcube.py 21` checks every antipodal word at each even length 2 through 42 up to translation. At each fixed length the single-pass S values are all distinct using exact integer coefficients in Q(√2) after clearing the common scale. At 42 this covers 49,940 layouts. For all tested lengths, ⟨x²z⟩ vanishes exactly on the reflection-symmetric layouts. The smallest mirror gap can fall to about 1.37 × 10⁻¹⁶ at length 38 (extendcube.txt, final column measures mirrors only). Whether a chiral antipodal word can have exactly zero cubic signal remains open.

## Equal time-dependent correlations, opposite inventory transport

**Can a measured movie of local exchange statistics predict transport?** Two 56-row channels have identical complex waves at every tick, identical counts of openings and writes, and identical spatially averaged two-point exchange correlations at every spatial lag and every pair of times. In one, every isolated tracer has bounded unwrapped displacement. In the other, every tracer winds ballistically. The difference is the arrangement of four register changes. This is a model result from samcalc 2.1 contact dynamics. The observational distinction is between spatially averaged correlations and following tagged inventory through the contacts.

### Minimal instructions for the example

Use the seam construction detailed in the next section, C=4, gear 3 PROJ3, no lift feedback. The 112 seam sites are indexed in cycle order starting at site (0,3), then (0,0),(1,0),(1,3),(2,3), etc. Set alternating bytes 69 and 168, B=2 except B=70 at the listed indices, zero initial e,H. The register initialization is an experimental hook. The stock adjacency, gate, tile updates and inventory exchange rule are unchanged. The same symmetric launches +1 on horizontal seam bonds and −1 on vertical seam bonds produce norm 224. A fully occupied pair has no visible hop. Here an enabled exchange means the swap would occur with exactly one endpoint occupied.

|Exceptional chain indices|Gaps in rows|Cycle data (d,w)|
|---|---|---|
|0,8,28,64|4,10,18,24|(2,0),(110,0)|
|0,8,36,56|4,14,10,28|(4,−1),(8,4),(31,12),(69,−15)|

After the 552-round transient, a class of d starting sites returns to the same site after 277d rounds with signed winding w. Mean velocity in chain edges per round is 112w/(277d). The two patterns are unrelated by translation or reversal, as their gap multisets differ. Full 2D simulation through round 829 gives 179868 writes, 92848 openings and 90184 enabled exchanges in each case. The two limiting transport laws follow by exact periodic repetition of the exchange sequence. The cumulative action need not repeat.

**Why correlations agree.** The marker positions have the same ordered pair difference multiset modulo 112: zero four times, 56 twice, and ±8, ±20, ±28, ±36, ±48 once each. The three-point count for offsets (8,28) is one versus zero. All markers are aligned at multiples of four and separated by at least eight sites. As shown below, each changes only a four-edge exchange neighborhood with the same time profile. If ρ is the marker indicator, the disabled-exchange field at round t is the circular convolution ρ*f_t with one common four-edge profile f_t. Thus any spatial sum of products at fixed lag and arbitrary times depends on ρ only through its pair differences. Complementation gives the enabled field as each edge is scheduled once per round. At individual ticks the background is the fixed matching mask and marker translation preserves parity, so the same statement holds. This concerns the exchange capability before conditioning on occupancy. The actual tagged occupation history separates the two channels.

An even stronger compressed example uses six markers on R=5832 with row gaps 486 times (1,1,2,1,4,3) and its reverse, keeping the matching order and internal marker orientation fixed. The first has (d,w)=(193,2),(951,6),(1530,−5),(8990,−3); the second has (586,0),(11078,0). All spatially averaged exchange correlations through order **three** agree, including any fixed choices of times. On a twelve-site coarse grid each marker pattern has exactly one of each antipodal pair. Center its indicator by subtracting 1/2. Antipodal translation negates the result, annihilating every centered odd correlation. Pair differences agree under reflection, so the full triple counts agree too. Embedding the grid into the seam merely rescales the allowed differences. Expanding the convolution products transfers equality to the time-dependent exchange field. third.py checks the entire triple multiset. This large case uses the exact reduced contact map; the 56-row case also has direct 2D verification.

For context, [Understanding Degeneracy of Two-Point Correlation Functions via Debye Random Media](https://arxiv.org/abs/2107.12856) studies different media with matching two-point statistics. Here the distinguishing output is a deterministic all-tracer winding classification despite agreement even across time-separated exchange observations. Wider literature priority for such switching networks remains unchecked.

### Reading the hidden medium with one fixed bond

For the two R=56 preparations above, a single detector that reports **whether an inventory hop occurred** can distinguish the layouts and recover an arbitrary nonuniform channel occupation up to global complementation. No local register, sign of motion, wave amplitude or observation of another site is required. This is possible because the hop depends on occupations transported from previous contacts. It differs from measuring whether a bond would exchange a mismatched pair.

Number chain bonds by their first site in increasing cyclic order. Begin after the common 552-round transient. At bond 58 observe rounds 1 through 219, 222, 223 and 245, counted from one. These 222 binary samples are individually timed, once per selected round at the bond's scheduled tick. One execution per unknown preparation suffices. A known occupancy at one site resolves the remaining complement. If the channel starts all full or all empty there are no hops and the layout is unobservable by this method.

**Optimality.** For either known layout the exchange mask is independent of occupation. Trace labels forward through all enabled swaps, including invisible exchanges of equal occupations. At a monitored enabled bond the hop bit is the XOR of the two initial occupancy bits carried by these labels. At a disabled bond it is zero. Thus each layout gives a linear map on 112 bits over the binary field, annihilating the constant vector. To identify every nonuniform occupation modulo complement, both maps need rank 111. Their images must also intersect only at zero to distinguish the layouts. Therefore at least 222 fixed binary hop samples are needed even allowing multiple sites. Concatenating the two 112-column maps horizontally gives rank 222 at the indicated observations. Gaussian elimination fixes one free bit per block to zero. Exactly one block is nonzero for a nonuniform valid record. It identifies the layout and the channel state at the transient boundary, and inverse permutation through the known transient gives the initial state.

All 112 possible individual bonds reach rank 222 within 581 rounds from the boundary. The earliest fixed bond from that start is 58 at round 245. Starting instead at launch the earliest is bond 54 at round 392. If the observation window can be shifted within the periodic regime the shortest consecutive span is 233 rounds, achieved by skipping 90 rounds after the transient and reading bond 103. This window length is distinct from the number of independent measurements. Shifting the start by 277 rounds independently permutes the two blocks' columns, so all offsets are covered in one period.

**A simpler signed measurement for one particle.** Integrate net signed crossings at any single bond for 69 complete periods (69×277 rounds) from the transient boundary. At every bond for every single initial tracer the bounded layout gives absolute net count at most 13 and the ballistic layout at least 15. This is the first whole-period horizon with a separating absolute threshold on even one bond. At 110 periods the bounded count always returns to zero. The finite test is not monotone in observation duration.

There is also a general current law. For independent Bernoulli occupancy of probability p, net current through a fixed cut over n periods equals the sum over initial labels of initial occupation times that label's signed crossings. Mean current is zero because each swap contributes opposite crossings. Variance divided by n² tends to p(1−p) Σ w²/d, since each of the d sites in a cycle crosses the cut nw/d + O(1) times net. The coefficient is zero in the bounded example and 28965/2852 in the ballistic one. This ensemble statement follows from the exact permutations; no random-number experiment is involved.

**Reproduce.** Run python3 -B flux.py, meter.py, earlymeter.py, onebond.py and actual.py using the two saved events files. flux.txt retains the signed extrema, meter.json and earlymeter.json the per-edge timing frontier, times.json the exact selected rounds. onebond.py checks all 112 basis inputs, uniform cases and a mixed pattern under both layouts. actual.py directly instruments the W_inv hop branch in 06, supplies the same mixed initial occupation to each layout, and verifies exact inversion with one bit after 797 rounds (actual.txt). shortest.py retains a basis favoring later timestamps to find shortest full-rank suffixes. consecutive.py and no232.py also check all 277 start phases × 112 bonds for spans 222 and 232. The 233 witness is recomputed by ordinary elimination. These binary computations use the observed samcalc permutations, without modeling hop rates statistically.

### Error tolerance is set by the least frequently seen tracer

For a fixed bond start counting immediately after the 552-round transient. Let T_j be the first number of rounds by which every possible single tracer has crossed that bond at least j times **in each layout**, counting both directions positively. Let D_j be the earliest prefix giving minimum Hamming distance at least j among distinct observable states (nonuniform occupations modulo complement and layout, plus the single null record). Then D_j ≥ T_j since a sparse record has its own distance from zero. The same upper bound on distance follows by changing one site of a nonuniform occupation while keeping both preparations nonuniform.

**Finite discovery.** For the 56-row pair, D_j=T_j at every one of the 112 bonds for j=2,3,4,5. For j=1 equality holds at only 104. At bond 6 every tracer has appeared by round 393, yet the single tracer at chain index 33 in the bounded layout and index 78 in the ballistic layout have identical hop records through that point. Full recovery there requires 438 rounds. Positions here refer to the post-transient start. The equality for higher distances is established by enumeration for this pair.

|Minimum distance|Earliest rounds|One best bond|Meaning|
|---|---:|---:|---|
|1|245|58|Exact readout|
|2|374|30|Detect one erroneous bit|
|3|437|59|Correct one erroneous bit|
|4|484|67|Correct one error and one erasure|
|5|590|92|Correct two erroneous bits|

The five-hit prediction is a direct shortcut to the reliability horizon for this example. The optimum detector depends on fault tolerance. The first three distances also show why contact coverage alone does not explain every clean readout.

**Method.** The two sets of possible records are binary subspaces. The set of differences of records in their union equals their linear sum, since a difference of two members of the same subspace is already in that subspace and a cross-layout difference gives any prescribed sum. First require the full rank 222 established above. For every dependent measurement row, retain its expression in preceding independent rows as one parity check. Each dependent row has its own new coordinate, so these checks span all constraints. The syndrome of a single missed or spurious hop is the corresponding check-matrix column. Minimum distance at least five is equivalent to all syndromes for zero, one and two errors being distinct. At 590 rounds this gives exactly 174346 syndromes. A dictionary corrects the record before the earlier linear solve. At 589 rounds on edge 92 a single-layout difference at site 67 of the ballistic channel contributes only at rounds 13,69,220,301, so two errors can create ambiguity. At 436 on edge 59, bounded-site 34 contributes only at 44 and 375.

Run python3 -B robustmeter.py, sparse.py, missed.py, verifyfast.py, twomistakes.py and repair.py. robustmeter.json and sparse.json give per-bond times, missed.txt gives null vectors for the eight exceptions (second block starts at 112). fastcoverage.txt verifies distances 4 and 5 at the visit thresholds, and twomistakes.txt independently checks the earliest two-error prefix against all shorter-by-one alternatives. repair.txt checks syndrome cardinality, examples and one-short collisions. verifycoverage.py is a slower equivalent distance check. verifyfast.py packs wide binary columns as bytes for pair-sum set membership. The corrections address erroneous readings at known sample times, not a changed exchange law.

### Multiple markers and the effect of spacing

The single-marker result below provides a four-edge profile of period P=277 after the transient. For multiple markers use even row gaps g≥4. Each has disjoint support and identical local evolution. Record entry from the left at relative position −3 or from the right at +2, together with the round phase. Follow local swaps until exit at +5 or −4. The 554 entrance states cover all 1939 position-phase states of the seven-site section exactly once before exiting. Store exit direction and local elapsed rounds minus 4 for rightward or minus 3 for leftward exit. Add the corresponding row gap to obtain time to the next section. This compiles the entire lattice into 554 states per marker, independent of gap lengths. Counting signed inter-marker transitions divided by marker count gives winding. The number of rounds per cycle divided by P gives d. Adding 554 rows to any gap preserves transitions and windings and adds twice that gap's traversal count to d.

Two individually transmitting markers can arrest motion. On R=124 a single marker gives all winding; a second at a separation of 62 rows creates the bounded R=62 quotient as predicted. Separation 50 also confines every tracer. At R=20 the two-marker outcomes for separations 4,6,8,10 are mixed, mixed, all winding, all bounded, respectively. **All four** have 63406 writes, 33160 openings and 31828 enabled exchanges through round 829. At R=10 a second marker with gaps 4,6 restores all winding. Across all 277² ordered gap classes, the following table counts transitions from a single marker to two markers on the same total height.

|One marker|Two all winding|Two mixed|Two bounded|
|---|---:|---:|---:|
|All winding|30912|26990|822|
|Mixed|6875|9016|175|
|Bounded|1031|882|26|

### Files and reproduction

Run python3 -B with scattering.py for the compiled entrance map, arrangements.py and homometric.py for gap searches, third.py for triple matching, checkhomo.py then correlate.py for both full 2D runs and every scheduled exchange field, and verifytwo.py, check20.py and checkorder.py for independent arrangements. Corresponding .txt files retain results; events10.json and events14.json contain tick and endpoints for every enabled exchange. The 2D hook records the predicate before occupancy filtering and reconstructs the complete one-period permutation with unwrapped displacements. This tests the contact reduction independently of the gap compiler. For the gap census run kernels.py to write scattering.tsv, then:

    g++ -O3 -std=c++17 pairs.cpp -o pairs
    ./pairs < scattering.tsv > pairs.txt
    python3 -B paircount.py

This is integer enumeration of the prepared samcalc scatterer. paircount.txt counts ordered pairs, weighting unequal gaps twice. It cross-checks equal gaps against the quotient and small cases against the Python compiler. A next question is how many observation errors can be tolerated at a single current meter.

## One register selects seven families of transport resonances

**Main result.** A single register change in an otherwise ballistic channel can stop all net winding for exactly seven even-height classes. On the same stationary wave, heights 8,10,12 give respectively all winding, all bounded, all winding trajectories. This is a finite-period scattering result on a family of arbitrarily large tori. The control is arithmetic information in the medium. No wave intensity observation distinguishes these cases on the shared sites. Winding refers to the unwrapped motion of a single occupied site, not total current from a filled lattice.

Use the following winding-channel construction (derived below), gear 3 PROJ3 with feedback disabled and arbitrary even width C≥4. Index the seam in order by ring(R,C) in routing.py: row zero columns C−1,0 then row one columns 0,C−1, and so on. Let N=2R. Give even chain positions byte 69 and odd positions 168. Initialize e=H=0 and B=2 except at index 0 where B=70. These are custom admissible register initializations in a peer copy. Use symmetric horizontal seam amplitudes +1, vertical channel amplitudes −1, zero elsewhere. With no lift the full complex wave simply negates each tick. The norm is 4R. A round has the three scheduled matchings, with only M1 and M2 active on the cycle. For B=2 throughout, two counterpropagating streams move one row per round.

|Even R modulo 554|Eventual unwrapped motion|
|---|---|
|10, 62, 170, 180, 258, 260, 302|Every tracer bounded|
|58 further classes in delay.txt with both zero and nonzero winding|Mixed|
|Remaining 212 classes|Every tracer ballistic|

**Derivation.** All sites make one register step at each active layer. B mod 3 flips each time, so whether adjacent residues disagree is invariant. Only −1,0 and 0,1 are opposite-residue pairs. Only these edges can supply nonzero closure trits. On a same-lane edge the partner affects high register digits but cannot affect the current site's byte or B mod 4, since the feedback coefficient vanishes mod 4. Outside −1,0,1 the unperturbed two-byte toggling is therefore exact. The only exchange indicators that can differ from one are on edges starting at −2,−1,0,1. Denote their ordered four-bit row by h. The reduced three-site dynamics uses the full gear-3 B, byte and e at each site. Each adjacent exterior contact sees the known toggling byte and same residue lane, so no higher exterior digits are needed.

Enumerate at round boundaries until the three-site state repeats. For 70 the first repeat is at 829 with prior occurrence at 552, giving a 277-round cycle. Over that cycle the four edges transmit 223,209,215,235 times respectively. The finite search uses exact 05 register operations and 06 rotations in impurity.py. Change only the exceptional B to 106 and every exchange remains enabled. Choose 10 instead and after 1645 rounds the two central edges stay closed. This sensitivity is possible even though 10,70 and 106 agree modulo 12.

**Flight-delay calculation.** Before each vertical layer record position and round phase modulo P=277. Vertical swaps use odd starting indices, then seam swaps use even ones. Outside the four affected edges every odd position advances two chain steps per round and every even one retreats two. Keep only positions −3…3 at round boundaries. On exiting to i=4 or 5, or to its negative counterpart where reachable, skip floor((N−|i|−2)/2) free rounds, reentering at the opposite side of this section. Count +1 winding for positive exits and −1 for negative exits. The compressed map is a first return of a finite permutation. Every orbit meets the section because a free trajectory travels straight to it. Its cycles give triples (d,w,k) of elapsed rounds divided by P, signed winding and number of exits. The mean signed velocity is Nw/(Pd) chain steps per round. Zero winding gives bounded repeated excursions. Summed d is N.

Adding 554 rows adds 554 free rounds per exit, exactly two periods, leaving the return positions and phases unchanged. The new triple is (d+2k,w,k). Thus the bounded/winding classification repeats forever. delay.py enumerates R=4,6,…,556 and verifies the lift one period higher. At R=4 the two triples are (1,7,73),(7,−7,481). At R=10 they are (7,0,192),(13,0,362). The finite transient only permutes starting labels.

**Reproduce.** Run python3 -B impurity.py, verifyimp.py, longverify.py, winding.py and delay.py; matching text files retain outputs. The extra FULL4 search had no detected state return within 200,000 rounds for the nine tested values, so the 277-round classification is specific to the PROJ3 case. The first attempt impurity_first.py used the wrong exterior residue after one layer. Its output impurity_first.txt is superseded. The corrected exterior representative is 10 (mod 3 equal to 1; mod 4 equal to 2) at the second layer. verifyimp.py checks the tracked occupation and exterior toggling on 4×4 at 60 rounds; longverify.py checks the 10×4 B=70 case through 829 rounds with the full 2D simulator. winding.py composes every swap without flight skipping. delay.py checks that uncompressed spectrum at R=4 through 20 even and at 552 and 556. The 05 and 06 hashes are printed by prepare.py and stored in sources.

The compressed scattering approach replaces transport simulation at arbitrarily large heights with at most 7P section states. A useful next experiment is to place a second independently programmed defect at a variable separation and test whether two individually transmitting configurations can arrest every trajectory.

## Identical complex waves drive stationary, ballistic and reflecting inventory

**A single preparation routes conserved inventory forever without resets.** The same complex wave, including its phase at every tick, and the same counts of openings and tile changes can accompany no motion, two opposite moving streams, or any partition of a winding channel into an even number of reflecting segments. A 20-site example first restores its inventory after 120 full rounds. The distinction is stored in the initial tile pattern and observable in inventory coordinates. The construction uses the original 06 seam port ordering and an experimental initial register hook. The following sections give separate control and switching results accessible with stock initialization.

### Reproduce the transport rule

Use the even R×C wall (R,C≥4) with gear 5, local feedback, any coupling mode. Take the cycle of 2R sites in columns C−1 and 0, comprising the horizontal seam links and vertical bonds in those columns. Launch symmetric +1 on these horizontal links and −1 on these vertical bonds. Initial B=2 on the channel, e=H=0 and positive chirality. Choose any binary marking σ on its sites, with bytes 69 for 0 and 168 for 1. Place arbitrary paired W,M inventory. Off-channel sites can keep the standard initialization.

1. **Confinement.** At both seam columns output port zero points away from the cycle (06 appends horizontal neighbors in column order). The two incident occupied amplitudes cancel at every site. Grover scattering negates and reverses them. The tile phase hits an empty port. M0 never opens. M1 vertical and M2 seam edges all open. Each participating site has the same contact count and its B residue modulo 3 alternates between 2 and 1, so paired sums never enter the closure ideal. All correction trits are zero.
2. **Persistent marking.** B mod 4 stays 2 because the selected trit is zero on both bytes. The active-axis rule gives 69→168 with action 6 and 168→69 with action 8. Thus both labels toggle at each contact and return after a round. Their Gaussian scans are 1 and i respectively. The gate's pre-rotation J is nonzero exactly on edges joining unlike labels, and this test is unchanged by simultaneous toggling. Each such gate exchanges binary W and M entries. Equal entries are unaffected. The wave does not read the inventory.
3. **Why local lift preserves the full complex wave.** At any history index channel H values are either all zero or all between a positive minimum and at most 4/3 that minimum (14 per completed round plus 6 or 8 midway). Write a,b for channel minima of the self and neighbor snapshots, using zero for missing entries. Each channel L=local_h is ≥a+2b. The global mean is at most (2/C)(4/3)(a+3b), strictly below the channel lower bound when a>0. At the first positive self snapshot, tick 3, a>0 and b=0. Earlier all lifts vanish. Every occupied edge therefore gets the same U=(3−4i)/5 from tick 3 onward. After T ticks the entire wave is its initial value times (−1)^T U^max(0,T−3). This closes the induction in steps 1–2. Norm is 4R; every three ticks add 2R openings, 4R tile changes and 14 per channel site to H. The cumulative H record precludes calling an inventory return a full-state recurrence.

### The exact transport map

Call an edge active for inventory if its endpoint labels differ. Every even-cardinality subset of the cycle edges is possible: integrate the selected XOR differences once around the ring. Complementary labels give the same wiring. There are 2^(2R−1) such masks. Uniform labels hold inventory fixed. Alternating labels activate all edges. The M1 then M2 swaps shift the even checkerboard stream down one row and the odd stream up one row, crossing the seam each round. After R rounds both return. A single isolated occupation therefore travels ballistically at one row per three ticks. Variation of R changes the return time while preserving this speed.

A missing exchange edge cuts the ring. Each path component of k vertices experiences every one of its k−1 adjacent transpositions exactly once per round. Their product is a k-cycle: each newly used edge joins distinct forest components and merges their permutation cycles. This is the classical tree transposition fact (see [Dénes factorization discussion](https://www-users.cse.umn.edu/~reiner/Classes/Math8680Fall2014Papers/schaeffer.pdf#page=12)). The model-specific mechanism realizes these cycles through hidden tile markings under a common complex wave. One occupied site per component gives first simultaneous stroboscopic return after the least common multiple of the component sizes. Parts 3,5 give 15 rounds; parts 3,4,5,8 give 120. More generally, parts 1 through 4m have even count and total divisible by four. Their least common multiple grows at least as 2^(4m−1)/(4m): each binomial coefficient in row 4m−1 divides lcm(1,…,4m), since each prime-power level contributes at most one carry in the factorial valuation difference. A largest entry is at least the row average. Thus recurrence can exceed every fixed power of the channel length.

A discriminating experiment would monitor complex amplitudes and tagged binary occupations simultaneously, with the same initial inventory under two label masks. Wave-only measurements cannot infer the transport here. The propagation is of modeled inventory, with no energy conversion assigned per hop. The seam is an explicit port-order effect. A later section checks the consistent-left alternative. Whether equally programmable transport occurs with the default checkerboard B and no custom map remains open.

### Evidence

Run python3 -B with gears.py (small contact-cycle search), conveyor.py (earlier 44/69 traveling preparation versus 69/69), routing.py (general 69/168 family), and period.py (inventory return times). Same-stem .txt receipts. The 05 and 06 path/hash pair is printed by prepare.py. routing.py asserts the entire complex wave, site actions, tile toggling and inventory permutation at every tick, testing all 256 markings at 4×4 for three couplings and six additional markings each at 6×8 and 8×6. routing_first.txt retains the initial site ordering whose adjacency assertion failed before simulation. Correcting the row parity in ring() restores the actual seam graph. period.py checks every tick up to 360, recording stroboscopic returns in period.txt. This is a single run per preparation, without resetting between rounds.

### Default registers: finite diffusive regime under an exactly stationary intensity

Keep the seam wave but restore the supplied checkerboard registers and byte 67. Use feedback none so the alternating wave is exact for every tile trajectory. The moving inventory can be tracked by labeling all initial sites and applying each allowed transposition. Each label's trajectory equals that of one isolated occupied site started there, independent of other occupations. Count displacement in signed unwrapped cycle edges, recording each M1 or M2 layer as one contact time. Across all initial sites the mean displacement is identically zero.

**Question and prediction.** Do default registers still support persistent transport? A first comparison model, uniform independent tile, B mod 4 and closure trits, gave exactly 21672/27648 for PROJ3 and 65016/82944 for FULL4, the same rate (ideal.py). The actual rates split. A second comparison retains the joint site state (byte,B mod 4). Start from a fixed byte and uniform residue. At each contact propagate the 96-state distribution through the actual rotation and register residue table, alternating e, taking fresh independent balanced closure trits. For a pair readout draw both endpoints independently from that distribution but share the command correction with opposite signs. Uniform t1 (or t1+t2 mod 3) makes the uncorrected axis uniform. This is deterministic integer enumeration, no random draws. It predicts a lower PROJ3 exchange probability than FULL4. The fresh-trit assumption removes spatial and temporal correlations; its remaining error is measurable.

For another diagnostic, suppose the swap decisions along a tagged trajectory are independent with probability p. A successful hop preserves the next attempted direction, a missed hop reverses it, due to alternating matchings. Thus the velocity second moment is p and the lag j≥1 product expectation is p²(2p−1)^(j−1). Summing the geometric series gives long-lag mean squared displacement per contact p/(1−p). This diagnostic takes measured p as input. The site model above predicts p separately.

|Configuration|Site prediction, mean of contacts indexed 80,81|Measured p|p/(1−p)|MSD/lag at 512|at 1024|at 2048|
|---|---:|---:|---:|---:|---:|---:|
|36-row PROJ3|0.775031|0.773865|3.4221|3.4041|3.4051|3.4041|
|36-row FULL4|0.783109|0.782501|3.5977|3.5574|3.5579|3.5578|
|50×22 PROJ3|0.776033|0.775559|3.4555|3.4183|3.4443|3.5052|
|50×22 FULL4|0.783052|0.782589|3.5996|3.5592|3.6007|3.6291|

The first two rows pool six widths 4,6,8,10,12,14 with active_j enabled. The last two use the prediction posted before testing 50×22, initial channel byte 84 and active_j disabled. The predicted ordering of p and long-lag spread held. The 36-row data are strikingly close to linear MSD over the last three lags. Width-specific slopes vary (rates.txt). Each case spans 16,384 rounds. Averages use all sites and overlapping time windows, with no assumption of independent samples. A ring of height a multiple of 36 repeats the initialization every 36 rows. Repeating the pattern increases the domain without creating new independent realizations.

**Exact eventual boundary.** With feedback off the finite state (tile,B,e,schedule) autonomously generates the swap sequence. H accumulates but cannot affect these choices. Hence the sequence eventually cycles. Over each period the tagged sites undergo a permutation and each accumulates an integer displacement. After a label completes its permutation cycle the net displacement is an integer multiple of the circumference. Its subsequent unwrapped motion is either bounded or ballistic with periodic fluctuations. A finite interval of linear MSD therefore gives a transient diffusion law. The crossover time and winding distribution are unknown.

**Evidence.** Execute python3 -B with transport.py, ideal.py, marginal.py, freeaxis.py, validatefree.py. The reduced contact simulation uses 05 step, scans, trits, feedback encoder and 06 orbit tables. It suppresses empty edges and the known wave sign. transport.py verifies every channel tile, B, H and a tracked occupation against the instrumented 2D method through 20 rounds in all modes on 6×8. validatefree.py checks the alternative axis setting on 8×10. The PROJ3 reduced survey uses gear 3 by exact projection (B mod 108 suffices for m,t0,t1 and the commands); FULL4 uses gear 5. The forecast uses gear 5 for both. Set OPENBLAS_NUM_THREADS=1. Run python3 -B tracer.py 3 0 16384 and python3 -B tracer.py 5 1 16384 into tracer3.txt and tracer5.txt; run python3 -B forecast.py 0 and 1 separately into forecast0.txt and forecast1.txt. Integer arrays record successful site steps, squared displacements and velocity products, with no random initialization. Run rates.py and summarize.py for rates.txt and summary.txt. The early transport.txt endpoint measurements alone had visibly variable slopes, motivating the full lag averages.

## Four equal-intensity phases write any cyclic bit pattern on the moving front

**Main discovery in the stock 2D law.** Choose one launch phase per row. With exactly four available symbols a front transmits any binary word on neighboring row pairs. It reissues each bit six columns later with intensity multiplied by 4096/531441. The moving decision stays exact through a changing medium. Four symbols are necessary under this encoding. The output is the time-resolved sequence of gate events and register updates. Later events may overwrite a site.

### Protocol

Use the supplied 05 engine and 06 torus, even R≥4, zero initial lift and standard initialization, local or disabled feedback. On every row i launch symmetrically between columns 0 and 1 using a Gaussian integer z_i selected from

    A = 3+4i,  B = 3−4i,  C = −5,  D = 5.

Use two additive real and quarter-turn launch tuples as needed. Every directed input intensity is 25 on these links. Total norm is 50R. Either PROJ3, FULL4 or CHIRAL5 works. For positive c≡1 mod 3 and width >2c+1, read the scheduled vertical bond from row i to row i+1 at column c and tick c when i+c is even. Thus c=1,7,13,… reads odd row indices, c=4,10,16,… even ones. Rows are cyclic. The forward path argument in the next section gives incident fields (2/3)^c times the two launch symbols. Every crossing of this type has score sign determined by

    3 Re(conj(z_i) z_{i+1}) > 25.

The native product THREE_CODE (128 bits, COMPLETED, CERTIFIED_ENCLOSURE, point endpoints; gram.py, gram.submitted.json, code.txt) returned Gram rows (25,−7,−15,15), (−7,25,−15,15), (−15,−15,25,−25), (15,15,−25,25). Equal letters always open. A,B,C are pairwise closed. D opens with A and B.

- With no zeros, use A everywhere.
- With at least two zeros, cut the row cycle at the zero edges. Give each resulting path a constant letter, alternating A,B across cuts, using C on the final path if there are an odd number of paths.
- With one zero, put A,B across it in row order, D next and A elsewhere. All remaining edges open.

**Minimality.** Assume a fixed alphabet of nonzero symbols, one symbol per row and the same symmetric comparison on all observed edges. A single zero demands two distinct closed endpoints connected by a path of open edges. At most three symbols would therefore require at least two distinct open pairs, leaving only one possible closed pair. But a word with one open edge and R−1 closed edges must then traverse that closed pair an odd number of times and use the same pair to close the cycle with an open edge. Impossible.

**Phase tolerance.** At equal magnitude let α=acos(1/3). A pair opens for circular distance below α. For this rational alphabet the smallest allowed margin among pairs used is α−acos(3/5), so independent phase perturbations of magnitude strictly less than half this gap are safe. For encodings using two open edges to bridge the singleton closed pair, the triangle inequality also gives an upper bound. For such a bridge, tolerance δ requires α+2δ ≤ 2(α−2δ), hence δ≤α/6. This supremum is attained in the strict-error sense by the ideal phases ±2α/3, π, 0 with the same construction. The ideal phases are an analytic design. The integer quartet above was tested directly.

Run python3 -B alphabet.py. alphabet.txt covers every nonempty and empty bit word of length four through c=7, plus three length-six words through c=16 across all modes. Every scheduled pair is checked against the actual exact fields and Boolean result. From c=4 it also checks whether the upper B register changes. The reading's stock launch method is instrumented to retain states and gate arguments. There is no custom phase port in this experiment.

### One simultaneous register image, or two byte images

A more efficient stock launch moves every symbol from the horizontal bond 0–1 to **1–2**. This odd bond is idle at tick zero. Two leading fronts now preserve both inputs. At tick t=4,7,10,… on width C≥2t+4 the two vertical sampling columns are

    c_left = (2−t) mod C,     c_right = 1+t.

They have opposite parity. For each bit i choose the unique one with i+c even, and take the post-tick register at (i,c). The entire word is available in a **single snapshot**, with bit value (B mod 3)−1. One contact suffices because initial B is 1 mod 3 there, all nonmultiplicative terms vanish mod 3 and the multiplier is 2 mod 3. These are the first possible openings at those sites. This decoder uses R binary observations to recover an arbitrary R-bit message. No smaller number of binary observations can encode all 2^R choices.

To see why both fields remain exact, each launch end at tick zero transmits an unmodified 2/3 copy toward its outside neighbor. Unlike a launch on an even bond, the leftgoing port cannot be modified by a simultaneous tile write. At each subsequent new column the earliest incoming pulse has no competitor. It can transmit along a phase-sensitive port since the byte is still 67. The two delayed lift snapshots predate activity at that front. After t−1 horizontal steps and a vertical turn, each incident amplitude is exactly (2/3)^t times its row symbol. The two sides have not overlapped across the periodic boundary. Therefore the same phase code works with one register read per bit. twin.py checks both incident fields, openings and residue changes for all 16 four-row and 64 six-row words at tick 4, plus a six-row singleton-zero word in all modes at ticks 4,7,10,13 (twin.txt).

**Byte-only readout.** In stock gear 5 PROJ3 width 20, test whether either byte of the selected edge differs from 67. OR this test across the tick-4 and tick-7 observations, each at its own sampling column. This decodes every word for every even row count R≥4. Here is a finite reduction supporting the all-height statement.

1. A closed front edge leaves both bytes at 67. On an open front edge the resulting pair is independent of the incident amplitude. Only the initial row/column registers, initial tiles, and the gate outcome enter the tile update.
2. At a fixed column with nonwrapping row edge i→i+1 the initial register pair repeats every 36 rows by 06 initialization. For the edge R−1→0 it suffices to check every even R modulo 36.
3. bytes.py, bytes.txt give the exhaustive 36-row pattern for open edges. For C=20, tick 4 invisible indices are 0,3 mod 12, and tick 7 invisible indices are 6,9 mod 12. Thus no interior position is invisible at both times. tworead.py, tworead.txt check all-open words for R=4,6,…,36, spanning all possible wrapping odd indices except 1 modulo 36, plus mixed 36-bit examples. wrap38.txt completes the last class with read((1,)*38) from tworead.py, again with no doubly invisible edge. These snapshots are computed by identical deterministic prefixes, so no reset is needed in an instrumented walk.

The original launch with only right-front sampling had a complication. At tick 7, inspecting the older tick-4 endpoint pair alone can leave a bit ambiguous. memory.py, memory.txt count the ambiguity sets and distinct whole-column outputs for the canonical encoding. The simultaneous fronts remove that dependence on decoding older writes. The readout refers to in-run measurements; the unchanged 06 public return supplies summary statistics, so the research wrapper retains the internal snapshots.

### Full matching capacity in one scheduled layer

Independent row words coexist at maximum binary capacity **RC/2 arbitrary decisions on the RC/2 edges of M1**. Launch one coded R-bit word on each of the C/2 horizontal M2 bands (columns 2k+1 and 2k+2 modulo C). Give each endpoint of its symmetric launch the same symbol. M0 tests only zero pairs. At tick zero each vertex has exactly one nonzero input, hence sends 2/3 of its symbol vertically. At tick one every vertical gate reads the two symbols from its own band. The even and odd row edges use opposite columns. This partitions M1 into C/2 independent cyclic words. All preparations have the same directed intensities and norm 25RC. Every M1 Boolean pattern is attainable. The capacity here counts decisions of one matching, not the number of possible analog wave observations.

At the end of tick one, read B mod 3 minus one at each checkerboard-even endpoint. This exactly recovers the bit. Even after arbitrarily many further ticks, the simulator's existing first_open_tick variable equals 1 there iff the bit was one, since tick zero had no openings and this variable is set once. It is diagnostic storage separate from the evolving medium. Reading 06 returns only tiles_touched, an aggregate of this array. Exposing the array directly would give a low-cost exact decoder for the historical word. At two ticks tiles_touched equals twice its Hamming weight.

Run python3 -B dense.py, public.py and readers.py. dense.py exposes existing internal variables at return. dense.txt covers all 256 4×4 PROJ3 messages at two and eight ticks. On a 10×14 torus all three modes retained the 70-bit example in the first-open diagnostic at 24 ticks even though all 140 sites had opened by then. The example was also compared field by field with the stock return at two and 24 ticks.

**Temporary loss in the public readout.** public.py directly calls unmodified 06 at every horizon. public.json preserves all write-count arrays for the 4×4 PROJ3 canonical encoder with local feedback and no inventory. The number of distinct writes_2d snapshots over 256 messages is 128,231,256,255,256,256,256,256,256 after 2 through 10 ticks. A monotone cumulative count at each pixel thus admits nonmonotone information about the message. Only 01011001 and 11011001 coincide at five ticks. The former leads by one at sites 2,3,15 after four ticks, the latter catches up at all three after five, and the former leads again at 15 after six. Site numbers are row-major from zero, messages concatenate row words by increasing odd launch column.

|Elapsed ticks|Fewest individual counters for injectivity|Number of minimum subsets|Minimum Hamming distance using all 16|
|---|---:|---:|---:|
|4|11|1|1|
|6|8|45|1|
|8|7|431|4|
|10|6|42|3|

readers.py builds all pairwise difference supports, removes supersets of smaller supports and exhausts coordinate subsets in order of cardinality. A subset distinguishes every message exactly when it meets every support. readers.txt supplies a minimum subset for each row. The eight-tick full image can correct any one arbitrary count error and detect up to three. These distances describe the fixed finite code, independent of a noise distribution. Recovery from the public counts alone at larger sizes remains open.

### Stock public readout and inventory routing independent of the register values

**A wave selects any desired subset of vertical inventory swaps at once.** In the dense protocol prepare the initial tiles with the existing defect_tiles argument, 73 on even checkerboard sites and 193 on odd sites. Give each vertical bond one occupied even endpoint for a detector, or start with arbitrary binary inventory for routing. Stop after two ticks. The public writes_2d values ORed across the two sites give the message bit. With the detector preparation the occupied endpoint in W_final_coords independently gives the bit. For general inventory every selected edge exchanges its two entries, every other edge leaves them alone. W and M agree and their totals are conserved. Neither decoding requires the B initialization to be known. This works in all three modes with initial e=0 and zero lift, and is insensitive to active-axis fallback. The only input that depends on the message is the wave.

Reason: tick zero has no openings, and the vertical port is never the phase port. Thus these tile preparations leave the vertical code intact. On a first opening the endpoint commands are p+δ and q−δ modulo four, where p=(B+m) mod 4 and m is the selected tile trit, similarly for q (05 Ring3kRegister.step, 06 command formulas). The four possible p values as a set for byte 73 are {0,1}; for 193 the set is {1,2}. Their sum cannot vanish mod 4. Every nonzero command changes a byte in orbit(67) about every axis and has strictly positive action, as verified by the rotation table. The old scans 2+i and 2−i give J_g=−4. Thus an open gate always writes at least one tile and performs the conditional inventory hop of 06 lines 306–315. A closed gate does neither.

There are exactly 16 ordered pairs of orbit bytes satisfying the disjoint-sum condition among 576. This condition is also necessary for a guarantee across all modes and arbitrary initial unit registers in gear 5. If p+q=0 choose opposite mod-3 lanes and make t0+t3 equal −p modulo 4 in FULL4. Two balanced trits attain all four residues. Choose the closure sum accordingly, then choose the individual mod-4 residues independently by CRT. Both commands vanish. All 16 safe pairs have |J_g|=4 or 5. This necessity concerns uniform protection across arbitrary B. For only fixed low residues there can be further choices.

Run python3 -B on robust.py and router.py (all 256 messages × three modes in each stock test), and allregister.py (experimental B initialization, 16 residue pairs × 81 closure words per mode packed eight at a time). Same-stem .txt outputs. All 3,888 packed contacts moved inventory. Some moved it despite only one endpoint byte changing. An initial byte control is available in the supplied interface. Arbitrary B here is a diagnostic extension.

**Arbitrary inventory rearrangement across prepared shots.** Send a single symmetric unit pulse on a desired edge. Prepare its endpoint bytes 73,193 and leave all others at 67. Stop at the first appointment of its matching M0, M1 or M2 (one, two or three ticks). For M0 the pulse immediately opens. For M1 the two reflected amplitudes are −1/3 with no vertical phase. For M2 there is no intervening vertical opening because the pulse endpoints have different vertical neighbors and no opposing vertical inputs. The two successive reflections give 1/9 in both directions times the same product of port phases. Any incidental M2 openings elsewhere have both old bytes 67, hence J_g=0. Width four exposed such an extra opening in router.txt. The localized tile preparation protects all spectator occupations. Only the requested transposition acts on inventory.

Compose the transpositions by passing the returned inventory into fresh runs. A path of length d exchanges its endpoints by d forward swaps followed by the first d−1 in reverse order. Intermediates are restored. Match surplus to deficit sites, omitting equal-occupation swaps. This reaches every binary inventory of the same size on the connected torus. Each run resets tiles, wave, clock and registers. This is a prepared sequence, distinct from autonomous transport in one unbroken walk. swaps.py and swaps.txt test 936 stock shots covering all edges on 4×4 and 6×6, all local occupancy pairs with spectators occupied, and three couplings, followed by an explicit six-site rearrangement.

The strongest open transport question is how many such programmable swaps can be concatenated before a reset becomes necessary.

### Blind decoding across three dynamics and 123 read times

An 11-counter reader suffices to identify every one of the 256 dense 4×4 messages from **one** cumulative writes_2d image, even without knowing the elapsed time (6 through 128 ticks) or coupling (PROJ3, FULL4 or CHIRAL5). Ten never suffice over this set. Use gear 5, local feedback, default checkerboard, no inventory and the canonical encoder in dense.py. The reader assumes exact integer counts and that preparation family. This is exhaustively finite. No timing robustness beyond the tested interval is assumed.

Read row-major indices 0,1,2,3,5,6,7,11,12,14,15. Example:

    python3 -B decode.py 10 9 14 17 9 10 9 8 15 8 13

returns 10001001. All 94,464 word/mode/time cases produce 82,974 distinct projected tuples, each mapping to only one message. decode.py checks every lookup and without arguments cross-checks three stock runs (decode.txt). Starting at tick 5 is impossible even with all counters by the earlier collision.

|Allowed elapsed ticks|Minimum fixed sensors with mode and tick unknown|
|---|---:|
|6…128|11|
|8…128|10|
|16…128|8|
|64…128|7|

For each candidate subset, sort projected images and seek an adjacent equal pair with different messages. Every such pair excludes every subset of its full coordinate agreement set. Iterate by increasing cardinality skipping excluded choices. universal.txt lists solutions. For the first row a separate checker lower.py reads lower.json and verifies 3,497 agreement masks covering all 8,008 possible ten-counter subsets. The lower bound applies to any decoder of these fixed individual counters. A later reader can require fewer sites because cumulative writes preserve a trace of the dynamics, despite transient losses.

**Known time and mode.** Exact minimum-distance enumeration finds the earliest injective three-counter projections at elapsed tick 87 for PROJ3 (sites 8,12,15), tick 77 for FULL4 (0,3,10) and tick 77 for CHIRAL5 (2,3,4). These triples are unique at their respective first horizons. No pair works through tick 128. All 16 counters first reach minimum Hamming distance 11 at ticks 117,114,112 respectively, allowing five arbitrary count errors at those times. Neither distance nor sensor count can be assumed monotone.

Compute distances efficiently by marking the coordinate agreement mask for every pair of distinct messages and every subset of each such mask. A marked projection has minimum distance zero. For every unmarked mask S the distance equals one plus the smallest distance after deleting one member of S, since deleting a differing coordinate of a closest pair achieves this decrease and no deletion can decrease it by more. This recurrence handles all 65,536 subsets exactly. Pooling agreement masks from equal-time comparisons gives a fixed wiring for a known but variable timestamp (fixed.txt); this is a different question from blind decoding.

**Reproduction.** Run python3 -B movies.py MODE 128 separately for the three named modes. MODE.jsonl stores [message,128 count images] per line from a count-only trace hook. PROJ3 traces were checked against public.json for all 256 words at ticks 2…10. Run python3 -B with frontier.py, fixed.py and unknown.py each followed by PROJ3 FULL4 CHIRAL5. Then run blind.py, universal.py, witness.py, lower.py and decode.py without arguments. Corresponding .txt files preserve summaries. MODEdist.json gives [distance, representative mask, multiplicity] by elapsed time and sensor count. NumPy 1.26.4 indexes exact small integers and supports the finite enumeration after samcalc simulation. No random inputs.

### Action and finite sensitivity

For just the row 0 and 1 launches, on the open side, untouched register pairs at c=4 and 10 modulo 12 alternate between (37,56) and (91,2), directly from 06 initialization. Byte pairs immediately after those events are (41,67), (67,67) in PROJ3 and CHIRAL5 versus (67,162), (134,41) in FULL4. H increments summed over these two events are 11 and 25 respectively. The second PROJ3 opening changes registers despite zero tile changes. These are local increments at first contact. They illustrate why gate counts, tile changes, cumulative action and wave norm are different observables.

An experimental strict detector floor F on combined incident norm admits an otherwise open front only when (d²+j²)(4/9)^c > F. For F>0 and c=4+6k this gives max(0,ceil((log((d²+j²)/F)/log(9/4)−4)/6)) admitted repeats before a domain cutoff. Exact comparisons avoid roundoff at equality. In writing.py and writing.txt, unit launches with F=2(4/9)^10 admit c=4 and reject 10 and 16. Floors 10⁻⁵ and 10⁻⁴ admit 4 and 10 and reject 16. Applying the floor at every gate preserves the leading fields. This is a detector modification, not a floor in W9 itself. A physical array could measure the decoded word versus distance and imposed floor while keeping all launch intensities fixed. Whether the word remains recoverable from the final tile state alone is open.

## A fading wave repeats a binary decision, and one decision redirects half the measured intensity

**Stock simulator finding.** Launch two parallel, symmetric horizontal unit-bond patterns with positive amplitudes d and j at the same column on consecutive rows. The short code below needs only 06 with its intended 05 import. No custom states, ports or feedback changes. On the 6×6 torus the entire sequence of 432 scheduled gate tests over 24 ticks takes just two values throughout the following interval.

|x=j/d|Openings|Tile changes|Final inventory coordinates|
|---|---:|---:|---|
|1/6 ≤ x ≤ 3−2√2|126|169|(1,0), (2,5)|
|3−2√2 < x ≤ 2/11|130|185|(1,5), (2,5)|

    from prepare import bw
    w = bw.BrickWall2DTorus(6,6,gear_k=5,coupling_mode="PROJ3",feedback_mode="local")
    for d,j in [(6,1),(11,2)]:
        print(w.run([(0,1,d,0),(6,7,j,0)],(0,6),24))

The normalized outgoing intensity distribution has a **finite discontinuity** at x*=3−2√2. The total variation distance between the two limits is zero through tick 1, exactly 16/6075 + (256/54675)√2 at tick 2, 0.301767 at tick 8, 0.582706 at tick 20 and 0.512594 at tick 23. Thus at tick 20 an appropriate set of directed ports carries 58.27 percentage points more of the total on one side than on the other. This is redistribution. The exact norm is 2(d²+j²) throughout. W9's strict comparator supplies the discontinuity. Hardware could test its finite-resolution version by sweeping the ratio and recording the first vertical decision, output intensities and the receiver inventory.

### Why a moving front carries the same decision

After the first scatter each vertical amplitude at column zero is its own horizontal input times 2/3. The vertical port has no tile phase. Tick 1 tests this edge, with score proportional to 6x−1−x². Its lower positive root is x*. At equality the gate stays closed. Adjacent bracket trajectories leave sites 0,6 in byte 21 or change both to 73. Their outgoing phases affect the next interference.

**Propagation rule.** On a wider even torus, with the same launches at columns 0–1 on rows 0,1, every c=4+6k with k≥0 and width >2c+1 repeats the decision at tick c. This holds in all three coupling modes with local or disabled lift, zero initial H. The two directed vertical fields there are exactly

    (2/3)^c (d,j).

The path from column 1 to column c uses c−1 horizontal transmissions and one vertical turn. At first arrival on that path no other port supplies an input. A horizontal reversal, earlier vertical step or the route round the other side would cost extra time. Every transmission therefore multiplies by 2/3. The phase port is leftward along these positive columns and cannot affect the forward or vertical output. A site in column m≥2 first receives from behind at tick m−1 and cannot open a bond there until a counterpropagating input exists, no earlier than tick m. Thus the delayed self and neighbor H snapshots used on the leading path have no action there, including the initial zero histories at launch. Column 1 can write immediately but its self term at tick 1 still reads initial H. This excludes local lift on the advancing inputs even when the wake is active. The vertical bridge joins the correct rows at even c and its matching is scheduled at c≡1 mod 3. These conditions yield the six-column spacing.

Each repeat has 4096/531441 of the preceding sampled intensity while the ratio and W9 decision persist. No minimum absolute amplitude enters W9. On the open side there can therefore be arbitrarily many openings on increasing domains at fixed launch norm. This concerns comparator events. The model assigns no external work price per event. The closest supplied comparison is reading 13's bipartite subfloor transparency. Here both directions are populated at a precisely scheduled advancing bridge. A physical test should record where detector noise or a minimum signal floor stops the sequence.

### Reproducible branch certificate

Run python3 -B on stock.py, stockcert.py, small.py, band.py, region.py and front.py. Matching .txt files retain output. prepare.py loads 05 and 06 by exact path and prints SHA-256 (also in sources). stock.py runs both the original method and a trace-only copy. A gate hook records the original Boolean result. D=2^70, n=3D−floor(√(8D²)). Ratios (n−1)/D and n/D straddle x*. small.py exhausts 1≤j≤d in order of d until the same transcripts are found and checks both through the original run method. The table witnesses use the smallest d in this search.

Each forced transcript gives linear fields from two basis runs (1,0),(1,1), hence a rational quadratic per attempted W9 test. stockcert.py evaluates the signs exactly at x* in Q(√2), using the derivative on each side for nonzero quadratics vanishing there. On 6×6 only index 18 (zero-based) vanishes nontrivially. band.py also checks each outer rational endpoint and every internal quadratic stationary point on its corresponding side. This establishes the full interval table by induction. The field at equality uses the closed side by strictness; the integer launch interface realizes the rational points. stockcert.json gives rational pairs (a,b) for total variation a+b√2 for each tick, computed by exact signs of intensity differences and division by 4(1+x*²).

region.py and region.json compare 72 combinations of size, column, feedback and coupling. At size 8 and above a second vanishing decision appears at tick 4. front.py checks the advancing formula on 6×(2c+4), both sides of the threshold, three modes and two lift settings at c=4,10,16. All 36 checks returned exact amplitude agreement. front_first.txt preserves the initial partial run; repeated inspection of a dynamically generated function raised OSError, corrected by building the rectangular wrapper once.

A useful samcalc upgrade would retain the gate transcript alongside the exact wave and allow forced linear basis replay for certified sensitivity. The next sections extend the mechanism to engineered confinement, directional coupling and phase readout.

## Distant active loops switch each other from confinement to release

**Main result.** In an experimental port map of the 2D samcalc wall, K isolated six-site loops on N sites keep writing forever without radiating if N > 16K. For 12K ≤ N ≤ 16K they simultaneously eject exactly 32K/45 of their 12K amplitude norm on the third scatter. Thus on 6×16, five loops stay confined and adding a sixth makes every loop emit. There are no direct links between loops. The cause is the global average inside the “local” feedback rule. A programmable network could test this by summing outgoing intensities on the unused ports after three scatters while toggling distant loop preparations. This requires a shared controller computing the mean.

### Construction and derivation

Use the 06 brick wall and gear 5, local feedback, default active axes, all registers B=2, all tiles byte 69, initial e=0, positive chirality and no inventories. Place K disjoint two-row, three-column hexagons with even checkerboard top left and no edge between different hexagons. Put H=1 on their vertices, zero elsewhere. Each loop has symmetric ±1 on its edges alternating around the perimeter, zero elsewhere. Set each loop vertex's phase port to its one outside neighbor by reordering its adjacency list. These are explicit experimental changes to initialization and port orientation. The matching order M0,M1,M2 and feedback law are unchanged.

As long as occupied edges receive equal lift phase, zero incoming sums give negative reversal. The outward port remains empty regardless of its tile phase. Each M0 horizontal opens on four vertices per loop. Each M1 vertical joins endpoints with equal previous contact counts (both zero or both one this round). The final M2 horizontals join endpoints with one contact each. Hence paired registers always agree, have nonzero residue mod 3 and produce closure zero. This applies to all three modes. Reading 05 Ring3kRegister.step and the orbit.py recurrence give alternating changes 69→168→69 with H increments 6,8. B remains 2 mod 4 and e alternates. Each round adds 14 everywhere on the loop and changes every loop tile twice. The cycle repeats in these variables irrespective of upper trits.

Write L for local_h in 06 lines 230–245. At tick zero no phase fires. Tick one has L=1 on the loops and zero elsewhere, so every occupied edge fires. At tick two L is 9 on four sites and 3 on two sites joined by a vertical edge. The global sum per loop is 48 (30 from the latest six histories and 18 from three copies of the six initial units). The test compares mean endpoint L strictly to 48K/N. For N/K ≥12 only the edge with both endpoints at 3 can fail. It does so exactly at N/K ≤16. The other edges take U=(3−4i)/5. Each of the two affected vertices then emits outward norm (4/9)|1−U|²=16/45 on this same scatter. Tile phase preserves that norm. Distinct arcs make the contributions additive.

For N/K >16 all occupied edges keep firing. At tick three the global sum per loop is 148 and each loop L ≥15 (minimum self 7 plus neighboring 7 and 1). At tick four the sum is 264 and L ≥29. For tick t≥5 let q=floor((t−2)/3)≥1. In the two histories used, all loop H values are between 14q+1 and 14q+15, since t−1 ≤3q+3. Thus L ≥3(14q+1) on each loop and global sum ≤24K(14q+15). The latter divided by N is strictly smaller than the former. This completes induction. The theorem concerns intensity confinement and continuing writes, with no assigned energetic price per write.

### Checks and corrections

Run python3 -B with each script below. Matching .txt files preserve outputs. The scripts import the supplied 05 and 06 via prepare.py, the in-memory run hook in seam.py and uniform initialization in active.py. Sources and hashes are in sources. Matrix rank is available natively, while the scheduled threshold, tile updates and delayed lift combination requires the supplied simulator.

- hex.py tests three sizes and all modes. One loop with outward ports and H=1 completes 243 ticks with 972 changes. H=0 loses proportionality at tick 2. Default ports lose it at tick 0.
- prediction14.py and prediction14.txt preserve the first failed prediction at 72/5 sites per loop. It omitted the six outside-neighbor contributions to total lift per loop. debug.py exposes the actual sum 240 for five loops.
- density.py checks proportionality until departure or 30 ticks in 24 arrays. instant.py records exterior norm at tick 2. leak.py reads tick 3, when the outward arcs carry 32K/81 in released cases. The first estimate of emission timing was one tick late because edge phase precedes scattering. The 24 cases use PROJ3. No random inputs.
- The most useful next change is a configurable phase port and a recorded global threshold trace. The important next question is how this transition changes under finite-speed feedback.

## Selective writing with trapped waves

On the clean bipartite brick wall orient each edge black to white. Assign directed amplitudes S+A and S−A respectively. Require S and A separately to sum to zero over the edges incident at each site. Incoming sums vanish, so the clean Grover scatter is negative reversal. Thus S changes sign and A stays fixed. The exact W9 test reduces to |S|² > 2|A|². Where every edge fails this strict test, induction keeps every register and tile fixed and the wave returns in two ticks, or six including the three-match schedule. This uses zero initial lift, byte 67 and the update in reading 06 lines 230–336 and reading 05 w9_octave_gate.

Two adjacent hexagons support alternating edge signs normalized to +1 on their common bond. Choose S as their sum and A as their difference. Each alone has equal S and A magnitudes and stays silent. Together only the common bond can open until its first appointment. This predicts local writing from two individually silent compact inputs. Tile and feedback updates after opening require separate analysis.

### Equal-intensity phase switch

Normalize the preceding inputs by 1/2. Equivalently launch on black tails of the left hexagon with alternating coefficients ±a, white tails of the right with alternating ±b, both positive signs on the shared edge. The coin swaps tails and negates. Only the shared edge sees two nonzero inputs. It opens exactly when 6 Re(conj(a)b) > |a|²+|b|² at its first scheduled tick. Equality stays trapped. At unit modulus the threshold is cos(relative phase) > 1/3. All directed intensities agree across these preparations, and total norm is 12 with zero global cross term because the directed supports are disjoint. Local coherent addition at W9 distinguishes them.

For 8×8, gear 5 PROJ3 local feedback, a=b=1, the first opening at zero-based tick 1 writes bytes 28 and 21 at sites 18 and 26. After three scatters norm 16/45 lies outside the original eleven undirected edges. At tick 4 the same edge reopens. Through twelve steps 69 tile changes occur. With b=i,−1,−i no opening ever occurs and leakage stays zero. A detector summing intensities outside those edges after three steps distinguishes the preparations in a programmable three-port walk with coherent threshold and phase feedback. No physical cost per write is specified.

Run python3 -B trap.py > trap.txt. The in-memory copy of 06 removes automatic reverse launch duplication and exposes tick events and final locals. It retains the exact norm assertion. prepare.py binds 05 explicitly, hashes and paths in sources. No menu operation implements this W9/CRT torus. The 45 cases span sizes 6,8,12 and all three coupling modes with no random inputs. early.txt uses case(8,2,0,t) for t=1..8 and sums norm on arcs absent initially in both directions. Native THREE_FACES (faces.submitted.json, rank.txt, 128 bits requested, exact Q(i) elimination) gives rank 9 on 11 edges with one vertex row removed. The omitted row follows by bipartition, so the two alternating faces exhaust each component's space on this support.

Reading 13 suites 2 and 4 study coincidence and probing. Here cancellation also removes clean spreading indefinitely. A directed launch and event trace interface would make such comparisons available directly. Open question: which openings preserve compact support despite subsequent feedback?

Translation survey (python3 -B survey.py > survey.txt) varies 14 common vertical bonds, three coupling modes and three feedback settings on 8×8. Columns after source paths are mode, feedback, row, column, opens, writes and exterior norm after 18 steps.

### Active winding channel with an exact 243-tick register return

An 8×8 local-feedback wave makes 2592 tile changes in 243 ticks with no transverse leakage, and can repeat indefinitely. The tile and register cycle returns while the cumulative lift grows. The channel winds around the torus and occupies only two columns. Its location reveals an implementation asymmetry relevant to interpreting transport.

Reading 06 appends horizontal edges in increasing column order. Output port zero, the only port affected by the tile phase, points left except at column zero where it points right. Thus both endpoints of the wraparound link phase their outward ports. On every even R×C torus with R,C≥4 put +1 in both directions on all wraparound horizontal bonds and −1 in both directions on vertical bonds of columns C−1,0. All other amplitudes vanish. Each participating site has two cancelling inputs. Negative reversal therefore retains the wave up to global sign. The tile can rotate arbitrarily because its phase multiplies zero. The norm is 4R. Only M1 and M2 open, R bonds each. With feedback disabled this holds for arbitrary registers and tiles. Uniform feedback also preserves it when phases agree.

For local feedback use a custom initial uniform B=2, byte 69, e=H=0, chirality +1 and empty inventories. This is a unit residue preparation replacing the example checkerboard. Every active site experiences one identical update in each M1 and M2. Indeed B stays a unit modulo 3, hence 2B never qualifies for closure and every decoded command correction is zero. Chirality remains positive. The common H history on the channel has two channel neighbors and one outside neighbor per site. Hence each occupied edge receives the same delayed phase even under the local trigger. This closes induction including all three couplings. With h the common local_h on the channel, the occupied-edge trigger is simply N h > sum_h. At steady positive cumulative lift the common phase need not reset when the registers return.

Exact enumeration of the single-site recurrence using the 05 register and 06 rotation tables (orbit.py, orbit.txt row 69 2) returns to the initial (s,B,e) after 162 contacts with 162 changes and H increment 1134, no transient. Thus every 243 ticks the schedule and these local variables recur, with 324R changes and H increasing by 1134 per occupied site. This is ongoing activity at fixed norm. H records action in the algorithm. No conversion from H to supplied physical energy is assumed. Conversely byte 67 B=1 reaches a 162-contact orbit with zero changes after seven contacts (synced.txt), even though openings continue. Both media give identical intensity movies for all time.

Reproduce with python3 -B followed by each of seam.py, synced.py, orbit.py, active.py, redirecting to the same stem .txt. The in-memory source edits record first departure from global proportionality, and expose byte and register initialization. active.txt final nine rows check 243 ticks at 6×6, 8×8 and 10×12 for all modes. Its preliminary cycle table uses default byte 67. Tuple fields for full runs are final zero-based tick, opens, writes, proportionality, minimum and maximum channel H. No random sampling. In seam.txt original checkerboard PROJ3 without lift gives 484 changes through 60 ticks. Moving to columns 3,4 or simply swapping the first two ports at column zero to make left consistent breaks proportionality at tick 1. Local lift with default checkerboard breaks it at tick 3. Loss of proportionality need not imply immediate exterior energy. All 126 earlier two-face survey cases have nonzero exterior norm at 18 ticks.

For samcalc 3.0 expose an explicit phase port per vertex and retain its map with each receipt. The tested left-consistent variant isolates the seam dependence. A programmable map could route this mechanism along an arbitrary even cycle by pointing each tile phase outside the cycle. The local lift argument additionally requires matching synchrony and equal neighboring lift histories.

### Finite-speed alternative turns the density switch into directional coincidence

**A pair emits from only one member.** Repeat the active loop preparation in one two-row band starting at row zero, potential loop left columns 4j on a torus of width 4m and height at least six. Each occupied loop has seed H=h>0 on its six vertices. For this prototype replace the global mean by a neighbor comparison. Define D(v)=3L(v)−Σ L(w) over its three neighbors. Apply the edge phase exactly if D(u)+D(v)>0. This is finite range, using one further neighbor exchange on the delayed field L. It has no instantaneous dependence on a lattice-wide average.

Let b_j indicate presence, periodic indices. At zero-based tick 2 the outward norm from loop j is

    (32/45) b_j 1{(2−b_{j+1})h ≤ 6}.

For 3<h≤6 this reads the directional Boolean AND of neighboring occupancies. Only the rightmost vertical of the left member emits into the gap. Reversing M0,M1,M2 to M2,M1,M0 reverses the rule and the emitting side. The order of contact, independent of initial intensity, selects which loop supplies the outgoing wave. The signal measures outward norm at the first emission, with no claim about later backflow.

Derivation. Tick one has D=h throughout each loop. Label columns A,B,C left to right. Tick two has L=(3h+6,3h+6,3h) on each row. Outside neighbors of A and C touch one additional active vertex precisely when the corresponding adjacent cell is occupied. Thus

    D = ((2−b_left)h+6, 2h+12, (2−b_right)h−6).

Every internal edge except C–C has positive endpoint sum. C–C fails at the indicated inequality. The same outgoing 16/45 per endpoint as in the global model follows. Reflection about column 1 exchanges the two horizontal matchings and preserves vertical bonds on this band, giving the reversed case.

**All-time result for the band.** If no occupied cell satisfies the emission inequality then every loop stays confined forever. For a direct induction, continue the common-phase orbit and index b_left=l and b_right=r. Add h(2−l,2,2−r) to each row below to obtain D on either row of a loop.

| Tick | A | B | C |
|---|---:|---:|---:|
|2|6|12|−6|
|3|34|−8|12−6r|
|4|20−6l|36|12−14r|

These entries follow by substituting successive H increments (6,6,0), (8,0,6), (0,8,8) into L. After three more ticks every active H has increased by 14, adding 14(2−l,2,2−r) to each row of D. When (2−r)h>6 every vertical endpoint sum and each adjacent horizontal sum is positive on all rows. This closes the induction. Hence for intermediate seed the trapped occupancy patterns are precisely independent sets of the cell ring. For h>6 even the fully occupied band stays confined.

Reproduction. Run python3 -B with local.py (36 seed and placement trials), diode.py (schedule reversal), allbits.py (all 15 nonempty four-cell masks × two orders × h=3,4,6,7, checking exact output sites and rational norms), table.py (forced common-phase diagnostic for the coefficient table). Same-stem text files contain returns. The empty preparation is identically zero. Allbits includes the diode examples before the 120 checks. Here local.py implements the altered local comparator only in the in-memory run copy for feedback_mode local. It is an experimental alternative to the supplied local rule.

The closest literature located on the trapping mechanism is [Spectral and asymptotic properties of Grover walks on crystal lattice](https://arxiv.org/abs/1401.0154), which links Grover localization and graph topology. Reading 13 supplies coincidence and probe precedents. The model-specific results here concern the scheduled W9 writes, delayed lift and their exact release thresholds. Wider priority for nonlinear walk switching remains unchecked.

### Equal four-level receiver inside an active loop

Use the nearest-neighbor prototype with two loops at (0,0) and (0,4), H=4, 8×16, gear 5 PROJ3. Multiply the left alternating launch by complex a and right by positive b. The shared-gap conduits are empty initially. For a=b=1 outgoing gap intensity is 32/45 at tick 2. At tick 3 directed norm 128/405 reaches the right loop from outside (a Grover transmission factor 4/9). At tick 4 four internal arcs change and total internal right norm increases by 1024/3645. At tick 5 the right loop's bytes and B at 4 and 20 first differ from its isolated trajectory. Thus reception, interference and additional register response are separable in time.

In contrast, compare **different phases of the same sender**. On the path through tick 4 before mixed outputs can feed a gate, the arc 4→5 reads

    I = b² + (256/3645)|a|² + (32b/675) Re[(11−2i)a].

One way to obtain the coefficient is polarization. Until the incoming pulse meets the right-loop wave, every opened bond sees fields from just one launch, or the occupied side faces a zero. Thus homogeneous W9 decisions stay fixed under nonzero launch scalings up to this readout. The right-only alternating mode has unit intensity coefficient on this arc. For b=1 and a=1,i,−1,−i the observed numerators over 18225 are 29009,21233,10001,17777. Taking half differences gives the real and imaginary responses above. The pulse enters both internal outputs equally and the trapped amplitudes there have opposite signs, cancelling their cross terms in total intensity.

Choose a=(7−i)i^p and b=9. The product (11−2i)(7−i)=75−25i has a 3:1 ratio, so the four intensities on 4→5 at tick 4, sorted, are

    (38281,53833,69385,84937)/729.

Spacing is 64/3. No separate reference arm is needed beyond the occupied receiving loop. Total initial norm is 12(50+81)=1572. A two-bit phase signal survives at this port even when comparing all stored byte, B and H arrays and the two cumulative counters shows no difference among phases. Through tick 79, all four internal total norms coincide at each tick, and at every tick from 4 through 79 this single intensity distinguishes all four symbols. The equal spacing prediction concerns tick 4 only. The pulse changes the medium compared with absence of a sender. For a=(2+i)i^p, b=1 even the four phase preparations split in the stored arrays at tick 22.

Run python3 -B on travel.py (time series against receiver alone), phase.py (launch sweep), equal.py (predicted spacing) and checkequal.py (80-tick comparison), matching .txt outputs. In checkequal.txt columns after hashes are tick, equality of three arrays and two counters, number of distinct receiver internal norms, number of distinct detector intensities, and support size of the amplitude sum across opposite sender phases. This last size stays 12. A useful next question is the exact amplitude interval in which stored trajectories coincide for a specified receiver horizon.

### Exact launch margin for a nonlinear gate sequence

**The four-symbol alphabet tolerates a larger amplitude range than arbitrary phase.** Keep receiver b=9 and launch a=(7−i)x exp(iθ), x>0. For the complete 81-tick sequence of 5,184 attempted gates (ticks 0…80) of the preceding pair, the largest initial interval preserving every reference decision for all four quarter turns ends at x≈3.506068517714763. For every real phase the corresponding disk radius in x is ≈2.2274000975541663. The endpoints are excluded because W9 requires strict positivity. These are first boundaries from zero, with no assertion about isolated larger admissible intervals. The zero transmitter itself removes openings.

Fix the reference sequence. Under that sequence tile, register and lift choices are determined, and propagation is complex linear. Before each matching, common bidirectional edge phase cancels from the gate test. For the two incident arcs write the pre-gate pair as U + x exp(iθ)V. Half sum and half difference of the phase 0 and π trajectories at unit multiplier supply U,V. Verify the reference choices on those runs by replay. With Q(L,R)=|L+R|²−2|L−R|², the tested score is

    C + A x² + x (B0 cos θ + B1 sin θ),

where C=Q(U), A=Q(V), and Bj is the mixed term at quarter-turn index j. The other two phases give their negatives. Tick zero is invariant under these scalings by disjoint support. Among the next 5120 tests, 4960 have U=0 and keep their decisions by homogeneity. The other 160 have C=324. Their worst score at each x is C+A x²−x√r with r=max(B0²,B1²) for the alphabet and r=B0²+B1² for all phases. Positivity for every earlier gate justifies the fixed reference by induction. At the earliest root its minimizing phase actually fails a gate, since preceding scores are still admissible or another gate has already failed. Real-angle results extend the algebra analytically beyond the calculator's rational inputs.

For A>0 with r<4AC the quadratic stays positive. Otherwise test the decreasing branch using C+A x²>0, (C+A x²)²>r x² and, for A>0, 4A²x²<r. This last condition stops the search before a later positive branch. Exact bisection yields brackets ((n−1)/2^60,n/2^60] with n=4042221790698402417 (quarter turns, tick 23 edge 21→22, p=0) and n=2568017471833587302 (all phases, tick 22 edge 4→20). margin.json gives the exact winning coefficients. The first search margin_first.py stopped on an equal intermediate bracket at tick 6. margin.py permits ties and uses the decreasing-branch predicate.

Run python3 -B margin.py then python3 -B replay.py. The latter instruments the original 05 gate and compares every decision, recording integer inputs as X,Y,D for a=(7−i)(X+iY)/D and b=9 after dividing both launches by D. This common scaling is immaterial. All four lower quarter-turn inputs agree. Only p=0 changes at the upper test. For the continuous extremum the direction (−B0,−B1)/√r is rounded at 40 decimal places solely to construct nearby realizable Gaussian inputs. The two exact replays agree below and first close the predicted gate above. The analytic brackets use rational comparisons independently of that rounding. See margin.txt, margin.json and replay.txt.

This suggests a samcalc operation returning admissible launch regions from a recorded trajectory. The tested prototype uses four forward histories for polarization and checks. Two opposite histories would suffice with direct mixed-term evaluation. It replaces an angular and amplitude grid with one scalar inequality per gate. The remaining question is how these regions evolve past the first changed write.
### A single gate causes a certified jump in the intensity distribution

The four-symbol threshold above separates two trajectories with arbitrarily close initial waves and a finite difference in measured output. Keep phase index zero, and let x approach the first root near 3.506068517714763 from either side. Compare outgoing directed intensities normalized by total squared norm, using total variation (one half the sum of absolute differences). The one-sided limits have the following separation.

|Zero-based tick|Total variation jump|Largest single-port change location|
|---|---:|---|
|23|0|none|
|24|0.0071842736|23→39|
|25|0.0217274746|22→21|
|29|0.1510571410|2→18|
|43|0.2957075312|2→1|

Only the branch at tick 23, edge (21,22), is at threshold. It opens on the lower side and stays closed at equality and above in this neighborhood. A tile update changes outgoing phase at that tick, preserving intensity. At the next scatter this phase difference interferes with the other inputs. Sites 21 and 22 have outward phase ports feeding 37 and 23. The H increment enters the delayed comparison no earlier than tick 25 (history snapshot 24). Thus lift cannot account for the first jump.

**Certificate.** Run python3 -B jump.py for an ordinary side-by-side replay, then python3 -B certificate.py for a bound on the limits. First evaluate both bracket endpoint transcripts for 44 ticks. For each transcript force exactly that gate list on two basis runs x=0,1, using samcalc 05 and the same port map. These are linear basis evaluations conditional on the transcript. Interpolate each complex pre-gate field affinely. Compute the quadratic W9 score from its constant and slope vectors, checking both endpoints and any interior stationary point over the full bracket. Every gate other than the switching decision meets its own branch's required inequality everywhere on the bracket. At the switching decision both transcripts give exactly the same quadratic with negative derivative and opposite endpoint signs. Induction therefore validates the recorded histories on their respective sides, right branch including equality. This establishes a discontinuity rather than a large finite slope.

Subtract the two quadratic intensity functions per output arc evaluated at a **common** x, bound their absolute differences on the bracket as above, sum and divide by twice the bounded norm 972+600x². cert.json preserves lower and upper rational bounds at each tick plus a port with maximal lower bound and its individual bound. cert.txt formats the results. The branch calculation uses the continuous extension of the exact operations. Inputs approaching the boundary can also be represented by integer launches using common scaling.

**Causal checks.** Run python3 -B cut.py. These are interventions at the changed gate on the two rational bracket inputs. The comparison in cuts.json and cut.txt uses half the absolute intensity difference summed and divided by the common upper-input norm. Its small baseline includes the input difference. Keeping only the tile update gives the full tick-24 effect. Keeping only B,e moves the first large change to tick 25 (0.00484074). Keeping only H leaves differences below 3×10⁻¹⁹ through tick 29. Suppressing all port phases at tick 23 delays the effect to tick 25. These finite checks complement the unmodified-branch certificate.

For samcalc 3.0 the tested combination of transcript capture, forced basis replay and quadratic sign verification can distinguish finite jumps from smooth amplification in a one-parameter wave experiment. It does not require making the state space finite. A useful next extension is to certify jumps in the supplied default 2D setup without changing ports or the feedback law.

## What to carry forward

The most useful next experiment is to vary marker spacing and ask whether the gap between fixed and adaptive transport measurements continues beyond six levels. The distinction between the two costs survives even when the requested answer has only three possibilities. The layout theorem supplies an upper bound at every level. The remaining challenge is to find layouts that force those measurements while changing the motion.

The tested contact calculation in `scattering.py` and the full-site check in `checkwin.py` give a starting point for a reusable samcalc operation. Retain the transient, entrance phase, direction, delay and unwrapped displacement, then compare the resulting permutation with the explicit simulator on a small ring. This preserves the information needed to distinguish reflection from a trip around the ring even when the final site is identical.
