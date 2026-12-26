### Full matching capacity in one scheduled layer

Independent row words coexist at maximum binary capacity **RC/2 arbitrary decisions on the RC/2 edges of M1**. Launch one coded R-bit word on each of the C/2 horizontal M2 bands (columns 2k+1 and 2k+2 modulo C). Give each endpoint of its symmetric launch the same symbol. M0 tests only zero pairs. At tick zero each vertex has exactly one nonzero input, hence sends 2/3 of its symbol vertically. At tick one every vertical gate reads the two symbols from its own band. The even and odd row edges use opposite columns. This partitions M1 into C/2 independent cyclic words. All preparations have the same directed intensities and norm 25RC. Every M1 Boolean pattern is attainable. The capacity here counts decisions of one matching, not the number of possible analog wave observations.

At the end of tick one, read B mod 3 minus one at each checkerboard-even endpoint. This exactly recovers the bit. Even after arbitrarily many further ticks, the simulator's existing first_open_tick variable equals 1 there iff the bit was one, since tick zero had no openings and this variable is set once. It is diagnostic storage separate from the evolving medium. Reading 06 returns only tiles_touched, an aggregate of this array. Exposing the array directly would give a low-cost exact decoder for the historical word. At two ticks tiles_touched equals twice its Hamming weight.

Run python3 -B dense.py, public.py and readers.py. dense.py exposes existing internal variables at return. dense.txt covers all 256 4×4 PROJ3 messages at two and eight ticks. On a 10×14 torus all three modes retained the 70-bit example in the first-open diagnostic at 24 ticks even though all 140 sites had opened by then. The example was also compared field by field with the stock return at two and 24 ticks.

**Temporary loss in the public readout.** public.py directly calls unmodified 06 at every horizon. public.json preserves all write-count arrays for the 4×4 PROJ3 canonical encoder with local feedback and no inventory. The number of distinct writes_2d snapshots over 256 messages is 128,231,256,255,256,256,256,256,256 after 2 through 10 ticks. A monotone cumulative count at each pixel thus admits nonmonotone information about the message. Only 01011001 and 11011001 coincide at five ticks. The former leads by one at sites 2,3,15 after four ticks, the latter catches up at all three after five, and the former leads again at 15 after six. Site numbers are row-major from zero, messages concatenate row words by increasing odd launch column.

|Elapsed ticks|Fewest individual counters for injectivity|Number of minimum subsets|Minimum Hamming distance using all 16|
|---|---:|---:|---:|
|4|11|1|1|
|6|8|45|1|
|8|7|431|4|
|10|6|42|3|

readers.py builds all pairwise difference supports, removes supersets of smaller supports and exhausts coordinate subsets in order of cardinality. A subset distinguishes every message exactly when it meets every support. readers.txt supplies a minimum subset for each row. The eight-tick full image can correct any one arbitrary count error and detect up to three. These distances describe the fixed finite code, independent of a noise distribution. Recovery from the public counts alone at larger sizes remains open.
