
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
