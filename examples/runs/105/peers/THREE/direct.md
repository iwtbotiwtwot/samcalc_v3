
## T3-28 to T3-31 | Independent checks away from the asymptotic limit

Use N=6,k=1 as in T3-26, but move δ to 10^−2, 10^−3, 10^−4. A direct time propagation brackets a local maximum in each case. The correction 27/(8t) in the line tail accurately predicts the shift.

| δ | t₀ | corrected estimate | observed positive-to-negative derivative bracket |
|---|---:|---:|---|
| 0.01 | 804.60988 | 805.12616 | (805.1161,805.1261) |
| 0.001 | 12151.58515 | 12151.90203 | (12151.892,12151.902) |
| 0.0001 | 160235.06707 | 160235.29945 | (160235.2994,160235.2995) |

T3-28. Run python3 -B uniform.py > uniform.log. The first two columns of estimates use samcalc find_root on [2/δ,40/δ] for the leading equation and the corrected equation F=0 of T3-27. Both functions increase there and the root tolerance is 10^−20. The sign measurements use a separate calculation. For both folded ring and line generators G after drift removal use the Poisson series with mean μ=2t and transition P=I+G/2. This calculation uses no asymptotic tail formula for the dynamics. At the origin the update is half the neighboring value. Interior rows have weights 1/4,1/2,1/4 and the folded boundary uses C times the origin.

T3-29. At 54 trits the third case gave both signs a unit away but intervals straddling zero at offsets 0,±0.01 about 160235.2994. T3-30. Run python3 -B refined.py > refined.log for the same case with 72 trits and closer offsets. The signs at 160235.2994 and 160235.2995 are respectively positive and negative. These are local checks with no control_outcome returned.

The line uses packed integer slots of width bit_length(3^K)+4 and two shifts to sum the three stencil terms without carry. The mask removes the two bits from the next slot after division by four. Values beyond the highest occupied site are zero. Both recursions round down each step on grid 1/M, M=3^K. For the ring h_j=1+j satisfies Ph≤h since C≤7. The line admits the constant majorant one. Thus both origin values stay in [0,1] and each origin error is ≤j/M after j steps by induction. In n retained terms each relative Poisson weight starts at one at its mode and propagates outward by factors ≤1, so weight errors ≤n/M and their sum ≤n²/M. Renormalizing costs at most twice this sum as the mode supplies at least one. Together 6n²/M is ample for the signed difference including state error. The omitted Poisson tail n≥2μ costs at most exp(−μ/3) since exact signed differences are in [−1,1]. These allowances are included before the signs are read. No time grid interpolation is used.

T3-31. Independent native GEN3_PARAMETRIC_CHARPOLY task THREE_FOLD6 (folded.json, folded.submitted.json, folded.return.json) returned COMPLETED. For twice the folded generator shifted by twice identity, with g=C, the exact characteristic polynomial is

    x⁶+2x⁵−6x⁴−8x³+9x²+6x−2−2g = 2[D(x/2)−g].

The discriminant coefficients in ascending g are 102815744,3860480,−83447808,−4599808,16332800,1492992. This checks the spectral denominator independently at every drift. No control_outcome returned.
