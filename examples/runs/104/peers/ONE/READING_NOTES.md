01_samcalc_v2_1.py — L154–188 outward rational and decimal inputs, L787 exact complex rationals, L1016 balanced product, L1064 newest-first recurrence. L2465–2589 BallMatrix solve rejects zero-containing pivots. Shifted LDL success certifies a lower bound. Failure alone cannot certify an upper bound. L2602 adaptive scale, L2946 receipt hash.
02_REPORT.md — Results bullets 1–5 distinguish unresolved pivots, worst-component width for exact Hilbert solutions, squared endpoint checks and denominator-dependent grid effects. Replay gives seeds and rational RHS construction.
03_REPORT.md — Phase and orientation histories describes ordered tree multiplication for fixed paths. Other probes, Geometry and Chaos show denominator clearing and centered squaring to resolve cancellation and dependency.
04_benchmark_general.py — L71–103 rational Hilbert RHS then interval solve and component containment. L186–244 Gaussian DFT, inverse and integer energy checks. Separate NumPy controls.
05_exact.py — L10–19 and 21–31 square scaled endpoints to verify one-grid-unit enclosures, undoing subtraction for tiny root differences.
06_stress.py — L22–49 logs exceptions and separates Fraction containment from numerical reference checks. L86–92 sweeps Hilbert systems with signed known targets across five scales.
07_paths.py — L21–36 binary powers, L40–62 adjacent rotation pairing, L64–90 centered logistic expression with independent sine check and integer width threshold.
08_order.py — L12–33 ordered quaternion tree versus independent scalar recurrence, L46–55 forward/reverse checks modulo sign.
09_paired.py — L3–30 shifted Schur elimination tests negative diagonals and strict negative two-row minors, then reorders positive pivots or returns unknown. L39–50 census controls at scales 5 and 12.
10_benchmark_rev6_kernel.py — L29–46 AST screens literals and calls, omitting implicit integer division to float. L50–68 Fourier reference and L156–191 cancellation sweep with scale 6d+36.
11_sam_gaussian_kernel.py — L8–14 and 87–122 shifted Hermite recurrence and Gaussian sum. L114–115 skips terms without explicit remainder. L125–178 finite trapezoid cross-check requires separate tail and mesh error accounting.
12_samcalc.py — Legacy replay only. L135 interval type, L751 recurrence, L1769–1784 midpoint pivot selection and zero guard. ReceiptLog L1862–1875 identifies 1.0. Use 01 for new work.
