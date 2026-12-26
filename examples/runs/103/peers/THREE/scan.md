### Blind decoding across three dynamics and 123 read times

An 11-counter reader suffices to identify every one of the 256 dense 4×4 messages from **one** cumulative writes_2d image, even without knowing the elapsed time (6 through 128 ticks) or coupling (PROJ3, FULL4 or CHIRAL5). Ten never suffice over this set. Use gear 5, local feedback, default checkerboard, no inventory and the canonical encoder in dense.py. The reader assumes exact integer counts and that preparation family. This is exhaustively finite. No timing robustness beyond the tested interval is assumed.

Read row-major indices 0,1,2,3,5,6,7,11,12,14,15. Example:

    python3 -B decode.py 10 9 14 17 9 10 9 8 15 8 13

returns 10001001. All 94,464 word/mode/time cases produce 82,974 distinct projected tuples, each mapping to only one message. decode.py checks every lookup and without arguments cross-checks three stock runs (decode.txt). Starting at tick 5 is impossible even with all counters by the earlier collision.

|Allowed elapsed ticks|Minimum fixed sensors with mode and tick unknown|
|---|---:|
|6…128|11|
|8…128|10|
|16…128|8|
|64…128|7|

For each candidate subset, sort projected images and seek an adjacent equal pair with different messages. Every such pair excludes every subset of its full coordinate agreement set. Iterate by increasing cardinality skipping excluded choices. universal.txt lists solutions. For the first row a separate checker lower.py reads lower.json and verifies 3,497 agreement masks covering all 8,008 possible ten-counter subsets. The lower bound applies to any decoder of these fixed individual counters. A later reader can require fewer sites because cumulative writes preserve a trace of the dynamics, despite transient losses.

**Known time and mode.** Exact minimum-distance enumeration finds the earliest injective three-counter projections at elapsed tick 87 for PROJ3 (sites 8,12,15), tick 77 for FULL4 (0,3,10) and tick 77 for CHIRAL5 (2,3,4). These triples are unique at their respective first horizons. No pair works through tick 128. All 16 counters first reach minimum Hamming distance 11 at ticks 117,114,112 respectively, allowing five arbitrary count errors at those times. Neither distance nor sensor count can be assumed monotone.

Compute distances efficiently by marking the coordinate agreement mask for every pair of distinct messages and every subset of each such mask. A marked projection has minimum distance zero. For every unmarked mask S the distance equals one plus the smallest distance after deleting one member of S, since deleting a differing coordinate of a closest pair achieves this decrease and no deletion can decrease it by more. This recurrence handles all 65,536 subsets exactly. Pooling agreement masks from equal-time comparisons gives a fixed wiring for a known but variable timestamp (fixed.txt); this is a different question from blind decoding.

**Reproduction.** Run python3 -B movies.py MODE 128 separately for the three named modes. MODE.jsonl stores [message,128 count images] per line from a count-only trace hook. PROJ3 traces were checked against public.json for all 256 words at ticks 2…10. Run python3 -B with frontier.py, fixed.py and unknown.py each followed by PROJ3 FULL4 CHIRAL5. Then run blind.py, universal.py, witness.py, lower.py and decode.py without arguments. Corresponding .txt files preserve summaries. MODEdist.json gives [distance, representative mask, multiplicity] by elapsed time and sensor count. NumPy 1.26.4 indexes exact small integers and supports the finite enumeration after samcalc simulation. No random inputs.
