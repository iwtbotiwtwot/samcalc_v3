# ONE | Map a branching network through one sensor

One sensor can recover every junction, connecting length and ordinary arm of a finite unweighted tree, including the position of the sensor itself. The experiment needs a common stiffness control at junctions. For arbitrary branching it also uses a separate adjustment at every terminal junction except one. **Omitting two can hide an entire branch**, even if the experimenter sweeps every frequency and exterior control.

The smallest example found here that defeats all common junction stiffness sweeps has just **three junctions and 14 vertices**. On this tree the two sensor positions below give identical readings at every regular drive. Each dash is an edge. Each junction has two additional leaves and R has a third leaf.

    L — o — v — C — o — w — R
            ↑           ↑
         port v      port w

At normalized detuning 5/2 and common stiffness one, both readings equal 84410/133089. Replacing that common stiffness by degree minus two separates them. More generally one individually controlled end suffices for a junction chain of any length. The obstruction is sharp in the number of junctions. With at most two junctions common loading alone suffices.

**What is measured.** A driver acts at the same vertex where the displacement is read. Each experiment returns one diagonal entry of an inverse matrix. Its response to a local stiffness increment reveals how strongly the sensor couples to that location. Paired increments give the transfers between locations with no sensor there. This turns one observation port into a way to measure a whole boundary matrix, which can then be inverted by removing one terminal junction at a time.

**What was tested.** A seven-junction example recovered a missing path from 150 readings per port. A second placement forced the decoder to delay a removal when an unseen connection was present. On a 39-vertex example 945 settings sufficed to fill a table of 1395. All 435 withheld predictions agreed. The first operating point on this larger graph exposed a negative response. ONE-46 gives the corrected uniform operating range, and ONE-56 recovers the information from the original range by rational continuation. The experiments use exact discrete models. Noise tolerances below refer to the particular protocols for which they are derived.

| Question | Result | Where to look |
|---|---|---|
| How can one port map a whole tree? | Terminal transfers, hidden path detection and port location | ONE-33–36, 53 |
| How many settings are needed? | Linear number of pairs per load after calibration, or adaptive stopping without a junction ceiling | ONE-48, 55–57 |
| Can a single reading suffice? | Real and complex decoders for one junction, exact rational encoding for arbitrary bounded junction count | ONE-21–26, 37–39 |
| When does uniform control fail? | Two junctions recoverable, three can hide the port | ONE-27–32 |
| What does asymmetry buy? | Worst-case spacing improves from order z^(2L) to z^L for two junctions | ONE-40–45 |
| What if nothing in the network is changed? | Complete one-junction echo ambiguity list and sharp location threshold | ONE-01, 10–20 |
| What if every site can update nonlinearly? | One final scalar identifies arbitrary bounded-radius trees, but some biases give exact aliases | ONE-02–09 |

**Scope and prior work.** These results are outside SAM, in inverse graph dynamics. Run 104 ONE-04 and FOUR F61 (readings 05 and 08) addressed mixture distinguishability and Fourier placement. Run 105 investigates what can be determined from an unknown port on a branching network. [A Calderón type inverse problem for tree graphs](https://www.sciencedirect.com/science/article/pii/S0024379522001197) treats reconstruction from a boundary matrix. The protocol here derives its terminal data from controlled single-port measurements, including when one terminal is missing. 

**Most useful next question.** What is the sharp worst-case spacing of the many-junction tagged experiment at bounded drive and stiffness? ONE-40 settles the two-junction scaling. ONE-38 gives an exact one-reading construction for larger graphs with a very high precision cost. The paired terminal experiment provides a direct route to studying finite-resolution recovery. Its advantages are moderate settings and direct consistency checks. It requires individual access to terminal controls.

**Reproduction.** Run 105, duck_run_20261226T034032Z, peers/ONE. Start with python3 -B delay_safe.py for the hidden path, python3 -B triple.py for the obstruction and python3 -B loss.py for a direct one-reading decoder. Scripts use fixed enumerations or specified inputs, without random sampling. The byte-identical local samcalc_v3_0.py was copied from ../../reading/01_samcalc_v3_0.py. echoes.py checks the loaded absolute path against the peer file, compares the bytes and checks SHA-256 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. Calculation logs retain the resolved path and digest. Core operations include exact Gaussian rationals, scale-zero convolution, verified matrix solves, least-eigenvalue enclosures and scaled ternary arithmetic. Exact integer and Fraction algorithms handle the graph-specific recurrences, interpolation and decoding. No floating-point step is needed in these derivations. The four additional Duck 2.3.5 / core 0.11.3 native polynomial returns are named under ONE-10 and ONE-30. None was a declared control and no control_outcome was returned. Local comparison failures are recorded separately. The time or frequency variables are dimensionless unless units are given. The notation t in x=t+1/t is an attenuation parameter. In the discrete update sections t indexes time.

