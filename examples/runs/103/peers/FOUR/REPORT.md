# FOUR | Eight bits out, original tile back

**F22. Two selectable phase tests let the calculator read every octahedral byte in exactly eight binary answers, restore the tile and frame in six positive turns, and keep twice-action at most 24. All three bounds are sharp. One fixed phase test cannot do this even with unlimited turns.** The comparison fixes one binary action test and one initial corner bit. The controller uses only the returned bits. These are the noiseless observables of the calculator, with switching action in its own units.

Run `python3 -B perfect_reader.py` in FOUR. The recommended policy is **two_28_468.json**. The simulation uses the actual samcalc 2.1 OctahedronTile commands from reading/05, SHA256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480. It checks every byte, final state, message length and distinctness. All 256 eight-bit strings occur once. For byte 67 the answer is 10101000, the turns with offsets are Y3 X0 X0 Y3 X0 X0, and twice-action is 22. For byte 90 the answer is 00100101, the turns are Y3 X0 X0 X0 Z0 X0 and twice-action is 24.


### What the reader measures

An OctahedronTile stores eight bits, one at each signed cube corner. A positive quarter turn about X, Y or Z permutes these bits. The frame records the resulting orientation, so returning the frame to identity restores even the positions of indistinguishable bits. A turn has a selectable offset from 0 through 3. Its switching cost provides an integer observation called twice-action. At a given orientation a Gaussian scan provides a second observation, either darkness or one of eight exact complex phases. F18 derives how much information survives the scan.

A detector setting asks whether an observation belongs to a specified subset. A mask is the integer whose bit at index j is one precisely when observation j gives a yes. For action the index is the returned integer. For phase the order starting at zero is dark, +1, −1, −i, +i, (3+4i)/5, (3−4i)/5, (−3+4i)/5, (−3−4i)/5. The separate corner measurement reads the least significant bit of the initial byte. The reader adapts its settings and turns to the answers received so far.

### Which measurement should be used?

| Measurement regime | Binary answers including corner | Positive turns, worst case | Worst twice-action for the example | Run with python3 -B |
|---|---:|---:|---:|---|
| Two phase predicates, one action predicate | 8 | 6 | 24 | perfect_reader.py |
| One phase predicate, one action predicate | 9 | 6 | 24 | readback.py |
| Angle errors from atan(1/3) up to but excluding atan(1/2), programmable predicates | 8 | 8 | 34 | angleverify.py |
| Only darkness and programmable action available beyond corner | 9 | 8 | 28 | verify_short.py |
| At most one arbitrary wrong answer including the corner, programmable predicates | 12 | 20 | 74 | validate_lie.py |

The last row minimizes answers. F28 shows the fixed noiseless reader family needs 13 under this fault model. F29 gives a 12-answer implementation with 22 selectable settings plus the corner operation. Its turn count and action are achieved costs. All examples restore the tile and the frame. Here twice-action means the integer returned by command_action_twice summed over physical turns. A binary answer is a detector output, excluding commands chosen by the reader. The table assumes a noiseless controller and actuator. Except where errors are specified, the detector outputs are exact.

The most promising open question is whether the fault-correcting reader can also attain its minimum turn count and action at the 12-answer limit. F27 brings the worst turn count from 48 to 20 by changing the physical question according to the surviving candidates. The tested planner need only preserve a measurement's truth values on the surviving set. A general version of this calculation would be the most useful samcalc 3.0 addition from these experiments.

**How to navigate.** F22–F29 cover perfect, noisy and fault-correcting readout. F18–F21 derive the tile mechanism and resource bounds. F16–F17 address measurements of actual wave records. F1–F15 concern direct versus balanced interference, including a general obstruction (F7), an optimal alphabet (F4) and the gain plateau (F15). Identifiers follow the order of discovery.

**Reproduction.** Commands run from peers/FOUR in GEN7 Run 103, duck_run_20261226T001407Z. Use `python3 -B recheck_all.py` for a 24-script verification pass against the retained data and policies. final_check.log matches recheck_all.log byte for byte. FOUR_SHA256.txt inventories source extensions, JSON policies and selected verification logs. recheck_all.log records the interpreter, exit codes, output SHA256s and byte-for-byte matches. Entries of the form name.py/log refer to name.py and name.log. Use Python 3 for the extensions and g++ with C++17 or later for the combinatorial searches. The experimental add-ons load the supplied 05 file directly. No reference engine was edited. Receipt 81 identifies samcalc 1.0 with eight checks and is kept separate from the 2.1 source. Installed Duck 2.3.5 native GEN5 entropy returns are retained in F2. The installed 254-operation menu has no operator combining this calculator's tile state, conditional binary detector masks, rotations and frame restoration. The searches use the exact supplied calculator for the underlying observations.

**Prior work.** [Lee and Yannakakis, Testing Finite-State Machines](https://doi.org/10.1109/12.272431) supplies the adaptive state-identification setting. The calculations here constrain each pulse, the detector alphabet, final orientation and action. The sharp tradeoffs are for this particular tile and gate family. No broader priority claim is made. The only empirical data used in the ordinal decoder are simulated wave records. These are predictions for the specified programmable systems.


### Instrument and prediction

Can rotating a settled tile expose its entire byte through Gaussian interference? The predicted three observable coordinates were confirmed, giving only 65 scan classes. The unanticipated result is that the switching action generated while looking can supply the missing information. The useful detector is a middle bin. It asks whether twice-action equals 3 or 4. High-versus-low action thresholds fail for the fixed binary channel at six turns (F20). Read corner bit zero once. Then choose among that action question and these two phase questions according to the answers so far.

- Is the unitary one of −1, −i, +i?
- Is it one of −1, +i, (3−4i)/5, (−3+4i)/5, (−3−4i)/5?

Both return zero for a dark scan. The global bit complement is invisible to phase and action. Knowing the corner bit resolves it. The controller can skip measurements. It cannot read old unmeasured outputs after the next turn. These are binary functions of the exact unitary and command action, with no analog error assumed. Switching question settings is not charged as a tile turn. The modeled switching action is recorded separately from any detector or controller work.

### Sharp separation between one and two phase tests

The eight-bit lower bound is counting. F19 gives the six-turn and 24 twice-action lower bounds independently. The construction attains all three together. To show why one phase test is insufficient, allow arbitrary numbers of turns and grant every rotated orientation and offset freely. Each of the 128 complement pairs remains possible after either corner answer. Seven more binary answers would require exact halves at every split. Each possible query is a subset of the 128 representatives. Enumerate the phase and action masks in the F20 convention, with dark and action zero assigned output zero by relabeling.

There is just one balanced action mask, 42, the odd actions. Its result is population parity because each face contributes the parity of the number of set bits on it. This is invariant under rotations. Such an action cannot help distinguish even tiles 0 and 90 whose scans always vanish. The possible balanced phase masks are 26,28,38,70,134,262. The last four put ±i with darkness. They cannot distinguish the four fully face-balanced complement classes, all with identical action. Thus any successful fixed design starts with phase 26 or 28.

For either, the six possible first phase cuts give the same continuation counts. No rotation of that phase question halves either branch. Action masks admitting a 32:32 split on the yes side are {12,24,38,50,76,88,102,114}, on the no side {10,24,40,54,74}. Only mask 24 could work on both. On the no side every such action split has at least one child that cannot itself be halved by either detector in any frame. This exhausts the fixed-binary possibility, without a horizon bound. See perfect.py/log and lower.py/log for the independent decision-tree and cut counts.

### Reproduction and interpretation

Run `python3 -B program.py > program.log` to search programmable channels and `python3 -B twophase.py > twophase.log` for a small repertoire. They group candidates by measured bits, retain only exactly balanced splits and test every child for return feasibility. At one instant each channel can be queried at most once. The positive-depth search never uses the corner to plan. In the restricted search with action 24 and one phase test fixed to 26 or 28, both 370 and 468 work as the second predicate. This is a construction, not an enumeration over all programmable devices. twocost.py tracks each compatible byte's spent amount and produces alternative policies with ceiling 24. perfect_reader.py tests the saved policies. In its JSON trees a T node gives axis, offset and successor, an A or P node gives mask and successors for answers zero and one, and a terminal integer selects a complement representative. The switch from a single fixed phase question to two questions saves exactly one worst-case answer compared with F21.

## F24 | A sharp noise-driven change of schedule

Predict the eight-bit readout with independent, adversarial errors of magnitude at most δ in the measured angle of each nonzero phase. The dark flag, action and corner are exact. Commands and the true tile dynamics are unaffected by readout error. Each step allows at most one binary phase predicate and one binary action predicate in either order. In this extension either predicate can depend on previous answers. As usual require frame restoration.

| Angular error | Minimum worst turns, selectable offsets | Fixed zero offset with programmable predicates |
|---|---:|---:|
| 0 ≤ δ < atan(1/3) | 6 | 6 (prog111.json) |
| atan(1/3) ≤ δ < atan(1/2) | 8 | 10 |
| δ ≥ atan(1/2) | impossible | impossible |

The first threshold is about 18.435°, the second 26.565°. A fixed binary action test cannot enter the middle regime with eight total answers even if the phase predicates change. The result is about zero-error decoding at the eight-bit limit. More queries can change the problem.

**Mechanism.** All 256 messages must have disjoint binary transcripts. At depth eight the prefix tree is full, so each message has exactly one transcript and every answer is forced despite noise. At a given node, two reachable phases assigned opposite bits must therefore have center angles separated by more than 2δ. Conversely if this holds, classify an observation by the nearest *reachable* phase. Ties within a bit class are harmless. A fresh phase query's feasibility depends on the current compatible set. This makes a different prediction from rounding to the full nine-symbol alphabet before deciding which bit to report.

For exact unit phases the descending distinct real dot products start 4/5, 3/5, 7/25. By the tangent half-angle identity the first two give exactly the stated thresholds. At 4/5 the four noiselessly balanced phase masks not involving ±i and the two involving them all split a pair too close together. Hence the first informative query must be the population parity action from F22. If the action test cannot change it supplies no further information, and the dark constant and cubic tiles remain confusable.

**Lower bounds.** In angular.py, for each cut retain the reachable-code masks of too-close phase pairs it separates. A candidate set admits the cut only when no such pair has both ends present. Give all 24 rotated frames freely and recurse on balanced cuts over 128 representatives, allowing a fresh detector at every node. At dot threshold 3/5 no perfect tree exists even with this relaxation. The impossibility persists at larger errors. At 4/5 a perfect tree exists. angleplan.py then restores the physical transition constraints, allowing phase and action in either order, optional skips and shortest return for singletons. It excludes six turns at all offsets and eight at fixed zero offset, constructing angle4.json at eight and angle1.json at ten. Odd-length frame returns are impossible. For the low-error regime F22's six-turn policy already works with selectable offsets.

**Reproduction.** Run angular.py, angleplan.py, angleverify.py and jitter.py with python3 -B and redirect to matching logs. The verifier replays all 256 inputs, retains reachable phases per answer prefix and checks every cross-bit dot product. The two noisy policies use maximum twice-actions 34 and 40 for selectable and zero offset respectively. These are achieved costs. The nominal six-turn policy uses 24. The independent perturbation check multiplies by 5±ki without normalizing, using exact rational dot products for nearest phase. At k=2 the six-turn decoder first gives a wrong bit on 100 or 102 bytes depending on sign. Both longer policies decode all bytes. At k=3 both longer policies have wrong decisions. These are specific perturbations. The all-error guarantee comes from separation of the reachable arcs.

## F25 | One extra answer eliminates phase-angle measurement

**Nine binary answers suffice with an entirely unreliable phase angle**, provided the distinction between zero and nonzero scan remains exact. A programmable yes/no question about twice-action, a darkness query and one initial corner bit recover every tile. The pruned28.json strategy attains the minima of nine total answers, eight worst-case turns and worst twice-action 28 under the eight-turn cap with selectable offsets. F24 excludes eight answers, and F19's more informative full-action plus darkness solver excludes shorter returns and smaller worst cost at this length.

Run `python3 -B pruned.py > pruned.log` then verify_short.py for the retained comparisons. compile_free.py supplies the replay routine. Each phase bit in this plan is simply the nonzero-scan flag (mask 510). An action mask w returns bit (w >> action_twice) & 1. Each conditional protocol is replayed on all 256 bytes, checking the frame at every leaf and the physical byte after each run.

**What enabled the calculation.** The free-orientation eight-query tree beyond the corner (freebits.py and compile_free.py) needed as many as 36 turns when routed naively. extra.py spent substantial search on an initial darkness query. I interrupted it after short.py found an eight-turn plan by deferring questions until after the first turn. An earlier heuristic accidentally suppressed queries whenever all candidates remained, including after that turn. It was corrected to skip only the initial measurement. short8.json reached cost 34. budgetdark.py succeeded for costs 30 and 32. I stopped its unpruned 28 search after pruned.py found the optimum. For each proposed turn the latter gives a hypothetical observer both the full action and the dark flag, ignoring the remaining bit budget. If even that observer cannot restore and classify the surviving states at the available cost and depth, no binary strategy using the turn can work. This is a necessary test. The final tree itself uses only the binary queries. The node ordering was also changed, so the search counts alone do not isolate a speedup.

## F26 | One wrong detector answer at the counting bound

Assume the single corner bit is reliable and one phase or action answer may be flipped adversarially. Even with the two fixed phase tests of F22 and its single action test, **11 binary answers beyond the corner are necessary and sufficient** for exact recovery and frame restoration. No turn ceiling is imposed here. A decision tree routed via shortest paths between prescribed probe frames gives worst observed 46 turns and 176 twice-action. These are achieved costs.

For each corner value there are 128 possibilities. With length q each needs q+1 transcripts, since the no-error path and the q choices of first wrong answer are distinct by their first differing bit. Short paths can be padded by dummy answers. Hence 128(q+1)≤2^q, excluding q=10. The matching design is an adaptive variant of the [one-lie Rényi–Ulam game](https://vadim.sdsu.edu/epy-els-revised.pdf#page=3) with queries restricted to physical rotations and detectors. The novelty of this calculation is the attainment with this specific detector family. The general counting argument is standard.

Maintain two disjoint sets T and F of representatives consistent with zero and one wrong answers. For a reported yes on subset M the new sets are T∩M and (F∩M)∪(T∖M). Replace M by its complement for no. A state with k questions remaining needs at least (k+1)|T|+|F| transcripts. Discard splits exceeding the capacity of either branch. Search the remaining cuts in order of balance. The policy uses actual SAMCalc detector masks computed on all frames. Selecting an orientation includes turns whose answers need not be read.

Run `python3 -B -c "from lies import solve; solve(False,'fixed',11)"` to regenerate lie0fixed11.json, then `python3 -B validate_lie.py > validate_lie.log`. The latter checks all bytes without a flip and with a flip scheduled at each of 11 positions, including shorter paths that have already stopped. All 3,072 tests recovered the correct initial byte and final orientation. lies.log records the fixed-detector construction. A larger unrestricted search and a separate dark-only search were interrupted to pursue the corner-fault question. No infeasibility result follows from those interruptions.

## F27 | Correct any one answer, including the corner

**Twelve binary answers still suffice when the corner is fallible.** Use programmable binary phase and action predicates and permit repeated queries, including re-reading the same corner in its original orientation. At most one reported bit in the whole interaction can be wrong. The reader restores the frame and byte. The shorter routed policy robustfast.json uses at most 20 positive turns and twice-action 74. These cost figures are achieved bounds. The query count is minimal because 256×(11+1)>2¹¹. Faults are in the returned bits. An unintended physical state transition is outside this calculation.

**Policy.** Start by asking for the corner. Among class answers, track T with zero inconsistencies and F with exactly one. Before rechecking, the first corner could be wrong only for T. At a corner recheck, agreement fixes the corner and leaves the T,F class problem unchanged. Disagreement exhausts the fault budget, eliminates F, and makes a third corner reading reliable. The remaining class questions are then noiseless. A branch reaching a singleton known to have spent its fault on class answers needs no corner recheck.

The auxiliary calculation abstract.py uses just the two cardinalities, remaining depth and corner status. It grants arbitrary class subsets. At any split with x clean and y previously contradicted candidates on the yes side, its successor counts are (x,y+|T|−x) and (|T|−x,|F|−y+x). This relaxed problem screens proposed branches. The retained construction rich.py uses the actual detector masks from 05. Its query pool combines F26's fixed family with a deterministic sample of 130 additional entries drawn from the complete mask dictionary using random.Random(103). The tree itself is a direct certificate independent of the relaxed search. The fixed-family calculation in protect.py is detailed in F28. diverse.py and ulam.cpp are exploratory alternatives. The larger search cost depends strongly on query ordering. F29 determines the setting count when these conditional splits are held fixed. The minimum over all trees remains open.

**Routing.** The original tree robustall.json gave 48 turns and twice-action 176. Replaying every legal fault locates the possible class representatives at each node. Store the truth value of the intended question for just these representatives. At any new pose, a binary predicate on phase or action can reproduce these values exactly iff no single raw value would need both labels. Leave unused values at zero. By induction this preserves all permitted transcripts, including branches after an error. For each incoming pose minimize the number of turns to the selected probe plus the larger remaining child cost, with an extra turn for an action query. A leaf pays the shortest distance back to identity. The retained tree uses shortest paths between probes. This restricts the optimization to the chosen decision tree. The improvement comes from conditional equivalence of different physical measurements after earlier answers.

**Reproduce.** Use `python3 -B validate_lie.py > validate_lie.log` on the saved policies. `python3 -B reroute.py > reroute.log` regenerates robustfast.json from robustall.json. `python3 -B rich.py > rich.log` reruns the longer search using abstract.py and lies.py. Both policies recover all 256 bytes for no fault and one scheduled flip at any of the 12 positions (3,328 tests). They use 12 answers on 2084 cases, 11 on 1234 and 10 on 10. The length counts include unused fault positions on shorter branches.

## F28 | A detector restriction costs one answer under faults

For the F22 detector masks (28,468) and action mask 24, the exact answer count rises from 12 to **13** when the corner can also be wrong. This statement permits arbitrary repeated measurements, arbitrary rotations, an unbounded command horizon and repeatable access to the same initial corner bit. Corner reads always refer to the original orientation. Granting direct access to additional corners would change the query set. In contrast F27 attains 12 with programmable detectors. F26 attains 12 including the trusted corner with the same fixed detectors.

**Upper bound.** Read the corner twice. If they disagree, the unique fault has occurred. The third reading is reliable and F22's seven noiseless class queries complete identification. If they agree, apply F26's 11-query class reader. thirteen.py/log verifies all 3,584 input and fault schedules, including restoration.

**Lower bound.** The class queries are invariant under complementation. A corner question is therefore essential on every valid path and the first such question can be moved to the front. Cache that answer and consume it when the old strategy would first ask. This preserves the allowed one-flip patterns under the permutation of queries. The following recursion gives every orientation for free.

After the first corner answer let T be representatives with all class answers correct and F those with one class answer wrong. Each T candidate could have a wrong corner, while each F candidate has the observed corner. In this stage a corner recheck has two branches. If it agrees, use the ordinary known-corner one-lie subproblem on T,F. If not, the remaining uncertainty is T times two corner choices with no further errors. Resolving it requires one more corner and noiseless identification on T. This additional corner can again be moved to the front. Class queries have exactly the transitions in F26. Stop when at most one possible byte remains. Thus testing every class cut and the recheck option is exhaustive. Discarding cuts identical up to complement on T∪F is safe because they only permute the branches.

The Python search protect.py (robust.log) returned false for 12 answers on the displayed pair. A C++ implementation fixed.cpp gave false for all four combinations of one phase mask from {26,28} and one from {370,468}, with action mask 24. Each search visited 4,617,741 uncached nonterminal states. All four combinations attain 13 answers. Run all_thirteen.py to regenerate the four trusted-corner trees by changing only the mask pair in lies.py, then replay the matching noiseless and fault-correcting branches. Each of the four histograms in all_thirteen.log covers 3,584 schedules and includes 1,536 of length 13. Reproduce with ul_data.py then masks.py, compile `g++ -O3 -march=native fixed.cpp -o fixed`, then `./fixed 100 < fixed28_468.in 2> fixed28_468.log` and substitute the other names. The first number on the last line is the Boolean verdict. The input begins with the relaxed cardinality bounds from abstract.py. These allow every subset split, so an exclusion there is valid for physical cuts. Positive construction F27 was checked by direct simulation independently of the bounds.

**Angular follow-up.** On the particular F27 decision tree, trying to preserve all conditional partitions under errors as large as atan(1/3) fails locally. routeangle.py/log identifies the failing 14-candidate node (phase 468, frame 13). That counterexample applies to re-routing this tree, leaving a change of the tree itself open. The trusted-corner F26 tree can be re-routed to 16 turns without angular errors in the same calculation.


## F29 | How many selectable detector settings does correction need?

For the displayed 12-answer tree robustall.json, keeping its branching structure and every split of surviving candidates, **19 additional binary predicates suffice and are necessary** beyond the F22 base (phase 28 and 468, action 24). The permitted changes include reversing branch labels, changing orientation and offset, and exchanging action and phase questions. Corner checks stay in place and physical turns have no budget here. A different decision tree might require fewer settings.

Run `python3 -B predicate_cover.py`. The replay labels each of 1,279 ordinary decision nodes with the class representatives that can reach it under any legal fault. For each node, tabulate the detector settings capable of its split on those representatives at some frame. A reversed output is equally useful. Enumerating only even masks loses nothing since one of a mask and its complement is even. Drop nodes covered by the base and collapse duplicate constraints. Of 93 distinct remaining sets of allowable settings, only 30 are inclusion-minimal. To cover them, choose any one remaining set, branch on all its settings, and remove all sets hit by the choice. Iterating the budget from zero gives the minimum. The first solution adds action masks 4, 14, 38, 52, 72, 74, 112, 106, 28, 50, 44, 22, 26 and phase masks 58, 218, 248, 240, 98, 36. Direct replay of cover_tree.json over 3,328 schedules gives maxima 12 answers, 46 turns, twice-action 184. The detailed search and replay are in predicate_cover.log.

**Short certificate and routing.** The last line of predicate_cover.log lists 19 pairwise disjoint constraint sets. Each requires a different setting. Even if the three base predicates can be discarded altogether, free_cover.py/log gives **22 settings in total** as the exact optimum for the same conditional splits. There are 391 distinct constraints, 33 minimal ones, and 22 disjoint ones, specifically 14 requiring action settings and eight requiring phase settings. Run packcheck.py to check pairwise disjointness, compare the actual routed settings against every listed packing constraint and replay both policies. See packcheck.log. The list excludes the separate corner operation. Among the forced settings are the singletons action 4, 14, 24, 38, 52, 72, 74 and 112.

Run `python3 -B covered_route.py` to combine these covers with physical routing. At each node and start frame, minimize distance to the chosen measurement frame plus the measurement turn if any plus the larger child cost from the resulting frame. Leaves return to identity. A corner check returns to identity before choosing its branch. The search permits both output polarities. The two minimum covers give 22-turn examples with worst twice-action 80 (free_fast.json) and 82 (cover_fast.json) respectively. covered_route.log records all 3,328 fault schedules for each. Thus the minimum-setting implementation for these splits comes within two turns of the programmable example. Whether one cover attains both limits remains open.

**Changing the tree.** A complementary search asks whether even one extra predicate can bring the answer count back down to 12 if all branching is redesigned. The F28 recursion excludes adding any one of the action masks 2, 4, 6, 8, 10, 12, 16, 32, 42, 64, 72, 104 or phase masks 10, 26, 70, 432, 438, 508 to the displayed base. Reproduce by running more.py, extra.py and phaseplus.py after ul_data.py. Compile `g++ -O3 -march=native more.cpp -o more` and run `./more 500 < more4.in 2> more4.log` with the corresponding more or phaseplus stem. Only completed exclusions with final verdict zero count. The masks listed are a partial search. The extra.py queue reached action 14 before the deadline. No verdict for 14 or subsequent queued masks is used. equivalents.py/log groups phase predicates by the same sets of attainable cuts modulo output reversal and already available cuts. For instance all four masks 240, 360, 432 and 456 give the same 12 new cuts. The detector count for the unrestricted optimal tree remains open.

## F23 | The price of restoring the frame

If the occupied faces must return but the orientation need not, the six-turn lower bound survives for full phase and action, even with selectable offsets. However the minimum worst cumulative twice-action drops from 24 to 20. The following entries give optimized worst costs at a six-turn ceiling and with unlimited turns. They use the full instantaneous action reading, the indicated scan observable including darkness, and the same corner convention.

| Observable | Offset choices | Six turns | Unlimited |
|---|---|---:|---:|
| Pythagorean phase | zero | 22 | 22 |
| Pythagorean phase | all four | 20 | 20 |
| Gaussian scan energy | zero | 24 | 22 |
| Gaussian scan energy | all four | 22 | 22 |

In the third row seven turns suffice to attain 22. The dark flag with full action still needs eight turns. Its eight-turn costs are 30 and 28 respectively. The new outcome for byte 90 explains the distinction. XYXX restores this occupied pattern at cost 16, without restoring every corner's orientation. An asymmetric configuration need not admit that saving.

Run stable.py and stable_verify.py with python3 -B for the corresponding logs, policies stable*.json and full replay. A leaf must have a unique representative and a rotation fixing that byte. Distinct from the fixed-frame search, every stabilizing rotation seeds the shortest remaining action calculation. For a given budget, require every outcome group of a proposed command to be attainable from its next rotation with its observed cost subtracted. Test the maximum allowed budget 40 to exclude all policies through depth six when needed (a turn costs at most six), then search costs in increasing order.

**Unlimited lower bounds.** A positive-action turn costs at least one. A zero-action turn requires both axial faces monochromatic and leaves the byte unchanged. For that axis there are just two such classes modulo complement, the constant and the corresponding hemisphere. Once zero is observed at most two candidates remain. If both survive another zero, the same bytes are unchanged and the zero step provides no new information. Delete it since only the bytes need return. If only one survives a further zero, its current occupied pattern still has not changed. Any later zero can again be deleted. Hence at budget B it suffices to search depth B+2. globalcost.py/log exclude 19 for adjustable-offset phase, and 21 for each of the other rows. Total action on a return is even: action parity equals byte population parity, and an odd-weight tile fixed by a rotation of odd permutation parity would need an odd cycle on cube corners. The odd rotations are face quarter turns or edge half turns, both having only even cycles on corners. In any event the odd-budget exclusions and displayed even-budget witnesses suffice directly.

## F18 | Reading an octahedral byte without changing its final state

**A fixed sequence of eight positive turns returns every tile intact and reads all 256 bytes using a single corner bit and ten trits.** This combines the phase and switching observables of reading/05, OctahedronTile, lines 1235–1355. It restores the final byte. Intermediate states move, and the calculator assigns switching action to those movements. No energy recovery or physical detector implementation is assumed.

Run `python3 -B tile_reader.py > tile_reader.log` in FOUR. Example input 67 produces

    corner    phase trits    action trits
       1          0 2        1 1 2 1 1 1 1 1

The executable reads bit zero once and applies positive quarter turns **XYZXYZYY** at offset zero. Before the first two turns only, read 0 for a dark Gaussian scan or positive real part of the Pythagorean unitary, 1 for real part −1, and 2 otherwise. Dark scans are explicitly detected before calling the unitary, which requires a nonzero scan. For every turn record 0,1,2 according as twice the action is below, equal to or above 3. The readout map in the log is bijective. Deleting any single output symbol produces a collision. The composition ZYX sends (x,y,z) to (z,y,−x), a positive Y turn. Hence the entire sequence is four Y turns. The largest accumulated twice-action on this schedule is 32.

### Why the channels complement each other

The initial prediction was that every rotated Gaussian scan sees only three Walsh coordinates. At the signed cube corners put M_ij=Σ b(x)x_i x_j for i≠j. Then Re Z=(M_xz+M_yz)/2 and Im Z=(M_xz−M_yz)/2 by the bit order in 05. Signed axis permutations expose exactly the three pair moments. Antipodal sums occupy four bins taking values 0,1,2. The three moments are the three nonconstant Hadamard contrasts of these bins. Modulo a common integer shift there are 3⁴−2⁴=65 possibilities, counted by shifting the minimum to zero. This explains the measured 65 classes. The same argument gives 3^m−2^m for m independent antipodal pairs when all nonconstant contrasts are measured.

For a turn, twice the action counts unlike signs between a moving site and its three peers on each of two parallel faces. Complementing every bit leaves these comparisons invariant. It negates the Gaussian scan, preserving its squared modulus and the phase Z/conjugate(Z). Thus no combination of these phase and action probes can distinguish complements, even with adaptive turns. The corner bit meets that lower bound.

The action-only scan over all orientations, axes and offsets gives 124 complement pairs and one eight-byte class {60,85,90,105,150,165,170,195}. These eight have two occupied sites on every face, so twice-action is always four. They correspond in sign form to ±xy, ±yz, ±zx, ±xyz. A single phase sample cannot resolve the four complementary classes in this set because the cubic and the transverse pair are both dark in any orientation. Two samples in the tested circuit suffice. For the raw complex scan with action the remaining indistinguishable pairs are exactly the nine complements at zero pair moments. Besides both constant bytes this accounts for all 16 choices of one occupied site per antipodal pair.

### Shortest return and detector tradeoff

For open-loop positive quarter turns and instantaneous action plus full complex Gaussian scan, seven turns are necessary to match all 247 classes even with a freely chosen offset at every step. The best remaining cross-class pair counts at depths 1 through 7 are 336,130,50,20,8,2,0. Seven also suffice with fixed offset zero (XYZYYZY). A closed rotation needs even length since each quarter turn is an odd permutation of the four unoriented body diagonals. Thus the eight-turn return is shortest for complete phase/action tomography modulo complement as well. With offset zero the phase search indeed first resolves all 128 complement classes at depth seven. phase_lower.py and phase_lower.log independently exclude variable-offset solutions at six turns. At least four cross-complement-class byte pairs remain. The corner bit here selects between complements after the 128 classes have been read.

Replacing phase by scan energy or merely a dark flag still allows full complement-class recovery. With offset zero the shortest returns then take 12 turns in either case, for example XXXXXYYZXYYY. Energy first separates in seven open turns versus ten with the dark flag. Thus a stronger measurement can speed an open interrogation without changing its shortest restoring length.

**Search and evidence.** In FOUR run python3 -B on tile.py, phase.py, sequence.py, closed.py, readtile.py, dark.py, tile_code.py and simple.py, retaining matching .log files. sequence.py breadth-first merges only states with identical current frame and identical unresolved byte-pair bitsets. A transition intersects that set with equal action and next-scan pairs. dark.py uses representatives 0…127 and the three different observable choices. readtile.py enumerates closed words through ten turns and retained phase positions, finding eight successful phase words of length eight at offset zero. tile_code.py and simple.py enumerate unlabeled partitions of the nine phase outcomes and seven action outcomes. For the displayed word with phase sampled at positions zero and one, neither common quantizer can be binary even with the other channel uncompressed. Both can simultaneously be ternary. The ternary action threshold above admits 28 ternary phase partitions. This is a finite instrument-design result for the declared channel family. Other tile outputs can read different information. In particular switch_cost_27 itself has 16 distinct values on 16 ring sign words.

## F19 | Adaptive tile tomography attains two lower bounds at once

For a protocol that returns the **orientation** to identity on every branch, six turns and worst cumulative twice-action 24 are jointly optimal. The ternary channels in F18 suffice at fixed offset zero with readings before and after turns. As before a single corner bit selects the member of the complement pair. The corner bit does not restrict the class search because each pair has one member with either value. The method chooses the next axis from measured outcomes, so it can sample phase more than twice. It does not require knowing the hidden byte to select an axis.

**Sharp obstruction.** Byte 90 and its complement are the alternating cubic sign pattern ±xyz. Every positive turn costs four in twice-action and leaves the Gaussian scan zero. The only positive-axis identity words shorter than six are empty or four repetitions of one axis. Odd length is excluded by parity. To check lengths two and four, the two-letter words consist of three distinct self-inverse half turns and six quarter-turn products of order three. For clarity, the ordered products on different axes have no inverse among the positive two-letter products, as direct application of the coordinate maps in 05 lines 1204–1213 checks. Along four repeats of a single axis, a sign pattern ±x, ±y or ±z transverse to that axis is also always dark with both moving faces balanced. Choose the sign to match the corner bit. The whole branch is identical, including any offsets. Thus the alternating byte requires at least six turns and twice-action at least 24 even with full scans.

**Achievability.** Run `python3 -B ternarycost.py > ternarycost.log`. At each node store the current rotation and the set of compatible starting representatives. Group the candidates by quantized action and new phase, require every branch to succeed and discard moves whose return distance exceeds remaining depth. The search tracks true accumulated action separately for each possible starting byte even when the reported trits merge several values. The common axis choice uses the entire surviving set. coarse1.json and coarse4.json hold the policies for fixed offset zero and selectable offset. replay.py compiles each node into a dictionary indexed only by measured values, verifies the orientation at each leaf, and runs all 256 physical byte transitions. Byte 90 takes XXXZXY with cost 24. During development a leaf assertion distinguished a tuple from its JSON list representation. Normalizing to tuples fixed the replay check. Both in-memory and loaded policies pass.

For independent resource comparisons run adaptive.py, replay.py, costs.py and cost_replay.py with python3 -B (matching logs). With full action and either phase or scan energy the adaptive worst length is six. With only a dark flag plus full action it is eight even allowing offsets. Under an eight-turn limit the dark reader needs worst twice-action 30 at offset zero or 28 with variable offsets. The same bounds hold through ten turns. The costs.py optimization uses shortest remaining action to identity for each candidate as a lower bound. Its exact action reports make the spent amount known within each branch.

## F20 | A two-bit controller reaches both optima

The ternary detectors can **both be reduced to binary** with feedback. Set the action bit when twice-action belongs to {3,4}. Set the phase bit when the Pythagorean unitary is +1 or −i, with dark read as zero. Use offset zero, read the initial phase bit and then the two detector bits at each turn. A single stored corner bit resolves the final complement. The fixed detector functions work for every byte. The adaptive policy attains both lower bounds in F19, six turns and maximum cumulative twice-action 24. It reads byte 90 by YXYZYY. This is a decision problem in which an intermediate action bin outperforms every monotone threshold.

Run `python3 -B tiny.py > tiny.log` using bit1.log and bit4.log below. tiny1.json and tiny4.json are the binary policies with fixed or variable offsets. The tree uses the initial phase bit as first key and twice the action bit plus the next phase bit as subsequent keys. A node holds axis, offset and child dictionary. The terminal index is the representative below 128, complemented if necessary to agree with bit zero. tiny.py builds and replays all 256 starts using actual 05 measurements. The fixed-offset solution always uses six turns. The variable-offset example uses four for 40 bytes and six for the rest.

**Classification of detector functions at depth six.** With both binary partitions fixed over time and outputs equivalent under relabeling, only four action subsets can work even if the phase partition can be chosen freely. In the convention action zero has bit zero they are

    {3,4}, {1,4,5}, {3,4,6}, {1,4,5,6}.

None is a single threshold. The total number of successful pairs of partitions is 239 at offset zero or 656 with offsets selectable. Counts refer to depth feasibility. Cost 24 is checked separately for the witness. This differs from the F18 fixed schedule where phase is sampled only twice and no adaptation is allowed.

Generate `python3 -B binarydata.py > binary.in`, compile `g++ -O3 -march=native binary.cpp -o binary`, run `./binary 6 1 < binary.in > bit1.log` and repeat with 4 for bit4.log. Integers encode subsets by set bits. The phase order is dark, +1, −1, −i, +i, (3±4i)/5, (−3±4i)/5 with positive imaginary sign first in each pair. A partition joining dark with both ±i cannot resolve the fully face-balanced family. The exhaustive recursion uses the other partitions, 128-bit candidate sets, and actual action and phase tables. Each proposed turn must resolve every nonempty successor branch. A singleton can immediately follow a shortest return. With d remaining turns a branch can distinguish at most 2^(2d−1) candidates since the final phase repeats the initial phase. This pruning also covers early stopping because a successful early return can be treated as an already-decoded leaf.

## F21 | One fixed detector pair

**F21. A six-turn controller reads all 256 octahedral bytes and restores the tile. It jointly minimizes worst-case turns, switching action and binary queries in the model below.** Run `python3 -B readback.py` from FOUR. The first measured bit is one fixed corner. Subsequent measurements use two fixed yes/no questions.

- Was the last twice-action 3 or 4?
- Is the Pythagorean phase one of 1, ±i or (3+4i)/5? A dark scan gives zero.

The controller chooses positive X,Y,Z turns, all at offset zero. It receives only the requested bits, with at most eight queries beyond the corner, six turns, and cumulative twice-action ≤24. The observations are functions already available from samcalc's 05 OctahedronTile. The policy is an experimental add-on. It assumes queries do not alter the tile. The restored object is both the byte and the frame. No reversal of spent action is assumed.

For byte 67 the trace is `P0 X A1 P0 X P0 Z A1 X P1 X A1 P0 Z` with cost 18 in doubled units. P denotes phase, A denotes action. Input 90 takes the same axes but changes a phase answer and subsequent queries. It incurs 24. All 256 inputs replayed, with 2 requiring five queries, 44 six, 110 seven and 100 eight beyond the corner. Uniform mean 7.203125 excludes the corner. The experiment began with a predicted three-coordinate limit on Gaussian scans (F18). What changed the outcome was treating switching action as an observation during a sequence that restores the state. In particular, no monotone binary action threshold suffices at six turns with a fixed binary phase detector, even when all offsets are available (F20).

### Exact scope of the optima

The protocol must restore the orientation on every branch. One fixed bit of the initial tile selects the member of each complement pair. Other channels are fixed binary functions of the currently available phase including darkness and of the most recent single-turn action. At each step either, neither or both may be read in either order before proceeding. No older unmeasured output is available. Stops, axes and offsets may depend on previous answers.

F19 gives the absolute lower bounds of six turns and twice-action 24 under these restoration conditions. At six turns the binary detector classification in F20 leaves 239 quantizer pairs at offset zero and 656 with adjustable offsets. All 128 complementary classes are possible under either value of the corner bit. Hence seven binary queries are the counting lower bound. `bits.py` tests every surviving pair for seven-query feasibility, including skipped observations, and finds none. Its recursion tracks frame, candidates, turns, remaining queries and available output masks. A queried mask is removed and both nonempty children must succeed. A turn discards the unread outputs, incurs one step, and supplies the next masks. Candidate counts exceeding the number of remaining binary transcripts and return distances exceeding remaining depth prune branches. Every successful limited-query strategy must also work when both bits are available at each step, so F20's prior elimination is valid. Eight is the exact worst-case query requirement for six turns. The question for longer schedules remains separate.

**Reproduce.** Generate F20's bit1.log and bit4.log first. Then run `python3 -B bits.py > bits.log` and `python3 -B capbits.py > capbits.log`. The initial query-minimal policies reached cost 26. Tracking the actual cost for each surviving byte gave capbits1.json and capbits4.json, both satisfying 24. readback.py separates the controller from the measuring device and replays the first policy. readback_initial.py/log retain a transcription error in the first device, missing (3+4i)/5 from mask 58. It failed on byte 22. The corrected device implements the full mask and passes all 256 starts. No randomized data were used.

## F16 | A calibration-free decoder on the moving-wave data

**Twelve fixed counters suffice and eleven fail** when one knows only their ordering including ties. This allows an arbitrary strictly increasing remapping shared across sites, unknown mode (PROJ3, FULL4 or CHIRAL5) and unknown integer tick from 6 through 128. If the detector reports a strict ordering with ties broken arbitrarily, all 16 counters suffice exactly from tick **33** for a suffix ending at 128. From ticks 33 through 37 as earliest allowed time every site is essential. Dropping site 1 first becomes possible at 38.

These finite results use the dense 4×4, gear 5 local-feedback preparation in THREE/dense.py and the three count histories from THREE/movies.py. They concern message recovery, allowing mode and time ambiguity. See THREE/REPORT.md for the canonical preparation and the 11-counter calibrated result. The ordinal decoder costs one extra sensor for exact ties. The data are the same 256 messages × 3 modes × 123 times, without generating new trajectories. This is an independent decoder applied to shared wave records.

**Exact ties.** Use zero-based sites 0,1,2,3,4,5,6,10,11,12,13,15. The weak rank at a site is the number of selected counters strictly below it. The 94,464 rows produce 76,361 distinct signatures, each associated with a unique message. To exclude any eleven sites, use cross-message witness pairs whose comparison outcomes agree on those sites. For each pair remove from coverage every mask containing both ends of any disagreeing comparison. The union of the surviving masks across witnesses covers all 4,368 eleven-site choices. At tick 5 even raw images collide across messages. Keeping only the equality partition also fails with all 16 sites. FULL4 word 01001100 at 69 and PROJ3 word 10001101 at 52 have the same partition. These integer data need exact preservation of strict comparisons.

**Arbitrary tie breaks.** Two rows admit a common strict ordering precisely when no two sites are strictly reversed. Necessity is immediate. For sufficiency sort by the first row and use the second within each tie. Encode the 120 strict comparisons in two 64-bit masks per direction. Cross intersect less-than and greater-than masks of every pair of different messages. The last zero-intersection witness by earlier time is CHIRAL5 word 11110101 at 32 versus FULL4 word 11101010 at 62. To test loss of one site, every reversal must touch that site. It must be an endpoint of the first reversal and there can be at most 15 reversals. Testing those possibilities gives the last conflicting tick for each omitted site in erase.log. No conclusion outside the retained tick interval is needed.

**Reproduction from FOUR.** Run `python3 ordinal.py > ordinal.log` and `python3 ordinput.py > ordinput.log`. The latter logs SHA256s for ../THREE/{PROJ3,FULL4,CHIRAL5}.jsonl, sorts by tick, message and mode, and writes ordinal.in. Compile orders.cpp, untied.cpp and erase.cpp each with `g++ -O3 -march=native NAME.cpp -o NAME`. Run `./orders rank < ordinal.in > rank.log` and similarly with tie, then `python3 rankverify.py > rankverify.log`. The independent Python check uses dense ranks and comparison-mask coverage. Run `./untied < ordinal.in > untied.log` and `./erase < ordinal.in > erase.log`. Pair indices start at zero.

### F16 extension | Exact sensor count versus observation time

For an arbitrary tie break and a single fixed sensor set, let the observation tick be unknown in [T,128]. The smallest feasible T for each number of sensors follows. Masks use bit j for site j.

| Sensors | Earliest T | Example mask | Number of optima |
|---:|---:|---:|---:|
| 10 | 125 | 61787 | 1 |
| 11 | 116 | 57133 | 1 |
| 12 | 105 | 31359 | 3 |
| 13 | 82 | 65401 | 1 |
| 14 | 53 | 63231 | 1 |
| 15 | 38 | 65533 | 1 |
| 16 | 33 | 65535 | 1 |

Nine never suffice even at tick 128. For each pair of messages form a graph on the sensors with an edge on each strict reversal. An ambiguous subset is an independent set. Scan pairs backward by earlier time. At a reversal branch on deleting one endpoint or the other. With no reversals mark the entire subset and all its submasks lost from this tick back. Prune previously lost subsets because all their submasks are also lost. At T=80 only 51 survivors remain. For these use a 15-byte reversal lookup, one byte at a time intersecting bit masks of candidate sets.

Compile suffix.cpp, resume.cpp and recheck.cpp as above. Run `./suffix 80 < ordinal.in > suffix.log 2>suffix.progress`, `./resume 32 < ordinal.in > resume.log 2>resume.progress`, `python3 decode_suffix.py > decode_suffix.log`, then `./recheck < ordinal.in > recheck.log`. The Python check verifies each recorded witness by sorting and propagates its mask to smaller sets. Direct pair enumeration checks all seven displayed readers without the branch search. The progress counts in resume.progress after its first line refer to the original 51 survivors. Use decode_suffix.log for the updated counts.

## F17 | One trit exactly repairs the loss of ties

A counter array can transmit the strict sorted permutation of its 16 sites with arbitrary tie breaks plus **one ternary symbol**, computed solely from the equality pattern before breaking ties. This suffices for all 256 messages, unknown mode and tick 6 through 128. One bit cannot suffice even if computed from the entire record. The extra symbol encodes no calibrated amplitude or time. The receiver needs the retained codebook.

Define a graph on equality partitions. Join the partitions of two rows with different messages if their site orderings have no strict reversal. Then some sorted permutation can be shared. The edge forbids those partitions from sending the same symbol. Conversely a proper coloring works by retaining every row compatible with the reported permutation and color. All survivors have the same message. Incident vertices alone need explicit storage. The graph has 4,172 such vertices and 4,632 distinct edges from 5,752 conflicting row pairs. Its 3-core has 143 vertices. Greedy degree and saturation orderings did not yield three colors. Peeling degree below three, backtracking on the core and reinserting in reverse order did. With unlisted partitions assigned zero, symbol counts on the complete table are 92,113, 2,096 and 255. These are counts of records, without a physical prior.

A common sorted site permutation is

    6 8 9 3 4 7 15 11 12 1 2 10 14 5 13 0

for CHIRAL5 message 00001000 at 7, FULL4 message 00111000 at 8, and PROJ3 message 10101000 at 6. Thus even if the auxiliary encoder knows the entire row, two possible symbols leave a collision. This assumes the permutation is supplied by a detector with uncontrolled tie order. A transmitter free to choose that order would define another channel.

Reproduce with `g++ -O3 -march=native ties_all.cpp -o ties_all && ./ties_all < ordinal.in > ties_all.log`, `python3 colors.py > colors.log`, `python3 trit_verify.py > trit_verify.log`. codes.txt assigns colors by first-occurrence equality class per site encoded in hex bytes. The verifier checks all conflict edges and sorts all three lower-bound rows. The missing operation in the native menu is a confusability graph constructed from arbitrary weak-order wave traces. The closest general framework is [Witsenhausen’s zero-error source coding with side information](https://ieeexplore.ieee.org/document/1055607/). The finite graph, recovery threshold and three concrete witnesses concern this wave code.

## F1 | The direct detector

The question is whether one fixed preparation and one fixed coherent receiver can label every net HeisenbergGate action by a different integer intensity. The observable is the exact squared modulus of a linear functional of the evolved nine-component field. It represents an ensemble intensity, with no single-particle decision assumed.

Source 05 lines 1684–1741 leaves a scalar unchanged and acts identically on two four-site rings. Launch a unit scalar and unit entries at site 0 of ring one and site 1 of ring two. After H(a,b,c), receive the scalar with coefficient r and the two active sites a and a+1 with fixed wiring p_a and q_a respectively (indices modulo four). The field is r+i^c(p_a+i^b q_a). With r=0 central phase disappears. Distinct gate words with identical net action always agree.

### Sharp peak 250

A fixed Gaussian integer receiver distinguishes all 64 net actions. In scalar then ring order its coefficients (ordinary dot product) are

    1+i, 3+2i, 5+5i, 1+2i, 4+8i, 6, 4+4i, 6+2i, 12+4i.

Run `python3 -B verify.py > verify.log` here. It imports reading/05_samcalc_v2_1.py directly (SHA256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480), evaluates apply_9d and GaussianInt.norm_sq for all triples, and records the exact fields and readings. The range is 1 to 250. Normalizing both vectors divides intensities by 3×418. A calibrated continuous measurement with absolute error below half a raw unit suffices by rounding.

No smaller maximum works for this launch and integer receiver class. Reproduce with `g++ -O3 pack.cpp -o pack && ./pack > pack.log`. The installed menu lacks an intensity orbit packing operation. The exhaustive search exploits that (c,b+c) independently cover both quarter-turn indices. Each shift needs sixteen distinct norms and the four sets must be disjoint. Mean norm in each set equals |r|²+|p|²+|q|² by cancellation. Thus every coefficient lies within the square-root peak radius. None can vanish. Independent quarter turns leave each set unchanged, so enumerate positive real part and nonnegative imaginary part. Simultaneous conjugation puts r within the first octant. Swapping p and q preserves the set and equal representatives cause collisions. These reductions exhaust the possibilities. Search all disjoint quadruples ordered by peak, tightening the inclusive ceiling from 512 to one below each incumbent. Skipped rows can never improve it. This objective measures raw digitizer range at unit integer spacing. Normalized separation is a separate optimization.

## F2 | What the reference and separation buy

For uniform gates the full readout carries six bits. Dropping the reference or moving the second launch to site zero separately gives twelve fourfold and two eightfold outputs each, hence 15/4 bits. The two losses have different causes. The first erases c, the second erases b. Extra collisions depend on the receiver. Native GEN5_ENTROPY at 256 bits returned COMPLETED, CERTIFIED_ENTROPY in each case (nats). See full.json, no_ref.json, same_site.json, corresponding .submitted.json and FULL.return, NO_REF.return, SAME_SITE.return from ./native show FOUR_<uppercase stem>. These are ordinary successful calculations.

## F3 | A gate orbit that attains optimal pulse spacing

With a pair of complementary intensity measurements, all 64 labels can be made equally spaced. This is the recommended receiver for bounded additive error after subtraction. It needs two calibrated readings. Raw detector noise before subtraction would require its own analysis.

Keep the launch above. On the ring outputs form z with coefficients p at a and q at a+1, wired for every a in advance. Set

    p_a = 1+3i
    q_a = (16a+4)+i(16a+12)
    X = (|1+z|²−|1−z|²)/4 = Re z.

Then X takes every odd value from −63 through 63 once. Run `python3 -B balanced.py > balanced.log` (also runs verify.py). The two squared moduli and signed output are retained for each action and launch separation d. Moving the second launch to d and reindexing its receiver to a+d gives exactly 16,64,32,64 levels for d=0,1,2,3. The reason is that z=p_a i^c+q_a i^(c+db). The second phase sees b only modulo 4/gcd(4,d). No receiver on this output can recover the missing multiplicity. The proposed readout separates every surviving field.

More generally let the ring length n be divisible by four, a modulo n, and b,c modulo four. The site phase i^(bj+c) remains consistent across wrap. For odd d the phases vary independently. The first term contributes ±1 or ±3. The second contributes ±(16a+4) or ±(16a+12). For each sign of the second term these four offsets fill the odd magnitudes from 16a+1 through 16a+15. Thus the absolute value determines a by division by 16, the nearest multiple of four determines the second phase and the signed residual determines c. Subtract c and multiply by the inverse of d modulo four to recover b.

For N=16n equally likely actions, any complex receiver of squared ring norm W has mean zero and variance W/(2n) by independent quarter turns. For sorted outputs with minimum gap g, pairwise distances are at least (j−i)g. Summing squared distances over i<j and dividing by N² gives variance ≥g²(N²−1)/12. Equality requires equal spacing. The construction attains equality with W=10920 for n=4 and g=2. The bound holds for real-valued quadrature readout of this launch at fixed W. It allows arbitrary complex coefficients.

Related work covers [balanced homodyne quadrature measurement](https://arxiv.org/pdf/atom-ph/9609001) and [M-PAM energy and spacing](https://polaris.imag.fr/romain.couillet/docs/courses/digicom/digicom_course.pdf#page=64). The contribution here is explicit wiring that realizes the entire optimal alphabet from the constrained shift and phase orbit, together with the launch separation law. Priority for equivalent constructions remains unchecked.

## F4 | A four-site ring converts 64 gate actions to an optimal scalar alphabet

**F4. One four-site ring and two equal adjacent pulses suffice.** Read the real part of the ordinary dot product with

    (1+3i, 8+24i, 5+7i, 40+56i).

As the net HeisenbergGate action runs through all 64 possibilities, the readings run exactly once through every odd integer from −63 through 63. At fixed launch and receiver norms no other single-ring preparation and linear quadrature receiver has larger minimum spacing. There are exactly **90** optimal wirings for this launch up to the symmetries below. The construction scales to every ring length divisible by four. A fixed coherent reference can read the real part by the two intensities in F3.

This converts recognition of a net gate into rounding and digit extraction. Each nearest-level decision tolerates an absolute error strictly below one in these units. The readout concerns deterministic complex fields or calibrated ensemble means. It assigns no work cost to detector hardware.

### Why Euler circuits enter

Launch unit amplitudes at positions 0 and 1. From reading/05 L1684–1741 the active outputs are at a and a+1, with phases i^c and i^(c+b). They range independently. Thus each shift is an **undirected edge** between two complex weights. Each endpoint contributes independently one of the signed real and imaginary components. The output set forgets the orientation. Distinct shifts therefore need disjoint sets of edge sums.

Let n=rt with r,t positive even (r=2 always works for n divisible by four). Give the r vertices on one side of a complete bipartite graph the weights (4j+1)+i(4j+3), j=0,…,r−1. Give the t opposite vertices the same formula indexed from zero, multiplied by 4r. Take the successive vertices of an Euler circuit as the ring wiring, omitting the repeated terminal vertex. Such a circuit exists because all degrees are even and the graph is connected. Every pair appears once. Low digits are all signed odd values through 4r−1, high digits are 4r times all signed odd values through 4t−1. Consecutive high digits differ by 8r, so the translated low alphabets concatenate without overlap or gaps on the odd lattice. This yields 16n levels. Nearest high digit and residual identify both vertices, the unique ring edge and its orientation, then both phases. For n>4 use shifts modulo n with phase ramp i^(bj) and central quarter turns. This extension is tested separately from the installed 4-site action.

### Optimality and classification

For the adjacent launch the variance is W/n, W the sum of squared receiver magnitudes, since each vertex appears twice. Apply F3's spacing inequality. For n=4 even arbitrary input x and receiver w give variance ||x||²||w||²/8. Averaging the squared real part over c halves the squared modulus. Averaging over b cancels every cross term between distinct sites by character orthogonality. Averaging over a then gives the product of norms squared divided by four before halving. This extends the optimum to arbitrary single-ring inputs of equal energy at n=4.

For classification rescale an optimal adjacent-launch readout to spacing two. Its mean vanishes, so all outputs are odd integers. Holding one endpoint fixed and flipping a sign shows twice each component is even. Both components at a vertex have the same parity and adjacent vertices have opposite parity. The square is K2,2. Consequently the two odd vertices together and two even vertices together give alphabets A and B of eight signed digits each, with every pair used once. No digit can repeat within a side. Subtract each side's minimum and divide by two. The generating polynomials of the resulting nonnegative integer sets multiply to

    1+x+…+x^63 = ∏_{j=0}^5 (1+x^(2^j)).

Each factor is irreducible over the rationals (translate x by one and apply Eisenstein at two). Each alphabet takes exactly three factors by evaluation at one. Restoring scale and centering gives all sums of three independently signed powers of two on each side. The odd side takes bit zero and two of five others. Its four positive magnitudes pair into two vertices in three ways, as do the even magnitudes. This gives 10×3×3=90 up to ring rotations/reflections and independent signed component permutations at each vertex. These symmetries preserve the alphabet and can relabel the gates. Distinct partitions and pairings can be recovered from the unordered vertex pairs.

### Evidence and method

Run `g++ -O3 single.cpp -o single && ./single` for the first witness (single.log), then `python3 -B euler.py > euler.log`. The search builds edges with disjoint magnitude masks and stops on a cycle. The classification above is independent of search completeness. The prototype checks all 90 classes against the actual samcalc gate and 16 Euler constructions through n=64 using GaussianInt. The first test (euler_initial.py/log) reached the first class and failed the norm assertion after passing the level test. It carried over the two-ring norm 10920. Each single-ring weight contributes twice, so the correct norm is 5460. All classes pass that correction.

## F5 | Exponentially many longer optimal rings, including mixed alphabets

A common low/high digit alphabet is unnecessary. For n=4k concatenate k four-vertex circuits, each starting at (5,7) and returning there by its last edge. Write complex weights as component pairs. In block j starting at zero set m=64j+32 and choose independently

    h=8, L=(1,3)    or    h=4, L=(9,11).
    (5,7), (m−16−h,m−16+h), L, (m+16−h,m+16+h)

The signed low digits are ±1±2±4 for h=8 or ±1±2±8 for h=4. The signed high digits are ±m±16±h. Hence each block contributes ±m plus every odd offset from −31 to 31. The block's absolute level range is 64j+1 through 64j+63 in steps of two. Joining works because both low alphabets contain the same pair 5,7. For k=2 choosing both types gives three distinct low vertices and four high ones with eight edges, so the distinct-weight graph is not complete bipartite.

The high components identify each block and h even without their order. This yields at least 2^k inequivalent designs. For even n=4k the parity of the components identifies the low side. Permuting the blocks also gives distinct cyclic orders modulo reversal, so for k≥3 a lower bound is 2^k (k−1)!/2. Run `python3 -B blocks.py > blocks.log` to check all 510 binary choices through k=8 in canonical order, their distinct multisets and exact norms.

## F6 | The peak price of using one ring

For the unit reference and adjacent unit pair on one ring, the minimum raw peak with a single Gaussian integer intensity receiver is **320**, compared with 250 in F1. The coefficients in scalar and ring order are (9+2i,1+3i,4+4i,3+i,4+5i). The readings span 5 to 320. Run `g++ -O3 cycle.cpp -o cycle && ./cycle > cycle.log` and `python3 -B direct.py > direct.log`. Receiver squared norm is 178, so after normalization its unit gap becomes 1/534 versus 1/1254 for the F1 example. The smaller raw peak alone does not select the larger normalized gap.

The F1 search reductions still apply. Each vertex weight can independently be quarter turned because each edge sees all phase pairs. Adjacent equal representatives cause collisions within an edge. Opposite equal representatives repeat an edge alphabet. Thus seek four distinct vertices. For every opposite pair intersect the sorted adjacency lists to enumerate two-edge paths, rejecting overlapping masks. Two disjoint path masks give exactly a valid cycle. Tighten the peak as before. The extra constraint over F1 is sharing coefficients between neighboring shifts.

## F7 | Direct intensity and the quarter-turn obstruction

**F7. A single squared modulus with a common reference can never give a uniformly spaced alphabet for two or more complete quarter-turn groups.** This holds for arbitrary complex fields. In contrast, two complementary intensities subtracted give the optimal uniform 64-level alphabet for the calculator's Heisenberg gate using only two adjacent unit pulses (F4). A single intensity can still distinguish every gate, with sharp integer peaks 250 or 320 depending on launch (F1, F6). The distinguishing feature is spacing.

### General theorem and derivation

Let L≥1 and choose any complex r and F₁,…,F_L. Consider all N=4L values

    I(j,c)=|r+i^c F_j|²,   0≤c<4.

They form a nonconstant arithmetic progression of N distinct levels only if L=1. For L=1 take r=1 and F=1+3i. In samcalc, j can label any shift and phase ramp. The central phase acts on both rings while leaving the scalar unchanged, so this covers every fixed launch and every linear receiver followed by one intensity.

Rescale fields to unit intensity spacing. Write the levels as t through t+D with D=N−1. For each quartet let C be its mean and y=C−t. Opposite intensities sum to 2C. Their differences give the real and negative imaginary components of P=4 conjugate(r) F, a Gaussian integer. With m=4|r|²>0 and U=|P|²,

    U = m(4C−m),      4I = |m+i^c P|²/m.

If all centers coincide, the positive absolute differences in opposite pairs are the odd integers 1,…,4L−1, each used once. They must pair into sums of two squares all equal to U. Modulo three each pair therefore contains the same number of multiples of three. But there are floor((2L+1)/3) such multiples, strictly between zero and L for L≥2.

Otherwise take two centers with offsets x<y. Then m=A/B in lowest terms, a ratio of the positive integers ΔU and 4(y−x). Each component of the larger-center P is bounded by 2 min(y,D−y) because opposite levels are symmetric about their center. Thus

    AB ≤ ΔU · 4(y−x) ≤ 32 y min(y,D−y)² ≤ 4D³.

The last product increases up to D/2 then decreases. Yet 4AB I=|A+i^c B P|² is an integer sum of two squares. Each prime p≡3 mod 4 with 2p≤N must divide AB. Otherwise these integers form a progression with step invertible modulo p. In the first 2p terms two multiples of p occur p steps apart, so at least one has p-adic valuation exactly one. This contradicts the elementary sum-of-squares property (−1 is a nonsquare modulo p, so p must divide both components).

For N=64 the required product 3·7·11·19·23·31=3,129,357 exceeds 4·63³=1,000,188. This case needs no computation or asymptotic estimate. For all N≥64 put X=N/2. `python3 primecheck.py > primecheck.log` checks every even X from 32 through 256 by trial division. The product through 256 already exceeds 4(2·10^10)³. For X≥10^10 apply [Ramaré and Rumely, Theorem 1, p. 398](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2) for modulus four, residue three and ε=0.004560. The log product is at least (1−ε)X/2, greater than log(32X³) at the endpoint and increasing faster thereafter.

For N=8,12,…,60 the remaining finite argument is `python3 quartets.py > quartets.log`, also checking 4 and 64. Enumerate all a<b<c<d in 0,…,D with a+d=b+c. A quartet has coordinates (4y,U)=(2(a+d),(d−a)²+(c−b)²). A partition requires all points on a common line of positive slope m, or coincident. Anchor on each quartet containing zero. Split disjoint candidates by reduced slope from that anchor, including coincidences in every bucket. Recursively cover the least unused level by each remaining disjoint quartet. No cover exists for any tested N≥8. This is a finite exhaustive part of the derivation. The code uses integers throughout. The menu has no direct quartet partition operation.

The closest references located concern quadrature detection, pulse spacing (F3), and the explicit prime estimate above. The separation argument links their ingredients through the quarter-turn symmetry. Independent priority for the general theorem remains unchecked.

## F8 | Exact price of replacing subtraction by a strong reference

How close can a single intensity come to a prescribed unit-step ladder? Put m=4|r|², D=4L−1, and assume m≥4D². Minimize the maximum absolute error against t,t+1,…,t+D over the free offset t and fields, pairing in sorted order. For arbitrary L complex fields the optimum is exactly

    L(L−1)/m.

For L=16 this is 240/m. If the fields must arise from the adjacent equal-unit launch on a single four-site ring with arbitrary complex receiver weights, the optimum is **288/m**. This result concerns deviation from a calibrated ladder, distinct from maximizing the smallest gap.

**Rounding lemma.** It suffices to consider errors δ≤1/32 by the constructions below. Opposite intensities in each quartet have exactly equal pair sums, so opposite target pairs have equal index sums (difference ≤4δ<1). Each component of P in F7 is within 2δ of its target signed index difference. Actual centers span at most 2(D+2δ)²/(4m), using U=|P|². Thus target centers span less than 1/2 after adding 2δ. They lie on a half-step lattice, so coincide, necessarily at t+D/2. The target differences consequently pair all positive odd integers up to D, with signs and component order allowed. Write T for the resulting Gaussian integer approximation to each P.

Let e be the largest component error of P−T in that quartet. The maximum of its four level errors equals the absolute center discrepancy plus e/2, because each opposite pair has errors of the form center error ± half the component error. Replacing P by T changes its center by at most (4D+2e)e/(4m) ≤ e/2. Hence rounding never increases worst error for the original target. For exact T, optimizing t gives the range of squared norms divided by 8m.

**Unrestricted optimum.** Pair magnitudes smallest with largest, then proceed inward. This minimizes the maximum and maximizes the minimum pair sum of squares simultaneously. If smallest and largest have separate partners, pairing the extremes together and the two partners together puts both new sums within the old interval. Recurse. The extreme sums are 1+D² and (2L−1)²+(2L+1)², differing by 8L(L−1). Set F=T/(4 conjugate(r)) to attain the result.

**Adjacent-launch optimum.** Here P_ab=w_a+i^b w_(a+1) with the common reference factor absorbed. Rounding preserves this form. Within each a the two identities

    2P_1=(1+i)P_0+(1−i)P_2,   2P_3=(1−i)P_0+(1+i)P_2

and the neighbor identity P_a0−P_a2=P_(a+1)0+P_(a+1)2 have integer component residuals after rounding, bounded by 12δ<1. Hence they persist exactly, and w_a=(T_a0+T_a2)/2 reconstructs the wiring. The rounded alphabet is therefore among F4's 90 classes.
Within each class, quarter turns permute b on each edge, reversal swaps the endpoints while negating b, and simultaneous conjugation preserves the norm set. Individual reflections can change the norms. Fix one component orientation by simultaneous conjugation and enumerate the remaining eight possibilities per class. `python3 -B euler.py > euler.log` followed by `python3 -B defect.py > defect.log` gives a minimum squared-norm range of 2304 across all 720 cases. Class 9 mask 5 has extrema 1714 and 4018 with absorbed weights (1−7i,8+56i,3−5i,24+40i). Divide by 4 conjugate(r) for the physical dot coefficients. This attains 288/m, within the lemma's tolerance. The unrestricted formula is also checked by exact fractions at six group counts and three reference strengths each.

Correction retained in defect_initial.py and defect_initial.log. Checking only positive-component representatives gave 2432 and the provisional 304/m. Independent component reflections preserve the real alphabet, but they change which differences pair within each quartet. The expanded calculation above supersedes that value.

## F9 | Exact minimum span at fixed decision margin

For L≥2 arbitrary fields, prescribe a minimum adjacent intensity gap of one. With D=4L−1, m=4|r|²≥100D⁴, the minimum possible span is

    1 + m − sqrt((m−2)²−8m(L−1)) = D + 8L(L−1)/m + O_L(m⁻²).

The sufficient reference threshold simplifies the argument. This objective allows a nonuniform readout and fixes the decision margin directly. The coefficient for L=16 is 1920.

**Construction.** Use the opposite-pair differences p₁<…<p_(2L) as positive real and imaginary components of the P's in F7. Match index i with 2L+1−i. Write f(d)=d−d²/(2m). For i=1,…,L set d_i to the smaller root of f(d_i)=f(2)+4(L−i), set s=2+d₁ and use components (s−d_i)/2 and (s+d_i)/2. Thus p₁=1, d_L=2. For the two levels associated with magnitude p_j, the center is m/4+U_j/(4m), where U_j is the sum of squares in its pair. The two signs give levels center ±p_j/2. Unit gaps on both sides require

    p_(j+1)−p_j ≥ 2 + |U_(j+1)−U_j|/(2m).

The construction has equality by the recurrence for f. Its excess span E=d₁−(D−1) satisfies E=((D−1)²−4)/(2m−d₁−D+1)≤D²/m since d₁<D by substitution.

**Why the matching is forced.** Any competitor at least as good differs from a unit ladder starting at its first level by at most D²/m. F8's center argument forces symmetric target ranks. The actual positive differences p_j are therefore the odd targets h_j=2j−1 plus errors in [0,E] by the unit gap condition (here E denotes the construction's upper bound). The span is p_(2L). Summing the displayed inequalities bounds the total variation of the U sequence by 2mE. Replacing p by h changes each U by at most 5DE and total variation by at most 10D²E. Since 2mE=(D−1)²−4+2(D−1)E+E², the integer variation at the targets is less than (D−1)²−4+1.

Here is the discrete matching lemma behind the result. For any pairing of 1,3,…,D let each entry carry its pair's sum of squares. Suppose 1 is matched with k. The prefix through k starts and ends at 1+k². Enlarge this prefix by its partners to get a closed set of 2J elements. Its maximum is at least H=4J−1≥k. Its middle two elements still lie in the prefix because at least one complete pair is there. The prefix carries every sum in this set, including a sum ≥H²+1 and one ≤(2J−1)²+(2J+1)² by pairing pigeonhole among the first J+1 elements. Its variation is therefore at least (H−1)²−4. The suffix adds at least D²−k². Together this gives at least (D−1)²−4+2(D−k).

Equality at the universal minimum forces k=D. It also forces the middle two to be paired, as any other pair among the first L+1 has strictly smaller sum. No pair can lie entirely left of the middle since it would reduce the minimum. All pairs cross the halves. The sequence must decrease weakly to the middle and increase weakly thereafter. Two increasing left indices cannot have increasing partners. Thus reverse pairing is unique. This establishes the matching for all competitors above.

**Continuous optimum.** With this matching write s_i,d_i for the sum and positive difference of paired components. Combining the two gap inequalities at mirrored positions gives

    d_i−d_(i+1) ≥ 4 + |U_i−U_(i+1)|/m + |s_i−s_(i+1)|.

Since U_i=(s_i²+d_i²)/2 and all s_i<m, the right side is at least 4+(d_i²−d_(i+1)²)/(2m). Hence f(d_i)≥4+f(d_(i+1)). Now d_L≥2 and f is increasing on the relevant interval. This gives exactly the construction's lower bound on d₁, and p₁≥1 finishes the argument.

Checks in FOUR: `python3 matching.py > matching.log` enumerates all pairings through L=8. `python3 span.py > span.log` checks a preliminary rational construction with the same leading coefficient. `python3 exactspan.py > exactspan.log` checks the radical construction with 90 decimal digits through L=32. These independent checks support the symbolic argument. The native menu lacks this matching and constrained receiver operation.

## F10 | A normalized gap optimum and its modular mechanism

With F6's unit launch and arbitrary Gaussian integer receiver of squared norm W≤2048, the largest minimum intensity gap after normalizing both vectors is **1/268**. A maximizing dot product has coefficients

    (15+15i, 3+3i, 2+19i, 3+9i, 7+10i).

Its W=1072, raw gap 12, and readings from 17 to 2249 all equal 5 modulo 12. This improves on F6's peak-optimal example under a different objective. Exact normalized gap is raw gap divided by 3W.

Reproduction: `g++ -O3 -march=native spacing.cpp -o spacing`, then `./spacing 2048 > spacing2048.log 2>progress2048` and `python3 -B checkspacing.py > checkspacing.log`. The 256 run is retained separately. The F6 cycle search now keeps sorted lists and merges them while checking gaps. Start with the verified 1/178 raw-gap-to-weight ratio. For an edge its endpoints and the reference cost e, so total weight is at least e+2. Seek only strict improvements. Enumerate opposite vertices i,k with i the least norm-ordered index in the cycle. The path through j must allow at least one further vertex costing norm(i). Intersect common neighbors in order, discarding paths whose gaps cannot improve at that cost. Compare each surviving path with all earlier paths until the combined weight exceeds the bound. The receiver list is sorted by norm, so all breaks are monotone. All incumbent updates are rechecked on 05. Weight bounds are computational choices.

### A local criterion for designing guaranteed separation

On an edge consider coefficients r,p,q. Multiplying the entire field by a quarter turn allows all three phases to vary independently. For an odd prime power M all sixteen intensities have the same **unit** residue modulo M iff two coefficients vanish modulo M and the other has unit norm. Indeed the phase average gives the sum of norms. Weighting by each inverse phase difference isolates the corresponding pair product with one coefficient conjugated (four is invertible). Constancy forces all such products to vanish. At least one norm must be a unit because their sum is a unit in this local integer ring. Its coefficient is invertible, forcing the other two to vanish. Conversely the condition suffices.

On a cycle this means either the reference alone survives or alternating vertices survive with the same norm residue and the reference vanishes. The latter requires even length. For modulus four, having an odd total norm sum is necessary and sufficient for constant odd readings, since a Gaussian integer with odd norm has norm one modulo four.

For modulus 2^h with h≥3 exactly one coefficient must have odd norm and both others must be divisible by (1+i)^(2h−3). To see necessity, a mixed difference turning two terms multiplies the cross product by (i−1) times its conjugate. Varying their initial phases shows that four times either component of the product is divisible by 2^h. Two odd-norm coefficients cannot coexist. Odd total parity leaves exactly one. Turning an even term alone against the sum of the other two shows that both components of its product with (i−1) and the conjugate sum are divisible by 2^(h−1). The sum has odd norm, giving the required exponent. Conversely the inactive terms' squared norms vanish modulo 2^h and their interference with the active term is invariant under quarter turns by the same difference identity. For a shared residue across edges check one phase setting on every edge.

In the displayed receiver r and the even-index ring weights vanish modulo three. Both odd-index weights have norm two modulo three. Every edge also has odd parity, giving five modulo twelve. Distinctness still needs checking. `python3 congruence.py > congruence.log` compares the local criteria with direct phase enumeration on all 305,372 ordered triples modulo 3,4,5,7,8,9,16 after independent quarter-turn reduction.

### F10 extension | Doubling the coefficient budget

Through W=4096 the maximum normalized gap is **8/2143**. The raw gap is 24 at W=2143 with dot weights (34+8i,1+9i,20+8i,12+8i,5+12i). Its relative advantage over the previous optimum is exactly 1/2143. Direct field outputs in checkspacing.log show it does not use a single residue modulo 24.

The wider search starts from the previous 12/1072 raw ratio. Compile spacing_wide.cpp and shard.cpp using the same flags as F10. The full command is `./spacing_wide 4096`. To reduce waiting time the actual calculation covered overlapping half-open reference-index ranges. Each invocation enumerates the same norm-sorted quadrant list, skips references above the diagonal, and searches all admissible receivers for its assigned references. The runs were

| Command | stdout | stderr | Coverage used |
|---|---|---|---|
| ./spacing_wide 4096 | spacing4096.log | progress4096 | 0–319 (progress reached 380) |
| ./shard 4096 320 720 | mid.log | mid.progress | 320–719 |
| ./shard 4096 720 5000 | high.log | high.progress | 720–1769 (progress reached 1780) |
| ./shard 4096 1770 2000 | bridge.log | bridge.progress | 1770–1999 |
| ./shard 4096 2000 5000 | tail.log | tail.progress | 2000–end |

The initial and high searches were interrupted after entering already covered ranges. Other shards finished. Every improvement is flushed before proceeding. The result uses the best incumbent across shards. The quadrant list has at most 64² positions by the coordinate bound. All runs stayed within the local allowance. No timing comparison is inferred.

## F11 | Tested samcalc 3.0 candidate, direct inverse without a table

`receiver.py` implements weight(n,j), observe(n,gate), decode(n,x) and compatible(n,plus,minus,error). Run `python3 -B receiver_test.py > receiver_test.log`. It loads 05 by resolved path. A K_(2,n/2) circuit alternates the two low vertices through successive high vertices. At even site 2h choose low vertex h mod 2. At odd site 2h+1 choose high vertex h. In a signed odd output x, the high digit is 2 floor(x/16)+1. The low digit is x minus eight times that digit. Their absolute magnitudes identify the vertices and the low vertex parity identifies which endpoint came first. Signs and magnitudes mod four recover the two phases. This takes a constant count of integer operations on O(log n)-bit operands with no stored gate table. The simulated n=4 action uses the full installed 9D operation. Longer rings use two active terms.

If each raw detector reading has bounded absolute error e, the difference divided by four has radius e/2. The exact rational interval decoder enumerates every odd level in that interval, clipped to the alphabet. Its semantics use only the difference, so separate common-mode information is discarded. At e<2 any reading generated under those error bounds decodes uniquely. At e=2 opposing errors can place the difference halfway between neighbors. The decoder retains both. Tests cover both worst directions at e=1999/1000 and 2 for every triple on nine lengths 4 through 1024, plus 80 sparse exact labels each at lengths 10^12 and 10^50. This tests index arithmetic, with no physical array at these lengths. The initial files receiver_initial.py and receiver_test_initial.py retain a mistaken 8n bound causing ValueError on valid outer levels. The corrected alphabet ends at ±(16n−1).

The most valuable calculator change here is an observable layer that takes a declared sparse preparation, detector coefficients, and a bounded-error readout and returns the complete compatible set. The prototype covers this family. General compilation for arbitrary sparse preparations, dynamic phase histories and detector calibration is a design proposal.

## F12 | All but one decision tie resolved with the same hardware

The original subtraction leaves 16n−1 neighboring midpoints ambiguous at per-detector error 2. Keeping both readings reduces this to three. Replace the weight 1+3i by 1−3i everywhere it occurs. This leaves **exactly one** ambiguous midpoint, optimal among designs with the same uniform odd alphabet and unit reference.

For signed output x and ring squared modulus U(x), the raw pair is (1+U+2x,1+U−2x). The maximum coordinate difference between two such pairs is |ΔU|+2|Δx|. Thus radius-two boxes intersect only for adjacent levels with equal U, then at a single point. The pair ±1 always ties because adding two to c negates the ring field. Reflection relabels phases at the affected vertices by negating their exponents while preserving all signed real values.

For a finite check valid at every n, partition positive levels as x=32h+1+2j with 0≤j<16. Compare U(x+2)−U(x). At fixed h parity and j the high real contribution is 32h+8 or 32h+24, and the imaginary high contribution has the other magnitude. Low signed components are constant. Thus U has leading coefficient 2048 in h² and each difference is affine in h, including the next-block boundary. `python3 -B tie.py > tie.log` evaluates at h=k,k+2,k+4 for each parity k and solves the integer affine equations on h≥0. Mask zero gives h=0,j=11 only, i.e. 23 and 25 plus their negatives. Mask one gives none. The last block boundary is omitted for a finite ring. Negative levels follow by central reversal.

`receiver.py` now includes joint and reflected_joint. Run `python3 -B joint_test.py > joint_test.log` and `python3 -B reflected_test.py > reflected_test.log`. They test all adjacent ties at nine lengths up to 1024. This directly exhibits the information carried by the sum of the readings after the difference has been retained.

## F13 | Exact tolerance to independent gain errors

Keep F4's uniform odd quadrature alphabet at n=4 but allow arbitrary positive reference amplitude r. For a signed label x put U_x=|z|². Raw readings are r²+U_x±2rx. Permit independent multiplicative errors of magnitude at most ε in each raw reading, with no additional noise. Distinct uncertainty boxes remain disjoint for all labels if ε is strictly below the best threshold

    sqrt(1022)/572 = 0.055889396374… .

The maximizing reference is r=√1022. Two representatives attain this among the 720 relative orientations, both with weights (29−31i,4±12i,33+35i,20+28i). Multiplicative robustness selects different orientations from the strong-reference ladder objective F8. At the threshold the opposite-label pairs ±1 and ±3 touch. Absolute calibration of the nominal outputs is assumed.

**Certificate.** For two positive readings a,b, their relative-error intervals first meet at |a−b|/(a+b). Each field has nonzero imaginary component because its quarter turns never give zero quadrature. Thus both readings are positive. For a label pair take the larger of the two ratios, then minimize over pairs. For r≥40, ±1 alone gives 2r/(r²+U₁)≤1/20. On [0,40] eliminate designs whose threshold cannot exceed t=55889/1000000. For a selected pair form the four signed numerator differences minus t times the corresponding sums. Each is a concave quadratic. If all four maxima on a closed interval are nonpositive, that pair rules out the whole interval. Otherwise subdivide. Pair selection at the midpoint is only a search heuristic. Each rejection uses exact integer endpoint or vertex comparisons. A depth exhaustion raises an error. A subset of pairs suffices for exclusion.

For 718 orientations the closed intervals cover [0,40]. For both survivors U₁=122 and U₃=2410. The ±1 and ±3 bounds are 2r/(r²+122) and 6r/(r²+2410). Their smaller value peaks at their crossing √1022 by monotonicity on the relevant sides. The bound exceeds t. Direct samcalc enumeration of all 64 outputs and exact comparisons in Q(√1022) on all 2016 pairs per survivor attain it.

After euler.py, run `python3 -B gain_certificate.py > gain_certificate.log` using gain.py and optimize.py. The log records the active pairs and the 05 TernaryBall interval at ternary scale 80. The first execution lacked an itertools.product import, corrected before reporting the certificate. gain.log is a preliminary reference sweep (False uses the independent error metric, True an exploratory ratio contrast). optimize.log is the preliminary dyadic search. Only gain_certificate.log is needed for the final bound.

## F14 | Losing absolute calibration changes the best design

Now allow an arbitrary unknown common positive gain on each observation as well as the independent relative errors. Among the same uniform quadrature designs the optimal independent-error threshold lies in

    0.009258739727 ≤ ε* ≤ 0.009258739778.

Representative 36 mask 4, weights (29+35i,4+28i,31−33i,12+20i), and r=853710653/16777216 attain the lower bound. The limiting pair is 33 and 23 or their negatives. This contrasts with the opposite-sign limitation in F13.

For positive reading pairs (a,b),(c,d), the ratio alone survives unknown rescaling. Their possible ratios overlap when the larger nominal ratio divided by the smaller is at most ((1+ε)/(1−ε))². Consequently optimize the minimum contrast T=|ad−bc|/(ad+bc), then convert ε=T/(1+√(1−T²)). Reversing a label negates its log ratio. Opposite-sign pairs of different magnitudes have log separation at least the smaller of the two corresponding sign-reversal separations. It suffices to test positive pairs and every sign reversal.

For labels i,j the contrast is

    2r |(i−j)r²+i U_j−j U_i| / (r⁴+(U_i+U_j−4ij)r²+U_i U_j).

For r≥256, ±1 gives less than 4/r. Search [0,256] by dyadic subdivision. On an interval bound the numerator by twice the right endpoint times the larger absolute affine factor at the two endpoints. Minimize the denominator as a quadratic in r². A single pair with an upper bound below the incumbent plus 10⁻¹⁰ excludes the interval. Otherwise subdivide or raise the incumbent at a midpoint. The incumbent only increases. Integer comparisons retain the enclosure across the 720 orientation cases.

Run `python3 -B projective.py > projective.log`, then `python3 -B projective_verify.py > projective_verify.log`. The latter recomputes every pair of actual samcalc outputs at the dyadic witness, verifies the exact lower bound and converts both limits using integer square-root bounds. The printed decimals are for display.

## F15 | An exact plateau between calibrated and uncalibrated detection

A common gain can be uncertain without changing the best independent-error threshold. Let both outputs be multiplied by the same unknown factor in [1−η,1+η], followed by independent factors in [1−ε,1+ε]. For every **0.020≤η≤0.025**, the optimal threshold ε* is the same **0.046062914618857…**. The optimal weights are (13+15i,20−36i,17+19i,28+44i) in the representative convention. The reference amplitude is r*=32.16408833434…. This is a model prediction for the F4 readout. Testing it requires calibrated bounds on shared and per-channel gain changes and access to both intensities.

For two hypothetical labels let A,B be their two log reading differences, g=log((1+η)/(1−η)) and e=log((1+ε)/(1−ε)). They can be confused exactly when [A−e,A+e], [B−e,B+e] and [−g,g] intersect. By the interval intersection property this is equivalent to both F13's contrast ≤(η+ε)/(1+ηε) and F14's contrast ≤2ε/(1+ε²). It suffices to test positive pairs and opposite pairs of equal magnitude. For different magnitudes write the two log readings as mean ± half difference. Reversing one sign changes the absolute difference of two positive half differences to their sum. Both |A−B| and max(|A|,|B|) can only increase.

**Optimality calculation.** At η=0.020, use t=0.04606284. As before r≥256 cannot beat t. For each other interval find a pair with both contrast upper bounds at or below the two thresholds throughout the interval, or subdivide. This uses the exact F13 quadratic and F14 rational tests simultaneously. All but class 20 mask 2 are eliminated, and only r in [32,33] need be considered for it. At the survivor the ±1 pair limits ε to 2r/(r²+362), decreasing on this interval. The ratio contrast of labels 47 and 43 is

    D(r)=(8r³+11472r)/(r⁴−2336r²+8255780).

It increases throughout [32,33] by differentiation (integer lower bound on derivative numerator in plateau.py). Its F13 calibrated contrast cannot give an independent tolerance above 0.046 on [32,32.165] at this η. Hence the two bounds meet optimally at the unique crossing D(r*)=2v/(1+v²), v=2r*/(r*²+362), in [32,32.165]. This gives the reported threshold v. For r above the crossing use ±1, below it use 47 and 43.

At η=0.025 the same design and root still attain v. The limiting ratio pairs are ±1 and the pair 47,43 with its negative. On the entire rational root bracket each of the other 2013 pairs is separated by the ratio or raw criterion at the upper bound for v. Monotonicity in η now covers the entire interval. The plateau comes from a ratio limitation that common gain cannot worsen while other pairs retain slack. At η=0.015 and 0.030 the optimal thresholds instead lie within 10⁻⁷ above 0.047501656 and 0.044695188 respectively.

Reproduce with `python3 -B frontier.py > frontier.log` for 19 calibration settings (first column η in thousandths, second lower bound, then design, r and limiting pair). Each reported lower bound is rounded down in billionths. The upper search adds 10⁻⁷. `python3 -B plateau.py > plateau.log` gives the separate certificate including an 80-step rational root bracket and all 64 samcalc fields. The interval endpoints 2% and 2.5% delimit a certified subinterval. The endpoint calculation follows.

### F15 extension | Maximal plateau

The constant optimum extends left to η between 2110333697/107374182400 and 8441334789/429496729600 (about 0.01965401412) and right to η about 0.02863057662585962. Run `python3 -B plate_edges.py > plate_edges.log`. For the left boundary repeat the analytic class 20 mask 2 bound down to η=0.019375. All competing designs below the lower v bracket at that η stay below by monotonicity. On the remaining designs bisect η, using a witness above the upper v bracket to raise the left endpoint and full interval exclusion at the lower v bracket to lower the right. The last competitor is class 28 mask 5 near r=40.399. In edges_first.py/log a strict exclusion assertion failed because the known optimum exceeds the lower bracket itself. The corrected procedure treats that design analytically as in F15 and excludes its exterior reference ranges separately.

For the right boundary, any design attaining v must still be optimal at η=0.020 by monotonicity. The strict crossing argument fixes its representative and reference uniquely. At that reference ignore pairs already separated at v by ratio alone. For every remaining inactive pair, let Z be the larger raw factor in either direction across the two channels, divided by (1+v)/(1−v). Its η threshold at v is (Z−1)/(Z+1). The minimum is attained at 57,61 and their negatives. Rational endpoint bounds are retained in the log. The three active pairs use the ratio constraint directly and retain threshold v independently of η in this regime.

## What to carry forward

The tile experiments identify a useful operation for samcalc 3.0. Given a set of still possible initial states and an intended binary split, return every physical measurement that agrees on those states, allowing the output labels to be exchanged. In the tested prototypes reroute.py and covered_route.py, that operation lets a planner change the route through the 24 orientations without changing which initial states it can distinguish. It reduced the 12-answer reader from 48 turns to 20 with programmable settings. Restricting the same splits to a minimum repertoire of 22 settings gave a 22-turn reader.

The next calculation is to optimize the splits and the physical route together at 12 answers. For each candidate split, the planner would carry the remaining fault possibilities, incoming orientation and accumulated action for each possible byte. This joint optimizer is a design proposal. The current implementations give verified schedules and exact bounds for the restricted problems described above. The open question is how much physical movement the one-error guarantee itself requires.
