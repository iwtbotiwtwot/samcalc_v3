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

