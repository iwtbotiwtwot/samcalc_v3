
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
