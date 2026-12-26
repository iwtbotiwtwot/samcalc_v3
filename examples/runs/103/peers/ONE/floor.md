### Preparation tolerance and an optional W9 threshold (O20)

The original three-snapshot construction also tolerates arbitrary complex launch deviations ≤10^−8 on the driven links, with the other links exactly silent, one bad channel per site and ±0.008 pre-quantization error on the other two. To allow the same launch error on **every** link including dormant ones, a tested rule variant opens when

    |L+R|² − 2|L−R|² > τ,      10^−12 ≤ τ ≤ 55.

These are absolute powers in the stated launch units. Scaling all inputs by D requires scaling τ by D². The decoder is unchanged, using the original ideal templates and radius 0.009.

At tick zero intended openings have gap >55 and absent links have zero. python3 gate_margin.py 4 6 8 10 (gate_margin.txt) checks all subsequent relevant gates using the same local shape reduction. The M1 trial minimum at tick 1 is 500/9. In the third trial at tick 1 and at the target edges of tick 2, positive gaps are at least 122464/9, negative gaps have magnitude at least 40484/9. Remaining zeros at tick 1 come from vertices with no incident launch. These stay zero under supported errors. Other tick-2 gates can choose any nuisance phases allowed by the tables. The final gate cannot affect measured powers.

The initial sup norm is below 810. Each scatter multiplies both this bound and the perturbation bound by at most 5/3 provided the phase decisions agree. At tick 2 the respective bounds are 2250 and E=(25/9)10^−8. The W9 gap changes by ≤24·2250 E+12E² < 0.002. At a nominal double zero it is at most 4E² < 10^−12. This proves the needed gate decisions inductively. For nuisance phases choose the actual factors in the ideal table. At output the nominal bound is 6250, the error ≤(625/81)10^−8 and hence the power error <0.001. This fits the detector budget. Run python3 gate_floor.py (gate_floor.txt), with seed 103, exact integer scaling, simultaneous launch and readout faults and six shapes to 20×48. The three threshold choices 10^−12, 1, 55 and the supported-error original all recovered the state. The threshold changes the switch experiment too. A symmetric pulse now needs |e|>√τ/2. This gives a direct means of telling the two rules apart.

