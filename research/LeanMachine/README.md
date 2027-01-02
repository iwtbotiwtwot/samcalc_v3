# How much must Duck learn?

[Run 125](https://github.com/SAMresearchproject/Duck-Research-Exchange/tree/main/studies/DRX-000125) investigates sufficient evidence. [Run 126](https://github.com/SAMresearchproject/Duck-Research-Exchange/tree/main/studies/DRX-000126) asks when teaching can stop.

A policy tries distinct routes in order. A probe makes a chosen subset available and returns the first available route by name, or none. With k routes on the list and d possible routes, identifying the list takes exactly **min(k+1, d)** adaptive probes. Hide each winner until the response is empty or all routes have appeared. A route never observed could have been deleted. If every answer was positive, an unused route could still have been appended. See LM14.adaptive_lower and LM14.adaptive_upper.

For four routes the independent enumeration tests all 65 ordered lists. It takes 237 adaptive probes in total versus 650 with a fixed diagnostic panel. These counts measure probes. They do not estimate token savings.

## Reproduce

Use Lean 4.37.1 with the pinned Mathlib revision. From this folder run

```sh
lake update
lake exe cache get
lake build
python3 -IB replay.py
sha256sum -c SHA256SUMS
```

[DuckFinite.lean](DuckFinite.lean) preserves the four original Run 126 modules under LM14 namespaces. [DuckProofs.lean](DuckProofs.lean) combines LM13 A–E and the new LM14 extensions. Both files were compiled directly with Lean and the pinned dependency. [Axiom output](axioms.txt) covers all 63 public theorem declarations. The [finite replay](replay.txt) checks teaching coverage and fixed versus adaptive tests independently of the proofs.

Search for LM13.program_injective, LM13.factor_iff, LM14.consensus_iff, LM14.zero_modal and LM14.Budget.witness_insufficient. The last result gives a concrete example where the same nearest word leads to opposite feasibility decisions. These proofs cover their mathematical models. The model comparisons and parsing experiments are documented in DRX.
