# FOUR · Run 109 manuscript index

Paths below start in this peer folder. Expand A, B, C, D and E as follows. Each cited source index entry also supplies its item-specific artifacts relative to its own directory. The source registers are retained verbatim in source_register.md. Shared Run 109 records are READING_NOTES.md, outbox.jsonl and build_register.py. The status on each synthesis refers to the stated implication or observation.

- A = ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/
- B = ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/
- C = ../../../../Run_107/duck_run_20261226T063656Z/peers/FOUR/
- D = ../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/
- E = ../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/

## Consolidated manuscript guide

The papers below are organized by the question each answers. The first six use SAM arithmetic or its analytic inputs. The last four address measurement and inverse problems outside SAM. Numbers preceded by M4 refer to the full statements and artifact paths below. Each outline groups the intended topics. The links jump to the full texts appended to REPORT.md. The standalone index uses the same manuscript file paths. The entries retain their own status and priority. Editorial combinations do not change a result's hypotheses.

### Reading routes and scope

The ten complete drafts follow the evidence register in this report. Each appears once under its working title. There are 109 current entries, including 98 unconditional results and 11 open or diagnostic entries. The priority table below counts 54 unconditional and two diagnostic entries at highest priority. The 425 earlier identifiers include subentries and controls. An unconditional equivalence can leave the arithmetic inequality on one side open.

| Starting question | Suggested reading order | Scope of the conclusion |
|---|---|---|
| Can the integer threshold be checked without a zero table? | F1 §§1,4,6, then F4 §§1–5 | The weighted tests are characterized. The raw prefix uses a different threshold. |
| How does the finite census constrain an asymptotic measurement? | F6 §§2–6, then F2 §§2–3,6–8 | The reciprocal budget bounds the terminal angle. The scale search tolerates 35% relative error. The three final readings have a separate precision requirement. |
| Can one fixed matching retain phase coherence? | F3 §§2–4, then §§5–7 and ONE-J | A permanent matching and one chosen anew at each scale obey different optimization rules. |
| What remains to be established directly from signs? | F5 §§1–3,9, then THREE C1–C2 | A bound on the count in (1) or on the run sum would supply the independent estimate in M4.3. |
| When do identical records come from different mechanisms? | F8 §§1,3,5, then F10 §§1–2 and F7 §4 | Spectra, common-force displacement, transmission and full endpoint data have distinct ambiguity classes. |
| Which measurements improve resolution? | F9 §§1,4, then F7 §§7–8 and F10 §§6–8 | Placement, signed inversion and erasure correction use different norms of related Fourier matrices. |

The peer reports use stable manuscript identifiers. In `../ONE/REPORT.md`, ONE-B incorporates M4.76–86 and ONE-J uses M4.55–56,90. In `../TWO/REPORT.md`, P11 incorporates M4.37. In `../THREE/REPORT.md`, C2 incorporates M4.65–68,74 and C7 incorporates M4.33. ONE M59 is included in F3. These are cross-references to shared material, with the original evidence retained under the M4 numbers.

For reproduction run `bash refresh_register.sh` in the FOUR peer folder. The assembly checks in `report_layout.py` and `verify_consolidation.py` compare the embedded drafts and the preserved register. The separate manuscript check in `draft_audit.py` resolves file citations against the run named in each source section, including the Run 107 files cited in F1 and F5 and the Run 108 ONE data in F3. Its initial default to the Run 108 FOUR directory for older bare filenames was corrected. This was a path lookup error. The cited source files are unchanged.

### F1 · Integer thresholds for signed prime histories
 
[Read the full draft](#four-draft-F1) in REPORT.md, also saved as `manuscripts/F1.md`. Theorem 1 gives both uniform integer comparisons. Sections 5–7 retain the earlier thresholds, finite controls and the separate Taylor tests.

**Question** — How small can a uniform integer comparison be while retaining equivalence to ordinary RH? **Lead** — M4.58 and 59 give base 9/4 at full length and base 2 at a shorter cutoff. Both signs individually and arbitrary pairings are covered.

**Outline** — Define the colored weights and exact quotient algorithm. Derive the successive diagonal and mixed estimates. Give the integer tests and margin calculations. End with Taylor compression and the role of convolution. **Worked example** — At X=m^floor(3m²/4), use N<2^(m²)Z. Place the failed longer binary comparison alongside it so the dependence on X is visible. **Sources** — M4.34,38,41,58–60. Link to F3 for optimized pairings and F4 for removal of averaging.

### F2 · Reconstructing terminal energy from interior measurements
 
[Read the full draft](#four-draft-F2) in REPORT.md, also saved as `manuscripts/F2.md`. Sections 6–8 include the angle bound, survival criterion, dyadic reading and six path checks.

**Question** — Which quantities at the end of a signed history can be recovered from noisy interior samples? **Lead** — M4.52–53 locate the relevant scale adaptively, then recover the endpoint, curvature and angular information.

**Outline** — Build the weighted overlap and its geometry. Resolve the signed motion of a conjugate pair. Derive the scale search, three-point formula and error propagation. Explain which weights can be shared across histories. **Worked example** — For U,V,W at half, unit and double scale, (8U−6V+W)/3 estimates the endpoint. The same triple estimates distance to 1 without a terminal measurement. **Sources** — M4.35–36,52–53,55–57,71,109. M4.109 raises the permitted search error to 35%. The order problem in ONE-J (formerly P19) uses M4.55–56.

### F3 · Selecting frequencies with permanent prime pairings
 
[Read the full draft](#four-draft-F3) in REPORT.md, also saved as `manuscripts/F3.md`. Sections 1 and 7 incorporate ONE M59. The additional Run 108 files in `../../../../Run_108/duck_run_20261226T080141Z/peers/ONE/` are `masks.py`, `masks.cpp`, `masks`, `masks.dat`, `masks.tsv`, `transfer.py` and `transfer.log`. Theorems 1–4 cover the permanent phase constraint and finite energy. Sections 5–6 cover the disk comparison and local readings.

**Question** — Which phase patterns can one fixed matching sustain, and how do their energy readings differ from those of a matching chosen anew? **Lead** — M4.61–62 give the optimization and local derivative readings. M4.90–96 identify the exact mass available under phase constraints. The two problems use different weights.

**Outline** — Start with finite phase masks and completed histories. Separate the permanent and changing optima. Derive the two-batch selector and local multiplicity reading. Introduce the limiting energy obstruction and solve the single-frequency extremum. Close with finite and countable frequency lists. **Worked example** — Match reflected log-prime bins on both sides of successive centers. M4.93 attains tanh(h/2)/h with bounded phase cost. Compare M4.92 to see the gain from reusing surplus primes. At X=2²⁶ the 18 masks in ONE M59 show why a first-frequency gain alone does not order the positive energies. **Sources** — M4.61–62,90–96, F1 M4.60, F2 M4.36 and ../ONE/REPORT.md M59 (former P18, Run 108 O42–46). The scheduling application belongs to ONE-J (formerly P19), with THREE J1, entries 56–60 and ../TWO/REPORT.md M2.98–101 for the ascending order and M2.102–106 for dense prefixes and M2.111 for sparse prefixes.

### F4 · How much averaging does a reciprocal estimate require?
 
[Read the full draft](#four-draft-F4) in REPORT.md, also saved as `manuscripts/F4.md`. Theorems 1, 3, 4, 5 and 6 give the transition, boundary constants and sign estimates. Section 11 states the imported smoothing results.

**Question** — What extra information enters as a signed history loses its smoothing? **Lead** — M4.98–99 extend the signed integer test to every 0<a<1. M4.100 settles equality when B(a)=a. M4.101 bounds the one-sign interior transition within a factor 2^(1−a). M4.102 gives the exact normalized limsup for the larger sign via a reciprocal tail measure. M4.105–107 give the smaller sign at least 2^(−(1−a)/a) of the larger normalized limsup in the finite positive regime and specify when additive energy improves this bound. M4.97 identifies the common convex frontier for signed tests and moving weights. M4.108 treats the zero edge separately. M4.63 gives the precise joint condition at the raw endpoint. M4.64 isolates the high-frequency term by differencing.

**Outline** — Compare the weighted prefix and final average. Identify the common frontier, derive the local zero argument and treat the half-power endpoint. Give the joint reciprocal condition. Split the ordinary and complex color responses. Interpret concentration of ordinates and retain earlier mesh corrections. **Worked example** — At m=2 and X=16 the paired test passes on the positive sign and fails on the negative sign. M4.103–104 compute both from shifted event ranks. With independent uniform shifts compare the averaged exponent max(D(α),λΛ(α)) with the difference exponent λΛ(α) under RH. Off RH both have exponent 2Θ−1 on the log Y scale. **Sources** — M4.37,40,63–64,69,72,97–108. The additional reciprocal estimate remains a separate condition in the raw test.

**Satellite application in TWO P11** — For L=log X, 0<a<1 and every deterministic integer choice m(X)=L^(a+o(1)) at all sufficiently large integer cutoffs, C F35 gives limsup log E_X(m)/L=2B(a)−1. The theorem specifies a full schedule. It does not assert the same limsup along each subsequence. Contrast the exponentially smoothed exponent 2max(a,Θ)−1. C F33 first supplies the envelope over sequences. C F35 then reaches it for each full schedule. Keep the transition in the attracting count from m to m+d beside this example. C/REPORT.md lines 544, 626–668 and 725 apply the strip, Gaussian center and propagation arguments of C/../TWO/REPORT.md T21, T23 and T25–26. Their general statements belong to TWO P11, with the satellite application in ../TWO/REPORT.md M2.112. Keep the subpower active and complementary weights of M2.107–111 separate. For example, deleting L^(b+o(1)) primes of size L^(A+o(1)), 0<b≤A, gives a saddle tending to max(0,(b−1)/A) because the target mass is L. This corrects the earlier b/A example in C/../TWO/REPORT.md T24. ONE-H supplies the related prime-shell transition.

### F5 · Reading the zero frontier from sparse measurements
 
[Read the full draft](#four-draft-F5) in REPORT.md, also saved as `manuscripts/F5.md`. Sections 1–3 relate neighboring integers and run lengths, including the unconditional terminal count. Sections 4–6 cover Taylor filters, local exclusion and the one-bit walk. Sections 7–9 compare prime grids and scalar readings and state the open arithmetic estimate.

**Question** — How much information about the rightmost real parts survives sampling, quantization and loss of phase? **Lead** — M4.50–51 and 54 compare filtered Taylor readings with sparse measurements. M4.1–3,13,73 connect neighbor counts and run lengths.

**Outline** — Define the edge and separate finite exclusion from asymptotic recovery. Treat Taylor filters and determinants. Compare prime grids at high and vanishing heights. Transfer the readings to signed and digit observations. End with the independent estimate still needed in M4.3. **Worked example** — At X=2^(b²), b=bitlength(n), the M4.70 prime grid gives log C/log X→Θ−1/2 from either signed real maximum clipped at one. Contrast this with the terminal hits lost by trimming in M4.2. **Sources** — M4.1–3,13,39,43,49–51,54,70,73. The comparison of the two sign languages goes to THREE C2 with M4.65–68,74.

### F6 · Short certificates for finite zero counts
 
[Read the full draft](#four-draft-F6) in REPORT.md, also saved as `manuscripts/F6.md`. Sections 2–4 give the shorter certificates and §§5–7 record the count, correction and application.

**Question** — How can retained samples certify an entire horizontal segment? **Lead** — M4.46–47 reduce the horizontal test to 49 and 65 samples at two different heights.

**Outline** — Introduce the residual certificate at height 104. Derive local interpolation bounds. Replay the coarse scan at 16384 and the higher scan at 65536. Document the vertical discovery data and corrected phase shift. **Worked example** — At 16384 the original linear allowance exceeded the minimum real part. Taking every third node of that scan with the higher-order bound recovers a certificate using 65 points. This count concerns the horizontal segment only. **Sources** — M4.44–48, including the parsing correction and the original unsuccessful comparison.

### F7 · Adaptive identification of sparse spring changes
 
[Read the full draft](#four-draft-F7) in REPORT.md, also saved as `manuscripts/F7.md`. Sections 1–3 give the finite adaptive menu, a worked inverse and the fixed schedule comparison. Sections 4–6 cover prescribed rates, reflection, moments and Taylor stability. Sections 7–9 give the quadrature inverse, its grid range and controls.

**Question** — How many endpoint probes suffice when only a few compliances change, and how stable is the local inverse? **Lead** — M4.19–20 give finite adaptive menus. M4.87–89 supply a signed Fourier inverse bound for the linearized quadrature model.

**Outline** — Bound the surviving support sets after the first full measurement. Construct adaptive scalar probes. Compare designed and arbitrary rates. Give local moment ambiguities and stability radii. Derive the complex quadrature bound separately from the nonlinear chain theorem. **Worked example** — With three changes, each support triple leaves at most one candidate after one full endpoint reading. One scalar chosen from the finite menu separates remaining candidates. **Sources** — M4.6,19–24,29–32,87–89. See M4.4 for the fixed-rate lower bound and M4.33 in THREE C7 for ring measurements. ONE-A uses the adjacency resolvent to recover unknown lengths, whereas F7 assumes known masses and varies the internal compliances.

### F8 · Spectral twins and an invisible spring
 
[Read the full draft](#four-draft-F8) in REPORT.md, also saved as `manuscripts/F8.md`. Sections 1–2 treat universal spectra and orientation-sensitive measurements. Sections 3–7 cover the contrast locus, both censuses, the invisible joint and moving modes.

**Question** — Which chain changes preserve a spectrum or an observed response? **Lead** — M4.27–28 separate contrast-dependent coincidences from invisibility caused by equal free-tip determinants.

**Outline** — Derive the reversal mechanism. Sort the finite censuses by symmetry. Analyze forced responses of two arms. Track the moving even modes and compare orientation-sensitive observations. **Worked example** — For X=122211121212 and Y=12221221212 the swap across a common separator has coefficient difference −72(t−1)(t−2). Agreement at contrast two disappears at generic contrast. **Sources** — M4.5,25–28. Compare F10 for a second measurement model with transmission twins.

### F9 · Conditioning and sample placement in Fourier blocks
 
[Read the full draft](#four-draft-F9) in REPORT.md, also saved as `manuscripts/F9.md`. Sections 1–3 give the square extremum, two rectangle regimes and their transition comparison. Sections 4–7 cover placement, the million-square certificate, late coefficients and finite controls.

**Question** — How does a nearly square Fourier block gain stability from extra samples? **Lead** — M4.14–16 connect rectangular asymptotics to sample placement. M4.17 gives a high-precision reference at the square boundary.

**Outline** — Start from the extremal consecutive block. Match the rectangular expressions and locate the unresolved uniform remainder. Compare edge extension, central rows and Hermite placement. Close with the positive-moment certificate and late coefficients. **Worked example** — At M=384, K=192 and three extra rows the reported efficiency is about 0.9692 at Hermite placement versus 0.6134 at adjacent central rows. The million-square certificate belongs in the numerical appendix. **Sources** — M4.4,14–18, with applications in M4.12 and 31. The late-order ratio in M4.18 remains open.

### F10 · Reflection codes for binary mirror stacks
 
[Read the full draft](#four-draft-F10) in REPORT.md, also saved as `manuscripts/F10.md`. Sections 1–3 cover transmission twins, calibrated reflection and sharp spacing. Sections 4–9 cover phase choice, cubic tapers, power readings and damaged tone arrays.

**Question** — How finely can a complex reflection measurement distinguish binary stacks subject to noise and erasures? **Lead** — M4.7–8 resolve transmission collisions and M4.10 reaches the packing exponent.

**Outline** — Exhibit transmission twins. Compare known and unknown lengths. Derive phase and spacing bounds. Show the sign-decoding failure and repair it with the cubic correction. Treat power readings and missing tones. **Worked example** — The uncorrected length-16 stack has positive leading sign and real reflection near −0.00003920652. At z=i the corrected paired taper permits error below 2^(−ceil(N/2))/16 under M4.10. **Sources** — M4.7–12 and the orientation comparison M4.5.

### How to read the arithmetic papers together

The same letters recur in different experiments. In F1–F5, Θ is the supremum of the real parts of the nontrivial zeros of ζ. The edge Θ=1/2 is the ordinary RH case. The independent estimate in M4.3 remains open. F6 treats a finite census. Throughout this guide log denotes the natural logarithm unless the base is shown.

**Which history?** The ordinary coefficients are μ(n). In a paired history a matching P partitions the primes ≥5 into pairs. Its coefficients f_P(n) are those of ∏_{(p,q)∈P}(1−p^(−s)−q^(−s)). Thus at most one arm of each pair can occur in a term. Both choices use the weight t^ω(n), with ω counting distinct prime divisors. Use V_t(x) for the prefix sum through x. In F2 the pairing is fixed along the path. F3 distinguishes one permanent matching from optimization separately at each size. F1 and F4 specify the uniformity of each test separately. See D/REPORT.md F50, F69, F73–78 and F93.

**Which energy?** F2 uses P_X(t)=1+∫₁^X V_t(v)² dv/v² for real t, extended to a polynomial by the same square. Here the upper integral limit is the cutoff X. The interior readings of M4.52–53 use E(u)=P_X(1−u), so the endpoint is u=0. In F1, M4.34 uses a power of the distance to the cutoff inside a signed sum. In F4 the raw prefix S_m(j)=V_m(j) is taken before separating the signs. For M4.97–104 set n=ceil(m^(1/a)), X=2^n, B=bitlength(n). For each sign the explicit D (166.1) comparison is

    1 + Σ_{j=1}^X [±S_m(j)]₊² / (j(j+1) 2^floor((2b−1)floor(log₂ j))) ≤ 2^ceil(n/B²).

Here [v]₊=max(0,v). The exponent b is the tested line, B(a) is the frontier and B without an argument is a bit count. The original comparison in M4.63 uses another cutoff and weight.

**Which signs?** F5 compares two different observations. For D F172 take X=2^N, N/2<j<N, H=1 and U=0. At each r from 1 through X first replace H by (Nr−j)H and then replace U by NrU+a_r H with a_r either the Möbius or the Liouville sequence. The resulting U_j enters M4.1. In E T83 instead take b₅₄(n)=floor(log₅₄ lcm(1,…,n)), t_i=floor(1/2+(b₅₄(8i²)−2b₅₄(4i²))/(128i)), and read whether ε t_i≥2^v₂(i) with one fixed ε=±1. The run lengths in M4.13 refer to that binary word. In THREE C2 the rotating signs are a third record, from D F132. Its distance from compatible words and the number of minimizers are distinct questions. See ../THREE/REPORT.md C2 and M4.65–68,74.

### Measurement models in F7–F10

**F7 and F8** — For the chain with mass matrix M and stiffness matrix K, positive Laplace probes use the pencil K+tM at t=s²>0. The scalar at one end is a diagonal resolvent entry. In the unit undamped quadrature experiment of B F105-45, θ_l=(2l−1)π/(2N), ω_l=2 sin(θ_l/2) and the pencil is K−ω_l²M. M4.22 records different identifiability results under those two choices. F8 also varies the masses in a fixed chain or varies a single joint under equal end forcing. Equal eigenvalue lists and equal forced responses each need their own comparison.

**F9 and the F7 appendix** — F9 uses the unnormalized discrete Fourier transform. Its rectangular block has K columns and L rows out of M. The excess p=L−K counts added samples. In M4.87–89 the grid has N sites, two candidate signals differ on at most d=2k sites, and L denotes the inverse norm. Conjugate completion of k complex measurements supplies d Fourier powers, as detailed in M4.31. The norm bound concerns linearized quadrature data.

**F10** — At h=1/2 the sign x=±1 gives the sheet matrix [[2,x],[x,2]]/√3. The gap matrix is diagonal with entries exp(−iθ) and exp(iθ), so the relative round-trip factor is z=exp(2iθ). With the product mapping right amplitudes to left amplitudes and no wave incident from the right, transmission is 1/M₁₁ and reflected amplitude is M₂₁/M₁₁. Taking only the magnitude squared loses the relative phase used in M4.7. See A/REPORT.md lines 34–64 for the convention.

### Previous proposals and their destinations

Each number in the last column has the prefix M4. The table includes earlier proposals and the additional section groups. The 77 links in the 15 original proposals now divide into 65 primary and 12 secondary uses. M4.75 records the earlier 11 secondary uses before M4.37 moved to TWO P11. The last column preserves every original secondary use, with the new destination followed by the entry numbers. ONE P18 (M59) is a worked section of F3. M4.90 is also a lemma for ONE-J (formerly P19).

| Earlier title or group | Destination | Primary entries | Original links treated elsewhere |
|---|---|---|---|
| Integer thresholds for signed prime histories | F1 paper | 34, 38, 41, 58, 59, 60 | — |
| Two sign languages for the same zero frontier | THREE C2 sign languages section | 65, 66, 67, 68, 74 | F5 (1, 2, 3, 13, 73) |
| Digit moment transfer | F5 section | 1, 2, 3, 13, 73 | — |
| Recovering terminal energy from interior measurements | F2 paper | 35, 36, 52, 53, 55, 56, 57, 71, 109 | — |
| Short certificates for a finite zero census | F6 paper | 44, 45, 46, 47, 48 | — |
| Recovering a spectral edge from sparse measurements | F5 paper | 39, 43, 49, 50, 51, 54, 70 | — |
| Selecting frequencies by pairing primes | F3 paper | 61, 62, 90, 91, 92, 93, 94, 95, 96 | F2 (36) · TWO P11 (37) · F1 (60) |
| How much averaging does a reciprocal estimate require? | F4 paper | 40, 63, 64, 69, 72, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108 | — |
| Adaptive identification of changed springs | F7 paper | 19, 20, 22, 23, 24 | THREE C7 (33) |
| Ring pilot comparison | THREE C7 ring companion note | 33 | — |
| Spectral twins and an invisible spring | F8 paper | 5, 25, 26, 27, 28 | — |
| Local inversion from tones and moments | F7 section | 6, 21, 29, 30, 31, 32 | — |
| Fourier rectangles approaching a square | F9 section | 14, 15 | — |
| Where to add Fourier samples | F9 paper | 4, 16 | F10 (12) · F7 (31) |
| A million-dimensional Fourier certificate | F9 numerical appendix | 17, 18 | — |
| Complex reflection from binary mirror stacks | F10 paper | 7, 8, 9 | F8 (5) |
| Optical codes at the packing rate | F10 section | 10, 11, 12 | — |
| Evidence navigation | Evidence appendix | 42, 75 | — |
| Rational reference and branching calibration | ONE-B tree section | 76, 77, 78, 79, 80, 81, 82, 83 | — |
| Uniform rational separation | ONE-B tree appendix | 84, 85, 86 | — |
| Signed quadrature and Schur bounds | F7 appendix | 87, 88, 89 | — |
| Prime satellites and smoothing of growing integer weights | TWO P11 satellite section | 37 | — |

### Source IDs by destination

The four right columns route the 425 inherited IDs by their primary treatment in the evidence register. Read 7a in A as F7a, 49 in B as F105-49, 8.2 in C as F8.2 and 159 in D as section F159. A dash indicates no primary routing in that source. Entries can cite further material across rows. Three IDs occur in two rows. B F105-81 and F105-83 link F7 to the ring companion, and C F9 links F2 to F4. Thus 428 placements represent 425 distinct IDs. The joint papers also use the peer references in the outlines. source_locations.tsv links every source ID to its original index line and the relevant report passage. For A the line points to the corresponding topic, since the report predates the numbered index. For grouped entries in B and C use the index line for the specific subclaim.

| Destination | M4 | A · 104 | B · 105 | C · 107 | D · 108 |
|---|---|---|---|---|---|
| F1 | 34, 38, 41, 58–60 | — | — | 40–44, 40a, 40b, 40c, 42.1, 42.2, 42.3, 42.4, 42.5, 42.6, 42.7, 44.1, 44.2, 44.3, 44.4, 44.5 | 65–72, 79, 85–92 |
| F2 | 35–36, 52–53, 55–57, 71, 109 | — | — | 1–26, 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 14.1, 14.2, 14.3, 14.4, 14.5 | 50–64, 137–155 |
| F3 | 61–62, 90–96 | — | — | — | 73–78, 80–84 |
| F4 | 40, 63–64, 69, 72, 97–108 | — | — | 9, 51–52, 52a, 52b | 93–119, 161, 164–168 |
| F5 | 1–3, 13, 39, 43, 49–51, 54, 70, 73 | — | — | 45–50, 50.1, 50.2, 50.3, 50.4, 50.5, 50.6, 50.7, 50.8, 50.9, 50.10 | 1–35, 41–49, 120–131, 169–176 |
| F6 | 44–48 | — | — | — | 36–40, 156–160, 162–163 |
| F7 | 6, 19–24, 29–32, 87–89 | — | 33–51, 55–83 | — | — |
| F8 | 5, 25–28 | — | 1–32, 52–54, 85 | — | — |
| F9 | 4, 14–18 | 34–70 | — | — | — |
| F10 | 7–12 | 1–33, 7a, 7b | — | — | — |
| THREE C2 sign languages section | 65–68, 74 | — | — | — | 132–136 |
| THREE C7 ring companion note | 33 | — | 81, 83–84 | — | — |
| Evidence appendix | 42, 75 | — | — | — | — |
| ONE-B tree section | 76–83 | — | — | — | — |
| ONE-B tree appendix | 84–86 | — | — | — | — |
| TWO P11 satellite section | 37 | — | — | 27–39 | — |

### Reading the evidence register

Priorities apply to findings. A paper can contain a theorem, a counterexample and an open question at different priorities. The counts cover the numbered M4 entries only. Inherited source IDs and native calculations have separate totals.

| Status | Highest | High | Medium | Low | Total |
|---|---:|---:|---:|---:|---:|
| Unconditional | 54 | 38 | 6 | 0 | 98 |
| Control / Failed-as-declared | 0 | 0 | 0 | 0 | 0 |
| Open / Diagnostic | 2 | 2 | 6 | 1 | 11 |

The diagnostic entries are M4.3, 6, 9, 15, 18, 24, 32, 40, 43, 45, 106. Counterexamples with exact derivations retain their theorem status. None of this section’s Run 109 native returns supplied a control_outcome. The five missing-input attempts in M4.45 preceded admission. The overflow and bounded rerun in M4.43 belong to Run 108.

**Corrections by question**

| Question | Earlier observation | Where to find the resolution or remaining issue |
|---|---|---|
| Which signed threshold applies? | M4.34 and 41 give the successive larger bounds | M4.58–59 give the base 9/4 and shortened binary comparisons. M4.98–102 address the separate raw test. |
| How many height samples are needed? | M4.47 records the failure of the linear allowance. M4.48 records the original phase shift. | M4.46–47 give the higher-order checks. M4.48 gives the corrected phase and count. |
| How far apart are the sign languages? | M4.67 retains the omitted even-site cost | M4.66 and 74 give the distance and the prefix-credit curve. |
| When does the Fourier interval maximize every column? | M4.32 states the original open range | M4.87–89 reduce it. M4.89 corrects the arithmetic bound on the sum. |
| Can the first optical sign be read directly? | M4.11 gives a length-16 counterexample | M4.10 gives the corrected taper and its margin. |
| Does a single prime pairing permit finite limiting energy? | The real-line product tends to zero for consecutive pairs | M4.90 retains that correction. M4.91–96 separate the phase and mass conditions. |

### Run 109 native comparisons

Each row gives the sign of the submitted difference. All rows returned COMPLETED with EXACT_SIGNED_LOG via GEN5_SIGNED_LOG_COMBINE, GEN6 core 0.11.3. The entry named in each row specifies the comparison. File hashes are in native_map.tsv. The register is generated by guide_checks.py.

| M4 | Key | Sign | Input | Submission | Full return |
|---|---|---:|---|---|---|
| 41 | FOUR_109_DIAGONAL | 1 | diagonal.json | diagonal.submitted.json | diagonal.return.json |
| 46 | FOUR_109_TOP49 | 1 | horizontal.json | horizontal.submitted.json | horizontal.return.json |
| 34 | FOUR_109_BASE83 | 1 | margin.json | margin.submitted.json | margin.return.json |
| 44 | FOUR_109_MESH_ANGLE | 1 | mesh_ANGLE.json | mesh_ANGLE.submitted.json | mesh_ANGLE.return.json |
| 44 | FOUR_109_MESH_INNER | 1 | mesh_INNER.json | mesh_INNER.submitted.json | mesh_INNER.return.json |
| 44 | FOUR_109_MESH_LAST | 1 | mesh_LAST.json | mesh_LAST.submitted.json | mesh_LAST.return.json |
| 44 | FOUR_109_MESH_MAIN | 1 | mesh_MAIN.json | mesh_MAIN.submitted.json | mesh_MAIN.return.json |
| 44 | FOUR_109_MESH_OUTER | 1 | mesh_OUTER.json | mesh_OUTER.submitted.json | mesh_OUTER.return.json |
| 47 | FOUR_109_TOP65 | 1 | rescue.json | rescue.submitted.json | rescue.return.json |
| 57 | FOUR_109_SEARCH | 1 | search_margin.json | search_margin.submitted.json | search_margin.return.json |
| 59 | FOUR_109_SHARP_DIAG | 1 | sharp_DIAG.json | sharp_DIAG.submitted.json | sharp_returns/FOUR_109_SHARP_DIAG.json |
| 59 | FOUR_109_SHARP_FULL | 1 | sharp_FULL.json | sharp_FULL.submitted.json | sharp_returns/FOUR_109_SHARP_FULL.json |
| 59 | FOUR_109_SHARP_PHASE | 1 | sharp_PHASE.json | sharp_PHASE.submitted.json | sharp_returns/FOUR_109_SHARP_PHASE.json |
| 59 | FOUR_109_SHARP_RATIO | 1 | sharp_RATIO.json | sharp_RATIO.submitted.json | sharp_returns/FOUR_109_SHARP_RATIO.json |
| 59 | FOUR_109_SHARP_SHORT | 1 | sharp_SHORT.json | sharp_SHORT.submitted.json | sharp_returns/FOUR_109_SHARP_SHORT.json |

### Native returns from the four earlier source folders

A–D expand as above. Of the 40 submitted tasks in these folders, 38 returned COMPLETED, one REFUSED and one FAILED. None provided a control_outcome field. The refused family comparison and its replacement are in M4.25. The scalar overflow and bounded replacement are in M4.43. This table is generated by inherited_returns.py. Additional local copies and summaries are cited in the individual records.

| Key | Status | Input | Submission | Return |
|---|---|---|---|---|
| FOUR_SEPARATION_243 | COMPLETED | A/log.json | A/log.submitted.json | A/FOUR_SEPARATION_243.json |
| FOUR_BEADS_8 | REFUSED | B/beads.json | B/beads.submitted.json | B/FOUR_BEADS_8.json |
| FOUR_BEADS_8B | COMPLETED | B/beadsB.json | B/beadsB.submitted.json | B/FOUR_BEADS_8B.json |
| FOUR_MARGIN_N | COMPLETED | C/N.json | C/N.submitted.json | C/FOUR_MARGIN_N.json |
| FOUR_MARGIN_NPLUS | COMPLETED | C/Nplus.json | C/Nplus.submitted.json | C/FOUR_MARGIN_NPLUS.json |
| FOUR_GRAM256 | COMPLETED | C/gram.json | C/gram.submitted.json | C/gram.return.json |
| FOUR_ADJACENT | COMPLETED | D/FOUR_ADJACENT.json | D/FOUR_ADJACENT.submitted.json | D/evidence/FOUR_ADJACENT.json |
| FOUR_ANGLE | COMPLETED | D/FOUR_ANGLE.json | D/FOUR_ANGLE.submitted.json | D/evidence/FOUR_ANGLE.json |
| FOUR_ANGLE16384 | COMPLETED | D/FOUR_ANGLE16384.json | D/FOUR_ANGLE16384.submitted.json | D/evidence/FOUR_ANGLE16384.json |
| FOUR_ANGLE4096 | COMPLETED | D/FOUR_ANGLE4096.json | D/FOUR_ANGLE4096.submitted.json | D/evidence/FOUR_ANGLE4096.json |
| FOUR_ANGLE4096B | COMPLETED | D/FOUR_ANGLE4096B.json | D/FOUR_ANGLE4096B.submitted.json | D/evidence/FOUR_ANGLE4096B.json |
| FOUR_ANGLE65536 | COMPLETED | D/FOUR_ANGLE65536.json | D/FOUR_ANGLE65536.submitted.json | D/evidence/FOUR_ANGLE65536.json |
| FOUR_BAND_16 | COMPLETED | D/FOUR_BAND_16.json | D/FOUR_BAND_16.submitted.json | D/evidence/FOUR_BAND_16.json |
| FOUR_BAND_6 | COMPLETED | D/FOUR_BAND_6.json | D/FOUR_BAND_6.submitted.json | D/evidence/FOUR_BAND_6.json |
| FOUR_BAND_9 | COMPLETED | D/FOUR_BAND_9.json | D/FOUR_BAND_9.submitted.json | D/evidence/FOUR_BAND_9.json |
| FOUR_BIT_ALTERNATING | COMPLETED | D/FOUR_BIT_ALTERNATING.json | D/FOUR_BIT_ALTERNATING.submitted.json | D/evidence/FOUR_BIT_ALTERNATING.json |
| FOUR_BIT_MU | COMPLETED | D/FOUR_BIT_MU.json | D/FOUR_BIT_MU.submitted.json | D/evidence/FOUR_BIT_MU.json |
| FOUR_BIT_ONES | COMPLETED | D/FOUR_BIT_ONES.json | D/FOUR_BIT_ONES.submitted.json | D/evidence/FOUR_BIT_ONES.json |
| FOUR_BIT_PAIRED | COMPLETED | D/FOUR_BIT_PAIRED.json | D/FOUR_BIT_PAIRED.submitted.json | D/evidence/FOUR_BIT_PAIRED.json |
| FOUR_BIT_REVERSE16 | COMPLETED | D/FOUR_BIT_REVERSE16.json | D/FOUR_BIT_REVERSE16.submitted.json | D/evidence/FOUR_BIT_REVERSE16.json |
| FOUR_COVER_100 | COMPLETED | D/FOUR_COVER_100.json | D/FOUR_COVER_100.submitted.json | D/evidence/FOUR_COVER_100.json |
| FOUR_COVER_104 | COMPLETED | D/FOUR_COVER_104.json | D/FOUR_COVER_104.submitted.json | D/evidence/FOUR_COVER_104.json |
| FOUR_FILTER_ACTUAL | COMPLETED | D/FOUR_FILTER_ACTUAL.json | D/FOUR_FILTER_ACTUAL.submitted.json | D/evidence/FOUR_FILTER_ACTUAL.json |
| FOUR_FILTER_PAIR | COMPLETED | D/FOUR_FILTER_PAIR.json | D/FOUR_FILTER_PAIR.submitted.json | D/evidence/FOUR_FILTER_PAIR.json |
| FOUR_PAIR_MARGIN | COMPLETED | D/FOUR_PAIR_MARGIN.json | D/FOUR_PAIR_MARGIN.submitted.json | D/evidence/FOUR_PAIR_MARGIN.json |
| FOUR_ROTATION | COMPLETED | D/FOUR_ROTATION.json | D/FOUR_ROTATION.submitted.json | D/evidence/FOUR_ROTATION.json |
| FOUR_SCALAR_10_1_S | COMPLETED | D/FOUR_SCALAR_10_1_S.json | D/FOUR_SCALAR_10_1_S.submitted.json | D/evidence/FOUR_SCALAR_10_1_S.json |
| FOUR_SCALAR_10_1_U | COMPLETED | D/FOUR_SCALAR_10_1_U.json | D/FOUR_SCALAR_10_1_U.submitted.json | D/evidence/FOUR_SCALAR_10_1_U.json |
| FOUR_SCALAR_10_2_S | COMPLETED | D/FOUR_SCALAR_10_2_S.json | D/FOUR_SCALAR_10_2_S.submitted.json | D/evidence/FOUR_SCALAR_10_2_S.json |
| FOUR_SCALAR_10_2_U | COMPLETED | D/FOUR_SCALAR_10_2_U.json | D/FOUR_SCALAR_10_2_U.submitted.json | D/evidence/FOUR_SCALAR_10_2_U.json |
| FOUR_SCALAR_6_2_S | COMPLETED | D/FOUR_SCALAR_6_2_S.json | D/FOUR_SCALAR_6_2_S.submitted.json | D/evidence/FOUR_SCALAR_6_2_S.json |
| FOUR_SCALAR_6_2_U | COMPLETED | D/FOUR_SCALAR_6_2_U.json | D/FOUR_SCALAR_6_2_U.submitted.json | D/evidence/FOUR_SCALAR_6_2_U.json |
| FOUR_SCALAR_6_3_S | FAILED | D/FOUR_SCALAR_6_3_S.json | D/FOUR_SCALAR_6_3_S.submitted.json | D/evidence/FOUR_SCALAR_6_3_S.json |
| FOUR_SCALAR_6_3_U | COMPLETED | D/FOUR_SCALAR_6_3_U.json | D/FOUR_SCALAR_6_3_U.submitted.json | D/evidence/FOUR_SCALAR_6_3_U.json |
| FOUR_TOP16384 | COMPLETED | D/FOUR_TOP16384.json | D/FOUR_TOP16384.submitted.json | D/evidence/FOUR_TOP16384.json |
| FOUR_TOP4096 | COMPLETED | D/FOUR_TOP4096.json | D/FOUR_TOP4096.submitted.json | D/evidence/FOUR_TOP4096.json |
| FOUR_TOP65536 | COMPLETED | D/FOUR_TOP65536.json | D/FOUR_TOP65536.submitted.json | D/evidence/FOUR_TOP65536.json |
| FOUR_U_P | COMPLETED | D/FOUR_U_P.json | D/FOUR_U_P.submitted.json | D/evidence/FOUR_U_P.json |
| FOUR_U_S | COMPLETED | D/FOUR_U_S.json | D/FOUR_U_S.submitted.json | D/evidence/FOUR_U_S.json |
| FOUR_SCALAR_6_3_S_BOUND | COMPLETED | D/bound.json | D/bound.submitted.json | D/evidence/FOUR_SCALAR_6_3_S_BOUND.json |

The evidence register follows in result order. Guide artifacts are refresh_register.sh, report_layout.py, before_consolidation.md, verify_consolidation.py, source_routes.py, source_map.tsv, locate_sources.py, source_locations.tsv, papers.md, notation.md, consolidate.py, proposal_homes.tsv, check_homes.py and old_routes.tsv.

## M4.1 · From neighbor counts to digit runs
Status: Unconditional  
Priority: highest

SAM arithmetic. Let H_N count F172 hits 2|U_j|>3|U_{j+1}| on N/2<j<N−1 with either Möbius or Liouville input. Let W_n count all-one substrings of either signed T83 word. A scale-matched formulation of the F176 comparison is n+W_n = n^(1+2H_N/N+o(1)) as both indices diverge independently. Indeed T87 gives exponent 2Θ≥1, and F172 gives H_N/N→Θ−1/2. Thus for each δ>0, eventual H_N/N≥δ implies W_n≥n^(1+2δ−ε) eventually for every ε>0. This gives a common manuscript on exponent transfer between two integer receivers. The error in the exponent supplies no finite threshold.

Artifacts: D/REPORT.md F135,F172,F176, E/REPORT.md T83,T85c,T86–87, E/RESULTS_INDEX.md lines 515–531, ../../reading/05_REPORT.md lines 2926–2967, ../../reading/06_REPORT.md lines 3514–3527 and 3616 onward, ../../reading/07_log.jsonl lines 477–480. E/rungaps.py, E/rungaps.log, E/digit18.tsv, E/digit19.tsv, E/log2.return, E/log54.return, E/margins108.py, E/margins108.log, E/runwords.py, E/runwords.log.

## M4.2 · Four terminal hits and the cost of trimming
Status: Unconditional  
Priority: high

SAM arithmetic. F175 gives exactly four hits in the last floor(N^(1/14)) positions eventually for both inputs. Trimming that block changes the predicted exponent in M4.1 by 8/N. At n=2^N the two power proxies therefore differ by exactly 256 eventually. This is a ratio of proxies only. F173 measured exactly the final four Möbius hits at N=15,…,25, while Liouville and the all-ones comparison hit every tested pair at N=6,…,25. The 360 comparisons cleared the rounding bound. These observations provide a finite example for a chapter on endpoint effects.

Artifacts: D/REPORT.md F136,F172–176, ../../reading/06_REPORT.md lines 3556–3620, D/adjacent.cc, D/adjacent, D/adjacent.log, D/adjacent_check.py, D/adjacent_check.log, D/FOUR_ADJACENT.json, D/FOUR_ADJACENT.submitted.json, D/evidence/FOUR_ADJACENT.json. FOUR_ADJACENT returned COMPLETED, EXACT_SIGNED_LOG sign 1, ordinary task without control_outcome.

## M4.3 · The signed estimate left by the two receivers
Status: Open / Diagnostic  
Priority: highest

SAM arithmetic. Run 107 F9 asks for an independent bound. Run 108 F176 requires for every positive integer d some N≥d with dH_N<N. Equivalently T87b asks for Σm(m+1)≤n^(1+o(1)) along an unbounded sequence of prefix lengths, with m the lengths of maximal one-runs, since the sum equals 2W_n. The limits explain why separate subsequences suffice. Direct derivation from the signs or digits remains open. The manuscript can state both arithmetic targets alongside the positive averaging identity in F176.

Artifacts: C/RESULTS_INDEX.md F9,F41,F48, C/REPORT.md, C/analytic_basis.md, C/READING_NOTES.md, C/outbox.jsonl, D/REPORT.md F176, E/REPORT.md T87b, E/RESULTS_INDEX.md T87b-open and M4.1 evidence.

## M4.4 · Sharp sample placement for Fourier matrices and vibrating chains
Status: Unconditional  
Priority: highest

Outside SAM, inverse problems. For K consecutive columns of the unnormalized M-point DFT, consecutive K rows maximize every product of the largest inverse singular values, strictly for the first product outside cyclic intervals (A F34). In B F105-76, known masses ≥m₀>0 and wall links with final internal compliances ≥r₀>0 admit k separating endpoint Laplace measurements at s_l²=2·6^(l−1)/(m₀r₀) for pairs differing on ≤2k links. F105-77 supplies reflected collisions for any k−1 fixed positive rates on a unit chain of length ≥2k+1 with ≤k changes from baseline. Pair these as two sample-design theorems, distinguishing conditioning from injectivity.

Artifacts: A/RESULTS_INDEX.md F34, A/REPORT.md, A/bands.py, A/bands.log, A/outbox.jsonl, A/multi.py, A/census.py. B/RESULTS_INDEX.md F105-76–77, B/REPORT.md, B/positive.py, B/positive.log, B/high.py, B/high.log, B/high.err, B/probe.py, B/probe.log, B/samcalc_v3_0.py, B/outbox.jsonl notes 33–35 and 38.

## M4.5 · When reflection survives measurement
Status: Unconditional  
Priority: high

Outside SAM, optical scattering and vibrations. For sign-modulated copies of a single optical block, each returning path balances the two off-diagonal transition counts. Reversing every copy preserves transmission at all phases (A F1). Compare the fixed-rate reflected collisions in M4.4. The manuscript should specify the observed channel before stating any uniqueness claim, since the chain theorem uses full endpoint matrices.

Artifacts: A/RESULTS_INDEX.md F1, A/REPORT.md, A/census.py, A/wave.py, A/outbox.jsonl and B evidence in M4.4.

## M4.6 · Numerical failures in inverse design
Status: Open / Diagnostic  
Priority: medium

Outside SAM. A F20 records squared distances displayed as zero at 2^30 and failed coarse dominance and endpoint checks, followed by narrower crossing comparisons and a tighter ceiling. B F105-50 encountered an interval square root crossing the domain boundary at d=4,N=6. F105-51 intersected the squared quantity with the nonnegative reals, obtaining norm/L within 10^−12 of unity for d=2,4,6 and N=d+2 through d+4. These local diagnostics belong in the reproducibility appendix. Neither source declares a native control.

Artifacts: A/RESULTS_INDEX.md F20, A/REPORT.md, A/design.py, A/design.log, A/certify.py, A/certify.log, A/distances.py, A/phase.py, A/plan.py, A/decode.py, A/census.py, A/wave.py. B/RESULTS_INDEX.md F105-50–51, B/REPORT.md, B/sharp.py, B/sharp.log, B/sharp.err, B/sharp2.py, B/sharp2.log, B/sharp2.err, B/probe.py, B/probe.log, B/samcalc_v3_0.py.

## M4.7 · Transmission collisions resolved by a single complex reading
Status: Unconditional  
Priority: highest

Outside SAM, optical inverse problems. At h=1/2, products of k sign triples (1,±1,−1) produce at least 2^(k−1) inequivalent stacks with identical transmission and reflected intensity. The first equal-gap binary collision modulo reversal and global sign occurs at length nine. At z=(3−4i)/5 the complex reflection r gives x=2r modulo 2−i, then the tail R=(2r−x)/(z(2−xr)). For lengths ≤N the error guarantee is <1/D with D=2·9^N·5^(N−1). Thus one calibrated complex channel separates the entire collision family. FOUR_SEPARATION_243 returned COMPLETED / EXACT_LOG_EXPRESSION for log D=log 2+486 log 3+242 log 5 without control_outcome. The quarter-turn alternative uses the nine-element field and recovered all 8190 nonempty stacks through length 12.

Artifacts: A entries F1, F2, F3, F4, F5, F11. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/census.py, A/wave.py, A/census.log, A/decode.py, A/decode.log, A/wave.log, A/phase.py, A/phase.log, A/quarter.py, A/quarter.log, A/log.json, A/log.submitted.json, A/log.return, A/log.full, A/FOUR_SEPARATION_243.json, A/FOUR_SEPARATION_243.receipt.json.

## M4.8 · Sharp noise margins with fixed or unknown mirror count
Status: Unconditional  
Priority: highest

Outside SAM, optical inverse problems. At z=i and 1/√2≤h<1 put C=(1+h²)/(1−h²), S=2h/(1−h²). Iterate (t,a,b)→(Ct+Sa,b,St+Ca) from (1,0,0), writing H_j=(t_j+1)/2. Known length n has spacing Δ_n=2S/√((t_{n−1}+C)²+S²b_{n−1}²). For lengths 0…N the squared spacing becomes (C−1)/(2H_{N−1}H_N). The extremizers change from opposite endings to a truncation. Strictly less than half the spacing permits optimal decoding. Include the graded allocation rule (minimum earlier strengths, maximum last) and the uniform phase sign threshold cos(dist(φ,πℤ)/2).

Artifacts: A entries F7, F7a, F7b, F8, F9, F10, F14, F15, F16, F17. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/critical.py, A/critical.log, A/phase.py, A/decode.py, A/wave.py, A/census.py, A/sharp.py, A/sharp.log, A/distances.py, A/optimal.py, A/optimal.log, A/variable.py, A/variable.log, A/graded.py, A/graded.log, A/graded_stop.py, A/graded_stop.log, A/irregular.py, A/irregular.log.

## M4.9 · Phase selection and the subcritical spacing problem
Status: Open / Diagnostic  
Priority: medium

Outside SAM, optical inverse problems. At h=1/2 and z=i the squared minimum at length four is 64/12769. Large-length sharpness remains open. The first implementation lacked an import and subsequently produced 8 in place of 32 in the length-one squared numerator, corrected by determinant normalization. The console failures have no separate log. Distinguish the 31-phase scan at h=3/4 (ten-sheet squared gain between 1.137110 and 1.137111) from the continuous ten-sheet optimum at h=4/5 (|cos φ|≈0.12769037285, squared gain ≈1.11141176556). M4.6 records the certificate corrections.

Artifacts: A entries F6, F12, F13, F18, F19, F20. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/nearest.py, A/nearest.log, A/phase.py, A/phase.log, A/decode.py, A/wave.py, A/census.py, A/sharp.py, A/sharp.log, A/distances.py, A/critical.py, A/angle.py, A/angle.log, A/plan.py, A/plan.log, A/certify.py, A/certify.log, A/design.py, A/design.log.

## M4.10 · A cubic correction for packing-rate mirror codes
Status: Unconditional  
Priority: high

Outside SAM, optical inverse problems. At z=i, paired h=t/(1−16t²), t=2^(−k)/10, permits error <2^(−ceil(N/2))/16. Disk packing gives spacing ≤2/(2^(N/2)−1), matching the exponent. A two-term dyadic implementation needs ceil(N/2)+3 fractional bits. The nonlinear correction protects the first sign, as the following counterexample illustrates.

Artifacts: A entries F21, F22, F23, F24. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/taper.py, A/taper.log, A/graded.py, A/phase.py, A/distances.py, A/decode.py, A/wave.py, A/census.py, A/dyadic.py, A/dyadic.log, A/bare.py, A/bare.log.

## M4.11 · A positive leading mirror with negative real reflection
Status: Unconditional  
Priority: high

Outside SAM, optical inverse problems. For the bare paired taper 2^(−k)/10 at length 16 the positive first sign in A/REPORT.md lines 309–311 yields real reflection in [−0.000039206521,−0.000039206520]. The 256-pattern search covered lengths 16,24,32,40. This counterexample concerns sign decoding only. It was a local comparison with no native control_outcome.

Artifacts: A entries F24. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/bare.py, A/bare.log, A/taper.py, A/graded.py, A/phase.py, A/distances.py, A/decode.py, A/wave.py, A/census.py.

## M4.12 · Multitone recovery under erasures and power detection
Status: Unconditional  
Priority: highest

Outside SAM, optical inverse problems. At z^M=i the binary design requires ceil(N/(2M))+ceil(log₂M)+5 fractional bits per component. The q-state version costs N log₂q/(2M)+O_{M,q}(1) with padding for transparent tails. Two calibrated front settings 1/2 and i/2 recover the weak-design reflection at three extra bits. Separately, K=M−e−2f≥1 surviving effective tones give optimal leading binary cost N/(2K) with e erasures and f errors. Report the distinct executions of 512 signs at 32 tones and 18 bits, 64 binary powers at 21 bits, and 496 signs from any 31 of 32 tones at 20 bits. The projection conditioning links this paper to M4.4.

Artifacts: A entries F25, F26, F27, F28, F29, F30, F31, F32, F33. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/multi.py, A/multi.log, A/census.py, A/alphabet_run.py, A/alphabet_run.log, A/tolerance.py, A/tolerance.log, A/power.py, A/power.log, A/erase.py, A/erase.log.

## M4.13 · Uniform recovery across all run-length norms
Status: Unconditional  
Priority: highest

SAM arithmetic. For either T83 sign let m list maximal one-run lengths through n, L=max m, M_p=Σm^p, α=2Θ−1. Combining THREE’s moment observation with F172 yields, uniformly for 1≤p≤∞ including arbitrary p=p(n,N),

    log ||m||_p / log n = 1/p + (1−1/p)·2H_N/N + o(1).

Indeed W≤M₂=2W−M₁≤2W, so M₂=n^(1+α+o(1)). T86 gives L≤2 max|t_i|≤n^(α+o(1)) by Run 107 THREE T28a and the digit normalization, while L≥M₂/n. For 1≤p≤2 use M₂/L^(2−p)≤M_p≤nL^(p−1). For p≥2 Jensen with weights m/n and remaining mass at zero gives M₂^(p−1)/n^(p−2)≤M_p≤nL^(p−1). Division by p log n keeps every error coefficient bounded. The infinity endpoint follows from L. F172 replaces α independently of n. This gives a manuscript allowing the norm to be selected after observing the word. For fixed p the unrooted proxy at n=2^N changes by 256^(p−1) under M4.2 trimming.

Artifacts: M4.1–2, ../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md §T28a line 918, ../../reading/05_REPORT.md T83 lines 2782–2794 and T86–87, ../THREE/outbox.jsonl (moment spectrum and longest run notes), outbox.jsonl (uniform norm bounds). Local indexing scripts optics.py (M4.7–12) and build_register.py. F24 retains its unconditional enclosure status, correcting a preliminary control label.

## M4.14 · Matching the two rectangular Fourier formulas at the square boundary
Status: Unconditional  
Priority: highest

Outside SAM, Fourier analysis. Take α=K/M in a compact subset of (0,1), fixed d≥1, p=L−K→∞ with p=o(M), c=cot(πα/2), and E(x)=−2[I(x/2)+I((1−x)/2)] for I(x)=∫₀ˣ log(2sin πu)du. Let S denote the F41 leading expression and R the F49 prediction as functions, using A/REPORT.md lines 527–535 and 619–630. Their logarithmic ratio is

    log(R/S) = π[p²−(2d−1)p]/(8M sin πα) + O_d(1/p+p³/M²).

Indeed write x=p/(2M), t=πx, A₀=πα/2. From E′(u)=log cot(πu/2), M(E(α)−J)=p log(4eM/(πcp))/2+πp²/(8M sin πα)+O(p³/M²), since J=E(α+x)−E(x). In F49, r=cos(A₀+t)/cos A₀, s²=1−r²=2t/c·[1+t cot(2A₀)+O(t²)]. Thus after extracting its leading powers, the log prefactor has linear term −(2d−1)t/(4sin πα), using tan A₀+cot(2A₀)=csc(2A₀). Stirling on Γ(p+d) in S leaves the same common factor 2(2/π)^(1/4) M p^(−1/4) exp(−ME(α)) (4eM/(πcp))^(p/2) (4M/(π√p))^(d−1)/√((d−1)!). This accounts for both p-dependent terms in F42. In particular R/S→1 for p=o(√M), and for p/√M→λ>0 and α→a the ratio tends to exp(πλ²/(8 sin πa)). An exact Stirling compensation sharpens the comparison. Define B_d(p)=√(Γ(p+d)/(√(2π) p^(p+d−1/2) exp(−p))). Replacing R by R/B_d(p) cancels the entire factorial discrepancy, leaving O_d((p³+p²)/M²) in the displayed log ratio for 1≤p=o(M). This follows directly by retaining Γ in the common-factor calculation. Multiplying the compensated R by exp(−π[7+6d(d−1)]/(24M sin πα)) therefore reproduces F42 through relative order 1/M for every fixed positive p and leaves the F49 leading prediction unchanged for separated fractions. This comparison is an identity of asymptotic expressions independent of the imported monic hypotheses.

Artifacts: fourier.py, A entries F37, F41, F42, F44, F45, F49, F50, F65, F70. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/edge.py, A/edge.log, A/multi.py, A/census.py, A/rect.py, A/rect.log, A/rect_cert.py, A/rect_cert.log, A/prefactor.py, A/prefactor.log, A/higher.py, A/higher.log, A/higher_even.py, A/higher_even.log, A/norm_diag.py, A/norm_diag.log.

## M4.15 · A uniform transition problem for Fourier rectangles
Status: Open / Diagnostic  
Priority: highest

Outside SAM, Fourier analysis. For fixed d and separated interior fractions 0<α<β=L/M<1, consecutive rows and the minimum over all L-row choices on K consecutive columns share log σ_d=−MJ+O_d(log M), with d counted from the smallest in the unnormalized DFT. The prefactor in F49 and even-L continuation F65 use imported monic inputs. At M=480,K=120,L=241 the measured norm ratio is [0.9977220558,0.9977220559] against exp(ℓ) near 0.4753832851. The normalization issue remains. M4.14 suggests testing σ_d/S at p≈λ√M; neither fixed-p nor separated-fraction remainder supplies this conclusion.

Preserve the invalid descending-index attempt, then interval recursion stalling at M=384 even at 1536 trits. F47 residual certification reached that size at 464 trits. For K=60,M=240, first-value ratios for L=121 and 120 respectively lie in [0.99276524,0.99333239] and [0.99278552,0.99333879]. These finite checks inform the parity discussion.

Artifacts: fourier.py, A entries F41, F42, F43, F44, F45, F46, F47, F48, F49, F50, F51, F65, F66, F70. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/rect.py, A/rect.log, A/edge.py, A/multi.py, A/census.py, A/rect_cert.py, A/rect_cert.log, A/indexing_fault.py, A/indexing_fault.log, A/rect_rate.py, A/rect_rate.log, A/prefactor.py, A/prefactor.log, A/higher.py, A/higher.log, A/higher_even.py, A/higher_even.log, A/norm_diag.py, A/norm_diag.log.

## M4.16 · The cost of appending samples at the edge instead of at Hermite nodes
Status: Unconditional  
Priority: highest

Outside SAM, Fourier analysis. For fixed p≥1 and α as in M4.14, dividing F61 by F41 at d=1 gives a gain factor asymptotic to (4Mc/π)^(p/2)/√(p!) for Hermite placement versus extending the contiguous band. The p offsets opposite the band center are √M times monic Hermite roots for variance c/(4π). True continuous singular-mode zeros attain the ceiling σ_{p+1} for sufficiently large M. Bounded grid errors e_i cost 2πΣe_i²/(cM)+O(M^(−3/2)) relative efficiency. At M=384,K=192,p=3, the reported efficiencies are 0.96917–0.96924 versus 0.61335–0.61339 for adjacent central rows, a third layout distinct from edge extension.

Include the M=6 one-row trace test failing by a factor 1.5 and resolved by Gram eigenvalues, the M=192 reciprocal-square floor resolved via inverse ratio, and the r=2 erasure correction after M=8. B*−1 is cot(π/(2M)) for even M and csc(π/(2M)) for odd M. These are source diagnostics without declared native outcomes.

Artifacts: fourier.py, A entries F34, F35, F36, F37, F38, F39, F40, F41, F42, F61, F62, F63, F64, F67, F68, F69. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/bands.py, A/bands.log, A/multi.py, A/census.py, A/edge.py, A/edge.log, A/edge_raw.py, A/edge_raw.log, A/rect.py, A/rect.log, A/placement.py, A/placement.log, A/exact_place.py, A/exact_place.log.

## M4.17 · A million-dimensional Fourier certificate from positive moments
Status: Unconditional  
Priority: highest

Outside SAM, Fourier analysis. For M=4n,K=2n the even-sector secant kernel admits a positive moment expansion with explicit trace and spatial tail bounds. At M=2000000 the million-square unnormalized block has σ_min in [3.850681136838507631259802141027932152,3.850681136838507631259802141027932153]×10^−506487 using 196 trits and an 8×8 moment problem. Rescaling restored digits and the direct/reduced ratio at M=128 was [0.99999999999799,1.00000000000201]. With t=π/M the normalized series starts 1−7t/24−59t²/1152−20111t³/414720. The reported factorial bound |a_j|≤C^j j! gives a convergent factorial-divided germ. Keep the earlier wider checks with the certificate.

Artifacts: fourier.py, A entries F37, F38, F52, F53, F54, F55, F56, F57, F58. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/edge.py, A/edge.log, A/multi.py, A/census.py, A/large.py, A/large_final.log, A/large_first.py, A/large_first.log, A/large_uniform.py, A/large.log, A/large_check.py, A/large_check_wide.log, A/large_check.log, A/rect_cert.py, A/series.py, A/series.log, A/growth.log, A/fastseries.py, A/fast.log, A/fast144.log.

## M4.18 · Late coefficients and optimal truncation at half size
Status: Open / Diagnostic  
Priority: medium

Outside SAM, Fourier analysis. The first 144 nonconstant coefficients were negative, with two recurrences agreeing through 28. The candidate j a_j/a_{j+1}→4G (Catalan constant G) has value about 3.63333 at j=143 and extrapolations near 3.6639. Moving 4^j into the rational numerator corrected a precision floor. Compensating the omitted power resolved an interval containing zero, giving scaled residual [−4.2964320048,−4.2964320047] at M=120. All-order signs, the ratio limit and the limiting residual remain open.

Artifacts: fourier.py, A entries F56, F57, F58, F59, F60. A/RESULTS_INDEX.md, A/EVIDENCE.sha256, A/audit.py, A/REPORT.md, A/READING_NOTES.md, A/samcalc_v2_1.py, A/outbox.jsonl, A/series.py, A/series.log, A/large_final.log, A/multi.py, A/census.py, A/growth.log, A/fastseries.py, A/fast.log, A/fast144.log, A/ratio.py, A/ratio.log, A/ratio80.py, A/ratio80.log, A/ratio144.py, A/ratio144.log, A/borel_raw.py, A/borel_raw.log, A/borel.py, A/borel.log, A/large.py, A/residual.py, A/residual.log, A/residual_raw.py, A/residual_raw.log, A/residual80.log, A/edge.py.

## M4.19 · A finite menu for adaptive chain identification
Status: Unconditional  
Priority: highest

Outside SAM. For n≥4 known positive masses, known walls and baseline, at most three changed internal compliances remaining positive, take the full endpoint response at t₀=s₀²>0. By F105-81 each support triple yields at most one chain, since the stripped upper-right entry is (RL)₁₂+t₀R₁₂L₁₂r_middle. For C≥2 distinct survivors, any set of (2n−3)·binom(C,2)+1 distinct positive t excluding t₀ contains a single left scalar probe separating all of them. Choose the probe by evaluating the candidate functions before measuring. This permits an arbitrarily narrow open frequency interval with exact data.

Indeed g₁ is a trailing principal cofactor divided by det(tM+K). For two chains the cross difference has degree ≤2n−2 since both leading mass products agree. It is nonzero by the continued-fraction stripping in B/REPORT.md lines 617–624. Both denominators are positive on t>0 and t₀ consumes one root. A union bound over pairs gives the menu. In F105-82 all 20 triples on seven masses survive t₀=1, giving an upper bound of 2091 menu points. The first trial t=2 already gives a minimum gap >8×10^−10 for the recorded increments (1,−1,2)×10^−5 on links (1,3,6).

Artifacts: chains.py, B F105 entries 63, 77, 81, 82, 83. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/laplace2.py, B/laplace2.log, B/laplace2.err, B/probe.py, B/probe.log, B/triples.py, B/triples.log, B/triples.err.

## M4.20 · Finite hardware choices for adaptive recovery of k changes
Status: Unconditional  
Priority: highest

Outside SAM. For 3≤k≤n−1 in M4.19, put D=binom(n−1,k) k^k. One full first measurement and at most k−2 adaptive left scalars suffice with every adaptive choice from the same arbitrary positive grid of (2n−3)·binom(D,2)+1 distinct t values excluding t₀. This bounds available settings, with exact arithmetic and candidate selection as in F105-83. To see this, pad supports to k. After the first measurement each support is contained in one irreducible rational graph of dimension at most k−3 from F105-81. Its degree is at most k³ by intersecting three transfer-entry equations of degree ≤k and keeping the graph component. In detail use stripped entries 12,11,22, which determine the middle and two outside links in that order where the denominators are nonzero. The fourth follows by determinant one. The graph is irreducible on this open domain. The projective hypersurface degree inequality gives the bound on its closure.

Keep a cover by complex components containing admissible candidates. Freeze any piece with only one candidate. On each other piece pick two distinct admissible candidates and avoid their finitely many collisions using M4.19. Each measured scalar gives a proper hypersurface cut of degree ≤k since numerator and denominator are multi-affine in the k stiffnesses (each update has rank one), and clearing the product of compliances preserves multi-affinity. Thus each cut multiplies total degree by at most k and decreases active dimension. After k−3 cuts there are at most D candidates by the degree bound. The final scalar avoids all pair collisions. The grid also covers intermediate choices because each stage uses at most D witness pairs, and past measurements already agree on all candidates.

Artifacts: chains.py, B F105 entries 63, 76, 77, 81, 83. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/laplace2.py, B/laplace2.log, B/laplace2.err, B/probe.py, B/probe.log, B/positive.py, B/high.py, B/high.log, B/high.err, B/positive.log, B/triples.py, B/triples.log, B/triples.err.

## M4.21 · Sharp one-tone location of a single link
Status: Unconditional  
Priority: highest

Outside SAM. For a single nonzero compliance increment d>−1 on a unit chain n=N−1, θ=π/(2N) yields Z=exp(2ijθ)d/(1+P_jj d). The projective design θ=π/(2L), L=N−2≥3 off resonance, permits relative error below sin(π/(2L)) for location. All 200 demodulations succeeded at 100 trits. The two-change comparison follows in M4.22.

Artifacts: chains.py, B F105 entries 56, 57, 58. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/traveling.py, B/traveling.log, B/traveling.err, B/probe.py, B/probe.log.

## M4.22 · When two sinusoidal tones fail and two Laplace rates suffice
Status: Unconditional  
Priority: high

Outside SAM. At N=12 the F105-45 two design tones admit reflected changes cot(π/24)/tan(π/48) at links 1,2 with identical full matrices. The finite filter N=6…35 skipped unresolved divisions. In contrast, any two distinct positive Laplace rates separate positive chains with known masses and walls differing on ≤4 internal links. Against a known baseline with ≤2 changes, a first full matrix leaves finite candidates and a second adaptive quadratic form suffices. The original five-mass check returned one candidate instead of two due to a Schur sign error. The corrected mirror pair uses increments (−u/[(2+t(1+u))(2+t)−1],u). At t=u=1 two candidates reduce to one at t=4. The seven-mass signed recovery gave −5/7 and 23/4. No native verdict applies to the sign error.

Artifacts: chains.py, B F105 entries 60, 61, 62, 63, 64, 65. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/mirror.py, B/mirror.log, B/mirror.err, B/probe.py, B/probe.log, B/laplace2.py, B/laplace2.log, B/laplace2.err, B/laplace.py, B/laplace.log, B/laplace.err.

## M4.23 · Four prescribed rates can fail on a chosen baseline
Status: Unconditional  
Priority: highest

Outside SAM. For every k≥4 and any prescribed k distinct positive rates there exists a positive symmetric baseline admitting distinct reflected ≤k-link changes with equal full measurements. The baseline may depend on the rates. This quantifier explains compatibility with M4.4, which uses known lower bounds. For k=4 the 11-mass example has X≈14.0295546470163754819 with squared rates (1,2,3,4)×10^−6 at 360 trits. Squared rates 3,18,108,648 separate that example at 160 trits. Any ratio c>1 works for geometric squared rates with a sufficiently high starting value depending on k,c and the two lower bounds. Under F105-76 with d≤2k differences and transfer entries bounded by H≥1, discrepancy E gives maximum link error ≤2·3^(d−1)H^(2d−1)E/t_min.

Retain the positive determinant tests at t=1,…,k and negative witnesses after scaling by 10^−10 for k=2…6. Selected sensitivity minors turned negative at k=4,5 in seed 107, while seed 91 gave negative consecutive minors at 5,6,7. The key coefficient determinant changes from 93093 to −79028898428025 on [1,15] with a simple positive crossing. F105-79 also records 200 seed-105 positive tests across k=1…8.

Artifacts: chains.py, B F105 entries 66, 67, 68, 69, 70, 71, 76, 78, 79, 80. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/positive.py, B/positive.log, B/slow.py, B/slow.log, B/probe.py, B/probe.log, B/sym.py, B/sym.log, B/sub.py, B/sub.log, B/small.py, B/small.log, B/reduce.py, B/reduce.log, B/jac.py, B/jac.log, B/bridge.py, B/bridge.log, B/bridge.err, B/high.py, B/high.log, B/high.err.

## M4.24 · The three-rate boundary on positive paths
Status: Open / Diagnostic  
Priority: high

Outside SAM. Global recovery for any three distinct positive Laplace rates and ≤3 changes remains open. On symmetric odd chains the local result excludes nonsymmetric small perturbations on at most three reflected pairs. The global mirror exclusion covers three unequal pairs with the innermost touching the center. Seed 505 mixed-product probes at half-lengths 3,4,6,10 found no nonpositive selected determinant in retained opposite-sign cases. M4.19 resolves adaptive choice for three changes, leaving the prescribed-rate question distinct.

Artifacts: chains.py, B F105 entries 72, 73, 74, 75, 81. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/sym.py, B/sym.log, B/sub.py, B/sub.log, B/positive.py, B/probe.py, B/positive.log, B/probe.log, B/mix.py, B/mix.log, B/triples.py, B/triples.log, B/triples.err, B/laplace2.py, B/laplace2.err, B/laplace2.log.

## M4.25 · Binary strings with identical spectra and no constant intertwiner
Status: Unconditional  
Priority: highest

Outside SAM. For fixed ends, uniform tension, equal spacing and masses 1 or 2, the first nonreflection twins are 12112212 and 12212112. Interleaving nonpalindromic factors yields 2^(k−1) reflection classes. The eight-site pencil has equal spectra for every contrast, yet constant intertwiner dimension zero. The original ordinary task FOUR_BEADS_8 returned REFUSED, CONTRACT_REFUSAL, “Supply exactly the declared mathematical fields”. Replacing precision_bits with name gave FOUR_BEADS_8B COMPLETED, ALL_PARAMETERS, invertible_exists false. Neither returned control_outcome.

Through length 22 every twin pair is connected by interleaving reversals. The conjectured extension to all lengths fails at 24, correcting the preliminary focus on 26. Under variable contrast the first derivative fixes mirror sums and the quadratic coefficient restricts the remaining signs. If N=beads+1 is an odd prime with every unit of form ±2^j, universal twins agree up to reflection. The split check through 20 and at 26 reached maximum absolute left sum 64.

Artifacts: chains.py, spectra.py, B F105 entries 1, 2, 11, 12, 13, 14, 15, 16, 17, 18. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/probe.py, B/probe.log, B/census.py, B/census.log, B/extend.py, B/extend.log, B/extend.err, B/perturb.py, B/perturb.log, B/native_input.py, B/beads.json, B/beads.submitted.json, B/FOUR_BEADS_8.json, B/native8.json, B/native_fixed.py, B/beadsB.json, B/beadsB.submitted.json, B/FOUR_BEADS_8B.json, B/native8B.txt, B/exceptions.py, B/exceptions.log.

## M4.26 · Recovering orientation bits from a single calibrated drive
Status: Unconditional  
Priority: highest

Outside SAM. For k interleaved 12/21 factors with labelled ends, k individual modal ratios recover the orientations. The 80-site test resolved 64 combinations. High-mode contrast grows beyond 3(4/3)^(2^(j−1)) on level j≥2 while the next root gap falls below 3/[3^(j−1)(4/3)^(2^(j−1)−1)]. The initial midpoint radius 2^−89 could miss part of the 2^−88 bracket. Outward endpoint rounding left A crossing zero at levels 6 and 7. At 7, AB=1 and B<−3×10^40 give −1/(3×10^40)<A<0.

For the normalized forced compliance relative to all 21, the quadratic coefficient (2/3)Σb_j9^(j−1) encodes the bits. For k≥2 and 0<x≤9^−k the minimum spacing x(1/p₂−1/p₁) is asymptotic to 16x²/3, giving a strict half-spacing error guarantee. Direct propagation at k=5 lost denominator positivity. Difference propagation resolved all 126 responses through k=6, where spacing was [1.88843066075,1.88843066076]×10^−11. Pair with M4.7 on ambiguity removed by phase-sensitive readouts.

Artifacts: chains.py, spectra.py, B F105 entries 2, 3, 4, 5, 6, 7, 8, 9, 10, 85. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/probe.log, B/probe.py, B/modes.py, B/modes.log, B/contrast_fixed.py, B/contrast_fixed.log, B/contrast_fixed.err, B/contrast.py, B/contrast.log, B/fixed.py, B/fixed.log, B/stable.py, B/modes_lib.py, B/lead.md, B/readout.py, B/readout.log.

## M4.27 · Contrast-specific twins and reversal of unequal modules
Status: Unconditional  
Priority: high

Outside SAM. For X=122211121212 and Y=12221221212, X c Y and Y c X coincide at contrast two for any single separator c. The x² coefficient of the difference is −72(t−1)(t−2), distinguishing contrast-specific equality. A common endpoint difference h=(L−R)/D characterizes determinant preservation under external reversal for all lists. The positive h(−1) filter found three exact matches through length 16 after exclusions. The trial extension succeeded for 14/63 binary s through length five.

At 26 sites, translation of module bits accounts for 12 disconnected classes and three-list exchange for four. The orientation census through 15 has 2,4,24 coincidence classes at 9,12,15 only. Fixed-end pair counts at lengths 23–32 are 152,38,0,250,112,0,600,0,216,996 with an extra quadruple at 26. The filter had 243 surplus buckets at 32. Use exact comparisons for the census.

Artifacts: chains.py, spectra.py, B F105 entries 12, 18, 19, 20, 21, 22, 23, 24, 25, 52, 54. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/census.py, B/census.log, B/extend.py, B/extend.log, B/extend.err, B/probe.py, B/probe.log, B/exceptions.py, B/exceptions.log, B/classify.py, B/classify.log, B/modes_lib.py, B/lifted.py, B/lifted.log, B/swap.py, B/swap.log, B/slope.py, B/slope.log, B/split.py, B/split.log, B/family.py, B/family.log, B/ansatz.py, B/ansatz.log, B/ansatz2.py, B/ansatz2.log, B/coverage2.py, B/coverage2.log, B/arm_ext.py, B/arm_moves.py, B/arms.py, B/coverage2.err, B/arm_ext.err, B/arm_ext.log, B/arm_moves.log, B/arms.log, B/coverage.py, B/coverage.log, B/coverage.err.

## M4.28 · An invisible joint with moving even modes
Status: Unconditional  
Priority: highest

Outside SAM. For positive masses, fixed ends and unit links except a variable positive joint, equal in-phase end forcing is insensitive to joint stiffness exactly when the disconnected free-tip determinants agree. Two settings suffice as rational functions. For equal arms in this spectral sense, odd-indexed squared frequencies stay fixed and even ones strictly increase. The arms U (2m) reverse(U) m and reverse(U) (2m) U m give a family for m>0, including M4.27 at U=12,m=1.

The first arm twins occur at six and the first exceptions to this family at nine. Block reversals connect every pair through 17 and miss one of 165 at 18. For equal-E arms A,B of length n the construction X=A reverse(B), then X c A versus reverse(X) c B, gives equal E at 3n+1 or 3n with rigid fusion. Universal disconnection failed at n=18,c=2. Pair counts for 18–25 are 165,2,294,112,496,0,1311,76 with one quadruple at 18 and four at 24. The filter at 25 produced 101147 surplus buckets.

Artifacts: chains.py, spectra.py, B F105 entries 22, 25, 26, 27, 28, 29, 30, 31, 32, 52, 53, 54. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/swap.py, B/swap.log, B/extend.py, B/extend.log, B/census.py, B/probe.py, B/census.log, B/extend.err, B/probe.log, B/family.py, B/family.log, B/ansatz.py, B/ansatz.log, B/ansatz2.py, B/ansatz2.log, B/slope.py, B/slope.log, B/arms.py, B/arms.log, B/arm_moves.py, B/arm_moves.log, B/arm_ext.py, B/arm_ext.log, B/arm_ext.err, B/coverage2.py, B/coverage2.log, B/coverage2.err, B/coverage.py, B/coverage.log, B/coverage.err.

## M4.29 · Two changed links from five low-frequency coefficients
Status: Unconditional  
Priority: high

Outside SAM. On a known positive mass grid with unit wall compliances, A₀,B₁,C₂,A₁,B₂ determine three compliance moments and two ordered sums, separating positive chains differing on ≤4 links. One change uses A₀=2−4/R and B₁=2P₁/R−M. For two on unit baseline and masses, spacing is (ac−b²)/d in the corrected moment variables of F105-36. Six unit masses with increments (1,2) at (1,4) versus (2,1) at (2,5) agree through first order and in A₂,C₂ but have B₂=±7/5. The initial n+1 coefficient failed a site assertion. Restoring the square term gives n, passing the seven-increment alphabet through n=10 and four 120-trit checks.

Artifacts: chains.py, spectra.py, B F105 entries 33, 34, 35, 36, 37, 38, 39. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/inverse2.py, B/inverse2.log, B/probe.py, B/inverse2.err, B/probe.log, B/inverse.py, B/inverse.log, B/inverse.err.

## M4.30 · Taylor order and tone count for sparse local inversion
Status: Unconditional  
Priority: highest

Outside SAM. On the unit path n≥2k+1, N=n+1, the transformed derivative exp((2j−n)z/N) gives position moments. With positive links, ℓ¹ changes ≤ρ, η=3ρ/N≤1/4 and H=(2N)^(2k−1), 64ηH<1 gives inverse constant H/(1−64ηH). Order k suffices locally and order k−1 permits mirror aliases. For θ_l=(2l−1)π/(2N), the analogous derivative has unit modulus. With τ=2tan(θ_k/2)ρ≤1/4, H=2k/sin(π/N)^(2k−1) and 4τH<1, the constant is H/(1−4τH). Any k−1 fixed distinct angles in (0,π/2) avoiding poles allow collisions.

On eight masses, increments (1,−2,3)×10^−10 at (1,4,6) left one of 35 Taylor supports and one correction reduced the error bound from 4.877×10^−20 to 6.577×10^−30. The corresponding 10^−5 tone experiment excluded all 34 incorrect triples at normalized complex error ≤10^−8. M4.22 describes the global boundary.

Artifacts: chains.py, spectra.py, B F105 entries 40, 41, 42, 43, 44, 45, 46, 47, 48. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/jets.py, B/jets.log, B/jets.err, B/probe.py, B/probe.log, B/tones.py, B/tones.log, B/tones.err.

## M4.31 · Fourier conditioning bounds on the real signed inverse
Status: Unconditional  
Priority: high

Outside SAM. Let d=2k, N≥d+2. Conjugate completion of the k quadrature tones gives d consecutive Fourier powers after unit phase changes. Thus for normalized data bounded by one, the completed Euclidean norm is ≤√d, and the real coefficient ℓ¹ norm is ≤d/σ_min(V_block) by M4.4 (A F34), padding to d sites. For N≥4d² the sharper F105-49 value L is attained by alternating consecutive coefficients and is asymptotic to (2N/π)^(d−1)/(d−1)! at fixed d. This gives a common Fourier paper with distinct real and complex norm results. See M4.4 for A artifacts and M4.6 for the square-root correction.

Artifacts: chains.py, spectra.py, B F105 entries 45, 46, 49, 50, 51, 55, 59. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/tones.py, B/tones.log, B/tones.err, B/probe.py, B/probe.log, B/sharp2.py, B/sharp2.log, B/sharp2.err, B/sharp.py, B/sharp.log, B/sharp.err, B/column.py, B/column.log, B/columnB.log, B/columnB.err, B/sharp_lib.py.

## M4.32 · Does a cluster maximize every signed inverse column?
Status: Open / Diagnostic  
Priority: medium

Outside SAM. In the unresolved range d+2≤N<4d², the Euclidean bound in M4.31 does not settle equality to L. The full cyclic sweep through N=17 covered 4649 representatives in 56 size pairs. The nonconsecutive column upper norm was at most 0.667675 L and the consecutive upper agreed within 10^−6 relative. Preserve the separate column conjecture and whole-norm question.

Artifacts: chains.py, spectra.py, B F105 entries 49, 50, 51, 55, 59. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/sharp2.py, B/sharp2.log, B/sharp2.err, B/probe.py, B/probe.log, B/sharp.py, B/sharp.log, B/sharp.err, B/column.py, B/column.log, B/columnB.log, B/columnB.err, B/sharp_lib.py.

## M4.33 · Adaptive probes on rings and paths
Status: Unconditional  
Priority: medium

Outside SAM. Under B/../THREE/REPORT.md T3-65 for an unbiased ring, θ=N/M bounded away from zero and ≤1+1/M, d=KM→0, k/K∈[1,2], nd/M²→B>0, the fast-to-slow odds ratio divided by d approaches θ coth(θ/2). Its derivative (sinh θ−θ)/(2sinh²(θ/2)) is positive. The slow logit error is O_P(d^(1/4)/M). A companion section to M4.20 can compare selecting a rate after pilot data, keeping particle cost separate from the count of exact path measurements. Additional source B/../THREE/REPORT.md line 335 onward.

Artifacts: chains.py, spectra.py, B F105 entries 81, 83, 84. B/RESULTS_INDEX.md, B/REPORT.md, B/READING_NOTES.md, B/samcalc_v3_0.py, B/outbox.jsonl, B/overview.md, B/reconcile.py, B/reconcile.log, B/triples.py, B/triples.log, B/triples.err, B/laplace2.py, B/probe.py, B/laplace2.err, B/laplace2.log, B/probe.log.

## M4.34 · One signed integer inequality at a smaller uniform threshold
Status: Unconditional  
Priority: highest

SAM arithmetic. At X=m^(m²), k=m³ use d(n)=μ(n)m^ω(n) or d(n)=f_P(n)m^ω(n), where f_P has Dirichlet series ∏(1−p^(−s)−q^(−s)) over a complete pairing of primes ≥5 (D F41,F85). Put A_j=Σ_{jn≤X}d(n)(X−jn)^k, Z=X^(2k+1), N_±=Z+Σ_{j≤X}max(0,±A_j)². For either sign, or the combined N=N_++N_−−Z, ordinary RH is equivalent to 3^(m²) N < 8^(m²) Z along an unbounded sequence of integers m≥2. The same holds for the D F90 prefix weights, retaining unit weight through fraction 1−2^(−m) of each prefix with its own normalization Z′. The threshold is uniform over fresh matchings. D F85–92 give off-line log(N/Z)/log X→2Θ−1>0, while on RH the limsup of log(N/Z)/m² is at most 1/2+2E₁(1). Combining signs costs at most log 2 before division. The original base 2 still works for μ; on the literal grid consecutive pairing exceeds log 2 even on RH.

For the new rational threshold, convexity bounds 1/(1+t) by 1−min(t,1)/2−min((t−1)₊,1)/6 for t≥0. Integrate against y exp(−t), y=1/e, to get 1/2+2E₁(1)≤1/2+y+2y²/3+y³/3. The exponential series through degree six gives y<7/19. The first three terms of 2 atanh(5/11) give a lower bound for log(8/3). FOUR_109_BASE83 compares the latter with the polynomial at 7/19 and returns COMPLETED, EXACT_SIGNED_LOG sign 1, ordinary task without control_outcome. This improves the earlier sufficient base 3 and leaves independent arithmetic closure open.

Artifacts: arithmetic.py, C entries F40, F41, F42, F40a, F40b, F40c, F42.1, F42.2, F42.3, F42.4, F42.5, F42.6, F42.7. C/RESULTS_INDEX.md, C/REPORT.md, C/READING_NOTES.md, C/outbox.jsonl, C/overview.md, C/gap.md, C/analytic_basis.md, C/index.py, C/SHA256SUMS, C/samcalc_v3_0.py, C/integers.py, C/integers.jsonl, C/integers.err, C/N.json, C/N.submitted.json, C/Nplus.json, C/Nplus.submitted.json, C/FOUR_MARGIN_N.json, C/FOUR_MARGIN_NPLUS.json, C/quotient.py, C/quotient.jsonl, C/quotient.err. D/REPORT.md F41,F85–92, ../../reading/06_REPORT.md lines 1795–1941 and following F92, margin.json, margin.submitted.json, margin.preview.txt (truncated wrapper display), margin.return.json (full FOUR_109_BASE83), outbox.jsonl. D/diag85.py, D/diag85.log, D/margin85_initial.py, D/margin85_initial.log, D/margin85.py, D/margin85.log, D/FOUR_PAIR_MARGIN.json, D/FOUR_PAIR_MARGIN.submitted.json, D/evidence/FOUR_PAIR_MARGIN.json. D F89 retained the unavailable mpmath attempt and failed −0.105 assertion before correcting the series bound near −1.105. FOUR_PAIR_MARGIN returned COMPLETED, EXACT_SIGNED_LOG sign 1 without control_outcome.

## M4.35 · From terminal overlap to a single dyadic readout
Status: Unconditional  
Priority: highest

SAM arithmetic. At fixed interior weights the energy exponent is one, while removing any fixed endpoint derivative jet retains exponent 2Θ−1. For 1/2≤t≤1, E_X(t)=X^o(1)[X^(2Θ−1)+X(1−t)²]. The terminal overlap integral from 1−X^−α to 1 divided by log X tends to (1−Θ−α)₊. D F142 sharpens C F6. With b=bitlength(X), l=bitlength(b), δ=2^(−max(2,floor(b/2)−ceil(b^(2/5)/√l))), δJ_X(1−δ) tends to 1 on RH and 0 otherwise. This supplies a single displacement where the earlier fixed-power transition alone is inconclusive.

The two shrinking endpoint pairs have radii asymptotic to √2 log X/√X and (log X)²√E_X(1)/(H₁(1)√X). All eight finite Gram determinants were positive across four cutoffs and two weights. At 256 the terminal determinant was 140407222. FOUR_GRAM256 returned COMPLETED, EXACT_LOG_EXPRESSION without control_outcome.

Artifacts: arithmetic.py, C entries F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F11, F8.1, F8.2, F8.3, F8.4, F8.5, F8.6, F8.7, F8.8. C/RESULTS_INDEX.md, C/REPORT.md, C/READING_NOTES.md, C/outbox.jsonl, C/overview.md, C/gap.md, C/analytic_basis.md, C/index.py, C/SHA256SUMS, C/samcalc_v3_0.py, C/path_check.py, C/path.log, C/gram.json, C/gram.submitted.json, C/gram.return.json. D/REPORT.md F61–62,F137,F142 and ../../reading/06_REPORT.md lines 2846–2858.

## M4.36 · Signed motion of a conjugate pair
Status: Unconditional  
Priority: high

SAM arithmetic. For fixed 0<λ<1, both signs of n Re(z_n−1) for the terminal energy root attain shell exponent Θ over X^λ≤n≤X, even with pairing changes. The proof separates the critical convolution cone, middle gamma detection and coarse absorption for Θ=1. The analytic number theory auxiliary F22 gives N(1−d,T)≪T^(6d)log^C T for 0≤d≤1/16. At five cutoffs 256 through 1048576 the disk brackets had width 10^−10 with counts 0 and 2. The first paired unit disk was empty at 256, causing a failed fixed bracket. Expanding search found lower endpoint 1.0356821934 there and 0.0998475136 at the last cutoff versus ordinary 0.1422330694.

Artifacts: arithmetic.py, C entries F12, F13, F14, F15, F16, F17, F18, F19, F20, F21, F22, F23, F24, F25, F26, F14.1, F14.2, F14.3, F14.4, F14.5. C/RESULTS_INDEX.md, C/REPORT.md, C/READING_NOTES.md, C/outbox.jsonl, C/overview.md, C/gap.md, C/analytic_basis.md, C/index.py, C/SHA256SUMS, C/disks.py, C/disks.log, C/disks.err, C/samcalc_v3_0.py, C/paired.py, C/paired.log, C/paired.err. C/../TWO/REPORT.md T21.

## M4.37 · Prime satellites and smoothing of growing integer weights
Status: Unconditional  
Priority: high

SAM arithmetic. At fixed ordinary nonnegative integers the attracting count is four for primes and two otherwise. The satellite shift starts at −m(m+1)log m/log X for prime m. The count is uniform through m≤(log X)^(1/2−ε). When m²log m/log X tends to a positive integer d the smoothed count instead follows primality of m+d, with tuned second pair m+(−d±id+o(1))/log X.

For m=(log X)^(a+o(1)), 0<a<1, raw limsup exponent 2B(a)−1 has max(a,Θ)≤B(a)≤Θ+a(1−Θ), whereas exponential smoothing gives 2max(a,Θ)−1. At a=0 the exponent is 2Θ−1. The distinction between a full schedule and subsequence matters for F35.

Artifacts: arithmetic.py, C entries F27, F28, F29, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39. C/RESULTS_INDEX.md, C/REPORT.md, C/READING_NOTES.md, C/outbox.jsonl, C/overview.md, C/gap.md, C/analytic_basis.md, C/index.py, C/SHA256SUMS. C/../TWO/REPORT.md T21,T23,T25–26.

## M4.38 · Exact quotient evaluation of the colored grid
Status: Unconditional  
Priority: high

SAM arithmetic. F43 groups floor quotients using poly(m,log X) X^(2/3) integer operations with primes only through √X. Seven direct signed grids were below threshold and three unsigned above. At m=2,X=65536 the exact comparisons against 16 were negative and positive respectively. FOUR_MARGIN_N and FOUR_MARGIN_NPLUS returned COMPLETED, EXACT_SIGNED_LOG without control_outcome. Five overlaps matched N,Z exactly and five additional signed grids were below threshold, reaching X=1073741824 with 65535 quotients. Keep these base-2 executions separate from the new rational bound in M4.34.

Artifacts: arithmetic.py, C entries F41, F42, F43, F44, F42.1, F42.2, F42.3, F42.4, F42.5, F42.6, F42.7, F44.1, F44.2, F44.3, F44.4, F44.5. C/RESULTS_INDEX.md, C/REPORT.md, C/READING_NOTES.md, C/outbox.jsonl, C/overview.md, C/gap.md, C/analytic_basis.md, C/index.py, C/SHA256SUMS, C/samcalc_v3_0.py, C/integers.py, C/integers.jsonl, C/integers.err, C/N.json, C/N.submitted.json, C/Nplus.json, C/Nplus.submitted.json, C/FOUR_MARGIN_N.json, C/FOUR_MARGIN_NPLUS.json, C/quotient.py, C/quotient.jsonl, C/quotient.err, C/large.py, C/large2.json, C/large2.err, C/large3.json, C/large3.err, C/large4.json, C/large4.err. 

## M4.39 · Two integers at one cutoff and the unsigned crossover
Status: Unconditional  
Priority: highest

SAM arithmetic. Fix w≥2, l=wR, X=2^(l+floor√R), D=X⁴. Let b_n be largest with X b_n^R≤nD^R. Form A=Σ_{n≤X}μ(n)(D−b_n)^l and B=wΣ_{n≤X}μ(n)b_n(D−b_n)^(l−1). Ordinary RH is equivalent to A²+B²<XD^(2l) for arbitrarily large w with arbitrarily large R at each such w. The derivative component separates phases. A separate sparse one-sign version uses w³+1 sites for even l, X=2^l and w→∞ with w≤log l.

Without signs the twin test eventually passes at fixed w=2…9 and fails for w≥10. All ten signed rows passed, while four unsigned exceeded threshold including (8,2) and (9,2), which eventually reverse. The largest cutoff was 2097152. This is a concrete reason to preserve the order of quantifiers.

Artifacts: arithmetic.py, C entries F45, F46, F47, F48, F49, F50, F50.1, F50.2, F50.3, F50.4, F50.5, F50.6, F50.7, F50.8, F50.9, F50.10. C/RESULTS_INDEX.md, C/REPORT.md, C/READING_NOTES.md, C/outbox.jsonl, C/overview.md, C/gap.md, C/analytic_basis.md, C/index.py, C/SHA256SUMS, C/samcalc_v3_0.py, C/twin.py, C/twin.jsonl, C/twin.err. C/../THREE/REPORT.md T8a.

## M4.40 · Superseded meshes and the independent estimate
Status: Open / Diagnostic  
Priority: medium

SAM arithmetic. The absolute-value mesh used O(log³X) sites before the one-sign refinements. The R≈log X/(loglog X)² stretched-power design was superseded without a separate computation. Monotonicity at a moving weight alone does not transfer the required bounds to shorter prefixes. F35 corrected the high-frequency left boundary. In auxiliary analytic number theory the exploratory .99 prime-gap exponent was replaced by O(Y^(1−δ)) for some δ>0. Independent control of the integer inequalities on unbounded parameters remains open.

Artifacts: arithmetic.py, C entries F9, F51, F52, F52a, F52b. C/RESULTS_INDEX.md, C/REPORT.md, C/READING_NOTES.md, C/outbox.jsonl, C/overview.md, C/gap.md, C/analytic_basis.md, C/index.py, C/SHA256SUMS, C/../TWO/REPORT.md. 

## M4.41 · A smaller integer threshold by retaining diagonal oscillation
Status: Unconditional  
Priority: highest

SAM arithmetic. In M4.34 replace the comparison with **5^(m²) N < 12^(m²) Z**, and likewise for N′,Z′. This strengthens the sufficient uniform base from 8/3 to 12/5, retaining both signs separately, their sum with one baseline, and arbitrary fresh matchings. On RH use σ=1/2+1/(4 log m). The quadratic log expansion D F71 eq. (71.1) applies on the vertical contour by the same absolute cubic remainder and small-pair bounds, with the reciprocal term controlled separately by F88 or F92. The mixed sum costs at most E₁(1)/2+o(1) by AM–GM. Keep the diagonal at D(1/4)+o(1), using C F40b through m⁴ for the Riesz kernel and D F92 through exp(m log m) for the short average. Beyond these heights the original absolute tails suffice. Squaring and summing as in D F88 bounds the critical limsup by 1/2+2D(1/4)+E₁(1). The off-line divergence from M4.34 is unchanged.

By C F40a the maximizing v satisfies v+arg(1+iv)=π and v>2 since sin 2+2 cos 2>0 (alternating Taylor lower sums through degrees 7 and 6 suffice). Write E₁(1+iv)=exp(−1−iv)∫₀^∞ exp(−x)/(1+x+iv) dx by Laplace integration. On intervals starting at 0,1/2,1,2 the reciprocal modulus is bounded by 448,400,354,278 thousandths respectively. Thus 2D(1/4)≤(7/19)(448−48·3/5−46·9/25−76·13/100)/1000 using 19/7<e<11/4. Also E₁(1)<221/1000 by γ>0.576 from D F89 and the alternating series through j=5. The first two terms of 2 atanh(7/17) exceed the resulting rate bound. FOUR_109_DIAGONAL returned COMPLETED, EXACT_SIGNED_LOG sign 1 for this last rational difference, without control_outcome. Both the simpler M4.34 certificate and this refinement remain available. The derivation leaves the optimal uniform threshold open.

Artifacts: M4.34, C/REPORT.md lines 795–832, D/REPORT.md F71,F73,F85–92, ../../reading/06_REPORT.md lines 1504–1514,1540–1558,1795–1952, diagonal.json, diagonal.submitted.json, diagonal.return.json (full FOUR_109_DIAGONAL), outbox.jsonl.

## M4.42 · Recovering the Run 108 arithmetic source register
Status: Unconditional  
Priority: high

Editorial provenance outside SAM. The mounted ../../reading/06_REPORT.md equals D/REPORT.md byte for byte. Although D lacks a standalone results index, D/index108.py retains 46 group descriptions. The reconstructed guide maps F1–176 to lines, verifies all 209 listed SHA-256 digests and records the 34 full native returns. Of these 33 completed and one failed. None supplied control_outcome. This gives a direct source register for the manuscript chapters without changing the historical run.

Artifacts: evidence108.py, guide108.md (expanded source paths, hashes, keys and outcomes), D/index108.py, D/evidence_manifest.sha256, D/REPORT.md, ../../reading/06_REPORT.md.

## M4.43 · A scalar comparison recovered after integer overflow
Status: Open / Diagnostic  
Priority: medium

SAM arithmetic implementation. At w=6,R=3,X=786432 the signed squared ratio times 10¹² has floor 2496197. FOUR_SCALAR_6_3_S returned FAILED with OverflowError converting an integer to float. FOUR_SCALAR_6_3_S_BOUND returned COMPLETED, EXACT_SIGNED_LOG sign −1 for 2496198/10¹²−1. The upper bound recovers the threshold decision. Neither ordinary task returned control_outcome. D F3 reports seven other direct comparisons completed, with positive signs only for the two unsigned w=10 rows. Preserve the failed conversion alongside the integer data.

Artifacts: D/REPORT.md F3 lines 93–107, D/scalar.py, D/scalar.log, C/samcalc_v3_0.py, D/FOUR_SCALAR_6_3_S.json, D/FOUR_SCALAR_6_3_S.submitted.json, D/FOUR_SCALAR_6_3_S.return, D/evidence/FOUR_SCALAR_6_3_S.json, D/bound.json, D/bound.submitted.json, D/evidence/FOUR_SCALAR_6_3_S_BOUND.json and guide108.md entries FOUR_SCALAR_ for all direct inputs and returns.

## M4.44 · Seventeen residual readings certify the upper part of the 104-height census
Status: Unconditional  
Priority: highest

Analytic number theory outside SAM. Retain D F36–37 through height 22 and the 31 simple critical-line enclosures of radius 10^−15 from F39. For completeness above 22 through 104 use just the four-coefficient residuals at t=24,29,…,99 and 102. This compresses verification after discovery. For z=x+iy=ρ−1/2−it and Q=1−4z²/9, F38 gives Re Q^−4≥(17/81)|Q|^−4. Every missing off-line zero comes with a reflected mate at the same height, while a missing critical-line zero has projection factor one. Thus the common lower bound for a missing group is (34/81)|Q|^−4. For |y|≤9/4, |Q|≤1+4(1/4+81/16)/9<17/5. For 9/4≤|y|≤5/2, |tan arg Q|≤|y|/(2+y²)≤36/113, giving projection cos(4 arg Q)>8/25 by 1−8u²/(1+u²)² at u=36/113. Also |Q|≤√((1+25/9)²+(10/9)²) by separate bounds, but the needed sharper |Q|<96/25 follows by maximizing (9/4+y²−x²)²+4x²y² at x²=1/4,y²=25/4 and dividing its square root by 9/4.

Consequently throughout radius 5/2 the group lower bound exceeds 29/10000, using (34/81)(5/17)^4 inside and (16/25)(25/96)^4 outside. The first 16 centers cover [22,101.5] and have maximum residual upper bound 0.00273136371059616843. Center 102 covers [100,104] at radius 2 where |Q|<3 and (34/81)/81 exceeds 0.00337119165941338111. Positivity excludes any missing group. D F40’s original deletion check had least omitted-pair lower bound 0.66460314831708887598 at center 92. The new argument uses the original certified inputs and fresh rational margin checks.

Artifacts: D/REPORT.md F36–40, ../../reading/06_REPORT.md lines 772–879, D/local.py, D/local.log, D/local.err, D/affine.py, D/affine64.log, D/affine128.log, D/affine128.err, D/scan.py, D/scan0.log, D/scan0.err, D/scan1.log, D/scan1.err, D/locate.py, D/locate.log, D/locate.err, D/coverage.py, D/coverage.log, D/coverage.err, D/coverage104.py, D/coverage104.log, D/deletions.py, D/deletions.log, D/samcalc_v3_0.py, guide108.md (FOUR_BAND_6, FOUR_BAND_9, FOUR_BAND_16, FOUR_COVER_100, FOUR_COVER_104), mesh108.py, mesh108.tsv, outbox.jsonl. All five new GEN5_SIGNED_LOG_COMBINE tasks returned COMPLETED, EXACT_SIGNED_LOG sign 1, without control_outcome.
- FOUR_109_MESH_ANGLE — mesh_ANGLE.json, mesh_ANGLE.submitted.json, mesh_ANGLE.return.json
- FOUR_109_MESH_INNER — mesh_INNER.json, mesh_INNER.submitted.json, mesh_INNER.return.json
- FOUR_109_MESH_OUTER — mesh_OUTER.json, mesh_OUTER.submitted.json, mesh_OUTER.return.json
- FOUR_109_MESH_MAIN — mesh_MAIN.json, mesh_MAIN.submitted.json, mesh_MAIN.return.json
- FOUR_109_MESH_LAST — mesh_LAST.json, mesh_LAST.submitted.json, mesh_LAST.return.json

## M4.45 · Residual log summary parsing
Status: Open / Diagnostic  
Priority: low

Implementation outside SAM. The initial two-field parser encountered the three-field maximum summary and raised ValueError. Five wrapper attempts encountered missing task files before admission. Filtering rows beginning with a digit before unpacking restored all measurement rows and the five submissions in M4.44. No engine verdict exists for the local errors.

Artifacts: mesh108_initial.py, mesh108.py, D/coverage104.log, mesh108.tsv and M4.44 inputs and returns. Initial console exceptions had no separate log.

## M4.46 · A 49-sample horizontal certificate at height 65536
Status: Unconditional  
Priority: highest

Analytic number theory outside SAM. D F163 uses Re ζ+Im ζ on σ∈[1/2,2] because Re ζ alone is negative at the left endpoint. Retain every sixteenth original sample, spacing h=1/32. On cell r choose eight consecutive nodes starting at s=clamp(r−3,0,41), a=r−s. For 0≤u≤1 expand each degree-seven Lagrange basis at a+u in Bernstein form. Coefficient k of basis j is the coefficient of z^k in ∏_{b≠j}[(a−b)+(a+1−b)z]/(j−b), divided by binom(7,k), where b runs from 0 to 7. Thus each interpolant coefficient has rigorous lower bound equal to its computed value minus 8·10^−6 times the absolute weight sum. Nonnegative Bernstein weights sum to one.

D F163 bounds |ζ| by 3300 on radius 1/4 disks. Cauchy bounds the eighth derivative of the rotated functional divided by 8! by 4670·4^8. The product of distances divided by h^8 is at most (a+1)!(7−a)!/4 by u(1−u)≤1/4 and bounding all other factors separately. Subtracting the resulting interpolation allowance from each of 384 lower coefficients leaves minimum 456049507788636972253/18014398509481984000000 >0.0253 at cell 0, coefficient 0. FOUR_109_TOP49 returned COMPLETED, EXACT_SIGNED_LOG sign 1, no control_outcome. Hence 49 of 769 samples suffice for this horizontal step. D F163’s right tail, phase and vertical brackets retain the total of 86078 simple positive critical ordinates through 65536.

Artifacts: horizontal.py, horizontal.tsv, horizontal.json, horizontal.submitted.json, horizontal.return.json, outbox.jsonl, D/REPORT.md F157–163, D/top65536.dat, D/verify60.py, D/verify60.log, D/cert60.py, D/scan60.cc, D/scan60, D/scan_input60.py, D/high.in, D/FOUR_TOP65536.json, D/FOUR_TOP65536.submitted.json, D/evidence/FOUR_TOP65536.json, guide108.md and M4.48. The native comparison checks the minimum rational margin. The script independently constructs all interpolation weights using the retained EM reconstruction.

## M4.47 · Recovering the original coarse horizontal scan at height 16384
Status: Unconditional  
Priority: highest

Analytic number theory outside SAM. D F159’s initial mesh of 1/128 had minimum real component near 0.03075289, smaller than the linear interpolation allowance 38400/(8·128²). Its subsequent 1/1024 check used 1537 readings. Apply M4.46 instead to every third point of the original mesh. With 65 nodes, s=clamp(r−3,0,57), h=3/128, disk bound 1200, real component only and error 4·10^−6, all 512 Bernstein bounds after interpolation loss are positive. The minimum at cell 0, coefficient 0 is 24461858869342957629/1125899906842624000000 >0.0217. FOUR_109_TOP65 returned COMPLETED, EXACT_SIGNED_LOG sign 1, no control_outcome. This recovers a certificate from the previously insufficient coarse analysis. It preserves the historical refinement and the count 17905.

Artifacts: rescue.py, rescue.tsv, rescue.json, rescue.submitted.json, rescue.return.json, D/REPORT.md F157–159, D/scan.py, D/scan.cc, D/scan, D/scan_input128.py, D/scan8192.in, D/horiz8192.dat, D/horizontal1024.py, D/scan8192_1024.in, D/horiz8192_1024.dat, D/certify16384.py, D/certify16384.log, D/FOUR_TOP16384.json, D/FOUR_TOP16384.submitted.json, D/evidence/FOUR_TOP16384.json, guide108.md.

## M4.48 · Corrected phase scaling and the terminal angle bound
Status: Unconditional  
Priority: high

SAM arithmetic with finite zeta inputs. From 31 positive zeros through 104, the first two scans add 3542 and 14332. At Q=2^60 the initial theta code retained the old bitlength−57 shift, giving 32519 changes in the next band. The corrected bitlength−61 analysis on the same raw sums gives 21519,22883,23771 in the final three bands. The first count is superseded. The independent rotated horizontal count at 65536 agrees with 86078. The F160 lower sum 23070042195568044/10^18 leaves squared cosine at most 26301904935180933/1024250000000000000000 <0.00002568. The resulting liminf y/r exceeds 0.999987. FOUR_TOP65536 and FOUR_ANGLE65536 returned COMPLETED with signs +1 and −1 for the horizontal margin and comparison against 3/100000 respectively. Neither has control_outcome.

Artifacts: M4.44, M4.46–47, D/REPORT.md F156–163, D/scan_input.py, D/scan4096.in, D/scan4096.dat, D/scan4096.brackets, D/scan4096.log, D/horiz4096.dat, D/certify4096.py, D/certify4096.log, D/scanlarge.py, D/scan8192.dat, D/scan8192.log, D/scan8192.brackets, D/high60.py, D/cert60.py, D/angle.py, D/angle.log, D/angle4096_refine.py, D/angle4096_refine.log, D/verify60.py, D/verify60.log, guide108.md (all FOUR_ANGLE and FOUR_TOP inputs, submitted copies and receipts).
- D/high16384.dat, D/high16384.brackets, D/high16384.log, D/cert16384.brackets, D/cert16384.log
- D/high24576.dat, D/high24576.brackets, D/high24576.log, D/cert24576.brackets, D/cert24576.log
- D/high32768.dat, D/high32768.brackets, D/high32768.log, D/cert32768.brackets, D/cert32768.log

## M4.49 · From two signed sums to a scalar success graph
Status: Unconditional  
Priority: high

SAM arithmetic. In M4.39 replace X by 2^(wR) floor(2^√R) and keep only A²<XD^(2l). On blocks [N,N+H) with √N=o(H), H≤N, success density tends to one on RH for each fixed w≥2 and to zero off RH for sufficiently large fixed w. Using instead the integer factor floor_root(R²,2^floor_sqrt(R^5)) makes late successes off RH separated by more than any fixed gap. The F7 polynomial Q approximates the normalized reading on unit log dilations within 2^−l, with degree ≤l² for large l. For even l and w=max(2,floor(log₂l)), H_l=∫₀¹ Q² and max(1/2,log(1+H_l)/(2l log 2))→Θ. The comparison H_l<2^l on an unbounded subsequence characterizes RH. Use M4.43 for the finite implementation.

Artifacts: D/REPORT.md F1–9, ../../reading/06_REPORT.md lines 32–224, D/scalar.py, D/scalar.log, M4.39, M4.43 and guide108.md.

## M4.50 · Binomial filters and phase-free determinants
Status: Unconditional  
Priority: highest

Analytic number theory outside SAM. Write s=2+3z/(1−z), G=(s−1)ζ(s), a_j=[z^j](−zG′/G) and E for forward shift. The two filters ((1+E)/2)^floor√n and ((1+iE)/2)^floor_cuberoot(n) give output C_n with (1+|C_n|)^(1/n)→max(1,sup_{Re ρ>1/2}|(ρ+1)/(ρ−2)|). For F17 take m=2bitlength(n)+12, h=ceil√m and J(t)=((1−t²)/4)^m((1+t)/2)^h. With x_j=J(E)a_{n+j}, x₀²−x_{−1}x₁<1 for every n≥1 or for unbounded n is equivalent to RH. This cancels the leading conjugate phase. F18 gives a prime-only Laguerre alternative through 32^N.

The synthetic multiplier 1+4z² passed the original threshold at 4 and failed at tested n≥9. FOUR_FILTER_ACTUAL and FOUR_FILTER_PAIR at n=25 and FOUR_U_S and FOUR_U_P at n=1 for the revised filter returned COMPLETED with signs −1,+1 and −1,+1 respectively. These ordinary comparisons have no control_outcome.

Artifacts: D/REPORT.md F10–21, ../../reading/06_REPORT.md lines 225–460, D/filter.py, D/filter.log, D/filter.err, D/fast.py, D/fast.log, D/fast.err, D/universal.py, D/universal.log, D/universal.err, guide108.md with input, submitted and evidence paths for the four keys.

## M4.51 · Sparse distances and finite local exclusion
Status: Unconditional  
Priority: high

Analytic number theory outside SAM. For M4.50 coefficients, join two integer marks if T_n=a_n−2a_{n+1}+a_{n+2}>−1 at their distance n. On RH this graph is complete. Otherwise a finite coloring with C colors forces at least (M²/C−M)/2 failed pairs among M marks. The translated test takes b_j(τ)=Σ_ρ((3/2)/(2+iτ−ρ))^j including trivial zeros for j≥2. For |τ|≤T, d=ceil(80 log(T+5)), m≥100 an integer and B=max(1,max_{d≤k<2d}|b_{mk}|), the log of the largest node modulus clipped below by one is at most (log B+9d)/(md). This supplies a finite exclusion bound alongside the graph criterion.

Artifacts: D/REPORT.md F22–35, ../../reading/06_REPORT.md lines 461–771, D/local.py, D/local.log, D/local.err, guide108.md.

## M4.52 · Locating the terminal radius with noisy interior energies
Status: Unconditional  
Priority: highest

SAM arithmetic. For one ordinary or paired history per integer cutoff X let E(u)=P_X(1−u) as in D F50, A=E(0), B=∫₁^X D(v)²dv/v² with D(v)=∂_t V_t(v)|₁, r₀=√(A/B) and q=⟨M,D⟩/√(AB). All pairings are allowed between cutoffs. With b=bitlength(X), test E(2δ)>4E(δ/2) at δ=2^−k by binary search on integers ceil(30 log₂ b)≤k≤b. Each energy can have a fresh relative error up to 1/4. For sufficiently large X the test is true when δ≥2r₀ and false when δ≤r₀/2. Thus the first and last indices have opposite decisions. Bisect, keeping one true left endpoint and one false right endpoint until adjacent. The false endpoint gives 1/4<δ/r₀<2 in O(log log X) comparisons even if noisy decisions between the two forced regimes are nonmonotone.

Indeed the Taylor remainder of the history in norm is O(u²√X log²X) by D F61. Since B≍X/log⁴X, for 0≤u≤2b^−30 we have E(u)=A−2qu√(AB)+Bu²+o(A+Bu²) uniformly. D F163 implies |q|<0.01 eventually, so E(u)/(A+Bu²) lies between 0.98 and 1.02. The noiseless diagonal ratio (1+4v²)/(1+v²/4) at v=δ/r₀ is increasing, at most 2 below 1/2 and at least 8 above 2. Even multiplying or dividing by (1.02/0.98)(5/3) preserves the decisions. D F50 makes r₀ smaller than every fixed inverse log power, while A≥1 gives r₀≫log²X/√X. These facts justify the initial bracket.

Artifacts: D/REPORT.md F50,F59–62,F163, ../../reading/06_REPORT.md lines 1107–1138,1281–1350,3256–3272, M4.48 and outbox.jsonl. Algebraic derivation, no extra arithmetic run.

## M4.53 · Three dyadic energies recover the endpoint and angle
Status: Unconditional  
Priority: highest

SAM arithmetic. At the scale found in M4.52 take U=E(δ/2), V=E(δ), W=E(2δ) with relative errors ≤ε. Define a=(8U−6V+W)/3, c=2(W−3V+2U)/3 and d=−4U+5V−W. These are the constant, quadratic and linear coefficients of the interpolant in u/δ. For sufficiently small ε the estimates a, c/δ² and δ√(a/c) recover P_X(1), B and |z(X)−1| with relative error O(ε)+O_K((log X)^−K) for every fixed K. The angle estimate −d/(2√(ac)) has this absolute error.

Indeed δ/r₀ lies in [1/4,2], so the true constant and scaled quadratic coefficients are comparable and all observations are O(A). The Taylor remainder relative to A is now O(δ log⁴X), smaller than every inverse log power by D F50. Applying the three fixed linear combinations gives additive errors O(A) times the claimed rate. Division and square roots are stable in this bounded range. D F50 identifies r₀ with the root radius to the same precision. This replaces differentiating the F60 overlap profile by three interior energy evaluations. Search tolerance and final measurement precision are separate.

Artifacts: M4.52 and D/REPORT.md F50,F60 eq. (60.1),F62, outbox.jsonl.

## M4.54 · Signed history and bit recovery under changes of order
Status: Unconditional  
Priority: highest

SAM arithmetic. For the square walk s₀=0 and d_r=s_r−s_{r−1}=+1 when M_P(r²)≥3r s_{r−1} and −1 otherwise, Σd_r r^(1−2s)=(2s−1)F_P(s)/(6s)+E_P(s) with analytic error for Re s>1/2. D F43–46 transfer the M4.50 filter with m=floor(n/bitlength(n)), h=floor√m, k=floor√h, N=n+2m+h+k. The integer comparison |Σ_{r≤5^N} d_r g_{n,r}|²<2^(8N) tolerates 2^(m−3) recorded sign changes. A prefix discrepancy D costs O(DN²2^−m), permitting arbitrary permutations within blocks of length ≤2^(m/2−1).

For n≥8, R=2^n, b=bitlength(n)+4, a=b², N=(b−1)(b−2)floor(n log 2), take C_j=[z^j]Σ_{r≤R}d_r r^(1−2s_a(z)), s_a=1/2+a(1+z)/(1−z). Either sign gives log₂ max(1,max_{1≤j≤N} ±C_j)/n→2Θ−1, even for cumulative prefix disturbance R^o(1). At n=12 the 4096-bit, 336-order positive maxima before division by 68719476736 were 76716282922,42304600970,45065460745,212549201603,36478608483 for ordinary, consecutive, reversed blocks of 16, constant and alternating inputs. The original reversal index was one low for nonmultiples of 16 and failed before output. The corrected XOR-15 check used the same stream. FOUR_BIT_MU, FOUR_BIT_PAIRED, FOUR_BIT_REVERSE16, FOUR_BIT_ONES and FOUR_BIT_ALTERNATING completed with signs +1,−1,−1,+1,−1 against unity and no control_outcome. The asymptotic test uses 2^floor√n.

Artifacts: D/REPORT.md F41–49, ../../reading/06_REPORT.md lines 880–1106, D/bitread_initial.py, D/bits_initial.err, D/bits_initial.log, D/bitread.py, D/streams_12.json, D/bits_8.json, D/bits_9.json, D/bits_10.json, D/bits_11.json, D/bits_12.json, D/bits.err, D/bits.log, D/samcalc_v3_0.py and guide108.md (all FOUR_BIT inputs, submitted copies and evidence files).

## M4.55 · Hyperbolic length and the cost of terminal recovery
Status: Unconditional  
Priority: highest

SAM arithmetic. For a fixed history per path put V_t(x)=Σ_{n≤x} f_P(n)t^ω(n), P_X(t)=1+∫₁^X V_t(v)²dv/v² and let z(X) be its upper root near 1. Write β(z)=log(Im z/|1−z|²). The nonnegative excess of hyperbolic length over β(z(X))−β(z(A)) equals log(P_X(1)/P_A(1))+O_K((log A)^−K) for every fixed K. Consecutive integer chord distances give the same estimate. The sum of chord excesses divided by log X tends to 2Θ−1. The six finite windows at starts 65536,262144,1048576 had strictly larger cost than log energy change. At the first start ordinary values were 0.0010220657 versus 0.0001336342 and consecutive values 0.0012110162 versus 0.0007280773. The error estimate is additive.

Artifacts: D/REPORT.md F50–56, D/rootpath.py, D/rootpath.err, D/rootpath.log, D/root_ordinary_65536.log, D/root_ordinary_262144.log, D/root_ordinary_1048576.log, D/root_paired_65536.log, D/root_paired_262144.log, D/root_paired_1048576.log, C/disks.py, E/REPORT.md T20b, guide108.md.

## M4.56 · What a fixed number of common weights can recover
Status: Unconditional  
Priority: high

SAM arithmetic. D F57–59 place weak limits of reversed terminal histories in the Hardy model space for zeros attaining Θ>1/2. With B_* the associated Blaschke product, m fixed common secants at real weights in [ε,1] (including confluent derivatives), arbitrary coefficients and the same pairing throughout a cutoff, the residual energy fraction has liminf ≥|B_*(1)|^(2m)≥(1−0.00002568)^m. This exceeds 0.974 through m=1000. If no strict edge is attained the lower bound is one. Individual prime masks yielding a power saving therefore cannot be approximated to vanishing normalized distance by this fixed family.

The first 4096 comparison FOUR_ANGLE4096 gave +1 against 1/3000, with remainder 0.000352453133236896. Subtracting 1/16388 from the budget using the harmonic remainder gave FOUR_ANGLE4096B sign −1 against 0.000292. FOUR_ANGLE16384 gave −1 against 0.0001 before M4.48 tightened the bound. All three completed without control_outcome.

Artifacts: D/REPORT.md F57–64,F160,F163, E/REPORT.md T35, M4.48, D/angle.py, D/angle.log, D/angle4096_refine.py, D/angle4096_refine.log, D/certify4096.py, D/certify16384.py, guide108.md (all FOUR_ANGLE inputs, submitted copies and receipts).

## M4.57 · Exact margin and interpolation checks
Status: Unconditional  
Priority: medium

SAM arithmetic readout design. In M4.52 the cleared comparison margins are bounded below by 4·0.98·0.75−2·1.02·1.25=39/100 and twice that quantity at the other end. FOUR_109_SEARCH returned COMPLETED, EXACT_SIGNED_LOG sign 1 without control_outcome. Independent rational evaluation of the M4.53 coefficient functionals on 1,x,x² gave the identity matrix in order a,d,c. These checks apply to the dimensionless inequalities and interpolation, leaving the asymptotic onset unspecified.

Artifacts: interpolation_check.py, interpolation_check.log, search_margin.json, search_margin.submitted.json, search_margin.return.json and M4.52–53.

## M4.58 · Uniform base 9/4 and a shorter binary grid
Status: Unconditional  
Priority: highest

SAM arithmetic. For M4.34’s two integer readings (either sign or both, ordinary or arbitrary matching) the comparison **4^(m²) N < 9^(m²) Z** along an unbounded sequence is equivalent to ordinary RH at X=m^(m²). Alternatively take **X=m^floor(3m²/4)** and compare **N<2^(m²) Z**. Use N′,Z′ for the short final average. This improves M4.41 using the phase of the mixed term. The second result changes the cutoff, preserving D F89’s failure of base 2 at the original cutoff for consecutive pairing on RH. Both use the off-line divergence of D F85,F90. Neither supplies an independent upper bound on the integer sums.

On RH put h=log m, λ=lim log X/(m²h), W=E₁(1), D=D(1/4) of C F40a. At σ=1/2+1/(4h), for bounded |t|h→y the diagonal tends in normalized upper log to K=½∫k dμ with k=−cos(4yv), dμ=exp(−v)dv/v on [1,∞). D F73’s close-pair argument applies directly on this vertical line. The mixed contribution costs at most ½∫max(k,0)dμ≤W/4+K/2. Thus the total is ≤W/4+3D/2. For |t|h→∞ the diagonal is o(1) uniformly by D F88,F92 (integrate the limiting exponential integral by parts after uniform prime replacement). The mixed part costs ≤W/2 by AM–GM. These bounds hold through m⁴ and exp(mh) respectively, with the same reciprocal and integrated tail estimates as M4.41. Squaring and summing bounds limsup log(N/Z)/m² by λ/2+max(W,W/2+3D). M4.59 and M4.41 give an upper bound strictly below λ/2+0.310. At λ=1 and 3/4 this is below log(9/4) and log 2 respectively by the first three terms of twice the atanh series at 5/13 and 1/3.

Artifacts: M4.34, M4.41, M4.59, D/REPORT.md F71,F73,F85–92, ../../reading/06_REPORT.md lines 1540–1558 and 1795–1952, outbox.jsonl. The shorter cutoff concerns the number of summation sites. It makes no assumption on the cost of evaluating the paired coefficients.

## M4.59 · A cubic Laguerre bound for the diagonal maximum
Status: Unconditional  
Priority: high

Analytic estimate outside SAM. By C F40a the first maximizer at u=1 satisfies sin v+v cos v=0 and π/2<v<π. At v=101/50 the sum is positive using sine through degree 11 and cosine through degree 10 as alternating lower bounds. Hence v²>102/25. Write z=1+iv, P(z)=z³+9z²+18z+6. Under exp(−x)dx on [0,∞), P(−x) is orthogonal to 1,x,x² and has squared norm 36 by factorial integration. Consequently

    exp(z) E₁(z) = (z²+8z+11)/P(z) + ∫₀^∞ exp(−x) P(−x)²/(z+x) dx / P(z)².

Indeed the first numerator integrates (P(z)−P(−x))/(z+x). The difference between the two remainder forms vanishes by the same quadratic orthogonality. At t=v² the squared modulus of the rational term is (400+60t+t²)/(1156+705t+66t²+t³), decreasing by the decreasing coefficient ratios. At t=102/25 this is below (357/1000)². The denominator exceeds its value 5096 at t=4 and |z+x|>11/5. Thus 2D(1/4)≤|E₁(z)|<(7/19)(357/1000+180/(11·5096))<133/1000. This is a bound on a scalar function, independent of the critical-branch hypothesis in its application.

Artifacts: C/REPORT.md F40a, sharp_bound.py and the five rational comparisons below, all COMPLETED with EXACT_SIGNED_LOG sign 1 and no control_outcome. PHASE, RATIO and DIAG check the phase, rational modulus and final diagonal estimate. FULL and SHORT check the two M4.58 logarithmic margins.
- FOUR_109_SHARP_PHASE — sharp_PHASE.json, sharp_PHASE.submitted.json, sharp_returns/FOUR_109_SHARP_PHASE.json
- FOUR_109_SHARP_RATIO — sharp_RATIO.json, sharp_RATIO.submitted.json, sharp_returns/FOUR_109_SHARP_RATIO.json
- FOUR_109_SHARP_DIAG — sharp_DIAG.json, sharp_DIAG.submitted.json, sharp_returns/FOUR_109_SHARP_DIAG.json
- FOUR_109_SHARP_FULL — sharp_FULL.json, sharp_FULL.submitted.json, sharp_returns/FOUR_109_SHARP_FULL.json
- FOUR_109_SHARP_SHORT — sharp_SHORT.json, sharp_SHORT.submitted.json, sharp_returns/FOUR_109_SHARP_SHORT.json

## M4.60 · Taylor compression and cancellation of the matching contribution
Status: Unconditional  
Priority: highest

SAM arithmetic. Write b=bitlength(m), A=4b, a=A−1/2, h=log m and s(z)=A+2az/(1−z). In the ordinary product ∏(1−mp^−s) the positive or negative coefficient maximum C_± through N=A m² b, clipped at 1, has C_±²<2^(m²) eventually exactly on RH. D F68 constructs the input in polynomial bit work for the unpaired case. D F72 allows arbitrary matching at cutoff m^(m²), N=floor(A m² b/16), using a one-sign square sum.

The F76 weighted version takes N=J A m² b, X=m^(16Jm²), αJ>1/(2α)+1, and radius (ah′−α)/(ah′+α) for rational log approximation h′. Compare Q_± (one plus weighted squared parts) with Q⁺_± from d⁺(n)=Σ_{i₁⋯i_m j=n}d(j). With the same pairing in each, |log(Q_±/Q⁺_±)|=O(m(log h)²) on RH, whereas log(Q_±/Q⁺_±)/(2N/a)→2Θ−1 off RH. At α=1,J=2 this gives a direct comparison Q_±<2^(mb)Q⁺_±. An independent unbounded family of passes remains open.

Artifacts: D/REPORT.md F65–72,F76,F78–79, ../../reading/06_REPORT.md lines 1393–1539 and 1619–1692, C/REPORT.md F40–41, guide108.md.

## M4.61 · Permanent and changing prime pairings have different minima
Status: Unconditional  
Priority: high

SAM arithmetic. For the convolved reading in M4.60, log Q⁺_±=2m² M⁺_P(α)+O(log m) with M⁺ the scaled log disk maximum. Put k_y(v)=−cos(4yv), dμ=exp(−4αv)dv/v on [1,∞). The fresh minimum is B(α)=min_{0≤θ≤1} sup_y ½∫(1+θ)k_y dμ. Its dual maximizes ½∫(k_π+min(k_π,0)) dμ over finite frequency probability mixtures π. The fixed-pairing minimum of the limsup is D(α)=max_y ½∫k_y dμ>B(α)>0. One permanent matching can realize the entire interval from fresh minimum to fresh maximum along subsequences at fixed α. The same laws for the original unconvolved product in F73–77 assume RH. This distinction matters when assigning an optimizer to a physical history.

Artifacts: D/REPORT.md F73–78, ../../reading/06_REPORT.md lines 1540–1681, ../../reading/07_log.jsonl line 318 correcting the dual direction, guide108.md.

## M4.62 · Frequency selection by prime pairs and local derivatives
Status: Unconditional  
Priority: high

SAM arithmetic. For prescribed τ>0, a fixed pairing selects disk maxima at 1/2±iτ+(α+o(1))/log m for α=1/1024. For nonzero U=P₀+P₁(s−1)ζ(s) with real rational polynomials, order k at ρ=1/2+iτ and lead c=U^(k)(ρ)/k!, the sign readings of the compensated product times U^m satisfy (Q[U]/Q[1])^(1/(2m))=|c|(α/log m)^k(1+o(1)). This supplies a local multiplicity readout. F82 uses a weighted coefficient inner product including the constant and both signs to remove the mth power of U. F83–84 replace the selector by two finite batches of n⁶ pairs each, in log-prime windows of radius n^−12 centered on (2n+1)π/τ and (2n+3)π/τ.

Artifacts: D/REPORT.md F80–84, ../../reading/06_REPORT.md lines 1693–1794, guide108.md.

## M4.63 · What removing the final average costs
Status: Unconditional  
Priority: highest

SAM arithmetic. For Y=2^(m² b²), b=bitlength(m), d as in M4.34 and S_m(j)=Σ_{n≤j}d(n), form 1+Σ_{j≤Y}max(0,±S_m(j))²/[j(j+1)2^floor(A floor(log₂ j)/b)]. A bound 2^(Cm²) for some positive integers A,C at every sufficiently large m, even choosing the sign and pairing anew, is equivalent to RH together with log⁺|1/ζ(σ+it)|=O(√log|t|) for σ≥1/2+c/log log|t| at large heights for some c>0. The joint condition yields the bound for all pairings and signs.

For continuous strictly increasing U with U(1)=1, U(x)/x nondecreasing and U(x)/x² nonincreasing, the Riesz order ceil(m²/U(m)) and final average over fraction 2^−floor(U(m)) with m stages each replace the reciprocal scale by U⁻¹(log|t|). In this weighted test U=m log m (adjusted initially) needs only RH; order one has the raw requirement. The implied square-root estimate from RH alone remains open.

Artifacts: D/REPORT.md F90–99, ../../reading/06_REPORT.md lines 1901–2088, guide108.md. M4.58 concerns the separate unweighted square grid.

## M4.64 · High-frequency differences isolate reciprocal growth
Status: Unconditional  
Priority: high

Analytic number theory outside SAM. With ordinary μ colors and h=log m, F100 takes weighted one-sign energy E(V)=1+Σ_{j≤Y}max(0,±V(j))²j^(−2−2α/h). A is the average of S_m(x(1−U)) for U the sum of m independent uniforms of width 1/(m ceil(exp(λmh))). B applies an mth alternating binomial difference with successive independent uniform shifts of width 1/ceil(exp(m√h)). On RH, limsup log E(A)/(2m²)=max(D(α),λΛ(α)) and the corresponding B value is λΛ(α), where Λ is the limsup of log⁺|1/ζ| times log log t/log t at σ=1/2+α/log log t. Off RH both log energies divided by log Y tend to 2Θ−1.

On RH, order ceil(κm/h) gives normalized limit D(α) for κ>Λ(α) and infinite limsup for κ<Λ(α). Equality is left unspecified. F111 equates vanishing of Λ at one positive α with log E(B)=o(m²) for one sign and fixed positive α,λ, with the corresponding local zero counts of density 1/(2π) and with S(t)=o(log t/log log t). These are equivalences within the critical branch.

Artifacts: D/REPORT.md F100–112, ../../reading/06_REPORT.md lines 2089–2321, guide108.md.

## M4.65 · The raw sign row has a rotation law
Status: Unconditional  
Priority: highest

SAM arithmetic and symbolic dynamics. In D F132 take X=2^N, B=bitlength(N), J=floor(N/B), σ=1/2+1/floor√B, s_j=σ+3ij/N. Read the sign bit of Re Σ_{n≤X} μ(n)∏_{r≤n}(1−s_j/r), with one for strictly positive. Liouville works too. On RH all bits are eventually zero. Off RH every fixed word has limiting frequency equal to its circular phase measure under coding cos(φ−3j log 2)>0 with uniform φ. This holds also for word starts restricted to any fixed residue class. In particular one density tends to 1/2 even on each fixed arithmetic progression. For the D F135 grid σ_v=1/2+v/(2B), 1≤v<B, total ones divided by J B tend to Θ−1/2. Indeed rows below Θ−δ have uniform half density, rows above Θ+δ and below 1−δ have zero density, and discarding δ-neighborhoods of endpoints and the frontier costs O(δ). This alternative to triple classification tolerates o(JB) arbitrary edits.

For the proof use D F134 with any fixed small η. Outside o(J) exceptional sites the sign is that of the rotating phase with an o(1) perturbation and an additional phase of total variation O(ηJ)+O(1), including root crossings. Break into blocks of fixed length H. Discard blocks meeting exceptional sites or phase variation exceeding τ. The lost fraction is o(1)+O(Hη/τ). In the others freeze the additional phase at the first point. Word decisions can differ only in τ+o(1) neighborhoods of the finitely many endpoints. Irrationality of 3 log 2/π follows by the [Gelfond–Schneider theorem](https://mathworld.wolfram.com/GelfondsTheorem.html), since a rational ratio would make −i log 2/π algebraic irrational with a value of (−1)^(−i log 2/π) equal to 2. Uniform circle averaging on any fixed progression follows by summing geometric series for nonconstant Fourier modes and continuous approximation of interval indicators. Send N to infinity, η to zero, H to infinity and τ to zero. Boundary words cost O(word length/H). For F132 the fixed gap below Θ exists eventually off RH. F135 supplies the Liouville variation estimate.

Artifacts: D/REPORT.md F126–136, ../../reading/06_REPORT.md lines 2534–2745, guide108.md, outbox.jsonl. Historical numerical evidence in M4.68.

## M4.66 · Exact distance between rotation signs and compatible lowbit words
Status: Unconditional  
Priority: highest

SAM arithmetic. Let the comparison alphabet consist of all T86 compatible length-J words of nonnegative integer walks starting at zero with increments of magnitude at most one, threshold lowbit(i)=2^v₂(i). The distance from M4.65’s row to this language, divided by J, tends to zero on RH and **1/4 off RH**. Erasing all even-index ones always suffices since the remaining odd choices are realized by heights zero or one. Their erased count is J/4+o(J) off RH. In particular a threshold J/8 separates the branches after any fixed fraction strictly below 1/8 of adversarial edits, by the distance triangle inequality. For direct comparison to the all-zero word, the one count alone tolerates any fixed fraction below 1/4 with threshold J/4.

For the reverse inequality partition at multiples of a fixed K=2^r, discarding separators and the last incomplete block. Inside each full block the center either forces all ones by the unit-step bound or is zero, allowing recursive subdivision. M4.65 gives o(J) occurrences of 111 at strides one and two: in either case the three circle directions have all gaps less than π. Discard full blocks touching those violations. In a remaining dyadic subblock of length m=2^s−1≥3, let E=(m−1)/2 and let e,o count the original even and odd ones. Filling costs m−e−o, versus e for erasing even ones. To improve requires 2e+o≥2E+2. Summing the E−1 triples starting at an even site and ending two places later gives 2e+o≤2(E−1)+4, equality requiring every such triple tight with two ones, and the first and last two sites all one. Length three is impossible. Every intervening triple centered at an interior even site must also be tight: a zero center forces both neighbors one, and a one center with both neighbors zero would force 10101, violating stride two. The end triples are tight by the endpoint condition. Thus the whole block repeats 110 and ends in 11, impossible because 2^s−1 is never 2 modulo 3. Induction gives the baseline cost on every good block. The lost fraction is at most 1/K+o(1); let K grow. This sharpens the earlier lower bound 1/8 obtained by charging each even-centered violation to at most two edits per changed site.

Artifacts: M4.65, E/REPORT.md T83,T86, ../THREE/MANUSCRIPT_INDEX.md compatible-word section, ../THREE/outbox.jsonl, outbox.jsonl, rotation_distance.py, rotation_distance.log.

## M4.67 · Finite edit recursion and a cost-accounting counterexample
Status: Unconditional  
Priority: high

Symbolic dynamics outside SAM. For the ideal uniform rotation, integrate the exact block recursion min(number of zeros, center bit + left cost + right cost) between successive circular bit changes. The independent script uses rotation floor(10^30·3 log 2/(2π))/10^30, with Machin and atanh series, charging K/10^30 per site for phase rounding by the union of shifted semicircle differences averaged over sites. The native menu lacks this circle partition and edit recursion. At K=65536 the bounds including a possible separator edit are 0.249992370605 to 0.250007629395. Every dyadic K from 4 to 65536 is retained.

The preliminary peer alternative near 0.18370029 used a gain omitting originally zero even sites filled with ones. On 1101101 both the all-ones replacement and even erasure cost two, while the proposed count of ones minus four gives a gain of one. The corrected gain is 2e+o−m. M4.66 supplies the independent all-length argument.

Artifacts: rotation_distance.py, rotation_distance.log, ../THREE/outbox.jsonl, ../THREE/rotation.py, ../THREE/rotation.log, ../THREE/rotation_initial.py, ../THREE/rotation_initial.log, ../THREE/rotation_relaxed.py, ../THREE/rotation_relaxed.log, ../THREE/rotation_floor.py, ../THREE/rotation_floor.log, outbox.jsonl. THREE withdrew the preliminary value for Hamming distance.

## M4.68 · The finite rotation onset
Status: Unconditional  
Priority: medium

SAM arithmetic. At scale 2^80 the retained experiment covered 66 sites and 264 real signs across Möbius, Liouville, all ones and μ². The minimum cleared margin was 4593673323459147857679/2^80 at (N,a,j)=(20,6,2) for μ. FOUR_ROTATION returned COMPLETED, EXACT_SIGNED_LOG sign 1, no control_outcome. At N=25 the literal a=2 gives 11111 for both arithmetic inputs and 00100 for both comparisons. At a=6 the arithmetic rows become 00111 and 01111. These early rows illustrate why the eventual criterion is distinct from an all-index claim.

Artifacts: D/REPORT.md F136, D/rotation.cc, D/rotation, D/rotation.log, D/rotation_check.py, D/rotation_check.log, D/FOUR_ROTATION.json, D/FOUR_ROTATION.submitted.json, D/evidence/FOUR_ROTATION.json.

## M4.69 · Complex colors and concentrations of ordinates
Status: Unconditional  
Priority: high

Analytic number theory outside SAM. Use D F113’s corrected prefix with z=mc for fixed nonreal c and R_z(u)=Σ(z)_l u^l/(l!)². For its F100 differences the complex squared energy has log E/log Y→2Θ−1 off RH. On RH the limsup of log E/(2λm²) is max_L Re(cL(α)) over the reflected limit family of D F106. The quarter-turn c=i followed by α↓0 reads πS_* for S_*=limsup |S(t)| log log t/log t. On this branch the maximum normalized atom is lim_{α↓0}Λ(α)/log(1/α)≤2S_*≤1/2. Thus two directions of a common arithmetic stencil give magnitude and argument data.

Artifacts: D/REPORT.md F106,F113–119, ../../reading/06_REPORT.md lines 2322–2451, M4.64, guide108.md.

## M4.70 · Prime grids at large and vanishing heights
Status: Unconditional  
Priority: high

Analytic number theory outside SAM. For b=bitlength(n), X=2^(b²), σ=1/2+1/b, sample Σ_{p≤X}(log p)p^−s−∫₁^X u^−s du at heights j/b³ through 2^n. The maximum C of either signed real part clipped below by one satisfies log C/log X→Θ−1/2. The comparison 4C<n eventually holds on RH and eventually fails otherwise. In contrast D F125 uses t_j=πj/log X for j≤16ceil(4 log X/log log X). Both Σμ(n)cos(t_j log n) over n≤X and Σ(log p)[sin(t_j log p)+t_j cos(t_j log p)] over primes through X yield exponent Θ for either sign. F131 gives almost-everywhere alternation on consecutive blocks of length comparable to log X/log log X. This provides the interpolation machinery for M4.65.

Artifacts: D/REPORT.md F120–131, ../../reading/06_REPORT.md lines 2452–2637, guide108.md.

## M4.71 · Growth beyond the leading power and survival at the edge
Status: Unconditional  
Priority: highest

SAM arithmetic. With L=log X the paired log energy differs from ordinary log energy by O(log(2+L)) uniformly. On RH the upper bound is O(L^(2/5)/log L); for 1/2<Θ<1 the upper excess above (2Θ−1)L improves from exponent 2(1−Θ)/(3−Θ) to (1−Θ)/2 divided by log L. At Θ=1 use the trivial linear upper bound. D F143 relates the critical limsup A of (log L)L^(−2/5)log P_X(1) to the local exponential integrals G_l by (9/25)A(3A/25)^(2/3)=(3/2)^(5/3)sup_l l^(2/3)G_l. F147 gives the cluster frequency condition for A>0.

On a strict attained edge of bounded maximal multiplicity k, only zeros of order k remain in the weak limit space, each used once. With u=log X the normalized survival amplitude exp((Θ−1/2)u)u^(k−1)/√P_X(1) tends to zero along a sequence exactly when the energy-weighted angle maximum over any fixed positive log window tends to zero. Empty survivor sets, including unattained or unbounded-order edges, give vanishing angles. M4.53 provides an interior measurement route.

Artifacts: D/REPORT.md F137–155, ../../reading/06_REPORT.md lines 2746–3119, M4.35,M4.52–56, guide108.md.

## M4.72 · A deterministic real parameter and a raw color frontier
Status: Unconditional  
Priority: high

SAM arithmetic. At dyadic X the exponent of 1+|Σμ(n)(n/X)^u| is Θ outside a parameter set of Hausdorff dimension zero. For the separate product weight ∏_{r=n}^X(1−u/r), D F164 constructs a single computable u in [1/4,1/2] with that exponent. Adding 1−n/X permits log error O(L^p/log L) at attained Θ with p=2/5 on RH and (1−Θ)/2 otherwise.

For 0<a<1/2 and n=ceil(m^(1/a)), the weighted raw test D (166.1) at X=2^n has frontier σ_a=sup({Θ}∪{σ>Θ:τ(σ)>1−a}), where τ is the upper log-log growth order of the reciprocal as defined in F166. It satisfies Θ≤σ_a≤Θ+(1−Θ)a. Above it every sufficiently late test passes; below it simultaneous failures occur arbitrarily late, eventually always below Θ. Equality is unspecified. This supplies a second limiting route as a decreases to zero.

Artifacts: D/REPORT.md F161,F164–168, ../../reading/06_REPORT.md lines 3203–3224 and 3274–3402, M4.63, guide108.md.

## M4.73 · From tapered signs to derivative-free neighbors
Status: Unconditional  
Priority: highest

SAM arithmetic. For X=2^N the taper 1−n/X and real part 1/2+1/ceil(N^(3/5)) allow the F132 triple rule with ceil(N^(1/4)) heights when Θ is attained. The two-bit F170 common-parameter version holds for almost every fixed u∈[1,2] on N=2^(k³). F171 uses only real sites x_j=1/2+(1+j/J)/ceil√B, B=bitlength(N), J=floor(N/B). The raw product Z_X and NZ_X+2Z′_X are eventually both negative everywhere on RH and opposite almost everywhere off RH. The neighboring integers of M4.1 remove the derivative. F174’s double zero and F175’s terminal correction explain the fixed endpoint count.

Artifacts: D/REPORT.md F169–176, ../../reading/06_REPORT.md lines 3403 onward, M4.1–3,M4.65–68, guide108.md.

## M4.74 · The full prefix-credit distance curve
Status: Unconditional  
Priority: high

SAM arithmetic. In M4.66 charge one per erased one and a fixed cost at least one per inserted one. Restrict compatible outputs by W_j≤dj for every prefix, or just at j=J, where W counts all-one substrings and d≥0 is fixed. Off RH the minimum cost divided by J tends to max(1/4,1/2−d). On RH it is eventually zero. The d≤1/4 construction comes from THREE’s prefix-credit note. M4.66 supplies the lower bound for the unrestricted part of the curve. Indeed at most dJ ones can remain because every one contributes a substring, so at least (1/2−d)J+o(J) original ones must be erased.

Keep only odd-index ones and accept them greedily when the prefix budget permits. Such a subsequence costs no insertions and W equals the count kept. If A_j counts available odd hits then A_j=j/4+o(J) uniformly through J by the block phase proof in M4.65 applied to fixed positive prefix fractions and monotone interpolation. The total lost due to credit, beyond even erasure, equals max_{0≤j≤J}(A_j−floor(dj)), by the running maximum recursion. This is (1/4−d)₊J+o(J), including d=1/4. Thus at d=1/128 the limiting cost is 63/128. This statement concerns distance to admissible words, independently of how often any such word occurs in the arithmetic source.

Artifacts: M4.65–67, ../THREE/outbox.jsonl (prefix-credit note), outbox.jsonl, E/REPORT.md T86–87.

## M4.75 · Manuscript and evidence navigation
Status: Unconditional  
Priority: medium

Editorial finding outside SAM. The primary source map covers all 72 Run 104 FOUR entries, 85 Run 105 FOUR entries, 92 Run 107 FOUR entries and 176 Run 108 FOUR numbered sections. These 425 references include subentries and diagnostics. They count source identifiers, not independent theorems. The original 15 proposals in routes.md have 77 result links. Eleven links serve as cross-references because the finding has its primary treatment elsewhere. The first 89 entries each have one primary destination in proposal_homes.tsv. The earlier title, result ID, finding, destination and use are retained in old_routes.tsv. The native table links 15 Run 109 submissions to full receipts by key. All returned COMPLETED without control_outcome. The initial path scan interpreted three abbreviated file mentions in M4.42 as local paths. Replacing the mentions with their source locations resolved the ambiguity.

Artifacts: routes.md, proposal_homes.tsv, check_homes.py, old_routes.tsv, appendix.md, audit109.py, source_map.tsv, artifact_map.tsv, native_map.tsv, source_register.md, guide108.md, evidence108.py, coverage_map.py, build_register.py, A/RESULTS_INDEX.md, B/RESULTS_INDEX.md, C/RESULTS_INDEX.md, D/REPORT.md.

## M4.76 · Two rational reference settings survive invisible modes
Status: Unconditional  
Priority: highest

Outside SAM, inverse problems. In ONE M49–51’s positive symmetric tree model hold the reference r fixed and vary all other path loads on each of the 2(L+1) rays with positive slopes. With J junctions as an upper bound, **4(L+1)(2J−1)+1** exact scalar observations suffice. Use rational extras 0 and 1 at r at every one of the 2J−1 safe points per ray and extra 2 at just one of those settings. Write G for the untagged inverse, v for the unknown sensor and R_u for its diagonal after tag u. Recover R₀ and R₁ on each ray by degree ≤J−1 rational interpolation. Then R₀−R₁=G_vr²/(1+G_rr) is nonzero by positivity. The odd-order zeros and poles of this measured difference together give precisely the zeros and poles of 1+G_rr, including a pole turned into a zero by sensor cancellation.

To verify the parity step, eliminate all constant-load vertices including r by a Schur complement. After positive diagonal scaling the remaining inverse is (sI+H)⁻¹ for real symmetric H. Thus 1+G_rr=c+Σ w_j/(s+λ_j) with c>0, combining equal eigenvalues and retaining only w_j>0. The constant c is the same on all rays because the eliminated block is fixed. The poles and zeros are simple and strictly alternate, ending at a pole on the right, by strict decrease between poles and the positive limit at infinity. The empty list gives the constant case. Therefore assign odd-order sites in descending order alternately as poles and zeros. Form the monic quotient Q of zero factors by pole factors. One triple supplies g=G_rr=[2(R₀−R₁)−(R₀−R₂)]/[2((R₀−R₂)−(R₀−R₁))], hence c=(1+g)/Q(s) on that ray. On every ray recover G_rr=cQ−1 and G_vr by the positive square root. ONE M51 now applies unchanged. This argument supersedes the preliminary generic algebraic-tag suggestion and requires exact rational-function arithmetic and ordered real roots. It places no restriction on invisible sensor modes.

Artifacts: ../ONE/MANUSCRIPT_INDEX.md M49–52, ../ONE/core.md, ../ONE/outbox.jsonl, outbox.jsonl, B/../ONE/RESULTS_INDEX.md ONE-31, B/../ONE/REPORT.md, B/../ONE/repair.md, B/../ONE/tag.py, B/../ONE/tag.log, B/../ONE/double.py, B/../ONE/loss.py, B/../ONE/echoes.py, B/../ONE/samcalc_v3_0.py, B/../ONE/outbox.jsonl. Worked examples M4.77–78. Primary home is ONE’s branching reconstruction paper.

## M4.77 · A 457-reading replay on the 36-site tree
Status: Unconditional  
Priority: high

Outside SAM. The retained 36-site replay uses ten junctions, five path labels, drive 17/4, two backgrounds, six choices per background and 19 points per ray. All 24 sensor rational functions at tags 0 and 1 have reduced denominator degree nine, the full determinant degree. In this case Q is simply the ratio of their monic denominators, tag 1 over tag 0. The first triple gave c=309/241. Using 456 readings plus that one calibration, predicted R₂=R₀−2G_vr²/(1+2G_rr) agreed exactly at all 228 rows including the 227 held out. This recovers the original 684-reading dataset needed for the retained reconstruction. The replay uses the full-degree shortcut, while M4.78 tests the cancellation mechanism separately.

Artifacts: two_tag.py, two_tag.csv, two_tag.log, ../ONE/branch.py, ../ONE/branch.csv, ../ONE/branch.log, ../ONE/branch_tree.json, ../ONE/core.md, outbox.jsonl. Independent exact rational replay because the native menu has no path-labelled denominator interpolation operation.

## M4.78 · When the sensor loses a pole
Status: Unconditional  
Priority: high

Outside SAM, auxiliary positive symmetric pencil. In order r,a,b,c use diagonal (2+u,s+2,s+3,s+7/2), edges ra,ab,rc with entries −1, sensor a and u=0,1. The matrix is positive definite for s≥0 by diagonal dominance with strict rows and connectivity. This is an algebraic illustration with variable diagonal offsets. For y=s+3 the twice determinants are D₀=y(4y²−6y−5), D₁=6y³−7y²−8y−1 and twice sensor cofactors are 4y² and y+6y². At y=0 the untagged sensor loses a determinant pole, so the naive reduced-denominator ratio omits it. Yet R₀−R₁=y²(1+2y)²/(D₀D₁) has a simple zero there. Its odd order restores the missing location for M4.76. Independent coefficient multiplication and checks at s=0,…,7 retained.

Artifacts: tag_cancellation.py, tag_cancellation.log, outbox.jsonl and M4.76. No native control declared.

## M4.79 · Self-calibration from two or more child paths
Status: Unconditional  
Priority: highest

Outside SAM. Improve M4.76 to two rational tags throughout when at least two paths start at the reference. This uses no knowledge of the positive coupling sizes. Write λ>0 for the limiting reference pivot and Q=(1+G_rr)/(1+1/λ)=1+A/s+B/s²+O(s^−3) for the normalized monic quotient already recovered by parity. At each of L nonreference path labels double only its slope, calling the corresponding coefficients A_i,B_i. Then

    a_i=2(A−A_i),   C=A²−Σa_i²,   λ+1=−[4Σ(B_i−B)+3B]/C.

To see this, write the Schur pivot as λ−Σu_i/s+Σv_i/s²+O(s^−3). Only immediate child labels contribute, with u_i equal to squared edge coupling divided by slope, v_i equal to squared edge coupling times the child diagonal constant divided by squared slope. No edge joins two immediate children in a tree. Thus doubling scales u_i by 1/2 and v_i by 1/4. Expanding gives A=Σu_i/[λ(λ+1)], B=(λ+1)A²−Σv_i/[λ(λ+1)]. Substitution gives the identity and C=2Σ_{i<j}a_i a_j>0. Use the same λ on every ray. This saves the extra calibration measurement in M4.76. The general one-child obstruction in M4.81 concerns freely varying positive pencils. ONE’s prescribed connector family has additional structure.

Artifacts: tags.md, M4.76, ../ONE/core.md, ../ONE/MANUSCRIPT_INDEX.md M49–52, ../ONE/outbox.jsonl, outbox.jsonl. Primary home is ONE’s tree reconstruction paper.

## M4.80 · Two independent ways to recover the 36-site calibration
Status: Unconditional  
Priority: high

Outside SAM. On the M4.77 data the unit background gives A=512/74469 and B=−139648/5982343. The only nonzero a_i belong to labels A and E, each 256/74469. The second-coefficient method yields λ=241/68, hence c=309/241. All 228 values at tag 2 were predicted exactly from the 456 observations at tags 0 and 1. The script uses no third-tag datum in fitting or choosing λ. This matches ONE’s first-coefficient result based on allowed connector weights, here obtained without the connector lookup.

Artifacts: self_tag.py, self_tag.csv, self_tag.log, two_tag.py, ../ONE/branch.csv, ../ONE/branch_tree.json, ../ONE/branch.py, ../ONE/branch.log, ../ONE/outbox.jsonl, outbox.jsonl. Independent exact rational reconstruction, no native operation for the path-labelled interpolation.

## M4.81 · A one-child ambiguity for unrestricted positive pencils
Status: Unconditional  
Priority: high

Outside SAM. With sensor at the child consider the two-by-two matrix with diagonal λ+u,s+λ+3 and symmetric off-diagonal −√(λ(λ+1)), λ>0, s,u≥0. It is positive definite since the child Schur pivot is at least s+2. The scalar responses are R₀=1/(s+2) and R₁=1/(s+3) for all λ, while R₂=1/(s+4−2/(λ+2)) distinguishes every λ. Hence the extra calibration is necessary in this family for the specified tags. Free coupling and diagonal variation are essential to this example.

Artifacts: tags.md, M4.76, M4.79, outbox.jsonl. Algebraic counterexample.

## M4.82 · Sensitivity of the two-child formula
Status: Unconditional  
Priority: medium

Outside SAM. Suppose the fitted coefficients A,B and each doubled-ray A_i,B_i in M4.79 have absolute errors ≤ε. Let η=10Aε+(1+16L)ε². If η<C, the computed pivot obeys

    |λ_est−λ| ≤ [(8L+3)ε+(λ+1)η]/(C−η).

Each a_i changes by at most 4ε. Since these true quantities are nonnegative and sum to A, the change in Σa_i² is bounded by 8Aε+16Lε². The change in A² contributes the remaining terms of η. The numerator changes by at most (8L+3)ε, and subtracting the two fractions gives the result. The denominator records loss of sensitivity as all but one child coupling vanish. This bound starts from coefficient errors. Transferring measurement noise through rational interpolation and parity extraction remains open.

Artifacts: tags.md, M4.79–81, self_tag.log.

## M4.83 · One rational background at any fixed safe rational drive parameter
Status: Unconditional  
Priority: highest

Outside SAM. In ONE M49–51 let x=t+1/t with fixed rational 0<t<1 satisfying the original safety conditions and at most J junctions. The two slope backgrounds can be replaced by one rational vector b∈(1,2)^L and the L single-coordinate doublings, without an arm or connector length bound. This extends the M65 single-background idea. Use either the triple reference procedure or M4.76. The leading term for each path start in ONE M51 is a product of squared couplings times a known factor 1/2 times a slope monomial. The projected sensor leading term, after dividing out the reference response, uses unsquared couplings and at most one extra path ratio. A coupling across d edges equals t^(d−1)(1−t²)/(1−t^(2d)). For l eliminated sites a port offset j contributes t^j(1−t^(2(l−j+1)))/(1−t^(2(l+1))). Thus ratios between any two candidate amplitudes have form t^k times a product of at most H=8J+8 factors (1−t^(2d)) or their reciprocals. For competing exponent vectors the difference e is nonzero with ℓ¹ norm ≤4J. Avoid b^e equal to any such ratio. This identifies each label vector from a single coefficient. The remaining triangular equations in M51 keep the known positive column scalings from b. Sensor localization uses the same separation after subtracting the nearer-junction term. This yields at most 3(L+1)(2J−1) rational scalar observations with triples or 2(L+1)(2J−1)+1 with the parity method.

Here is a finite slope construction. Since b^e lies between 2^−4J and 2^4J and every residual product lies between (1−t²)^H and its reciprocal, only finitely many integer k can occur. Enumerate all nonzero e in the indicated ball. At truncation n allow each d≤n individually or replace a longer factor by the interval [1−t^(2n+2),1], with the reciprocal interval where appropriate. These rational intervals cover all forbidden ratios, number O_{J,t,L}((n+1)^H) including e and k, with widths O_{J,t,L}(t^(2n)). Choose Q=ceil(t^−n) and grid b_i=1+j_i/Q for 1≤j_i<Q. On a coordinate with e_i≠0 the absolute derivative of b^e is at least 2^(−4J−1). Once every width is below 2^(−4J−1)/Q each interval excludes at most (Q−1)^(L−1) grid vectors for its associated e. Eventually fewer than Q−1 intervals occur, so exhaustive rational avoidance terminates. To decode a measured coefficient, refine the same interval covers for the candidate amplitudes; the compact sets including infinite-length limits of the factors are separated by construction. Only one exponent vector survives. This is a finite existence algorithm with potentially large denominators and preprocessing cost.

Artifacts: tags.md, ../ONE/core.md M49–51, ../ONE/outbox.jsonl M65 proposal, outbox.jsonl, B/../ONE/REPORT.md ONE-31 and M4.76. Joint home with ONE’s tree paper. The M4.80 replay uses two backgrounds and is separate from this derivation.

## M4.84 · How often does a rational load preserve all tree distinctions?
Status: Unconditional  
Priority: high

Outside SAM. Under ONE M67 fix a safe rational box of l independent load coordinates, rational drive parameter t, tree degree and junction bounds, with d=2J the total cross-difference degree bound and H the term count there. Choose a uniform point from Q equally spaced nodes per coordinate including endpoints. For 0<ε<1/2 the probability that some pair with distinct response functions has pointwise gap smaller than ε times its maximum box gap is

    O((1+log(1/ε))^(H−1) [Q^−1 + ε^(1/d)]).

The constant may depend on the fixed family and box. At ε=Q^−d the exceptional fraction is O((1+log Q)^(H−1)/Q). This is a total-degree companion to ONE M69. The coordinate-degree version can give a better power for sparsely repeated labels. Here no dimension-dependent logarithm enters the sublevel estimate. The guarantee is simultaneous over unbounded arm lengths; it scales relative to each pair's own best separation.

Reduce to the cross-difference polynomial using the uniformly bounded determinant ratios of M67. After removing zero polynomial subsums and factoring the smallest power, normalized differences have the form Σ t^e V_e with leading exponent zero and ≤H terms from a fixed finite alphabet. Their supremum norms have a positive uniform floor: any sequence has a subsequence with fixed term list and each exponent constant or tending to infinity. The terms remaining in the limit form a nonempty fixed subsum, nonzero by construction. Hence truncating above O(1+log(1/ε)) gives relative sup error ≤ε and leaves only O((1+log(1/ε))^(H−1)) possibilities since one exponent is zero. Apply M4.85 to each truncation with a constant multiple of ε and take a union bound. The same compactness argument identifies points lacking any uniform positive relative factor as lying in the union of countably many zero sets of nonzero limit polynomials, of Hausdorff dimension at most l−1. ONE M68 gives a diagonal of failures in the two-label example.

Artifacts: tags.md, ../ONE/core.md M67–69, ../ONE/outbox.jsonl, outbox.jsonl, B/../ONE/REPORT.md ONE-29,46. Primary home is the rational-load section of ONE’s tree paper.

## M4.85 · A discrete total-degree sublevel estimate
Status: Unconditional  
Priority: high

Polynomial analysis outside SAM. For a real polynomial P of total degree ≤d, d≥1, with sup norm one on the l-dimensional unit cube, the fraction of a Q-point-per-axis uniform grid satisfying |P|≤ε is O_{d,l}(Q^−1+ε^(1/d)). At each point some directional derivative of order 0≤k≤d along a vector in {0,…,d}^l is bounded below in modulus by a positive uniform constant. Otherwise compactness of the finite-dimensional unit sphere and cube would give a limiting polynomial with all these derivatives zero there. Interpolation in the direction coordinates would annihilate each homogeneous Taylor term. Equicontinuity of the finitely many derivative families therefore allows a partition into a bounded number of small boxes, each with one such derivative bounded away from zero throughout. Order zero gives an empty sublevel for sufficiently small ε.

For k≥1 use the primitive integer direction on the same line, reducing the bound by at most d^k. There are O_{d,l}(Q^(l−1)) grid lines in this direction, by counting starting nodes within a bounded number of layers of the boundary. On one line parametrized by that vector, if m≥k+1 grid points are small, choose k+1 of them at equal rank steps floor((m−1)/k). Their minimum spacing is at least floor((m−1)/k)/(Q−1). The kth divided difference is bounded above by (k+1)ε times inverse spacing to power k and below by the derivative floor divided by k!. Thus m=O_{d,l}(1+Q ε^(1/k)). Sum over lines and boxes. Rescaling an arbitrary rectangular box preserves the degree.

Artifacts: tags.md, outbox.jsonl and M4.84. Direct argument without a numerical solver.

## M4.86 · Why the sparse family can require logarithmic loss
Status: Unconditional  
Priority: medium

Polynomial example outside SAM. For t=1/2 and fixed H≥2 take all polynomials P(x)=x−Σ_{e∈S}2^−e, where S has H−1 distinct positive integers. These have H terms including the exponent-zero term, no vanishing nonempty polynomial subsum and degree one. On the grid j/2^m for 0≤j≤2^m the union of zero sites has exactly binom(m,H−1) points. Indeed the least significant occupied binary position is the largest e and gives the reduced denominator 2^max(S), and finite expansions are unique. Taking Q=2^m+1 and ε=1/Q shows that the logarithmic exponent H−1 in M4.84 cannot be decreased for this general sparse family. Whether the tree subfamily needs the same factor is open.

Artifacts: tags.md, M4.84–85, outbox.jsonl. This is a polynomial control for the counting argument.

## M4.87 · Exact signed quadrature inverse on a wider grid range
Status: Unconditional  
Priority: highest

Outside SAM. In B F105-45,49 let d=2k≥2, N≥d+2, θ=π/N, α_i=(2i−d−1)θ. The maximum complex ℓ∞ to real ℓ¹ norm for the inverse linearized quadrature data on differences of k-sparse signals is

    L=Σ_i ∏_{j≠i} cos(α_j/2) / ∏_{j≠i}|sin((i−j)θ)|

whenever N≥2d^(3/2), improving the prior sufficient range N≥4d². Every cyclic interval of d sites attains L on the enlarged cyclic grid. The actual internal sites admit such an interval. For the interval alone the formula holds for N≥2d. The individual signed inverse column maxima are simultaneously attained by alternating row signs on this interval. The global column comparison holds for N≥3d^(3/2) by M4.88.

Here are the details for the interval. As in B F105-49 pad the support to d, augment by conjugate data and center the support at 1. The inverse rows are coefficients of z_i^((d−1)/2) ∏_{j≠i}(z−z_j)/(z_i−z_j) with z_i=exp(iα_i). Factoring chord phases, after alternating row signs and removing a common column phase the coefficient of elementary degree m is a positive scalar times exp(iα_i/2) e_m(z_{j≠i}). In ∏_{j≠i}(1+z_j u), pair all conjugates except the remaining mate of i. Each complete pair contributes 1+2cos(α_j)u+u² with positive coefficients when N≥2d. Thus the phased coefficient lies between arguments −|α_i|/2 and |α_i|/2. These sectors fit strictly inside (−π/4,π/4), so every pairwise real inner product is positive. Alternating signs maximize each column modulus simultaneously. Reflection makes the aligned sum real positive. Evaluating at z=−1 with conjugate data exp(i(m−(d−1)/2)π) therefore attains the sum of column moduli, giving L by the chord formula. For d=2 the same reasoning for any pair at shortest grid separation l gives csc(lπ/(2N)), so the global maximum is at l=1 for all N≥4.

Artifacts: B/RESULTS_INDEX.md F105-45,49,55,59, B/REPORT.md lines 379–394 and 409–410, A/REPORT.md lines 419–438, M4.31–32, fourier_extension.md, outbox.jsonl. The off-interval comparison follows in M4.88.

## M4.88 · Schur bounds for every omitted node
Status: Unconditional  
Priority: highest

Outside SAM. On any support define U as the sum of reciprocal products of the d−1 absolute half-chord sines at each node, U₀ its consecutive value. B F105-49 gives U≤qU₀ for noninterval supports, q=sin((d−1)θ)/sin(dθ), when N≥2d. Indeed U is convex in the positive cyclic gaps by log convexity of reciprocal sine. Capping the gaps at N−d leaves vertices with a single internal hole in a block of span d. For each site at least one distance l≤d−1 grows to l+1 with old-to-new sine ratio ≤q; all other sine factors do not decrease. For each omitted node apply [Rietsch, Proposition 11.1 and Remark 11.2](https://arxiv.org/pdf/math/0112022#page=22) to the elementary symmetric polynomial e_m (partition a column of height m) on the other d−1 distinct roots. Its modulus is bounded by the coefficient of u^m in

    T(u)=(1+u) ∏_{j=1}^{k−1}(1+2cos(2jθ)u+u²).

Hence every signed column is bounded by qU₀ [u^m]T/2^(d−1). Summing gives qU₀ C_(d−1) where C_b=∏_{j=1}^b cos((2j−b−1)θ/2). The interval attains L≥U₀ C_d, with C_d/C_(d−1)≥cos²((d−1)θ/2) by comparing the positive half angles in increasing order and reserving the last pair. Since 1−q≥cos(dθ)/d, N≥2d^(3/2) and d≥4 give 1−q≥1/(√2 d)>π²/(16d)≥sin²((d−1)θ/2). This finishes M4.87.

For individual columns, the real part of the aligned numerator from M4.87 is coefficientwise bounded below by cos((d−1)θ/2)(1+u) times the product of the k−1 complete pair factors with angles 3θ,5θ,…,(d−1)θ. These minimize the product by omitting the pair of smallest angle. Relative to T the coefficientwise factor is therefore at least cos((d−1)θ/2)∏_{j=1}^{k−1}cos((2j+1)θ)/cos(2jθ) ≥ cos((d−1)θ/2)cos((d−1)θ). Its shortfall from one is at most 5d²θ²/8. For N≥3d^(3/2), d≥4 this is ≤5π²/(72d)<cos(dθ)/d. This gives strict off-interval dominance in each column there. Smaller grids outside these ranges remain in M4.32. These are sufficient cutoffs, with no assertion of necessity.

Artifacts: M4.87, A/RESULTS_INDEX.md F34, A/REPORT.md section “Minor dominance including its signs”, B/REPORT.md F105-49 and F105-55, B/column.py, B/column.log, B/columnB.log, B/columnB.err, fourier_extension.md, outbox.jsonl.
 
## M4.89 · A common grid cutoff for the norm and every column
Status: Unconditional  
Priority: highest

Outside SAM. The individual column conclusion of M4.88 already holds at N≥2d^(3/2) for even d≥4. Keep the unpaired factor 1+u when comparing the pair angles. For a=2jθ and b=(2j+1)θ the middle coefficients of (1+u)(1+2cos(a)u+u²) are both 1+2cos(a) and its extreme coefficients are 1. Changing a to b loses at most (b²−a²)/(1+2cos(dθ)) in relative terms coefficientwise. Multiplying by all other positive factors preserves the inequality. Reuse the same unpaired factor at every step. Adding the losses and the outer phase loss gives a total relative deficit bounded by

    (d−1)²θ²/8 + θ² Σ_{j=1}^{k−1}(4j+1)/(1+2cos(dθ))
    ≤ d(d−1)θ² (1/8 + 1/(2+4cos(dθ))).

Here Σ(4j+1)=(d²−d−2)/2. Writing x=1/d≤1/4 gives cos(dθ)≥1−5x/4. Multiplying the deficit by d bounds it above by (5/2)(1−x)(1/8+4/19), strictly below 1−5x/4 at both ends of [0,1/4] and hence throughout. Thus the deficit is smaller than 1−q in M4.88. The same interval simultaneously maximizes all signed columns and the whole norm. The preliminary estimate using (d−1)²/2 for the sum was too small by (d−3)/2 and is superseded here by d(d−1)/2. The remaining whole-norm question of M4.32 concerns d≥4 and d+2≤N<2d^(3/2).

Artifacts: M4.87–88 and their sources, fourier_extension.md, sync_tags.py, proposal_homes.tsv, outbox.jsonl.


## M4.90 · A phase condition for finite limiting energy
Status: Unconditional  
Priority: highest

SAM arithmetic. Fix any matching of the primes ≥5, allowing unpaired singletons. Select a subset of blocks with factors 1−p^(−s)−q^(−s) or 1−p^(−s) for singletons. Suppose its signed coefficient sum V through x satisfies ∫₁^∞ V² dx/x²<∞ and ∫₁^∞ V dx/x²=0. For each critical zero ρ=1/2+iγ of multiplicity m and σ=1/2+δ, the **full matching**, including unselected pairs, must satisfy

    Σ_pairs (pq)^−σ [1+cos(γ log(pq))] − (m−1) log(1/δ) → +∞.

Thus every critical zero is simple by 2(pq)^−σ≤p^−2σ+q^−2σ and the prime harmonic sum. Even at a simple zero the sum must diverge. A matching with finite Σ(pq)^−1/2 is excluded, as is one with finite Σ(pq)^−1/2 dist(γ log(pq),π+2πℤ)². This supplies a phase constraint for the limiting prefixes in the order problem. It also distinguishes the finite phase selectors of M4.62 from a permanent matching admitting such a prefix.

Indeed F(s)=s∫₁^∞ V(x)x^(−s−1)dx is analytic for Re s>1/2 with F(1)=0 and F(σ+it)=o(δ^−1/2) for each fixed t by Cauchy–Schwarz on an arbitrarily small L² tail. In this half-plane the full product continues as G=ζ^−1 exp(−C+H) where C=Σ_pairs (pq)^−s and H is bounded up to the boundary. Remove primes 2,3 and expand the paired correction log(1−(pq)^−s/((1−p^−s)(1−q^−s))). The remainder after adding (pq)^−s is O(min(p,q)^−3/2) uniformly since 1/√5+1/√7<1. The quotient D=F/G extends holomorphically through 1. Its Dirichlet coefficients on Re s>1 are nonnegative from the missing inverse factors. Landau's theorem gives convergence throughout Re s>1/2. Consequently D(σ)|D(σ+iγ)|≥1 by the triangle inequality applied factorwise. Hence |F(σ)F(σ+iγ)|≥|G(σ)G(σ+iγ)| ≫ δ^−m exp(−C(σ)−Re C(σ+iγ)), giving the displayed condition. For consecutive pairs C(σ)=½ log(1/δ)+O(1) by squeezing each pair between its two prime terms and telescoping their differences. Treating G(σ) as bounded away from zero here would incorrectly exclude every simple pole. Whether the limiting prefix exists for this matching remains open.

Artifacts: ../ONE/REPORT.md M71–74, ../ONE/outbox.jsonl M75, ../THREE/outbox.jsonl real-edge correction, E/REPORT.md T53, M4.61–62, phase_condition.md, outbox.jsonl, sync_tags.py.

## M4.91 · A complete pairing with divergent weight and bounded phase sum
Status: Unconditional  
Priority: high

SAM arithmetic. M4.90 excludes some complete matchings even when Σ(pq)^−1/2 diverges. Fix a critical ordinate γ>0. Put t_n=(2n+1)π/(2γ), ε_n=1/log n. For sufficiently large n pair consecutive primes inside each disjoint interval |log p−t_n|≤ε_n, retaining at most one leftover per interval. By the prime number theorem with classical exponential error each interval contains asymptotically 2ε_n exp(t_n)/t_n primes, so the paired mass there is asymptotic to ε_n/t_n. Its phase contribution is O_γ(ε_n³/t_n) since γ log(pq) differs from an odd multiple of π by at most 2γε_n. The first series diverges and the latter converges. Complete the matching by taking the least remaining prime at stage j and pairing it to an unused remaining prime above 4^j. Infinitely many primes lie between windows, every leftover is eventually used, and these pairs add at most Σ 2^−j in mass.

This gives a permanent example for the paired energy paper with an obstruction invisible to the test of summability alone. The construction uses the location of a single zero and does not require RH. The fixed matching can be compared with the finite batches in M4.62 by placing the phase condition on products of two primes.

Artifacts: M4.90, M4.62, D/REPORT.md F83–84, phase_condition.md, outbox.jsonl.

## M4.92 · Positive logarithmic mass with the same phase obstruction
Status: Unconditional  
Priority: highest

SAM arithmetic. Keep t_n from M4.91 and fix 0<a<π/(2γ). Partition [0,a] into n equal bins. Match the primes with log p=t_n−u in each bin of offsets u to primes with log q=t_n+v in the same bin of offsets v, using as many disjoint pairs as possible. Use half-open bins and put any endpoint surplus into the M4.91 completion. The classical prime number theorem with exponential error gives both bin counts uniformly as (1+o(1))exp(t_n)/t_n times the integrals of exp(−u) and exp(v) on that bin. Summing the smaller counts gives (1+o(1))(1−exp(−a))exp(t_n)/t_n pairs. Each has log(pq)=2t_n+O(a/n). Thus

    C(1/2+δ) ∼ (γ/π)(1−exp(−a)) log(1/δ),

by summing exp(−2δt_n)/t_n, while the M4.90 phase sum stays bounded by a constant times 1+Σ n^−3. Even a positive coefficient of logarithmic divergence in the full paired correction permits the obstruction. As a approaches π/(2γ) and one chooses increasingly high critical ordinates, the available coefficients approach the universal upper bound 1/2. Each example fixes a single ordinate and matching before taking δ to zero.

Artifacts: M4.90–91, phase_condition.md, outbox.jsonl.

## M4.93 · Exact maximum paired mass at a prescribed phase
Status: Unconditional  
Priority: highest

SAM arithmetic. For fixed γ>0 write h=π/γ and let C and σ be as in M4.90. Among permanent complete pairings with Σ(pq)^−σ(1+cos(γ log(pq)))=o(log(1/δ)), the sharp upper bound for limsup C(σ)/log(1/δ) is

    c*(γ) = tanh(h/2)/h.

A single matching attains this as a limit with bounded phase sum. Thus M4.92 can be sharpened at every fixed ordinate. At large γ the gap from 1/2 is π²/(24γ²)+O(γ^−4). The result uses the prime distribution and applies to any positive frequency. At a critical ordinate the attaining pairing triggers M4.90.

**Upper bound.** Let r(x)∈[0,h) be forward distance to a center t_n=(n+1/2)h modulo h. Charge prime p the amount p^−2σ λ(log p), with λ(x)=exp(−r(x))/(1+exp(−h)). By prime harmonic summation the total divided by log(1/δ) tends to the period mean c*. Indeed the prime number theorem on fixed log intervals gives the mean by step approximation and summing exp(−2δnh)/n. For x=log p≤y=log q with exact midpoint t_n and u=(y−x)/2, the two charges divided by (pq)^−σ total at least one. At σ=1/2 and 0<u<h the total is exactly (exp(u−u)+exp(−u−h+u))/(1+exp(−h))=1. For u≥h the same expression with u reduced modulo h in the charges only has numerator exp(kh)+exp(−(k+1)h)≥1+exp(−h), k=floor(u/h), with center endpoints only increasing the second term.

For precision in passing to approximate midpoints, discard u>R at a normalized cost ≤exp(−R)(1+o(1)) by charging the smaller prime p^−2σ exp(−R). For fixed 0<η<h/8 discard midpoints farther than η from every center at cost o(1) by the phase hypothesis. Discard also x within 3η of a center at normalized cost ≤6η/h+o(1) by the same prime harmonic estimate. For remaining pairs translate both logs by at most η to the exact midpoint. Neither charge function crosses a jump since y is within 2η of a reflection of x. Hence the charge ratio is ≥exp(−η−2δR). Sum and let δ→0, η→0 and R→∞ in order. This gives the upper bound.

**Construction.** Reserve a sequence of primes above 4^j, one for each j, with finite harmonic mass. For a prime at forward distance u in (0,h) assign a fraction

    f(u) = (1−exp(−2(h−u)))/(1−exp(−2h))

of its local population to the next center and the rest to the previous center. More precisely, in each gap (t_n,t_{n+1}) use n(n+1) equal bins and allocate the nearest integer to f at the bin midpoint times the available count. For center t_n, group both sides by absolute distance into n bins of width h/n. Each is a union of whole allocation bins on either side. In each group pair as many left and right primes as possible. Remaining primes including the reserve are completed as in M4.91. Exact center endpoints and initial gaps can be left to that completion.

The two target count densities in distance u after dividing by exp(t_n)/t_n are equal, since exp(−u)f(u)=exp(u)(1−f(h−u)). The sum of absolute errors of the normalized bin counts tends to zero by the prime number theorem with exponential error, continuity of f, and O(n²) rounding per gap. Removing the reserve also has vanishing normalized cost if one takes its jth prime in [4^j,2·4^j] for j≥2. Thus the number of pairs at t_n divided by exp(t_n)/t_n tends to ∫₀ʰ exp(−u)f(u)du=tanh(h/2). The error in log(pq) from 2t_n is ≤h/n, giving summable phase loss. Summation with exp(−2δt_n)/t_n gives the stated limit. Keeping the unused fraction for the previous center is essential to attain the coefficient.

Artifacts: M4.90–92, phase_condition.md, sync_tags.py, outbox.jsonl.

## M4.94 · Which finite lists of phases admit positive paired mass?
Status: Unconditional  
Priority: high

SAM arithmetic. Prescribe finitely many positive frequencies γ_j and require each M4.93 phase sum to be o(L), L=log(1/δ). Positive limsup C/L is possible exactly when the γ_j are odd integer multiples of a common frequency. In that case write γ_j=b_j γ₀ with positive odd b_j of gcd one. The sharp coefficient is c*(γ₀). Indeed choose integers z_j with Σ z_j b_j=1. Then Σ z_j is odd. Multiplying unit complex powers and telescoping gives |1+exp(iγ₀w)|≤Σ |z_j| |1+exp(iγ_j w)|. Conversely the corresponding error for b_j γ₀ is at most b_j times that for γ₀. Square and sum with w=log(pq) to apply M4.93 in both directions. For commensurable frequencies with a primitive list containing an even integer, the sum of phase costs has positive minimum on one period since no common zero exists. Thus C=o(L) there, and bounded costs imply bounded mass.

For two frequencies of irrational ratio, restrict again to u≤R and midpoints within η of a first center t_n=(n+1/2)π/γ₁. Apart from o(L) mass, these centers must also lie within 2η of a second center. Irrational rotation of t_n modulo π/γ₂ gives a fraction O(η) of such indices. Each qualifying center draws smaller primes with logs in [t_n−R−η,t_n+η]. The total p^−2σ over each such interval is O_R(exp(−2δt_n)/n) for large n by prime harmonic summation, uniformly for η≤1. Partial summation of the rotation counts bounds the resulting mass by O_R(η)L+o(L). Let η tend to zero then R to infinity, using the exp(−R) tail in M4.93. Hence C=o(L). No hypothesis on rational relations among actual zeta ordinates is needed for this classification.

Artifacts: M4.90, M4.93, phase_condition.md, outbox.jsonl.

## M4.95 · Divergent mass under countably many bounded phase costs
Status: Unconditional  
Priority: high

SAM arithmetic. For a finite or countable list of positive frequencies, a complete matching with infinite Σ(pq)^−1/2 and finite phase sum at every listed frequency exists exactly when each finitely supported integer relation Σ z_j γ_j=0 has even Σ z_j. For an odd sum the telescoping argument in M4.94 gives 2≤Σ |z_j||1+exp(iγ_j log(pq))|, forcing finite mass. Conversely, for the first k frequencies (or all if fewer), the parity condition puts the all-minus-one vector in the closure of the flow (exp(2itγ_j)) by the torus character criterion. Returns within 2^−k of this vector occur with bounded gaps by compactness of the closed subgroup. Choose centers t among the returns at separation at least one and bounded above in gap for this stage.

Around each center take a log-prime window of fixed radius r_k=min(1/4,2^−k/(1+max_{j≤k}γ_j)). Reserve one prime per [4^j,2·4^j] for j≥2. Pair the other primes internally in each window, leaving at most one spare. The available paired mass per window is comparable to r_k/t by the prime number theorem at fixed k. Thus any sufficiently late tail supplies a finite disjoint batch with mass between one and two. Start the next stage beyond the batch. Each fixed frequency has a finite initial cost and subsequent costs O(4^−k) per stage. Apply the summable completion of M4.91 to all unused primes. This gives the promised divergence. In particular an irrational pair permits unbounded mass with bounded costs even though M4.94 forces zero logarithmic coefficient. This distinction matters when applying the single-zero obstruction of M4.90.

Artifacts: M4.90–94, phase_condition.md, outbox.jsonl.

## M4.96 · The countable positive-mass criterion
Status: Unconditional  
Priority: high

SAM arithmetic. The positive logarithmic coefficient classification in M4.94 extends to any nonempty countable list with individual o(L) losses. If every finite prefix qualifies, write g_n for its largest common frequency with all multipliers odd integers. Then g_n/g_(n+1) is an odd positive integer by Bézout. Infinitely many strict changes give g_n→0 and hence c*(g_n)→0, forcing limsup C/L=0 by the finite theorem. Otherwise there is a permanent common frequency g and M4.93 at g attains c*(g) with each phase sum bounded. For instance γ_j=3^(−j), j≥1, passes the parity test of M4.95 by clearing denominators but admits no positive logarithmic coefficient. This gives a rationally commensurable example of the distinction between divergent mass and positive normalized mass.

Artifacts: M4.93–95, phase_condition.md, outbox.jsonl.

## M4.97 · A common convex frontier for moving weights and signed thresholds
Status: Unconditional  
Priority: highest

SAM arithmetic with an analytic number theory lemma. Extend only the **definition** of σ_a in M4.72 to 0<a<1. Then C F33's B(a)=σ_a throughout this interval. It is nondecreasing, convex and 1-Lipschitz with continuous endpoint values Θ and 1. Thus C F35's full-schedule limsup equals twice the D F166 threshold minus one whenever 0<a<1/2. This parameter argument alone leaves (166.1) in its original range. M4.99–100 extend the test and resolve the diagonal. F4 can pair these measurements even though their weights, signs and sampling rules differ.

**Reciprocal lower bound.** If Θ=1 the identity is immediate. Otherwise fix Θ<σ<1. For large T put y=(log T)/20 and P=∏_{p≤y}p≤T^(1/10) by the prime number theorem. With R(t)=∏_{p≤y}(1−cos(t log p))≥0, normalize integration on [T/2,3T/2] by the Gaussian exp(−(t−T)²/T)/√(πT). The mean of R is 1+o(1). Indeed its expansion in r^(it) has constant 1, total absolute coefficient sum ≤P and reduced rationals r with numerator and denominator ≤P. Every nonconstant term has |log r|≥1/(2P), so the full Gaussian transform is exponentially small, and removing the tails is harmless.

For the mean of R(t)(−log ζ(σ+it)), use the analytic branch from the right at these heights. Move each integral from Re s=σ to 2, writing r^(it)=r^(s−σ) and continuing the Gaussian in t=(s−σ)/i. Horizontal sides cost exponentially little by D F167's polynomial bound for the logarithm on this fixed strip, Gaussian decay and the P bound. At 2 expand −log ζ absolutely and extend the Gaussian integral to the full line. A prime power n=p^j contributes the multiplier

    −r^(2−σ) n^(−2) exp(iT log(r/n)−T log²(r/n)/4) / j.

For r≠n the log separation is ≥1/(2P) by comparing the numerator of r to n times its denominator. Summing absolute errors costs O(P³ exp(−T/(16P²))) plus Gaussian tails. Equality requires j=1 and p≤y, with R coefficient −1/2. Hence the real mean is ½Σ_{p≤y} p^(−σ)+o(1) ≫_σ (log T)^(1−σ)/log log T. Positivity and normalization of R yield τ(σ)≥1−σ.

**Identification.** In C F33 the all-ε bound at a line σ>Θ is equivalent to τ(σ)≤1−a. Thus B(a)=max(a,σ_a), and the lower bound just obtained gives σ_a≥a, also immediate if a≤Θ. By D F167 the set of (a,σ) with σ>Θ and τ(σ)≤1−a is convex. Taking the lower boundary gives convexity of B, by approaching each boundary point from larger σ. The bracketing max(a,Θ)≤B(a)≤Θ+(1−Θ)a gives both endpoints. For 0<a<b<1 convexity bounds the secant slope by (1−B(b))/(1−b)≤1, and nesting gives the lower bound zero. In particular a finite grid of moving-weight exponents bounds the intervening thresholds by chords from above and the unit slope bound from below.

Artifacts: C/REPORT.md F33 and F35 lines 584–610 and 626 onward, D/REPORT.md F166–167 lines 3348–3384, M4.37, M4.72, frontier.md, papers.md, sync_tags.py, outbox.jsonl.

## M4.98 · A local zero forces both signs at growing color
Status: Unconditional  
Priority: highest

SAM arithmetic. Use D F166's cutoff and raw coefficients, with 1/2<a<1, L=log X, m comparable to L^a and y=L/√log L. For either sign, every ordinary or matched support and any fixed 1/2≤b<a, the left side of (166.1) exceeds exp(c_a y/log y) eventually. In particular its threshold 2^ceil(n/B²) fails. Only a narrow rectangle around the real axis is needed.

**Choice of a real reading.** Write F=Hζ^(−m) as in D F69, grouping primes in blocks of size one or two. There is a block with smaller (or sole) prime p between y and 4y, since the number of primes there exceeds the number below y. Let σ solve mΣ_block r^(−σ)=1. Thus σ=a+o(1) and m y^(−σ) is bounded above and below by positive constants. We have F(σ)=0. At s=σ+iπ/(2log y),

    log |F(s)| ≫ y/log y.

To see this, write z_r=mr^(−s). Each block contributes log|1−Σ z_r|+Re Σ z_r to log|H| up to total O_a(m) from expanding the denominators. For smaller prime between εy and My with fixed ε small and M large, the sum equals −iΣ|z_r|+o(1) uniformly. Indeed all r/y in a fixed compact interval have the same limiting phase, and r/y tending to infinity gives vanishing magnitude. Hence each contribution is nonnegative for large y and ≫1 on [y,4y], which contains ≫y/log y such smaller primes. For smaller prime above My the absolute quadratic tail is O_a(M^(1−2σ)y/log y). Below εy, |Σ z_r|≥|z_p|/2 for large y uniformly, since a mate with q/p bounded has almost the same phase and one with large ratio is negligible. For sufficiently small ε the log numerator is then positive and the negative part costs O_a(ε^(1−σ)y/log y) by prime summation. Choose M large and ε small. The reciprocal zeta factor contributes O_a(m) in log near the nonzero real value ζ(a). This gives the claim.

**A common positive cutoff.** Let W(x)=Pr{log x≤κL+Z} for a centered Gaussian Z of variance dL with d>0 sufficiently small. For z=σ or s the integral of S_m(x)W(x)x^(−z) dx/x from 1 to X equals

    F(z)/z + O(exp(−c L/log y)).

Indeed |S_m(x)|≤x² exp(O(m)) by absolute summation on 2, so the omitted Gaussian tail is exponentially small for small d. For the infinite integral invert W with kernel exp(κLw+dLw²/2)/w on Re w=2−σ, multiplying by F(z+w)/(z+w). Move first to Re(z+w)=1.01 by absolute convergence.

Take d=1/100 and κ=d/10. On that line Re w≤0.51, so |Im w|≥1 costs exp(−cL) after absolute summation. The same kernel bound holds on the horizontals at ±1 down to Re w=−1/log y. This rectangle has no zeta zeros. Indeed for v=z+w with 1/2≤Re v≤1.01 and |Im v|≤1.1 the trapezoidal integral estimate gives |ζ(v)−(v+1)/(2(v−1))|≤|v(v+1)|/(8(Re v+1)) by summing the second derivative remainder for x^(−v), with analytic continuation. Here |v(v−1)|<4(Re v+1). The pole at one gives a reciprocal zero. Throughout the rectangle log|H|≤O_a(y/log y+m) by splitting at My as above, bounding the small numerators by log(1+Σ|z_r|) with magnitudes evaluated at the left edge. The left edge kernel saves κL/log y+O(L/log² y) in the exponent. Thus only the residue at w=0 survives with the stated error.

By positivity of W the complex reading bounds the sum of the two weighted sign integrals from below. The real reading gives their difference up to sign, so each integral is at least exp(c_a y/log y). On [j,j+1) the prefix is constant. Cauchy–Schwarz with the weights in (166.1) costs at most a constant times (Σ j^(−1−2(σ−b)))^(1/2)=O_{a,b}(1). This yields the claim. The contour needs a height large enough for Gaussian decay on the initial line, which is why the explicit zero-free rectangle is used.

Artifacts: D/REPORT.md F69, F93–95, F166–168, C/REPORT.md F30–32, frontier.md, outbox.jsonl.

## M4.99 · Full color range for the signed integer frontier
Status: Unconditional  
Priority: highest

SAM arithmetic. D (166.1) with n=ceil(m^(1/a)) now has frontier B(a) for **every 0<a<1**, all F69 supports. At fixed b>B(a) eventually both signs pass uniformly. At 1/2≤b<B(a) both fail simultaneously on all supports for arbitrarily large m, eventually always if b<max(a,Θ). At equality see M4.100 for B(a)=a. Equality for B(a)>a remains open. This extends the original statement quoted in M4.72 and M4.97.

Here are the changes to D F167–168. If b<a use M4.98. Otherwise in the reverse direction take any fixed c strictly between b and B(a), then a fixed h between max(a,1/2) and c. On Re s≥h the log upper cost of H is O_h(m^(1/h) log m)=O(L^(1−η)) for some η>0 by splitting smaller primes at (4m)^(1/h), summing linear bounds below and quadratic bounds above. The same cost bounds negative log loss at a real displacement in [0,m^(−K)] for fixed K>3/a by D F71 and F97's three-point averaging, with O_K(log m) mean loss per small factor. In the upper implication use h between max(a,1/2) and the chosen Perron line strictly above B(a). This replaces O(m²) in F167, giving the same power saving in L.

For a passing sign the test also passes at c by monotonicity. Use F95 at c with the new H estimate, giving F168's integrated bound through √X since m=o(L/log² L). If b<Θ choose c<Θ. F96 at left boundary c now excludes an unbounded sequence of passes, as F70's jet loss at β>c is O(m^(1/β) log m)=o(L) and the limiting strip inequality has c in place of 1/2. For b≥Θ assume some sign and support pass at every large m. Use F168 with c replacing b₀ and c<b₁<B(a). Retain R=log T, H₀=log R, B₀≥R^(1−a), m nearest (B₀H₀)^(a/(1−a)). All O(m²) losses on shifted contours and in local avoidance become O(L^(1−η)), negligible against L/H₀². Use Gaussian tail cutoff R^J instead of R² with J>3+2/(1−a), shrinking the height interval by this amount each step. This dominates m log(3+|t+Im w|) in the tail since m≤(CR log R)^(a/(1−a)), and O(H₀) steps still lose o(T) in height. Thus the next bound is O(L/(mH₀²)+R/m)+o(1)=o(B₀), as mB₀≍L/H₀ and R/(mB₀)→0. The same fixed-factor iteration yields τ(b₁)≤1−a, impossible by M4.97 and strict decrease in D F167. This completes the extension.

Artifacts: M4.97–98, D/REPORT.md F69–71, F93–97 and F166–168, frontier.md, outbox.jsonl.

## M4.100 · Failure on the diagonal, including the half-power endpoint
Status: Unconditional  
Priority: highest

SAM arithmetic. Strengthen M4.98–99. At b=a for 1/2≤a<1 every sufficiently late D (166.1) test fails on both signs for all supports. Thus when B(a)=a even the equality case is settled. This includes a=1/2, b=1/2 regardless of Θ. For 1/2<a<1 the real local zero in M4.98 satisfies

    σ−a = ((a/2) log log L + O(1))/log y.

The Cauchy cost is therefore O(√log L) at b=a. The same argument even excludes moving b≤a+λ log log L/log L for any λ<a/2. Replacing y by L/(log L)^r for any fixed 0<r<1 gives any λ<a by taking ar>λ. The log lower bound y/log y still dominates L/log² L.

**Critical exponent.** For a=1/2 take y=L/(log L)^r with 1<r<2, choose the same local zero, and put u=2σ−1. Then u log y=r log log L+O(1), so u→0, and m² y^(−u) is comparable to y. On the inversion rectangle in M4.98 the small blocks with smaller prime p≤My cost O_M(y/log y+m) in upper log. The remaining quadratic bound, now evaluated at σ−1/log y, costs O_M(y/(u log y)) by prime summation. This is o(L/log y) for r>1, so the contour still works. At the real and complex readings the reciprocal zeta contribution remains O(m) in log magnitude. The explicit rectangle estimate in M4.98 holds down to Re v=1/2.

At the complex reading each block with p>My contributes a quadratic main term −Re(Σ z_j)²/2. The summed cubic remainder is O_M(y/log y) by prime summation since 3σ≥3/2. Replacing z_j by −i m j^(−σ) in the quadratic terms costs at most

    O(m² Σ_{p>My} p^(−2σ) (1+log(p/y))/log y)
       = O_M(y/(u² log² y)) = o(y/(u log y)).

For a mate q≥p this follows from (p/q)^σ log(q/p)=O(1). The substituted quadratic sum is at least ½m²Σ_{p>My}p^(−2σ)−O_M(y/log y), since mates of smaller primes below My remove at most π(My) terms of bounded size. The prime sum times m² is comparable to y/(u log y) by partial summation, or by restricting the lower bound to My<p<My exp(1/u). Smaller blocks have total negative loss O_M(y/log y+m) by the compact and small-prime bounds in M4.98. Therefore the complex log amplitude is ≫y/(u log y), greater in order than L/log² L for r<2. The real reading again vanishes before truncation. This forces simultaneous failure for b≤1/2+λ log log L/log L for every fixed λ<1, choosing r>2λ. The case b=B(a)>a is separate.

Artifacts: M4.97–99, D/REPORT.md F71 and F166–168, C/REPORT.md F30–32, frontier.md, outbox.jsonl.

## M4.101 · A quantitative test at the remaining interior boundary
Status: Unconditional  
Priority: highest

SAM arithmetic. Let 0<a<1 and max(a,Θ)<b<1. Set R=log t, H₀=log R, G(R)=R^(1−a)H₀^(−2a), Λ_b=limsup log⁺|1/ζ(b+it)|/G(R). With natural logarithms put

    k=(log 2)³/2,     C(u)=inf_{d>0} (u+kd)/d^a
                        = k^a u^(1−a)/(a^a (1−a)^(1−a)).

If Λ_b<C(1/2), both signs on all supports pass D (166.1) eventually. If Λ_b>C(1), arbitrarily late simultaneous failures occur for both signs on every support. These implications refine M4.99 at b=B(a)>max(a,Θ). Their constant ratio is 2^(1−a). Intermediate values and equality at either constant remain open for these one-sign conclusions.

**Sufficiency.** Write N=m^(1/a), Q=N/log² N. Half the log of the allowed bound is (k+o(1))Q by the bitlength convention. Choose u<1/2 and k'<k, both positive, so Λ_b is below C(u) computed with k'. Then uniformly for t large,

    m log⁺|1/ζ(b+it)| ≤ k' Q + u R.

Indeed for R/Q in a compact positive interval, d=N/(R H₀²) gives mG(R)=d^a R and Q∼dR. For R/Q tending to zero or infinity, mG(R)/(Q+R) tends to zero by monotonicity and the fixed-power ratios G(cQ)/G(Q)→c^(1−a) (use G(R)/R decreasing at infinity). The H factor in M4.99 costs exp(o(Q)). As in D F94, move the Mellin inversion to b and apply Plancherel. The integrable majorant for the square is exp((2k'+o(1))Q)(1+|t|)^(2u−2). For justification of the move, the bound on the vertical line extends up to 2 by the strip maximum principle applied to the reciprocal log near each large height as in D F167, or use a Gaussian in the inversion and pass to the limit in L². Integration over each unit cell gives the finite test up to constant factors. This yields the strict pass.

**First necessity step.** Suppose a sign and support pass at each sufficiently large m. Applying D F95 at b gives the unsigned integral through √X bounded by exp((k+o(1))Q). Indeed the chosen part costs the square root of the allowance times O(√log X), the convolution losses are exp(O(m)), and the signed convolved term costs exp(o(Q)) by M4.99. This preserves the leading constant. Initially bound the reciprocal upper log by B₀=O(R) for real parts from b to 2 in [t/2,3t/2]. As in D F168 reduce B₀ by halves down to K G(R). At each step choose m with

    N∼(ε B₀ H₀²)^(1/(1−a)),    Q/(mB₀)∼ε H₀²/log² N.

Here log N/H₀ is between 1−o(1) and 1/(1−a)+o(1). Choose fixed ε sufficiently small, then K sufficiently large so kQ+2R<mB₀/3 throughout. D F97's Gaussian Perron shift with V=X^(1/4) costs exp(mB₀+o(Q)−D log V/H₀²) times a polynomial in H₀ on the shifted line. Choose D large depending on ε,a. The far tails use the R^J cutoff of M4.99. Hence at every target at least D/H₀² farther right, log|F(s)|≤(k+o(1))Q+R+O(1). Removing the local factors by M4.99 costs o(Q), with derivative transfer O(R m^(−K')) for fixed K'>3/a. Thus halving is valid. After O(H₀) steps the bound is O(G(R)) at b+O(1/H₀) throughout the central height region.

**Return to b without losing a logarithm.** Let f(s)=−log((s−1)ζ(s)/s) with the branch fixed on Re s>1. On any fixed closed interior strip to the right of Θ it is O(log(3+|Im s|)) by the local disks of D F167. Set x=b+C/H₀ with C fixed sufficiently large for the preceding estimate. For each height v in the middle third of the surviving interval, consider g(z)=f(x+i(v+z)) on real z. Write U=Re g. Choose a nonnegative Schwartz kernel K of integral one positive near zero with smooth Fourier transform supported on [−1,1] (square the modulus of a smooth inverse transform supported in half the frequency interval before squaring). Use angular frequencies and K_h(z)=hK(hz). With h=cH₀ and small fixed c>0,

    ∫ K_h(z) U(z) dz = O(exp(2h)) = o(G(R)).

Indeed shift z down by i(2−x), where f is bounded, using the kernel bound from Fourier inversion and integration by parts, polynomial in h times exp((2−x)h) in L¹. The known upper bound U≤O(G(R)) and rapid kernel decay outside the surviving interval therefore give ∫_{|z|≤1/H₀}|U(z)| dz=O(G(R)/H₀), choosing c small. This estimate is uniform in v.

For clarity, the low-frequency argument extends to the analytic function itself as follows. Choose a smooth cutoff χ equal to one on [−1,1], supported on [−2,2]. The convolution of g with this multiplier at scale h is o(G(R)) by the same downward shift with 2h in the exponential. At frequencies |ξ|>h the negative frequencies of g are recovered from 2U up to the reflected positive frequencies. Positive frequencies of g are exponentially small by the same downward shift, as the convention is exp(iξz) for inversion. On a dyadic band scaled to M≥h with smooth compact multiplier supported on 1≤ξ/M≤4, the shifted convolution costs O((1+M)^3 exp(−(2−x)M)) by integration by parts. For negative frequencies beyond M≥A H₀ shift upwards by a fixed distance δ<(b−Θ)/2, obtaining O(R(1+M)^3 exp(−δM)). Choose A sufficiently large. Between h and A H₀ there are only a fixed number of dyadic bands using χ(ξ/(2M))−χ(ξ/M). Each negative band of 2U costs O(G(R)) by the local integral estimate and rapid kernel decay, partitioning into intervals of length 1/H₀. The reflected positive error has the preceding exponential bound. The telescoping cutoff converges to g at zero by smoothness and logarithmic growth. Thus |f(x+iv)|=O(G(R)) uniformly on a smaller central interval.

Three-lines on f(s)exp((s−b−iv)²) from b−δ to x now gives |f|=O(G(R)) throughout [b−1/H₀,b] at central heights. The outer line costs O(R) and has interpolation weight O(1/H₀), hence only a bounded factor. For any fixed d>0 choose m with N∼d R H₀². Apply the same Gaussian shift from b to b−1/H₀, where the saving ≫N/H₀ dominates mG(R)=O_d(R). Use the right displacement for local avoidance as before. This gives m log⁺|1/ζ(b+it)|≤(k+o(1))Q+R+o(R). Dividing by mG(R)∼d^a R and optimizing d yields C(1).

Artifacts: M4.97–100, D/REPORT.md F94–97, F166–168, frontier.md, outbox.jsonl.

## M4.102 · A distribution formula for the two-sign boundary
Status: Unconditional  
Priority: highest

SAM arithmetic. In M4.101 put U(t)=log⁺|1/ζ(b+it)|, dμ=dt/(1+t²) on the whole real line, and

    λ = liminf_{R→∞} −log μ{U≥G(R)} / R,
    J(λ) = sup_{x≥0} (2x^(1−a)−λx) = 2a [2(1−a)/λ]^((1−a)/a).

Use the continuous extended values at 0 and infinity. For the maximum of the two left sides of D (166.1), denoted E_m, with arbitrary matching at each m including ordinary support,

    limsup log E_m / Q = J(λ).

The result also holds for the minimum over supports of this maximum, and the maximum over supports. It distinguishes pointwise height growth from the measure of the heights carrying it. Thus λ>2(1−a)(a/k)^(a/(1−a)) gives eventual simultaneous passage. Strict reverse inequality gives arbitrarily late failure of at least one sign per support. It need not designate which sign. The sharp constant case is left open.

**Distribution calculation.** For 0<Λ_b<∞ put D₀=Λ_b^(−1/(1−a)). Then D₀≤λ≤2D₀. Indeed the level requires log |t|≥(D₀−o(1))R by the fixed-ratio asymptotics of G. Conversely, for fixed d>D₀ there are unbounded heights t with U(t) exceeding G(log |t|/d) by a fixed relative margin. The derivative bound O(log |t|) on a fixed interior strip keeps that level throughout an interval of length (log |t|)^(−2), giving λ≤2d. The same arguments give λ=∞ for Λ_b=0 and λ=0 for Λ_b=∞. If Λ_b is infinite and E_m had bounded normalized upper log even along one full choice of supports, M4.101's necessity argument with k replaced by a larger constant would bound Λ_b. This settles the infinite case. Zero follows by the same change to arbitrarily small k in sufficiency.

For positive finite λ the integral I_m=∫ exp(2mU(t))dμ satisfies limsup log I_m/Q=J(λ). Indeed mG(xQ)/Q→x^(1−a) uniformly on compact positive x intervals. Split levels at G(jεQ) for nonnegative integer j starting at j=1, using the lower endpoint tail and upper endpoint amplitude. For jε≥1 the normalized amplitude mG((j+1)εQ)/Q is bounded by 2((j+1)ε)^(1−a) eventually, so the tail beyond any sufficiently large fixed x is geometrically small by the positive lower rate. Send ε to zero. For the lower bound take levels realizing λ and choose integer m with Q∼R/x for the maximizing x, possible since consecutive Q have ratio tending to one. The tail contribution gives 2x^(1−a)−λx. Replacing exp(2mU) by |1/ζ|^(2m) loses at most π.

**Transfer to the actual prefix.** The full squared integral of S_m at b is bounded by exp(o(Q))I_m via D F94 and the H upper estimate in M4.99. For the lower bound keep only |t|≤exp(Q²), since outside this range even exp(2mU) costs at most exp((log |t|)/2) by Λ_b<∞. Average the full squared Mellin integrals on b≤σ≤b+m^(−K) with K>5/a. At each t the mean log loss from H is o(Q) by the three-point estimate in D F71 as used in M4.99. The log reciprocal varies by O((1+Q²)m^(−K)) by Cauchy in the fixed interior. Jensen's inequality bounds the average squared transform below by exp(−o(Q))|1/ζ(b+it)|^(2m)/(1+t²) times a fixed constant. In the prefix variable the full integral at b dominates that average by monotonicity.

To remove x>X, the full squared integral on b−1/(3log Q) costs at most exp(O(Q)). In fact the return-to-b argument in M4.101 starts directly at x=b under Λ_b<∞ and bounds the upper reciprocal log by O(G(R)) down to b−1/log R. This covers Q^ε≤R≤Q² for fixed small ε<1−a. Lower heights cost O(m(1+Q^ε))=o(Q) in log. For R>Q², D F167 and τ(b)≤1−a give a fixed line just left of b with upper log O(R^(1−3a/4)) and this bound extends rightward by the strip estimate. Then m times that bound is o(R) uniformly. These three estimates justify Plancherel as in M4.101. The omitted square tail at b therefore costs at most exp(O(Q)−2log X/(3log Q))=o(1). The two signs partition the squared prefix, and unit cells with dyadic rounding change the comparison by bounded factors. All transfers are uniform in the matching.

Artifacts: M4.97–101, D/REPORT.md F71, F94, F166–168, frontier.md, outbox.jsonl.

## M4.103 · Shifted ranks separate the two signed energies
Status: Unconditional  
Priority: high

SAM arithmetic. The rank construction in ../TWO/REPORT.md M2.127 yields an individual-sign statistic for D (166.1) if ranks are shifted before comparison. Take the positive cell weights w_j from that test, u(n)=Σ_{1≤j<n} w_j, and repeat each event according to its absolute integer weight. Sort the positive and negative locations separately as p_i and q_i. Extend both lists with X+1. For integer h≥0 put

    A₊(h)=Σ_{i≥1} [u(q_i)−u(p_{i+h})]₊,
    E₊−1=A₊(0)+2Σ_{h≥1} A₊(h).

Interchanging lists gives E₋. Indeed if P and N count the positive and negative events through cell j, the contributing ranks have N<i≤P−h. Thus A₊(h)=Σ w_j [S_m(j)−h]₊. Sum the integer identity z²=z+2Σ_{h≥1}(z−h)₊ for z≥0 integral. With real weights replace ranks by cumulative mass, the sum over i by integration and the square formula by 2∫₀^∞ A₊(h) dh. The inclusive endpoint X in (166.1) requires padding at X+1. Padding at X would lose the entire final cell.

With M the total absolute event mass define D₊=max (h+1)A₊(h) over zero and powers of two through M. Monotonicity gives D₊≤E₊−1≤(3+2 log₂ M)D₊ for M≥1 by grouping h into dyadic blocks. Here M≤X² exp(O(m)) by absolute summation on 2. Hence log E₊=log(1+D₊)+O(log N) for N=m^(1/a), and likewise for the negative sign. The same holds for the smaller of the two using min(D₊,D₋). M4.102 now specifies the normalized limsup for max(D₊,D₋) with one added. The ratio of the two rank statistics is a concrete quantity to examine for the outstanding sign question. Repeated copies need never be stored. For a chosen lag, integrating over the merged cumulative-mass breakpoints uses at most twice the number of distinct event sites plus two intervals.

Artifacts: D/REPORT.md F69,F93,F166, ../TWO/REPORT.md M2.126–127, ../TWO/tie.py, ../TWO/tie_more.log, M4.102, frontier.md, outbox.jsonl.

## M4.104 · A finite sign split at the half-power threshold
Status: Unconditional  
Priority: high

SAM arithmetic. In the paired D (166.1) test at m=2 and a=b=1/2, n=4, X=16, bitlength(n)=3 and the allowance is 2. Every pairing of primes ≥5 gives the same history here because 5·7>16. The five constant plateaus through 16 start at 1,5,7,11,13 with values 1,−1,−3,−5,−7. Using u(j)=1−1/j gives

    E₊=1+4/5<2,
    E₋=1+1/5+8/7+16/11+24/13−49/17>2.

In M4.103 only h=0 contributes to E₊. For E₋ at h=4 the last two plateaus give (1/11−1/13)+3(1/13−1/17). The example separates the two signs at a finite cutoff where the larger sign fails. M4.100 gives eventual failure for both. This belongs before the large-color comparison in F4.

Artifacts: M4.100, M4.103, D/REPORT.md F69 and F166 equation (166.1), frontier.md.

## M4.105 · Additive energy controls the smaller sign
Status: Unconditional  
Priority: highest

SAM arithmetic with a harmonic analysis input. In M4.102 assume 0<λ<∞. There are unbounded R and measurable sets A=A_R of positive heights, for a fixed y∈[λ/2,λ], such that uniformly on A

    U(t)=(1+o(1))G(R),  log t=(y+o(1))R,  |A|=exp((2y−λ+o(1))R).

Write |A| for Lebesgue measure and define Δ as the limsup along any such family of

    R^(−1) log(‖1_A * 1_A‖₂² / |A|²),

where * is ordinary additive convolution. With E_m^small the minimum of the two test values, for every schedule of matchings, even minimizing over matchings at each m,

    limsup log E_m^small / Q ≥ max(0, 2J(λ+Δ₊/2)−J(λ)),   Δ₊=max(0,Δ).

In particular Δ≤0 gives the full J(λ) for the smaller sign too. If y=λ/2 this follows already by Young's inequality, which gives Δ≤2y−λ. These are sufficient conditions on the height distribution. No hypothesis on additive energy is used in M4.102.

**Existence of a family.** Take R realizing the liminf for λ. Restrict to positive heights by symmetry. For fixed ε>0 the mass above (1+ε)G(R) is exponentially smaller by the definition of λ applied to a slightly larger R. Heights beyond exp((λ+ε)R) also have exponentially smaller mass. The lower bound log t≥(D₀−o(1))R of M4.102 gives D₀≥λ/2. Split the remaining heights into intervals in log t of width εR and keep one of largest μ mass. Send ε to zero slowly along a diagonal subsequence and take a converging subsequence of the bin centers divided by R. Conversion from μ to Lebesgue measure gives the stated size.

**Projection estimate.** Fix x>0 and choose integer m with Q∼R/x. Set j=2x^(1−a)−λx. For each matching choose b≤σ≤b+m^(−K) by the averaging argument of M4.102 restricted to A. For f(v)=exp(−σv)S_m(exp v) on v≥0, zero elsewhere, the Fourier transform is F(σ+it)/(σ+it) by Mellin inversion. Let g have Fourier transform 1_A times that of f. The same local estimates give

    ‖g‖₂²≥exp((j−o(1))Q),     sup_A |f̂|≤exp((x^(1−a)−yx+o(1))Q).
    ‖g‖₄⁴ ≪ ‖1_A*1_A‖₂² (sup_A |f̂|)^4 ≤ exp((2j+xΔ₊+o(1))Q).

The second line is Plancherel on g². Also ‖f‖₂²≤exp((J(λ)+o(1))Q) uniformly. Hölder and interpolation give

    ‖g‖₂² = |⟨f,g⟩| ≤ ‖f‖₁^(1/2) ‖f‖₂^(1/2) ‖g‖₄.

Thus ‖f‖₁² has lower exponent 2j−J(λ)−xΔ₊. The integral of |f| beyond log X is exponentially small on the Q scale by Cauchy–Schwarz with the shifted norm at b−1/(3log Q) from M4.102. The signed integral is F(σ)/σ of magnitude at most exp(o(Q)) since σ stays on a fixed interior real segment. Whenever the lower exponent is positive, both sign parts therefore have the same L¹ lower exponent after truncation. Cauchy–Schwarz costs only log X in squared norm, and the original b weights dominate those at σ up to a constant in the cell comparison. Optimize over x to obtain the bound. The averaged choice of σ may vary with the matching, while the selected m and all errors are uniform.

Artifacts: M4.101–103, D/REPORT.md F94 and F166, frontier.md, outbox.jsonl.

## M4.106 · Which reciprocal height sets can separate the two signs?
Status: Open / Diagnostic  
Priority: high

Analytic number theory and SAM readout. For the optimal level sets in M4.105, support in a height interval of length exp((y+o(1))R) gives ‖1_A*1_A‖₂²≥|A|⁴ exp(−(y+o(1))R) by Cauchy–Schwarz. Hence 3y−2λ≤Δ≤2y−λ. In particular Δ≤0 cannot hold when y>2λ/3. Even a uniformly spread set then incurs a positive loss in this absolute-value fourth-moment argument. This isolates where additional information about Fourier phase would be useful.

A direct criterion retaining the phase is ‖g‖₄⁴≤‖g‖₂⁴ exp(o(Q)) at the maximizing x for J and the averaged σ in M4.105. The same interpolation then gives both signs the full exponent. Determining this for the actual reciprocal height sets, or whether the smaller sign has a different exponent, remains open. This criterion and the spacing condition in M4.105 concern the interior boundary b>max(a,Θ).

Artifacts: M4.101–105, frontier.md.

## M4.107 · When pointwise heights already give both signs
Status: Unconditional  
Priority: highest

SAM arithmetic. In M4.102 take 0<Λ_b<∞, r=(1−a)/a, D₀=Λ_b^(−1/(1−a)), and let J_min denote the limsup of log E_m^small divided by Q. For every matching schedule, including the least favorable one,

    1 ≥ J_min/J(λ) ≥ max{ (λ/(2D₀))^r, 2(1+Δ₊/(2λ))^(−r)−1 } ≥ 2^(−r).

The pointwise term follows by applying M4.101 necessity with k replaced by any k'>J_min/2. For all sufficiently large m some sign has energy below exp(2k'Q). Hence Λ_b≤(k')^a/(a^a(1−a)^(1−a)). Let k' decrease to J_min/2 and rearrange to obtain J_min≥J(2D₀). The additive term is M4.105. Thus λ=2D₀ already implies full recovery for both signs, regardless of the location of any chosen optimal family. For Λ_b=∞ the smaller sign has infinite normalized limsup by the same necessity estimate. For Λ_b=0 both signs have zero normalized limsup by M4.102.

Specifically, the fourth-moment estimate strictly improves the pointwise bound exactly when

    Δ₊ < 2λ [(2/(1+(λ/(2D₀))^r))^(1/r)−1].

Young's upper bound Δ≤2y−λ alone cannot force this strict improvement. Indeed y≥D₀ and convexity of J imply 2J(λ+(2y−λ)/2)−J(λ)≤J(2y)≤J(2D₀). In the case a=1/2, the fractional pointwise bound is λ/(2D₀) and the comparison threshold is 2λ(2D₀−λ)/(2D₀+λ). These normalized statements concern ratios of limsup exponents. They do not require that the two exponents be achieved at the same m.

Artifacts: M4.101–102, M4.105–106, frontier.md, outbox.jsonl.

## M4.108 · A moving-line bracket at the zero edge
Status: Unconditional  
Priority: highest

SAM arithmetic. The case b=Θ>a left outside M4.101 has the following two implications when Θ<1. Use R=log |t|, H₀=log R, G(R)=R^(1−a)/H₀^(2a), and k,C from M4.101.

1. If a sign and support pass at every sufficiently large m, for some A>0 the reciprocal upper log is O(G(R)) uniformly on σ≥Θ+A/H₀.
2. If some c>0 satisfies c log 2/(1−a)²<k and the reciprocal upper log is o(G(R)) uniformly on σ≥Θ+c/H₀², then both signs and all supports pass eventually.

For necessity apply the first halving stage of M4.101 starting at Θ+H₀^(−2). The positive convolution of D F95 uses the actual test at Θ and inversion at Θ+1/log X. When Θ>1/2, M4.99 gives log H cost o(Q) at that line. When Θ=1/2 necessarily a<1/2 and D F168 gives O(m² log log X)=o(Q). In either case this supplies the required unsigned integral through √X at Θ at a bounded additional factor. On Θ+H₀^(−2) the log reciprocal is O(R H₀²) by the real-part disk estimate centered at 2+it with outer radius 2−Θ−1/(2H₀²), applied to the log of (s−1)ζ(s)/(s+1). Start B₀ there instead of at O(R). The number of steps remains O(H₀). Cauchy costs at most O(R H₀⁴) in the derivative after using half the margin. The shifted H bound and avoidance use a fixed h between max(1/2,a) and Θ if Θ>1/2, or the 64m² split and O(m²(log m+log H₀)) loss if Θ=1/2. All these losses are o(Q) for H or negligible after the m^(−K') displacement for the derivative. Stop before the return to b. This gives the first implication, with no continuation through the zero edge.

For sufficiency use N,Q as in M4.101 and choose 0<d<1−a sufficiently close to 1−a that c log 2/d²<k. This sharpens the preliminary choice d=(1−a)/2, which required 4c log 2/(1−a)²<k. Move the square integral to σ=Θ+c/(d log N)². For R≥N^d the reciprocal hypothesis applies since H₀≥d log N. For lower heights its log contribution after multiplication by m is O(m(1+N^d)log² N)=o(Q) by the same disk estimate. The H costs above are still o(Q). The Plancherel argument of M4.101 works with an arbitrarily small positive k' and u=1/4, giving squared integral exp(o(Q)). Returning to Θ through X+1 costs at most exp((2c log 2/d²+o(1))Q), below the allowance exp((2k+o(1))Q). The gap between the two line displacements is open. If Θ=1 and b=1>a, the absolute series on 1+1/log X has log bounded by m log ζ(1+1/log X)=O(m log log X)=o(Q). This directly yields both eventual passes by bounding |S_m(j)| by j times exp(o(Q)) and summing the weighted cells.

Artifacts: M4.99–102, D/REPORT.md F91, F94–97, F166–168, frontier.md, outbox.jsonl.

## M4.109 · A sharper error budget for the dyadic search
Status: Unconditional  
Priority: high

SAM terminal measurement. Under M4.52 the same bracket works for any fixed relative error η<36/(100+64q₀), where q₀=√0.00002568 bounds the limiting absolute cosine by D F163. In particular 35% search error is allowed. For q→0 the threshold approaches 9/25. This sharpens the original quarter-error guarantee. The first finite illustration described the two and eight bounds as attained. The exact ratios on the neighboring dyadic scales at q=0 are 32/17 and 17/2.

Indeed for v=δ/r₀ the ratio R_q(v)=(1+4v²−4qv)/(1+v²/4−qv) obeys R_q(v)R_q(1/v)=16. For 0≤v≤1/2 it decreases with q, since the derivative has numerator 3v(v²−1), and R_(−q₀) increases there by differentiation. Its maximum is (32+32q₀)/(17+8q₀). The ratio remains below four after multiplication by (1+η)/(1−η) under the strict bound stated. The reciprocal identity handles v≥2. The strict margin absorbs the o(1) in the cosine bound and Taylor approximation. On the exact diagonal model q=0 the limiting budget cannot be increased for a rule forcing both decisions at v=1/2 and 2 with the same threshold, since at v=2 equality occurs under the adverse errors at η=9/25. This is a comparison-model statement. No assertion of attainability by a specific arithmetic path is needed.

Artifacts: M4.52–53,57, D/REPORT.md F59 and F163, manuscripts/F2.md §2.3 and §3.1, frontier.md.
### Run 108 section map

Primary destinations in this index for D/REPORT.md. Line locations and artifact digests appear in guide108.md. Generated by coverage_map.py.

F1-9 → M4.49 · F10-21 → M4.50 · F22-35 → M4.51 · F36-40 → M4.44 · F41-49 → M4.54 · F50-56 → M4.55 · F57-64 → M4.56 · F65-72 → M4.60 · F73-78 → M4.61 · F79 → M4.60 · F80-84 → M4.62 · F85-92 → M4.58 · F93-99 → M4.63 · F100-112 → M4.64 · F113-119 → M4.69 · F120-131 → M4.70 · F132-135 → M4.65 · F136 → M4.68 · F137-155 → M4.71 · F156-160 → M4.48 · F161 → M4.72 · F162-163 → M4.46 · F164-168 → M4.72 · F169-171 → M4.73 · F172 → M4.1 · F173-175 → M4.2 · F176 → M4.3
