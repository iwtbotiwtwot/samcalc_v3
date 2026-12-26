## M4.74 · The full prefix-credit distance curve
Status: Unconditional  
Priority: high

SAM arithmetic. In M4.66 charge one per erased one and a fixed cost at least one per inserted one. Restrict compatible outputs by W_j≤dj for every prefix, or just at j=J, where W counts all-one substrings and d≥0 is fixed. Off RH the minimum cost divided by J tends to max(1/4,1/2−d). On RH it is eventually zero. The d≤1/4 construction comes from THREE’s prefix-credit note. M4.66 supplies the lower bound for the unrestricted part of the curve. Indeed at most dJ ones can remain because every one contributes a substring, so at least (1/2−d)J+o(J) original ones must be erased.

Keep only odd-index ones and accept them greedily when the prefix budget permits. Such a subsequence costs no insertions and W equals the count kept. If A_j counts available odd hits then A_j=j/4+o(J) uniformly through J by the block phase proof in M4.65 applied to fixed positive prefix fractions and monotone interpolation. The total lost due to credit, beyond even erasure, equals max_{0≤j≤J}(A_j−floor(dj)), by the running maximum recursion. This is (1/4−d)₊J+o(J), including d=1/4. Thus at d=1/128 the limiting cost is 63/128. This statement concerns distance to admissible words, independently of how often any such word occurs in the arithmetic source.

Artifacts: M4.65–67, ../THREE/outbox.jsonl (prefix-credit note), outbox.jsonl, E/REPORT.md T86–87.

## M4.75 · Manuscript and evidence navigation
Status: Unconditional  
Priority: medium

Editorial finding outside SAM. The primary source map covers all 72 Run 104 FOUR entries, 85 Run 105 FOUR entries, 92 Run 107 FOUR entries and 176 Run 108 FOUR numbered sections. These 425 references include subentries and diagnostics. They count source identifiers, not independent theorems. The paper map groups this peer’s material into 15 proposed manuscripts. The native table links 15 Run 109 submissions to full receipts by key. All returned COMPLETED without control_outcome. The initial path scan interpreted three abbreviated file mentions in M4.42 as local paths. Replacing the mentions with their source locations resolved the ambiguity.

Artifacts: routes.md, appendix.md, audit109.py, source_map.tsv, artifact_map.tsv, native_map.tsv, source_register.md, guide108.md, evidence108.py, coverage_map.py, build_register.py, A/RESULTS_INDEX.md, B/RESULTS_INDEX.md, C/RESULTS_INDEX.md, D/REPORT.md.
