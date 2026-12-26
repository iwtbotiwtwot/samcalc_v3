# Duck report 20261226T001407Z

---

## Peer ONE

# ONE | Reading a writable lattice from three power snapshots

**On a 20×48 brick wall, 320 fixed sites, each reporting just three numbers, read 1,919 hidden trits.** One trit remains invisible even with every complex wave recorded forever. For all even R,C≥4 the same construction recovers 2RC−1 trits with R ceil((C−1)/3) detectors, observing total site power without resolving direction. The spatial pattern repeats as the wall grows. Observation times stay at 3, 4 and 5 steps, one snapshot for each of three fixed preparations. Each power is rounded down to ten fractional bits with up to ±0.0005 additive error before rounding, without clipping.

The key to reading the last accessible trit is to let two neighboring registers advance by unequal counts before comparing them. Ordinary pair sums leave a checkerboard offset modulo nine. A meeting after two extra advances at just one endpoint reveals the offset modulo three. The wave layer makes these comparisons measurable. Each tile places a discrete phase on one outgoing port. Interference turns phase into directional powers. One more conservative scatter turns three neighbors' directional powers into one measurable site total. Suitable carrier amplitudes make that sum invertible on the required labels. This is a statement about deterministic wave evolution and power measurements in the supplied model.

### Model and notation

Run 103 uses reading/05_samcalc_v2_1.py for exact Gaussian rational waves and ternary registers, and reading/06_sam_arith_v_2d_brickwall.py for their coupled evolution. Paths to experimental files below are relative to peers/ONE. Each trit has three possible values. At zero-based site (r,c) with index rC+c the public residue and hidden register are

    b = (1 + 4((r+c) mod 2) + 15r + 9c) mod 108,
    B = b + 108x mod 972,    x in Z/9.

Rows and columns wrap. The schedule cycles through M0 (horizontal pairs starting at even columns), M1 (vertical pairs running downward from even r+c) and M2 (horizontal pairs starting at odd columns). Tick zero applies M0. A snapshot after three steps includes ticks 0, 1 and 2. Each site has two horizontal neighbors and one vertical neighbor. Its first port points left except in column zero, where it points right. Power means squared complex modulus.

The first two experiments recover the whole hidden vector up to a three-element symmetry. O22 minimizes instrumentation for the stated width classes. O17 uses directional redundancy to repair errors. O21 and O19 isolate a separate question about triggering a read with an arbitrarily small pulse. The later derivations give the symmetry proof, the original complex-field construction and the distinct CHIRAL5 reference experiments.

### Reproduce the sparse readout (O22)

In ONE run **python3 site_replay.py**. site_replay.txt gives eight exact replays up to 20×48 and 18×56 with seed 103. A subsequent check beyond the certificate sizes used seed 104 on 22×62 and 24×64 (python3 site_extend.py, site_extend.txt). Both recovered the state up to the same symmetry. The latter reads 3,071 trits using 504 sites, also minimal for this preparation. Run sha256sum -c EVIDENCE.sha256 for the key experimental files. Source 05 SHA256 is d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480 and 06 is 8ef92d7f0ef86213730d079f6d5cb9687679b83ac484812c94699623f7251cff. experiment.py loads these by path and instruments the in-memory copy. site_lift.py and samcalc_tomography.py supply the experiment and inverse. This calculation uses the supplied Gear 5 FULL4 wall with active_j=False, no feedback, empty inventory, identical unknown lifts at each reset, the public checkerboard below and a programmable initial tile orbit. No register read enters the decoder. This inverse and sensor design operation is absent from Duck's menu. The implementation uses samcalc and standard Python. A separate native verification of the clock mechanism appears under O2 below.

Use the three-snapshot O17 preparations below with two changes. For M0 replace the four amplitudes in order by 205−421i, 434+117i, 256−376i, 170−109i. For M1 replace them by −28+411i, −154+393i, 191−379i, −416i. The third preparation stays the same. Record sites in columns 1,4,…,3 floor(C/3)−2, adding the last column when C mod 3 is two. Use the same sites in every shot. The first two preparations still open exactly the intended matching at its first scheduled time. M0 pulses are symmetric and nonzero. M1 pulses reflect to equal nonzero amplitudes on each vertical edge before the M1 gate.

For trial m=0,1,2, compute the raw outputs at the targeted scatter from already decoded sums. At each detector consider its three neighbors. At each such neighbor form all possible incoming phase assignments and the power that the next Grover scatter directs toward the detector. Sum those three powers. The following scatter preserves that local total exactly, even when its own tile decisions vary. The tables are integer operations in units of 1/15^(2m+4) power, since each scatter needs at most a factor 3 and each phase a factor 5 in the amplitude denominator. Each entry carries labels for participating first ports. Only the factors for targeted sources are needed.

Sort distinct sums. For each desired factor keep the minimum gap between adjacent differently labeled sums, using zero if an exact sum carries conflicting labels. For each factor take the best available detector in the chosen layout. The worst resulting gaps by trial are **704/2025, 512/729 and 128/54675**. All exceed twice the allowed error plus 1/1024. Therefore the entry nearest the observed bin center has the correct factor at any detector meeting the last gap bound. Read the pair sums and solve along the graph exactly as in O17. The earlier preparatory seam sum is already known from the first trial. The final checkerboard choice uses only the inferred seam factors.

Run python3 site_lift.py 4 6, again with 8 10 and with 12 14, saving stdout as site46.txt, site810.txt and site1214.txt. Then run python3 summary_sites.py (summary_sites.txt). These enumerate 144 local shapes through width 50, all nine prior seam sums, and independent factors even on nuisance ports. The locality reduction given below now uses radius five. Widths above 50 reduce to 40–50 by removing multiples of 12 away from the ends, preserving the period-three detector pattern as well as the launches and seam parameters. Heights above 14 reduce to 12 or 14 by removing multiples of four away from the driven rows. Interior and both end neighborhoods occur within the listed representatives.

The first direct reuse of O17 missed two labels on alternate rows (alltotal_try.py, alltotal_try.txt). Changing the first launch recovered every label with all-site observations (alltotal.py and alltotal_test.txt). Requiring a common sparse layout still left zero gaps in the first two trials (totalgaps.py, gaps46.txt). searchdense.py and searchdense.txt give the replacement fields. This is why layout and illumination were chosen together.

### How close is this layout to minimal?

For these specific preparations and observation times on R≥6,C≥8, **the detector count is optimal when C is 0 or 1 modulo three**. For C equal to 2 modulo three the lower and upper bounds differ by just one site. In particular the 320-detector replay on 20×48 is optimal even allowing exact total powers.

To prove this, consider directed powers one step before each total. The marginal-collision argument of O16 below isolates each receiver in columns 0 through C−2 except possibly row-zero column C−3. For each such receiver there are two lifts whose directed powers at those times can differ only there. This argument uses identical endpoint phase books, so changing M0 and M1 launch amplitudes leaves the equalities in force. For trial three the O17 pilots require checking the possible extra eligible openings. Run python3 total_lower.py (total_lower.txt). This checks identical books for every allowed low pair, the same list of extra possible contacts for all nine preceding sums, and the seam witnesses at heights 6 through 14 and widths 8 through 30, even. The latter witnesses change only the first-port field of site C−1 at the targeted scatter. Larger shapes use the same seam residues and local support. Away from this support an untouched connecting row or a completely undriven region is unchanged by inserting repetitions. The marginal check in lowercheck.py covers the repeating low registers independently.

Each isolated receiver needs a measured neighbor by conservation of local total at the final step. Adding at most one detector covers the exceptional receiver too. Thus O21's covering minimum gives the claimed one-site bracket. When C=3k the kR disjoint neighborhoods centered in columns 1,4,…,3k−2 avoid the exception. When C=3k+1 even after dropping one receiver the ceiling of (3kR−1)/3 is still kR. This lower bound concerns these fixed trials. It leaves open what different launch fields or time choices can do.

**Most promising next question.** Can a single preparation without resets expose the whole quotient for arbitrary lifts in bounded time? The single-port result below concerns a particular reference history. The three controlled snapshots work for every lift. To connect them I recommend adding a public exact directed-wave trace with explicit register initialization and schedule phase, together with a phase-table inverse to samcalc 3.0. The trace and short-time inverse are tested here as experimental code. A general compiler for optimized reset-free probes remains a design idea. It would allow direct testing of how much information survives later overwrites. Exact zeros must remain distinguishable from small nonzero signals, as O19 demonstrates.

## Three directional snapshots with a faulty channel at every detector (O17)

**On an even R×C torus (R,C≥4), three fixed preparations recover 2RC−1 hidden trits, all that the model permits.** Each detector reads its three outgoing powers once per relevant trial. Any one of those three readings may be wrong by an arbitrary amount, independently at every detector in every trial. Even with ±0.009 additive error on both others, four fractional bits suffice at the specified launch scale. On 20×48 a replay recovered the state with 1,928 arbitrary channel replacements and 3,856 additional bounded errors.

The hidden variables are the Gear 5 lifts B=b+108x modulo 972 of the published checkerboard b, one x modulo nine per site. All trials start from the same unknown x. They use the supplied FULL4 rule with active_j=False, no feedback, and empty inventory. Only launch coefficients and initial tile orientations change. The observation times are after 2, 3 and 4 steps respectively. Every lift in the indistinguishable class x+3hε, h=0,1,2, produces the same record, where ε alternates ±1 by checkerboard parity. In fact these three cannot be separated even with all complex waves for unlimited time under the same register rule.

**Runnable starting point.** In ONE run python3 samcalc_tomography.py and python3 noise.py. They require only experiment.py, the supplied 05 and 06 and standard Python. Outputs four_bits.txt and noise.txt start with the actual paths and SHA256 hashes. Tomography(R,C).probes provides the fixed preparations. measure(x) simulates the three observations. A fresh Tomography instance decodes only the integer observations, with an optional noise radius. The patch in experiment.py exposes the initial registers and directed wave arrays in memory. It changes no evolution rule. The checked inputs use random.Random(103), exact Gaussian rationals and integer comparisons. The calculator's preserved norm checks run inside each experiment.

### Why three times suffice

A pair is eligible to read the register sum only when the two local opening counts have the same parity. On identical preceding closures a lift difference changes by multiplication by 1/5 at each opening. Thus shifts +324 and −324 on opposite colors cancel on every eligible edge. At an ordinary first opening, two suitably prepared neutral tiles convert all nine possible hidden pair sums to nine different pairs of phase factors. The first two trials read sums on the M0 and M1 matchings. Together they form one cycle per column pair. A line of M2 probes in the third trial joins these cycles. One additional contact, with counts (2,0), distinguishes the remaining checkerboard offset modulo three. Detailed formulas appear under the complex-field derivation below.

The crucial extra step changes a phase measurement into an intensity measurement. At vertex i, incoming amplitudes z are scattered to 2Σz/3−z_k before a possible unit-modulus factor. Thus a power observation ignores the next tile change. At most two incoming amplitudes contain unknown first-port phases. Each has only six possible factors. Enumerate at most 36 rows and retain the requested phase labels. Once a trial's labels are known, its pair sums are exact. Prior sums predict the inputs to the next trial. This avoids searching 9^(RC) initializations.

### Fault-correcting launches

Use the neutral tile lookup and seam layout in the complex-field construction, with connecting row R−2. Pairs carry symmetric Gaussian amplitudes, realized as real and imaginary integer launches. Number rows and columns from zero.

* On M0 index the list (3+11i, 11+11i, 13+14i, 1+14i) by 2·(floor(c/2) mod 2)+(r mod 2) at the starting column c.
* On M1 index (12+14i, 2+11i, 2+11i, 13+2i) by column modulo four.
* On nonwrapping M2 links of row R−2 use 8(100+di) with d cycling through 3,−5,9. Place 400+28i on (p,u) and 100+11i on (r,w) as defined in the seam derivation. Add a weak 1+2i pilot on the vertical edge from p to the row below it. For width four add 3i from (R−3,1) to (R−2,1).

In the earlier launch family two incoming references at p sometimes canceled exactly, making one channel insensitive. The pilot breaks that cancellation without changing the target opening schedule. The width-four pilot handles a second cancellation. fault.py, fault.txt, thirdgap.py, thirdgap.txt, pilot.txt and pilot2.txt retain the search and diagnostic results.

### How much error is correctable?

The codeword of one phase assignment is its power triple. Different requested labels differ in **every coordinate**. The three individual coordinates each determine the requested label. This is why a single arbitrary replacement can be repaired locally. The placement of the bad channel need not be known. It can change between observations.

Run python3 certify_tomography.py 4 6 and python3 certify_tomography.py 8 10. certificate46.txt and certificate810.txt cover the 84 local shape representatives explained below. They check the required gate events, the nine possible preceding seam sums, nonzero seam outputs and all local phase assignments. Minimum coordinate differences by trial are 64/405, 224/3645 and 2944/54675. The last minimum occurs on 4×4. Outside that shape the third gap is at least 260096/164025. The first two launch patterns repeat after four columns, the third after six in the interior. The same twelve-column reduction used below applies. The vertical pilots are local to the seam and the width-four exception. All pilot gate inputs and first two seam updates are included in the checks.

For a nominal power a, bounded error δ before quantization gives possible integer readings floor(16(a+e)), |e|≤δ. For a<b the first possible shared bin has boundary radius

    max(0, n/16−a, b−(n+1)/16),    n=floor(8(a+b)).

This infimum follows by centering the bin closest to the midpoint. At equality the half-open upper edge matters. Testing adjacent differently labeled entries in sorted order suffices. python3 tolerance.py (tolerance.txt) checks trials one and two across their repeating column types and checks the small third-trial exception. At four fractional bits the local ambiguity radii are 7/144, 173/7290 and 25537/2624400. All other third-trial gaps give much larger bounds directly. The decoder accepts any radius strictly below the smallest of these, about 0.00973. At three fractional bits one local pair already shares a bin without noise. The local alphabet includes nuisance assignments. Its first collision need not be the first collision of entire realizable experiments.

The initial five-bit replay is preserved as five_bits.py and tomography.txt. A first noise harness called a helper from a different prototype during validation (noise_first.py). noise.py uses the explicit checkerboard test and reruns the full experiment. These tolerances cover output error at exact preparation, with no clipping. Preparation errors are treated next.

### Preparation tolerance and an optional W9 threshold (O20)

The original three-snapshot construction also tolerates arbitrary complex launch deviations ≤10^−8 on the driven links, with the other links exactly silent, one bad channel per site and ±0.008 pre-quantization error on the other two. To allow the same launch error on **every** link including dormant ones, a tested rule variant opens when

    |L+R|² − 2|L−R|² > τ,      10^−12 ≤ τ ≤ 55.

These are absolute powers in the stated launch units. Scaling all inputs by D requires scaling τ by D². The decoder is unchanged, using the original ideal templates and radius 0.009.

At tick zero intended openings have gap >55 and absent links have zero. python3 gate_margin.py 4 6 8 10 (gate_margin.txt) checks all subsequent relevant gates using the same local shape reduction. The M1 trial minimum at tick 1 is 500/9. In the third trial at tick 1 and at the target edges of tick 2, positive gaps are at least 122464/9, negative gaps have magnitude at least 40484/9. Remaining zeros at tick 1 come from vertices with no incident launch. These stay zero under supported errors. Other tick-2 gates can choose any nuisance phases allowed by the tables. The final gate cannot affect measured powers.

The initial sup norm is below 810. Each scatter multiplies both this bound and the perturbation bound by at most 5/3 provided the phase decisions agree. At tick 2 the respective bounds are 2250 and E=(25/9)10^−8. The W9 gap changes by ≤24·2250 E+12E² < 0.002. At a nominal double zero it is at most 4E² < 10^−12. This proves the needed gate decisions inductively. For nuisance phases choose the actual factors in the ideal table. At output the nominal bound is 6250, the error ≤(625/81)10^−8 and hence the power error <0.001. This fits the detector budget. Run python3 gate_floor.py (gate_floor.txt), with seed 103, exact integer scaling, simultaneous launch and readout faults and six shapes to 20×48. The three threshold choices 10^−12, 1, 55 and the supported-error original all recovered the state. The threshold changes the switch experiment too. A symmetric pulse now needs |e|>√τ/2. This gives a direct means of telling the two rules apart.

## One snapshot without directional resolution (O21)

**How many sites must be observed to read a message triggered by arbitrarily weak pulses?** In the same model, for a different carrier, measure only total wave power at a site after three steps. Every even rectangle has a sharp minimum of

    R ceil((C−1)/3) fixed detectors.

Each detector returns one number with three fractional bits. On 20×48, 320 such readings identify 480 simultaneous symbols, each either OFF or one of nine hidden sums. With detectors instead at every site the same experiment recovered all symbols with **320 wrong readings** in a spatially separated pattern. Both results include ±0.09 additional error on clean readings. The mechanism connects the calculator's choice of phase port, conservation of norm, and a covering problem on the brick wall.

Run **python3 total_code.py** in ONE. total_code.txt gives the exact local gaps and replays on nine shapes with seed 103. total_random.py and total_random.txt give additional irregular fault patterns. Dependencies are total_sparse.py, total_switch.py, switch.py, samcalc_tomography.py, experiment.py, 05 and 06. The code uses a fresh process so changing the carrier in switch.py's module and clearing the local cache does not affect other experiments.

### The measurement

Use the ten-symbol tile preparation derived in O19 below. On vertical links repeat carrier amplitudes −180−20i, 169−77i, −112−199i, −196+138i by column. Even-start horizontal pulses have arbitrary complex amplitudes of magnitude at most 10^−6, including exact zero. Read floor(8(P+e)) where P sums all three outgoing powers and |e|≤0.09. There is no clipping. Three steps are necessary for site totals to reveal any hidden sum at fixed pulses. Step one changes only the first-port phase of the outgoing wave. At step two, the local total is the sum of the incoming powers, so still independent of that phase. At step three this same identity exposes powers that have individually changed by interference.

Call the site receiving a first-port wave after one scatter a receiver. Every site except the last column is a receiver. Column 1 receives two such waves. Each receiver j has a phase label of one or two factors, which determines its three second-step outgoing powers in the vanishing-pulse limit at fixed decisions. The last column has known powers. A detector at i sums one power from each of its three neighbors j. **This single scalar identifies all three neighbors' labels**. Here is a finite certificate.

* Use the three-input formula in O19 to tabulate each neighbor's triples, taking the plain factor 1 on both horizontal inputs at the last column. Select the arc going to i in each triple. Enumerate their sums independently, at most 6^4=1,296 per site. For C=4,6,8,10,12,14 every list has distinct entries with minimum separation at least 32/81. This covers the family. Only columns within two of the detector enter, with the extra first-port input at column 1 and plain inputs at the last. The two ends repeat with C modulo four and all interior residues occur by 14. Vertical neighbors have the same carrier as their column. total_design.py and total_design.txt retain the search. total_code.py verifies the result using exact arithmetic.
* Carrier magnitudes are below 240. The limiting second-step amplitude is bounded by 240·(2/3)·(5/3)<267. The pulse perturbs it by ≤(10/9)10^−6 as below. Each three-power sum changes by less than 0.002. Even a total uncertainty of 0.1 on either side leaves more than one 1/8-wide bin between centers after subtracting the two uncertainties. Inverting the integer lookup recovers the labels, and then the ten-symbol alphabet on each pair.

### Sharp placement and the effect of a fault

It is necessary and sufficient to have at least one adjacent detector per receiver. Sufficiency follows from the local inverse. For necessity choose fixed nonzero pulses. For any missing receiver choose a source whose first port reaches it. On that source's pair, nine possible sums give at most six factors at the other endpoint. Two sums therefore agree at the other endpoint and differ only at this source. Change just this pair's lift to realize them. No other second-step power can change outside that receiver, and later phases cancel in the totals. Thus even exact readings elsewhere cannot separate the two. This argument also proves that with all detectors the minimum number of differing site symbols between different messages is exactly three. To correct an arbitrary single fault anywhere, every receiver needs all three neighbors measured. Every site neighbors at least one receiver, so this requires the entire grid.

Write C=3k+l with l=0,1,2. Select columns 1,4,…,3k−2, adding the last column if l=2. This covers the required sites. For l=1 each detector covers at most three receivers, giving the matching lower bound. For l=0 count just receivers in columns 1,4,…,3k−2. Their detector neighborhoods are disjoint, requiring kR sites.

For l=2 the even width is 6m+2. Split receivers by checkerboard color. Each color can be covered only by detectors of the opposite color. For one color traverse rows in the direction of its vertical links, starting where that color occupies the even columns. Alternate rows have 3m+1 and 3m required receivers since the last column is omitted. Let detector counts on two consecutive rows be m+u and m+v for the opposite color. Each covers two horizontally and one in the preceding row. Thus

    2u+v ≥ 1,     2v+u_next ≥ 0.
    u+v ≥ 1 + max(u−1,0) − max(u_next−1,0).

For v≥0 the second line follows by integrality and the first inequality. For v<0 use u≥1 and u_next≥−2v. Sum cyclically to get mR+R/2 per color. This proves the claimed minimum. An earlier layout based only on column counts failed the adjacency check at 6×8 (total_code_first.py and total_code_first.txt). The missing ingredient was row integrality.

With all detectors, vote separately for each receiver label. Any fault pattern with disjoint open neighborhoods is corrected, even when each bad reading names a different valid label. **The largest such pattern has R floor(C/3) faults.** Columns 1,4,…,3k−2 attain it. To see optimality, split faults by color and take rows in the direction such that the next row's faults reach the current row. Counts s satisfy 2s+s_next≤C/2. For C=6m sum directly. For C=6m+2 or 6m+4 put t=s−m. A positive t requires the next value to be nonpositive, so pair these disjointly. Each pair sums to at most 0 or 1 respectively since 2t+t_next≤1 or 2. Summing both colors gives the bound. This is a maximum for the stated separation condition, not a guarantee for that many faults at arbitrary locations.

## A vanishing trigger reads a finite message (O19)

**Changing the launch on every even horizontal pair from zero to an arbitrarily small symmetric pulse changes the information available in two steps from zero to RC hidden trits.** This works on every even rectangle above, with a finite vertical carrier. Each pair independently reports OFF or one of nine hidden sums. Even the integer parts of the three powers at each receiving site suffice with one arbitrary channel failure per site and ±1/64 additional power error on the others. This is an exact discontinuity of the model. Its source is the W9 test before scattering in 06 lines 247–250. For equal incident amplitudes e, the test reduces to 4|e|²>0. Its decision changes a phase on the outgoing carrier, even when the pulse energy tends to zero. Norm remains conserved. In an implementation, sweeping a weak pulse down to the noise floor while monitoring the carrier would distinguish this law from an absolute trigger threshold. An uncontrolled pulse on a silent link can change its symbol.

**Reproduce** with python3 switch.py (switch.txt, seed 103). Use M1 symmetric carrier amplitudes −18−20i, 6−15i, 14−19i, −8+11i repeated by column. Set each M0 pulse independently to any complex e with |e|≤1/4096 and leave M2 empty. For exact rational launches clear denominators by D, then divide the measured powers by D². On 20×48 at D=10^60, 480 symbols including 77 OFF were recovered with 940 corrupted channels. The tests include pulses of magnitude 10^−60. switchsearch.py suggested carrier choices. The exact certificate below uses samcalc Gaussian rationals. switch_first.py preserves a failed replay from assuming left precedes right at column zero. The corrected decoder swaps the order there.

1. On each M0 edge with public endpoint values a,b, search the 24-element tile orbit squared. Tabulate the ordered pair of effective first-port factors before opening and for each of the nine trit words decoded from (a+b+108z) mod 243, z=0,…,8. Use the FULL4 phase formula below, treating byte 67 as a bypass. Take the first tile pair with ten distinct entries. This succeeds for all 1,296 ordered low pairs of opposite parity and opposite nonzero residues mod three. The observed z is (x_u+x_v) mod 9.
2. Write A_c for the carrier. In the zero-amplitude limit **holding the gate decisions fixed**, a site in column c receives (2f A_left/3, 2g A_right/3, −A_c/3) at the next scatter, in geometric order. Only first ports carry unknown factors. All columns except the last receive one such port from the right, and column 1 also receives one from the left. These account for every first port once. Enumerate the six factors ±1 and (±3±4i)/5 for each unknown, taking f=1 for a plain port. For each of the three Grover output powers the minimum separation between assignments is at least 16/15. switch.txt lists the six local cases including both possible left neighbors of column zero. The second tile action has unit modulus and cannot affect these powers.
3. At finite pulse bound ε, each first outgoing amplitude deviates by at most 2ε/3 and each second by at most 10ε/9 by the Grover row sum. The limiting second magnitude is below 30 since |A_c|<27. Each power changes by at most (60+10ε/9)10ε/9. Adding 1/64 gives less than 1/30. Distinct labels cannot share a unit floor bin because 16/15−2/30=1. Two votes identify the correct assignment. Inverting the paired factors gives the symbols.

Over varying masks and lifts all 10^(RC/2) symbol strings occur since M0 is a matching. At fixed mask and fixed pulse values no more lift information is available from powers at these times. The first scatter can depend on lifts only through the opened sums and the last phase drops out. With every pulse present this realizes 9^(RC/2) distinguishable classes. The trigger selects whether to read a stored symbol. It need not encode that symbol itself.

### How a failed preparation exposed the switch (O18)

In the M1 trial of the three-snapshot code below, add a small positive pulse on dormant (0,1). For zero lift on 4×4 and 6×10, directed power 8 (site 2 vertical) after three steps jumps from 125/9 at zero to a right limit of 543937/3645. Even 10^−60 caused the nominal decoder to flag ambiguity at site zero. Run python3 leakage.py and python3 jump.py (leakage.txt, jump.txt). leakage_first.py retains the unsuccessful attempt to use an unscaled fractional launch.

For M1 carriers A,B,C,D in columns 0 through 3, put g equal to site 0's effective factor after the extra opening (1 without it) and f equal to site 3's factor after the vertical opening. Applying the Grover rule three times gives limiting port amplitude up to phase

    [8gA + 2f(4A−2C−2D) − 8B − 5C − 4D]/27.

The vertical gates stay open near zero since their unperturbed inputs are equal and nonzero. The two factors depend on disjoint sums on (0,1) and the vertical wrap at column 3. For each even height modulo 36 (the public checkerboard repeats every 36 rows), **45 of 81 sum pairs increase the power and 36 leave it unchanged**. This gives probability 5/9 of a positive jump for uniform independent lifts, independent of width. The jump size depends on height and state. jump.py also checks all 81 cases at each of three heights against direct three-point quadratic extrapolation. The ten-symbol preparation above was designed to resolve even the silent cases by using both ends of the edge.

## One directed intensity per site (O14)

**The entire unknown register layer can be read up to its exact symmetry with three fixed wave preparations.** On an even R×C torus (both dimensions ≥4), fix the published low checkerboard b and let B=b+108x modulo 972. There are 9^(RC) possible lifts. The observations distinguish every pair except the three-element classes x+3hε, where ε alternates sign by site and h=0,1,2. The decoder takes one directed intensity per site after 2, 3 and 4 steps respectively, rounded down to six fractional bits without clipping. Each run starts from the same unknown B. There is no additive register bias or hidden state measurement. Area determines the number of detectors and the preparation work. The temporal depth is constant.

The model here is 06 FULL4, active_j=False, feedback_mode='none'. The calculation uses the exact Gaussian amplitudes and ternary register tower of 05. The symmetry derivation, underlying complex-field decoder and reference-only CHIRAL5 experiments are detailed below. A practical starting command in ONE is **python3 finalpower.py**. finalpower.txt gives ten seeded replays including 24×48 and 16×52. Source paths and hashes are printed at startup. The decoder receives three lists of integers. Its additional forward evaluations generate templates using only previously inferred information. The measurements are deterministic model intensities, not single detection events.

### From complex amplitudes to one intensity per site

Use the three-trial tile layout in the following sections with width C in place of L and the horizontal connecting row at R−2. Choose complex symmetric launches, using two allowed integer launches in quadrature for each amplitude.

* M0 trial. Every even-start horizontal link receives 1 on even rows or 4+i on odd rows. Multiply the link starting at column 2 in each row by 3+5i.
* M1 trial. Each vertical link receives 1 on even columns or 2+i on odd columns. Replace the value on column 2 by 3+4i.
* M2 trial. In row R−2 the nonwrapping odd-start links receive 8(100+di) with d repeating 1,2,4 from left to right. The seam-driving pulses on (p,u) and (r,w) are 4(100+7i) and 100+11i respectively.

Measure the intensity on the first outgoing port of every site after one extra step beyond the targeted opening. In width four with more than four rows, use the second port at site 2 in all three snapshots. No other sensor changes. The extra step converts phase to observable power by interference.

For any target opening the first-port amplitudes equal known Grover outputs times one of six phases. The other ports are unaffected by the tile. At the next scattering, at most two incoming arcs at a site are first ports. Enumerate at most 36 assignments and tabulate the selected outgoing power |2Σz/3−z_k|². Any new tile factor drops out. The chosen launch phases separate the requested labels, including at column 1 which receives two first ports. In trial three condition on the already decoded M0 and M1 sums, which fix the first two updates around the seam. All three final output lists can be recorded before decoding. The last seam trit is found by matching the three remaining predicted intensity fingerprints.

### Exact local certificate

Run python3 finalpower.py 4 6 and python3 finalpower.py 8 10 (final46.txt, final810.txt). On all 84 shapes with these row counts and even widths 4–44 the certificate enumerates the possible first-port phases, including nuisance phases, and all nine possible first seam-pair sums in trial three. It checks the opening schedule needed for the readout, untouched endpoint counts on measured pairs, and counts (2,0) at the seam. Minimum absolute gaps between required output labels by trial are 64/2025, 64/3645 and 41984/32805. All exceed 1/64, so equal quantized measurements cannot hide a required distinction. This addresses output quantization with exact inputs.

Why finite enumeration covers the family. The only pre-read openings in trial three are (p,u) at tick 0 and (r,u) at tick 1. Their low scan and phase dependencies are periodic in width modulo 12 (register reads modulo 4 and first sum modulo 27, with 9 per column in b) and height modulo 4 (r scan). The third-trial connecting launches repeat every six columns. All other prepared neutral pairs contribute phase 1 until the targeted rotation, whose phases the certificate ranges over independently. Through a four-step trial an output depends only on inputs and earlier changes within four edges. For heights ≥10, rows supporting the seam and the connecting launches have identical local neighborhoods under extension by four away from the driven rows. For widths >44 remove a multiple of 12 to reach 34–44. The end neighborhoods retain their relative launch pattern, port order and seam data. Farther than four edges from either end, only a repeating interior neighborhood matters and each residue class is present. Smaller sizes are included directly. No delayed global coupling enters this certificate.

### What the controls revealed

The initial complex prediction used row 2 on local-feedback rectangles 6×10 and 12×18. Both passed. On 8×4, inputs (−16,8,−16)/9 canceled exactly on the first port (rectangle_first.py and rectangle_first.txt). The coefficient C in the row calculation below was present only when the auxiliary pulse was adjacent to that row. Moving to row R−2 supplies it for every height. python3 rectangle.py (rectangle.txt) retests local feedback. The first delayed lift occurs at tick 2, identical on the two directions, and none of the row R−2 measurement links meets the tick-0 active pair. Seam comparisons include the lift in the templates.

For powers, 3+i on odd M0 rows left two-phase collisions (power.py, power.txt and intensitybook.py). Changing to 4+i and staggering phase by link gave a three-port solution (phaseless.py, phaseless.txt, certify_power.py, power_cert.txt). Searching two additional column-2 launch weights reduced this to one port (optimize_zero.py, optimize_port.py, zero.txt, port.txt). Uniformly reading port zero still aliased cases 6 and 8 on the width-four seam (singleport.py, singleport.txt). Switching site 2 as specified resolved those cases. signature.py and finalpower.py contain the exact local enumeration. A useful samcalc upgrade would expose this inverse operation and the currently internal directed arrays. The next practical question is how much preparation uncertainty those phase gaps tolerate.

For related work, [inverse scattering for nonlinear quantum walks](https://arxiv.org/abs/1801.03214) treats recovery from weakly nonlinear scattering. The specific construction here uses short reset experiments, a finite writable register, asynchronously advancing clocks, and a discrete phase alphabet. No broad priority claim is made.

## Minimum sites for the preceding directional preparations (O16)

For even R≥6 and even C≥8 the three fixed intensity preparations above have a sharp minimum of **R(C−1)−1 fixed sites**. One six-fractional-bit directed power per retained site per snapshot suffices. Even all three exact outgoing powers at each remaining site cannot compensate for any further site deletion. The result is specific to these launch fields, initial tile settings and snapshot times. For 4×4 the minimum is 12.

**Sufficiency.** Port zero points right at column 0 and left elsewhere. Thus the last column never receives a first-port wave. Leave out that entire column and site (0,C−3). The latter site would have measured the phase sent by p=C−2. Decode the other endpoint u=C−1's M0 phase normally. In the third snapshot, the row-zero outputs near the seam depend on the hidden registers only through s=x_p+x_u and q=4x_u+x_v modulo 9. Indeed the first opening sees s, the second is ineligible, and the seam opening sees q because 5^(−2)=4 modulo nine. Other first-port factors on this stretch have no eligible contact. Incoming vertical ports bypass the tile factor. The earlier seam updates and all low trajectory data are fixed given s. Enumerating the 81 (s,q) templates shows that the u phase together with third-snapshot powers at row-zero columns 0,1,2,C−5,C−4,C−2 determines s. This recovers the missing M0 pair. The missing M1 pair can be dropped since the remaining links span its two-column cycle. All row R−2 connecting pairs and both seam readouts remain available.

Run python3 reduced.py 6 10 and python3 reduced.py 8 (reduced610.txt and reduced8.txt). The template assertion checks all 81 cases on each of 18 representative shapes. The relevant seam data repeat in width modulo 12 and height modulo 4 for R≥6,C≥8. The sensing stencil includes only row-zero horizontal inputs and vertical references. At tick 2 those references come from row 1 or R−1, with the latter sampling row R−2. The launch and port patterns at each end recur after adding 12 columns. The interior is undriven on row zero. The two ends already separate at C=8. The input to a vertical reference cannot depend on a horizontal pulse more than two columns away. The decoder replay also checks overall reconstruction with the omitted values absent.

**Necessity.** Each retained site j other than row-zero column C−2 has a source i immediately to its right. Change only x_i by d∈{1,2,3,4}. For each M0 and M1 pair incident on i require the *other endpoint* phase to be unchanged between sum z and z+d. Impose the same requirement for the row R−2 M2 pair when relevant, including the extra unprepared wrap edge. The allowed d sets have a common element. Each neighbor is distinct, so its initial x can set the required z independently. The only changed first-port field then enters j. Any later tile change in the final scattering cannot alter its own output powers. This construction excludes the seam sites p and u, which participate earlier. The first is already omitted. To require the detector of u, take all lifts zero except (x_p,x_v) and compare with the same vector plus ε. For C=8,10,12,14,16,18 respectively use (0,7),(1,7),(0,4),(0,3),(0,1),(0,4). The seam turn isolates the change at row-zero column C−2.

python3 lowercheck.py (lower.py, lowercheck.txt) enumerates the local marginal collisions. Low residues repeat after 36 rows and 12 columns. The check includes interior and wrapping positions separately, and all pre-seam values that can affect which additional pairs open. python3 gauge.py (gauge.txt) checks the seam-only power change. python3 erase.py R C gives direct examples (erase4.txt, erase6.txt, erase8.txt, erase12.txt). The first search printed None for the redundant site, and also for site 6 on 8×8 where the separate checkerboard witness succeeds. The 12 individual 4×4 witnesses and the full readout above settle that smaller layout.

## What changes with active-axis fallback? (O15)

With active_j=True the phase alphabet has a hidden distinction. Bytes 44 and 131 have the same effective factor −(3+4i)/5 and opposite scans −1+2i and 1−2i. Preparing both endpoints identically, once with each byte, gives identical incident waves and together resolves all nine possible first-contact sums. Among 276 unordered byte pairs, ten work universally this way with fallback enabled. **Only 44 and 131 also have equal effective initial phases.** The pair 28,67 has equal tabulated factors, but the engine bypasses 67. python3 taxonomy.py (taxonomy.txt) checks all 48 low types (one residue modulo 12, the other modulo 36, covering the scan, lower digits and relabelings of the nine sums). python3 single_table.py (single_table.txt) tests every ordered initial byte pair. Forty types have maximum eight observable labels in one opening, eight attain nine. Without fallback all attain nine. The equal-phase pair also works without fallback when the decoder knows which rule is used.

A second decoder implements this result. Run python3 active.py (active.txt) for complex waves on 44 rectangles. For M0 and M1 use unit and alternating column amplitudes respectively. For M2 stagger the connecting edges between rows R−2 and R−3 to avoid adjacent launch contamination. Drive the seam as in the previous construction using tiles 21,21,21,21 when C is divisible by four and 21,21,21,42 otherwise (activejoint.py and activejoint.txt). Repeat each preparation with target bytes 44 and 131. In active_first.py equal M1 amplitudes yielded a zero first-port output. Alternation fixes that.

For powers, python3 active_reader.py (active_reader.txt) recovers the state on nine tested shapes using six final snapshots and one directed port per retained site with seven fractional bits. It chooses ports from the known design before measurement. activepower.py constructs the paired complex launches and tests possible incoming phase assignments. The local separation checks on the same 84 representative shapes give minimum best fixed-port gap 16/1215 (activepower.txt, active46.txt, active810.txt). duplicate_first.py erroneously transformed the shared pulse list twice. Its collisions are retained in duplicate_first.txt. The corrected code transforms each shared list once.

## Complex-field derivation

**Three fixed FULL4 trials recover every hidden lift up to the one universally invisible trit on any even square torus of side L≥4.** This takes six forward steps in total (1+2+3). The derivation starts with a four-trial construction and then merges two probes. It uses no register offsets. A second, CHIRAL5 construction below reaches the same bound on distinguishability by a different mechanism. A separate passive result uses just one directed intensity detector on a 4×4 reference preparation.

In all cases B=b+108x modulo 972, b the known low checkerboard from 06, x an arbitrary vector modulo nine. The universal ambiguity is x→x+3ε, where ε alternates signs across the checkerboard. The opening-count argument below shows that these three states always agree on the wave. The constructions show the converse under the specified measurement controls. They resolve 2L²−1 of 2L² initially hidden trits.

## FULL4 with neutral initial tiles

Use reading/06 BrickWall2DTorus, Gear 5, FULL4, active_j=False, feedback_mode='none', empty inventory, reset to the same B, and control initial tiles through the existing defect_tiles input. The experiment reads complex amplitudes. The added hook exposes this readout and sets the unknown test state. All probes use the original three matching phases M0 (even horizontal), M1 (vertical), M2 (odd horizontal) starting at M0.

### Three parallel edge measurements

For each matching run until its first scheduled tick. Every site belongs to one target pair. Prepare the two endpoint bytes independently from {21,67,69,81,84}. Each has effective initial phase 1, including the special 67 bypass. Enumerate the following nine possible responses for a pair (u,v), given the low residues.

1. Decode ca=(b_u+b_v+108z) mod 243 for z=0,…,8. Compute raw commands and axes by 06 L279–283. B' mod 4 equals b plus the scanned trit at a first opening.
2. Apply the actual rotations. Record the ordered pair of outgoing port-zero phase factors, including the 67 bypass.
3. Choose the first neutral byte pair for which the nine responses differ. This always exists. Neighbor residues have opposite parity by the checkerboard formula and opposite nonzero lanes modulo three. python3 phasebook.py exhausts all 1,296 ordered low pairs under those conditions. With active_j=True no single neutral pair gives nine responses in this census. With it disabled all 1,296 admit one. The active-axis fallback materially changes what this measurement can distinguish.

Launch symmetric unit fields on M0 in trial one. In trial two launch on M1 with amplitude 1 at even columns and 2 at odd columns. In trial three launch on M2 with amplitude (−1)^row. As derived below, nothing opens before the target matching. At M0 port zero receives −1/3 or 2/3 before tile multiplication. At M1 the horizontal output is 2(B−A)/9 for own and neighboring strengths A,B, nonzero by alternation. At M2 the three pre-tile outputs are proportional to −25,2,−10. Thus the updated phase is recovered by dividing each port-zero amplitude by its known nonzero Grover output. Lookup recovers every x_u+x_v mod 9. Tree propagation with y_0=0 gives x=y+hε for a single unknown h mod 9.

### The clock difference that makes the last observable trit visible

Set p=L−2, u=L−1, v=0, r=L²−1, w=L²−L. Launch 4 on (p,u) and 1 on (r,w). All tiles start at 67 except v, set to 69 or 22. At tick 0 only (p,u) opens. At tick 1 (r,u) faces 2/3 and 8/3, an open ratio of four. At tick 2 (u,v) faces −4/9 and −8/9 and opens with pre-counts (2,0). These amplitudes avoid the writable first ports. In particular v sends to u on its second horizontal port. The first output from v at tick 2 has nonzero pre-tile value. Its input from u is −4/9, from below zero, and from column 1 zero except at L=4 where its magnitude is 16/9. Neither case cancels in the Grover output.

Changing h by one shifts the incident register sum by 108(1−5^(−2)) modulo 243 since ε_v=+1. This has exact 3-adic valuation four. Earlier closure words agree across h (the second contact has mismatched opening parity), so only the top digit t3 changes on this contact. Site v has b mod 4 = 1. For k=(t1+t2) mod 3, tile 69 gives three distinct phases across t3 if k=0 or 1, and tile 22 does so for k=2, for every t0 (phasebook.txt). The chosen site has had no previous contact and its preparation leaves the indicated gate inputs unchanged. Use y to simulate three templates for each tile until one has three distinct port-zero values. Compare the observed value to select h mod 3.

Reproduction. python3 full.py runs the decoder on seeded lifts at all even sides 4–24, with exact powers and phases, and checks the reconstructed class against the input (full.txt). python3 phasebook.py generates phasebook.txt. Source helpers are fullmap.py, tilecode.py, parallel.py, blind.py, universal.py and experiment.py. The mathematical extension to all even L uses the local formulas and the exhaustive low-pair table. The size sweep is a separate implementation test. This is a model observability result. Physical preparation and readout costs are not assigned by the simulator.

## Three fixed trials suffice

The following upgrade merges the last two probes and removes adaptation. Use the same first two trials as above. They give x_u+x_v on M0 and M1. Each pair of columns (2j,2j+1) forms one alternating cycle. Solve the sums on each cycle with the top even-column offset set to zero. This determines x up to one checkerboard multiple per column pair.

For trial three excite all the nonwrapping M2 links of row 2 with amplitude 8 and the asymmetric pair (p,u),(r,w) above with strengths 4 and 1. Use the neutral phase lookup tiles on those M2 links. Set (p,u,r,v) to (21,21,21,21) if L is divisible by four and (21,21,138,67) otherwise. All other bytes are 67. These choices are fixed before observing any wave.

**Row readout.** No row-2 site opens before tick 2. At tick 0 only (p,u) opens. At tick 1 only (r,u) opens because the driven M2 links share no vertical pair with another excitation. On a row-2 target denote adjacent launch strengths to its left and right by B,D (0 or 8), own amplitude A=8. Facing inputs at tick 2 are (A+4B)/9 and (A+4D)/9. The larger-to-smaller ratio is at most five, inside the octave gate. Applying the Grover formula twice more gives pre-tile first-port numerators over 27

    odd column    8D + 2B − 4C
    even column   −9A − 4B − 4D + 8E

For row R−2, C=1 at the left end from the w excitation, zero elsewhere. E at the right end is the unit phase at r, zero elsewhere. For the earlier row-2 square implementation with L>4, C and E are zero and at least one of B,D is nonzero. Thus neither numerator vanishes, including L=4 when B=D=0 and C=1. Decode the M2 sums exactly as before. They join successive column cycles into a connected graph, leaving one checkerboard multiple globally.

**Seam readout.** The earlier seam openings and their pre-counts persist. The two outgoing first-port factors at u and v after tick 2 now jointly distinguish the remaining trit. Both pre-tile outputs are nonzero. At u the three incoming magnitudes are 8/9 from p, 8/9 from v and 10/9 from r. The last two amplitudes have the same sign. At v the nonzero argument for the separate fourth trial still applies. The row-2 field does not enter these incoming arcs by tick 2. A feedback phase on a different edge cannot intervene as feedback is off.

python3 joint.py (joint.txt) verifies the seam table for one full period L=4,6,…,74. The low bytes repeat upon adding 72 to L by the checkerboard formula. It loops over all nine first sums at (p,u), computes the second u rotation with zero closure at (r,u), and checks three distinct pairs of phases across t3 for every k=(t1+t2) mod 3. The u register's low digit for the final sum is computed modulo 9 and therefore independent of its unknown initial lift. The two pre-counts (2,0) turn the remaining global shift into a permutation of t3. The first test of steering the v phase alone by a fixed choice of partner scan failed (seamcode.py, seamcode.txt). Reading the pair resolves this issue.

Run python3 fixed.py (fixed.txt). It tests all even sizes 4–24 with seed 103, verifies the scheduled openings and pre-counts and uses just the two first-port seam outputs to choose among the final templates. Earlier three.py used two separated root probes for L≥8, threeall.py adapted the scan on r after the cycle readout. fixed.py supersedes those variants. The controller can submit the three preparations simultaneously to independent copies of the same unknown state. Each step and each preparation retain area-dependent work.

## Seven wave experiments recover every hidden register up to one trit

An even L×L Gear 5 torus, L≥4, hides 2L² ternary digits when only B modulo 108 is given. **Exactly one trit is universally invisible. All the others can be read with seven reset experiments, independent of side length.** The first six run for 2,2,3,3,4,4 steps. The last uses at most nine. This is an upper bound on trial count. The number of prepared and measured ports grows with area.

This active protocol uses the supplied 06 CHIRAL5 equations, uniform feedback, H initially 1 at site 0 and zero elsewhere, all tiles 67, standard low checkerboard, empty inventory, original schedule and full complex wave readout. It assumes resets to the same unknown B and known additive offsets in multiples of 108 modulo 972 before each trial. A hook in experiment.py supplies those offsets. The decoder gets no hidden values from its measurement routine. A separate passive experiment below uses local feedback and a single intensity detector.

### Why this information is maximal

Write B_i=b_i+108x_i with b the standard initialization, x_i modulo 9. Changing x by 3 times the checkerboard sign leaves every wave unchanged even after known offsets. The proof below uses each site's opening count. Only equal-parity counts can enter a closure sum, and the register multiplier modulo 3 changes sign at each opening. The two shifts therefore cancel at every eligible contact. Three states remain together even under adaptive known offsets.

### How to read a matched sum

Use one scheduled matching M_m, with m=0 for even-start horizontal, m=1 for vertical, m=2 for odd-start horizontal. Excite symmetric launch fields specified below. Their first openings occur at tick m. The gate reads each active pair's initial register sum. At tick m+1 every edge receives a lift since the seeded history stays positive and cumulative work is nonnegative (05 L1295–1316). A sign product of +1 selects U345, −1 its conjugate. These can be distinguished on any nonzero input.

Undo the tile factor on the first outgoing port, then apply the involutive Grover reflection. The tile is computable from the low trajectory alone through this tick. Earlier chirality was positive and the lift at this tick multiplies both directions equally, preserving the gate decision. Comparing the recovered input with the previous wave extracts the edge product. On a connected live graph an untouched positive site anchors every sign.

On each active (u,v) the signs reveal whether balanced digits t2,t3 were −1. Repeat with +108 at every first endpoint. In units of 27 the upper word increases by 4 modulo 9. Hence t2 advances by 1 and t3 by 1 or 2 depending on the carry. For either digit, testing equality to −1 before and after a known nonzero shift distinguishes all three possibilities. Decode t2 first to know the carry. Subtract the known low contribution. Multiplication by 4 is invertible modulo 9, yielding x_u+x_v. parallel.py and anchored.py implement this by a nine-entry lookup.

### Creating known signs without adding a new gate

All coordinates and ticks start at zero. Use the exact edge orientations and list order in 06 L100–135. Suppress common wave phases when computing openings.

* M0. Launch 1 on every M0 edge except (0,1). The omitted pair stays positive. Grover sends nonzero amplitude to every neighbor from every activated endpoint.
* M1. Launch 1 on even columns and 2 on odd columns except the last vertical edge in list order, which receives zero. At tick 0 the scheduled matching sees only zero. At tick 1 the launch pair faces equal −A/3 for launch value A. The reflected field on this pair after scattering has magnitude (A+4B+4C)/9, with B,C the horizontal neighbors' launch strengths. Toward B the coefficient is 2(2C−A−B)/9. Away from the omission B=C differs from A. Next to it the other horizontal edge stays live and the omitted endpoint itself sends nonzero field toward both neighbors. All rows are connected with vertical links.
* M2. Launch alternating row signs with magnitude 20, except the edge starting at site 1 has magnitude 27. M0 sees zero, then vertical inputs have opposite signs and cannot open. At tick 2 the incoming field from a launch endpoint along its M2 bond is (A+4B+4C)/9, using signed strengths at that endpoint, its M0 neighbor and its vertical neighbor. Without the increment it equals A/9. The increment reverses exactly the two vertical neighbors' signs relative to their respective mates. The affected pairs lie in rows 1 and L−1 at columns 1,2. All other matched inputs retain equal sign and have magnitude ratios at most 48/20, within the W9 opening interval. The two closed pairs supply positive anchors. Every output is live. For unperturbed rows of magnitude 20 the three outgoing coefficients before tile phases are proportional to (−25,2,−10) times signed strength over 27, in M2,M0,M1 order. Adding 7 changes integer numerators by multiples of 7. None can become zero.

Removing these four unmeasured pairs leaves a connected sum graph. Each row loses at most one horizontal link, and every neighboring row pair keeps at least one vertical link. Propagate y_v=(x_u+x_v)−y_u from y_0=0. Then x−y equals h times the checkerboard sign. The universally invisible shift leaves only h mod 3 to determine.

### The final adaptive pulse

Offset by −108y. Launch one vertical unit pulse from (0,0) when L=4,6,8 and from (7,7) otherwise. Compare with the three known templates h=0,1,2. python3 rootcheck.py records exact distinguishing amplitudes in rootcheck.txt. The latest pairwise distinction is tick 5,6,8 respectively on the three small sizes and tick 7 on L=10,12,14,16,18,20. For L≥18 the response through tick 7 is size independent. Its occupied endpoints are within seven edges of the two launch sites at scattering time. The local coordinates and neighbor ordering are unchanged, and uniform feedback is on regardless of distant history. The quoted distinctions occur at (7,6) on outgoing port 0 for the large sizes. This finite propagation argument covers every larger even side.

### Reproduction and alternatives

Run python3 anchored.py (anchored.txt) for the seven-trial decoder. It recovered a seeded random lift modulo the universal shift at every even size 4–24. python3 parallel.py (parallel.txt) is a thirteen-trial version with every edge of the matching driven, M0 and M1 unit strength and M2 alternating unit row signs. The matching itself stays live. Four offsets 0,108,216,324 encode each edge sum by the product of its two signs alone. Earlier python3 blind.py (blind.txt) used separated pulses. Its first version blind_first.py used an incorrect odd low-register offset and failed the residual template assertion. The corrected formula starts the odd residue list at 2 as in 06. rootprobe.py was an exploratory six-step search, superseded by rootcheck.py. The supplied samcalc exact Gaussian ring, balanced trit decoding, W9 test and unitary scattering make the phase comparisons and simultaneous probes exact.

## A single directed intensity reads 31 hidden trits

Launch one real unit symmetrically on edge (0,1) of the supplied 4×4 torus. Use Gear 5 CHIRAL5, local feedback, default tiles, standard checkerboard, empty inventory and the original schedule. **Observe only |amp(5→4)|² after scattering at every tick.** After exactly 43 ticks the standard initialization has only three indistinguishable lifts among 9^16 possibilities with the same low registers. This matches the finest possible resolution even with access to all complex waves for unlimited time. An alternating register shift survives forever. PROJ3 hides all 32 upper trits under the same experiment.

### Why one detector can work

Giving a local signal time to travel makes the difference. Eight fixed ports are required for immediate detection of every first deviation. One port catches every deviation within three ticks on this reference. The last surviving alternatives through tick 41 differ on that port immediately at tick 42. Ticks start at zero. This concerns discrimination from the reference, not mutual discrimination of every pair of possible states.

Run python3 delayed.py 15 for delay15.txt. The argument 15 is the zero-based directed port index 3×5+0 in adjacency order. The complete-prefix inverse below partitions the initial lifts by their entire complex wave prefixes. Keep one representative per prefix. Starting with the given launch, for each retained prefix:

1. Use its representative for the forward step. Express all possible initial registers relative to this representative by B+108x. This rebasing is bijective. Fix x_0 in {0,1,2} to remove only the universal symmetry.
2. Constrain past live edge products to the representative's values. Enumerate **all distinct current product patterns** compatible with that prefix, blocking a pattern after choosing a representative, until the Boolean solver returns unsat. The unchanged pattern always occurs.
3. Evaluate the directed output power exactly for each pattern using the current common incident wave and Grover rule. Tile factors have norm one. Discard a child precisely if that scalar differs from the target. Distinct live patterns give distinct complex children by invertibility, so this is a complete disjoint partition.

There were 6,680 nonbaseline child patterns in total and at most 256 simultaneous compatible prefixes. Only the reference complex prefix remains after 43 steps. The full-field calculation below counts its lifts. Columns in delay15.txt are tick, new patterns besides each baseline child, surviving prefixes, earliest surviving different wave tick (current+1 when none), and sample alternative. For comparison, summing ports 15 and 45 (5→4 and 15→14) requires at most two ticks of delay and 32 prefixes. python3 certdelay.py 15 45 additionally replayed all 806 nonbaseline children, checking the common complex prefix and predicted intensity. The minimum absolute first readout difference was 89684707844096/7661391506103515625 (cert2.txt).

## Instantaneous alternative

On the standard 4×4 CHIRAL5 pulse, **sum the outgoing intensities on just eight directed arcs** at each tick.

    0→4   2→3   3→0   5→6   7→11   11→8   12→15   13→1

After 43 steps this one scalar time series resolves the same hidden information as the entire complex field. With B mod 108 known, there are 3^32 possible lifts. Exactly three reproduce the reference, the smallest possible number by the symmetry below. After 42 steps nine still agree. This is resolution of the reference fiber, not a code distinguishing every pair of launches.

## Minimal instantaneous detector

For each t, condition on matching all previous complex waves. Enumerate the live triggered edge products that can first differ now by projecting the Boolean constraints below onto those products. Block each distinct product pattern, stopping at unsat. There are 131 nonreference patterns summed over ticks 1–42. Although many lifts produce each pattern, each determines the output intensity uniquely because all incident amplitudes are fixed and the final tile multipliers have unit norm. For every pattern mark the ports where squared modulus changes. Hitting all these sets is necessary to detect every first departure immediately. After removing supersets, 16 conditions remain. Eight ports are necessary, with unique set of source vertices 0,2,3,5,7,11,12,13. The conditions consist of unions of entire outgoing triples, so testing all eight-vertex subsets and one port per source covers every minimal design. This lower bound concerns fixed direct intensity sampling with immediate detection. Detection after a delay may permit fewer.

Among all 3^8 unit-weight sums on these vertices the displayed choice maximizes the minimum absolute discrepancy at first departure, about 0.003404 at tick 33. Exact value in sparse.txt. A change therefore cannot preserve this scalar at its first different wave tick. This induction transfers the full-wave count to the scalar. With bounded additive readout errors below half this gap, the reference and each alternative outside its fiber have disjoint observation boxes. Dynamics and preparation remain exact.

Reproduce in ONE with python3 reachable.py then python3 sparse.py then python3 replay.py. Outputs reachable.json, reachable.txt, sparse.txt and replay.txt. The replay checks one actual initial lift for every first-departure class through its differing tick. These use scalar.py, masks.py, detector.py, wave.py and experiment.py. Python loads the supplied modules directly and system libz3 solves finite Boolean constraints. The proposed samcalc addition is an experimental inverse and sensor-selection operation, enabling observation design from one forward trajectory.

A simpler independent upper bound uses nine ports and arbitrary edge products after tick 3. Run python3 detector.py and python3 scalar.py. The unweighted sum initially collided on mask 320 at tick 3. Only edge 0,1 could have updated signs before then (tick 2's opening was ineligible), so only masks 73,259,330 can differ. Run python3 restricted.py and python3 sum9.py for this correction and the positive gap over 78,431 masks. This route needs no reachability enumeration for the later ticks.

**A 4×4 Gear 5 CHIRAL5 torus with local feedback reaches the maximum possible resolution after exactly 43 ticks for the standard initialization.** Fix the register residues modulo 108. There are 9^16 initial lifts. Recording every outgoing directed intensity at every tick leaves nine initial states through tick 41, then exactly three through tick 42. A symmetry keeps these three together forever. The equivalent PROJ3 measurement leaves all 9^16. These are fiber sizes for a specific reference output, not average information over launches.

## How to invert without replaying 9^16 trajectories

A common wave history forces the same openings because a lift multiplies both directions on an edge by the same unit, leaving the octave test unchanged. In CHIRAL5 the low register, tile, histories and trigger pattern therefore agree by induction independent of upper digits. At each vertex, scattering is invertible (Grover reflection followed by a fixed diagonal unitary given the shared tile). Thus equality at the next observation requires and suffices for equal chirality products on every triggered edge carrying any nonzero input. Zero amplitudes carry no phase information. This argument uses full complex observations including phase.

Compile the reference once. On each eligible opening use the affine closure change below to tabulate 81 possible endpoint pairs. Each upper digit sets the corresponding sign or preserves it if zero. Keep Boolean variables for the initial lift choices and these updated signs. Require observed products before updating the signs for each tick. This yields an exact inverse for arbitrary horizons with at most 162 conditional sign equations per eligible event. The checkerboard symmetry permits x_0 in {0,1,2} once per orbit. A nonzero representative through 42 ticks has (x_9,x_10)=(6,0) or (6,2), all others zero. Neither survives tick 42.

Run python3 wave.py and python3 threshold.py. See wave.txt (capped counts flagged False), threshold.txt (all survivors replayed with exact amplitudes at 40–43 ticks, script and receipt regenerated after a filename collision with the new gate study), unique.smt2 (exclusion of the zero representative at 43 ticks returns unsat). System libz3 via ctypes solves the Boolean relation, a general SAT operation absent from the supplied native menu. The samcalc 3.0 prototype is the trajectory-to-constraint compiler in wave.py. It separates phase observations from hidden conditional updates. The intensity reconstruction below supplies the complex observations from magnitudes.


## Closure symmetry and the exact number of indistinguishable lifts (O1)

For a Gear 5 run with B known modulo 108, the number of fine initial states giving the **same sequence of open edges and closure words** is exactly 9^b 3^d on the checkerboard. Here b counts components with consistent transport around all cycles, including isolated vertices, and d counts the others. Even infinite observation leaves at least three choices. This measurement includes internal closure, so its invisible changes also preserve every wave and Write.

### Derivation

Use reading/05 L1464–1550 and 06 L230–340. Hold schedule, tile, parity, inventories, delayed histories, initial chirality, launch and mode fixed. Change B_i by 108 x_i with x_i modulo 9. Up to the first different closure, all other updates coincide by induction including wave scattering and the decision to open. Each opening multiplies the local difference by 1/5 because feedback and scan agree. Thus after n_i openings it is 108·5^(-n_i)x_i modulo 972. The lane B mod 3 flips on every opening. Only contacts with opposite lanes read the sum. For them equality of ca modulo 243 is equivalent to

    x_v = -5^(n_v-n_u) x_u mod 9.

Use pre-event counts, advancing both even on lane-ineligible openings. Draw one edge per eligible event including repetitions. Checkerboard neighbors start opposite so n_v−n_u is even. Around a cycle signs cancel and the product is 5^D with D the oriented sum of count differences. Since 5 has order six modulo nine, D divisible by six gives identity. Otherwise 5^D−1 has gcd three with nine. Tree propagation determines a whole component from its root and each inconsistent cycle imposes the same restriction that the root be divisible by three. This establishes both directions. The universal invisible shift is +324 on one color and −324 on the other. FULL4 raw axes and commands before active-axis substitution also recover closure given the coarse trajectory, since the lower digits are fixed and each upper balanced digit maps injectively into its respective modulus. Wave-only equivalence can be larger.

## Exact single-pulse example (O2)

Run python3 experiment.py and python3 census.py (test.txt and census.txt). These load unmodified 05 as samcalc_v2_1 and instrument 06 in memory to expose initial offsets, events and exact trace. Both absolute paths and SHA256 values start each output. The installed menu has no brick-wall trajectory or modular event-graph solver. The experimental fiber function adds this diagnostic in linear graph time after one trace. All amplitudes use exact Gaussian rationals. No seed. Use 4×4, launch (0,1,1,0), local feedback, empty inventory, default tiles and schedule, zero-based ticks. Among 9^16 possible initial lifts of the standard initialization, exactly three remain after tick 25 FULL4, 27 CHIRAL5 and 13 PROJ3 for the internal closure transcript. These are first attainment times. The three cannot be separated by later observations of this type.

A short witness lies on edge 9,10 FULL4. At ticks 5 and 20 pre-counts are (0,0) and (3,7). Equal closure imposes a+b=0 and 625a+b=0 modulo 9. Native GEN3_COMMON_MINIMA ONE_PAIR returned exactly (0,0),(3,6),(6,3) among 81 pairs (native_pair.py, pair.submitted.json, pair.return). Full replay of all 81 through tick 23 with other lifts zero gives exactly these same survivors. The two contacts share endpoints yet have different information because of intervening openings.

With only site 0 raised by 108, FULL4 tick 0 changes raw (commands, axes) from (1,2,2,0) to (0,3,0,2), tile bytes (134,56) to (67,41), and first output from 1/5−4i/15 to −1/3. CHIRAL5 changes both endpoint signs at tick 0, first changes wave at tick 2 (−19±32i over 135 on first output), then changes the scheduled open-command list and tile state at tick 3. Raising by 324 instead delays these CHIRAL5 events to 19,20,22 respectively. PROJ3 ignores upper trits altogether in physical updates by direct induction, even when internal ca differs. The all-color alternating 324 shift preserved the complete recorded trace for 24 ticks in every mode.

For a single uncontrolled FULL4 trajectory the general wave-only fiber remains open. A raw axis may be replaced by active_j, and a changed sign may be overwritten before a live lift. What fraction of the closure information survives those operations?

## Upgrade to intensity-only recovery

The same 43-step threshold holds for directed output intensities alone. Run python3 intensity.py (intensity.txt, masks.py). Induct on a common complex prefix from the known input. At each vertex list the at most eight sign assignments on triggered live incident edges. Compare the exact three Grover output intensities against the observed triple. Tile phases preserve those intensities. Join local lists by requiring the same bit on both ends of each edge. Every tick from 1 to 42 has a single surviving pattern except tick 2. At tick 0 the lift is absent. Before tick 2 only edge (0,1) has opened. The second candidate at tick 2 requires positive products on (3,0) and (0,1) and a negative product on (1,2), impossible because sites 3 and 2 still have positive signs. An initial attempt (intensity_failed.py) incorrectly assumed the second pattern was the +108 launch variant and failed its assertion. Enforcing realizability resolves it. This induction recovers the complex trajectory, so the same inverse counts apply. No inference about noisy intensities is required.

For context, the cycle argument uses [Zaslavsky's gain graph balance](https://www.sciencedirect.com/science/article/pii/0095895689900634). The model-specific step is deriving the gains from asynchronous opening counts, then using the nontrivial fixed subgroup of their action on Z/9. Boolean unrolling and enumeration are established methods. The specific result is the attainable visibility of all but one trit in this writable system. Wider priority remains unchecked.

## Single-port validation and launch design

python3 certdelay.py 15 (cert15.txt) re-evaluated every one of the 6,680 nonbaseline children by forward simulation of a realizable lift. Each child shared the full complex prefix, differed in the next complex output and gave exactly the predicted one-port intensity. The smallest first scalar discrepancy is 187756827838254911488/387857944996490478515625 at tick 12, about 0.000484. Additive errors strictly below half this size preserve disjointness from the reference. The two-port sum has a smaller minimum first discrepancy despite faster response. The immediate eight-port sum has the largest margin of these three choices.

For full complex observations, python3 survey.py 4 100 and python3 survey.py 6 120 scan every single-edge launch in the installed orientation (survey4.txt, survey6.txt). Respectively 18 of 24 and 20 of 54 reach the three-state symmetry limit in the specified horizons. Earliest times are 37 and 49 steps. None means censored at that horizon. These are independent reference fibers.

For two simultaneous unit pulses on distinct edges in the 4×4 torus, run python3 design.py j for j=0,1,2,3. Files design0.txt through design3.txt record all 276 unordered pairs in source order per phase, first pulse real and second i^j. By 42 steps the numbers reaching maximal resolution are respectively 29,35,22,29. Earliest steps are 31,24,28,27. The fastest uses (6,7) real plus (15,3) imaginary. This comparison is within a fixed norm family. Absolute phase and common nonzero scale cancel in the gate and leave the inverse partition unchanged under known scaling.

With independent resets to the same unknown lift, pooled full complex measurements on all 24 single-edge launches reach maximal reference resolution in seven steps per launch. Six do not suffice even with all launches. python3 repeated.py (repeated.txt) shares lift variables across trials and keeps sign histories separate. It directly replays a surviving alternative on all launches at each shorter tested horizon.

## Exact reset frontier on the 4×4 reference

For full-wave readout, a common reset lift, one real unit edge per experiment and equal observation duration, the minimum number of experiments is as follows. Arcs in a row are used in separate runs.

| Steps each | Minimum | Sufficient launches |
|---|---|---|
| ≤6 | impossible | even all 24 fail |
| 7 | 6 | 3→0, 7→4, 11→8, 13→14, 14→15, 0→4 |
| 8 | 4 | 5→6, 11→8, 0→4, 10→14 |
| 9–13 | 3 | 6→7, 0→4, 15→3 |
| 14–36 | 2 | 5→6, 0→4 |
| ≥37 | 1 | 7→4 |

Thus three 9-step resets minimize total recorded steps (27) for this equal-duration design, while six 7-step launches minimize parallel latency. The two resources favor different measurements.

Method. Given a proposed subset, find a nonzero lift outside the symmetry with identical records. If possible, extend to a maximal ambiguous subset. Its complement must meet every successful design. Compute a minimum hitting set of accumulated complements and repeat. When this set identifies the lift it attains the lower bound. Prefix monotonicity fills the table. python3 choose.py 7 generated choose7.txt. python3 fastchoose.py T generated fastT.txt for T=8,9,10,11,12,13,14,16,20 using guarded constraints and incremental SAT. python3 verify_design.py 7 8 9 10 12 16 and python3 verify_design.py 13 14 (verify_design.txt and verify13.txt) independently replay each ambiguity witness in its compatible trials, check every subset one smaller against these witnesses, and recheck sufficiency with the original unguarded solver. E.g. 35 witnesses cover 42,504 five-launch subsets at T=7. The 36-step lower bound uses survey4.txt.

Quantized single-port sensing. python3 quantized.py 8 (quantized8.txt) retains branches by matching floor(256 I) on port 5→4, with no saturation. All branches except the reference complex history disappear by 43 steps, testing 6,700 nonbaseline children, with delay at most four ticks. This is an exact quantization experiment on the nominal trajectory.

### Unequal durations reduce the minimum to 25

Run (6,7) for 11 steps, (15,12) for 6 and (0,4) for 8, each from the same original lift. These three records together reach the symmetry limit. No set of these single-edge experiments with total duration at most 24 can do so. python3 varying.py (varying.txt) searches trial durations by collecting alternative lifts. A lift gives a disjunction of cost thresholds, one per launch, at which that launch first detects it. Solve the weighted cover and add a surviving lift until no cheaper solution remains. python3 checkvary.py (checkvary.txt) reduces to 48 witnesses and independently replays them on every launch up to first difference or step 24. To check the lower bound, start at zero durations. Pick an undetected witness and branch over each launch raised to its minimum cost of detecting that witness. Every successful schedule dominates a child. The 962-node search exhausts the budget without covering all witnesses. The winning schedule is checked separately by exact Boolean exclusion.

### Sensitivity to precision and initial lift

At six fractional bits, python3 quantized.py 6 (quantized6.txt) still leaves the unique reference wave by 43 steps. Delay reaches 12 ticks, 16,045 nonbaseline children and peak width 864. The quantizer uses floor(64 I), with no clipping. Coarser measurement increases ambiguity during reconstruction.

python3 general.py (general.txt, random.Random seed 103) tests 128 uniformly sampled lifts. Only four reach maximum resolution with the six reference-selected seven-step trials. Pooling all 24 launches gives 122 of 128 by seven steps, five more by eight and the last by nine. Each ambiguity returned was replayed. This explains why global optimization over all possible input states is a separate question. The reference-selected trial list is highly specific to the prepared state.

---

## Peer TWO

# TWO · Identical three-point statistics, different spectral decisions

**Can two cyclic layouts look identical to every three-point measurement and still favor different placements of the same potential?** Yes. Using the calculator's Pythagorean unitary on two quaternion axes gives a 24-cell pair. Repeating each layout k times, the choices disagree on a set of repetition counts with exact density **4/9**. The first 100000 trials gave 44461 disagreements. A single fourth-order count identifies the missing information on the entire 96-word family at length 24.

The model is a new spectral experiment built from the working quaternion, Pythagorean and spectral routines. The measurement here means translation-averaged products of the binary letter field at arbitrary offsets through order three. The decision compares two specified potential layouts by largest eigenvalue. Other findings below include a complete integer placement theorem with periodic boundary conditions, a mode count from a binary write word, and probes that recover all hidden digits even when every eigenvalue agrees.

For the opening experiment, n=24k. Each bond carries a rotation specified by a bit of the repeated word A or B. Each site carries a potential equal to its integer load times v=1/2. With total load n−1, placement B₀ leaves one site empty and puts one unit everywhere else. Placement C₀ uses three consecutive loads 0,2,0 and one unit elsewhere. The smaller largest eigenvalue wins. Sections on the scalar ring abbreviate these placements to B and C when the underlying bond word has been absorbed into a boundary phase.

A simulated detector reports a winner only when the absolute eigenvalue difference exceeds its threshold. Halving the instrument threshold from 4π²/(3n³) to 2π²/(3n³) changes the observed disagreement count from **4 to 169 in 600**. The higher threshold has a remarkable property. For each input separately the doubled-site choice is visible infinitely often at zero density. The finite-size correction and a rational approximation argument explain why.

## Guide to the results

|Question|Result and route into the evidence|
|---|---|
|What survives equal local statistics?|T2.23–26. Quaternion products give 2048 matched words with independently varying phases. Start with `motif.py`, `repeat.py` and the detector table.|
|Where should an integer potential be placed?|T2.15–17, 21, 22, 27. The periodic optimum is a balanced floor word. Its spectral rise is entirely a sum of jumps. A half-turn can reverse the optimum. See the scalar recurrence, `compressed.py` and the phase section.|
|How many simultaneous writes are needed?|T2.12–14, 20. Arbitrarily many. Directed boundaries count the negative modes. See `domains.py` and `flow.py`.|
|Can one read a spectrally hidden configuration?|T2.18–19. One launch recovers every digit in the port experiment. See `portread.py`.|
|How do precision and connectivity interact?|T2.1–11. A single fractional trit changes the admissible graph family. Two-row tests resolve a precision plateau. See `repair.py` and `paired.py`.|

**Most promising open question.** At v=1/2, intermediate phase and budget n−1, can another integer placement beat both B₀ and C₀ at their crossing? Only two extra units need checking at that crossing. Beyond it an alternating five-site placement wins a third decision region (T2.27). An answer would establish whether the observed tie lies on the global optimum curve.

**Recommendation for samcalc 3.0.** Add composable two-port Schur forms with separate positive, excluded and undecided statuses and access to exact inputs for refinement. The tested prototypes in compressed.py and margin.py reach lengths 10¹⁰⁰+1 and resolve fifth-power splittings in separate experiments. The direct matrix approach needed more precision even for a 384-row comparison. Compression exploits repeated segments and a small boundary. Extension to arbitrary networks with larger boundaries remains a design idea. The distinct two-row pivot improvement for uncompressed matrices is tested in paired.py.

All evidence paths are relative to peers/TWO of duck_run_20261226T001407Z. RESULTS_INDEX.md gives the individual entries. The models introduced here are mathematical constructions. The related-work discussion identifies known ingredients. Priority for the specific theorems and constructions remains unchecked beyond the comparisons given.

## Reproduce the quaternion experiment

Run from peers/TWO. python3 -B ../../reading/05_samcalc_v2_1.py --verify --receipt run103_baseline.json produced ten successful checks including the 64-factor quaternion norm check (verification.txt). This is distinct from reading 81's eight-check 1.0 record. spectrum.py loads the actual 05 file whose path and SHA256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480 are in original.txt.

Keep that check's two unit quaternions Q₀=(1+i+j+k)/2 and Q₁=(1−i+j−k)/2 from lines 3165–3167. Instead of checking only norm, change the word and observe the ordered product. Q₁=−iQ₀ and conjugation by Q₀ cycles i,j,k. For lengths divisible by three, moving Q₀ factors to the right leaves an ordered product of negative coordinate units at the one-bit positions modulo three and a central Q₀ power. The product is central exactly when all three occurrence counts have the same parity. Layouts 000010001011 and 000001010011 have identical cyclic pair counts (4,1,1,1,1,1,2) for lags 0–6. Their one-bit residues 1212 and 2112 contribute jkjk=−1 and kjjk=+1. holo.py found the pair. quaternion_prediction.md retained the parity prediction and repeat.txt verifies the sign using scale 48.

To test higher correlations, complement.py screened complementary halves through length 36 with these units without finding opposite signs. The next experiment uses U345 from 05 line 890 in two planes,

    X=(3−4i)/5,   Y=(3−4j)/5,    bit 0→X, bit 1→Y.
    A = 000001000010111110111101
    B = 000000010100111111101011

tripleholo.py found this pair. Both have complementary halves. Their pair counts agree at every lag. In centered ±1 encoding all odd correlations vanish under the half-period shift, giving equality of all bit triple counts after expansion. motif.py exhausts the ambiguity. Weight 12 and zero pair count at lag 12 force exactly one bit from every antipodal pair. Among those 4096 possibilities, 96 have the declared pair counts. They split into two dihedral classes of 48, all agreeing on every triple. The count of consecutive 1111 is 3 for A and 4 for B. This is sufficient since rotation and reversal preserve scalar product part for two unit quaternion letters (two-matrix trace argument below). Hence fourth order is necessary and sufficient on this family whenever the decisions differ. Repeating preserves the correlation equalities at every offset.

## Why the decision changes

Use the real self-adjoint ring operator with 4×4 left-multiplication matrix of each unit quaternion on its forward bond, transpose on the reverse, and scalar potential vLᵢ on site i. A block-orthogonal basis change following the bond products along an open path removes every bond rotation except the total ordered product at closure. Its complex eigenphases are ±φ with cosine equal to the scalar part of the product. Thus the largest real-matrix eigenvalue equals the largest eigenvalue of the scalar twisted ring analyzed below.

At n=24k and v=1/2, compare layout B₀ with one empty site and every other site at 1 against C₀ with 0,2,0 consecutively and all others at 1. Both total n−1. Select the smaller largest eigenvalue. The phase comparison later in the report reduces to choosing C₀ when

    cos φ < −cos θ √(v²+4sin²θ),
    v = −2 sin θ cot((n−2)θ),     π/[2(n−2)] < θ < π/n.

Indeed for x=2cos θ the determinant comparison has sign controlled by x−2F_{n−2}/F_{n−3}−v, where Fⱼ=sin((j+1)θ)/sin θ. The ratio F_{n−2}/F_{n−3} has derivative at least one in x by the recurrence x−1/(previous ratio), so the expression decreases strictly in x. At the crossing the balanced trace gives cosφ=cos(nθ)+v sin(nθ)/(2sinθ)=−sin(2θ)/sin((n−2)θ). The balanced edge increases with cosφ, since the characteristic trace is increasing beyond its largest root at antiperiodic phase. Relative to the balanced layout with a hole at one of C₀'s holes, only one extra positive site and one extra hole are added, so at most one eigenvalue can exceed the balanced edge. This fixes the determinant sign interpretation.

For v=1/2 this decision threshold is between −1/2−40/n² and −1/2. Square the positive magnitude to get 1/4+(15/4)sin²θ−4sin⁴θ and use θ<π/n. The exact scalar parts for one period are

    a = 58708824551165089 / 59604644775390625
    b = 40275375058685089 / 59604644775390625.

Write α=arccos a, β=arccos b. For k repetitions the two cosines are cos(kα),cos(kβ). The complex phase units belong to distinct imaginary quadratic fields since (1−a²)(1−b²) is not a rational square (integer square-root check in repeat.txt). Neither is a root of unity, since twice its rational real part would have to be an integer. A multiplicative relation between them would put both powers in the intersection of the fields, hence at ±1, impossible for nonzero powers. Every nonconstant integer Fourier mode therefore averages to zero by a geometric series. The two phases are jointly equidistributed. The moving threshold tends to −1/2 and its limiting boundary has zero area. Each choice C₀ has frequency 1/3 and disagreement has frequency 2(1/3)(2/3)=4/9.

repeat_forecast.md records the predicted k=4 split and frequencies. python3 -B repeat.py > repeat.txt uses 05 balanced_product and QuaternionBall at scale 96, then the scalar doubling formulas T₂ⱼ=2Tⱼ²−1 and T₂ⱼ₊₁=2TⱼTⱼ₊₁−T₁ in TernaryBall. The threshold interval settled every k through 100000. The four joint counts were 44433,22230,22231,11106 in order B₀B₀, B₀C₀, C₀B₀, C₀C₀. The common-axis control follows from commutation and equal weight.

OPENBLAS_NUM_THREADS=1 python3 -B rawquat.py > rawquat.txt uses floating scalar eigenvalues only to propose a rational separating cut. The full real 4n-square matrices were checked by BallMatrix with paired.py directly, without gauging out the rotations. At scale 64 the k=4 B input was inconclusive (rawquat64.txt). At scale 192 both strict signs resolved for each word at k=1,…,5, up to dimension 480. At k=4, A favored B₀ at cut 1249542624521/500000000000 and B favored C₀ at 1249461626623/500000000000. Numerical values printed between cuts and signs are proposals. The sign records are the enclosures' decisions.

## Many distinct phases from the same measurements

A stronger result holds for **any finite family at a common length n** with distinct scalar parts under this U345 embedding. Repetition of the layouts by the *same* integer k makes all their angles jointly equidistributed. In particular, the test can select every prescribed pattern of the two placement decisions across the family. The construction below supplies 2048 examples with identical pair and triple counts. This is an asymptotic statement. It gives no small waiting-time guarantee for a selected outcome.

**Arithmetic mechanism.** Write the product as an integer quaternion divided by 5ⁿ, with scalar numerator a. Modulo 4, a≡3ⁿ. Modulo 5 the two numerator letters X=3−4i and Y=3−4j are idempotent and XYX=3X, YXY=3Y. Collapsing cyclic runs inside the scalar part (invariant under rotation) gives 2a≡3ʳ mod 5 where r counts cyclic 01 transitions. For a constant word use 2·3≡1. Thus a is a unit mod 5, and its angle cannot be a rational multiple of π.

Write a²+dR²=5^(2n) with d positive squarefree. If another numerator b gives b²+dS²=5^(2n) with the same d, then 5^(2n) divides (aS−bR)(aS+bR). At most one factor is divisible by 5 since all of a,b,R,S are units there. The divisible factor has magnitude at most 5^(2n)/√d by the area bound for two plane vectors of norm 5ⁿ. Equality when d=1 is excluded by parity since then R and S are even. Hence that factor is zero, implying |a|=|b| and then a=b by the common odd residue modulo 4.

For distinct scalars the phase units lie in distinct imaginary quadratic fields. In the compositum each unit transforms into itself or its inverse according to a distinct sign character of the automorphism group. Applying all automorphisms to any putative multiplicative relation and multiplying with exponents given by one character isolates the corresponding unit raised to its original exponent times the group order. This uses orthogonality of distinct sign characters, even if the square classes themselves satisfy relations. Since the unit has infinite order that exponent must vanish. The Fourier argument for the pair now gives simultaneous equidistribution. At v=1/2 each specified bit pattern with h challenger outcomes among N layouts has limiting frequency 2^(N−h)/3ᴺ.

**From four to 2048.** python3 -B multiholo.py > multiword.txt groups complementary-half words by autocorrelation. At length 40 four equal-through-third-order layouts in joint.txt have distinct scalars. joint_forecast.md predicted all 16 patterns would occur. python3 -B joint.py > joint.txt verifies all triple counts directly, tests each scalar by 96-trit quaternion products, and observes all 16 decisions by repetition 104. All-challenger first occurs at 4, and occurs 1238 times through 100000 against limiting frequency 1/81.

For the larger construction, take one word from each row of crtwords.in and use the XOR of their bits at the common index. The row lengths 40,13,17,21,19 are pairwise coprime. In centered ±1 coding XOR becomes multiplication, and every cyclic correlation factors into the component correlations by independent residues. Within each row the pair counts are fixed. All odd centered correlations vanish from the length-40 factor, which changes sign at shift 20. Thus the 4·4·4·8·4=2048 words of length 3527160 agree through third order. The 512-word prefix at length 185640 was predicted in crt_forecast.md before the computation.

Reproduce with python3 -B crtholo.py > library.txt, python3 -B crtwords.py > crtwords.in, g++ -O3 -std=c++17 crtwords.cpp -o crtwords and ./crtwords < crtwords.in > crt2048.txt. Rows record length, zero-based mixed-radix index (first factor fastest) and exact scalar numerator residue modulo 2⁶¹−1. The custom compiled operation evaluates Hamilton products on periodic XOR inputs at a size absent from the native menu. It retains each component modulo this number. Each update has nonnegative unsigned operands and total below 7·2⁶¹, so one fold and conditional subtraction suffice. Distinct residue counts were 4,16,64,512,2048 at the successive lengths. Unequal residues guarantee unequal exact numerators. Running only the first four input lines gives crt512.txt. python3 -B crtcheck.py > crtcheck.txt checks those records against full integers through length 8840 and against 05 balanced products through 520. All sixteen scalar enclosures at length 520 were disjoint. This step establishes phase distinctions. Enumeration of 2²⁰⁴⁸ joint outcomes is unnecessary.

### A local orientation measurement

For a word and its reversal scalar products agree. A cubic statistic distinguishes their direction on A and B. Let Vⱼ be the imaginary vector of the quaternion product starting at j, components Xⱼ,Yⱼ,Zⱼ. Reversal reflects Z since reflection through the plane of the two generators reverses quaternion multiplication. Set h=Im(X⁻¹Y), h′=Im(YX⁻¹) for the two unit letters. Conjugation by either letter sends h to h′. The cyclic shift conjugates the product by the inverse letter, so h·Vⱼ₊₁=h′·Vⱼ. For these equal-angle generators h,h′ differ by sign of the normal coordinate, with common planar part proportional to (1,−1). Equal first and second moments imply ΣZ=0 and ΣXZ=ΣYZ. Half-period complementation sends (X,Y,Z) to (Y,X,−Z), forcing both mixed sums to vanish. Thus every cyclic component moment through degree two misses reversal. In contrast ΣX²Z has numerator 247145991601554935613126829323878400000000000000 for A over 5⁷² and changes sign upon reversal. joint.txt records both cases. This observation uses vector components, outside the scalar spectral readout.

## Which axes hide the distinction?

Replace j by t i+√(1−t²) j. For the same A and B the scalar-part difference is

    −25952256 (t−1)²(t+1)(3823872t²−7729456t−1136453) / 95367431640625.

Besides parallel axes this has a noncommuting blind angle with cosine (483091−25√482044333)/477984. The zero follows by tracking products in the basis I,X,Y,XY with x=tr X, y=tr Y, z=tr XY. Cayley–Hamilton gives YX=(z−xy)I+yX+xY−XY and XYX=zX+Y−yI. Substitute x=y=6/5 and z=(18−32t)/25. traces.py uses SymPy in the installed engine virtual environment for the symbolic expansion unavailable in the menu's matrix-pencil operation. traces.txt retains the unspecialized factorization.

At equal scalar part 1/2 the trace difference is identically zero from the factor x²−1. At equal scalar part √2/2, the remaining polynomial after x²(x²−1)(z−2)(x²−z−2)² is −z(z−2), adding one near-parallel order since z=1−t. angle_prediction.md and python3 -B angle.py > angle.txt compare these predictions with direct 192-trit quaternion products. Across t=−0.137654609426946 to −0.137654609426944 the difference changes from about −3.52·10⁻¹⁵ to +1.81·10⁻¹⁵. With t=1−3^(−2k), successive difference ratios approach 81 for U345 and 729 for scalar part √2/2. All half-scalar intervals contained zero.

## When the uniform placement theorem changes under a phase

Close the cycle with unit phase e^(iφ) on one bond and its conjugate on the reverse. At φ=π, n≥5 and budget n−1, write d=2cos(π/n). The balanced configuration B has one hole in a uniform array of ones. The challenger C replaces three neighboring sites by 0,2,0 and leaves the rest at one. Then

    0<v<d−2/d        C strictly improves on B.
    v=d−2/d          B and C alone minimize up to rotation.
    v>d−2/d          B alone minimizes up to rotation.

This is a sharp change from the periodic result. B attains v+d since deleting v at one site leaves a free top mode vanishing there. At that energy the free shifted matrix K=dI−J_π is positive semidefinite with a two-dimensional kernel. Retain three consecutive coordinates and eliminate the remaining open path (positive since its top eigenvalue is smaller than d). The Schur remainder has rank one and center row (−1,d,−1), so it is the outer product of this row divided by d. For C add diag(v,−v,v). The odd subspace has eigenvalue v. The even block has determinant v(d−2/d−v) and positive first diagonal. This decides the comparison.

To exclude all other competitors at the boundary v★=d−2/d, let an extra site of multiplicity m carry 1+m units. Holes of value zero number one more than the total extras. Test K+v★diag(1−L) on a free unit-modulus traveling wave, multiplying amplitudes at extra sites by 1+v★m/d. Write the additional amplitudes as corrections tᵢ=v★mᵢ/d times the original. The cost is at most

    v★ − Σᵢ (v★mᵢ)²/d · (1+v★mᵢ/d),

since interactions of adjacent corrections have nonpositive sign. For single extras this conservative choice can be sharpened to tᵢ=v★/(d−v★) and saving v★²/(d−v★) per site. More generally for multiplicity m use t=v★m/(d−v★m) when d>v★m, otherwise the one-coordinate minor already fails with a nonzero incident edge. Each unit extra therefore saves at least v★ cos(2π/n), strictly more per unit for m>1. This rules out two or more extras for n≥6. At n=6 equality in this bound with two separated extras would still require the test vector to be null. At any hole the imaginary part of the residual forces equal corrections on both neighbors. If they are both zero the positive diagonal change at the hole cannot vanish. Three holes cannot all have two extra neighbors with only two extra sites. For n=5 any repeated extra already saves more than v★ by the multiplicity formula. With two distinct extras use a real free cosine wave maximizing their squared amplitudes, whose sum is 1+|cos(jπ/5)| for separation j. The full squared norm is 5/2. The cost divided by v★ is at most 5/2−(2+cos(2π/5))(1+|cos(jπ/5)|)<0. With two adjacent extras take the maximizing wave with like signs on that edge so the cross correction is nonpositive. There cannot be three distinct extras at n=5.

Finally for just one extra, center a real cosine wave there and make the same correction. The two hole squares sum to at most 2cos²(π/n)=1+cos(2π/n), attained only for immediate neighbors. Thus all other comparisons are strict. Increasing v past v★ preserves exclusion by linearity of each test form from the nonnegative K at zero. The rank-one test handles C. These arguments use v★ as a scalar symbol throughout.

twist.py first found the n=5, v=1/4 reversal. twistbinary.py also found a binary-only numerical reversal on nine sites at weight four. twistcritical.py exhaustively screened cyclic lists through n=13 at the transition using floating eigenvalues. These are discovery screens. The preceding derivation gives the all-size result.

For general φ let x=λ_B−v and Fⱼ=Uⱼ(x/2) with U the second-kind Chebyshev polynomial. Replacing the balanced triple by C changes the determinant at λ_B by

    v² [(x−v)F_{n−3}−2F_{n−2}].

Expand the three consecutive transfer factors as T±v diag(1,0) around the uniform T. Linear terms cancel by position independence and the displayed terms are the second and third orders. Only one new negative rank-one perturbation is made relative to B, so positive determinant implies strict improvement when the other eigenvalues are positive in the shifted test. flux_predict.md set the prediction for n=12,v=3/5. OPENBLAS_NUM_THREADS=1 python3 -B flux.py > flux.txt gives cosine near −0.7495116704. At cosφ=−0.749513 the challenger wins and at −0.749511 the balanced layout wins. For each comparison a common rational cut between the two spectra was checked by samcalc at scale 96 on the open prefix, followed by an exact rational determinant for each cyclic closure. fluxall.py screened the proposed boundary through n=12 and 20 strengths per size, with no better competitor seen. Global optimality at arbitrary twist remains open.

## The size of the decision signal

A positive frequency of differing decisions coexists with a shrinking observable. For the two potential placements define Δ=λ_C−λ_B and c=cos φ. For fixed 0<v<1,

    n³ Δ → 4π² v(c+v)/(1−v²).

At the cancellation c=−v the power changes. For v=1/2, **n⁵ Δ → 10π⁴**. Thus choosing by sign alone and designing an instrument to resolve the choice are different questions. In the repetition experiment the required absolute resolution is typically of order n⁻³, with a smaller signal near the cancellation.

Here are details. Put x=λ−v and write Fⱼ=sin((j+1)θ)/sin θ when x=2cos θ. The secular equations set each trace to 2c. The balanced trace is 2cos(nθ)+vF_{n−1}. The other adds v²[(x−v)F_{n−3}−2F_{n−2}] as derived in the phase section. For v≤1, x≤2 for both. For C this follows by completing squares on the two bonds from the raised center to its neighbors with the holes. Each costs at least v/(1+v) times the center norm squared, paying the full center term v. Restriction to the n−3 unmodified sites gives x≥2cos(π/(n−2)). In this range the coefficient of sin(nθ)/sinθ in the second trace tends to v(1−v²)>0 for v<1. Consequently nθ=π+O(1/n). Set nθ=π−aθ. The two trace equations give respectively

    a_B → 2(1+c)/v,    a_C → [2(1+c)−2v²(1−v)]/[v(1−v²)].

Expanding x gives the stated difference. The expansions and their first c derivatives are uniform for c in [−1,1], since the limiting equations are linear in a with nonzero slope and the remainders are smooth in a and 1/n. The exact crossing in c is −cos θ √(v²+4sin²θ)=−v−(2/v−v/2)π²/n²+O(n⁻³). At c=−v the derivative formula then gives the fifth-power result.

At v=1 the second trace simplifies to 2cos(nθ)+(x−2)(F_{n−2}+F_{n−3}). For φ in [0,π) it gives nθ→φ and n²Δ→π²−φ². For φ=π the first crossing instead has nθ=π−aθ with a→3, giving n³Δ→6π². Indeed the order θ² coefficient of trace plus two is a²−2a−3 with roots 3 and −1. The first root in increasing θ is 3. No earlier root outside this scale occurs since the correction is O(θ|sin(nθ)|+θ²). For v>1 a localized level persists above 2 in x. Substituting x=r+1/r, r>1, gives r³−(v²+1)r+v=0 in the infinite-ring limit by matching the two decaying tails to the center, (x−v)(r+v)=2. The root above 1 is unique, since the cubic is negative at 1 and strictly convex thereafter. Truncation of the decaying mode supplies the limiting lower bound. Conversely along any subsequence with x bounded above 2 by a positive margin, eliminating the long path gives the same matching equation with an exponentially vanishing wrap correction.

### The detector can show zero frequency and still see infinitely many events

Set v=1/2. Let a detector report the winning placement only when |n³Δ| exceeds τ. The two cutoffs below were specified in resolution_forecast.md before computing the table. A disagreement requires two resolved, different answers.

| τ | limiting fraction of disagreements among all trials | observed in first 600 | unresolved on at least one side |
|---|---:|---:|---:|
| 4π²/3 | 0 | 4 | 449 |
| 2π²/3 | 2 arccos(−1/4) arccos(3/4)/π² ≈ 0.26706 | 169 | 206 |

Indeed n³Δ tends uniformly to (8π²/3)(c+1/2). At the higher cutoff only c>0 gives a strict limiting detection, favoring B₀. At half that cutoff the two detection sets are c>−1/4 and c<−3/4. Joint equidistribution gives the table. For each p=0,1,2 run `python3 -B finite.py p > finitep.txt` replacing p by the digit in argument and filename, then `python3 -B finitetable.py`. The three files retain the two rational contrast intervals per k computed by separately bracketing both eigenvalues at the endpoints of each scale-96 phase cosine enclosure. These eigenvalues increase with cosine by the negative cross coefficient in the open Schur form. The π cutoffs use native_pi at scale 96. All labels resolved arithmetically. A dash means the signal falls inside the detector threshold.

**Why any C₀ readings at the high cutoff?** At c=−1 the limiting a values above are 0 and −2/3. In the trace equations after nθ=π−aθ the dependence at fixed a is even in θ, so a differs from its limit by O(n⁻²). Using θ=π/(n+a) in the edge expansion gives

    n³Δ = −4π²/3 − 4π²/(3n) + O(n⁻²)    at c=−1.

By the uniform derivative expansion, C₀ remains detectable up to 1+c=1/(2n)+O(n⁻²). For either irrational rotation this shrinking region is hit infinitely often, with zero density. Indeed take convergents p/q to α/π or β/π with odd numerator, infinitely many because consecutive numerators are coprime. For k=q the cosine differs from −1 by at most π²/(2q²), eventually well inside the region for n=24q.

There is even a subsequence of observation lengths Q with at least (1/(π√24)−o(1))√Q detections **per individual rotation**, taking denominators of convergents to its angle divided by 2π. The first Q fractions of turns are within 1/Q of a permuted Q-grid. Count grid points in an arc centered at half a turn of angular radius (1−ε)/√(24Q), allowing 2π/Q for that error. Except for finitely many initial k (depending on ε), the arc suffices at every k≤Q. Let ε decrease to zero. This reasoning does not settle the simultaneous disagreement count on that scale.

The leading test 48k(1+c)<1 predicts exactly the eight high-cutoff C₀ readings through 600, at k=18,199,380,561 for A and 19,72,307,542 for B. Run boundary.py then rarecheck.py with argument 0 and 1 (rare0.txt and rare1.txt), then rare_refine.py. Through 100000 each rotation gave 42 predicted detections. Direct contrast brackets confirmed all 84 and excluded 35 nearby candidates in the surrounding band 1≤48k(1+c)<2. The initial cut was uncertain at 83882 for A and adding 36 bisection bits settled it inside the dead band (rare_refine.txt). Outside the searched band only the first 600 were checked directly.

### Critical tuning produces a continuous point interaction

Set v=1+τ/n. Substituting x=2cos(y/n) in the same exact trace gives the limiting equation

    cos φ = cos y − τ sin(y)/y.

This is the familiar [Kronig–Penney point-interaction dispersion relation](https://www.phys.nthu.edu.tw/~edyen/100-general-physics/notes/modern/Week11_1.pdf#page=29) in a one-period phase convention. Here it emerges from the three modified lattice sites with no continuum term inserted. At c=0 and τ>0 solve τ=y cot y for the first root 0≤y<π/2, continuing to τ=u coth u at y=iu above τ=1. The crossing is simple as a function of y². To control the hyperbolic side, only the central positive update can take x above 2. The trace at x=2 is 2−v(v−1)[(v+1)n−2v], which decides that crossing. At τ=1 it is −1/n+O(n⁻²) with x derivative asymptotic to 2n²/3, so n³(2−x)→−3/2.

margin_forecast.md precedes the six runs. python3 -B margin.py i > margini.txt for i=0,1,2 evaluates the two placements by compressed ordered Schur products with terminal closure u+2cw+r. first_margin.py stopped before any computation because the power routine initially passes an empty operand. margin.py implements that identity case. At n=10¹⁰, v=1/2 and c=0,−1/2,−1 the scaled gaps (powers 3,5,3) were 13.15947251768, 974.0909093659 and −13.15947253610. At v=1 and c=0,−1 the scaled gaps (powers 2,3) were 7.402203297363 and 59.21762637989. At v=2,c=0 the unscaled gap was 0.5 at the displayed precision. Exact shift brackets are in margin0.txt through margin2.txt.

crossover_forecast.md and python3 -B crossover.py > crossover.txt test τ=π/(3√3), 1 and (5/3)log 2 using the exact rational midpoints of 160-trit samcalc enclosures. At n=10²⁰ the values of n²(2−x) were 1.096622711232, −1.500000000000·10⁻²⁰ and −0.4804530139182, matching π²/9, the cubic edge correction and −log²2. Duck TWO_CROSS_LOG and TWO_CROSS_EVAL both returned COMPLETED (log2.submitted.json, logeval.submitted.json, log2.return, logeval.return). The 256-bit native logarithm interval was inside the 160-trit samcalc interval, and the 192-trit interval inside the native one. logcheck.txt records the initially tested opposite containment and logcheck.py with logboth.txt records both directions.

### Which competitors can intervene?

Here is a partial global result for n≥5. **At v≥2/3, whenever B is at least as good as C, it is globally optimal. At their crossing they alone minimize up to rotation.**

First take a single extra with two holes at distances a and b to its left and right and remaining arc length h=n−a−b. Write x=λ_B−v=2cos θ, 0<θ≤π/n, and Sⱼ=sin(jθ)/sin θ. The range follows by deleting B's empty site for the lower bound and the constant-potential comparison for the upper bound. Expanding the three altered transfer factors at their actual spacings, the determinant difference from B divided by v² is

    S_{a+b} S_h − S_a S_{b+h} − S_b S_{a+h} − v S_a S_b S_h
      = S_a S_b S_h [−2 sin θ cot(hθ) − v].

The bracket increases strictly with h, largest uniquely for a=b=1. Its sign there is nonpositive whenever B wins or ties, by the comparison already derived. Thus every other one-extra placement has strictly negative determinant at the cut.

For at least two extra units use the unit-modulus free traveling wave at phase φ with principal angle in [0,π]. Its cost at the same cut is v−nδ, where δ=2cos(φ/n)−x>0 (strict since a free top traveling wave is not an eigenvector after making the hole, and equality of edges would require a free top vector vanishing there, possible only at π). At π use δ=0. Add corrections in phase at each extra as before. Each extra site of multiplicity m saves at least (mv+δ)²/(x−mv) if the denominator is positive, and otherwise a principal block already fails. Adjacent corrections help since cos(φ/n)>0. For v≥2/3, two extras therefore save strictly more than v since x<2 and 2v²/(2−v)≥v when v<2. For v≥2 even a single extra fails the diagonal test. At v=1/2 the same reasoning excludes three or more extras at the crossing, leaving only the two-extra case to settle.

### A third decision and a sequence of localized-mode thresholds

At v=1/2 a different regime appears **past** the first crossing. Let Dⱼ be (0,2) repeated j times followed by 0, the other sites carrying ones. Thus D₀=B, D₁=C. Even D₂ can strictly beat both. For the quaternion experiment with the choice enlarged to these three, the limiting winners in order of decreasing c are D₀, D₁, D₂ with boundaries **−1/2 and −7/8**. Put p=arccos(7/8)/π. The two matched layouts now disagree with density

    1 − (2/3)² − (1/3−p)² − p².

The value is approximately 0.4999325942. In fact it equals 1/2−2(p−1/6)². The near equality to one half comes from 7/8 being close to cos(π/6). Running python3 -B three_limit.py > three_limit.txt gives 50001 disagreements in 100000 using the two **limiting** cuts on the enclosed cosines. This is a phase statistic, distinct from a count of finite spectral comparisons.

This is a three-way choice. It leaves open how often a still different placement wins globally.

To derive this, use the ordinary path Laplacian on the altered segment of length m=2j+1, plus v diag(+1,−1,…,+1). This is the contribution to the form at x=2 after assigning every exterior bond its own squared difference. Write Mⱼ for the product of the m transfer factors with first rows (2±v,−1) and second rows (1,0). The determinant of the segment form is

    Rⱼ=(1,−1)Mⱼ(1,1)ᵀ = v cos((j+1/2)t)/cos(t/2),    v=2 sin(t/2).

The first equality follows by the continuant recurrence with equal values at each end and its exterior neighbor. For the second, each added pair has determinant one and trace 2−v², with initial R₀=v and R₁=v−v³. For j≥1 the first positive zero occurs at vⱼ=2 sin(π/(4j+2)). The segment form starts positive definite for small positive v since the constant kernel lifts with positive derivative 1/m. At the zero its null vector has strictly negative signed potential energy since the gradient energy is positive. It therefore gives a negative direction for all larger v. Extending each endpoint by a long linear taper makes the extra energy arbitrarily small, so on sufficiently long rings the top x exceeds 2 by a fixed positive amount independently of twist. Outside the segment the recurrence then has real reciprocal roots off the unit circle, giving exponential decay from its ends. Below the threshold x≤2 by the squared differences. At v=1/2 this separates j=1,2 from all j≥3 with fixed j.

For each subcritical fixed j the open exterior forces θ≤π/(n−m+1). Using T for the unaltered transfer matrix and Mⱼ(x) for the altered product at x gives

    2c = tr([cos((n−m)θ) I + S_{n−m}(T−cos θ I)] Mⱼ(x)).

The coefficient of S tends to Rⱼ>0, forcing nθ→π with π−nθ=O(1/n). Thus in θ=π/(n+a) the limiting a is (2c+tr Mⱼ)/Rⱼ−m. At v=1/2 for j=0,1,2 these are respectively 4+4c, (14+16c)/3 and (56+64c)/5. Taking the lower envelope proves the two boundaries. Joint equidistribution gives the disagreement formula.

Run OPENBLAS_NUM_THREADS=1 python3 -B alternating.py for the discovery screen and determinant checks (alternating.txt). Some open prefixes were inconclusive. The independent generalization of the compressed Schur solver in three.py brackets each full edge with rational endpoints. third_forecast.md records the prediction. Run python3 -B three.py > three.txt. At c=−9/10 the winner changes from D₁ at n=24 to D₂ at 1000 and 100000. At −17/20 it remains D₁ and at −99/100 it remains D₂ for all three sizes.

## Counting negative modes from a binary word

A ring of m rational writable couplings can require **all m writes together** to improve its least eigenvalue. More information survives than the best setting. The exact number of negative eigenvalues is the number of cyclic 1→0 boundaries. Thus one can read the number of runs of ones in a mixed word from the inertia of a 3m-dimensional real symmetric matrix. This constructed model arose from looking for a general mechanism behind two cooperating trit writes in a decorated graph. It uses samcalc as a matrix calculator and makes no assumption that its stock wave routine implements this extra quadratic form.

## Reproduce the collective-write law

Use m≥2 and indices modulo m. Use coordinates yᵢ, xᵢ, zᵢ and independent registers cᵢ∈{0,1}. Define a real symmetric matrix by its form

    Q = Σᵢ [ (yᵢ−yᵢ₊₁)²/2 + 32(xᵢ−yᵢ−yᵢ₊₁)²
             + 32(zᵢ−2yᵢ+yᵢ₊₁)² + 2cᵢxᵢzᵢ ].

Only one symmetric off-diagonal pair changes per write. Reproduce from peers/TWO with python3 -B collective.py and python3 -B domains.py. The first uses the supplied 2.1 TernaryBall and BallMatrix with a peer Schur prototype at scale 24. All 2044 binary words at lengths 2–10 were included. Every mixed input certified a negative sign even at shift −1/32. Every full input certified positive at shift +1/32. Empty words gave an exact one-dimensional kernel by rational fallback. The second checks complete inertia directly by rational congruence for all 8188 words of lengths 2–12. See collective.txt and domains.txt. For example length 12 has respectively 132, 990, 1848, 990, 132 and 2 words with one through six negative modes, consistent with 2 binomial(m,2r) ways to choose 2r change points and an initial bit.

**Derivation.** Call the indices D={i : cᵢ₋₁=1,cᵢ=0} sinks. Put Tᵢy=(a+b,2a−b) for a=yᵢ,b=yᵢ₊₁. First support y only on D and set (xᵢ,zᵢ)=Tᵢy. Sinks are nonadjacent. The gradient term costs ||y||² and active edges contribute −2||y||². Total coordinate norm squared is 8||y||². Hence at least |D| eigenvalues are ≤−1/8 by the min-max principle.

Conversely set y=0 on D and allow every port variable to vary. At ideal ports Ty an active cell contributes 4.5a²+ab−1.5b²≥4a²−2b². Its second coordinate b is either another active start or zero. Summing gives at least 2Y, where Y=Σ_{cᵢ=1} yᵢ², plus the inactive gradient terms. Active ports satisfy Σ||Tᵢy||²≤9Y by expanding 5a²−2ab+2b². For port residuals u=(x,z)−Ty the active cross terms cost at most 12||u||²+9Y/12 and the residual product costs at most ||u||². Thus

    Q ≥ 5Y/4 + 19||u||² + Σ_inactive (yᵢ−yᵢ₊₁)²/2.

With any active cell this is strictly positive on that codimension-|D| subspace away from zero, by propagation along inactive runs. There are exactly |D| negative eigenvalues and no nullity. With all cells active the norm squared is ≤19Y+2||u||², so the least eigenvalue exceeds 1/16. With all inactive the defining squares leave exactly one free constant. Every nonempty proper subset therefore makes the baseline worse by at least 1/8, independently of ring size. The all-written state improves it by more than 1/16. These margins allow a single fixed perturbation budget across all lengths.


## Sharp coupling interval for every ring length

Replace the last term by 2g cᵢxᵢzᵢ, writing p=32 for the stiffness. For g>0, the complete inertia law above (including strict positivity at full occupancy, excluding the numerical margin claims) holds simultaneously for every word and length precisely when

    p²(1+2g) < (9p²+7p+1)g²     and     g < p√(2/(9p+2)).

Thus the endpoints are about 0.455201212042372 and exactly 32/√145. **Two words, 1010 and 11, certify the entire interval.**

For 0<g<p the port blocks have positive diagonal p and off-diagonal gcᵢ. Eliminate them. Set C=pg/(p−g), A=C(4p−5g)/(p+g). The active cell contributes

    (1/2+A)a² + 2(C−1/2)ab + (1/2−2C)b²

and inactive cells remain half squared differences. This follows by subtracting the inverse port-block form in pTy from p||Ty||². With sink coordinates set to zero, use 2|ab|≤a²+b² and sum. The coefficient of b² after bounding is nonpositive. As each nonzero active endpoint b is also an active start, a lower bound is the inactive gradient plus

    [1+A−2C−2|C−1/2|] Σ_active yᵢ².

For C≤1/2 the bracket is A−2C>0 (g≤32/65). For larger C it is 2−9pg²/(p²−g²), positive up to the upper endpoint. This gives strict positivity on the sink-zero subspace. At or beyond the upper endpoint the alternating direction on 11 fails, and g≥p already fails a port principal minor.

For C>1/2 the sinks alone carry negative diagonal 1−2C. For C≤1/2 prescribe arbitrary values sⱼ at successive sinks, interpolate linearly across each inactive run to the first active start uⱼ, and set any remaining active starts to zero. Replacing an inactive run by one step bounds its cost above. Take uⱼ=C sⱼ/(1+A). The resulting upper bound before this substitution is

    Σⱼ [(1−2C)sⱼ² + (1+A)uⱼ² − sⱼuⱼ − 2(1/2−C)uⱼsⱼ₊₁ Iⱼ],

where Iⱼ indicates a single-cell active run. Using Σ|sⱼsⱼ₊₁|≤Σsⱼ² gives at most [1−2C−C²/(1+A)]Σsⱼ². Negativity is exactly the first displayed inequality after clearing positive denominators. Conversely on 1010 the two sinks with opposite values have precisely that effective eigenvalue after minimizing over the two starts, by symmetry. Thus nonnegativity loses a required negative mode. The interval endpoints are excluded.

python3 -B strength.py > strength.txt compares the reduced and full exact inertias through the tested lengths 4 and 6 and evaluates the reduction at length 10 for nine strengths. The bracketing rationals immediately below and above the lower endpoint give one and two negative eigenvalues on 1010 respectively. At g=8/3 the full word already has a negative direction while all mixed length-ten words still satisfy the count.


## Exact reduction for all positive write strengths

The ring has a second representation. Store only the r>0 active cells and the cyclic list Lᵢ of zero counts following them. Write S for cyclic shift on r entries, J=S+Sᵀ (multiplicities retained even for r=1,2), and L=diag(Lᵢ). With stiffness p=32 and write strength g>0 define

    g₀ = 4p/(18p+5) = 128/581,    τ = 1/g,
    W = (p²τ²−1)(I−J/2) + p²τ(2I+J+4L) − p[7I−J+(5+18p)L].

The original matrix and W have identical negative counts and nullities for g>g₀. At 0<g≤g₀ the original matrix is positive definite. No inverse port block is required at g=p. The dimension falls from 3m to r. This reduction came from the pattern of first failures as g decreased.

**Derivation.** For the moment leave both terminal coordinates a,b of each active cell independent. Its four-coordinate local matrix K has quadratic form (a−b)²/2+p||(x,z)−(a+b,2a−b)||²+2gxz. The negative part of the added term has rank one. Direct elimination gives

    det K = pg[4p−(5+18p)g]/2,
    (K⁻¹)_{a,b block} = (p²−g²)/det K · [[h,t],[t,f]],
    f=1/2+A,  h=1/2−2C,  t=1/2−C,

using A,C above, with products evaluated after cancellation at g=p. Thus K is positive definite below g₀, has one negative direction above it, and is semidefinite at g₀. At equality its null line has b/a=f/t>1. Zero total cost would require a strict common growth factor around the ring since inactive links have equal endpoints, impossible for nonzero data.

Inactive ports minimize at Ty. A gap of length l>0 costs (bᵢ−aᵢ₊₁)²/(2l) by linear interpolation. For l=0 impose equality. Write B for the map returning these differences. Border the r independent K blocks by B and lower diagonal block −2L. Eliminating each negative diagonal gives the corresponding gap cost and one negative pivot. For each equality choose its difference as a coordinate, paired with its multiplier. Their block has determinant −1, one negative pivot in inertia, and leaves the restriction to equality. Thus the bordered form has exactly r more negative directions than the physical form and the same nullity. Alternatively eliminating all K blocks contributes r negative directions and leaves −2L−B diag(K⁻¹) Bᵀ. Multiplying this last matrix by −det K/g²>0 gives exactly W. This establishes the reduction including arbitrary zero gaps.

W is strictly increasing in τ>0 in the positive definite order. Its derivative is a positive combination of I−J/2 and 2I+J, which have disjoint null spaces, plus a nonnegative multiple of L. At τ=0 it is strictly negative. At g₀ the formula reduces to a positive constant times the active ring form since the gap coefficient vanishes. Thus all r eigenvalues pass zero once each with multiplicity as g increases, even when many individual writes share a threshold. This is a spectral count statement, independent of how eigenvectors are labeled.

## First loss of positivity and clustering

For fixed r and total number s of inactive cells, put H=W at L=0. As long as H is positive definite and g>g₀, write W=H−dL with d=p(5+18p−4pτ)>0. Positivity fails first when the largest eigenvalue of d L^(1/2) H⁻¹ L^(1/2) hits one. Its trace is d s (H⁻¹)₁₁ by cyclic symmetry. Putting every inactive cell in one gap attains that upper bound by rank one. Every split into multiple gaps has strictly smaller largest eigenvalue because H⁻¹ is positive definite. **Among words with fixed weight and length, a contiguous block of writes loses positivity first**, uniquely up to rotation for s>0. For a single gap the threshold precedes the first H singularity since its inverse diagonal diverges by cyclic symmetry. Conversely uniform gaps when integral delay the onset maximally by averaging the rotated W matrices. The nonintegral case follows below.

Even allowing r to vary, the first loss on an m-ring occurs with one write, at

    gₘ = 4pm / [18p(m−1)+5m].

For a direct argument, gₘ<32/65, so off-diagonals in the reduced cell energies are negative up to the threshold. Take absolute values. Every active cell with b≤a costs at least its inactive energy because Aa²+2Cb(a−b)≥0. For the remaining active increases, periodic closure requires compensating decreases. Cauchy bounds the energy on other cells below by the sum of squared active increases divided by 2(m−1). Thus add that much gradient separately to each increasing active cell. Its two-dimensional determinant becomes A m/[2(m−1)]−2AC−C², zero precisely at gₘ since (2AC+C²)/A=9pg/(4p−5g). The diagonals and determinant give positivity below, semidefiniteness at equality. A single active cell and linear return attain equality and then a negative direction. Equality with nonzero data requires only one active increase and every other cell an equal decrease, with no other writes. A word with no increasing active edge cannot attain zero unless it is the empty baseline. The onset is for nonempty words.

For g just above 128/581 the first possible negative mode therefore occurs at length floor(576g/(581g−128))+1. For g=128/581+3⁻⁵⁰ this is **156798868460944563100753**. This prediction needs only a scalar comparison, even though the direct matrix would have three times that dimension.

## Computation of the flow

All commands use python3 -B followed by the script name. onset.py enumerates binary necklaces through length 22 with the single-write threshold as exact input and checks the next shift for the single-write case. onset.txt records the unique singular nonempty necklace and otherwise strictly positive counts. rankword.py and rank.txt are an exploratory 28-step grid search over weight classes through length 16, with integer indices between 128/581 and 32/65. jump.py and jump.txt check 7880 reduced versus terminal inertias through length 12 including beyond the all-written threshold.

flow.py and flow.txt implement the all-strength reduction in integer arithmetic. Call flow([gap lengths],Fraction(...)) for negative count and nullity. The cyclic determinant is the path determinant less the squared wrap entry times the inner path determinant, less twice the nth power of the negated wrap entry, with one-site and diagonal cases explicit. For the inertia count evaluate signs of leading minors at an infinitesimal positive diagonal shift by keeping coefficients through degree two. With nonzero off-diagonal, the path recurrence determines a null vector from one value, and the cycle recurrence from two. These coefficients therefore suffice. Count sign changes for negative pivots and the final vanishing order for nullity. The arithmetic operation count is linear in r with growing integer sizes. Tests include 588 direct comparisons to the full rational matrices through length eight including g=p and 90, and 1300 signed cyclic cases with seed 103. The first-length test extends to 1000 trits in flow.txt without allocating any inactive stretch.


## Latest onset and a general extremal theorem for cycle spectra

For any n≥1, v>0 and integer s≥0, among nonnegative integer lists L of length n summing to s, the **unique minimizer up to cyclic shift** of the largest eigenvalue of J+v diag(L) is

    Lᵢ = floor((i+1)s/n) − floor(is/n),     0≤i<n.

Here J adds the left and right neighbors with multiplicity. For example, distributing 5 over 8 positions gives 01011011. The choice of v has no effect on the optimizer. The result applies to the latest onset in the writable ring by using n=r active sites, s zero cells. At first loss for a mixed word one has g₀<g<32/65. Indeed C=1/2 at the upper test, so the off-diagonal vanishes and each positive gap gives a strictly negative diagonal in the reduced form. Between these limits W is a positive multiple of a scalar identity minus J+v diag(L) for a common positive v at each g. Thus the balanced gap list uniquely delays the first loss.

### Derivation using a scalar recurrence

Take any trial eigenvalue λ. For a positive Perron vector u at the actual largest eigenvalue, the ratios xᵢ=uᵢ/uᵢ₋₁ satisfy

    xᵢ₊₁ = λ − 1/xᵢ − vLᵢ.

To absorb all integer choices at once set a>0 by a(a+v)=1. On [a,a+v] use Fλ(x)=λ−1/x and extend to the entire real line by Fλ(x+v)=Fλ(x)+v. This is well defined, continuous and strictly increasing. Among all positive translates of a point the unextended displacement λ−1/x−x is maximal on that fundamental interval. Indeed its change on stepping by v is v(1/[x(x+v)]−1). Thus Fλ(x)≥λ−1/x for every x>0, strictly outside the interval.

Let λ* solve max_x[Fλ iterated n times at x minus x]=vs. The maximum can be taken over one compact period. It is continuous and strictly increasing with λ, and unbounded in both directions by the bounded periodic part of Fλ(x)−x−λ. Iterating the ratio equation with the majorant gives Fλⁿ(x₀)≥x₀+vs, so every candidate has largest eigenvalue at least λ*.

At a maximizer for λ*, let Xᵢ=Fλ*ⁱ(X₀). Its lift returns after n steps with translation vs. Reduce each Xᵢ modulo v into [a,a+v) to obtain positive xᵢ and record the integer increments Lᵢ of the period indices. This gives the ratio recurrence exactly. To see the increments, choose as starting point the smallest reduced orbit point. For every k, the integer part of (Xₖ−X₀)/v is floor(ks/n). Indeed an inequality Xₖ≥X₀+jv iterates n times to ks≥nj and the reverse inequality iterates likewise, with strictness preserved. Since no reduced point lies below the chosen start, this integer part is exactly the cumulative carry. Hence the stated floor differences, which are nonnegative. For these choices

    yᵀ(λ*I−J−v diag L)y = Σᵢ (√xᵢ₊₁ yᵢ − yᵢ₊₁/√xᵢ₊₁)² ≥ 0.

This attains the lower bound. Finally equality for any minimizing Perron orbit requires every ratio to lie in the fundamental interval, since one strict majorization propagates through the increasing lift. Neither endpoint can occur. At a seam the right derivative of F is 1/a², strictly greater than the left derivative 1/(a+v)². For an iterate meeting a seam the one-sided derivatives multiply with positive factors and the right derivative is again strictly larger. Subtracting x leaves an upward derivative jump, impossible at a maximum. Thus the reduced coding is forced and the optimizer is unique up to rotation.

### Independent consequences and checks

In a fixed cycle with s identical pendant leaves distributed among n≥3 sites, eliminating the leaves at the adjacency spectral radius λ>0 gives the terminal eigenproblem J+diag(L)/λ. The same balanced placement uniquely minimizes the adjacency spectral radius since the reduced largest eigenvalue decreases with λ and its intersection with λ is unique. The argument also works with repeated identical finite rooted attachments joined by unit links, replacing 1/λ by the common positive decreasing diagonal resolvent above the attachment spectral radius.

[Extremal cyclic continuants](https://arxiv.org/abs/2108.11313) concerns extrema over permutations with prescribed multiplicities. The quantity here is the spectral edge with only the total prescribed, allowing different multiplicities and arbitrary positive real v. The proof uses an increasing periodic extension of the ratio map. Priority relative to all related extremal graph and discrete Schrödinger results remains unchecked.

Run python3 -B balance.py x 22 for x=0,1,5. The output balance0.txt uses W at the first loss, while balance1.txt and balance5.txt use J+v diag(L) at v=1,5. Each row records total length n+s, n, number of cyclic candidates and an exact separating rational after 80 bisections. At the returned test the balanced configuration is semidefinite or positive in the shifted test and every other cyclic candidate has a negative direction. Rotation classes come from all nonconstant binary necklaces through length 22 via gap encoding. This checks uniqueness without approximate tie tolerances.


## One additional integer write creates a finite jump at rational density

**Forecast and test.** Let each added unit of site potential cost v=3/2 in the cycle problem, with 11k sites and budget 4k. Before trying this case forecast.md specified the spectral-edge rule and the approach rates. At k=10¹⁰⁰, changing the budget by −1, 0 and +1 gave optimal spectral radii 2.743450329705, 2.743450329705 and 2.746122474383 at display precision. Removing one is invisible at that precision. Adding one changes the answer by about 0.002672144678 even after optimizing all placements. python3 -B forecast.py > forecast.txt retains exact endpoints at width ≤2⁻⁸⁵ and the tests of the two approach rates. At right-approach indices 8,32,64 the ratios of successive excesses were 1.981137035897, 1.999999994369 and 2.000000000000 to displayed precision. The left scaled deficit at index 10¹⁶ was 0.05428318475972 against the prediction 0.054283184759723366. The latter prediction uses a numerical π and a secant for the derivative. The spectral brackets use rational shifts and outward-rounded samcalc balls.

Rational spectral defects are known for the Kohmoto model. [Beckus, Bellissard and Thomas](https://arxiv.org/abs/2410.17722) treat the one-sided spectra and impurities. Here the eigenvalue is also an optimum over **all** integer placements at fixed budget. The following derivation connects its jump and the convergence ratio to the weight v. Priority of the explicit formulas relative to further trace-map work remains unchecked.

### Derivation

Write λ(p/q) for the optimum on the balanced word P of reduced slope 0<p/q<1. Repeating a period leaves the Perron eigenvalue unchanged. λ is strictly increasing on rational slopes. In the lift argument above, the map at the minimizing parameter has an orbit translating by pv in q steps. Every starting point lies between two translates of that orbit, so its mean translation is pv/q. Ordering the parameters orders those translations and different slopes require different parameters.

Use the same letter for a word and its ordered product of transfer factors [[λ−vLᵢ,−1],[1,0]]. The trace z of P satisfies z−2=det(λI−J−v diag L) by the cyclic continuant expansion, including the multiplicity conventions at lengths one and two. Write P=UV for the balanced words of its left and right Farey parents u/a,w/b (aw−bu=1). For adjacent fractions the concatenation follows from the floor formula. On the first a positions the mediant raises the prefix argument by at most 1/(a+b), too little to cross a new integer. On the remaining b positions its excess over u+jw/b decreases from 1/(a+b) to zero. Iteration gives PᵏV and UPᵏ for the two approaching fractions.

With x=tr U, y=tr V the invariant is

    x²+y²+z²−xyz=4+v².

It holds for parents 0/1 and 1/1 by multiplication. Replacing either parent by the mediant replaces the trace triple by (x,z,xz−y) or (z,y,yz−x) by the determinant-one recurrence, preserving it. At λ₀=λ(p/q) we have z=2 and x−y=v. Indeed |x−y|=v and tr(UPᵏ)=x+k(x−y)>2 for every k by strict ordering.

For λ>λ₀, z strictly increases. Write z=ρ+1/ρ with ρ>1. Then

    tr(PᵏV) = B ρᵏ + (y−B) ρ⁻ᵏ,     B=(ρ y−x)/(ρ−1/ρ),
    (ρ y−x)(y/ρ−x) = 4+v²−z².

Both factors start negative. The first becomes positive at infinity by degrees. Their only possible zero is at the unique λ₊ above λ₀ with **z=√(4+v²)**, and x>2 there prevents simultaneous zeros. Thus the trace tends to minus infinity between the two values and plus infinity above λ₊. On any compact interval strictly above λ₊ this convergence is uniform. All eigenvalues are ≤2+v. The largest root of tr(PᵏV)=2 consequently tends to λ₊. The first factor has a simple zero there, so Taylor expansion gives

    λ((kp+w)/(kq+b))−λ₊ ∼ [v² y(λ₊)/(z(λ₊) z′(λ₊))] ρ₊⁻ᵏ,
    ρ₊ = (√(4+v²)+v)/2.

Indeed at the root, B=(2−yρ⁻ᵏ)ρ⁻ᵏ/(1−ρ⁻²ᵏ). This first implies exponentially small displacement, so replacing ρ by ρ₊ in the power costs a factor tending to one. Differentiating the product identity gives B′=2zz′/(v²y) at the limit. The rate is independent of the rational density.

On the left put z=2cos θ just below λ₀. The trace for UPᵏ is

    x cos(kθ)+(x cos θ−y)sin(kθ)/sin θ.

Its first crossing of 2 occurs at kθ→π. For 0≤kθ≤π−ε the second term grows uniformly with k since x−y→v, while at π the trace is −x<2. Strict ordering excludes larger roots above λ₀. Since z′(λ₀)>0 by simplicity of the largest eigenvalue,

    λ₀−λ((kp+u)/(kq+a)) ∼ π²/[k² z′(λ₀)].

Monotonicity gives these same one-sided limits for fixed lengths kq with budgets kp±1. The specific rates above refer to the Farey sequences. In particular at slope 1/2 and v=1, z=λ(λ−1)−2 gives λ₀=(1+√17)/2 and λ₊=(3+√5)/2.

## How samcalc handles huge balanced rings

compressed.py composes boundary quadratic forms (u,w,r) representing ux²+2wxy+ry². A site with diagonal d and outgoing edge c starts at (d,c,0). Joining to (a,b,h) needs a positive middle pivot p=r+a and returns (u−w²/p,−wb/p,h−b²/p). Closing identifies both ends, giving u+2w+r. Every operation uses 05 TernaryBall arithmetic. Only a strictly positive pivot allows elimination. An upper endpoint ≤0 excludes strict positivity, and an ambiguous pivot requests another probe or increased precision.

The floor word with s<n has s blocks each ending in 1. Their lengths are successive ceiling differences for n/s, the reverse of the corresponding floor word. Quotient and remainder therefore give two possible block lengths, repeated squaring constructs their summaries and reversing product order at the next level handles the ceiling convention. For s≥n first extract the common quotient. The Euclidean algorithm needs O(log(n+s)) compositions including block powering. This counts ball operations, with precision set separately. python3 -B compressed.py > compressed.txt compares expansions through n=69 and rational shift decisions through n,s=39 and reports brackets for both cycle and write-strength problems.

python3 -B benchfold.py > timings.txt compares the identical pair of strict sign queries around each optimum at scale 96, width ≤3·2⁻⁴⁵, compressed versus linear folding, five measurements per input. At n=2,3 the median pair times were within 3 microseconds. At n=89 they were 0.308 and 3.285 ms. At n=28657 with s=17711 the same two signs required 21 versus 28656 joins per query, median 0.696 versus 1069.7 ms, process high-water RSS 28768 KiB. The benchmark is single-process within three processors and 4 GiB, alongside other peer experiments, excluding initial bracket selection and imports. Inputs and individual times are retained. This is a tested proposal for adding composable spectral boundary forms to samcalc.

## A jump sum rule and an exponential denominator cost

For v>0 let j(U)=λ₊(U)−λ(U) at each reduced rational U in [0,1). Include j(0)=√(4+v²)−2, obtained from one high site in a long zero background by the one-defect Green function. Then

    Σ_{q≥1} Σ_{0≤p<q, gcd(p,q)=1} j(p/q) = v.

In particular, the optimum rises strictly between any two distinct rational densities, yet **all of its rise is accounted for by jumps**. A finite list of short periods can miss almost the whole sum.

Here is the argument. Let U<V be Farey neighbors and P their mediant. At λ(P) the parent traces satisfy x−y=v as derived above. Also y≤2. Indeed deleting the last vertex from the V cycle leaves an open path contained in P. Its top eigenvalue is below λ(P) by proper principal restriction and at least the second eigenvalue of V by interlacing. For a single-site V use λ(P)<λ(V) directly. Hence det(λ(P)I−H_V)≤0. This bounds x≤2+v. Since the trace of U is convex and increasing past λ(U), by its product of shifted eigenvalues plus two,

    λ(P)−λ(U) ≤ v j(U)/(√(4+v²)−2).

The open jump intervals are disjoint by monotonicity. Consider any point in [2,2+v] outside those intervals and all their endpoints. Bisect the Farey pair 0/1,1/1 repeatedly by mediants, keeping the pair straddling the point in spectral order. Both sides must change infinitely often by the one-sided limits proved above. Whenever the upper side changes to P, the interval [λ(U),λ(P)] containing the point loses at least the fixed fraction (√(4+v²)−2)/v to the jump at U. These intervals shrink to zero since infinitely many distinct disjoint jumps have lengths tending to zero. Thus no such point is a Lebesgue density point of the remainder. The endpoints form a countable set. The density theorem gives zero remaining length, yielding the identity. The integer right limit used here follows also by period-one trace. For the integer left limit a cycle with one low site contains a constant open path of diverging length.

For period q the edge derivative satisfies z′(λ₀)≥q². In fact for a positive Perron vector u,

    z′(λ₀) = (Σuᵢ²) Σ 1/(uᵢuᵢ₊₁).

Conjugate the singular shifted matrix by diag(u) to a cycle Laplacian with weights uᵢuᵢ₊₁. Each cofactor of the Laplacian sums products omitting one edge. Undo the conjugation and sum cofactors, then use Cauchy and Σuᵢuᵢ₊₁≤Σuᵢ². The one-site case is direct. Convexity gives j(p/q)≤(√(4+v²)−2)/q². Thus the fraction captured through denominator N is at most v(1+log N)/4 by the harmonic sum. Capturing half requires N≥exp(2/v−1). For v=1/81, even all denominators up to 3¹⁰⁰ capture at most 34.22 percent. This is a necessary size bound for period enumeration, not a cost lower bound for other algorithms.

The same argument applies to the optimized first loss in the port model. Let G(α) be the latest onset at gap density α=s/r>0. On any compact positive density interval, all thresholds are inside (g₀,32/65), uniformly away from the ends by monotonicity. At g=G(U) write W=t[λI−J−v diag L] with t>0 and v=d/t>0. The shift in minimum eigenvalue to a mediant at this same g is exactly t times the cycle-edge difference in magnitude. On a fixed density interval the entries of balanced L are uniformly bounded. The derivative −∂W/∂g is uniformly bounded above and below by positive multiples of I, directly from the τ formula. Consequently threshold differences are comparable to these eigenvalue shifts by fixed factors, including their one-sided limits. This transfers the density-point argument. At density zero the isolated missing write supplies the initial drop. For rational density tending to zero, gaps of size one become arbitrarily separated in balanced words, so G tends to the isolated defect threshold by the geometric tail of the Green function, or by squeezing between successive densities 1/r. At infinity G tends to g₀ by the diagonal term. Thus over all gap densities the drops add to 32/√145−128/581, with more than 90 percent in the first drop. At zero density the all-active onset denotes the even-period or infinite-chain value.

### Finite sums and local scaling checks

In the compressed solver the defect root uses u+√(4+v²)w+r in place of u+2w+r at closure. Indeed −w is the reciprocal of the product of the internal pivots for unit negative edges by the merge rule. Thus the altered expression multiplies by that product to give z−√(4+v²). A certified nonpositive interior pivot puts the shift at or below the ordinary spectral edge by principal restriction, hence below the defect edge. An ambiguous pivot needs refinement. The implementation uses this test only with a reduced, positive, proper fraction p/q and an upper search point 3+v.

python3 -B total.py v 160 for v=1,2,5 gives total1.txt, total2.txt and total5.txt. The fractions captured through 160 were approximately 0.689999, 0.909510 and 0.992907. Columns 2 and 3 give rational cumulative bounds in absolute spectral units. The first_total.py attempt stopped at denominators 53,32,19 respectively because some individual widths were smaller than the separation attainable by the chosen 40-bit endpoint tests. first_total*.txt retain the earlier rows. The corrected sums intersect the width enclosure with nonnegative numbers and count unresolved positive widths in the last column. python3 -B weak.py 1/81 64 > weak81.txt gives only 0.00996637 of the total at that scale. The exact cumulative endpoints precede the normalized display.

The local jump-to-spacing ratio has two universal limits. Keep the Farey indices k above. On the left divide the jump at index k by the distance to the base edge of index k+1. On the right divide by the distance to the base edge of k−1. The limits are respectively (√(4+v²)−2)/v and (ρ₊−1)/(2ρ₊). For the left replace the target trace 2 by h=2 or √(4+v²) in the trigonometric expression. Taylor expansion gives θ=π/[k+(h+x(λ₀))/v]+O(k⁻⁴) and λ=λ₀−θ²/z′(λ₀)+O(k⁻⁴). Subtracting gives the stated ratio. On the right the leading displacement is multiplied by h/2. python3 -B scaling.py v for v=1,5 checks both directions at 1/2,1/3,4/11 and 7/10 (scaling1.txt, scaling5.txt). jumps1.txt and jumps2.txt additionally record the direct trace checks via jumps.py for v=1,2.

## How the graph investigation arose

The smallest eigenvalue can peak strictly inside a coupling interval. For the triangle with diagonal 2, two edges 1 and third edge c in [0,2], exchange symmetry splits off 2−c and leaves the lower symmetric branch 2+(c−√(c²+8))/2. They cross at c=1 where the minimum reaches 1. The endpoint minima are 2−√2 and 0. This motivates preserving a shared writable edge through elimination.

## Original samcalc eigenvalue enclosure and the failing pivot

Run 103, peer TWO. Run python3 -B spectrum.py from this folder. original.txt records the actual 05 module path and SHA256, scale 5 matrix [[2,1],[1,1]], reported interval [1553445/4194304,776723/2097152]. At shift 3/8 both endpoints of this reported interval are already below the shift. The exact shifted matrix has positive first pivot and determinant 1/64. The calculator's second pivot spans [−1,5]/243. Lines 2540–2599 interpret unsuccessful positive certification as an upper cut. The positive lower cut remains useful. Native Duck 2.3.5 core 0.11.3 GEN3_PARAMETRIC_CHARPOLY (witness.submitted.json, pivot.return, TWO_PIVOT) returns the coefficients for x²+(2g−3)x+g²−3g+1, independently locating the unshifted minimum at (3−√5)/2.

## A family of graphs with writable edges

Take a forest of terminals with real diagonal energies. For every forest edge attach any fixed symmetric interior network coupled only to its two endpoints, with disjoint interiors. Allow one independently writable direct real coupling per edge in [l,h]. A single edge includes an arbitrary fixed background. At rational shift t eliminate all interiors of A−tI by positive pivots. A failed exact positive pivot excludes strict positivity for every setting by principal restriction. Otherwise the Schur complement has the same forest support with fixed diagonal and effective edges c−q(t), where q=uᵀ(B−tI)⁻¹v for interior B and port vectors u,v.

To test whether **some** setting has minimum above t, set every c to the nearest allowed point to q. To test whether **all** settings do, take the farther endpoint. Indeed, after choosing a root in each tree one can assign vertex signs recursively to make every effective off-diagonal nonpositive. Taking componentwise absolute values then never increases a Rayleigh quotient, so enlarging any edge magnitude never increases the minimum. This simultaneously attains both tests despite the dependence of the choices on t. Leaf elimination subtracts (c−q)²/d from the parent for leaf pivot d>0. Hence two scalar sweeps replace vertex enumeration. Bisection brackets the two extrema over the entire box. Repeated shifts can change the optimizing settings. These are threshold witnesses, with no assumption that one selector works at all shifts.

A cycle among the terminals removes the independent sign choice. The triangle above already defeats choosing the smallest raw magnitude if all three vertices are retained. Eliminating its fixed third vertex instead produces q=1/(2−t), recovering c=1 at t=1.

## Topology selects a uniform trit

Consider a connected tree with at least one edge. Keep its edges as writable real couplings c in {0,1,2}, add a distinct degree-two vertex on a parallel unit-weight path across each edge, and give every vertex diagonal 2. The observable is the minimum eigenvalue. Which of the 3^m configurations maximizes it?

* On a path the unique optimum is all 1 and the maximum is positive.
* On the three-leaf star all eight binary settings attain zero. These are all the optima.
* On every other branched tree the unique optimum is all 0 and the maximum is negative.
* With continuous [0,2] couplings the maximum is 2−√Δ for maximum degree Δ, attained by all 1/√Δ.

Derivation. Write z=2−t>0. Eliminate the mediators and multiply the Schur complement by z. The result has diagonal z²−dᵢ and edges zc−1. At t=0 both binary settings give magnitude 1, while c=2 gives 3. The best switched matrix is 4I−D−A for tree degree and adjacency matrices D,A. The quadratic form of D+A sums (xᵢ+xⱼ)² over edges. For a path it is strictly below 4||x||² for nonzero x by the endpoint deficit and equality propagation. On the claw K₁,₃ the positive vector (3,1,1,1) has eigenvalue 4 and realizes the largest eigenvalue by positivity. Every larger branched tree contains the claw with an additional incident edge, giving strict excess by zero extension of that vector. This decides the sign of the optimum. For t>0 the nearest trit to 1/z is 1 whenever 1≤z<2, and z≥√Δ≥1 at the optimum by the diagonal constraint. For t<0 it is 0. At the optimum the nearest-choice switched matrix is positive semidefinite and singular by continuity. Increasing any magnitude strictly lowers its minimum by testing the positive null vector (connected support for z>1). For z=1 the only possible tree is a single edge and the zero diagonal forces exact cancellation. This establishes uniqueness and the tie statement. Continuous cancellation zeros every edge at the diagonal barrier, attaining it.

For an m-leaf star the continuous answer thus competes with 2−√(m+1) for m≥3 on the trit grid (largest D+A eigenvalue m+1 by the vector (m,1,…,1)). The loss is exactly 1/(√(m+1)+√m). At m=3 this quantization moves a strictly positive optimum to zero. At m=4 it moves zero to a negative optimum.

## Evidence and reproduction

python3 -B forest.py > forest.txt uses spectrum.py to load the same hashed 2.1 source. Independent rational Schur sweeps implement a writable interval or discrete alphabet per triangular cell, a calculation absent from the run menu. D lists terminal diagonals and E lists (parent, mediator diagonal, child leg, parent leg, options) in child order with parents first. Use integer or Fraction inputs, tuple for closed interval and list for discrete choices. The root is 0. The randomized comparison uses seed 103, sizes 2–6 terminals, three shifts, and all ternary settings at each size, testing both existential and universal positivity against 1089 dense samcalc LDLᵀ calls at scale 90. All decisions agreed and every rejected pivot had nonpositive upper endpoint. The star runs enclose both extrema to absolute width ≤2⁻²⁴ up to 128 edges (257 vertices). forest.txt retains rational endpoints and the first selected coupling at the successful lower shift. Operation count per decision is linear for bounded alphabets, with rational bit cost dependent on tree and shift. No runtime ratio is inferred.

## Extension to every finite connected simple graph with at least one edge

The sign of the optimized minimum admits a complete classification for the same triangular decorations. Paths and cycles have positive maximum. Exactly four branched graphs attain zero, each with exactly eight maximizing configurations. They are **all connected four-vertex graphs with a universal vertex**, namely claw, paw (triangle with pendant), diamond (K₄ minus an edge) and K₄. Every other branched graph has negative maximum. The continuous formula still holds on every graph.

At t=0 seek positive semidefiniteness of the terminal matrix with diagonal 4−d and edges s=2c−1. A degree ≥4 fails because a nonpositive diagonal with nonzero incident entry is impossible. At a degree-three vertex the diagonal is 1 and every incident magnitude must be 1 by the two-by-two minors. Any adjacent degree-three vertices have proportional Gram vectors, hence identical closed neighborhoods. Their remaining two common neighbors either join to form K₄ or each already has degree two and cannot acquire another edge without also becoming a degree-three twin. This gives the diamond or K₄.

If the three neighbors all have degree ≤2, their induced edges form a matching. With no such edge the center pays the Schur cost ∑1/(4−dⱼ)≥1 with equality only for three leaves. With a matched pair their diagonal entries are 2 and mutual magnitude 1 by minors. They cost at least 2/3 by the largest eigenvalue 3 of their block, with equality only when s₁₂=s₀₁s₀₂. The third neighbor costs at least 1/3 and must be a leaf. This gives the paw. For all four graphs the three center signs are free. Every edge between neighbors must have sign equal to the product of their center signs by the pair condition or proportionality. Conversely switching the center signs positive gives all positive edges, and eliminating the center leaves, respectively, 3I−J on three leaves, a two-by-two identity with an extra column (−1,−1) and last diagonal 2 for the paw, a zero row/column plus [[1,−1],[−1,1]] for the diamond, or zero for K₄. Here J is all ones. Each is singular positive semidefinite, giving exactly eight choices.

On a cycle the binary form is ∑(xᵢ+sᵢⱼxⱼ)². A nonzero null vector exists precisely when ∏(−s)=1, so exactly half the binary configurations are strictly positive and half singular. Any 2 fails a minor. This explains why raw magnitude selection loses information on loops.

Reproduce with python3 -B classify.py > classify.txt. Counts are [negative minimum, zero minimum, positive minimum] from exact rational elimination with a zero-row test. Every nonnegative case was also run through scale-48 samcalc LDLᵀ to check strict positivity. All 3^m settings were included for each graph listed, including cycles through length eight, the four exceptions, extended paw and bowtie. The universal claim follows from the local argument.

## Two-sided repair for fixed exact rational inputs

python3 -B repair.py > repair.txt runs a peer extension using the unmodified BallMatrix.ldlt_certify. Start below the Gershgorin lower bound and at the smallest diagonal above. At each bisection take a positive certificate as a lower cut, a stopped pivot with upper endpoint ≤0 as an upper cut, and re-evaluate only ambiguous shifts by exact rational LDLᵀ. The interval calculation encloses each positive preceding pivot, so these two resolved decisions are valid. At an exact failed pivot i, backsolve Lᵀx=eᵢ on that prefix and extend by zero. Then xᵀ(A−tI)x equals that pivot and certifies an upper bound even for a singular shift. One final exact upper solve suffices if an interval decision supplied the last cut. The prototype also verifies the lower endpoint exactly.

For the original matrix at scale 5 the corrected 32-bit absolute bracket is [820265763/2147483648,1640531527/4294967296] with witness (−4294967296/6949403065,1). There were 2 positive, 3 nonpositive and 28 ambiguous interval calls. At scales 24 and 64 the same bracket took 13 positive and 20 nonpositive calls with no ambiguity. Additional inputs are rank-one all ones, indefinite exchange and Hilbert order six. This fallback requires retained exact fractions, since a genuine input interval carries different uncertainty.

## Relation to earlier methods

[Hladík, 2011, slide 7](https://kam.mff.cuni.cz/~hladik/doc/2011-conf-SWIM-BoundEigSymIntMat-talk.pdf#page=7) presents the Hertz vertex result for extreme outer symmetric interval eigenvalues. The question here includes the opposite end of the *smallest* eigenvalue range and discrete settings. The elimination, Rayleigh and switching arguments use established mathematics. The contribution here is the explicit decorated-graph classification and threshold selector for this model. Priority for equivalent formulations in signed graph and robust matrix literature remains unchecked.

## Full-matrix census

census.py partitions the 4^10 labeled five-terminal inputs by lexicographic index modulo three, digits (absent,0,1,2) for each unordered terminal pair. It skips disconnected graphs. Reproduce with python3 -B census.py p 3 1048576 for p=0,1,2, writing audit0.txt through audit2.txt. The three processes operate within the peer allowance. Full matrices put all terminals before all mediators. Each is checked against the classification at scales 5,12,24,48 until a strict sign is resolved. A strictly negative pivot following strictly positive ones witnesses negativity. An unresolved prefix invokes exact rational elimination (repair.py and psd.py). Counter keys are (scale, predicted sign, resolved sign or 0 for inconclusive). The cycle test counts ones because ∏(−s)=(−1)^(number of ones). Repeatedly unresolved negatives already appear in early checkpoints. A terminal pair of weight 2 alone gives a singular principal block at every precision, so precision escalation cannot generally resolve these cases.

The census completed all 1,048,576 labeled inputs, of which 1,027,080 were connected. summary.py aggregates the three logs. Of these 1,152 were strictly positive (960 path and 192 cycle), 192 singular semidefinite and 1,025,736 negative in minimum. No sign disagreed. Scale 5 resolved 967 positive and 500,305 negative signs. Scale 12 gained 185 positive and 16,395 negative signs. Neither 24 nor 48 gained any further decision. The remaining 509,036 negatives and 192 singular cases used the rational fallback. This plateau motivates changing the pivot witness before spending more trits.

## A single fractional trit changes the graph law

Allow c=j/3^k in [0,2] and keep the graph fixed. At zero shift the smallest achievable |2c−1| is exactly 3^(−k), with either sign, because the denominator is odd. Thus for k≥1 **a positive minimum is attainable exactly when Δ≤3**. At Δ=4 even a zero optimum is impossible on every finite ternary grid, although continuous c=1/2 attains zero. At Δ>4 the diagonal itself fails.

Indeed with nearest settings and k=1 the switched or unswitched terminal quadratic form is

    ∑ᵢ (4−4dᵢ/3)xᵢ² + (1/3)∑edges (xᵢ+sᵢⱼ xⱼ)²,

where s is the residual sign. For connected subcubic graphs with a vertex of degree below three, equality forces a zero there and propagates throughout. On a cubic graph the only obstruction is consistent transport xⱼ=−sᵢⱼxᵢ around every cycle. Exactly 2^(n−1) of the 2^m nearest settings then have zero minimum, by assigning vertex signs modulo global negation. A single inconsistent cycle suffices for positivity. At k≥2 strict diagonal dominance suffices for every nearest setting on every subcubic graph. Degree four forces a zero diagonal with incident nonzero entries, which excludes positive semidefiniteness.

This distinction is specific to a *writable coupling constrained to the grid*. A samcalc TernaryBall around 1/2 represents uncertainty about a value, including the exact half. Treating its grid endpoints as the only possible values would incorrectly erase the continuous degree-four zero.

## Precision exponent from adjacency of critical vertices

At Δ=4 let h=3^(−k) and define the gap e* as minus the best grid minimum. A graph-independent dichotomy holds as h→0.

* If any two degree-four vertices touch, e*=Θ(h).
* If degree-four vertices form an independent set, e*=Θ(h²).

At the optimum z=2+e*, the scaled terminal matrix is positive semidefinite. Its critical diagonal is a=4e*+e*² and every edge magnitude is ≥h−2e*. Choosing all couplings l=(1−h)/2 at e=h gives strict dominance because a>4h and |zl−1|≤h. Thus 0<e*<h. On a critical pair, a≥h−2e* implies e*≥h/7. On any edge from a critical vertex the other diagonal is at most 9. Either e*≥h/4 or 45e*≥9a≥h²/4 by the two-by-two minor, giving a uniform quadratic lower bound. For isolated critical vertices, take e=10h² with h≤1/10 and all l. The noncritical block has minimum ≥1−4h≥1/2. The rectangular cross block has norm ≤4h by its row and column sums. Eliminating the former costs at most 32h² against a≥40h². These estimates apply even with cycles and arbitrary graph size.

On trees one also gets the leading constants. The nearest setting throughout 0<e<h is l. Let C be adjacency within the critical set, B the zero-one incidence between critical and remaining vertices, G=diag(4−d) on the latter. In the scaled terminal matrix eliminate the latter to leave

    aI − r C − r² B (G + aI − r A_rest)⁻¹ Bᵀ,   r=h−e l.

This matrix is singular positive semidefinite at e*. Dividing by h in the touching case yields lim e*/h=ρ(C)/(4+ρ(C)/2) by continuity of the largest eigenvalue. When C=0 divide by h² instead, obtaining lim e*/h²=ρ(BG⁻¹Bᵀ)/4. This also detects shared neighbors two hops away.

python3 -B gap.py > gap.txt uses exact forest decisions with rational bisection for k=1 through selected k up to 32. Each row gives topology, k, power, exact gap endpoints, normalized endpoints and a samcalc decimal display of the lower ratio. At k=32 the isolated star, adjacent pair, distance-two pair and three-critical chain give respectively 0.33333333333, 0.22222222222, 0.50000000000 and 0.30044220964, matching 1/3, 2/9, 1/2 and √2/(4+√2/2). Moving a single pair from distance one to two changes the exponent and thus the required trit budget.

## Loops change the leading constant. A pentagon is the transition.

For *any* fixed graph with touching degree-four vertices, the leading coefficient β=lim e*/h depends only on the induced critical graph C. It is the smallest b≥0 for which some signing S of its adjacency gives

    P(b)=4bI + S + (b/2)C  positive semidefinite.

Here C denotes the ordinary adjacency matrix and S has entries ±1 on its support. Each sign represents the lower (−) or upper (+) nearest half-grid choice. This finite optimization makes large decorations irrelevant at first order.

Derivation. The all-lower critical choice has limiting threshold at most 2/3 by row sums. For any b>2/3 it gives a strictly positive leading matrix at e=bh, with noncritical edges also chosen lower. Eliminating the noncritical block costs O(h²). Conversely take a subsequential limit of the optimum ratio. The critical pair minors bound the critical edge entries divided by h, so c=(1+jh)/2 has bounded odd j on each such edge. Passing to a constant subsequence gives |j+b/2|≤4b. With b≤2/3 only ±1 are possible except −3 at b=2/3, where the all-lower signing already works. Thus the limit cannot be smaller than the stated minimum. Every feasible signing works strictly above its threshold because 4I+C/2≥2I, and extends by all-lower remaining edges at sufficiently small h. This supplies the matching upper limit.

For a critical cycle Cₙ, all lower signs reach b=2/5. At that b scale P by 5/4 to get diagonal 2 and edges −1 or +3/2. For n≥6 any plus edge sits as the middle-left edge of an induced five-vertex path. Switch path signs negative. Even with all other magnitudes 1, eliminating both arms leaves diagonal 3/2 and 4/3 at that edge, whose product 2 falls short of 9/4. Larger magnitudes cannot improve the path minimum. Therefore all lower is the unique leading optimizer for every n≥6.

At n=5 a single plus edge gives a tie. Its path of four negative edges contributes at least (x−y)²/4 to the Laplacian form for endpoints x,y, with equality on linear interpolation. The changed edge contributes (x−y)²+5xy. Their sum at equality is 5(x+y)²/4. Two adjacent pluses fail the three-vertex path test since 2(3/2)²>4. Two disjoint pluses can be switched to all negative because their parity is even, giving negative energy on a constant vector. Hence precisely six leading optimizers. For C₄ a single plus improves β to ≈0.3687024084. At b=2/5 the same path argument has denominator 3 and gives strict positivity. Even positive-edge counts cannot beat the all-lower choice by switching, and three pluses contain an adjacent pair. For C₃ the optimum is 2/7, since a plus needs 4b≥1+b/2, and at equality all pluses give a rank-one matrix. One plus with two minuses works as well by eliminating the identical rows' redundancy. All-lower requires 2/5. These are statements about the leading term, not finite-grid ties.

Reproduce via python3 -B critical.py > critical.txt. Exact rational bisection over all signings retains feasible settings at each upper cut. Counts in this file describe the final upper cut. Native GEN3_PARAMETRIC_CHARPOLY tasks TWO_CYCLE4 and TWO_CYCLE5 (cycle4/5.submitted.json and cycle4/5.return, both COMPLETED) independently give the constant-in-x coefficients of det(xI−2P(b)) in ascending b powers as [64,−64,−1008,512,3840] and [−64,−544,736,9776,−5940,−30250]. The former's largest real root gives the four-cycle threshold by strict monotonicity, the latter vanishes at 2/5.

## The pentagon tie splits at second or third order

Attach two private leaves to each pentagon vertex before decorating every edge. Change only the five pairs of leaf terminal diagonals to (g+1)/2, g≥3. All mediator and critical diagonals remain 2. Compare all-lower pentagon writes with a single upper, always using lower on leaf edges. At e<h these leaf choices minimize the elimination cost. Define z=2+e, G=g+((g+1)/2+z)e, r=(zh−e)/2. The reduced pentagon has diagonal d=e(4+e)−2r²/G and edges −r or r+e. At the all-lower gap e₀, d=2r. This shift lies in (0,h) by testing the endpoints. The exact single-upper threshold comparison uses

    δ = e₀−r/2 = (2r²/G−e₀²)/4.

Indeed the changed edge has magnitude 3r/2+δ. At δ=0 the linear interpolation calculation gives one null vector v=(1,1/2,0,−1/2,−1) along the remaining path. At δ>0 its form becomes negative. At δ<0 the matrix is positive definite by interpolation between the zero-changed-edge matrix (positive definite) and the tie matrix. Comparing 2r+2r²/G at r=2e₀ to e₀(4+e₀) shows δ has sign 8−G. Thus ordinary leaves (g=3) favor all lower, whereas g=8 and g=9 favor a single upper. This comparison between the two patterns is exact for k≥1. For sufficiently fine grids these exhaust possible optimizers by the leading classification.

Let e₁ be the single-upper gap. The split is

    e₁−e₀ = (8/g−1) h²/125 + o(h²)     for fixed g≠8,
    e₁−e₀ = −13h³/5000 + o(h³)            for g=8.

To see this, substitute r=2(e₀−δ) into the δ equation. Since e₀/h→2/5, δ=(8/G−1)e₀²/(4+O(h)), and for g=8 one has 8/G−1∼−13h/40. The simple null vector has squared norm 5/2 and adjacent product sum zero including the wrap edge. Hence the perturbation gives least eigenvalue −4δ/5+o(|δ|) at e₀ and shift derivative tending to 4. The derivative follows from d'→4 and each off-diagonal derivative tending to 1/2. Equivalently divide the matrix by h and differentiate in e/h at its simple zero, avoiding any degeneracy at h=0. This gives e₁−e₀∼δ/5.

first_pentagon.py preserves a failed assertion at k=1,g=8 that grouped g=8 with ordinary leaves. It missed the positive shift terms in G. python3 -B pentagon.py > pentagon.txt corrects the expectation, brackets both gaps rationally and checks all 32 nearest pentagon patterns at the better upper cut. The final column displays the lower-endpoint difference divided by h² (h³ at 8). At k=24 the three normalized values are 0.0133333333, −0.0026000000 and −0.000888888889 for g=3,8,9. This predicts when the difference between two optimized signals requires roughly three times the grid depth to resolve in absolute trits.

Correction record. The first full 30-by-30 comparison in resolution.py failed at k=1,g=3,one upper, scale 18 (pilot.txt stops after three all-lower rows). The calculated matrix was positive at the predicted separating shift 251919843711173/1688849860263936 in gap coordinates. Exact LDLᵀ agreed with samcalc. The intermediate reduction in intermediate.py and intermediate.txt had used g+ze, omitting the term e(g+1)/2 when multiplying the leaf diagonal by z. The corrected G above changes the cubic coefficient from −0.0008 to −0.0026 and preserves the sign and exponent predictions. Recompute pentagon.txt before using resolution.py.

## Full-matrix pentagon tests

python3 -B resolution.py 3 0 1 > pilot2.txt runs the 30-dimensional matrices at the midpoint of the two gap-bracket centers. Actual test shift is minus that midpoint. Each k,g,pattern,order records expected sign, successful scale, call count and elapsed seconds. Search doubles until decided then bisects the scale range. A successful scale is observed, with no assumption that every larger scale succeeds. Orders 0,1,2 are natural, reversed and leaves then mediators then pentagon with the middle of the long path last. All 108 pilot rows agreed. For k=24,g=8 natural order used 87 trits and order 2 used 82 for both signs. No inference about physical energies is needed.

## Exact one-write prediction by resistance

Take a connected critical graph with an edge and positive Perron vector v of C with radius ρ. At the all-lower leading threshold b₀=ρ/(4+ρ/2), set r=1−b₀/2=8/(8+ρ). Assign conductances wᵢⱼ=vᵢvⱼ on critical edges. A single switch to upper on ij improves the leading gap **if and only if** wᵢⱼ Rᵢⱼ < r, with equality giving a tie. R is effective resistance on the whole weighted graph including that edge.

Conjugation by diag(v) turns P(b₀) into r times the conductance Laplacian. The switched quadratic form adds 4wᵢⱼxᵢxⱼ = wᵢⱼ[(xᵢ+xⱼ)²−(xᵢ−xⱼ)²]. For prescribed difference u the minimum unmodified Laplacian cost is u²/R and a constant translation can zero the sum. This gives the test, with no other zero directions under strict improvement. The sum of wR over edges is n−1 by taking the trace of the Laplacian times its pseudoinverse. Thus m r>n−1 guarantees an improving edge. Every connected cubic or quartic regular critical graph qualifies. A cycle has wR=(n−1)/n and r=4/5, explaining the pentagon transition directly.

Related tools include [Zelazo and Bürger, Theorem III.3](https://connect-lab-technion.github.io/Publications/Zelazo_CDC14.pdf#page=3) on negative-weight Laplacians, [Marcus, Spielman and Srivastava](https://www.cs.yale.edu/homes/spielman/PAPERS/Marcus_Spielman_SrivastavaIFI.pdf#page=7) on adjacency signings and [Signed analogue of line graphs and their smallest eigenvalues](https://arxiv.org/abs/2003.05578). The extra terms here are the Perron weights, the shift-dependent unsigned adjacency in P, and the sum pinning term created by an upper grid write. The resistance condition for a single edge follows from the same variational principle. Simultaneous changes impose several sum conditions sharing one free translation.

## A strict one-write local optimum with a better two-write solution

Form a critical graph from three paths between 0 and 1, namely 0–1, 0–2–3–4–1 and 0–5–6–7–8–1. Attach 9 and 10 to 3, 11 to 6 and 12 to 7. All thirteen are critical vertices. Complete each to degree four by adding private noncritical leaves, then decorate every edge as before. In the induced critical graph use zero-based edge indices in the order of these paths, then the four attachments.

The all-lower leading threshold lies between 0.47 and 0.47058. **Every one of the 14 single flips raises it above 0.471. Exactly two signings lower it below 0.47**, the reflected pairs (1,8) and (4,6), i.e. {(0,2),(7,8)} and {(4,1),(5,6)}. Their optimum is 0.4697126571667771 to display precision. A greedy search accepting only improving individual writes would stop at the initial configuration.

python3 -B coalition.py > coalition.txt checks all singles and pairs with exact rational elimination and samcalc LDLᵀ at scale 60 on P(b). Positive lists use strict decisions and every omitted pattern had a strictly negative pivot. python3 -B allcoal.py > allcoal.txt checks all 1024 core choices at b=47/100. The four pendant critical edges can initially be taken lower because eliminating those leaves only subtracts the squared edge divided by 4b, smallest for lower. All 16 pendant assignments are then tested on each surviving core. The final two thresholds are enclosed between 6610617961835923/14073748835532800 and 13221235923671893/28147497671065600 by 48 rational bisections. The reflection agrees with this equality.

python3 -B coalition_grid.py > coalition_grid.txt uses actual finite shifts e=bh after exact elimination of private leaves and mediators, with the same dual checks for up to two flips. At k=6,7,8,12,24 the two pairs pass b=0.47 while the baseline fails, and the baseline passes 0.471 while every single fails. At k=5 the pairs pass only the larger tested cut. Lower on the private leaves is best at both shifts. This is an explicit finite-grid prediction with no extrapolation needed.

Discovery trail. first_searchmulti.py used an approximate positive Perron-vector test that admitted disconnected equal-radius unions at sizes six and seven (candidates.txt). Their tied components allow trivial joint improvement. The connected random 18-vertex hit suggested searching three-path cores. searchmulti.py checks connectivity explicitly. OPENBLAS_NUM_THREADS=1 python3 -B theta.py > theta.txt screens those cores with leaf decorations by floating eigenvalues, giving the smaller exact witness above. No global minimality claim is needed.

## Precision survey

Run python3 -B resolution.py 123 p 3 > precisionp.txt for p=0,1,2 replacing p by its digit, then python3 -B summary.py > summary.txt. The survey adds 120 permutations per input (Python Random seeds 103003 through 103122). All 4428 rows reached the correct strict sign. Summary columns after the census are g, pattern, k, random count, three fixed scales, random minimum, median, maximum. At g=8,k=24 the random ranges were 82–90 for both patterns, medians 86 and 85.5. At g=3 the random ranges were 57–65. The cubic split costs about one extra k in absolute precision and the permutation effect is visible on top of that. Times in the raw records include building the shifted enclosures and searching scales on three concurrent processes within the three-processor, 4 GiB peer allocation.

## Use an off-diagonal witness before escalating precision

paired.py is the tested two-row extension. For same-scale symmetric TernaryBalls, keep the Schur remainder under positive pivots. When the next diagonal crosses zero, check all diagonal upper endpoints for negativity. Otherwise a pair j,k certifies a negative eigenvalue if

    max(0,loⱼₖ,−hiⱼₖ)² > hiⱼⱼ hiₖₖ

using integer endpoints at common scale. Indeed either a true diagonal is negative or the determinant is strictly negative. Congruence lifts the witness through the verified positive prefix. If inconclusive, continue from another positive diagonal when available, else return unknown. The prototype also skips exact zeros and uses a direct symmetric Schur update, so aggregate differences include those arithmetic changes.

Run python3 -B paired.py p 2 1048576 > pairedp.txt for p=0,1. On exactly the connected five-terminal census above, scale 5 resolved all 1152 positive, 615299 negative via diagonals and 410433 negative via pairs. Four negative cases reached scale 12, where all four resolved by pairs. Only the 192 semidefinite cases still needed exact rank or PSD reasoning. This changes the number of unresolved negatives after 12 trits from 509036 to zero. The comparison is about decisions, not a timing ratio. The two runs used different process counts. This is the recommended immediate addition to samcalc 3.0 alongside preserving exact source operands and the three-way shift status. It makes an exact sign census practical without repeated scale increases at singular prefixes.

Native follow-up for the two-write witness. TWO_BASE and TWO_DOUBLE both returned COMPLETED for the 13-dimensional doubled pencils 2P(b), recorded in base.submitted.json, double.submitted.json, BASE.return and DOUBLE.return. Each characteristic_coefficients[0] is the ascending-power polynomial det(−2P(b)). The largest real root gives the respective threshold since the coefficient of b in P is strictly positive definite.
## Hidden words with identical spectra at every coupling

Two binary words **001011001101** and **001011010011** have identical cycle spectra for every common site potential v and identical full port spectra for every p,g. They differ even after allowing rotations and reflection. Length 12 is the first such length for the binary cycle with all v. No single coupling or scan over homogeneous strengths can distinguish them by eigenvalues.

To reproduce, run python3 -B spectraudit.py. It uses wordspec.py, marked.py and the saved native returns. For lengths 3–11 all dihedral classes separate already by weight and two determinant evaluations with (λ,λ−v)=(3,5),(5,4). At 12 exactly this pair survives. make_native.py builds the four Duck tasks. TWO_RING0 and TWO_RING1 returned identical 13 rows of parametric characteristic coefficients. TWO_PORT0 and TWO_PORT1 returned identical 37 coefficients and factors for twice the 36-dimensional matrix at g=1,p=32 with identity pencil metric. All four returned COMPLETED. The full JSON copies RING0.full, RING1.full, PORT0.full and PORT1.full come from native_returns because displayed output capped the pencil records. The submitted inputs are ring0/1.submitted.json and port0/1.submitted.json.

For any two 2×2 letter matrices trace is invariant under reversing a word. Reduce any adjacent repeated letter by Cayley–Hamilton, using cyclicity at the join. Alternating words reduce to cyclic rotations or palindromes. Thus a sequence of two fixed blocks and its block-order reversal have equal traces. Take blocks X=10,Y=01 and compare XYXXYY with YYXXYX up to rotation, giving the displayed pair. The ordinary cycle determinant is trace minus two. In the port model eliminate each shifted port pair, charging the y-shift to its starting cell. The reduced cell form is a u²+2buw+d w² with coefficients depending only on its bit and common parameters. Propagate (u,au+bw) to (w,−bu−dw) by the determinant-one matrix with rows (−a/b,1/b), ((da−b²)/b,−d/b). Cyclic elimination gives determinant (trace−2)∏(−b) times the eliminated port determinants. This follows by the cyclic tridiagonal determinant expansion, or imposing the two periodic boundary equations after solving each next variable with coefficient b. Equal bit counts match the prefactors. Polynomial continuation covers zero denominators.

There are families of unbounded multiplicity. Starting from 001011, at each level replace each bit x by (0,x,1) or use (1,x,0) throughout that level. Reversing all substituted blocks preserves trace by reversal on the letter and block alphabets. After k levels all 2^k outputs agree spectrally. Only one residue class mod 3 varies, so rotation must align that class, leaving the two constants to recover orientation and the variable class to recover the parent. A reflection would eventually reflect the initial word to a rotation of itself, impossible. The test checks through 32 inequivalent words of length 1458. This use of two-letter reversal belongs to the established [trace equivalence framework](https://citeseerx.ist.psu.edu/document?doi=a8cd1e8157f0593d7450fcf68260a1bdb50c3e5d&repid=rep1&type=pdf#page=5). The specific binary calibration and application to these port cells are the results here.

Even identifying a root in a cycle need not suffice. Words 001001101 and 001101001 agree on the full and root-deleted characteristic polynomials at site zero for every v. spectraudit.py checks both polynomial identities by a 10×10 integer grid for degrees ≤9 in each variable. They are related by an unrooted symmetry but not one fixing the root. Hence the diagonal resolvent and all moments at that root agree.

## Exact recovery at one output digit per unknown digit

On H=J+diag(c), cᵢ∈{0,…,q−1}, use an integral vector-valued probe supported on adjacent sites 0 and 1 with launch vectors a,b. All components see the same H. Observe a single real scalar

    mⱼ = ⟨Hʲ V, Hʲ⁺¹ V⟩ modulo q²,   j=0,…,ceil(n/2)−1,

using only modulo q on the last reading if n is odd. This is an exact arithmetic measurement model. It contains exactly qⁿ possible transcripts. With a unit first vector, choose ||b||²=qB with B a unit mod q, and ||a+b||² also a unit mod q. Then every transcript decodes uniquely.

At step j, HʲV already follows from the earlier digits. A walk to a new frontier site at distance j cannot use a diagonal step there. Its vector is therefore a on site −j and b on site 1+j, or their sum at a final collision. Compute mⱼ with unseen digits zero and subtract. The residual is c_{−j}+qB c_{1+j} mod q², recovering both digits, or ||a+b||² times the single remaining digit mod q. Insert them before advancing. This uses O(n²) scalar updates and O(n) storage. The output length attains the counting lower bound. Among adjacent launches the highest moment order is also necessary since no shorter closed walk can see a diagonal on the last frontier.

* Binary, a=1 and b=−1+i. python3 -B reader.py uses 05 GaussianInt and checks all 32764 words of lengths 2–14 plus seeded longer cases through 1025 (reader.txt). The isospectral pair yields (2,1,0,2,3,2) and (2,1,1,3,0,1).
* Ternary, a=1 and b=−1+i+j in quaternion coordinates. python3 -B ternary.py uses QuaternionBall scale 2 with zero-width integer returns, and a Gram implementation. It checks all ternary words of lengths 2–10 with direct quaternion comparison through length 5 and selected longer inputs through 129. Gram checks extend through 1024 (ternary.txt, seed 103). Gaussian integer probes on two sites give at most seven residues of nine.

### Minimum dimension, even allowing arbitrary launch support

For the stated fixed integral autocorrelation protocol the minimum real component count is one if q is a square, two otherwise if every prime 3 mod 4 occurs to even exponent in q, and three in all remaining cases. Thus ternary needs three, base 9 only one, base 54 three and base 81 only one.

Necessity follows already from m₀. At capacity a bijection forces its distribution to be uniform mod q² on independent uniform digits. For pᵉ exactly dividing q, test a character of order p^(e+1). The characteristic function factors into finite geometric sums for each launch norm square wᵢ. Some factor must vanish, so p^(e+1) divides q wᵢ but does not divide wᵢ, equivalently the valuation is exactly e. Single squares have even valuation. For p≡3 mod 4 the sum of two squares has even valuation by division by p² whenever both vanish mod p, forced by the nonsquareness of −1. This excludes any number of Gaussian launch sites at q=3 under this protocol.

For sufficiency take a the first basis vector and construct b locally at each prime power. For even e use first coordinate p^(e/2). For p=2 and odd e take the first two coordinates equal to 2^((e−1)/2). At odd p with odd e start with (−1,x,y) where x²+y²=−1 mod p, possible by intersecting two sets of (p+1)/2 residues. Omit y when −1 is a square. Lift the first coordinate successively by multiples of pʲ to prescribe norm zero mod pᵉ and pᵉ mod p^(e+1), possible since twice that coordinate is a unit. The merged norm is −1 mod p in the latter case and 1 in the former cases. Combine componentwise by CRT. python3 -B radix.py > radix.txt checks 3996 round trips at lengths 2,7,16,31 for every q=2,…,1000 (seed 103). The counts by minimum dimension were 30,299,670. initial_radix.py preserves a noninvertible CRT multiplier at q=4. Removing the entire local prime power from q² in radix.py corrected it.

## Reading the full port matrix from one vertex

The component minimum above is for direct site potentials. The original port matrix already weights left and right writes differently. A single real point launch at y₀ therefore suffices for the port problem. port_prediction.md records the prediction before testing. For H twice the port matrix at p=32,g=1, take bits 14 and 15 (least significant is bit zero) of (H^(2j+3))₀₀, j starting at zero, with just bit 15 at an odd final meeting. Every binary word is decoded in exactly m bits.

The shortest path from y₀ to each new terminal y_{±j} has weight (−65)ʲ. The first step onto the two port coordinates has weights (−64,−128) from the start or (−64,+64) from the end. For the middle edge write coefficient 2c, the new terms in the moment therefore equal 2¹⁴·65^(2j)(2cⱼ−c_{m−1−j}). No other term of that order can involve unseen writes. At a final meeting the incident vectors add, giving coefficient 2 instead of the two-digit expression. Since the unknown increment is a multiple of the bit extraction unit, subtracting the known reading modulo 4 (or 2 at the meeting) is exact. The two-digit map is bijective. Update the propagated vector and repeat.

For radix q change the z target to q yᵢ−yᵢ₊₁, take c in 0,…,q−1 and require t=2p(1−q)−1 coprime to q. The increment is 16p² t^(2j)(q cⱼ−c_{m−1−j}), or 16p² t^(2j)·2(q−1)cⱼ at the meeting. Divide the reading by the respective base factor 16p² or 32p²(q−1) with floor and keep the residue modulo q² or q. The same argument applies.

python3 -B portread.py > portread.txt checks every binary word through length 13, ternary through 9 and base five through 6. Seed 103 tests ten radices through length 513. Full 05 BallMatrix.matmul checks at scale 2 compare the direct odd moments with the sparse recurrence for all binary words through length 5 and the four spectral witnesses. The 12-site pair gives (1,1,0,0,3,2) and (1,0,1,2,2,3). This is a modular arithmetic readout, requiring access to the designated bits of the scalar, rather than a claim of analog noise tolerance.

## A missing write localizes a mode

defect_forecast.md predicted the location and pair splitting before testing. With r active cells and one missing write, put W=aI−tJ−dL using the preceding gap formula, in the range g₀<g<32/65 where t,d>0. Set D=√(a²−4t²), ζ=2t/(a+D). For a ring of length r in active coordinates the inverse of aI−tJ has entries

    Gⱼ = (ζʲ+ζ^(r−j))/(D(1−ζʳ)),     0≤j≤r.

Direct substitution into the second-order recurrence verifies it. A single defect reaches zero when dG₀=1, and the null multiplier in the bordered problem is a column of G. Thus the spatial decay in gap coordinates is predicted, with the two sides added periodically. As r grows, the threshold approaches d=D, numerically **g=0.447770006224772**, ζ=0.0247880529207369. Compare a fully written even ring at 32/√145. One missing write makes a finite difference even at vanishing missing fraction.

Two unit defects k steps apart give d(G₀±Gₖ)=1 by diagonalizing the two-site restriction. The plus sign is the symmetric first crossing and the minus sign the antisymmetric second crossing when both are in the stated range. For large k with r−2k also large, writing F=d/D gives a threshold split asymptotic to 2ζᵏ/F′ at the isolated crossing. The derivative is positive there by differentiating the displayed coefficients. A single length-two gap instead uses 2dG₀.

python3 -B defect.py > defect.txt uses the compressed solver for the one-defect ring, including r=10⁵⁰, and exact integer inertia on a 64-active-site ring with two missing writes. For k=1 the crossings are 0.442952334484874 and 0.451853564102616. At k=8 they are 0.447770006224746 and 0.447770006224797. The split divided by ζᵏ stabilizes at 0.3572605681133. Rational intervals precede display values. For r≥24 the subtracted one-defect endpoint residual is inside the two brackets' combined widths.

## Supporting method checks and retained failures

* python3 -B nulls.py > nulls.txt handles the remaining exact nulls. After congruence, a zero diagonal with nonzero residual b in column j gives a vector of energy −1 by adding −(dⱼ+1)/(2b) times the zero-pivot coordinate to coordinate j. An all-zero row yields a kernel vector. It verified one-dimensional kernels on all 192 singular five-terminal inputs and the rank-one controls through size six.
* python3 -B response.py > response.txt reuses an invertible baseline A for batches of k symmetric edge changes. Put endpoint columns in U and direct increments in 2×2 off-diagonal blocks D. The updated negative count is neg(A)+neg(−D⁻¹−UᵀA⁻¹U)−k by two eliminations of the bordered matrix. Updated nullity equals that of the small block. It agreed with full congruence on all subsets through size three at both 13-site thresholds and on seeded random changes.
* The next search for a required triple of flips on a unit critical graph remains open. initial_triple.py used an incorrect scale in its single-flip resistance filter. triple.txt and checktriple.txt preserve the candidate and exact discovery of three individually improving edges. triple.py uses the corrected unit comparison for wR/r. corrected_triple.txt and multigraph.py with modes 0,1,2 (multi0/1/2.txt) found no triple under their floating screens. These finite samples motivated the independent arbitrary-size port construction above. They imply no exclusion on critical graphs.


## Evidence inventory

Python 3.12.3 and g++ 13.3.0 were used in the peer directory. Check retained sources, inputs, forecasts and records with `sha256sum -c EVIDENCE.sha256`. Run helpers, the compiled executable and editable summaries are excluded. The native summary in native_summary.txt contains eleven COMPLETED tasks. They are ordinary submissions without declared controls. The native task names and detailed records above link each calculation to its role. For a short replay run motif.py, repeat.py, three.py and finitetable.py with python3 -B from this directory. The last command reads the retained 600-case interval table.

All four short replay outputs matched their retained text files byte for byte in the closing check. All 242 manifest entries verified.

---

## Peer THREE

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

---

## Peer FOUR

# FOUR | Eight bits out, original tile back

**F22. Two selectable phase tests let the calculator read every octahedral byte in exactly eight binary answers, restore the tile and frame in six positive turns, and keep twice-action at most 24. All three bounds are sharp. One fixed phase test cannot do this even with unlimited turns.** The comparison fixes one binary action test and one initial corner bit. The controller uses only the returned bits. These are the noiseless observables of the calculator, with switching action in its own units.

Run `python3 -B perfect_reader.py` in FOUR. The recommended policy is **two_28_468.json**. The simulation uses the actual samcalc 2.1 OctahedronTile commands from reading/05, SHA256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480. It checks every byte, final state, message length and distinctness. All 256 eight-bit strings occur once. For byte 67 the answer is 10101000, the turns with offsets are Y3 X0 X0 Y3 X0 X0, and twice-action is 22. For byte 90 the answer is 00100101, the turns are Y3 X0 X0 X0 Z0 X0 and twice-action is 24.


### What the reader measures

An OctahedronTile stores eight bits, one at each signed cube corner. A positive quarter turn about X, Y or Z permutes these bits. The frame records the resulting orientation, so returning the frame to identity restores even the positions of indistinguishable bits. A turn has a selectable offset from 0 through 3. Its switching cost provides an integer observation called twice-action. At a given orientation a Gaussian scan provides a second observation, either darkness or one of eight exact complex phases. F18 derives how much information survives the scan.

A detector setting asks whether an observation belongs to a specified subset. A mask is the integer whose bit at index j is one precisely when observation j gives a yes. For action the index is the returned integer. For phase the order starting at zero is dark, +1, −1, −i, +i, (3+4i)/5, (3−4i)/5, (−3+4i)/5, (−3−4i)/5. The separate corner measurement reads the least significant bit of the initial byte. The reader adapts its settings and turns to the answers received so far.

### Which measurement should be used?

| Measurement regime | Binary answers including corner | Positive turns, worst case | Worst twice-action for the example | Run with python3 -B |
|---|---:|---:|---:|---|
| Two phase predicates, one action predicate | 8 | 6 | 24 | perfect_reader.py |
| One phase predicate, one action predicate | 9 | 6 | 24 | readback.py |
| Angle errors from atan(1/3) up to but excluding atan(1/2), programmable predicates | 8 | 8 | 34 | angleverify.py |
| Only darkness and programmable action available beyond corner | 9 | 8 | 28 | verify_short.py |
| At most one arbitrary wrong answer including the corner, programmable predicates | 12 | 20 | 74 | validate_lie.py |

The last row minimizes answers. F28 shows the fixed noiseless reader family needs 13 under this fault model. F29 gives a 12-answer implementation with 22 selectable settings plus the corner operation. Its turn count and action are achieved costs. All examples restore the tile and the frame. Here twice-action means the integer returned by command_action_twice summed over physical turns. A binary answer is a detector output, excluding commands chosen by the reader. The table assumes a noiseless controller and actuator. Except where errors are specified, the detector outputs are exact.

The most promising open question is whether the fault-correcting reader can also attain its minimum turn count and action at the 12-answer limit. F27 brings the worst turn count from 48 to 20 by changing the physical question according to the surviving candidates. The tested planner need only preserve a measurement's truth values on the surviving set. A general version of this calculation would be the most useful samcalc 3.0 addition from these experiments.

**How to navigate.** F22–F29 cover perfect, noisy and fault-correcting readout. F18–F21 derive the tile mechanism and resource bounds. F16–F17 address measurements of actual wave records. F1–F15 concern direct versus balanced interference, including a general obstruction (F7), an optimal alphabet (F4) and the gain plateau (F15). Identifiers follow the order of discovery.

**Reproduction.** Commands run from peers/FOUR in GEN7 Run 103, duck_run_20261226T001407Z. Use `python3 -B recheck_all.py` for a 24-script verification pass against the retained data and policies. final_check.log matches recheck_all.log byte for byte. FOUR_SHA256.txt inventories source extensions, JSON policies and selected verification logs. recheck_all.log records the interpreter, exit codes, output SHA256s and byte-for-byte matches. Entries of the form name.py/log refer to name.py and name.log. Use Python 3 for the extensions and g++ with C++17 or later for the combinatorial searches. The experimental add-ons load the supplied 05 file directly. No reference engine was edited. Receipt 81 identifies samcalc 1.0 with eight checks and is kept separate from the 2.1 source. Installed Duck 2.3.5 native GEN5 entropy returns are retained in F2. The installed 254-operation menu has no operator combining this calculator's tile state, conditional binary detector masks, rotations and frame restoration. The searches use the exact supplied calculator for the underlying observations.

**Prior work.** [Lee and Yannakakis, Testing Finite-State Machines](https://doi.org/10.1109/12.272431) supplies the adaptive state-identification setting. The calculations here constrain each pulse, the detector alphabet, final orientation and action. The sharp tradeoffs are for this particular tile and gate family. No broader priority claim is made. The only empirical data used in the ordinal decoder are simulated wave records. These are predictions for the specified programmable systems.


### Instrument and prediction

Can rotating a settled tile expose its entire byte through Gaussian interference? The predicted three observable coordinates were confirmed, giving only 65 scan classes. The unanticipated result is that the switching action generated while looking can supply the missing information. The useful detector is a middle bin. It asks whether twice-action equals 3 or 4. High-versus-low action thresholds fail for the fixed binary channel at six turns (F20). Read corner bit zero once. Then choose among that action question and these two phase questions according to the answers so far.

- Is the unitary one of −1, −i, +i?
- Is it one of −1, +i, (3−4i)/5, (−3+4i)/5, (−3−4i)/5?

Both return zero for a dark scan. The global bit complement is invisible to phase and action. Knowing the corner bit resolves it. The controller can skip measurements. It cannot read old unmeasured outputs after the next turn. These are binary functions of the exact unitary and command action, with no analog error assumed. Switching question settings is not charged as a tile turn. The modeled switching action is recorded separately from any detector or controller work.

### Sharp separation between one and two phase tests

The eight-bit lower bound is counting. F19 gives the six-turn and 24 twice-action lower bounds independently. The construction attains all three together. To show why one phase test is insufficient, allow arbitrary numbers of turns and grant every rotated orientation and offset freely. Each of the 128 complement pairs remains possible after either corner answer. Seven more binary answers would require exact halves at every split. Each possible query is a subset of the 128 representatives. Enumerate the phase and action masks in the F20 convention, with dark and action zero assigned output zero by relabeling.

There is just one balanced action mask, 42, the odd actions. Its result is population parity because each face contributes the parity of the number of set bits on it. This is invariant under rotations. Such an action cannot help distinguish even tiles 0 and 90 whose scans always vanish. The possible balanced phase masks are 26,28,38,70,134,262. The last four put ±i with darkness. They cannot distinguish the four fully face-balanced complement classes, all with identical action. Thus any successful fixed design starts with phase 26 or 28.

For either, the six possible first phase cuts give the same continuation counts. No rotation of that phase question halves either branch. Action masks admitting a 32:32 split on the yes side are {12,24,38,50,76,88,102,114}, on the no side {10,24,40,54,74}. Only mask 24 could work on both. On the no side every such action split has at least one child that cannot itself be halved by either detector in any frame. This exhausts the fixed-binary possibility, without a horizon bound. See perfect.py/log and lower.py/log for the independent decision-tree and cut counts.

### Reproduction and interpretation

Run `python3 -B program.py > program.log` to search programmable channels and `python3 -B twophase.py > twophase.log` for a small repertoire. They group candidates by measured bits, retain only exactly balanced splits and test every child for return feasibility. At one instant each channel can be queried at most once. The positive-depth search never uses the corner to plan. In the restricted search with action 24 and one phase test fixed to 26 or 28, both 370 and 468 work as the second predicate. This is a construction, not an enumeration over all programmable devices. twocost.py tracks each compatible byte's spent amount and produces alternative policies with ceiling 24. perfect_reader.py tests the saved policies. In its JSON trees a T node gives axis, offset and successor, an A or P node gives mask and successors for answers zero and one, and a terminal integer selects a complement representative. The switch from a single fixed phase question to two questions saves exactly one worst-case answer compared with F21.

## F24 | A sharp noise-driven change of schedule

Predict the eight-bit readout with independent, adversarial errors of magnitude at most δ in the measured angle of each nonzero phase. The dark flag, action and corner are exact. Commands and the true tile dynamics are unaffected by readout error. Each step allows at most one binary phase predicate and one binary action predicate in either order. In this extension either predicate can depend on previous answers. As usual require frame restoration.

| Angular error | Minimum worst turns, selectable offsets | Fixed zero offset with programmable predicates |
|---|---:|---:|
| 0 ≤ δ < atan(1/3) | 6 | 6 (prog111.json) |
| atan(1/3) ≤ δ < atan(1/2) | 8 | 10 |
| δ ≥ atan(1/2) | impossible | impossible |

The first threshold is about 18.435°, the second 26.565°. A fixed binary action test cannot enter the middle regime with eight total answers even if the phase predicates change. The result is about zero-error decoding at the eight-bit limit. More queries can change the problem.

**Mechanism.** All 256 messages must have disjoint binary transcripts. At depth eight the prefix tree is full, so each message has exactly one transcript and every answer is forced despite noise. At a given node, two reachable phases assigned opposite bits must therefore have center angles separated by more than 2δ. Conversely if this holds, classify an observation by the nearest *reachable* phase. Ties within a bit class are harmless. A fresh phase query's feasibility depends on the current compatible set. This makes a different prediction from rounding to the full nine-symbol alphabet before deciding which bit to report.

For exact unit phases the descending distinct real dot products start 4/5, 3/5, 7/25. By the tangent half-angle identity the first two give exactly the stated thresholds. At 4/5 the four noiselessly balanced phase masks not involving ±i and the two involving them all split a pair too close together. Hence the first informative query must be the population parity action from F22. If the action test cannot change it supplies no further information, and the dark constant and cubic tiles remain confusable.

**Lower bounds.** In angular.py, for each cut retain the reachable-code masks of too-close phase pairs it separates. A candidate set admits the cut only when no such pair has both ends present. Give all 24 rotated frames freely and recurse on balanced cuts over 128 representatives, allowing a fresh detector at every node. At dot threshold 3/5 no perfect tree exists even with this relaxation. The impossibility persists at larger errors. At 4/5 a perfect tree exists. angleplan.py then restores the physical transition constraints, allowing phase and action in either order, optional skips and shortest return for singletons. It excludes six turns at all offsets and eight at fixed zero offset, constructing angle4.json at eight and angle1.json at ten. Odd-length frame returns are impossible. For the low-error regime F22's six-turn policy already works with selectable offsets.

**Reproduction.** Run angular.py, angleplan.py, angleverify.py and jitter.py with python3 -B and redirect to matching logs. The verifier replays all 256 inputs, retains reachable phases per answer prefix and checks every cross-bit dot product. The two noisy policies use maximum twice-actions 34 and 40 for selectable and zero offset respectively. These are achieved costs. The nominal six-turn policy uses 24. The independent perturbation check multiplies by 5±ki without normalizing, using exact rational dot products for nearest phase. At k=2 the six-turn decoder first gives a wrong bit on 100 or 102 bytes depending on sign. Both longer policies decode all bytes. At k=3 both longer policies have wrong decisions. These are specific perturbations. The all-error guarantee comes from separation of the reachable arcs.

## F25 | One extra answer eliminates phase-angle measurement

**Nine binary answers suffice with an entirely unreliable phase angle**, provided the distinction between zero and nonzero scan remains exact. A programmable yes/no question about twice-action, a darkness query and one initial corner bit recover every tile. The pruned28.json strategy attains the minima of nine total answers, eight worst-case turns and worst twice-action 28 under the eight-turn cap with selectable offsets. F24 excludes eight answers, and F19's more informative full-action plus darkness solver excludes shorter returns and smaller worst cost at this length.

Run `python3 -B pruned.py > pruned.log` then verify_short.py for the retained comparisons. compile_free.py supplies the replay routine. Each phase bit in this plan is simply the nonzero-scan flag (mask 510). An action mask w returns bit (w >> action_twice) & 1. Each conditional protocol is replayed on all 256 bytes, checking the frame at every leaf and the physical byte after each run.

**What enabled the calculation.** The free-orientation eight-query tree beyond the corner (freebits.py and compile_free.py) needed as many as 36 turns when routed naively. extra.py spent substantial search on an initial darkness query. I interrupted it after short.py found an eight-turn plan by deferring questions until after the first turn. An earlier heuristic accidentally suppressed queries whenever all candidates remained, including after that turn. It was corrected to skip only the initial measurement. short8.json reached cost 34. budgetdark.py succeeded for costs 30 and 32. I stopped its unpruned 28 search after pruned.py found the optimum. For each proposed turn the latter gives a hypothetical observer both the full action and the dark flag, ignoring the remaining bit budget. If even that observer cannot restore and classify the surviving states at the available cost and depth, no binary strategy using the turn can work. This is a necessary test. The final tree itself uses only the binary queries. The node ordering was also changed, so the search counts alone do not isolate a speedup.

## F26 | One wrong detector answer at the counting bound

Assume the single corner bit is reliable and one phase or action answer may be flipped adversarially. Even with the two fixed phase tests of F22 and its single action test, **11 binary answers beyond the corner are necessary and sufficient** for exact recovery and frame restoration. No turn ceiling is imposed here. A decision tree routed via shortest paths between prescribed probe frames gives worst observed 46 turns and 176 twice-action. These are achieved costs.

For each corner value there are 128 possibilities. With length q each needs q+1 transcripts, since the no-error path and the q choices of first wrong answer are distinct by their first differing bit. Short paths can be padded by dummy answers. Hence 128(q+1)≤2^q, excluding q=10. The matching design is an adaptive variant of the [one-lie Rényi–Ulam game](https://vadim.sdsu.edu/epy-els-revised.pdf#page=3) with queries restricted to physical rotations and detectors. The novelty of this calculation is the attainment with this specific detector family. The general counting argument is standard.

Maintain two disjoint sets T and F of representatives consistent with zero and one wrong answers. For a reported yes on subset M the new sets are T∩M and (F∩M)∪(T∖M). Replace M by its complement for no. A state with k questions remaining needs at least (k+1)|T|+|F| transcripts. Discard splits exceeding the capacity of either branch. Search the remaining cuts in order of balance. The policy uses actual SAMCalc detector masks computed on all frames. Selecting an orientation includes turns whose answers need not be read.

Run `python3 -B -c "from lies import solve; solve(False,'fixed',11)"` to regenerate lie0fixed11.json, then `python3 -B validate_lie.py > validate_lie.log`. The latter checks all bytes without a flip and with a flip scheduled at each of 11 positions, including shorter paths that have already stopped. All 3,072 tests recovered the correct initial byte and final orientation. lies.log records the fixed-detector construction. A larger unrestricted search and a separate dark-only search were interrupted to pursue the corner-fault question. No infeasibility result follows from those interruptions.

## F27 | Correct any one answer, including the corner

**Twelve binary answers still suffice when the corner is fallible.** Use programmable binary phase and action predicates and permit repeated queries, including re-reading the same corner in its original orientation. At most one reported bit in the whole interaction can be wrong. The reader restores the frame and byte. The shorter routed policy robustfast.json uses at most 20 positive turns and twice-action 74. These cost figures are achieved bounds. The query count is minimal because 256×(11+1)>2¹¹. Faults are in the returned bits. An unintended physical state transition is outside this calculation.

**Policy.** Start by asking for the corner. Among class answers, track T with zero inconsistencies and F with exactly one. Before rechecking, the first corner could be wrong only for T. At a corner recheck, agreement fixes the corner and leaves the T,F class problem unchanged. Disagreement exhausts the fault budget, eliminates F, and makes a third corner reading reliable. The remaining class questions are then noiseless. A branch reaching a singleton known to have spent its fault on class answers needs no corner recheck.

The auxiliary calculation abstract.py uses just the two cardinalities, remaining depth and corner status. It grants arbitrary class subsets. At any split with x clean and y previously contradicted candidates on the yes side, its successor counts are (x,y+|T|−x) and (|T|−x,|F|−y+x). This relaxed problem screens proposed branches. The retained construction rich.py uses the actual detector masks from 05. Its query pool combines F26's fixed family with a deterministic sample of 130 additional entries drawn from the complete mask dictionary using random.Random(103). The tree itself is a direct certificate independent of the relaxed search. The fixed-family calculation in protect.py is detailed in F28. diverse.py and ulam.cpp are exploratory alternatives. The larger search cost depends strongly on query ordering. F29 determines the setting count when these conditional splits are held fixed. The minimum over all trees remains open.

**Routing.** The original tree robustall.json gave 48 turns and twice-action 176. Replaying every legal fault locates the possible class representatives at each node. Store the truth value of the intended question for just these representatives. At any new pose, a binary predicate on phase or action can reproduce these values exactly iff no single raw value would need both labels. Leave unused values at zero. By induction this preserves all permitted transcripts, including branches after an error. For each incoming pose minimize the number of turns to the selected probe plus the larger remaining child cost, with an extra turn for an action query. A leaf pays the shortest distance back to identity. The retained tree uses shortest paths between probes. This restricts the optimization to the chosen decision tree. The improvement comes from conditional equivalence of different physical measurements after earlier answers.

**Reproduce.** Use `python3 -B validate_lie.py > validate_lie.log` on the saved policies. `python3 -B reroute.py > reroute.log` regenerates robustfast.json from robustall.json. `python3 -B rich.py > rich.log` reruns the longer search using abstract.py and lies.py. Both policies recover all 256 bytes for no fault and one scheduled flip at any of the 12 positions (3,328 tests). They use 12 answers on 2084 cases, 11 on 1234 and 10 on 10. The length counts include unused fault positions on shorter branches.

## F28 | A detector restriction costs one answer under faults

For the F22 detector masks (28,468) and action mask 24, the exact answer count rises from 12 to **13** when the corner can also be wrong. This statement permits arbitrary repeated measurements, arbitrary rotations, an unbounded command horizon and repeatable access to the same initial corner bit. Corner reads always refer to the original orientation. Granting direct access to additional corners would change the query set. In contrast F27 attains 12 with programmable detectors. F26 attains 12 including the trusted corner with the same fixed detectors.

**Upper bound.** Read the corner twice. If they disagree, the unique fault has occurred. The third reading is reliable and F22's seven noiseless class queries complete identification. If they agree, apply F26's 11-query class reader. thirteen.py/log verifies all 3,584 input and fault schedules, including restoration.

**Lower bound.** The class queries are invariant under complementation. A corner question is therefore essential on every valid path and the first such question can be moved to the front. Cache that answer and consume it when the old strategy would first ask. This preserves the allowed one-flip patterns under the permutation of queries. The following recursion gives every orientation for free.

After the first corner answer let T be representatives with all class answers correct and F those with one class answer wrong. Each T candidate could have a wrong corner, while each F candidate has the observed corner. In this stage a corner recheck has two branches. If it agrees, use the ordinary known-corner one-lie subproblem on T,F. If not, the remaining uncertainty is T times two corner choices with no further errors. Resolving it requires one more corner and noiseless identification on T. This additional corner can again be moved to the front. Class queries have exactly the transitions in F26. Stop when at most one possible byte remains. Thus testing every class cut and the recheck option is exhaustive. Discarding cuts identical up to complement on T∪F is safe because they only permute the branches.

The Python search protect.py (robust.log) returned false for 12 answers on the displayed pair. A C++ implementation fixed.cpp gave false for all four combinations of one phase mask from {26,28} and one from {370,468}, with action mask 24. Each search visited 4,617,741 uncached nonterminal states. All four combinations attain 13 answers. Run all_thirteen.py to regenerate the four trusted-corner trees by changing only the mask pair in lies.py, then replay the matching noiseless and fault-correcting branches. Each of the four histograms in all_thirteen.log covers 3,584 schedules and includes 1,536 of length 13. Reproduce with ul_data.py then masks.py, compile `g++ -O3 -march=native fixed.cpp -o fixed`, then `./fixed 100 < fixed28_468.in 2> fixed28_468.log` and substitute the other names. The first number on the last line is the Boolean verdict. The input begins with the relaxed cardinality bounds from abstract.py. These allow every subset split, so an exclusion there is valid for physical cuts. Positive construction F27 was checked by direct simulation independently of the bounds.

**Angular follow-up.** On the particular F27 decision tree, trying to preserve all conditional partitions under errors as large as atan(1/3) fails locally. routeangle.py/log identifies the failing 14-candidate node (phase 468, frame 13). That counterexample applies to re-routing this tree, leaving a change of the tree itself open. The trusted-corner F26 tree can be re-routed to 16 turns without angular errors in the same calculation.


## F29 | How many selectable detector settings does correction need?

For the displayed 12-answer tree robustall.json, keeping its branching structure and every split of surviving candidates, **19 additional binary predicates suffice and are necessary** beyond the F22 base (phase 28 and 468, action 24). The permitted changes include reversing branch labels, changing orientation and offset, and exchanging action and phase questions. Corner checks stay in place and physical turns have no budget here. A different decision tree might require fewer settings.

Run `python3 -B predicate_cover.py`. The replay labels each of 1,279 ordinary decision nodes with the class representatives that can reach it under any legal fault. For each node, tabulate the detector settings capable of its split on those representatives at some frame. A reversed output is equally useful. Enumerating only even masks loses nothing since one of a mask and its complement is even. Drop nodes covered by the base and collapse duplicate constraints. Of 93 distinct remaining sets of allowable settings, only 30 are inclusion-minimal. To cover them, choose any one remaining set, branch on all its settings, and remove all sets hit by the choice. Iterating the budget from zero gives the minimum. The first solution adds action masks 4, 14, 38, 52, 72, 74, 112, 106, 28, 50, 44, 22, 26 and phase masks 58, 218, 248, 240, 98, 36. Direct replay of cover_tree.json over 3,328 schedules gives maxima 12 answers, 46 turns, twice-action 184. The detailed search and replay are in predicate_cover.log.

**Short certificate and routing.** The last line of predicate_cover.log lists 19 pairwise disjoint constraint sets. Each requires a different setting. Even if the three base predicates can be discarded altogether, free_cover.py/log gives **22 settings in total** as the exact optimum for the same conditional splits. There are 391 distinct constraints, 33 minimal ones, and 22 disjoint ones, specifically 14 requiring action settings and eight requiring phase settings. Run packcheck.py to check pairwise disjointness, compare the actual routed settings against every listed packing constraint and replay both policies. See packcheck.log. The list excludes the separate corner operation. Among the forced settings are the singletons action 4, 14, 24, 38, 52, 72, 74 and 112.

Run `python3 -B covered_route.py` to combine these covers with physical routing. At each node and start frame, minimize distance to the chosen measurement frame plus the measurement turn if any plus the larger child cost from the resulting frame. Leaves return to identity. A corner check returns to identity before choosing its branch. The search permits both output polarities. The two minimum covers give 22-turn examples with worst twice-action 80 (free_fast.json) and 82 (cover_fast.json) respectively. covered_route.log records all 3,328 fault schedules for each. Thus the minimum-setting implementation for these splits comes within two turns of the programmable example. Whether one cover attains both limits remains open.

**Changing the tree.** A complementary search asks whether even one extra predicate can bring the answer count back down to 12 if all branching is redesigned. The F28 recursion excludes adding any one of the action masks 2, 4, 6, 8, 10, 12, 16, 32, 42, 64, 72, 104 or phase masks 10, 26, 70, 432, 438, 508 to the displayed base. Reproduce by running more.py, extra.py and phaseplus.py after ul_data.py. Compile `g++ -O3 -march=native more.cpp -o more` and run `./more 500 < more4.in 2> more4.log` with the corresponding more or phaseplus stem. Only completed exclusions with final verdict zero count. The masks listed are a partial search. The extra.py queue reached action 14 before the deadline. No verdict for 14 or subsequent queued masks is used. equivalents.py/log groups phase predicates by the same sets of attainable cuts modulo output reversal and already available cuts. For instance all four masks 240, 360, 432 and 456 give the same 12 new cuts. The detector count for the unrestricted optimal tree remains open.

## F23 | The price of restoring the frame

If the occupied faces must return but the orientation need not, the six-turn lower bound survives for full phase and action, even with selectable offsets. However the minimum worst cumulative twice-action drops from 24 to 20. The following entries give optimized worst costs at a six-turn ceiling and with unlimited turns. They use the full instantaneous action reading, the indicated scan observable including darkness, and the same corner convention.

| Observable | Offset choices | Six turns | Unlimited |
|---|---|---:|---:|
| Pythagorean phase | zero | 22 | 22 |
| Pythagorean phase | all four | 20 | 20 |
| Gaussian scan energy | zero | 24 | 22 |
| Gaussian scan energy | all four | 22 | 22 |

In the third row seven turns suffice to attain 22. The dark flag with full action still needs eight turns. Its eight-turn costs are 30 and 28 respectively. The new outcome for byte 90 explains the distinction. XYXX restores this occupied pattern at cost 16, without restoring every corner's orientation. An asymmetric configuration need not admit that saving.

Run stable.py and stable_verify.py with python3 -B for the corresponding logs, policies stable*.json and full replay. A leaf must have a unique representative and a rotation fixing that byte. Distinct from the fixed-frame search, every stabilizing rotation seeds the shortest remaining action calculation. For a given budget, require every outcome group of a proposed command to be attainable from its next rotation with its observed cost subtracted. Test the maximum allowed budget 40 to exclude all policies through depth six when needed (a turn costs at most six), then search costs in increasing order.

**Unlimited lower bounds.** A positive-action turn costs at least one. A zero-action turn requires both axial faces monochromatic and leaves the byte unchanged. For that axis there are just two such classes modulo complement, the constant and the corresponding hemisphere. Once zero is observed at most two candidates remain. If both survive another zero, the same bytes are unchanged and the zero step provides no new information. Delete it since only the bytes need return. If only one survives a further zero, its current occupied pattern still has not changed. Any later zero can again be deleted. Hence at budget B it suffices to search depth B+2. globalcost.py/log exclude 19 for adjustable-offset phase, and 21 for each of the other rows. Total action on a return is even: action parity equals byte population parity, and an odd-weight tile fixed by a rotation of odd permutation parity would need an odd cycle on cube corners. The odd rotations are face quarter turns or edge half turns, both having only even cycles on corners. In any event the odd-budget exclusions and displayed even-budget witnesses suffice directly.

## F18 | Reading an octahedral byte without changing its final state

**A fixed sequence of eight positive turns returns every tile intact and reads all 256 bytes using a single corner bit and ten trits.** This combines the phase and switching observables of reading/05, OctahedronTile, lines 1235–1355. It restores the final byte. Intermediate states move, and the calculator assigns switching action to those movements. No energy recovery or physical detector implementation is assumed.

Run `python3 -B tile_reader.py > tile_reader.log` in FOUR. Example input 67 produces

    corner    phase trits    action trits
       1          0 2        1 1 2 1 1 1 1 1

The executable reads bit zero once and applies positive quarter turns **XYZXYZYY** at offset zero. Before the first two turns only, read 0 for a dark Gaussian scan or positive real part of the Pythagorean unitary, 1 for real part −1, and 2 otherwise. Dark scans are explicitly detected before calling the unitary, which requires a nonzero scan. For every turn record 0,1,2 according as twice the action is below, equal to or above 3. The readout map in the log is bijective. Deleting any single output symbol produces a collision. The composition ZYX sends (x,y,z) to (z,y,−x), a positive Y turn. Hence the entire sequence is four Y turns. The largest accumulated twice-action on this schedule is 32.

### Why the channels complement each other

The initial prediction was that every rotated Gaussian scan sees only three Walsh coordinates. At the signed cube corners put M_ij=Σ b(x)x_i x_j for i≠j. Then Re Z=(M_xz+M_yz)/2 and Im Z=(M_xz−M_yz)/2 by the bit order in 05. Signed axis permutations expose exactly the three pair moments. Antipodal sums occupy four bins taking values 0,1,2. The three moments are the three nonconstant Hadamard contrasts of these bins. Modulo a common integer shift there are 3⁴−2⁴=65 possibilities, counted by shifting the minimum to zero. This explains the measured 65 classes. The same argument gives 3^m−2^m for m independent antipodal pairs when all nonconstant contrasts are measured.

For a turn, twice the action counts unlike signs between a moving site and its three peers on each of two parallel faces. Complementing every bit leaves these comparisons invariant. It negates the Gaussian scan, preserving its squared modulus and the phase Z/conjugate(Z). Thus no combination of these phase and action probes can distinguish complements, even with adaptive turns. The corner bit meets that lower bound.

The action-only scan over all orientations, axes and offsets gives 124 complement pairs and one eight-byte class {60,85,90,105,150,165,170,195}. These eight have two occupied sites on every face, so twice-action is always four. They correspond in sign form to ±xy, ±yz, ±zx, ±xyz. A single phase sample cannot resolve the four complementary classes in this set because the cubic and the transverse pair are both dark in any orientation. Two samples in the tested circuit suffice. For the raw complex scan with action the remaining indistinguishable pairs are exactly the nine complements at zero pair moments. Besides both constant bytes this accounts for all 16 choices of one occupied site per antipodal pair.

### Shortest return and detector tradeoff

For open-loop positive quarter turns and instantaneous action plus full complex Gaussian scan, seven turns are necessary to match all 247 classes even with a freely chosen offset at every step. The best remaining cross-class pair counts at depths 1 through 7 are 336,130,50,20,8,2,0. Seven also suffice with fixed offset zero (XYZYYZY). A closed rotation needs even length since each quarter turn is an odd permutation of the four unoriented body diagonals. Thus the eight-turn return is shortest for complete phase/action tomography modulo complement as well. With offset zero the phase search indeed first resolves all 128 complement classes at depth seven. phase_lower.py and phase_lower.log independently exclude variable-offset solutions at six turns. At least four cross-complement-class byte pairs remain. The corner bit here selects between complements after the 128 classes have been read.

Replacing phase by scan energy or merely a dark flag still allows full complement-class recovery. With offset zero the shortest returns then take 12 turns in either case, for example XXXXXYYZXYYY. Energy first separates in seven open turns versus ten with the dark flag. Thus a stronger measurement can speed an open interrogation without changing its shortest restoring length.

**Search and evidence.** In FOUR run python3 -B on tile.py, phase.py, sequence.py, closed.py, readtile.py, dark.py, tile_code.py and simple.py, retaining matching .log files. sequence.py breadth-first merges only states with identical current frame and identical unresolved byte-pair bitsets. A transition intersects that set with equal action and next-scan pairs. dark.py uses representatives 0…127 and the three different observable choices. readtile.py enumerates closed words through ten turns and retained phase positions, finding eight successful phase words of length eight at offset zero. tile_code.py and simple.py enumerate unlabeled partitions of the nine phase outcomes and seven action outcomes. For the displayed word with phase sampled at positions zero and one, neither common quantizer can be binary even with the other channel uncompressed. Both can simultaneously be ternary. The ternary action threshold above admits 28 ternary phase partitions. This is a finite instrument-design result for the declared channel family. Other tile outputs can read different information. In particular switch_cost_27 itself has 16 distinct values on 16 ring sign words.

## F19 | Adaptive tile tomography attains two lower bounds at once

For a protocol that returns the **orientation** to identity on every branch, six turns and worst cumulative twice-action 24 are jointly optimal. The ternary channels in F18 suffice at fixed offset zero with readings before and after turns. As before a single corner bit selects the member of the complement pair. The corner bit does not restrict the class search because each pair has one member with either value. The method chooses the next axis from measured outcomes, so it can sample phase more than twice. It does not require knowing the hidden byte to select an axis.

**Sharp obstruction.** Byte 90 and its complement are the alternating cubic sign pattern ±xyz. Every positive turn costs four in twice-action and leaves the Gaussian scan zero. The only positive-axis identity words shorter than six are empty or four repetitions of one axis. Odd length is excluded by parity. To check lengths two and four, the two-letter words consist of three distinct self-inverse half turns and six quarter-turn products of order three. For clarity, the ordered products on different axes have no inverse among the positive two-letter products, as direct application of the coordinate maps in 05 lines 1204–1213 checks. Along four repeats of a single axis, a sign pattern ±x, ±y or ±z transverse to that axis is also always dark with both moving faces balanced. Choose the sign to match the corner bit. The whole branch is identical, including any offsets. Thus the alternating byte requires at least six turns and twice-action at least 24 even with full scans.

**Achievability.** Run `python3 -B ternarycost.py > ternarycost.log`. At each node store the current rotation and the set of compatible starting representatives. Group the candidates by quantized action and new phase, require every branch to succeed and discard moves whose return distance exceeds remaining depth. The search tracks true accumulated action separately for each possible starting byte even when the reported trits merge several values. The common axis choice uses the entire surviving set. coarse1.json and coarse4.json hold the policies for fixed offset zero and selectable offset. replay.py compiles each node into a dictionary indexed only by measured values, verifies the orientation at each leaf, and runs all 256 physical byte transitions. Byte 90 takes XXXZXY with cost 24. During development a leaf assertion distinguished a tuple from its JSON list representation. Normalizing to tuples fixed the replay check. Both in-memory and loaded policies pass.

For independent resource comparisons run adaptive.py, replay.py, costs.py and cost_replay.py with python3 -B (matching logs). With full action and either phase or scan energy the adaptive worst length is six. With only a dark flag plus full action it is eight even allowing offsets. Under an eight-turn limit the dark reader needs worst twice-action 30 at offset zero or 28 with variable offsets. The same bounds hold through ten turns. The costs.py optimization uses shortest remaining action to identity for each candidate as a lower bound. Its exact action reports make the spent amount known within each branch.

## F20 | A two-bit controller reaches both optima

The ternary detectors can **both be reduced to binary** with feedback. Set the action bit when twice-action belongs to {3,4}. Set the phase bit when the Pythagorean unitary is +1 or −i, with dark read as zero. Use offset zero, read the initial phase bit and then the two detector bits at each turn. A single stored corner bit resolves the final complement. The fixed detector functions work for every byte. The adaptive policy attains both lower bounds in F19, six turns and maximum cumulative twice-action 24. It reads byte 90 by YXYZYY. This is a decision problem in which an intermediate action bin outperforms every monotone threshold.

Run `python3 -B tiny.py > tiny.log` using bit1.log and bit4.log below. tiny1.json and tiny4.json are the binary policies with fixed or variable offsets. The tree uses the initial phase bit as first key and twice the action bit plus the next phase bit as subsequent keys. A node holds axis, offset and child dictionary. The terminal index is the representative below 128, complemented if necessary to agree with bit zero. tiny.py builds and replays all 256 starts using actual 05 measurements. The fixed-offset solution always uses six turns. The variable-offset example uses four for 40 bytes and six for the rest.

**Classification of detector functions at depth six.** With both binary partitions fixed over time and outputs equivalent under relabeling, only four action subsets can work even if the phase partition can be chosen freely. In the convention action zero has bit zero they are

    {3,4}, {1,4,5}, {3,4,6}, {1,4,5,6}.

None is a single threshold. The total number of successful pairs of partitions is 239 at offset zero or 656 with offsets selectable. Counts refer to depth feasibility. Cost 24 is checked separately for the witness. This differs from the F18 fixed schedule where phase is sampled only twice and no adaptation is allowed.

Generate `python3 -B binarydata.py > binary.in`, compile `g++ -O3 -march=native binary.cpp -o binary`, run `./binary 6 1 < binary.in > bit1.log` and repeat with 4 for bit4.log. Integers encode subsets by set bits. The phase order is dark, +1, −1, −i, +i, (3±4i)/5, (−3±4i)/5 with positive imaginary sign first in each pair. A partition joining dark with both ±i cannot resolve the fully face-balanced family. The exhaustive recursion uses the other partitions, 128-bit candidate sets, and actual action and phase tables. Each proposed turn must resolve every nonempty successor branch. A singleton can immediately follow a shortest return. With d remaining turns a branch can distinguish at most 2^(2d−1) candidates since the final phase repeats the initial phase. This pruning also covers early stopping because a successful early return can be treated as an already-decoded leaf.

## F21 | One fixed detector pair

**F21. A six-turn controller reads all 256 octahedral bytes and restores the tile. It jointly minimizes worst-case turns, switching action and binary queries in the model below.** Run `python3 -B readback.py` from FOUR. The first measured bit is one fixed corner. Subsequent measurements use two fixed yes/no questions.

- Was the last twice-action 3 or 4?
- Is the Pythagorean phase one of 1, ±i or (3+4i)/5? A dark scan gives zero.

The controller chooses positive X,Y,Z turns, all at offset zero. It receives only the requested bits, with at most eight queries beyond the corner, six turns, and cumulative twice-action ≤24. The observations are functions already available from samcalc's 05 OctahedronTile. The policy is an experimental add-on. It assumes queries do not alter the tile. The restored object is both the byte and the frame. No reversal of spent action is assumed.

For byte 67 the trace is `P0 X A1 P0 X P0 Z A1 X P1 X A1 P0 Z` with cost 18 in doubled units. P denotes phase, A denotes action. Input 90 takes the same axes but changes a phase answer and subsequent queries. It incurs 24. All 256 inputs replayed, with 2 requiring five queries, 44 six, 110 seven and 100 eight beyond the corner. Uniform mean 7.203125 excludes the corner. The experiment began with a predicted three-coordinate limit on Gaussian scans (F18). What changed the outcome was treating switching action as an observation during a sequence that restores the state. In particular, no monotone binary action threshold suffices at six turns with a fixed binary phase detector, even when all offsets are available (F20).

### Exact scope of the optima

The protocol must restore the orientation on every branch. One fixed bit of the initial tile selects the member of each complement pair. Other channels are fixed binary functions of the currently available phase including darkness and of the most recent single-turn action. At each step either, neither or both may be read in either order before proceeding. No older unmeasured output is available. Stops, axes and offsets may depend on previous answers.

F19 gives the absolute lower bounds of six turns and twice-action 24 under these restoration conditions. At six turns the binary detector classification in F20 leaves 239 quantizer pairs at offset zero and 656 with adjustable offsets. All 128 complementary classes are possible under either value of the corner bit. Hence seven binary queries are the counting lower bound. `bits.py` tests every surviving pair for seven-query feasibility, including skipped observations, and finds none. Its recursion tracks frame, candidates, turns, remaining queries and available output masks. A queried mask is removed and both nonempty children must succeed. A turn discards the unread outputs, incurs one step, and supplies the next masks. Candidate counts exceeding the number of remaining binary transcripts and return distances exceeding remaining depth prune branches. Every successful limited-query strategy must also work when both bits are available at each step, so F20's prior elimination is valid. Eight is the exact worst-case query requirement for six turns. The question for longer schedules remains separate.

**Reproduce.** Generate F20's bit1.log and bit4.log first. Then run `python3 -B bits.py > bits.log` and `python3 -B capbits.py > capbits.log`. The initial query-minimal policies reached cost 26. Tracking the actual cost for each surviving byte gave capbits1.json and capbits4.json, both satisfying 24. readback.py separates the controller from the measuring device and replays the first policy. readback_initial.py/log retain a transcription error in the first device, missing (3+4i)/5 from mask 58. It failed on byte 22. The corrected device implements the full mask and passes all 256 starts. No randomized data were used.

## F16 | A calibration-free decoder on the moving-wave data

**Twelve fixed counters suffice and eleven fail** when one knows only their ordering including ties. This allows an arbitrary strictly increasing remapping shared across sites, unknown mode (PROJ3, FULL4 or CHIRAL5) and unknown integer tick from 6 through 128. If the detector reports a strict ordering with ties broken arbitrarily, all 16 counters suffice exactly from tick **33** for a suffix ending at 128. From ticks 33 through 37 as earliest allowed time every site is essential. Dropping site 1 first becomes possible at 38.

These finite results use the dense 4×4, gear 5 local-feedback preparation in THREE/dense.py and the three count histories from THREE/movies.py. They concern message recovery, allowing mode and time ambiguity. See THREE/REPORT.md for the canonical preparation and the 11-counter calibrated result. The ordinal decoder costs one extra sensor for exact ties. The data are the same 256 messages × 3 modes × 123 times, without generating new trajectories. This is an independent decoder applied to shared wave records.

**Exact ties.** Use zero-based sites 0,1,2,3,4,5,6,10,11,12,13,15. The weak rank at a site is the number of selected counters strictly below it. The 94,464 rows produce 76,361 distinct signatures, each associated with a unique message. To exclude any eleven sites, use cross-message witness pairs whose comparison outcomes agree on those sites. For each pair remove from coverage every mask containing both ends of any disagreeing comparison. The union of the surviving masks across witnesses covers all 4,368 eleven-site choices. At tick 5 even raw images collide across messages. Keeping only the equality partition also fails with all 16 sites. FULL4 word 01001100 at 69 and PROJ3 word 10001101 at 52 have the same partition. These integer data need exact preservation of strict comparisons.

**Arbitrary tie breaks.** Two rows admit a common strict ordering precisely when no two sites are strictly reversed. Necessity is immediate. For sufficiency sort by the first row and use the second within each tie. Encode the 120 strict comparisons in two 64-bit masks per direction. Cross intersect less-than and greater-than masks of every pair of different messages. The last zero-intersection witness by earlier time is CHIRAL5 word 11110101 at 32 versus FULL4 word 11101010 at 62. To test loss of one site, every reversal must touch that site. It must be an endpoint of the first reversal and there can be at most 15 reversals. Testing those possibilities gives the last conflicting tick for each omitted site in erase.log. No conclusion outside the retained tick interval is needed.

**Reproduction from FOUR.** Run `python3 ordinal.py > ordinal.log` and `python3 ordinput.py > ordinput.log`. The latter logs SHA256s for ../THREE/{PROJ3,FULL4,CHIRAL5}.jsonl, sorts by tick, message and mode, and writes ordinal.in. Compile orders.cpp, untied.cpp and erase.cpp each with `g++ -O3 -march=native NAME.cpp -o NAME`. Run `./orders rank < ordinal.in > rank.log` and similarly with tie, then `python3 rankverify.py > rankverify.log`. The independent Python check uses dense ranks and comparison-mask coverage. Run `./untied < ordinal.in > untied.log` and `./erase < ordinal.in > erase.log`. Pair indices start at zero.

### F16 extension | Exact sensor count versus observation time

For an arbitrary tie break and a single fixed sensor set, let the observation tick be unknown in [T,128]. The smallest feasible T for each number of sensors follows. Masks use bit j for site j.

| Sensors | Earliest T | Example mask | Number of optima |
|---:|---:|---:|---:|
| 10 | 125 | 61787 | 1 |
| 11 | 116 | 57133 | 1 |
| 12 | 105 | 31359 | 3 |
| 13 | 82 | 65401 | 1 |
| 14 | 53 | 63231 | 1 |
| 15 | 38 | 65533 | 1 |
| 16 | 33 | 65535 | 1 |

Nine never suffice even at tick 128. For each pair of messages form a graph on the sensors with an edge on each strict reversal. An ambiguous subset is an independent set. Scan pairs backward by earlier time. At a reversal branch on deleting one endpoint or the other. With no reversals mark the entire subset and all its submasks lost from this tick back. Prune previously lost subsets because all their submasks are also lost. At T=80 only 51 survivors remain. For these use a 15-byte reversal lookup, one byte at a time intersecting bit masks of candidate sets.

Compile suffix.cpp, resume.cpp and recheck.cpp as above. Run `./suffix 80 < ordinal.in > suffix.log 2>suffix.progress`, `./resume 32 < ordinal.in > resume.log 2>resume.progress`, `python3 decode_suffix.py > decode_suffix.log`, then `./recheck < ordinal.in > recheck.log`. The Python check verifies each recorded witness by sorting and propagates its mask to smaller sets. Direct pair enumeration checks all seven displayed readers without the branch search. The progress counts in resume.progress after its first line refer to the original 51 survivors. Use decode_suffix.log for the updated counts.

## F17 | One trit exactly repairs the loss of ties

A counter array can transmit the strict sorted permutation of its 16 sites with arbitrary tie breaks plus **one ternary symbol**, computed solely from the equality pattern before breaking ties. This suffices for all 256 messages, unknown mode and tick 6 through 128. One bit cannot suffice even if computed from the entire record. The extra symbol encodes no calibrated amplitude or time. The receiver needs the retained codebook.

Define a graph on equality partitions. Join the partitions of two rows with different messages if their site orderings have no strict reversal. Then some sorted permutation can be shared. The edge forbids those partitions from sending the same symbol. Conversely a proper coloring works by retaining every row compatible with the reported permutation and color. All survivors have the same message. Incident vertices alone need explicit storage. The graph has 4,172 such vertices and 4,632 distinct edges from 5,752 conflicting row pairs. Its 3-core has 143 vertices. Greedy degree and saturation orderings did not yield three colors. Peeling degree below three, backtracking on the core and reinserting in reverse order did. With unlisted partitions assigned zero, symbol counts on the complete table are 92,113, 2,096 and 255. These are counts of records, without a physical prior.

A common sorted site permutation is

    6 8 9 3 4 7 15 11 12 1 2 10 14 5 13 0

for CHIRAL5 message 00001000 at 7, FULL4 message 00111000 at 8, and PROJ3 message 10101000 at 6. Thus even if the auxiliary encoder knows the entire row, two possible symbols leave a collision. This assumes the permutation is supplied by a detector with uncontrolled tie order. A transmitter free to choose that order would define another channel.

Reproduce with `g++ -O3 -march=native ties_all.cpp -o ties_all && ./ties_all < ordinal.in > ties_all.log`, `python3 colors.py > colors.log`, `python3 trit_verify.py > trit_verify.log`. codes.txt assigns colors by first-occurrence equality class per site encoded in hex bytes. The verifier checks all conflict edges and sorts all three lower-bound rows. The missing operation in the native menu is a confusability graph constructed from arbitrary weak-order wave traces. The closest general framework is [Witsenhausen’s zero-error source coding with side information](https://ieeexplore.ieee.org/document/1055607/). The finite graph, recovery threshold and three concrete witnesses concern this wave code.

## F1 | The direct detector

The question is whether one fixed preparation and one fixed coherent receiver can label every net HeisenbergGate action by a different integer intensity. The observable is the exact squared modulus of a linear functional of the evolved nine-component field. It represents an ensemble intensity, with no single-particle decision assumed.

Source 05 lines 1684–1741 leaves a scalar unchanged and acts identically on two four-site rings. Launch a unit scalar and unit entries at site 0 of ring one and site 1 of ring two. After H(a,b,c), receive the scalar with coefficient r and the two active sites a and a+1 with fixed wiring p_a and q_a respectively (indices modulo four). The field is r+i^c(p_a+i^b q_a). With r=0 central phase disappears. Distinct gate words with identical net action always agree.

### Sharp peak 250

A fixed Gaussian integer receiver distinguishes all 64 net actions. In scalar then ring order its coefficients (ordinary dot product) are

    1+i, 3+2i, 5+5i, 1+2i, 4+8i, 6, 4+4i, 6+2i, 12+4i.

Run `python3 -B verify.py > verify.log` here. It imports reading/05_samcalc_v2_1.py directly (SHA256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480), evaluates apply_9d and GaussianInt.norm_sq for all triples, and records the exact fields and readings. The range is 1 to 250. Normalizing both vectors divides intensities by 3×418. A calibrated continuous measurement with absolute error below half a raw unit suffices by rounding.

No smaller maximum works for this launch and integer receiver class. Reproduce with `g++ -O3 pack.cpp -o pack && ./pack > pack.log`. The installed menu lacks an intensity orbit packing operation. The exhaustive search exploits that (c,b+c) independently cover both quarter-turn indices. Each shift needs sixteen distinct norms and the four sets must be disjoint. Mean norm in each set equals |r|²+|p|²+|q|² by cancellation. Thus every coefficient lies within the square-root peak radius. None can vanish. Independent quarter turns leave each set unchanged, so enumerate positive real part and nonnegative imaginary part. Simultaneous conjugation puts r within the first octant. Swapping p and q preserves the set and equal representatives cause collisions. These reductions exhaust the possibilities. Search all disjoint quadruples ordered by peak, tightening the inclusive ceiling from 512 to one below each incumbent. Skipped rows can never improve it. This objective measures raw digitizer range at unit integer spacing. Normalized separation is a separate optimization.

## F2 | What the reference and separation buy

For uniform gates the full readout carries six bits. Dropping the reference or moving the second launch to site zero separately gives twelve fourfold and two eightfold outputs each, hence 15/4 bits. The two losses have different causes. The first erases c, the second erases b. Extra collisions depend on the receiver. Native GEN5_ENTROPY at 256 bits returned COMPLETED, CERTIFIED_ENTROPY in each case (nats). See full.json, no_ref.json, same_site.json, corresponding .submitted.json and FULL.return, NO_REF.return, SAME_SITE.return from ./native show FOUR_<uppercase stem>. These are ordinary successful calculations.

## F3 | A gate orbit that attains optimal pulse spacing

With a pair of complementary intensity measurements, all 64 labels can be made equally spaced. This is the recommended receiver for bounded additive error after subtraction. It needs two calibrated readings. Raw detector noise before subtraction would require its own analysis.

Keep the launch above. On the ring outputs form z with coefficients p at a and q at a+1, wired for every a in advance. Set

    p_a = 1+3i
    q_a = (16a+4)+i(16a+12)
    X = (|1+z|²−|1−z|²)/4 = Re z.

Then X takes every odd value from −63 through 63 once. Run `python3 -B balanced.py > balanced.log` (also runs verify.py). The two squared moduli and signed output are retained for each action and launch separation d. Moving the second launch to d and reindexing its receiver to a+d gives exactly 16,64,32,64 levels for d=0,1,2,3. The reason is that z=p_a i^c+q_a i^(c+db). The second phase sees b only modulo 4/gcd(4,d). No receiver on this output can recover the missing multiplicity. The proposed readout separates every surviving field.

More generally let the ring length n be divisible by four, a modulo n, and b,c modulo four. The site phase i^(bj+c) remains consistent across wrap. For odd d the phases vary independently. The first term contributes ±1 or ±3. The second contributes ±(16a+4) or ±(16a+12). For each sign of the second term these four offsets fill the odd magnitudes from 16a+1 through 16a+15. Thus the absolute value determines a by division by 16, the nearest multiple of four determines the second phase and the signed residual determines c. Subtract c and multiply by the inverse of d modulo four to recover b.

For N=16n equally likely actions, any complex receiver of squared ring norm W has mean zero and variance W/(2n) by independent quarter turns. For sorted outputs with minimum gap g, pairwise distances are at least (j−i)g. Summing squared distances over i<j and dividing by N² gives variance ≥g²(N²−1)/12. Equality requires equal spacing. The construction attains equality with W=10920 for n=4 and g=2. The bound holds for real-valued quadrature readout of this launch at fixed W. It allows arbitrary complex coefficients.

Related work covers [balanced homodyne quadrature measurement](https://arxiv.org/pdf/atom-ph/9609001) and [M-PAM energy and spacing](https://polaris.imag.fr/romain.couillet/docs/courses/digicom/digicom_course.pdf#page=64). The contribution here is explicit wiring that realizes the entire optimal alphabet from the constrained shift and phase orbit, together with the launch separation law. Priority for equivalent constructions remains unchecked.

## F4 | A four-site ring converts 64 gate actions to an optimal scalar alphabet

**F4. One four-site ring and two equal adjacent pulses suffice.** Read the real part of the ordinary dot product with

    (1+3i, 8+24i, 5+7i, 40+56i).

As the net HeisenbergGate action runs through all 64 possibilities, the readings run exactly once through every odd integer from −63 through 63. At fixed launch and receiver norms no other single-ring preparation and linear quadrature receiver has larger minimum spacing. There are exactly **90** optimal wirings for this launch up to the symmetries below. The construction scales to every ring length divisible by four. A fixed coherent reference can read the real part by the two intensities in F3.

This converts recognition of a net gate into rounding and digit extraction. Each nearest-level decision tolerates an absolute error strictly below one in these units. The readout concerns deterministic complex fields or calibrated ensemble means. It assigns no work cost to detector hardware.

### Why Euler circuits enter

Launch unit amplitudes at positions 0 and 1. From reading/05 L1684–1741 the active outputs are at a and a+1, with phases i^c and i^(c+b). They range independently. Thus each shift is an **undirected edge** between two complex weights. Each endpoint contributes independently one of the signed real and imaginary components. The output set forgets the orientation. Distinct shifts therefore need disjoint sets of edge sums.

Let n=rt with r,t positive even (r=2 always works for n divisible by four). Give the r vertices on one side of a complete bipartite graph the weights (4j+1)+i(4j+3), j=0,…,r−1. Give the t opposite vertices the same formula indexed from zero, multiplied by 4r. Take the successive vertices of an Euler circuit as the ring wiring, omitting the repeated terminal vertex. Such a circuit exists because all degrees are even and the graph is connected. Every pair appears once. Low digits are all signed odd values through 4r−1, high digits are 4r times all signed odd values through 4t−1. Consecutive high digits differ by 8r, so the translated low alphabets concatenate without overlap or gaps on the odd lattice. This yields 16n levels. Nearest high digit and residual identify both vertices, the unique ring edge and its orientation, then both phases. For n>4 use shifts modulo n with phase ramp i^(bj) and central quarter turns. This extension is tested separately from the installed 4-site action.

### Optimality and classification

For the adjacent launch the variance is W/n, W the sum of squared receiver magnitudes, since each vertex appears twice. Apply F3's spacing inequality. For n=4 even arbitrary input x and receiver w give variance ||x||²||w||²/8. Averaging the squared real part over c halves the squared modulus. Averaging over b cancels every cross term between distinct sites by character orthogonality. Averaging over a then gives the product of norms squared divided by four before halving. This extends the optimum to arbitrary single-ring inputs of equal energy at n=4.

For classification rescale an optimal adjacent-launch readout to spacing two. Its mean vanishes, so all outputs are odd integers. Holding one endpoint fixed and flipping a sign shows twice each component is even. Both components at a vertex have the same parity and adjacent vertices have opposite parity. The square is K2,2. Consequently the two odd vertices together and two even vertices together give alphabets A and B of eight signed digits each, with every pair used once. No digit can repeat within a side. Subtract each side's minimum and divide by two. The generating polynomials of the resulting nonnegative integer sets multiply to

    1+x+…+x^63 = ∏_{j=0}^5 (1+x^(2^j)).

Each factor is irreducible over the rationals (translate x by one and apply Eisenstein at two). Each alphabet takes exactly three factors by evaluation at one. Restoring scale and centering gives all sums of three independently signed powers of two on each side. The odd side takes bit zero and two of five others. Its four positive magnitudes pair into two vertices in three ways, as do the even magnitudes. This gives 10×3×3=90 up to ring rotations/reflections and independent signed component permutations at each vertex. These symmetries preserve the alphabet and can relabel the gates. Distinct partitions and pairings can be recovered from the unordered vertex pairs.

### Evidence and method

Run `g++ -O3 single.cpp -o single && ./single` for the first witness (single.log), then `python3 -B euler.py > euler.log`. The search builds edges with disjoint magnitude masks and stops on a cycle. The classification above is independent of search completeness. The prototype checks all 90 classes against the actual samcalc gate and 16 Euler constructions through n=64 using GaussianInt. The first test (euler_initial.py/log) reached the first class and failed the norm assertion after passing the level test. It carried over the two-ring norm 10920. Each single-ring weight contributes twice, so the correct norm is 5460. All classes pass that correction.

## F5 | Exponentially many longer optimal rings, including mixed alphabets

A common low/high digit alphabet is unnecessary. For n=4k concatenate k four-vertex circuits, each starting at (5,7) and returning there by its last edge. Write complex weights as component pairs. In block j starting at zero set m=64j+32 and choose independently

    h=8, L=(1,3)    or    h=4, L=(9,11).
    (5,7), (m−16−h,m−16+h), L, (m+16−h,m+16+h)

The signed low digits are ±1±2±4 for h=8 or ±1±2±8 for h=4. The signed high digits are ±m±16±h. Hence each block contributes ±m plus every odd offset from −31 to 31. The block's absolute level range is 64j+1 through 64j+63 in steps of two. Joining works because both low alphabets contain the same pair 5,7. For k=2 choosing both types gives three distinct low vertices and four high ones with eight edges, so the distinct-weight graph is not complete bipartite.

The high components identify each block and h even without their order. This yields at least 2^k inequivalent designs. For even n=4k the parity of the components identifies the low side. Permuting the blocks also gives distinct cyclic orders modulo reversal, so for k≥3 a lower bound is 2^k (k−1)!/2. Run `python3 -B blocks.py > blocks.log` to check all 510 binary choices through k=8 in canonical order, their distinct multisets and exact norms.

## F6 | The peak price of using one ring

For the unit reference and adjacent unit pair on one ring, the minimum raw peak with a single Gaussian integer intensity receiver is **320**, compared with 250 in F1. The coefficients in scalar and ring order are (9+2i,1+3i,4+4i,3+i,4+5i). The readings span 5 to 320. Run `g++ -O3 cycle.cpp -o cycle && ./cycle > cycle.log` and `python3 -B direct.py > direct.log`. Receiver squared norm is 178, so after normalization its unit gap becomes 1/534 versus 1/1254 for the F1 example. The smaller raw peak alone does not select the larger normalized gap.

The F1 search reductions still apply. Each vertex weight can independently be quarter turned because each edge sees all phase pairs. Adjacent equal representatives cause collisions within an edge. Opposite equal representatives repeat an edge alphabet. Thus seek four distinct vertices. For every opposite pair intersect the sorted adjacency lists to enumerate two-edge paths, rejecting overlapping masks. Two disjoint path masks give exactly a valid cycle. Tighten the peak as before. The extra constraint over F1 is sharing coefficients between neighboring shifts.

## F7 | Direct intensity and the quarter-turn obstruction

**F7. A single squared modulus with a common reference can never give a uniformly spaced alphabet for two or more complete quarter-turn groups.** This holds for arbitrary complex fields. In contrast, two complementary intensities subtracted give the optimal uniform 64-level alphabet for the calculator's Heisenberg gate using only two adjacent unit pulses (F4). A single intensity can still distinguish every gate, with sharp integer peaks 250 or 320 depending on launch (F1, F6). The distinguishing feature is spacing.

### General theorem and derivation

Let L≥1 and choose any complex r and F₁,…,F_L. Consider all N=4L values

    I(j,c)=|r+i^c F_j|²,   0≤c<4.

They form a nonconstant arithmetic progression of N distinct levels only if L=1. For L=1 take r=1 and F=1+3i. In samcalc, j can label any shift and phase ramp. The central phase acts on both rings while leaving the scalar unchanged, so this covers every fixed launch and every linear receiver followed by one intensity.

Rescale fields to unit intensity spacing. Write the levels as t through t+D with D=N−1. For each quartet let C be its mean and y=C−t. Opposite intensities sum to 2C. Their differences give the real and negative imaginary components of P=4 conjugate(r) F, a Gaussian integer. With m=4|r|²>0 and U=|P|²,

    U = m(4C−m),      4I = |m+i^c P|²/m.

If all centers coincide, the positive absolute differences in opposite pairs are the odd integers 1,…,4L−1, each used once. They must pair into sums of two squares all equal to U. Modulo three each pair therefore contains the same number of multiples of three. But there are floor((2L+1)/3) such multiples, strictly between zero and L for L≥2.

Otherwise take two centers with offsets x<y. Then m=A/B in lowest terms, a ratio of the positive integers ΔU and 4(y−x). Each component of the larger-center P is bounded by 2 min(y,D−y) because opposite levels are symmetric about their center. Thus

    AB ≤ ΔU · 4(y−x) ≤ 32 y min(y,D−y)² ≤ 4D³.

The last product increases up to D/2 then decreases. Yet 4AB I=|A+i^c B P|² is an integer sum of two squares. Each prime p≡3 mod 4 with 2p≤N must divide AB. Otherwise these integers form a progression with step invertible modulo p. In the first 2p terms two multiples of p occur p steps apart, so at least one has p-adic valuation exactly one. This contradicts the elementary sum-of-squares property (−1 is a nonsquare modulo p, so p must divide both components).

For N=64 the required product 3·7·11·19·23·31=3,129,357 exceeds 4·63³=1,000,188. This case needs no computation or asymptotic estimate. For all N≥64 put X=N/2. `python3 primecheck.py > primecheck.log` checks every even X from 32 through 256 by trial division. The product through 256 already exceeds 4(2·10^10)³. For X≥10^10 apply [Ramaré and Rumely, Theorem 1, p. 398](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2) for modulus four, residue three and ε=0.004560. The log product is at least (1−ε)X/2, greater than log(32X³) at the endpoint and increasing faster thereafter.

For N=8,12,…,60 the remaining finite argument is `python3 quartets.py > quartets.log`, also checking 4 and 64. Enumerate all a<b<c<d in 0,…,D with a+d=b+c. A quartet has coordinates (4y,U)=(2(a+d),(d−a)²+(c−b)²). A partition requires all points on a common line of positive slope m, or coincident. Anchor on each quartet containing zero. Split disjoint candidates by reduced slope from that anchor, including coincidences in every bucket. Recursively cover the least unused level by each remaining disjoint quartet. No cover exists for any tested N≥8. This is a finite exhaustive part of the derivation. The code uses integers throughout. The menu has no direct quartet partition operation.

The closest references located concern quadrature detection, pulse spacing (F3), and the explicit prime estimate above. The separation argument links their ingredients through the quarter-turn symmetry. Independent priority for the general theorem remains unchecked.

## F8 | Exact price of replacing subtraction by a strong reference

How close can a single intensity come to a prescribed unit-step ladder? Put m=4|r|², D=4L−1, and assume m≥4D². Minimize the maximum absolute error against t,t+1,…,t+D over the free offset t and fields, pairing in sorted order. For arbitrary L complex fields the optimum is exactly

    L(L−1)/m.

For L=16 this is 240/m. If the fields must arise from the adjacent equal-unit launch on a single four-site ring with arbitrary complex receiver weights, the optimum is **288/m**. This result concerns deviation from a calibrated ladder, distinct from maximizing the smallest gap.

**Rounding lemma.** It suffices to consider errors δ≤1/32 by the constructions below. Opposite intensities in each quartet have exactly equal pair sums, so opposite target pairs have equal index sums (difference ≤4δ<1). Each component of P in F7 is within 2δ of its target signed index difference. Actual centers span at most 2(D+2δ)²/(4m), using U=|P|². Thus target centers span less than 1/2 after adding 2δ. They lie on a half-step lattice, so coincide, necessarily at t+D/2. The target differences consequently pair all positive odd integers up to D, with signs and component order allowed. Write T for the resulting Gaussian integer approximation to each P.

Let e be the largest component error of P−T in that quartet. The maximum of its four level errors equals the absolute center discrepancy plus e/2, because each opposite pair has errors of the form center error ± half the component error. Replacing P by T changes its center by at most (4D+2e)e/(4m) ≤ e/2. Hence rounding never increases worst error for the original target. For exact T, optimizing t gives the range of squared norms divided by 8m.

**Unrestricted optimum.** Pair magnitudes smallest with largest, then proceed inward. This minimizes the maximum and maximizes the minimum pair sum of squares simultaneously. If smallest and largest have separate partners, pairing the extremes together and the two partners together puts both new sums within the old interval. Recurse. The extreme sums are 1+D² and (2L−1)²+(2L+1)², differing by 8L(L−1). Set F=T/(4 conjugate(r)) to attain the result.

**Adjacent-launch optimum.** Here P_ab=w_a+i^b w_(a+1) with the common reference factor absorbed. Rounding preserves this form. Within each a the two identities

    2P_1=(1+i)P_0+(1−i)P_2,   2P_3=(1−i)P_0+(1+i)P_2

and the neighbor identity P_a0−P_a2=P_(a+1)0+P_(a+1)2 have integer component residuals after rounding, bounded by 12δ<1. Hence they persist exactly, and w_a=(T_a0+T_a2)/2 reconstructs the wiring. The rounded alphabet is therefore among F4's 90 classes.
Within each class, quarter turns permute b on each edge, reversal swaps the endpoints while negating b, and simultaneous conjugation preserves the norm set. Individual reflections can change the norms. Fix one component orientation by simultaneous conjugation and enumerate the remaining eight possibilities per class. `python3 -B euler.py > euler.log` followed by `python3 -B defect.py > defect.log` gives a minimum squared-norm range of 2304 across all 720 cases. Class 9 mask 5 has extrema 1714 and 4018 with absorbed weights (1−7i,8+56i,3−5i,24+40i). Divide by 4 conjugate(r) for the physical dot coefficients. This attains 288/m, within the lemma's tolerance. The unrestricted formula is also checked by exact fractions at six group counts and three reference strengths each.

Correction retained in defect_initial.py and defect_initial.log. Checking only positive-component representatives gave 2432 and the provisional 304/m. Independent component reflections preserve the real alphabet, but they change which differences pair within each quartet. The expanded calculation above supersedes that value.

## F9 | Exact minimum span at fixed decision margin

For L≥2 arbitrary fields, prescribe a minimum adjacent intensity gap of one. With D=4L−1, m=4|r|²≥100D⁴, the minimum possible span is

    1 + m − sqrt((m−2)²−8m(L−1)) = D + 8L(L−1)/m + O_L(m⁻²).

The sufficient reference threshold simplifies the argument. This objective allows a nonuniform readout and fixes the decision margin directly. The coefficient for L=16 is 1920.

**Construction.** Use the opposite-pair differences p₁<…<p_(2L) as positive real and imaginary components of the P's in F7. Match index i with 2L+1−i. Write f(d)=d−d²/(2m). For i=1,…,L set d_i to the smaller root of f(d_i)=f(2)+4(L−i), set s=2+d₁ and use components (s−d_i)/2 and (s+d_i)/2. Thus p₁=1, d_L=2. For the two levels associated with magnitude p_j, the center is m/4+U_j/(4m), where U_j is the sum of squares in its pair. The two signs give levels center ±p_j/2. Unit gaps on both sides require

    p_(j+1)−p_j ≥ 2 + |U_(j+1)−U_j|/(2m).

The construction has equality by the recurrence for f. Its excess span E=d₁−(D−1) satisfies E=((D−1)²−4)/(2m−d₁−D+1)≤D²/m since d₁<D by substitution.

**Why the matching is forced.** Any competitor at least as good differs from a unit ladder starting at its first level by at most D²/m. F8's center argument forces symmetric target ranks. The actual positive differences p_j are therefore the odd targets h_j=2j−1 plus errors in [0,E] by the unit gap condition (here E denotes the construction's upper bound). The span is p_(2L). Summing the displayed inequalities bounds the total variation of the U sequence by 2mE. Replacing p by h changes each U by at most 5DE and total variation by at most 10D²E. Since 2mE=(D−1)²−4+2(D−1)E+E², the integer variation at the targets is less than (D−1)²−4+1.

Here is the discrete matching lemma behind the result. For any pairing of 1,3,…,D let each entry carry its pair's sum of squares. Suppose 1 is matched with k. The prefix through k starts and ends at 1+k². Enlarge this prefix by its partners to get a closed set of 2J elements. Its maximum is at least H=4J−1≥k. Its middle two elements still lie in the prefix because at least one complete pair is there. The prefix carries every sum in this set, including a sum ≥H²+1 and one ≤(2J−1)²+(2J+1)² by pairing pigeonhole among the first J+1 elements. Its variation is therefore at least (H−1)²−4. The suffix adds at least D²−k². Together this gives at least (D−1)²−4+2(D−k).

Equality at the universal minimum forces k=D. It also forces the middle two to be paired, as any other pair among the first L+1 has strictly smaller sum. No pair can lie entirely left of the middle since it would reduce the minimum. All pairs cross the halves. The sequence must decrease weakly to the middle and increase weakly thereafter. Two increasing left indices cannot have increasing partners. Thus reverse pairing is unique. This establishes the matching for all competitors above.

**Continuous optimum.** With this matching write s_i,d_i for the sum and positive difference of paired components. Combining the two gap inequalities at mirrored positions gives

    d_i−d_(i+1) ≥ 4 + |U_i−U_(i+1)|/m + |s_i−s_(i+1)|.

Since U_i=(s_i²+d_i²)/2 and all s_i<m, the right side is at least 4+(d_i²−d_(i+1)²)/(2m). Hence f(d_i)≥4+f(d_(i+1)). Now d_L≥2 and f is increasing on the relevant interval. This gives exactly the construction's lower bound on d₁, and p₁≥1 finishes the argument.

Checks in FOUR: `python3 matching.py > matching.log` enumerates all pairings through L=8. `python3 span.py > span.log` checks a preliminary rational construction with the same leading coefficient. `python3 exactspan.py > exactspan.log` checks the radical construction with 90 decimal digits through L=32. These independent checks support the symbolic argument. The native menu lacks this matching and constrained receiver operation.

## F10 | A normalized gap optimum and its modular mechanism

With F6's unit launch and arbitrary Gaussian integer receiver of squared norm W≤2048, the largest minimum intensity gap after normalizing both vectors is **1/268**. A maximizing dot product has coefficients

    (15+15i, 3+3i, 2+19i, 3+9i, 7+10i).

Its W=1072, raw gap 12, and readings from 17 to 2249 all equal 5 modulo 12. This improves on F6's peak-optimal example under a different objective. Exact normalized gap is raw gap divided by 3W.

Reproduction: `g++ -O3 -march=native spacing.cpp -o spacing`, then `./spacing 2048 > spacing2048.log 2>progress2048` and `python3 -B checkspacing.py > checkspacing.log`. The 256 run is retained separately. The F6 cycle search now keeps sorted lists and merges them while checking gaps. Start with the verified 1/178 raw-gap-to-weight ratio. For an edge its endpoints and the reference cost e, so total weight is at least e+2. Seek only strict improvements. Enumerate opposite vertices i,k with i the least norm-ordered index in the cycle. The path through j must allow at least one further vertex costing norm(i). Intersect common neighbors in order, discarding paths whose gaps cannot improve at that cost. Compare each surviving path with all earlier paths until the combined weight exceeds the bound. The receiver list is sorted by norm, so all breaks are monotone. All incumbent updates are rechecked on 05. Weight bounds are computational choices.

### A local criterion for designing guaranteed separation

On an edge consider coefficients r,p,q. Multiplying the entire field by a quarter turn allows all three phases to vary independently. For an odd prime power M all sixteen intensities have the same **unit** residue modulo M iff two coefficients vanish modulo M and the other has unit norm. Indeed the phase average gives the sum of norms. Weighting by each inverse phase difference isolates the corresponding pair product with one coefficient conjugated (four is invertible). Constancy forces all such products to vanish. At least one norm must be a unit because their sum is a unit in this local integer ring. Its coefficient is invertible, forcing the other two to vanish. Conversely the condition suffices.

On a cycle this means either the reference alone survives or alternating vertices survive with the same norm residue and the reference vanishes. The latter requires even length. For modulus four, having an odd total norm sum is necessary and sufficient for constant odd readings, since a Gaussian integer with odd norm has norm one modulo four.

For modulus 2^h with h≥3 exactly one coefficient must have odd norm and both others must be divisible by (1+i)^(2h−3). To see necessity, a mixed difference turning two terms multiplies the cross product by (i−1) times its conjugate. Varying their initial phases shows that four times either component of the product is divisible by 2^h. Two odd-norm coefficients cannot coexist. Odd total parity leaves exactly one. Turning an even term alone against the sum of the other two shows that both components of its product with (i−1) and the conjugate sum are divisible by 2^(h−1). The sum has odd norm, giving the required exponent. Conversely the inactive terms' squared norms vanish modulo 2^h and their interference with the active term is invariant under quarter turns by the same difference identity. For a shared residue across edges check one phase setting on every edge.

In the displayed receiver r and the even-index ring weights vanish modulo three. Both odd-index weights have norm two modulo three. Every edge also has odd parity, giving five modulo twelve. Distinctness still needs checking. `python3 congruence.py > congruence.log` compares the local criteria with direct phase enumeration on all 305,372 ordered triples modulo 3,4,5,7,8,9,16 after independent quarter-turn reduction.

### F10 extension | Doubling the coefficient budget

Through W=4096 the maximum normalized gap is **8/2143**. The raw gap is 24 at W=2143 with dot weights (34+8i,1+9i,20+8i,12+8i,5+12i). Its relative advantage over the previous optimum is exactly 1/2143. Direct field outputs in checkspacing.log show it does not use a single residue modulo 24.

The wider search starts from the previous 12/1072 raw ratio. Compile spacing_wide.cpp and shard.cpp using the same flags as F10. The full command is `./spacing_wide 4096`. To reduce waiting time the actual calculation covered overlapping half-open reference-index ranges. Each invocation enumerates the same norm-sorted quadrant list, skips references above the diagonal, and searches all admissible receivers for its assigned references. The runs were

| Command | stdout | stderr | Coverage used |
|---|---|---|---|
| ./spacing_wide 4096 | spacing4096.log | progress4096 | 0–319 (progress reached 380) |
| ./shard 4096 320 720 | mid.log | mid.progress | 320–719 |
| ./shard 4096 720 5000 | high.log | high.progress | 720–1769 (progress reached 1780) |
| ./shard 4096 1770 2000 | bridge.log | bridge.progress | 1770–1999 |
| ./shard 4096 2000 5000 | tail.log | tail.progress | 2000–end |

The initial and high searches were interrupted after entering already covered ranges. Other shards finished. Every improvement is flushed before proceeding. The result uses the best incumbent across shards. The quadrant list has at most 64² positions by the coordinate bound. All runs stayed within the local allowance. No timing comparison is inferred.

## F11 | Tested samcalc 3.0 candidate, direct inverse without a table

`receiver.py` implements weight(n,j), observe(n,gate), decode(n,x) and compatible(n,plus,minus,error). Run `python3 -B receiver_test.py > receiver_test.log`. It loads 05 by resolved path. A K_(2,n/2) circuit alternates the two low vertices through successive high vertices. At even site 2h choose low vertex h mod 2. At odd site 2h+1 choose high vertex h. In a signed odd output x, the high digit is 2 floor(x/16)+1. The low digit is x minus eight times that digit. Their absolute magnitudes identify the vertices and the low vertex parity identifies which endpoint came first. Signs and magnitudes mod four recover the two phases. This takes a constant count of integer operations on O(log n)-bit operands with no stored gate table. The simulated n=4 action uses the full installed 9D operation. Longer rings use two active terms.

If each raw detector reading has bounded absolute error e, the difference divided by four has radius e/2. The exact rational interval decoder enumerates every odd level in that interval, clipped to the alphabet. Its semantics use only the difference, so separate common-mode information is discarded. At e<2 any reading generated under those error bounds decodes uniquely. At e=2 opposing errors can place the difference halfway between neighbors. The decoder retains both. Tests cover both worst directions at e=1999/1000 and 2 for every triple on nine lengths 4 through 1024, plus 80 sparse exact labels each at lengths 10^12 and 10^50. This tests index arithmetic, with no physical array at these lengths. The initial files receiver_initial.py and receiver_test_initial.py retain a mistaken 8n bound causing ValueError on valid outer levels. The corrected alphabet ends at ±(16n−1).

The most valuable calculator change here is an observable layer that takes a declared sparse preparation, detector coefficients, and a bounded-error readout and returns the complete compatible set. The prototype covers this family. General compilation for arbitrary sparse preparations, dynamic phase histories and detector calibration is a design proposal.

## F12 | All but one decision tie resolved with the same hardware

The original subtraction leaves 16n−1 neighboring midpoints ambiguous at per-detector error 2. Keeping both readings reduces this to three. Replace the weight 1+3i by 1−3i everywhere it occurs. This leaves **exactly one** ambiguous midpoint, optimal among designs with the same uniform odd alphabet and unit reference.

For signed output x and ring squared modulus U(x), the raw pair is (1+U+2x,1+U−2x). The maximum coordinate difference between two such pairs is |ΔU|+2|Δx|. Thus radius-two boxes intersect only for adjacent levels with equal U, then at a single point. The pair ±1 always ties because adding two to c negates the ring field. Reflection relabels phases at the affected vertices by negating their exponents while preserving all signed real values.

For a finite check valid at every n, partition positive levels as x=32h+1+2j with 0≤j<16. Compare U(x+2)−U(x). At fixed h parity and j the high real contribution is 32h+8 or 32h+24, and the imaginary high contribution has the other magnitude. Low signed components are constant. Thus U has leading coefficient 2048 in h² and each difference is affine in h, including the next-block boundary. `python3 -B tie.py > tie.log` evaluates at h=k,k+2,k+4 for each parity k and solves the integer affine equations on h≥0. Mask zero gives h=0,j=11 only, i.e. 23 and 25 plus their negatives. Mask one gives none. The last block boundary is omitted for a finite ring. Negative levels follow by central reversal.

`receiver.py` now includes joint and reflected_joint. Run `python3 -B joint_test.py > joint_test.log` and `python3 -B reflected_test.py > reflected_test.log`. They test all adjacent ties at nine lengths up to 1024. This directly exhibits the information carried by the sum of the readings after the difference has been retained.

## F13 | Exact tolerance to independent gain errors

Keep F4's uniform odd quadrature alphabet at n=4 but allow arbitrary positive reference amplitude r. For a signed label x put U_x=|z|². Raw readings are r²+U_x±2rx. Permit independent multiplicative errors of magnitude at most ε in each raw reading, with no additional noise. Distinct uncertainty boxes remain disjoint for all labels if ε is strictly below the best threshold

    sqrt(1022)/572 = 0.055889396374… .

The maximizing reference is r=√1022. Two representatives attain this among the 720 relative orientations, both with weights (29−31i,4±12i,33+35i,20+28i). Multiplicative robustness selects different orientations from the strong-reference ladder objective F8. At the threshold the opposite-label pairs ±1 and ±3 touch. Absolute calibration of the nominal outputs is assumed.

**Certificate.** For two positive readings a,b, their relative-error intervals first meet at |a−b|/(a+b). Each field has nonzero imaginary component because its quarter turns never give zero quadrature. Thus both readings are positive. For a label pair take the larger of the two ratios, then minimize over pairs. For r≥40, ±1 alone gives 2r/(r²+U₁)≤1/20. On [0,40] eliminate designs whose threshold cannot exceed t=55889/1000000. For a selected pair form the four signed numerator differences minus t times the corresponding sums. Each is a concave quadratic. If all four maxima on a closed interval are nonpositive, that pair rules out the whole interval. Otherwise subdivide. Pair selection at the midpoint is only a search heuristic. Each rejection uses exact integer endpoint or vertex comparisons. A depth exhaustion raises an error. A subset of pairs suffices for exclusion.

For 718 orientations the closed intervals cover [0,40]. For both survivors U₁=122 and U₃=2410. The ±1 and ±3 bounds are 2r/(r²+122) and 6r/(r²+2410). Their smaller value peaks at their crossing √1022 by monotonicity on the relevant sides. The bound exceeds t. Direct samcalc enumeration of all 64 outputs and exact comparisons in Q(√1022) on all 2016 pairs per survivor attain it.

After euler.py, run `python3 -B gain_certificate.py > gain_certificate.log` using gain.py and optimize.py. The log records the active pairs and the 05 TernaryBall interval at ternary scale 80. The first execution lacked an itertools.product import, corrected before reporting the certificate. gain.log is a preliminary reference sweep (False uses the independent error metric, True an exploratory ratio contrast). optimize.log is the preliminary dyadic search. Only gain_certificate.log is needed for the final bound.

## F14 | Losing absolute calibration changes the best design

Now allow an arbitrary unknown common positive gain on each observation as well as the independent relative errors. Among the same uniform quadrature designs the optimal independent-error threshold lies in

    0.009258739727 ≤ ε* ≤ 0.009258739778.

Representative 36 mask 4, weights (29+35i,4+28i,31−33i,12+20i), and r=853710653/16777216 attain the lower bound. The limiting pair is 33 and 23 or their negatives. This contrasts with the opposite-sign limitation in F13.

For positive reading pairs (a,b),(c,d), the ratio alone survives unknown rescaling. Their possible ratios overlap when the larger nominal ratio divided by the smaller is at most ((1+ε)/(1−ε))². Consequently optimize the minimum contrast T=|ad−bc|/(ad+bc), then convert ε=T/(1+√(1−T²)). Reversing a label negates its log ratio. Opposite-sign pairs of different magnitudes have log separation at least the smaller of the two corresponding sign-reversal separations. It suffices to test positive pairs and every sign reversal.

For labels i,j the contrast is

    2r |(i−j)r²+i U_j−j U_i| / (r⁴+(U_i+U_j−4ij)r²+U_i U_j).

For r≥256, ±1 gives less than 4/r. Search [0,256] by dyadic subdivision. On an interval bound the numerator by twice the right endpoint times the larger absolute affine factor at the two endpoints. Minimize the denominator as a quadratic in r². A single pair with an upper bound below the incumbent plus 10⁻¹⁰ excludes the interval. Otherwise subdivide or raise the incumbent at a midpoint. The incumbent only increases. Integer comparisons retain the enclosure across the 720 orientation cases.

Run `python3 -B projective.py > projective.log`, then `python3 -B projective_verify.py > projective_verify.log`. The latter recomputes every pair of actual samcalc outputs at the dyadic witness, verifies the exact lower bound and converts both limits using integer square-root bounds. The printed decimals are for display.

## F15 | An exact plateau between calibrated and uncalibrated detection

A common gain can be uncertain without changing the best independent-error threshold. Let both outputs be multiplied by the same unknown factor in [1−η,1+η], followed by independent factors in [1−ε,1+ε]. For every **0.020≤η≤0.025**, the optimal threshold ε* is the same **0.046062914618857…**. The optimal weights are (13+15i,20−36i,17+19i,28+44i) in the representative convention. The reference amplitude is r*=32.16408833434…. This is a model prediction for the F4 readout. Testing it requires calibrated bounds on shared and per-channel gain changes and access to both intensities.

For two hypothetical labels let A,B be their two log reading differences, g=log((1+η)/(1−η)) and e=log((1+ε)/(1−ε)). They can be confused exactly when [A−e,A+e], [B−e,B+e] and [−g,g] intersect. By the interval intersection property this is equivalent to both F13's contrast ≤(η+ε)/(1+ηε) and F14's contrast ≤2ε/(1+ε²). It suffices to test positive pairs and opposite pairs of equal magnitude. For different magnitudes write the two log readings as mean ± half difference. Reversing one sign changes the absolute difference of two positive half differences to their sum. Both |A−B| and max(|A|,|B|) can only increase.

**Optimality calculation.** At η=0.020, use t=0.04606284. As before r≥256 cannot beat t. For each other interval find a pair with both contrast upper bounds at or below the two thresholds throughout the interval, or subdivide. This uses the exact F13 quadratic and F14 rational tests simultaneously. All but class 20 mask 2 are eliminated, and only r in [32,33] need be considered for it. At the survivor the ±1 pair limits ε to 2r/(r²+362), decreasing on this interval. The ratio contrast of labels 47 and 43 is

    D(r)=(8r³+11472r)/(r⁴−2336r²+8255780).

It increases throughout [32,33] by differentiation (integer lower bound on derivative numerator in plateau.py). Its F13 calibrated contrast cannot give an independent tolerance above 0.046 on [32,32.165] at this η. Hence the two bounds meet optimally at the unique crossing D(r*)=2v/(1+v²), v=2r*/(r*²+362), in [32,32.165]. This gives the reported threshold v. For r above the crossing use ±1, below it use 47 and 43.

At η=0.025 the same design and root still attain v. The limiting ratio pairs are ±1 and the pair 47,43 with its negative. On the entire rational root bracket each of the other 2013 pairs is separated by the ratio or raw criterion at the upper bound for v. Monotonicity in η now covers the entire interval. The plateau comes from a ratio limitation that common gain cannot worsen while other pairs retain slack. At η=0.015 and 0.030 the optimal thresholds instead lie within 10⁻⁷ above 0.047501656 and 0.044695188 respectively.

Reproduce with `python3 -B frontier.py > frontier.log` for 19 calibration settings (first column η in thousandths, second lower bound, then design, r and limiting pair). Each reported lower bound is rounded down in billionths. The upper search adds 10⁻⁷. `python3 -B plateau.py > plateau.log` gives the separate certificate including an 80-step rational root bracket and all 64 samcalc fields. The interval endpoints 2% and 2.5% delimit a certified subinterval. The endpoint calculation follows.

### F15 extension | Maximal plateau

The constant optimum extends left to η between 2110333697/107374182400 and 8441334789/429496729600 (about 0.01965401412) and right to η about 0.02863057662585962. Run `python3 -B plate_edges.py > plate_edges.log`. For the left boundary repeat the analytic class 20 mask 2 bound down to η=0.019375. All competing designs below the lower v bracket at that η stay below by monotonicity. On the remaining designs bisect η, using a witness above the upper v bracket to raise the left endpoint and full interval exclusion at the lower v bracket to lower the right. The last competitor is class 28 mask 5 near r=40.399. In edges_first.py/log a strict exclusion assertion failed because the known optimum exceeds the lower bracket itself. The corrected procedure treats that design analytically as in F15 and excludes its exterior reference ranges separately.

For the right boundary, any design attaining v must still be optimal at η=0.020 by monotonicity. The strict crossing argument fixes its representative and reference uniquely. At that reference ignore pairs already separated at v by ratio alone. For every remaining inactive pair, let Z be the larger raw factor in either direction across the two channels, divided by (1+v)/(1−v). Its η threshold at v is (Z−1)/(Z+1). The minimum is attained at 57,61 and their negatives. Rational endpoint bounds are retained in the log. The three active pairs use the ratio constraint directly and retain threshold v independently of η in this regime.

## What to carry forward

The tile experiments identify a useful operation for samcalc 3.0. Given a set of still possible initial states and an intended binary split, return every physical measurement that agrees on those states, allowing the output labels to be exchanged. In the tested prototypes reroute.py and covered_route.py, that operation lets a planner change the route through the 24 orientations without changing which initial states it can distinguish. It reduced the 12-answer reader from 48 turns to 20 with programmable settings. Restricting the same splits to a minimum repertoire of 22 settings gave a 22-turn reader.

The next calculation is to optimize the splits and the physical route together at 12 answers. For each candidate split, the planner would carry the remaining fault possibilities, incoming orientation and accumulated action for each possible byte. This joint optimizer is a design proposal. The current implementations give verified schedules and exact bounds for the restricted problems described above. The open question is how much physical movement the one-error guarantee itself requires.
