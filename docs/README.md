# Start here

[Home](../README.md) · [Illustrated guide](SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf)

## What does SAM ask?

Suppose you see a wheel pointing down. Did it turn halfway to the left or halfway to the right? The final position alone leaves both possibilities open.

The **Substrate Accumulation Model** asks a related question about nature. What information about earlier interactions can a local physical system retain, and how might another system read it? The wheel gives us a small version of that question we can answer exactly.

## From two signs to one digit

Imagine a solid with eight triangular faces, an **octahedron**. Four faces form an upper ring and four a lower ring. Each face carries a plus or a minus. Look at one pair and record their difference using this table.

| Upper | Lower | Digit |
| --- | --- | --- |
| + | − | +1 |
| + | + | 0 |
| − | − | 0 |
| − | + | −1 |

This three-valued digit is a **balanced trit**. Even this first measurement loses something. A zero tells you that the faces agreed. It leaves their common sign unknown.

Rotate by a quarter turn and read again. Four readings give a record such as `(0, 0, 0, 1)`. Three choices at each position give 3 × 3 × 3 × 3 = 81 possible records.

## What survives the measurement?

The [first investigation](../examples/first-investigation/README.md) asks whether a wheel position and a second reading can recover the four digits. The [illustrated guide](SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf) explains where the arithmetic comes from.

| Pages | Question |
| --- | --- |
| 1–2 | How do the signs, turns and elapsed time determine the number? |
| 3–4 | Why 54 positions? What information can we recover? |
| 5–6 | When does a clock tick? How does depth change the time taken by a turn? |

## Words used by the software

- **Interval** — a lower and upper bound for a quantity. A narrow interval gives a more precise reading.
- **Phase** — here, one of four directions reached by quarter turns.
- **Peer** — one worker participating in a Duck investigation. In the offline example a short program does the work.
- **Target** — the question shared with every peer.
- **Report** — the written results from a peer. Duck gathers the reports into one file so you can compare them.

[Read the calculator guide](../SAMcalc/README.md) · [Read the Duck guide](../Duck/README.md)
