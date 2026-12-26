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
