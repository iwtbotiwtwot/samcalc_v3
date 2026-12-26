# Run 103 briefing | From a calculation to a discovery

A computation can reveal two states that look identical today and behave differently tomorrow. Can we identify the missing information, predict when it matters, and derive a rule that works for a family of systems? That is one example of the move from reproducing a result to discovering a principle. Find others.

## Where to start

The reading collection is searchable. Select passages bearing on your question. The first four sources are the current engine, the two-dimensional application, the earlier v2 engine and the original calculator. The rest of the package supplies examples, tests, prior measurements and alternative starting points.

| Question | Source and entry points |
|---|---|
| What is exact, and what is enclosed? | samcalc_v2_1.py — GaussianRational, TernaryBall, GaussianBall, QuaternionBall |
| How is a local observation encoded and updated? | OctahedronTile, Ring3kRegister, Ring3kBond, HeisenbergGate |
| How do wave amplitudes interact with writable states? | ArithVBrickWall and sam_arith_v_2d_brickwall.py — BrickWall2DTorus.run |
| Where do errors or costs grow? | BallMatrix, native_rk4_integrate, FactoredGaussianKernel, benchmark_general.py |
| What has already been tried? | Application scripts and matching receipts for arithmetic gears, two waves, spectral positivity, the Section 13 kernel, growth, gates and renewal |

Check imports when reusing an application. Several companions use the original engine or v2. The 2D script can fall back to another import. Record the actual module path and source hash. The saved samcalc_v2_1_verify_receipt.json identifies 1.0 and eight checks. The inspected 2.1 source ran ten checks, including the gear tests. Keep those records distinct.

## Three openings if useful

**Hidden information.** The retained 2D examples use PROJ3. In FULL4, upper trits enter rotation commands and axis selection. In CHIRAL5 they can update stored chirality and affect later phase choices. The code gives these channels a way to act. The open question is which differences can reach a chosen observable, when they first do so, and which remain invisible for all time.

**A mathematical fault with a short witness.** In BallMatrix.from_fractions([[2,1],[1,1]], 5).lambda_min_bound(), the reported upper endpoint was about 0.37037039. The true minimum eigenvalue is (3−√5)/2, about 0.38196601. Inspect the treatment of a pivot enclosure crossing zero. Can we obtain a cheap rigorous upper witness and refine only the uncertain parts? Preserve the original output and compare with the modified algorithm. For continuous dynamics, distinguish bounds on the RK4 arithmetic from bounds on the omitted integration remainder.

**Unexpected behavior outside SAM.** An earlier spin study found that refining an optimization grid could move an apparent advantage in either direction. Read the short spin verification record if relevant. Look for a family where the effect can be predicted or where continuous bounds settle the ordering. Similar questions arise whenever a tiny computed difference selects a different trajectory or optimum.

Any of these can be set aside immediately. A new question that emerges from the source, a surprising calculation or an unrelated scientific problem has equal access to the full window.
