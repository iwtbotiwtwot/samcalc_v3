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

# FOUR · Manuscript drafts

<a id="four-draft-F1"></a>
<!-- F1 · manuscripts/F1.md -->

# Integer thresholds for signed prime histories

Sean Brady  
26 December 2026

## Abstract

Two integer comparisons of signed prime histories characterize the ordinary Riemann hypothesis. The first uses the cutoff m^(m²) and the threshold (9/4)^(m²). The second shortens the cutoff to m^floor(3m²/4) and uses 2^(m²). Both admit either sign of the observation and any pairing of the primes from five onward, even if the sign and pairing change at each size. The same thresholds work with a power weight and with an average confined to the final fraction 2^(−m) of each prefix. The main estimate retains the phase of the mixed prime term and bounds the remaining scalar maximum by a cubic orthogonality calculation. We distinguish these comparisons from the binary test at the original cutoff, which fails for consecutive pairing on the critical line.

## 1. Two finite measurements

For an integer m≥2 let ω(n) count the distinct prime factors of n. We allow either of the following coefficient systems.

* The ordinary system has d(n)=μ(n)m^ω(n), where μ is the Möbius function.
* In the paired system, partition the primes ≥5 into pairs. Keep d(n)=μ(n)m^ω(n) when n is coprime to six and contains at most one prime from each pair. Set d(n)=0 otherwise.

In particular d(1)=1 in both systems. Only the restriction through the chosen cutoff X enters any computation. Write [v]₊=max(0,v).

For the first measurement put k=m³ and compute

    A_j = Σ_{jn≤X} d(n)(X−jn)^k,     1≤j≤X,
    Z = X^(2k+1),      N_ε = Z + Σ_{j≤X} [ε A_j]₊²,                (1)

where ε=1 or −1. A combined measurement N=N₊+N₋−Z counts the baseline once.

For the second measurement let b be the bit length of m, l=ceil(m/√b) and D=l·2^m. Use

    B_j = Σ_{jn≤X} d(n) Σ_{v=0}^l (−1)^v binom(l,v)
                         [D(X−jn)−vX]₊^l,
    Z' = X(l! X^l)²,     N'_ε = Z' + Σ_{j≤X} [ε B_j]₊².             (2)

Use the same convention for combining signs. Each term in (1) and (2) is integral. To interpret the second weight, let U be a sum of l independent uniforms on [0,1/D]. Inclusion-exclusion on the box intersected by a simplex gives

    B_j/(l! X^l) = E Σ_{n≤(X/j)(1−U)} d(n).

Indeed the box volume below coordinate sum w is the alternating sum of translated simplex volumes [w−v/D]₊^l/l!, with multiplicities binom(l,v). Multiplication by D^l normalizes the volume. Since U≤2^(−m), the coefficient retains weight exactly one up to that final fraction of the prefix. Random sampling is unnecessary.

**Theorem 1.** Let R,S denote any numerator and its corresponding baseline in (1) or (2), allowing either sign or their combination. Each row gives an equivalent condition for the ordinary Riemann hypothesis, denoted RH.

| Cutoff X | Integer comparison required for arbitrarily large m |
|---|---|
| m^(m²) | 4^(m²) R < 9^(m²) S |
| m^floor(3m²/4) | R < 2^(m²) S |

On RH both comparisons hold eventually for all allowed choices. Off RH neither holds for any sufficiently large m, uniformly in the choices. Thus requiring just one available reading at each of an unbounded sequence of sizes gives the same condition. A bound on the integer readings obtained independently of RH would supply the remaining arithmetic implication.

## 2. Analytic inputs and normalization

Put h=log m and suppose log X/(m²h)→λ>0. Write Θ for the supremum of the real parts of the nontrivial zeros of ζ. Our proof uses the grid transfer estimates of Run 108 FOUR F85–92. We give their precise roles here.

**Off the critical line.** If Θ>1/2, the signed estimates F85 and F90 give, uniformly in the ordinary and paired systems,

    log(R/S)/log X → 2Θ−1.                                         (3)

This uses the positive convolution in F87 to transfer a large unsigned reading to each sign and the local zero estimate in F69–70 to handle arbitrary pairings. For a combined reading the maximum of the two ratios bounds it below and twice that maximum bounds it above. As log X/m²→∞, (3) gives the failure assertion in Theorem 1.

**On the critical line.** Assume RH for the remaining estimates through §5. Write F(s)=Σ d(n)n^(−s) on Re s>1 and H(s)=ζ(s)^m F(s). In each pair the numerator 1−m(p^(−s)+q^(−s)) is grouped with the two factors (1−p^(−s))^(−m) and (1−q^(−s))^(−m). Prime factors 2 and 3 enter H through their denominators in this case. In the ordinary system every block is a singleton. Grouping cancels the linear terms and continues H holomorphically to Re s>1/2.

At σ=1/2+1/(4h) let C be a nonnegative constant such that

    log |H(σ+it)| ≤ m²(C+o(1))                                     (4)

uniformly through |t|≤m⁴ for (1), or through |t|≤exp(mh) for (2). The following consequence of F88 and F91–92 is the transfer we need.

    limsup log(R/S)/m² ≤ λ/2 + 2C.                                 (5)

To detail the transfer, write W(x) for the weighted prefix, so that A_j/X^k or B_j/(l!X^l) equals W(X/j). The Mellin multipliers of the two weights are k!/[s(s+1)⋯(s+k)] and E(1−U)^s/s. The first follows by beta integration and the second by integrating the cutoff indicator. Mellin inversion on σ costs the factor x^σ. On the first range the reciprocal factor has upper log O(m log(2+|t|) log h)=o(m²) by the fixed-margin disk estimate with margin 1/(4h) in Run 107 FOUR F40b. The Riesz multiplier beyond m⁴ has modulus at most k! |t|^(−k−1), which absorbs the same reciprocal bound and the absolute estimate exp(O(m²)) for H.

For (2) the low range ends at T=exp(c m) for fixed sufficiently large c. There the reciprocal upper log after multiplication by m is o(m²) by F91, using its bound O((log |t|/log log |t|)(1+log⁺(16h/log log |t|))) at large heights. Integrating the second multiplier through T costs at most O(1+log T) by its absolute 1/|s| bound. Above T repeated integration over the l uniform variables gives the factor (2D/|t|)^l in addition to 1/|s|. Since l/(m/h)→∞, F92 bounds the net product of this multiplier and the reciprocal factor by |t|^(−l/3), increasing c if necessary. Damping at T alone need not absorb exp(O(m²)). Use (4) all the way through exp(mh). Beyond that height the integrated damping absorbs exp(O(m²)) because lh/m→∞. These bounds give |W(x)|≤x^σ exp(m²(C+o(1))) for either measurement. Finally

    R/S ≤ 1 + X^(2σ−1) exp(2m²(C+o(1))) Σ_{j≤X} j^(−2σ).

The series costs O(h), and (2σ−1)log X/m²→λ/2. This yields (5).

## 3. Keeping the mixed phase

Set L₀=64m² and use a prime p as the label of a block if it is its smaller or sole prime. Uniformly in t, expansion on the line σ gives

    m^(−2) log |H(s)| ≤ −½ Re Σ_{p>L₀} p^(−2s)
                           − Re Σ_{L₀<p<q, paired} (pq)^(−s) + o(1).  (6)

The diagonal sum is over all primes. For blocks labeled at most L₀ the log upper cost is O(mΣ_{p≤L₀} p^(−1/2))=O(m²/h). Larger partners of these small primes contribute O(π(L₀)/L₀) to the normalized diagonal extension. The large blocks have a convergent logarithm expansion. Their total error before division by m² is bounded by a constant times Σ_{p>L₀}(m³p^(−3/2)+m p^(−2σ)), which is o(m²). This is the upper direction of F71.

Define

    E₁(z)=∫₁^∞ exp(−zv) dv/v,     W=E₁(1),
    dμ(v)=exp(−v)dv/v  on v≥1,     k_y(v)=−cos(4yv),
    K(y)=½∫ k_y dμ,               D₀=max_{y≥0} K(y).

The twisted prime estimate used in F92 replaces the diagonal sum by the integral with log-prime coordinate v=log p/(2h). For clarity, at heights through exp(mh), for Y≥m²h^12 the bound in that argument is

    Σ_{p≤Y} p^(−2it) = ∫₂^Y u^(−2it)du/log u
                       + O(√Y (log Y)³ (mh+log Y)).

After partial summation against p^(−1−1/(2h)), the error from the lower endpoint and the integrated tail is o(1). The excluded strip between L₀ and m²h^12 has mass O(log h/h). Thus when th→y finite the diagonal term tends to K(y), and when |t|h→∞ it tends to zero by integration by parts.

For the mixed sum take first |t|h bounded. Discard pairs with log(q/p)>√h. Their total weight is at most exp(−√h/2) times the diagonal mass by charging the smaller prime. For each remaining pair the phase t log(pq) differs from 2t log p and from 2t log q by o(1) uniformly. Taking positive parts and using 2(pq)^(−σ)≤p^(−2σ)+q^(−2σ) bounds the mixed contribution in the limit by

    ½∫ [k_y]₊ dμ ≤ W/4 + K(y)/2.

The last inequality uses [v]₊≤(1+v)/2 for |v|≤1. At unbounded scaled heights the same arithmetic-geometric mean bound gives W/2 without any phase comparison. Every sequence of test heights has a subsequence in one of these regimes. Therefore (4) holds with

    C=max(W/2, W/4+3D₀/2).

Substitution into (5) gives the central bound

    limsup log(R/S)/m² ≤ λ/2 + max(W, W/2+3D₀).                     (7)

The mixed phase is essential to this estimate. Bounding its absolute value in both regimes would instead give λ/2+W+2D₀.

## 4. A rational certificate for the two constants

We need W<221/1000 and 2D₀<133/1000. For W use

    E₁(1)=−γ_E+Σ_{j≥1} (−1)^(j+1)/(j j!).

The first five terms give an upper bound on the sum. The elementary estimate γ_E≥Σ_{j=1}^{1000}1/j−log 1001>0.576 then suffices. For example bound log 1001 by 10 log 2+log(1001/1024), using log 2=2Σ_{j≥0}3^(−2j−1)/(2j+1) with a geometric tail and log(1−v)≤−v−v²/2.

For the other constant let v≥0 maximize −Re E₁(1+iv). The derivative is exp(−1)(sin v+v cos v)/(1+v²). There is exactly one critical point in (π/2,π), given by v+arctan v=π. The function decreases from there through 3π/2. Beyond 3π/2 the integral representation

    exp(z) E₁(z)=∫₀^∞ exp(−x)/(z+x) dx,          z=1+iv,

gives |E₁(z)|≤exp(−1)/v. To see directly that the first maximum is larger than this bound, evaluate at v=π/2. There −Re E₁(1+iv)=exp(−1)∫₀^∞ exp(−x)v/((1+x)²+v²) dx. Jensen applied to the reciprocal gives the lower bound exp(−1)v/(5+v²). One can sharpen it by splitting at x=1, as follows. On [0,1] the integrand without the exponential is at least v/(4+v²). On [0,1/2] improve this to v/(9/4+v²), and on [1,2] retain v/(9+v²). The sum of the three resulting lower contributions exceeds 2/(3π) before the common factor exp(−1). Thus the maximizing v lies in (π/2,π).

At v=101/50 the alternating lower bounds through degree 11 for sine and degree 10 for cosine give sin v+v cos v>0. Thus the maximizer satisfies v²>102/25. Put

    P(z)=z³+9z²+18z+6.

Under exp(−x)dx on [0,∞), P(−x) is orthogonal to 1,x,x² and has squared norm 36, directly by the factorial moments. Polynomial division gives

    exp(z) E₁(z)=(z²+8z+11)/P(z)
                  + ∫₀^∞ exp(−x)P(−x)²/(z+x) dx / P(z)².             (8)

Indeed the integral of (P(z)−P(−x))/(z+x) gives the first numerator. Multiplication of that quadratic in x by P(−x) integrates to zero, producing the second copy of P(−x) in the remainder.

At t=v² the squared modulus of the rational term is

    (400+60t+t²)/(1156+705t+66t²+t³).

This decreases on t≥0 because the ratios of corresponding coefficients in increasing degree decrease, including the zero cubic numerator coefficient. Cross multiplication at t=102/25 bounds it strictly below (357/1000)². The denominator exceeds its value 5096 at t=4 and |z+x|>11/5 for x≥0. With 1/e<7/19, (8) yields

    2D₀ ≤ |E₁(z)| < (7/19)(357/1000+180/(11·5096)) < 133/1000.

Consequently max(W,W/2+3D₀)<310/1000. At λ=1 the right side of (7) is less than 0.810. At λ=3/4 it is less than 0.685. The first three terms of 2Σ_{j≥0}x^(2j+1)/(2j+1) at x=5/13 and x=1/3 respectively exceed these numbers and bound log(9/4) and log 2 from below. This establishes the strict comparisons in Theorem 1.

The rational checks for the phase derivative, coefficient ratio, final diagonal estimate and two logarithm margins are retained as FOUR_109_SHARP_PHASE, FOUR_109_SHARP_RATIO, FOUR_109_SHARP_DIAG, FOUR_109_SHARP_FULL and FOUR_109_SHARP_SHORT. All five returned COMPLETED with EXACT_SIGNED_LOG sign 1. No control_outcome field was present.

## 5. Earlier thresholds and the long-cutoff binary test

Two issues matter when comparing the thresholds. A larger sufficient base can follow from a coarser estimate of the same upper log. Changing the cutoff changes the exponent being estimated.

### 5.1. Successive bounds at λ=1

Taking absolute values of both contributions in (6) gives 1/2+2W as upper bound for the normalized log. The original uniform base 3 in Run 108 FOUR F89 follows from W≤(1+1/e)/(2e). The following refinement gives base 8/3. By convexity on [0,1] and [1,2], and monotonicity above 2,

    1/(1+t) ≤ 1 − min(t,1)/2 − min([t−1]₊,1)/6,    t≥0.

Integrate against y exp(−t)dt with y=1/e. This gives

    1/2+2W ≤ 1/2+y+2y²/3+y³/3 < log(8/3).

For the last inequality use y<7/19 and the lower bound 2(x+x³/3+x⁵/5) at x=5/11. The retained comparison is FOUR_109_BASE83.

Next, keep the diagonal phase and bound the mixed term by W/2. The resulting upper bound 1/2+W+2D₀ is below log(12/5). One can verify this without (8). At the maximizing v>2 in §4, bound |1/(1+x+iv)| on the four intervals starting at 0,1/2,1,2 by 448,400,354,278 thousandths respectively. Integration gives

    2D₀ ≤ (7/19)(448−48·3/5−46·9/25−76·13/100)/1000.

Here exp(−1/2)>3/5, exp(−1)>9/25 and exp(−2)>13/100 follow from e<11/4. Together with W<221/1000 and the positive odd-power expansion of log(12/5) at x=7/17 this yields the stated comparison. The corresponding arithmetic record is FOUR_109_DIAGONAL. The further step to 9/4 uses the phase of the mixed term as well.

### 5.2. Consecutive pairs separate the two proposed cutoffs

For the power grid define

    D(α)=max_v −½ Re E₁(4α+iv),     Φ(u)=2 inf_{α>0} (D(α)+αu).

On RH the exact normalized log rates of Run 108 FOUR F85 and F88 are Φ(λ) in the ordinary system and 2Φ(λ/2) for consecutive prime pairs. At λ=1 the ordinary rate is at most 2/π<log 2. The consecutive rate exceeds 0.70. Thus the ordinary binary test at this cutoff cannot be extended to all matchings, even when only one sign is required.

For the numerical separation, F89 takes α=7/40. The maximizing v lies in (1.91,1.93) by the equation 0.7 sin v+v cos v=0. In particular 0.48<−D'(α)<0.5, so the lower localization at λ'=−2D'(α) fits below one. At w=0.7+1.92i,

    2D(α) ≥ γ_E + log|w| + Re Σ_{j≥1} (−w)^j/(j j!).

The bounds γ_E>0.576 and log|w|>0.712, and truncation at 16 with error bounded by 2(2.1)^17/17!, give 2D(α)+2α·0.48>0.35. The localization lower bound for the full rate is twice this quantity. This calculation concerns (1). For the short final average the uniform upper estimate at both cutoffs suffices for Theorem 1. The successful uniform binary comparison there uses λ=3/4, where the first term of (7) decreases by 1/8.

## 6. Finite calculations on the ordinary grid

### 6.1. Removing the signs of the coefficients

Here N denotes the combined measurement in (1). Define N_abs by replacing μ(n) with |μ(n)| before summing. This keeps the squarefree support and removes cancellation. It is distinct from retaining only the positive part of the signed sum. The following are the retained direct integer calculations of Run 107 FOUR F42. The ratio columns give floors after multiplication by one million. The last column is an unscaled binary threshold.

| m | X | Scaled N/Z | Scaled N_abs/Z | 2^(m²) |
|---:|---:|---:|---:|---:|
| 2 | 16 | 1017895 | 1246910 | 16 |
| 2 | 256 | 1149905 | 17759010 | 16 |
| 2 | 65536 | 1901602 | 14937146756 | 16 |
| 3 | 19683 | 4579784 | 2315425439 | 512 |
| 4 | 65536 | 12306044 | 8353723326 | 65536 |
| 5 | 390625 | 168432556 | 94000723785 | 33554432 |
| 6 | 46656 | 35321966 | 2205969269 | 68719476736 |

All seven signed ratios are below the displayed binary threshold. The second, third and fourth unsigned ratios exceed it. For m=2 and X=65536 the exact differences from 16 returned negative and positive signs respectively in FOUR_MARGIN_N and FOUR_MARGIN_NPLUS. These local comparisons used ordinary exact arithmetic tasks. Neither supplied a control_outcome field. The cutoffs in the table vary and need not lie on the sequences of Theorem 1.

The unsigned failure at fixed λ>0 also follows without numerical evaluation. At j=1 each squarefree n≤X/(2k) contributes at least X^k/2 since (1−1/(2k))^k≥1/2. A positive fraction of that interval is squarefree by the union bound Σ_{d≥2} d^(−2)<1. Hence N_abs/Z≫X/k², whose log divided by m² diverges.

### 6.2. Reusing floor quotients

For the ordinary coefficients let c(n)=μ(n)m^ω(n). With * denoting Dirichlet convolution, put c₀=c*1^(*m), where 1 is the constant arithmetic function. The local series is (1−mz)/(1−z)^m, so

    c₀(p^j)=binom(m+j−1,j)−m binom(m+j−2,j−1),    j≥1.

The coefficient at j=1 vanishes. The support is therefore contained in the powerful integers, which have unique representations u²v³ with v squarefree. Their count through X is O(√X) by summing v^(−3/2). They can be enumerated using primes only through √X.

For i=1,…,m define c_i*1=c_{i−1}. Then c_m=c. For the moments F_i(y;r)=Σ_{n≤y} n^r c_i(n) the identity gives

    F_i(y;r)=F_{i−1}(y;r)−Σ_{j=2}^y j^r F_i(floor(y/j);r).

Take B=floor(X^(2/3)). Tabulate through B by divisor sums, and compute the remaining values in increasing order at y=floor(X/j). The nested quotients stay in this set since floor(floor(X/j)/v)=floor(X/(jv)). Group equal quotients, using power sums obtained by telescoping consecutive integer powers. For y>B the total number of groups per moment and stage is O(Σ_{j≤X/B} √(X/j))=O(X/√B). On a block with y=floor(X/j) the polynomial

    A_j=Σ_{r=0}^k binom(k,r)(−j)^r X^(k−r) F_m(y;r)

has square of degree at most 2k. Power sums therefore suffice for the combined measurement. This calculation gives an operation count O(poly(m,log X) X^(2/3)) for the combined ordinary grid. It does not automatically split a polynomial block by sign, and integer widths affect execution time.

The retained quotient implementation agreed exactly in N and Z with the direct calculation on the first five rows of §6.1. The additional calculations of Run 107 FOUR F44 gave the following results.

| m | X | Powerful sites | Distinct quotients | floor(10⁶ N/Z) |
|---:|---:|---:|---:|---:|
| 2 | 16777216 | 8523 | 8191 | 2647359 |
| 3 | 4782969 | 4502 | 4373 | 53041748 |
| 2 | 1073741824 | 69694 | 65535 | 3309471 |
| 3 | 387420489 | 41694 | 39365 | 278718555 |
| 4 | 16777216 | 8523 | 8191 | 402001366 |

Each ratio is below 2^(m²). These measurements illustrate the computational reduction. They do not supply the unbounded sequence of comparisons in Theorem 1.

## 7. Taylor measurements and a comparison that cancels the pairing effect

The following measurements use different finite inputs from (1) and (2). They retain the same logical target. We give the constructions and the bounds from Run 108 FOUR F65–68, F72 and F76–79, so that the roles of the cutoff and the approximation precision are explicit.

### 7.1. An ordinary measurement without a prime list

Keep b=bitlength(m). Set A=4b, a=A−1/2 and s(z)=A+2az/(1−z). For the ordinary product let

    c_j=[z^j] F(s(z)),       C_ε=max(1,max_{1≤j≤N} ε c_j).

If N/(a m² log m)→ν>0, the coefficient bounds of F65–67 give

    log C_ε /m² → Φ(2ν)/2            on RH,
    log C_ε /(N/a) → 2Θ−1            off RH.

At N=A m² b the parameter ν=1/log 2 gives Φ(2ν)<log 2. The comparison C_ε²<2^(m²) holds eventually on RH and fails eventually off RH. The same applies to the sum of squares of the selected sign parts because log N=o(m²).

For an explicit rational realization define integers l_j recursively by

    j l_j=m^j−Σ_{d|j,d<j} d l_d.

A word on m letters has a least period dividing its length. Counting by that period gives l_j as the number of primitive words of length j up to cyclic shift. In particular 0≤l_j≤m^j. Near the expansion center,

    log F(s)=−Σ_{j≥1} l_j log ζ(js).

This follows by expanding each Euler factor and using Σ_{d|j} d l_d=m^j. Absolute convergence holds for m·2^(−Re s)<1. The identity is needed only locally.

Put p=64AN, B=2^p and truncate every z series after degree N. For each 1≤v≤p put e=floor(log₂ v), y=v/2^e and define

    U(t)=2Σ_{j=0}^{p−1} ((t−1)/(t+1))^(2j+1)/(2j+1),
    L_v=floor(B(e U(2)+U(y))),
    W_v=(−1)^(v−1)Σ_{j=v−1}^{p−1} binom(j,v−1)2^(p−1−j).

With u=2az/(1−z), form the polynomials by rational arithmetic,

    T_{j,v}=v^(−jA) Σ_{k=0}^N (−j u L_v/B)^k/k!,
    Z_j=(Σ_{v=1}^p (W_v/B) T_{j,v})/(1−2T_{j,2}),
    Y=−Σ_{j=1}^N l_j Σ_{r=1}^p (−1)^(r−1)(Z_j−1)^r/r,
    C=Σ_{r=0}^p Y^r/r!.

Each formal division is defined since the constant denominator is 1−2^(1−jA)>0. The weights W_v implement the Euler transformation of the alternating zeta series. The test is Σ_{j=1}^N [ε [z^j]C]₊²<2^(m²) after clearing denominators.

For the error estimate, on |z|≤1/4 one has Re s≥3A/5 and |u|≤2A/3. The omitted sum over j>N costs O((m·2^(−3A/5))^(N+1))=o(4^(−N)). Using the untruncated exponentials before taking coefficients, the transformed alternating-series remainder is bounded by 2^(−p)exp(πjA/3) by F35. Rounding the logarithms changes an arm by O(jA/B)v^(−3jA/5). The denominator stays away from zero. The resulting error per zeta value is at most 2^(−p/2) for large m. On this disk both |Z_j−1| and |Y| are eventually below 1/2, so the final logarithm and exponential truncations and the accumulated input errors give o(4^(−N)) in the function. Cauchy's estimate yields o(1) throughout the requested coefficients.

Common denominators for the starting polynomials can be multiplied across v, cleared through power N+1 in the formal division and then multiplied across j for the last two series. Each stage has polynomial bit length in m and the number of stages is fixed. Thus F68 gives polynomial bit work for this ordinary measurement. This is an asymptotic construction. The empirical timing and grid comparisons of §6 use the other algorithms.

### 7.2. A paired Taylor measurement

For a pairing the arithmetic input must record the chosen partners. With A,a as above, take N=floor(A m² b/16), X=m^(m²). For n=2^e y with 1≤y<2 set

    V(t)=2Σ_{j=0}^{4N−1} ((t−1)/(t+1))^(2j+1)/(2j+1),
    h_n=2^(−8N)floor(2^(8N)(eV(2)+V(y))).

For any coefficient sequence d use

    T[d](z)=Σ_{n≤X} d(n)n^(−A) Σ_{k=0}^N (−2a h_n z/(1−z))^k/k!.

F72 gives Σ_{j=1}^N [ε [z^j]T[d]]₊²<2^(m²) eventually on RH, uniformly over pairings. Off RH the log of this sum divided by 2N/a tends to 2Θ−1. This binary comparison at the longer cutoff is a Taylor coefficient measurement. The failure in §5.2 concerns the power grid.

### 7.3. Cancelling the common matching contribution

Use rational α>0 and integer J with αJ>1/(2α)+1. Replace the previous size and cutoff by N=J A m² b and X=m^(16Jm²), recomputing the logarithm approximations. With r=(a h_m−α)/(a h_m+α), put

    Q_ε[d]=1+Σ_{j=1}^N r^(2j) [ε [z^j]T[d]]₊²,
    d⁺(n)=Σ_{i₁⋯i_m j=n} d(j).

Multiplication by ζ^m converts F into H, so these two sequences use exactly the same matching. The finite approximation and disk comparison of F76–79 give

    |log(Q_ε[d]/Q_ε[d⁺])|=O_{α,J}(m(log h)²)         on RH,
    log(Q_ε[d]/Q_ε[d⁺])/(2N/a)→2Θ−1                 off RH,

where h=log m. On RH the disk upper comparison uses the bound for the reciprocal at distance ≥α/h from the zeros. At a maximizing point of the compensated product the real part is 1/2+O_α(1/h), keeping it away from the pole at one. The polynomial upper bound for |ζ| in the disk then gives the reverse comparison there. Off RH the compensated log is O(m²), negligible on the second scale. For α=1 and J=2 the resulting finite inequality is

    Q_ε[d] < 2^(mb) Q_ε[d⁺].

This cancels the matching-dependent contribution of order m² on the critical branch. Establishing the inequality independently along an unbounded sequence remains open.

## 8. Source record and scope

The two plateaus in Theorem 1 use (3) and the contour inputs to (5). The new estimates in §§3–4 control a mixed term by its phase and bound a scalar maximum. The measured comparisons in §6 illustrate the role of signs and the exact quotient algorithm. They use finite cutoffs and do not decide RH.

Paths are relative to the Run 109 FOUR peer directory.

* Run 107 FOUR, `../../../../Run_107/duck_run_20261226T063656Z/peers/FOUR/`, files `REPORT.md` and `RESULTS_INDEX.md`, F40–44 including F40a–c and F42.1–7, F44.1–5. Direct calculation files are `integers.py`, `samcalc_v3_0.py`, `integers.jsonl` and `integers.err`. The quotient calculation uses `quotient.py`, `quotient.jsonl`, `quotient.err`, `large.py`, `large2.json`, `large3.json`, `large4.json` and the corresponding `.err` files. Native input stems are N and Nplus, with returns `FOUR_MARGIN_N.json` and `FOUR_MARGIN_NPLUS.json`.
* Run 108 FOUR, `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/REPORT.md`, F11, F19, F35, F65–79 and F85–92. The mounted copy is `../../reading/06_REPORT.md`.
* Run 109 FOUR, `MANUSCRIPT_INDEX.md`, M4.34, 38, 41 and 58–60. The input assembly is in `sharp_bound.py`. The earlier returns are `margin.return.json` and `diagonal.return.json`. The five later returns are in `sharp_returns/` under their full keys from §4 with extension `.json`. All input, submission and return paths and file hashes are listed in `native_map.tsv`. These checks concern the rational inequalities stated in §§4–5.

<a id="four-draft-F2"></a>
<!-- F2 · manuscripts/F2.md -->

# Reconstructing terminal energy from interior measurements

Sean Brady  
26 December 2026

## Abstract

The energy of a signed prime history at a common weight close to one contains a rapidly shrinking transition. We locate its width by a binary search using only interior energies. Each search measurement may incur a fresh relative error of 35%, and the decisions need not be monotone inside the transition. Three final measurements at a separate, finer precision estimate the endpoint energy, the squared norm of the tangent, the radius of the nearest conjugate pair of roots and the cosine describing its approach. We connect this reconstruction to the excess of hyperbolic length over progress toward the endpoint, and distinguish it from approximation of a history by a fixed number of common-weight changes.

## 1. A family of finite histories

Let f(n)=μ(n) for ordinary arithmetic. For the paired alternative, take any partition of the primes at least five into pairs. Keep μ(n) if n is coprime to six and contains no two primes from the same pair, and put f(n)=0 otherwise. Write ω(n) for the number of distinct prime divisors. The common weight t enters the prefix and its energy by

    V_t(v)=Σ_{n≤v} f(n)t^ω(n),
    P_X(t)=1+∫₁^X V_t(v)² dv/v².                                     (1)

For complex t the square in (1) is the polynomial square, without conjugation. For real t the energy is at least one. At an integer cutoff X the integral is a finite sum with coefficients 1/(j(j+1)) on the cells j=1,…,X−1. In particular the measurements in this paper are rational at dyadic t. The pairing must be the same across all readings of a given history. It can change when a new cutoff is measured, except when we explicitly follow a single path.

Take t=1 as the endpoint and write

    M(v)=V₁(v),      D(v)=∂_t V_t(v)|_{t=1},
    E(u)=P_X(1−u),   A=E(0),    B=∫₁^X D(v)² dv/v²,
    q=⟨M,D⟩/√(AB),  r₀=√(A/B).                                     (2)

The inner product uses dv/v² through X. Equivalently append a constant coordinate one to M and zero to D, so that q is precisely their cosine and the squared norm of the augmented M is A. We consider X large enough for B>0. The displacement variable u is positive for the available interior readings. The sign of D in (2) is the derivative with respect to t, so the linear term in E(u) has a minus sign.

The measurements estimate two different properties. The energy A is an accumulated squared size. The cosine q tests the direction of the history relative to its derivative. The scale r₀ is where the energy of the displaced tangent balances the endpoint energy.

## 2. Locating the transition without a monotonicity assumption

Let b=bitlength(X). At a dyadic scale δ=2^(−j) ask whether

    E(2δ)>4 E(δ/2).                                                  (3)

The values used in this comparison can be noisy. A relative error at most η means that the reading of a positive value e lies in [(1−η)e,(1+η)e]. No independence, common sign or reproducibility of errors is assumed.

**Theorem 1.** For all sufficiently large integer X, search the integer interval

    ceil(30 log₂ b) ≤ j ≤ b.

Even with relative errors at most 1/4, the left endpoint passes (3) and the right endpoint fails. Bisect the index interval, retaining one passing left endpoint and one failing right endpoint. When they become adjacent, the failing endpoint gives a scale δ with

    1/4 < δ/r₀ < 2.                                                 (4)

The search takes O(log log X) comparisons, uniformly for ordinary or paired inputs.

### 2.1. Estimates from the terminal history

We use three analytic inputs from the retained terminal estimates. Write L=log X and use “rapid” for an error bounded by O_K(L^(−K)) for every fixed K>0. The constants are uniform in the matching.

* Run 107 FOUR F10–11 and Run 108 FOUR F50 give M(X)=O_K(X/L^K), D(X)∼c_P X/L² and B∼c_P² X/L⁴. The constant c_P is bounded above and below by positive constants and equals one for ordinary arithmetic.
* Run 108 FOUR F59 and F163 give limsup |q|²≤0.00002568. In particular |q|<0.01 eventually. Section 6 explains how the angle enters this estimate.
* The augmented tangent approximation has remainder bounded in norm by O(u²√X L²) for 0≤u≤2b^(−30). Indeed each second derivative is bounded in magnitude by a constant times v(1+log v)², by differentiating the finite sum with ω(n)≤log₂ n and |f(n)|≤1. Integrate the square of the resulting Taylor remainder in dv/v².

The first input implies that r₀ is rapid. To see this, bound A by splitting the integral at √X, using the trivial bound v below the split and the estimate for M above. This gives A≪_K 1+√X+X/L^(2K) for every fixed K. Also A≥1 gives r₀≫L²/√X. The scale therefore lies between the extremes needed for the search.

In the stated displacement range u²√X L² is O(u L⁴) times u√B. Hence the error in the squared norm is o(A+Bu²), uniformly down to u=0. We obtain

    E(u)=A−2qu√(AB)+Bu²+o(A+Bu²).                                   (5)

Since 2u√(AB)≤A+Bu², the angle bound gives

    0.98(A+Bu²) ≤ E(u) ≤ 1.02(A+Bu²)                               (6)

eventually. At u=O(r₀) the relative remainder in (5) is rapid.

### 2.2. Bracketing despite noise

Set v=δ/r₀. For the diagonal model A+Bu² the left reading divided by the unmultiplied right reading in (3) equals

    (1+4v²)/(1+v²/4).

This increases from one to sixteen. It is at most two for v≤1/2 and at least eight for v≥2. Combining (6) and the allowed noise, the first range must fail and the second must pass. After denominators are cleared the lower-end margin is

    4·0.98·0.75−2·1.02·1.25=39/100.

The upper-end margin is twice this number. The retained exact comparison FOUR_109_SEARCH gave sign 1 for the lower margin.

At the first index, δ≥b^(−30)/2, so δ/r₀ tends to infinity. At the last, δ≤1/X and δ/r₀ tends to zero. When the endpoints are adjacent the failing scale must be below 2r₀ and the preceding passing scale 2δ must exceed r₀/2. This gives (4). Bisection used only the two forced ranges and the recorded endpoint decisions. Opposite decisions inside the intervening range on repeated calls are allowed. The initial index width is at most b, yielding Theorem 1.

### 2.3. Sharper search tolerance

Theorem 1 remains valid for any fixed relative search error

    η < 36/(100+64q₀),       q₀=√0.00002568.

In particular η=0.35 is admissible. Retain the linear term in (5) and write

    R_q(v)=(1+4v²−4qv)/(1+v²/4−qv).

Then R_q(v)R_q(1/v)=16. On 0≤v≤1/2 the derivative with respect to q has numerator 3v(v²−1), so the largest ratio occurs at the most negative allowed cosine. The function R_(−q₀) increases on this interval. Its maximum is (32+32q₀)/(17+8q₀). Multiplication by (1+η)/(1−η) still leaves this below four under the stated strict inequality. The reciprocal identity handles the other end. The strict margin absorbs the o(1) terms in both the limiting cosine bound and (5). When q tends to zero every fixed η<9/25 works. At η=9/25 the exact diagonal model at v=2 permits adverse errors that give ratio four, so this particular forced-decision bound cannot be extended to equality in that model.

## 3. Recovering the energy and angle from three values

At the scale from Theorem 1 take fresh observations U,V,W of E(δ/2), E(δ), E(2δ). The required precision in this step is a separate parameter ε. Compute

    a=(8U−6V+W)/3,
    d=−4U+5V−W,
    c=2(W−3V+2U)/3.                                                 (7)

**Theorem 2.** For sufficiently small relative error ε in each observation, a and c are positive. The estimates

    Â=a,      B̂=c/δ²,      r̂=δ√(a/c),      q̂=−d/(2√(ac))          (8)

recover A, B and r₀ with relative error O(ε)+O_K(L^(−K)) and q with that absolute error, for every fixed K. The same relative error holds for the radius |z(X)−1| of the upper root near one. All constants are independent of the realized search decisions and pairing.

To verify (7), interpolate the polynomial in x=u/δ through x=1/2,1,2. On the monomials 1,x,x² the three functionals in order a,d,c give the identity matrix. For example a constant triple (1,1,1) gives (1,0,0), the linear triple (1/2,1,2) gives (0,1,0), and (1/4,1,4) gives (0,0,1). For the quadratic part of (5) the exact answer is

    (a,d,c)=(A,−2qδ√(AB),Bδ²).

By (4), A/16<Bδ²<4A and every observed value before noise is O(A). The three errors from (5) at these displacements are rapid times A. Applying the fixed linear functionals therefore changes each coefficient by at most O(A)(ε+O_K(L^(−K))). The lower bounds on a and c for sufficiently small errors now give the estimates by division and square roots. Section 4 supplies the root statement.

### 3.1. A scale-free calculation

Take the exact quadratic model with δ=r₀ and q=0. The three readings divided by A are 5/4, 2 and 5. Substitution gives a/A=1, d/A=0 and c/A=1. This is also the central comparison where the noiseless ratio in (3) is exactly four. At the neighboring dyadic scales the exact diagonal ratios are 32/17 and 17/2. The values two and eight used in §2.2 are outward bounds. The example illustrates why the search can permit a tie while the interpolation needs finer measurement precision. It is an evaluation of the quadratic model, independent of any measured arithmetic history.

## 4. Why the measured scale is a root radius

Write z=x+iy for the root of P_X in the upper half-plane near one. The real-axis lower bound P_X(t)≥1 separates this root from the real line. We give the local argument of Run 108 FOUR F50 in the notation of (2).

The constant and linear Taylor coefficients of P_X at one are X times rapid errors. The quadratic coefficient is B plus the integral of M times the second derivative of V_t at one, and thus equals B times one plus a rapid error by Cauchy–Schwarz. The third derivative is O(X L³) for |t−1|≤L^(−20) by the termwise bounds of §2.1, which extend to this disk because (1+L^(−20))^ω(n) is bounded there for n≤X. On the circle |t−1|=L^(−j) for any fixed j≥20 the term B(t−1)² dominates the sum of the other terms eventually. Rouché gives precisely two roots counted with multiplicity inside. They are a simple conjugate pair because the coefficients are real and there are no real roots. Their common distance r from one is rapid.

Factor the polynomial as

    P_X(t)=((t−x)²+y²) Q_X(t).

On the circle of radius L^(−20) the quotient Q_X/B is 1+O(L^(−13)). Indeed the ratio of the cubic error to the quadratic term is O(L⁷ L^(−20)). This estimate holds throughout the disk by the maximum principle. Cauchy's formula bounds each fixed derivative of Q_X/B by a power of L on the half disk. Now use the quadratic Taylor coefficient at one. It equals

    Q_X(1)+2(1−x)Q_X'(1)+r² Q_X''(1)/2.

All terms containing derivatives are rapid after division by B. Hence Q_X(1)/B=1 plus a rapid error. The same conclusion holds at x and z. Evaluating the factorization and its first derivative at one gives

    r²=A/Q_X(1),      2⟨M,D⟩=2(1−x)Q_X(1)+r² Q_X'(1).

Therefore r/r₀=1 plus a rapid error, completing Theorem 2. Moreover

    (1−x)/r=q+rapid,     y/r=√(1−q²)+rapid.                         (9)

The second estimate uses the angle bound of §2.1. If the root itself is desired, (8) gives the estimate 1−r̂ q̂+i r̂√(1−q̂²), with absolute error r times O(ε) plus r times a rapid error. The formula for q̂ gives an absolute error even when the real displacement is arbitrarily small.

## 5. Energy growth as excess of hyperbolic length

We now hold the pairing fixed along the whole path. Allow X to be real and vary the upper limit in (1). For a sufficiently large starting point T define

    ℓ[T,X]=∫_T^X |z'(v)|/Im z(v) dv,     β(z)=log(Im z/|1−z|²).

The function β measures progress toward the boundary point one. Its gradient has norm one for the upper half-plane metric, as follows by differentiating in x and y. Length minus progress is nonnegative and additive across successive windows.

**Theorem 3** (Run 108 FOUR F50–53). For each fixed K>0,

    ℓ[T,X]−β(z(X))+β(z(T))
        = log(P_X(1)/P_T(1)) + O_K((log T)^(−K)).                    (10)

The error is uniform for X≥T. For integer endpoints one can replace the length by the sum of hyperbolic distances between consecutive integer readings. If Θ denotes the supremum of real parts of the nontrivial zeta zeros, the excess divided by log X tends to 2Θ−1 for fixed sufficiently large T.

### 5.1. Root velocity

Take the local analytic square root of Q_X positive on the real interval and define W_X(t)=V_t(X)/√Q_X(t). Differentiating P_X(z)=0 away from integer cutoffs yields

    z'=i W_X(z)²/(2y X²),
    (|z'|−y')/y=(Im W_X(z)/y)²/X².                                 (11)

For the second identity write W_X(z) as the sum of its real and imaginary parts and subtract the real part of its square from its squared modulus. The divided imaginary part equals D(X)/√B times one plus a rapid error. Indeed integrate the derivative in t along the segment from x to z, starting with the real value at x. The term differentiating V_t has this estimate by the derivative bounds and the rapid radius. The term differentiating Q_X carries the additional factor V_t(X)=X times a rapid error, and all normalized derivatives of Q_X cost only fixed powers of L.

The right side of (11) is consequently (B'/B)(1+rapid). Since B'/B=O(1/X), integrating the error costs O_K((log T)^(−K)) for each K by starting one inverse-log power higher. Integration gives

    ℓ[T,X]=log(y(X)B(X)/(y(T)B(T))) + O_K((log T)^(−K)).

Subtract the progress in β and use r²B=A times one plus a rapid error from §4. This gives (10) for the nonlinear roots. The terminal energy exponent P_X(1)=X^(2Θ−1+o(1)) from the signed-history estimates gives the stated limit.

### 5.2. Consecutive integer observations

Let h_j denote the length on [j,j+1]. The hyperbolic distance of the endpoints is

    d_j=2 asinh(|z(j+1)−z(j)|/(2√(y(j)y(j+1)))).

The root factorization gives y² Q_X(x)=P_X(x)≥1. Thus (11) bounds the hyperbolic speed by O(|V_z(X)|²/X²), which is rapid. In particular h_j is rapid. We need a relative estimate of the chord error because a pointwise inverse-log bound alone need not sum over j.

The divided imaginary part of V_z(j) gives |V_z(j)|≥yD(j)/2 for large j. Its argument varies by O(h_j) since the t derivative has magnitude at most 2D(j) near the branch. For Q_X fix a circle of radius (log(j+1))^(−20) about one through this step. At fixed t differentiation gives

    ∂_X Q_X(t)=
      [V_t(j)²/X²+2((t−x)x'−yy')Q_X(t)]/((t−x)²+y²).

After division by B the right side on that circle is bounded by L^C(1/X+|z'|) for an absolute C. The maximum principle extends this estimate inside the circle. The moving evaluation at z costs at most another L^C |z'| in relative derivative. Integration using ∫|z'|≤sup y · h_j shows that the variation of the argument of Q_X(z) is rapid. Hence the velocity direction in (11) varies by a rapid amount and y varies relatively by O(h_j). Projecting the velocity onto its initial direction and expanding asinh at zero gives d_j=h_j(1+rapid).

The sum of h_j through X is O(log X) by §5.1 and the upper estimates for y and B. Summation by parts against arbitrary negative powers of log j now gives Σ_{j≥T}(h_j−d_j)=O_K((log T)^(−K)). This establishes the integer version of (10).

## 6. How much energy can a fixed number of weights remove?

The angle estimate in §2 is the one-dimensional case of a projection bound. Fix ε>0 and a positive integer m. Form a linear combination R of M plus arbitrary multiples of m columns

    C_t=(V_t−M)/(t−1),         ε≤t≤1,

using D at 1. Coincident nodes may supply successive derivatives of C_t. The nodes and real coefficients may change with X. All columns at one cutoff use the same prime support.

**Theorem 4.** Let S consist of the zeros attaining Θ>1/2 whose multiplicity equals the largest multiplicity on that edge. Use S empty if Θ=1/2, if the edge is unattained or if those multiplicities are unbounded. Count each member once and write

    λ=∏_{ρ∈S} |(1−ρ)/ρ|².

Then uniformly over the allowed choices

    limsup |q|² ≤ 1−λ,       liminf (1+‖R‖²)/A ≥ λ^m.                 (12)

In particular 1−λ<0.00002568 by the zero count in §8. Even m=1000 leaves a limiting lower fraction above 0.974. When S is empty the best fraction tends to one, since zero coefficients are available.

### 6.1. Edge selection by convolution

Reverse the logarithmic time variable at L. The transformed endpoint history

    g_L(v)=exp(−(L−v)/2) M(exp(L−v))/√A,    0≤v≤L,

extended by zero has norm at most one. Use the Laplace transform with kernel exp(−(s−1/2)v) and boundary measure dt/(2π). Write F(s)=Σ f(n)n^(−s)=J(s)/ζ(s) initially on Re s>1. For paired input J includes the inverse Euler factors at 2 and 3 and the factors (1−p^(−s)−q'^(−s))/((1−p^(−s))(1−q'^(−s))) for matched primes p,q'. Ordinary input has J=1.

We use the compactness lemma of Run 108 FOUR F57. The functions

    H(s)=(s−1/2)(s−1)ζ(s)/((s+1)^12 J(s))

are relatively compact in the right half-plane Hardy space H² based at Re s=1/2. Each limit has inner factor the Blaschke product of all zeros strictly to the right of the line with multiplicities. This strong compactness is needed because the pairing can change. The lemma uses the phase loss in the reciprocal pair product and local mass bounds on log(pq') to obtain summable L² increments away from zero. The factor s−1/2 controls the remaining neighborhood of zero.

For a finite subproduct C of that inner factor, division by C preserves norms on its range. Convolve the causal inverse transform of H/C with the forward unnormalized history exp(−v/2)M(exp v). Their product in transform space is

    R₀(s)/C(s),       R₀(s)=(s−1/2)(s−1)/(s(s+1)^12).

This follows first by absolute convergence on the right. Continuity of convolution on finite intervals gives the identity at each positive time. Consequently the bilinear integral of g_L against the inverse transform of H/C shifted right by h≥0 is the inverse of this rational function at L−h divided by √A.

At a strict edge zero ρ of order j take C=b_ρ^j with b_ρ(s)=(s−ρ)/(s+conj(ρ)−1). Put a=Θ−1/2. The leading term at h=0 before division is

    exp((ρ−1/2)L) L^(j−1) R₀(ρ)(2a)^j/(j−1)!.

All lower terms have smaller polynomial order or decay exponentially. Cauchy–Schwarz gives √A ≫_ρ exp(aL)L^(j−1). Thus for finite maximum order k the quantity ℓ=exp(aL)L^(k−1)/√A stays bounded. For unbounded orders each fixed polynomial degree is dominated by a larger one.

Choose C to contain any finite selection of factors below the edge and up to j−1 copies at maximal edge zeros of order j, allowing all copies at lower orders. If S is empty allow all copies everywhere. The shifted integrals then tend to zero by partial fractions, the bounds above and √A=exp(aL+o(L)). For Θ=1/2 only the decaying rational inverse remains. Passing along subsequences with H strongly convergent and g_L weakly convergent preserves these identities. Use conjugation-symmetric selections to make the tests real. By Hardy space inner–outer factorization the shifts span the subspace generated by the remaining inner factor. Exhausting the dispensable factors leaves B_S H², with B_S the simple product over S. Indeed the normalized tail products converge locally to one, hence weakly on multiplying a fixed Hardy vector, and strongly by equality of norms. Every weak limit therefore belongs in transform coordinates to

    K_S=H² ⊖ B_S H².

For nonempty S, if ℓ tends to zero the same argument permits every finite C. Conversely if ℓ stays bounded below on a subsequence the single complex test at any ρ in S has modulus bounded below there. Strong compactness of its kernels precludes weak convergence to zero. This gives an exact survival criterion for the normalized history.

### 6.2. The space of secants

The normalized reversed derivative tends strongly to exp(−v/2), by the asymptotic in §2 on compact intervals and equality of the limiting norms. This is the unit evaluation kernel at 1. Its projection into K_S has squared norm 1−|B_S(1)|² by the reproducing property, yielding the first part of (12).

For m columns the limiting space is spanned by exp(−v/2)v^j for 0≤j<m. To see why even rapidly coalescing nodes are allowed, use the uniform expansion of Run 107 FOUR F10 extended through m terms in Run 108 FOUR F63. With l=log x this gives

    C_t(x)=x l^(−1−t) [Σ_{i<m} d_i(t)l^(−i)+O(l^(−m))].

The coefficients are analytic on a neighborhood of [ε,1] and d₀ is bounded away from zero. Division at 1 uses the vanishing of the original coefficients there and subtraction of M in the analytic remainder. After reversal normalize by exp(−L/2)L^(1+t)/d₀(t). Expand (1−v/L)^(−1−t−i) through total degree m−1 in L^(−1) on v≤L/2. Exponential moments give L² remainder O(L^(−m)), including fixed-order t derivatives by Cauchy's estimate. The complementary tail is exponentially small by the divisor bound for V_t. The row for degree j has coefficient

    L^(−j) [ (1+t)···(j+t)/j! + O(1/L) ].

Replace the columns by successive divided differences, including their derivative limits. The normalized analytic factors preserve these spans. After row scaling by L^j the leading matrix is triangular with diagonal 1/j! and bounded entries. Divided differences preserve the error orders by their integral formula. Undoing the row scaling costs at most O(L^(m−1)), giving subspace error O(1/L). Redundant columns can always be enlarged to the full derivative list.

The limiting span has orthonormal basis s^(−1)((s−1)/s)^j in transform coordinates. Compression of multiplication by B_S is triangular with diagonal B_S(1) and norm at most one. The product of singular values is |B_S(1)|^m, so the smallest is at least that large. The adjoint preserves the span. Hence each unit vector there has squared projection into K_S at most 1−λ^m. Weak convergence gives convergence of projections onto a fixed finite-dimensional space. Applying the uniform span estimate shows that even optimal cancellation removes at most this limiting fraction of A. The constant coordinate remains untouched. This establishes (12).

## 7. Two ways to observe the transition

### 7.1. Survival on a fixed logarithmic interval

For w>0 keep the pairing fixed throughout the interval and set

    W_L(v)=√(A(exp(L−v))/A(exp L)) q(exp(L−v)),     0≤v≤w.

If S is nonempty, either the supremum norm or the L² norm of W_L tends to zero along a sequence exactly when ℓ tends to zero there. For empty S both norms always tend to zero. The weighting allows the energy to change rapidly over the observation interval.

Indeed, along a subsequence with weak limit g in §6, the profiles converge uniformly to

    Q(v)=∫₀^∞ g(v+t) exp(−t/2) dt.

The shift of the reversed derivative is uniformly close in norm to the corresponding shift of exp(−t/2), and the latter shifts form a compact family. If Q vanishes throughout the window then Q'=Q/2−g gives g=0 there almost everywhere.

To exclude this for positive limiting ℓ, fix a target ρ in S. The space K_S in time coordinates is the closed span of exp(−(ρ'−1/2)v) over S, by the evaluation kernels and conjugate symmetry. There is a continuous coordinate functional on this span supported in any open subinterval of the window. For a finite list apply a polynomial in differentiation to a smooth bump, choosing its transform to vanish at the other points and remain nonzero at ρ. For the high conjugate pairs use the probability masses proportional to 1 and exp(a h) at 0 and h=π/|Im ρ'|. Each two-point transform kills that pair. The fixed-line summability Σ 1/|Im ρ'|<∞ from Run 107 THREE T8a allows the entire tail convolution to fit in the available interval. Its transform at ρ is nonzero by summable deviations from one and strict ordering of tail heights above the target. Convolving with the finite test gives the desired functional. After normalization it agrees on the closed span with the limiting single-zero test H/b_ρ^k of §6.1, since both vanish on every other exponential and take value one at the target. That test has nonzero limiting modulus when ℓ has positive limit. Hence g cannot vanish there. Subsequences give both asserted equivalences.

### 7.2. A prescribed displacement

For each prime block define T by summing shifts V(v/p) over its members p, extending V by zero below one. Ordinary blocks are singletons. The signed overlap is

    J_X(t)=Σ_blocks ⟨V_t,T V_t⟩/P_X(t).

This notation is independent of the Dirichlet correction J(s). Differentiating the finite product of I−tT acting on the constant history gives the same sum with T replaced by T(I−tT)^(−1) for −P'_X(t)/(2P_X(t)). Each shift has norm at most p^(−1/2). Every block norm is bounded strictly below one, including the largest paired bound 1/√5+1/√7. Thus the difference costs O(Σ_{p≤X}1/p)=O(log(2+L)), also for the derivative of the correction operators. Using the root factorization in §4 then gives, on bounded nonnegative v intervals,

    rv J_X(1−rv)=v(v−q)/(1−2qv+v²)+rapid.                            (13)

The error remains rapid after one v derivative since r‖∂_t V_t‖/√P_X(t) stays bounded there. Subtracting half leaves numerator (v²−1)/2 over the same denominator. The derivative has numerator 2v−q(1+v²) over the squared denominator, positive uniformly on [1/2,2]. The first half-height crossing therefore occurs at displacement r times one plus a rapid error.

For a single preassigned reading let b be the bit length of X and l the bit length of b. Put

    δ=2^(−max(2, floor(b/2)−ceil(b^(2/5)/√l))).

On RH the critical estimate log A≪L^(2/5)/log L of Run 108 FOUR F137 implies δ/r→∞, since log(δ√X) grows on the larger scale L^(2/5)/√log L. Off RH the energy exponent gives δ/r→0. For the first limit one must go beyond the compact intervals of (13). The Taylor errors from §2 are O(δ²√X L²) in the history and O(δ√X L²) in its derivative. At displacement δ the tangent term dominates on RH and the original history dominates off RH. Inserting these estimates gives

| Quantity | RH | Off RH |
|---|---:|---:|
| Limit of δ J_X(1−δ) | 1 | 0 |
| Limit of E(2δ)/E(δ/2) | 16 | 1 |

The limits are uniform in the matching. They state an asymptotic criterion. The sign of one finite comparison supplies no convergence rate.

## 8. Numerical checks and provenance

The angle budget uses 1−λ≤Σ_{ρ∈S}(2 Re ρ−1)/|ρ|²≤Σ_{ρ∈S} Re(1/ρ). The finite census in the companion paper F6 subtracts enclosed critical pairs from the total real reciprocal sum. The first calculation through 4096 left 0.000352453133236896, above the proposed 1/3000. Retaining the harmonic remainder reduced the bound below 0.000292. The count through 16384 reduced it below 0.0001. With 86078 simple positive critical ordinates through 65536 and their conjugates removed, the remaining bound is 26301904935180933/1024250000000000000000, below 0.00002568.

For the path identity (10), the following integer windows have width 2048. Consecutive pairs start at (5,7). The cost is the sum of chord lengths less the net change in β.

| history | start | cost | log energy change |
|---|---:|---:|---:|
| ordinary |65536|0.0010220657|0.0001336342|
| ordinary |262144|0.0001283809|0.0000080171|
| ordinary |1048576|0.0000724472|0.0000507176|
| consecutive |65536|0.0012110162|0.0007280773|
| consecutive |262144|0.0005672597|0.0004047100|
| consecutive |1048576|0.0001555671|0.0001187541|

The cost exceeded the energy change in all six windows. Equation (10) controls additive error. In the ordinary window starting at 262144 the two numbers differ by a factor of about sixteen.

Run 108 FOUR F56 records the computation in `rootpath.py`, `rootpath.log` and the six traces listed in M4.55. Coefficients use a 384-bit fractional scale. Newton estimates on a 160-bit fractional grid were enclosed by linear dominance on circles of radius 2^(−96). The chord calculation uses sixteen terms of twice the inverse hyperbolic tangent with argument below 1/10. The census comparisons and their exact returns are indexed in M4.46–48 and M4.56. The analytic source chain is Run 107 FOUR F1–14, Run 108 FOUR F50–64, F137, F142 and F153–155. The Run 109 register M4.35–36, M4.52–53, M4.55–57, M4.71 and M4.109 locates the supporting calculations and the sharpened search margin.

<a id="four-draft-F3"></a>
<!-- F3 · manuscripts/F3.md -->

# Selecting frequencies with permanent prime pairings

Sean Brady  
26 December 2026

## Abstract

Pairing primes changes the phase of a signed Euler product through the sums of two logarithms. We determine how much pair weight a single permanent matching can place near an odd phase at frequency γ>0. In units of log(1/δ) the sharp coefficient is tanh(h/2)/h, with h=π/γ and weight (pq)^(−1/2−δ). The bound is attained with finite total phase loss. We characterize the simultaneous frequency lists admitting positive normalized weight and the wider class admitting divergent weight. At a critical zero a finite-energy history with zero signed mean requires a divergent phase loss. We also relate these results to finite phase masks, to optimization with a changing matching, and to a measurement of the order of a local zero.

## 1. The pairing and its measurements

A matching P partitions the primes at least five into unordered pairs. In limiting constructions we also allow singletons and speak of blocks. In the signed history one may select at most one prime from each block. Its Dirichlet series on Re s>1 is

    G(s)=∏_{blocks D}(1−Σ_{p∈D}p^(−s)).

The coefficient at one is one. Every other nonzero coefficient is (−1)^k for a product of k distinct primes from different blocks. For a pair p<q the change relative to two singletons is

    (1−p^(−s)−q^(−s))/((1−p^(−s))(1−q^(−s))) = 1−R_pq(s),
    R_pq(s)=(pq)^(−s)/((1−p^(−s))(1−q^(−s))).                        (1)

The leading phase at s=σ+iγ is therefore governed by γ log(pq). We will use

    C(s) = Σ_{pairs}(pq)^(−s),
    P_γ(δ) = Σ_{pairs}(pq)^(−σ) [1+cos(γ log(pq))],
    σ=1/2+δ,     L=log(1/δ),     0<δ<1.

The pair weight C(σ) measures how much of the matching contributes at this scale. The nonnegative sum P_γ measures the loss from perfect alignment at odd multiples of π. Since 2(pq)^(−σ)≤p^(−2σ)+q^(−2σ), the prime harmonic sum gives C(σ)≤L/2+O(1). This inequality uses each prime at most once. It also gives absolute convergence of C(s) throughout Re s>1/2.

A permanent matching fixes all pairs before δ varies. We ask for the largest possible coefficient of L subject to P_γ(δ)=o(L). An independent question asks whether the associated prefix sums have small squared energy. The distinction is visible already in a finite calculation.

### 1.1. Phase masks through 2²⁶

The retained finite experiment in Run 108 ONE O46 used two rational heights

    t₁=14.13472514173469379047,     t₂=21.02203963877155499264.

For each starting prime 5 or 101, split the primes through 2√X, X=2²⁶, into cells by floor(slope·log p+phase/4). The slopes were 9/2 and 669/100 and the phases were 0,1,2,3. Cell membership used the 20-term doubled inverse hyperbolic tangent evaluation of the logarithm specified in Run 108 ONE O2. Pair opposite ranks within each cell and leave the center of an odd cell unused. Retain pairs with pq≤X. Each unused prime through X can be joined to a distinct prime above X. Further pairing of the remaining primes completes the matching without changing the prefix.

For these 16 masks and two comparisons the frequency readings were |∏(1−R_pq(1/2+it_j))| over active pairs. Let V(x) be the signed coefficient sum through x. The last two columns give ∫₁^X [±V(x)]₊² dx/x², without an added constant. The frequency readings were rounded down at eight decimal places and the energies rounded to six places.

| Mask | First modulus | Second modulus | Positive energy | Negative energy |
|---|---:|---:|---:|---:|
| All singletons through X | 1.00000000 | 1.00000000 | 0.801892 | 14.418631 |
| Consecutive pairs from 5 | 0.84680841 | 1.01395381 | 5.394610 | 12.665302 |
| 5, 9/2, 0 | 1.47151417 | 0.99596037 | 1.277268 | 14.307619 |
| 5, 9/2, 2 | 0.66863819 | 0.99306014 | 1.416798 | 14.106473 |
| 5, 669/100, 0 | 1.00685951 | 1.41709169 | 1.239845 | 14.287521 |
| 5, 669/100, 2 | 0.97911430 | 0.70518244 | 1.205116 | 14.299569 |

For the start at 101 the corresponding targeted moduli were 1.34369856, 0.73425926, 1.30536470 and 0.75072616. The direction of the phase change persists at the higher starting prime. The consecutive comparison has larger positive energy than either phase-zero example displayed. The two rational heights are inputs to these calculations. Their use does not require identifying either rational number with a zero.

## 2. A sharp weight bound at one frequency

**Theorem 1.** For fixed γ>0 put h=π/γ. Among all permanent complete matchings satisfying P_γ(δ)=o(L), the largest attainable value of limsup C(σ)/L is

    c(γ)=tanh(h/2)/h.                                                (2)

A matching attains this as a limit with P_γ bounded. In particular c(γ)=1/2−π²/(24γ²)+O(γ^(−4)) at large γ.

### 2.1. Upper bound by distributing the cost over the primes

Write x=log p≤y=log q and u=(y−x)/2. Perfect alignment means that the midpoint (x+y)/2 is one of the centers t_n=(n+1/2)h. For real x let r(x)∈[0,h) be the distance forward to the next center, taking zero at a center. Assign to p the amount

    p^(−2σ) w(log p),     w(x)=exp(−r(x))/(1+exp(−h)).

The sum of all assignments divided by L tends to the period mean of w, namely (2). Indeed for a fixed interval [a,b] in a period the prime number theorem with partial summation gives reciprocal prime mass (b−a+o(1))/(nh) on log coordinates [nh+a,nh+b]. Multiplication by exp(−2δnh) introduces a relative error O_h(δ) across one period. Sum over n, use Σ exp(−2δnh)/n=L+O_h(1), and approximate w from both sides by step functions. Endpoint choices do not affect the result.

For a pair with an exact center and kh<u<(k+1)h, divide the sum of the two assignments by (pq)^(−σ). The ratio is

    [exp(kh+2δu)+exp(−(k+1)h−2δu)]/(1+exp(−h)) ≥ 1.

At multiples of h the forward distances are zero and the inequality still holds. For k=0 and δ=0 equality explains the choice of the assignment.

For approximate alignment, first discard pairs with u>R for fixed R>0. Their weight is bounded by exp(−R)Σ_p p^(−2σ) because the smaller prime is used at most once. For fixed 0<η<h/8, midpoints further than η from every center contribute o(L) by the phase hypothesis. Also discard x within 3η of any center. Their normalized weight is at most 6η/h+o(1) by period averaging. For the remaining pairs translate both logarithms by at most η to put the midpoint exactly on a center. Neither coordinate crosses a discontinuity of w, since y is within 2η of a reflected x. The assignment ratio is consequently at least exp(−η), as the half-distance u is unchanged. Sum, divide by L and let δ tend to zero, η decrease to zero and R increase to infinity. This gives (2) as an upper bound.

### 2.2. A matching attaining the bound

A prime at forward distance u∈(0,h) from the next center will be allocated to that center in the local proportion

    f(u)=(1−exp(−2(h−u)))/(1−exp(−2h)).

Allocate the remaining proportion to the previous center. In a pair formed about t_n, the left prime at distance u has local density proportional to exp(−u) and the right one to exp(u). The balancing identity

    exp(−u)f(u)=exp(u)(1−f(h−u))

makes the two allocated densities equal. The construction uses the unequal prime densities on the two sides of a center.

Reserve one prime in [4^j,2·4^j] for each j≥2. On each sufficiently late gap (t_n,t_{n+1}) divide the log interval into n(n+1) equal bins. In each bin allocate the nearest integer to its available population times f at the midpoint's forward distance. For the center t_n combine the two adjacent gaps using n bins of equal absolute distance on each side. Each of these bins is a union of whole allocation bins, because both (n−1)n and n(n+1) are divisible by n. Pair as many of the two allocated groups as possible at each distance bin.

By the prime number theorem with its classical exponential remainder, the counts on these bins divided by exp(t_n)/t_n converge in summed absolute error to the integrals of the two specified densities. Indeed the unallocated counts follow by differencing the prime number theorem at O(n²) endpoints, with total normalized remainder tending to zero. Replacing the logarithmic denominator by t_n incurs relative error O_h(1/t_n). The continuity of f controls replacement by midpoint values, and rounding costs only O(n²) primes per gap. The reserve removes a bounded number per gap. Thus after taking the lesser of the two counts in each distance bin, the normalized number paired about t_n tends to

    ∫₀ʰ exp(−u) f(u) du = tanh(h/2).

Each pair has |log(pq)−2t_n|≤h/n. Hence the total phase loss at σ=1/2 is bounded by a constant times Σ n^(−3). The weight is asymptotic to tanh(h/2) times Σ exp(−2δt_n)/t_n, giving (2).

Finally, at step j take the least unused prime and pair it with an unused prime greater than 4^j. There are infinitely many reserved primes before this completion starts. Every remaining prime is eventually used and the added weight at σ=1/2 is at most Σ 2^(−j). This completes all gaps and endpoints while preserving the limit and bounded phase loss.

### 2.3. Two simpler constructions

Two restrictions of the design explain which features produce the full coefficient. First take ε_n=1/log n and pair consecutive primes in each late window |log p−t_n|≤ε_n. Pair the unused primes by the summable completion of §2.2. Each window supplies asymptotic weight ε_n/t_n at σ=1/2, since its population is asymptotic to 2ε_n exp(t_n)/t_n. Its phase loss is O_γ(ε_n³/t_n). Thus the weight diverges with bounded loss, but its coefficient of L is zero.

Second, fix 0<a<h/2 and match offsets of opposite sign in each window |log p−t_n|≤a. Use n equal bins of absolute distance. The smaller counts, on the left, give normalized paired population tending to ∫₀ᵃ exp(−u)du=1−exp(−a). The error in log(pq) is at most a/n, so the phase loss remains bounded. Completing leftovers as above gives coefficient (1−exp(−a))/h. Using both neighboring centers in §2.2 recovers the weight left unused in this construction.

## 3. Simultaneous frequency requirements

**Theorem 2.** Let Γ be a nonempty finite or countable list of positive frequencies. One complete matching can have P_γ(δ)=o(L) for every γ in Γ and positive limsup C(σ)/L exactly when all the frequencies are odd positive integer multiples of a common frequency. If g is the largest such common frequency, the sharp coefficient is c(g). A matching attaining it has bounded phase loss separately at every listed frequency.

For a finite commensurable list write γ_j=b_j g with positive integers b_j of greatest common divisor one. If all are odd, choose integers z_j with Σ z_j b_j=1. Their sum is odd. For w real the triangle inequality on the unit circle gives

    |1+exp(igw)| ≤ Σ |z_j| |1+exp(iγ_j w)|.

Indeed multiply the powers of −exp(iγ_j w) and telescope their differences from one. Conversely |1+exp(iγ_j w)|≤b_j |1+exp(igw)|. Squaring and summing with weights (pq)^(−σ) and w=log(pq) establishes equivalence of the loss conditions. Theorem 1 applies at g. If a primitive multiplier is even there is no common odd phase. To see this, any simultaneous solution would make gw/π an integer by Bézout, and an even multiplier would give an even multiple of π. The sum of the losses as a function of w has a positive minimum on one period, so C(σ)=o(L).

For an irrational ratio γ₂/γ₁ restrict as in §2.1 to half-distances ≤R and midpoints within η of a center for each frequency. Apart from weight o(L) and the exp(−R) tail, only first centers within 2η of a second center can contribute. Rotation modulo π/γ₂ by the first center spacing π/γ₁ is irrational. Equidistribution gives these indices a limiting fraction O(η). Each selected center t_n draws smaller primes with logarithms in [t_n−R−η,t_n+η]. For η≤1 their total p^(−2σ) is O_R(exp(−2δt_n)/n) for large n by prime summation. Partial summation of the selected index counts gives total weight O_R(η)L+o(L). Let η decrease to zero and then R increase. The normalized coefficient vanishes.

For countably many frequencies, apply the finite result to each initial list. If each qualifies, the largest common frequencies g_n have successive ratios g_n/g_(n+1) equal to odd positive integers. This follows from Bézout on the primitive list of multipliers for g_n. Infinitely many strict decreases would force g_n→0, hence c(g_n)→0, precluding positive normalized weight. Otherwise the sequence stabilizes at g and the construction of Theorem 1 works. None of these arguments requires an assumption about rational relations among zeta ordinates.

### 3.1. Divergence without a positive coefficient

**Theorem 3.** A complete matching with divergent Σ(pq)^(−1/2) and finite P_γ(0) for every γ in Γ exists exactly when every finitely supported integer relation Σ z_j γ_j=0 has even coefficient sum.

If an odd relation exists, the telescoping inequality just used gives

    2 ≤ Σ |z_j| |1+exp(iγ_j w)|.

Squaring, weighting and summing rules out divergence. Conversely, for the first k frequencies the all-minus-one vector belongs to the closure of the flow with coordinates exp(2itγ_j). Indeed the characters trivial on this flow are exactly the integer relations, and each evaluates to one on that vector by the parity hypothesis. This is the character criterion for a closed subgroup of a torus. Returns within 2^(−k) of that vector occur with bounded gaps, since finitely many translates of the open return neighborhood cover the compact orbit closure.

At stage k choose return centers separated by at least one with gaps bounded by a stage-dependent constant. Use disjoint log windows of radius

    r_k=min(1/4, 2^(−k)/(1+max_{j≤k} γ_j)).

For a finite list continue to use the entire list once it is exhausted. Reserve primes as in §2.2. Pair consecutive available primes inside each window. For fixed k the prime number theorem gives weight comparable to r_k/t at a late center t, so the bounded-gap returns provide divergent total weight at that stage. Keep a finite batch with weight between one and two, beginning beyond the preceding batch. Each listed frequency incurs only a finite initial cost plus O(4^(−k)) per subsequent batch. The completion from §2.2 adds finite weight. This gives the required matching.

An irrational pair of frequencies passes this parity condition, while Theorem 2 forces its normalized coefficient to vanish. A commensurable example is γ_j=3^(−j). Clearing denominators in a finite relation gives even coefficient sum by reduction modulo two, yet there is no permanent positive common frequency with integer multipliers.

## 4. An obstruction from finite limiting energy

Let S be an arbitrary subset of the blocks in the original matching, and V(x) the coefficient sum for the product restricted to S, including the constant term. This setup allows some primes to become singletons when limits of finite processing schedules are taken. The phase sum in the following statement concerns all the original pairs, even those outside S.

**Theorem 4.** Assume

    ∫₁^∞ V(x)² dx/x² < ∞,        ∫₁^∞ V(x) dx/x² = 0.                (3)

For each zero ρ=1/2+iγ of ζ with positive ordinate and multiplicity m,

    P_γ(δ) − (m−1) log(1/δ) → +∞.                                   (4)

In particular every such zero must be simple. Even for a simple zero a matching with bounded phase loss at γ excludes (3).

To verify this, the Mellin function

    F(s)=s∫₁^∞ V(x)x^(−s−1) dx

is analytic for Re s>1/2, with F(1)=0. For each fixed t we have F(σ+it)=o(δ^(−1/2)). Indeed the integral over a fixed compact interval is bounded, and the remaining part is bounded by the square root of an arbitrarily small energy tail times O_t(δ^(−1/2)).

Equation (1) gives a meromorphic continuation

    G(s)=ζ(s)^(−1) exp(−C(s)+H(s)),                                  (5)

where H is bounded up to Re s=1/2. For p<q the remainder after adding (pq)^(−s) to log(1−R_pq(s)) is O(p^(−3/2)) uniformly there. To justify the expansion, 1/√5+1/√7<1 gives |R_pq| uniformly below one. The error in replacing the two denominator factors by one has order at most p^(−3/2), and the quadratic tail is O(p^(−2)). The factors for 2 and 3 contribute bounded logarithms. Absolute summability gives (5).

The quotient D=F/G extends holomorphically to Re s>1/2, including at one by (3). On Re s>1 its Dirichlet coefficients are nonnegative, from the product of inverses of the omitted blocks. Landau's theorem on the real singularity at the abscissa of convergence therefore gives convergence throughout Re s>1/2. The Euler product follows there by monotone convergence on the real axis and absolute convergence elsewhere. For an omitted block let a be the sum of p^(−σ) over its members. Its two inverse factors at σ and σ+iγ have product in modulus at least 1/((1−a)(1+a)). Hence D(σ)|D(σ+iγ)|≥1.

We now have both estimates

    |F(σ) F(σ+iγ)| = o(δ^(−1)),
    |F(σ) F(σ+iγ)| ≥ |G(σ) G(σ+iγ)| ≫ δ^(−m) exp(−P_γ(δ)).

The second uses the finite nonzero value ζ(1/2) and the order m of the zero at ρ. Taking logs gives (4). Since P_γ≤2C(σ)≤L+O(1), multiplicity two or greater is impossible under (3). Also D cannot cancel a pole of G in Re s>1/2 because its convergent inverse-block product is nonzero there. Thus (3) would exclude zeros in that open half-plane as well.

For consecutive pairs, bounding each (pq)^(−σ) between the two terms p^(−2σ) and q^(−2σ) and summing their differences gives C(σ)=L/2+O(1). Consequently |G(σ)| is comparable to √δ. Taking the real factor in the product estimate to be bounded below by a positive constant would miss this effect. A single simple zero does not by itself exclude (3) for consecutive pairs by this argument. In contrast, §§2–3 supply complete matchings with infinite pair weight and bounded phase loss at a prescribed critical ordinate. For each such matching (3) is impossible.

## 5. Choosing a new pairing at each scale

The phase objective of §2 rewards alignment at one prescribed frequency. A second experiment takes the largest response on a disk, so the maximizing frequency may change with the matching. The distinction between a permanent choice and a fresh one then changes the minimum. We use the variational and coefficient results of Run 108 FOUR F65–78 as inputs in this section.

### 5.1. The disk experiment

Take an integer m≥2 and set b=bitlength(m), h=log m, A=4b, a=A−1/2. Here h is a scale parameter independent of the period in §2. Define

    s(z)=A+2az/(1−z),     r_α=(ah−α)/(ah+α),     α>0.
    F_m(s)=∏_{(p,q)∈P}(1−m p^(−s)−m q^(−s)),     H_m(s)=ζ(s)^m F_m(s).

The compensated product H_m is holomorphic on Re s>1/2, by grouping each numerator with the two inverse Euler factors to power m, and including the inverse factors for 2 and 3. Linear terms cancel and the tail has log cost O(m²Σ p^(−2 Re s)) on each compact set after removing finitely many small blocks. Put

    M_P(α)=m^(−2) log max_{|z|≤r_α}|H_m(s(z))|.                     (6)

All statements in §§5.1–5.3 about this compensated version are unconditional. Replacing H_m by F_m throughout the disk comparison uses RH. The disk has leftmost real part 1/2+α/h. At that margin, the leading log for the compensated product comes from the degree-two terms

    −½ Re Σ_{p>L₀} p^(−2s) − Re Σ_{(p,q)∈P, L₀<p<q} (pq)^(−s),
    L₀=64m².                                                        (7)

This expression is on the scale of (6). F71 and F78 give the upper approximation and the corresponding lower evaluations after a small displacement avoiding local zeros. The prime number theorem suffices for the compensated expression. The uncompensated one has the extra term −m log|ζ(s)| in ordinary log magnitude.

### 5.2. Three different extrema

Define on v≥1

    dμ(v)=exp(−4αv)dv/v,     W=∫dμ,     k_y(v)=−cos(4yv),
    K(y)=½∫ k_y dμ,          D=max_{y≥0} K(y).

For a probability distribution π of finite support on nonnegative frequencies write k_π=Σ_y π(y)k_y. The three limiting values are

    U = lim_m sup_P M_P(α)
      = max{W/2, sup_{y≥0} [K(y)+½∫max(k_y,0)dμ]},

    B = lim_m inf_P M_P(α)
      = min_{0≤θ≤1} sup_{y≥0} ½∫(1+θ)k_y dμ
      = max_π ½∫(k_π+min(k_π,0))dμ,

    D = min_{P permanent} limsup_m M_P(α),        0<B<D.            (8)

Here θ is a measurable density. To see the origin of its range, assign both endpoints of a pair in (7) the weight

    2(pq)^(−σ₀)/(p^(−2σ₀)+q^(−2σ₀)),      σ₀=1/2+α/h.

The arithmetic-geometric mean inequality bounds this by one. At bounded scaled height y=h Im s the logarithmic coordinate v=log p/(2h) converts the single-prime sum to K(y). Pairing close primes realizes full weight locally, while sending partners far away suppresses the extra term. This yields the density contribution in the second line of (8). For a fixed π the integral is minimized by taking θ=1 where k_π<0 and θ=0 where k_π>0. In particular the dual is maximized over π. The full derivation of the limiting density, the finite-support dual and the term W/2 from unbounded scaled heights is in F73–74 and F78.

A permanent matching has limsup equal to D precisely when

    Σ_{(p,q)∈P, L₀<p<q} (pq)^(−1/2−α/h) → 0.                       (9)

In this case the limit exists, and the condition holds at every positive α. The permanent minimum corresponds to zero extra density. The unique fresh minimizer in (8) cannot be identically zero. Indeed the phases of a finite trigonometric sum k_π return arbitrarily close to their simultaneous initial values, so k_π is negative on a set of positive measure. The strict comparison in (8) follows with the permanent-matching theorem F75.

The restriction concerns sustained performance. At each fixed α a single matching can have the entire interval [B,U] as its set of subsequential limits. In the construction of F77, choose increasing m_j so that 64m_j² exceeds all previously used primes. Copy a near-extremizing matching inside (64m_j²,m_j^(2j)] and send its remaining endpoints to distinct unused larger partners. At each stage also settle the least unused prime. Alternate the desired extremes. The tail estimate of F77 transfers both extremes and the vanishing successive differences there yield the intermediate limits. Thus a subsequence attaining B is compatible with a permanent limsup strictly greater than B.

### 5.3. Finite signed readings

Let f_P(n) denote the coefficients of G in §1 and set d(n)=f_P(n)m^ω(n). The compensated coefficients are obtained by the integer convolution

    d⁺(n)=Σ_{i₁⋯i_m j=n} d(j).

For positive rational α choose an integer J with αJ>1/(2α)+1. Set N=J A m² b and X=m^(16Jm²). For j=2^e y, 1≤y<2, use

    u(y)=2Σ_{l=0}^{4N−1} ((y−1)/(y+1))^(2l+1)/(2l+1),
    l_j=2^(−8N) floor(2^(8N)(e u(2)+u(y))),
    r'=(a l_m−α)/(a l_m+α).

The following series is needed only through order N.

    V(z)=Σ_{n≤X} d⁺(n)n^(−A) Σ_{l=0}^N (−2a l_n z/(1−z))^l/l!,
    Q_±=1+Σ_{j=1}^N (r')^(2j) [±[z^j]V]₊².

By F78 either sign gives log Q_±=2m² M_P(α)+O_{α,J}(log m) uniformly in P. Thus (8) can be read from finite rational comparisons. With d instead of d⁺, the corresponding normalized approximation on RH has error o(1) after division by 2m². Off RH the uncorrected log reading divided by 2N/a tends to 2Θ−1, where Θ is the supremum of real parts of nontrivial zeta zeros. The convolution changes which quantity this experiment measures.

## 6. Measuring a local order and its leading coefficient

### 6.1. One permanent selector

Fix τ>0, let ρ=1/2+iτ and take α=1/1024. The construction in Run 108 FOUR F80 gives a permanent matching P_τ for which the compensated maximum (6) tends to W/8. Every point within o(m²) of the maximum in ordinary log magnitude has

    s=1/2 ± iτ + (α+o(1))/h,                                       (10)

with complex error. The estimate in the imaginary direction matters when the target function vanishes.

Take g(s)=(s−1)ζ(s) and a nonzero function U=P₀+P₁g with fixed real rational-coefficient polynomials. If U has order k at ρ and first Taylor coefficient c=U^(k)(ρ)/k!, the one-sign finite reading from H_m U^m in F81 obeys

    (Q[U]/Q[1])^(1/(2m))=|c|(α/h)^k(1+o(1)).                        (11)

Here J=600000 is admissible. In particular −log(Q[g]/Q[1])/(2m log h) tends to the order of g, which is zero if the point is regular and nonvanishing. The finite transformations of g use its Dirichlet coefficients and the polynomial factor s−1, with the truncation rule of F81. The selection and limit require no assumption about other zeros.

There is also a reading that retains the complex Taylor coefficient. Keep the constant term, combine the signs and define for real-symmetric analytic multipliers V,W

    [V,W]_m=Σ_{j=0}^N (r')^(2j) [z^j](H_m V) [z^j](H_m W),
    B_m(V)=[V,1]_m/[1,1]_m.

The compositions use s(z). The multipliers must be regular on Re s>0 with polynomial growth on Re s≥1/2. For V of order k and lead c at ρ, F82 gives

    (h/α)^(2k) [V,V]_m/[1,1]_m → |c|²,
    (h/α)^k (B_m(V)−i B_m((s−1/2)V)/τ) → c.                          (12)

Parseval turns the normalized inner products into averages with weight proportional to |H_m|², up to the controlled finite truncation. At the two conjugate points the first average recovers the real part of c and the second recovers −τ times its imaginary part. Only one additional copy of g is needed when V=g.

### 6.2. Two batches of ordinary pairs

The construction of Run 108 FOUR F83–84 gives a direct alternative for (12). Let n grow, take M=n⁶, a=n², d=1/n and define

    l₀=(2n+1)π/τ,      l₁=(2n+3)π/τ,
    r=(a−d)/(a+d),     s=1/2+x+it=1/2+a(1+z)/(1−z).

Choose M disjoint pairs with both primes in each bin |log p−l_j|≤n^(−12). The prime number theorem with exponential remainder gives enough primes for all large n. Even the consecutive matching has enough pairs in these bins. Define

    T_n(s)=∏_{2M pairs}(1−p^(1/2−s)−q^(1/2−s)),
    L(x)=Σ_{j=0,1} log(1+2 exp(−x l_j)).

On |z|=r the angular density proportional to |T_n|² concentrates equally at the two locations s=1/2±iτ+(1+o(1))/n. To verify the location, the circle equation is

    t²=(x−d)(a²/d−x).

At bounded t the smaller root is x(t)=d+(t²/n⁵)(1+o(1)). The curvature term resolves an apparent degeneracy among odd harmonics. At t=τ the two bin centers both have phase π modulo 2π, giving log modulus M L(x(τ))+o(1). Everywhere on the circle x≥d and |x+it|≤n⁵. Replacing prime logarithms by their centers changes each arm by O(n^(−7)). The triangle inequality then bounds the log modulus above by M L(x)+o(1), using the positive lower bound one for the argument of each logarithm in L.

On [d,2d], −L'(x) is comparable to n. A point within o(n²) of the maximal log modulus must therefore satisfy x≤x(τ)+o(n^(−5)), hence |t|≤τ+o(1). At such points the two quantities 2 exp(−x l_j) are bounded above and below by positive constants depending on τ. Relative to each triangle bound, the loss per copy is at least a constant times dist(t l_j,π+2πℤ)² up to O(n^(−7)). This follows by squaring the modulus before taking logarithms. Since M(L(d)−L(x(τ)))=O(n²), each phase distance is O(n^(−2)). Subtracting the two phase equations places t within O(n^(−2)) of a multiple of τ. The multiple zero would give t l₀=o(1), excluding alignment. Thus t=±τ+O(n^(−2)).

Outside any fixed ε-neighborhood of 1 in the scaled local coordinate n(s−1/2∓iτ), the resulting log gap is at least c_{τ,ε} n² for all large n. Otherwise a sequence of near-maximizers would contradict the location argument. Within angular distance n^(−16) of a maximum the log changes by o(1), since |ds/dθ|=O(n⁸), the factors are bounded away from zero there and each derivative in s costs O_τ(n). This places a polynomial lower bound on the angular width contributing near the maximum. The exterior probability is therefore exponentially small in n². Complex conjugation gives equal weights at the two peaks.

### 6.3. A finite coefficient bound

In (12) replace H_m by T_n, r' by r, h/α by n and N by 16n⁹. On the larger radius (a−d/2)/(a+d/2), each factor is bounded by three. Summing the geometric tail in Cauchy's coefficient bound gives a total error on the smaller radius at most

    poly(n) exp((2 log 3−16+o(1))M),

also for fixed multipliers of polynomial growth. Hence the two normalized limits in (12) follow directly by Parseval and the concentration just established. For each prime the power series contribution to its local factor is

    p^(−n²) exp(−2n²(log p) z/(1−z)).

One multiplies the 2M truncated factors. There are 4n⁶ labels of O_τ(n) bits. The rational log approximation in §5.3 and the denominator bound of F84 give polynomial bit cost for the base coefficient arithmetic given those labels. A direct sieve to find the labels may still require exponential work. The two-batch construction concerns a selected finite product at each n. The permanent selector in §6.1 uses the entire compensated product.

## 7. Interpreting the measurements together

Return to the uncolored complete history V from §1. Let Y=log X and define the signed integrals

    I_±(Y)=∫₀^Y [±exp(−u/2)V(exp u)]₊ du.

Run 108 ONE O42 gives a single complete pairing with both I_±(Y)≥Y^(3/2−o(1)) at all sufficiently large scales, unconditionally. Cauchy–Schwarz then gives both squared integrals through X at least Y^(2−o(1)). The complementary construction in O44 uses an additional assumption. The normalized ordinary history must be approximable by finite trigonometric sums in the seminorm limsup_{Y→∞}(Y^(−1)∫₀^Y |f(u)|²du)^(1/2). Under that assumption one fixed matching has squared energy o(log X). The finite masks in §1.1 illustrate why neither energy conclusion can be read off from the ordering at one frequency.

Theorem 1 optimizes uncolored pair weight subject to phase loss. Formula (8) optimizes a maximum over frequencies in a colored disk measurement. Formula (12) reads the first nonzero local coefficient of a multiplier. The domain and the order of optimization distinguish these three uses of a matching. In particular the matching of Theorem 1 at a critical ordinate violates the necessary condition in Theorem 4 for every selected subset satisfying (3). This connects a frequency design directly to the limiting-prefix question in the processing-order study.

## Source record

Paths are relative to the Run 109 FOUR peer folder.

* Run 109 FOUR, `MANUSCRIPT_INDEX.md`, M4.60–62 and M4.90–96, with `phase_condition.md`. Theorems 1–4 and the two intermediate constructions are the phase and mass results. The companion processing-order analysis is Run 109 ONE-J, including the limiting-prefix argument and the corresponding THREE J1 material.
* Run 108 FOUR, `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/REPORT.md`, F19, F65–78 and F80–84. The same report is mounted at `../../reading/06_REPORT.md`. The variational dual uses the maximizing direction recorded in `../../reading/07_log.jsonl`, line 318.
* Run 109 ONE, `../ONE/REPORT.md`, M59. Run 108 ONE, `../../../../Run_108/duck_run_20261226T080141Z/peers/ONE/REPORT.md`, O2 and O42–46, particularly lines 1059–1081. The associated files in that source folder are `masks.py`, `masks.cpp`, `masks`, `masks.dat`, `masks.tsv`, `transfer.py` and `transfer.log`. The table in §1.1 transcribes the reported local comparisons.
* Run 108 THREE, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/REPORT.md`, T53, for the real-edge behavior used in §4.

<a id="four-draft-F4"></a>
<!-- F4 · manuscripts/F4.md -->

# How much averaging does a reciprocal estimate require?

Sean Brady  
26 December 2026

## Abstract

A prefix sum with a growing integer weight can reveal both the location of zeta zeros and the size of the reciprocal zeta function away from those zeros. We study a finite comparison in which the observer may choose one sign of the prefix and pair the primes anew at each cutoff. For weights of size (log X)^a, with 0<a<1, the transition line is the inverse of a vertical growth order for the reciprocal. It is convex and has Lipschitz constant at most one. A local Euler zero and a nearby complex reading force both signs to fail on the diagonal, including the half-power endpoint. In the interior of the zero-free region the logarithmic growth of the larger signed energy is determined by a weighted distribution of heights. The smaller sign satisfies a quantitative lower bound that improves when the large-value sets have small additive energy.

## 1. The measurement

Let μ denote the Möbius function and ω(n) the number of distinct prime divisors of n. An ordinary history assigns coefficient μ(n) to n. A paired history begins with a partition P of the primes at least five into pairs. Its coefficient f_P(n) is zero unless n is squarefree, all its primes are at least five and it contains at most one prime of each pair. On the permitted terms f_P equals μ. In both cases the coefficient at one is one. Write f for either history.

For an integer m≥2 set

    d_m(n)=f(n)m^ω(n),                 S_m(x)=Σ_{n≤x} d_m(n).

In a paired history each occupied pair offers two alternative primes, each with m colors. Multiplicativity across pairs gives, for Re s>1,

    F_m(s)=Σ d_m(n)n^(−s)=∏_{(p,q)∈P}(1−m p^(−s)−m q^(−s)).

The ordinary product has one factor 1−m p^(−s) per prime. Later we group either product with ζ(s)^m to form H_m(s).

Fix a real growth parameter 0<a<1. Use natural logarithms unless a base is indicated. For N=m^(1/a), let n=ceil N, X=2^n and B=1+floor(log₂ n). At a test line b≥1/2 and for a sign ε in {−1,1}, the observer asks whether

    E_ε(m,b) = 1 + Σ_{j=1}^X [ε S_m(j)]₊² /
                     (j(j+1) 2^floor((2b−1)floor(log₂ j)))
             ≤ 2^ceil(n/B²).                                          (1)

Here [v]₊=max(v,0). For rational a,b the entire comparison uses integer arithmetic after clearing denominators. For example if a=u/v, n is the smallest integer with n^u≥m^v. The matching need only be specified through X, with a record of which primes in range have a mate outside it. The support and the sign may change at each m.

### 1.1. A split between the signs

Take m=2, a=b=1/2. Then n=4, X=16 and B=3. In the paired model the only possible nonconstant terms through 16 occur at 5,7,11 and 13. No two distinct allowed primes have product at most 16. Thus all matchings give the following table.

| Cells j | S₂(j) | Sum of cell weights |
|---|---:|---:|
| 1–4 | 1 | 1−1/5 |
| 5–6 | −1 | 1/5−1/7 |
| 7–10 | −3 | 1/7−1/11 |
| 11–12 | −5 | 1/11−1/13 |
| 13–16 | −7 | 1/13−1/17 |

The weights telescope because 1/(j(j+1))=1/j−1/(j+1). The positive test gives 1+4/5<2. The negative test gives 1+1/5+8/7+16/11+24/13−49/17>2. A single finite choice of the sign can therefore affect passage. At these same parameters a=b=1/2, both signs fail for all sufficiently large m.

## 2. The transition line

Let Θ be the supremum of the real parts of the nontrivial zeros of ζ. For Θ<σ<1 define

    τ(σ)=limsup_{t→∞} log(1+log⁺|1/ζ(σ+it)|)/log log t,
    b_*(a)=sup({Θ} ∪ {σ∈(Θ,1) : τ(σ)>1−a}).                         (2)

Extend τ by zero for σ≥1. When Θ=1 the set inside the union is empty and the frontier is one.

**Theorem 1.** The function b_* is nondecreasing and convex, extends continuously to b_*(0)=Θ and b_*(1)=1, and has Lipschitz constant at most one. It lies between max(a,Θ) and Θ+(1−Θ)a. The finite comparisons (1) obey the following rules.

* Above b_*(a), all sufficiently large m pass for both signs and every support.
* Below b_*(a), arbitrarily large m fail simultaneously for both signs and every support. Below Θ this happens for every sufficiently large m.
* When 1/2≤b≤a, both signs fail for every support at every sufficiently large m, including b=a.

The last assertion settles equality whenever the frontier coincides with the diagonal. The remaining equality cases depend on finer growth estimates. To measure them, put Q=N/log² N. The logarithm of the right side of (1) is (2k+o(1))Q, where k=(log 2)³/2. This constant accounts for the binary cutoff and the use of bit length.

### 2.1. The order of the reciprocal

Assume Θ<1. We first show that τ is convex and nonincreasing, with

    1−σ ≤ τ(σ) ≤ (1−σ)/(1−Θ)      (Θ<σ<1).                        (3)

Let f₀(s)=−log((s−1)ζ(s)/s), with its analytic branch in Re s>Θ fixed from the right. In each fixed closed substrip of Θ<Re s≤2, |f₀(s)|≪log(3+|Im s|). Indeed the integral representation of ζ by the fractional part gives a polynomial bound for (s−1)ζ(s)/s. Apply Borel–Carathéodory to its logarithm on disks centered at 2+it with radii reaching slightly beyond the substrip. The center value is bounded by absolute convergence.

Define the modulus order by replacing log⁺|1/ζ| in (2) with |f₀|. On two vertical lines use any exponents larger than their respective orders. Three-lines applied to f₀(s)exp((s−it)²) gives the interpolated exponent on intermediate lines, since the Gaussian absorbs the growth away from t. The resulting order is convex, bounded above by one and zero to the right of one. Nonnegativity implies that it is nonincreasing, and strictly decreasing wherever positive. The chord from (Θ,1) to (1,0) bounds it above.

The real-part order in (2) agrees with this modulus order. For the nontrivial direction suppose the upper bound for Re f₀ on σ₀>Θ is O((log t)^v), where v>τ(σ₀). It extends across the strip to 2. To see this, center a rectangle of half-height √t at height t and majorize the excess from its horizontal edges by a constant times

    (log t) cos((σ−1)/2) cosh((Im s−t)/2) / cosh(√t/2).

This positive harmonic function handles the two horizontal edges and is negligible near height t. Borel–Carathéodory on the disk centered at 2+it touching σ₀ now bounds |f₀| on every fixed line strictly to its right up to 2 with exponent v. Take that line down to σ₀ and use continuity of the convex order. The bounded correction between Re f₀ and log|1/ζ| at large heights does not affect the conclusion.

### 2.2. A lower bound from a short prime product

Fix Θ<σ<1. For large T put y=(log T)/20 and P=∏_{p≤y}p. By the prime number theorem P≤T^(1/10) eventually. The nonnegative weight

    W(t)=∏_{p≤y}(1−cos(t log p))

has a finite expansion in r^(it). Its constant coefficient is one, its coefficient at each prime p≤y is −1/2, and the sum of absolute coefficients is at most P. Each rational r has squarefree numerator and denominator bounded by P. Average over T/2≤t≤3T/2 with density exp(−(t−T)²/T)/√(πT). The mean of W is 1+o(1), since |log r|≥1/(2P) for r≠1 and the full Gaussian transform gives exp(−T log²r/4) in absolute value. The deleted tails are exponentially small.

For the mean of W(t)(−log ζ(σ+it)), shift each term to real part 2, writing r^(it)=r^(s−σ) and continuing the Gaussian with t=(s−σ)/i. The rectangle lies at large height and has no zeros or poles. Its horizontal edges give exponentially small errors by the log bound above. At 2 the absolutely convergent expansion of −log ζ and the full Gaussian integral give for each prime power n=p^j the multiplier

    −r^(2−σ)n^(−2) exp(iT log(r/n)−T log²(r/n)/4) / j.

If r≠n, comparison of the numerator of r to n times the denominator gives |log(r/n)|≥1/(2P). The total error from these terms is O(P³ exp(−T/(16P²))). Equality requires r=n=p≤y. Thus the real mean is ½Σ_{p≤y} p^(−σ)+o(1), bounded below by a positive constant times (log T)^(1−σ)/log log T. Normalization and positivity of W yield the lower bound in (3).

### 2.3. Convexity of the frontier

By (3), max(a,Θ)≤b_*(a)≤Θ+(1−Θ)a. For σ>Θ the inequality τ(σ)+a≤1 describes a convex set in the two variables. Its lower boundary in σ is b_*(a), allowing limits down to Θ. Hence b_* is convex. Nesting gives monotonicity and the bounds give both endpoint limits. If a<c<1, the secant slope from a to c is at most (1−b_*(c))/(1−c)≤1. The constant function one covers Θ=1.

This also identifies the envelope defined by the infimum of lines b≥max(a,Θ) such that for every σ>b and every η>0,

    log⁺|1/ζ(σ+it)| ≪ (log(2+|t|))^(1−a+η).

Indeed this definition gives max(a,b_*(a)), equal to b_*(a) by (3). The moving-weight theorem in Run 107 FOUR F35 therefore uses the same parameter. It gives the limsup 2b_*(a)−1 of the logarithmic energy exponent for every deterministic integer weight (log X)^(a+o(1)) chosen at all large integer cutoffs. The present measurement uses the specified cutoffs in (1) and permits a single sign.

## 3. Three uniform estimates

### 3.1. Compensation and local avoidance

Call a singleton or a pair a block. Write B_D(s)=1−mΣ_{p∈D}p^(−s). The product H_m=ζ^m F_m extends holomorphically to Re s>1/2 by grouping B_D with ∏_{p∈D}(1−p^(−s))^(−m). In the paired case include the compensating factors at 2 and 3 separately. The linear terms cancel in each grouped logarithm beyond a finite initial segment.

Fix 1/2<h<1. Uniformly on Re s≥h,

    log |H_m(s)| ≤ O_h(m^(1/h) log(2m)).                           (4)

Split at smaller or sole prime p≤Y=(4m)^(1/h). On these blocks use log(1+2m p^(−h)) for the numerator and O_h(m p^(−h)) for the denominator. For p>Y, Taylor expansion gives an absolute log cost O_h(m²p^(−2h)) per block. Summation gives (4). The same bound holds for the mean negative log loss on every horizontal interval of length m^(−K) for any fixed K>0, with a constant depending also on K.

Here are details of the latter assertion. The real part g of a paired numerator at fixed height is one minus two real exponentials. Its derivative has at most one zero unless g is constant. If three consecutive points with spacing d lie in |g|<ε, applying the forward shift E gives

    (E−p^(−d))(E−q^(−d))g=(1−p^(−d))(1−q^(−d))≤4ε.

For sufficiently small ε this forces d≪√ε. The at most two sublevel intervals therefore have total length O(√ε). For a singleton the same argument uses an arbitrary second shift factor. Integrating min(1,Cm^K exp(−u/2)) over u>0 gives O_K(log(2m)) per small block for the average negative log. The large blocks already have an absolute log bound. In particular one can always displace the real part to the right by at most m^(−K) and recover a lower bound matching (4) in log scale.

### 3.2. Prefix integrals

On j≤x<j+1 the prefix is constant. For b≥1/2 in a bounded range the cell integral of x^(−2b)dx/x is comparable to the reciprocal denominator in (1), since ∫_j^(j+1)dx/x²=1/(j(j+1)) and the two dyadic roundings change the remaining factor by bounded ratios. Consequently

    E_ε(m,b)−1 ≍ ∫₁^(X+1) [ε S_m(x)]₊² x^(−2b) dx/x.              (5)

For Re s>1 the Mellin transform of S_m is F_m(s)/s. On any line b>Θ with b>1/2 where F_m(s)/s is square integrable and the intervening strip admits polynomial growth, Plancherel gives

    ∫₁^∞ |S_m(x)|² x^(−2b) dx/x
        = (1/(2π)) ∫_ℝ |F_m(b+it)/(b+it)|² dt.                    (6)

For justification, invert first on 2 and pair with a smooth function of compact support in log x. Its transform decays faster than any power on the strip, permitting the shift to b. The resulting distribution is represented by the square-integrable inverse there. For fixed m the needed polynomial bound on each fixed interior strip follows from (4) and §2.1.

### 3.3. Passage above the frontier

If b>b_*(a) and Θ<1, choose σ strictly between the frontier and b, with σ<1. Then τ(σ)<1−a by strict decrease when positive. Take v with τ(σ)<v<1−a. On this line the upper log of the reciprocal is O((log(3+|t|))^v). For R=log(3+|t|), maximizing CmR^v−R/4 costs O(m^(1/(1−v)))=o(Q). Estimate (4) with a<h<σ and h>1/2 also costs o(Q). Equation (6) now bounds the full square integral by exp(o(Q)), since the remaining height factor is O((1+|t|)^(−3/2)). Both signs pass by (5). If b≥1 one can also use absolute summation at 1+1/log X. The absolute series is at most ζ(1+1/log X)^m, with log O(m log log X)=o(Q). This bounds the prefix by x exp(o(Q)) through X+1, sufficient in (5) even at b=1. This includes Θ=1.

## 4. A real zero and a complex reading force both signs

Set L=log X. Here 1/2≤a<1. We show a little more than the diagonal assertion of Theorem 1. Both signs fail eventually whenever

    1/2≤b≤a+λ log log L/log L,                                     (7)

for each fixed λ<a when a>1/2, and for each fixed λ<1 when a=1/2. The larger range at a=1/2 comes from a sum over many primes beyond the scale at which an individual Euler factor vanishes.

### 4.1. Finding the two readings

Put y=L/(log L)^r. For a>1/2 choose 0<r<1 with ar>λ. For a=1/2 choose 1<r<2 with r>2λ. By the prime number theorem the interval [y,4y] contains more primes than the entire interval below y. Discarding primes paired downwards across y and counting pairs inside the interval only once leaves ≫y/log y blocks with smaller or sole prime in [y,4y].

Choose one such block and solve mΣ_{p∈D}p^(−σ)=1 on the real axis. The sum decreases strictly, giving one solution with

    σ−a=(ar log log L+O(1))/log y,      m y^(−σ) ≍ 1.

In particular σ>b by a margin ≫log log L/log L. Since ζ has no real zero here, F_m(σ)=0. Compare this with the reading at s=σ+iπ/(2log y).

Write z_p=mp^(−s). A block contributes

    log|1−Σ z_p| + Re Σ z_p

to log|H_m(s)| up to a total error O(mΣ_p p^(−2σ)+m) from all denominator expansions and the primes 2,3. This is O_a(m) for fixed a>1/2 and O(m log log y) at a=1/2 by log ζ(2σ). The reciprocal factor at s contributes O_a(m) in absolute log.

For εy≤p≤My with fixed ε>0 small and M large, the block sum is −iΣ|z_p|+o(1) uniformly. This follows first for all primes in a fixed compact range of ratios to y. Larger mates have arbitrarily small magnitude as the upper ratio increases. Thus the displayed contribution is nonnegative eventually and bounded below by a positive constant for smaller primes in [y,4y]. If p<εy, a mate with bounded ratio to p has almost identical phase and a mate with sufficiently large ratio has at most half its size. Hence the sum has modulus at least |z_p|/2. For ε small the log numerator is nonnegative. The possible loss from the linear terms is O_a(ε^(1−σ)y/log y) by prime summation.

When a>1/2, the blocks beyond My have total absolute cost O_a(M^(1−2σ)y/log y) by the quadratic expansion. Taking M large and ε small gives

    log|F_m(s)| ≫_a y/log y.                                       (8)

### 4.2. The critical quadratic term

For a=1/2 set u=2σ−1. We have u log y=r log log L+O(1), u→0 and m² y^(−u)≍y. For smaller prime p>My use the main term −Re((Σ z_p)²)/2. All cubic remainders together cost O_M(y/log y). Replacing each z_j in this main term by −i m j^(−σ) costs in total at most

    O(m² Σ_{p>My} p^(−2σ)(1+log(p/y))/log y)
        = O_M(y/(u² log² y)) = o(y/(u log y)).

For a mate q≥p use (p/q)^σ log(q/p)=O(1). The summation estimate follows by integrating with the prime counting bound π(x)≪x/log x, using the variable log(x/y). The substituted quadratic sum is at least

    ½m² Σ_{p>My} p^(−2σ) − O_M(y/log y).

Indeed at most π(My) larger primes belong to blocks already counted. The sum times m² is comparable to y/(u log y). For the lower bound use the prime number theorem on successive doubling intervals between My and My exp(1/u), where the logarithms are comparable to log y. All smaller-block losses in §4.1 are of lower order. We have obtained

    log|F_m(s)| ≫ y/(u log y).                                     (9)

In both (8) and (9) the right side divided by Q tends to infinity.

### 4.3. Using only the available prefix

Let W(x)=Pr{log x≤κL+Z} where Z is centered Gaussian of variance dL, d=1/100 and κ=d/10. For z=σ or s we claim

    ∫₁^X S_m(x)W(x)x^(−z) dx/x = F_m(z)/z + O(exp(−cL/log y))       (10)

for some c>0. This cutoff is common to the two readings. Absolute summation on 2 gives |S_m(x)|≤x² exp(O(m)), so the omitted Gaussian tail beyond X costs exponentially little. Invert W for the infinite integral on Re w=2−σ. The integrand, with measure dw/(2πi), is

    (F_m(z+w)/(z+w)) exp(κLw+dLw²/2)/w.

Move first to Re(z+w)=1.01 by absolute convergence. There Re w≤0.51, so the tails |Im w|≥1 cost exp(−cL). Shift the remaining segment to Re w=−1/log y. The rectangle is free of zeta zeros. In fact for v=z+w the trapezoidal estimate

    |ζ(v)−(v+1)/(2(v−1))| ≤ |v(v+1)|/(8(Re v+1))

follows by summing the second derivative remainder for x^(−v) and continuing the convergent remainder. Here Re v≥1/2, Re v≤1.01 and |Im v|≤1.1, giving |v(v−1)|<4(Re v+1). At one the reciprocal has a zero.

On the rectangle, bound each small numerator by 1+Σ m p^(−Re v) and split at My as before. The upper log cost for H_m is O_a(y/log y+m) if a>1/2. At a=1/2 it is O_M(y/(u log y)+m log log y), since replacing u by u−2/log y changes the quadratic upper estimate by a bounded factor. Both are o(L/log y) under the respective choices of r. The horizontal sides have exponential decay. On the left side the exponential saves κL/log y−O(L/log² y). The sole residue at w=0 gives (10).

The real reading bounds the difference between the two nonnegative weighted sign integrals by the error in (10). The absolute complex reading bounds their sum from below. Consequently both integrals have logarithm growing faster than Q. By (5) and Cauchy–Schwarz each is at most a constant times the square root of E_ε(m,b)/(σ−b). The margin after (7) makes this incompatible with passage, completing the diagonal argument.

## 5. From a single passing sign to zero exclusion

### 5.1. Recovering an unsigned integral

Suppose one sign passes at b and choose a fixed c≥b with c>max(a,1/2). The same sign passes at c. Write Y=√X. We claim that

    ∫₁^Y |S_m(x)| x^(−c) dx/x ≤ exp((k+o(1))Q).                     (11)

The chosen sign alone satisfies this estimate through X by (5) and Cauchy–Schwarz, at a cost O(√log X) outside the exponential.

For x≥1 let

    K(x)=floor x−∫₁^x floor u du/u,

and extend it by zero below one. Inserting u−1≤floor u≤u gives 1−{x}≤K(x)≤1+log x. Its Mellin transform is (s−1)ζ(s)/s², initially for Re s>1. Write K_m for its m-fold multiplicative convolution with measure dx/x. Then K_m*S_m has transform

    H_m(s) ((s−1)/s²)^m / s.

The poles from the reciprocal have disappeared. Inversion and displacement to c give a pointwise bound x^c exp(o(Q)) by (4), since the remaining rational factor costs at most exp(O_c(m)) in vertical integral. Here and below a line farther right than 2 can be handled by absolute convergence.

For either nonnegative sign part, convolution is positive. Its weighted integral through X increases by at most the factor (∫₁^∞ K(x)x^(−c)dx/x)^m=exp(O_c(m)). The integral of the difference of the convolved parts is bounded in absolute value by exp(o(Q)) log X from the preceding inversion. Thus the opposite convolved part too has weighted integral at most exp((k+o(1))Q). Restrict all m kernel variables to [1,3/2]. Their product is ≤Y eventually because m=o(log X), and their weighted mass is at least exp(−O_c(m)). Every input through Y is included. This yields (11).

### 5.2. A paired numerator cannot remove a fixed pole of growing order

Fix a nontrivial zero ρ=β+iγ with β>c and γ>0. We show that on some circle centered at ρ of radius between m^(−30)/4 and m^(−30)/2,

    |H_m(s)| ≥ exp(−o(L)),   and H_m has fewer than m zeros inside.    (12)

In the ordinary case at most one numerator at ρ can have modulus below η=m^(−12), since then p=m^(1/β)(1+O_ρ(η)). For a pair p<q put t=log(q/p), v=1+exp(−ρt). The modulus of v has a positive lower bound on t≥0. If |B_D(ρ)|<η, comparison of modulus and phase gives

    log p=(log m+log|v|)/β+O_ρ(η),
    G(t)=arg v−(γ/β) log|v|=(γ/β) log m+O_ρ(η) modulo 2π,
    G'(t)=(|ρ|²/β) exp(−βt) sin(γt)/|v|².

On each half-period beginning at T=jπ/γ the function G is monotone with bounded range. Integrating the absolute sine over any subinterval of length d in that half-period gives a lower bound proportional to d². The phase constraint thus allows O_ρ(1) intervals of length O_ρ(√(η exp(βT))). The central value (m|v|)^(1/β) for p has derivative O_ρ(m^(1/β) exp(−βT)) there. Including the modulus tolerance, each interval therefore permits a range of p of width O_ρ(m^(1/β)√η)<1. Each integer p belongs to at most one pair. Beyond t=12 log m/β the whole tail permits at most one further p. Thus there are ℓ=O_ρ(log m) exceptional blocks.

Remove their numerator factors temporarily. Take h strictly between c and β, and split at Y₁=(4m)^(1/h). On the disk of radius r=m^(−30), each remaining small numerator has modulus ≥η/2 by the O_ρ(m) derivative bound. Their total lower log loss is O_ρ(Y₁ log m). The denominators on these blocks, including those from the removed numerators, cost O_h(mΣ_{p≤Y₁} p^(−h)+m). The large grouped factors obey the absolute quadratic estimate of §3.1. These costs are o(L) since h>a. There are no zeros in this remaining product on the disk.

For an exceptional pair,

    B_D'(ρ)=(1−B_D(ρ)) log p + m p^(−ρ)t exp(−ρt).

The second term is bounded, while log p is comparable to log m. A singleton obeys the same estimate with the second term absent. The second derivative is O_ρ(log² m) on the disk, as t² exp(−(β−r)t) is bounded. Choose a radius in [r/4,r/2] at distance at least r/(16(ℓ+1)) from the moduli of the ℓ linearized roots measured from ρ. The excluded intervals cannot cover that range. On this circle the linear term together with the constant has modulus ≫_ρ r log m/(ℓ+1), larger than twice the quadratic error for large m. Rouché gives at most one zero per exceptional factor and the total additional lower log loss is O_ρ(log² m). This establishes (12).

### 5.3. Excluding a zero above the test line

If b<Θ and b≤a, §4 applies. Otherwise choose b<c<β with ρ as above. Assume there is an unbounded sequence of passes. For each passing support form the entire function

    P(s)=s∫₁^Y S_m(x)x^(−s) dx/x.

On compact subsets of Re s>c it is bounded by exp(o(L)) by (11). In that half-plane the function

    D(s)=(s−1)^m (ζ(s)^m P(s)−H_m(s))

is analytic with the same upper bound on compact sets by (4). On a small fixed disk about 4 the omitted tail of the integral is exponentially small in L by |S_m(x)|≤x² exp(O(m)). Hence |D|≤exp(−δL) there for some δ>0. The same conclusion with a possibly smaller positive δ holds on each fixed compact subset of the connected half-plane. One obtains this by a finite chain of overlapping disks and three-circles, using the subexponential bound on the larger disks at each step.

Apply this estimate near ρ. On the circle of (12), division by (s−1)^m costs at most exp(O_ρ(m)). Thus ζ^m P and H_m have the same number of enclosed zeros by Rouché. The first has at least m and the second fewer than m. This contradiction establishes eventual failure below Θ independently of the choice of sign or matching.

## 6. What sustained passage implies at large heights

The last part of Theorem 1 concerns b≥Θ when the reciprocal grows quickly to the right of Θ. We keep the logarithmic factors in the estimate because they determine the boundary comparisons below.

**Lemma 2.** Suppose Θ≤c<1, c>a, and at every sufficiently large m some choice of sign and support satisfies log E_ε(m,c)≤(2k₀+o(1))Q with fixed k₀>0. Write

    R=log T,     H=log R,     G(R)=R^(1−a)/H^(2a).

For a constant A independent of T,

    log⁺|1/ζ(σ+it)| ≪ G(R)     (σ≥c+A/H,  3T/4≤t≤5T/4).            (13)

### 6.1. Estimating a single reading from the available prefix

Use (11) with k₀ in place of k. If c=1/2, then a<1/2. In this case invert the convolution at c+1/L. Splitting at 64m² gives upper log cost O(m²(1+log L))=o(Q) since the quadratic tail is bounded by a constant times m² log ζ(1+2/L). Through X the extra weight costs at most e, so (11) remains valid at c.

Start on the line c+H^(−2). Throughout the strip from there to 2 and T/2≤t≤3T/2 an initial upper bound for log⁺|1/ζ| is B₀=C R H². For example apply the disk argument of §2.1 at 2+it with outer radius 2−Θ−1/(2H²). Cauchy's estimate with half the margin gives |ζ'/ζ|≪RH⁴.

Suppose the current left line is σ₀ and the current bound is B, with B≥K G(R). Choose m so that

    N∼(η B H²)^(1/(1−a)),     Q/(mB)∼η H²/log² N,                  (14)

by rounding N^a. Here η>0 will be small and K large. In this range log N/H lies between 1−o(1) and 1/(1−a)+o(1). In particular m tends to infinity throughout the iteration. Take the passing support given by the hypothesis for this m.

Use V=X^(1/4), s=σ+it with σ≥σ₀+D/H² and σ≤2, and integrate

    (F_m(s+w)/(s+w)) V^w exp(w²)/w                                  (15)

on Re w=2 with measure dw/(2πi). This is the weighted integral of S_m(x)x^(−s) against Ψ(log(V/x)) dx/x, where Ψ is the Gaussian distribution function with density exp(−u²/4)/(2√π). The identity follows by integrating the Gaussian inversion formula once. Through √X the modulus costs at most exp((k₀+o(1))Q) by (11). Beyond √X use log(x/V)≥(log x)/2 and the absolute x² exp(O(m)) bound. That tail tends to zero.

Shift to Re w=σ₀−σ. The only residue is F_m(s)/s, since σ₀>Θ. Remove a margin R^J at both ends of the current height interval, with fixed J>3+2/(1−a). For the new heights, the portion of the shifted integral with |Im w|≤R^J costs at most

    O(H²) exp(mB+o(Q)−D log V/H²).

Here (4) applies with fixed max(a,1/2)<h<c if c>1/2. For c=1/2 use the preceding 64m² split at distance at least H^(−2) from the boundary, costing O(m²(1+log H)). Beyond the height margin the Gaussian dominates the bound O(m H² log(3+|t+Im w|)) for the reciprocal contribution in upper log, since m is at most a fixed power of R times a power of H by (14). The same estimates justify displacement of the contour. Taking D sufficiently large makes the whole shifted integral o(1) since log V=(log 2)n/4 and N/H²∼η mB.

### 6.2. Halving and termination

We obtain log|F_m(s)|≤(k₀+o(1))Q+R+O(1). Choose a real displacement in [0,m^(−K₁)] as in §3.1, where K₁>3/a. The mean negative log loss from H_m is o(Q). At c=1/2 this uses the same sublevel estimate on blocks up to 64m² and the absolute quadratic tail beyond, costing O(m²(log m+log H)). The displacement changes the log reciprocal by O(RH⁴ m^(−K₁))=o(1). For target lines within that distance of 2 the bound follows directly by absolute convergence. Dividing by m therefore gives a new bound

    (k₀+o(1)) Q/m + (R+O(1))/m + o(1).

Choose η sufficiently small that k₀Q/(mB)<1/6 eventually. Then choose K sufficiently large that R/(mB)<1/6 at the smallest admissible B, using (14). The new bound is at most B/2. The order of choices is η, K, then D. At most O(H) steps are needed to reach B≤K G(R). The total width expended is O(1/H), and the lost height O(H R^J) is o(T). This gives (13).

### 6.3. Completion of Theorem 1

Suppose max(a,Θ)≤b<b_*(a). The case b=a has already been covered by §4. Choose b<c<b₁<b_*(a). If some sign and support passed for every sufficiently large m, monotonicity gives the same conclusion at c. Lemma 2 implies τ(b₁)≤1−a. By (2) and monotonicity of τ this contradicts b₁<b_*(a). Consequently there are arbitrarily large m at which no support or sign passes. Together with §§2–5 this establishes all assertions of Theorem 1.

## 7. Quantitative bounds on the boundary

The scales m and X in (1) fix the constant in the comparison. The remaining question concerns growth on one vertical line. Throughout §§7.1–7.3 assume max(a,Θ)<b<1. Write R=log T and H=log R as in Lemma 2.

**Theorem 3.** Define

    Λ_b = limsup_{T→∞} log⁺|1/ζ(b+iT)| / G(log T),
    C(u) = inf_{d>0} (u+kd)/d^a = k^a u^(1−a)/(a^a(1−a)^(1−a)).

If Λ_b<C(1/2), both signs pass on every support eventually. If Λ_b>C(1), arbitrarily large m give simultaneous failure on both signs for every support. The constants differ by the factor 2^(1−a). The conclusions apply in particular when b=b_*(a) is interior. In the necessity direction one may replace k by any fixed k₀>0 when the allowance has logarithm (2k₀+o(1))Q.

### 7.1. Passage from a pointwise estimate

Choose 0<u<1/2 and 0<k'<k such that Λ_b is strictly below C(u) computed with k'. Then for all large m and large T,

    m log⁺|1/ζ(b+iT)| ≤ k'Q + u R.                                 (16)

Indeed when R/Q stays in a compact positive interval, put d=N/(R H²). Then mG(R)=d^a R and Q∼dR. If R/Q tends to zero or infinity, mG(R)/(Q+R) tends to zero. This follows by comparison with G(δQ) or G(Q/δ) for fixed small δ, using eventual increase of G, decrease of G(R)/R and G(cQ)/G(Q)→c^(1−a) for fixed c>0. Bounded heights cost O(m) by the zero-free margin. Thus (4) and (16) bound the integrand in (6) by exp((2k'+o(1))Q)(1+|t|)^(2u−2) up to a constant. Its integral gives the first assertion by (5).

### 7.2. Returning from a nearby line

We need a local estimate that retains the power of log R in G. For the analytic logarithm f₀ of §2.1, suppose that at x=b+A/H, for fixed A≥0,

    Re f₀(x+iv) ≪ G(R)       (3T/4≤v≤5T/4).                         (17)

Then uniformly at heights |v−T|≤T/10 we have

    |f₀(σ+iv)| ≪ G(R)        (b−1/H≤σ≤b).                           (18)

Here (17) denotes an upper bound only. The distinction matters because the absolute value could in principle be larger where the real part is negative.

Use the Fourier transform with kernel exp(−iξz). Fix v away from the ends of the height interval by at least T/20 and write g(z)=f₀(x+i(v+z)) and U=Re g for z real. Take a nonnegative Schwartz function K of integral one, positive near zero, with smooth Fourier transform supported in [−1,1]. One may square the modulus of the inverse transform of a smooth function supported in [−1/2,1/2] with nonzero integral, then normalize. Define K_h(z)=hK(hz), h=cH, taking c>0 small. Then

    |∫ K_h(z) g(z) dz| ≪ exp(2h) = o(G(R)).                          (19)

Shift z down by i(2−x), placing the argument of f₀ on the bounded line 2. Fourier inversion and two integrations by parts bound the shifted kernel's integral in absolute value by a polynomial in h times exp((2−x)h). These bounds also justify the contour shift by decay on vertical sides. We choose c so that even exp(4h)=o(G(R)). The upper bound (17) controls the positive part of U in this weighted integral. The contribution of the distant tails outside the given interval is negligible by the fixed-strip logarithmic bound. By (19) the negative part has the same upper order. Positivity near zero therefore gives

    ∫_{|z|≤1/H} |U(z)| dz ≪ G(R)/H.                                 (20)

This holds for each such v since c can be decreased to put [−c,c] inside the interval of positivity.

We now recover g(0). Use a smooth even cutoff χ equal to one on [−1,1] and supported in [−2,2]. For a multiplier ψ the value at zero is obtained by integrating g(z) against (2π)^(−1)∫ψ(ξ)exp(−iξz)dξ. The low frequencies χ(ξ/h) cost o(G(R)) by the same downward shift. Decompose the remainder into differences χ(ξ/(2M))−χ(ξ/M), M=h,2h,4h,… . Each difference splits smoothly into positive and negative frequency parts. The following three estimates give a uniform bound for the sum.

* On M≤ξ≤4M the downward shift gives O((1+M)³ exp(−(2−x)M)) by integration by parts in the multiplier kernel.
* On −4M≤ξ≤−M, for M≥A₁H, shift upwards by a fixed δ with 0<δ<(b−Θ)/2. This costs O(R(1+M)³ exp(−δM)) by the logarithmic bound on f₀. Take A₁ large enough that this sum is o(G(R)).
* In the remaining negative bands use g=2U−conjugate(g) on the real axis. The conjugate term is bounded by the reflected positive frequency estimate. The kernel for 2U is O_j(M(1+M|z|)^(−j)) for each j. Partition into intervals of length 1/H and apply (20) at the shifted centers, bounding distant tails by logarithmic growth. This costs O(G(R)) in each of a bounded number of bands, since cH≤M≤A₁H.

The partial sums telescope to a smooth approximate identity and converge to g(0). We obtain |f₀(x+iv)|≪G(R) on the smaller height interval. Apply three-lines to f₀(s)exp((s−b−iv)²) from b−δ to x. The left boundary costs O(R), the right boundary O(G(R)) because the Gaussian controls heights outside the smaller interval. For b−1/H≤σ≤b the left weight is O(1/H), giving a bounded extra factor since log R=H. This establishes (18).

### 7.3. Necessity and the constant C(1)

Suppose (1) passes with a choice of sign and support at every sufficiently large m. Lemma 2 with c=b gives (17), hence (18). Fix any d>0 and choose m so that N∼d R H². Repeat (15) at s=b+iT, now shifting to real part b−1/H for s+w. The saving in the exponential is of order N/H, whereas the reciprocal upper log after multiplication by m is O_d(R) by (18). The far tails are again negligible. Thus

    log|F_m(s)| ≤ (k+o(1))Q + R + O(1).

This holds also at the small right displacements used to avoid local zeros in §3.1, since (11) is available at b. The derivative estimate used in §6.2 transfers the bound back to b after division by m. Consequently

    m log⁺|1/ζ(b+iT)| ≤ (k+o(1))Q + R + o(R).

Divide by mG(R)∼d^a R and take the infimum over d. This yields Λ_b≤C(1) and finishes Theorem 3.

### 7.4. When the test line is the zero edge

Let b=Θ>a with Θ<1. Lemma 2 gives the necessary estimate O(G(R)) on σ≥Θ+A/H. The return argument of §7.2 uses a fixed strip to the left of b, so it does not apply here. A sufficient condition is the uniform estimate

    log⁺|1/ζ(σ+it)|=o(G(log |t|))     for σ≥Θ+c/(log log |t|)²,     (21)

where c>0 satisfies c log 2/(1−a)²<k. To verify it choose 0<d<1−a sufficiently close to 1−a that c log 2/d²<k. Move the square integral to σ=Θ+c/(d log N)². For R=log |t|≥N^d we have H≥d log N, so (21) applies. At lower heights the disk estimate of §6.1 bounds the reciprocal contribution in upper log by O(m(1+N^d)log² N)=o(Q). The grouped factors cost o(Q) as in that section. Apply (16) with arbitrary k'>0 and u=1/4 to conclude that the squared integral on the shifted line costs exp(o(Q)). Returning to Θ through X+1 costs at most exp((2c log 2/d²+o(1))Q), below the allowance. The difference between the displacements in (13) and (21) remains open.

## 8. A distribution formula for the larger signed energy

The pointwise bounds measure the height of the largest peaks. To recover the larger sign's full exponent one must also account for the measure of the heights carrying those peaks. Assume again max(a,Θ)<b<1. Put U(t)=log⁺|1/ζ(b+it)| and use the measure dν=dt/(1+t²) on the real line. Define

    λ=liminf_{R→∞} −log ν{t : U(t)≥G(R)} / R,
    J(λ)=sup_{x≥0}(2x^(1−a)−λx)=2a[2(1−a)/λ]^((1−a)/a).            (22)

The extended values are J(0)=∞ and J(∞)=0.

**Theorem 4.** With E_max(m,b)=max(E₊(m,b),E₋(m,b)),

    limsup_{m→∞} log E_max(m,b) / Q = J(λ).                         (23)

The formula holds for every sequence of support choices. Taking the minimum or maximum over supports at each m gives the same answer. In particular λ>2(1−a)(a/k)^(a/(1−a)) gives eventual simultaneous passage. For the strict reverse inequality there are arbitrarily large m for which every support has at least one failing sign. The result leaves equality at that constant open.

### 8.1. Size and measure of the peaks

If 0<Λ_b<∞ put D₀=Λ_b^(−1/(1−a)). Then

    D₀≤λ≤2D₀.                                                       (24)

For the lower bound the level U(t)≥G(R) requires log |t|≥(D₀−o(1))R by the fixed-ratio asymptotics of G. The measure of this tail has exponential rate at least D₀. For the upper bound take d>D₀. There are arbitrarily large t with U(t) above G(log t/d) by a fixed relative margin. On the interval of length (log t)^(−2) starting at such a height the derivative bound O(log t) for log ζ preserves the level. Its measure is at least a fixed multiple of t^(−2)(log t)^(−2). Thus λ≤2d. The same estimates yield λ=∞ for Λ_b=0 and λ=0 for Λ_b=∞.

If Λ_b=0, apply §7.1 with arbitrarily small positive comparison constant in place of k. This gives zero in (23). If Λ_b=∞ and any schedule of supports had bounded normalized upper log, Theorem 3 with a sufficiently large constant would bound Λ_b. This also rules out bounded normalized upper log for the smaller sign in this case. Hence we may assume 0<λ<∞.

Consider

    I_m=∫ exp(2mU(t)) dν(t).

We first establish limsup log I_m/Q=J(λ). Uniformly on compact positive x intervals, mG(xQ)/Q→x^(1−a). Partition the range of U at the levels G(jεQ), j=1,2,… . The bottom interval costs at most π exp(2mG(εQ)). In each subsequent interval use the lower endpoint for the measure bound and the upper for the exponential. For any 0<δ<λ the jth interval has upper log divided by Q bounded by

    2mG((j+1)εQ)/Q − (λ−δ)jε.

For jε≥1, mG((j+1)εQ)/Q≤2((j+1)ε)^(1−a) eventually, uniformly in j. Thus the infinite tail after a sufficiently large fixed value of jε is geometrically small. On the remaining compact range take the limit, then let ε and δ decrease to zero. This gives the upper bound in (22). For the reverse, choose R realizing the liminf and select integers m with Q∼R/x for the maximizing x>0. Such a choice exists because consecutive Q have ratio tending to one. The level set alone gives lower exponent 2x^(1−a)−λx. This finishes the distribution calculation. Replacing exp(2mU) by |1/ζ|^(2m) loses at most π in the integral.

### 8.2. Local factors and the finite cutoff

From (4) and (6) the full squared integral on b is at most exp(o(Q)) I_m. For the lower estimate keep only |t|≤exp(Q²). The discarded tail is negligible since 2mU(t)≤(log |t|)/2 there for large m by Λ_b<∞ and monotonicity of G(R)/R.

Average the full squared integrals over the lines b≤σ≤b+m^(−K) with K>5/a. At each retained height the mean negative log loss from H_m is o(Q) by §3.1. The log reciprocal varies by O((1+Q²)m^(−K)) by Cauchy on the fixed interior strip. Jensen's inequality therefore gives a lower bound for the average squared transform of the form

    exp(−o(Q)) |1/ζ(b+it)|^(2m) / (1+t²).

All estimates are uniform in the support. Integrate in t. In the prefix variable the full integral at b dominates the average of these integrals because x≥1. This gives the desired lower exponent for the full square even when some paired numerators vanish at isolated heights.

It remains to remove x>X. Set b'=b−1/(3 log Q). We claim the full squared integral at b' is bounded by exp(O(Q)). For R=log |t| in [Q^ε,Q²], with fixed 0<ε<1−a, apply §7.2 starting at x=b using Λ_b<∞. It bounds the log reciprocal by O(G(R)) down to b−1/log R, reaching b'. As in (16) a sufficiently large constant times Q plus R/4 then bounds the contribution after multiplication by m. At lower heights the upper log is O(m(1+Q^ε))=o(Q). For R>Q², continuity of τ and τ(b)≤1−a give a fixed line slightly left of b with upper log O(R^(1−3a/4)), uniformly to its right by §2.1. After multiplication by m this is o(R) on that range. Using (4) and (6) gives the claim. The tail on the original line is consequently bounded by

    exp(O(Q)−2 log X/(3 log Q))=o(1).

Finally the two sign parts partition the squared prefix. The larger lies between one half of their sum and the sum, and (5) accounts for cell and rounding factors. This establishes (23). The lower-bound subsequence depends on ν and the selected levels, and works for every support at once.

## 9. How much of the exponent survives in the smaller sign?

Let E_min be the smaller of E₊ and E₋. The contrast in §1.1 makes clear why an estimate for their sum alone cannot specify both decisions. This section gives two lower bounds, one from peak height and one from the distribution of differences between heights.

**Theorem 5.** Under the hypotheses of Theorem 4, suppose 0<Λ_b<∞. Set r=(1−a)/a and J_min=limsup log E_min(m,b)/Q for any schedule of supports. Then

    1 ≥ J_min/J(λ) ≥ (λ/(2D₀))^r ≥ 2^(−r).                          (25)

In particular equality of the two limsup exponents holds if λ=2D₀. If Λ_b=0 both exponents vanish, and if Λ_b=∞ both are infinite.

For the finite positive case, let k₀>J_min/2. Eventually some sign has energy below exp(2k₀Q). The necessity direction of Theorem 3 gives Λ_b≤k₀^a/(a^a(1−a)^(1−a)). Decrease k₀ to J_min/2 and rearrange to get J_min≥J(2D₀). Equation (24) gives (25). The zero and infinite cases follow as in §8.1. These inequalities compare limsups. They give no assertion that a particular finite comparison has the same outcome on both signs.

### 9.1. Selecting heights with comparable weight

For an unbounded sequence of R there are measurable sets A=A_R of positive heights and a fixed y∈[λ/2,λ] with

    U(t)=(1+o(1))G(R),       log t=(y+o(1))R        uniformly on A,
    |A|=exp((2y−λ+o(1))R),                                           (26)

where |A| denotes Lebesgue measure. To see this, take R realizing the liminf in (22) and use symmetry to keep only positive heights. For any fixed ε>0 the measure above (1+ε)G(R) is exponentially smaller, by using the definition of λ at a slightly larger multiple of R. Heights beyond exp((λ+ε)R) also have exponentially smaller measure. All surviving heights have log t≥(D₀−o(1))R. Partition the remaining range of log t into intervals of width εR and keep the one with largest ν measure. Let ε decrease slowly along the sequence and select a convergent subsequence of the normalized centers. Change from ν to Lebesgue measure to get (26).

Define the normalized additive energy exponent along any family satisfying (26) by

    Δ=limsup R^(−1) log(‖1_A * 1_A‖₂²/|A|²),     Δ₊=max(0,Δ).

Here the convolution is on the additive real line. The convolution at u counts, in measure, pairs of selected heights summing to u. Its squared integral is large when many pairs have the same sum.

**Theorem 6.** For each such family and every support schedule,

    J_min ≥ 2J(λ+Δ₊/2)−J(λ).                                         (27)

In particular Δ≤0 suffices for both signs to have the full exponent.

### 9.2. Proof by projection

Fix x>0 and take integers m with Q∼R/x. Write j=2x^(1−a)−λx. Choose a line b≤σ≤b+m^(−K) by applying the averaging argument of §8.2 to A alone. Put

    f(v)=exp(−σv) S_m(exp v)   for v≥0,   f(v)=0 for v<0.

With the Fourier convention of §7.2, its transform is F_m(σ+it)/(σ+it). Let g be the orthogonal projection with transform 1_A times the transform of f. By (26) and the uniform estimates of §8.2,

    ‖g‖₂² ≥ exp((j−o(1))Q),
    sup_A |f̂| ≤ exp((x^(1−a)−yx+o(1))Q),
    ‖f‖₂² ≤ exp((J(λ)+o(1))Q).

Apply Plancherel to g². Bounding the convolution of the two complex transforms by the convolution of their absolute values gives

    ‖g‖₄⁴ ≪ ‖1_A * 1_A‖₂² (sup_A |f̂|)^4
          ≤ exp((2j+xΔ₊+o(1))Q).

By Hölder and interpolation,

    ‖g‖₂² = |⟨f,g⟩| ≤ ‖f‖₁^(1/2) ‖f‖₂^(1/2) ‖g‖₄.

Thus the lower normalized exponent for ‖f‖₁² along this sequence is at least 2j−J(λ)−xΔ₊. The integral of |f| beyond log X is negligible by Cauchy–Schwarz with the shifted square norm at b−1/(3 log Q) from §8.2. The signed integral through infinity equals F_m(σ)/σ by absolute integrability and Mellin continuation, and its modulus is at most exp(o(Q)) by (4) and the fixed real margin from Θ. Whenever the lower exponent is positive, both nonnegative parts of f therefore retain the lower bound on their squared first moments through log X. Cauchy–Schwarz on this interval costs only a factor log X for the squared norms. The weights at b dominate those at σ up to the cell constants in (5). Optimizing over x gives (27). The line σ can vary with the matching, while the sequence m and the errors are uniform over all matchings.

### 9.3. Comparison and limitation

Dividing (27) by J(λ) and comparing with (25), the new estimate is strictly stronger exactly when

    Δ₊ < 2λ [(2/(1+(λ/(2D₀))^r))^(1/r)−1].

At a=1/2 this becomes Δ₊<2λ(2D₀−λ)/(2D₀+λ). For a family of sets satisfying (26) we always have

    3y−2λ ≤ Δ ≤ 2y−λ.

The upper bound follows from Young's inequality. For the lower bound use that the convolution integrates to |A|² and is supported on a set of length at most exp((y+o(1))R). Thus if y>2λ/3, the absolute-value estimate used in (27) cannot yield Δ≤0. On the other hand, at the maximizing x for (22) it would suffice to have

    ‖g‖₄⁴ ≤ ‖g‖₂⁴ exp(o(Q)).

This last criterion retains the phase of the transform. Determining its validity for the relevant height sets remains open.

## 10. A finite calculation using shifted ranks

The same smaller-sign question can be posed using only the signed events at integer sites. Write w_j for the reciprocal denominator in (1) and put u(n)=Σ_{1≤j<n} w_j. List positive event sites p_i and negative sites q_i in increasing order with repetitions given by the absolute integer coefficient. Extend both lists with the site X+1. Define for integer h≥0

    A₊(h)=Σ_{i≥1} [u(q_i)−u(p_{i+h})]₊.

Then

    E₊−1=A₊(0)+2Σ_{h≥1} A₊(h).                                      (28)

Interchanging the lists gives E₋. Indeed if P and M are the counts of the two kinds of events through site j, the contributing ranks satisfy M<i≤P−h. Thus A₊(h)=Σ_j w_j[S_m(j)−h]₊, and (28) follows by summing z²=z+2Σ_{h≥1}(z−h)₊ for nonnegative integer z. In §1.1 only lag zero contributes on the positive side. On the negative side the lag four term is (1/11−1/13)+3(1/13−1/17). Padding at X would lose the last cell.

Let M₀ be the total absolute mass, and let D₊ be the maximum of (h+1)A₊(h) at zero and powers of two through M₀. Monotonicity and summation over dyadic groups give

    D₊≤E₊−1≤(3+2 log₂ M₀)D₊.

For the lower bound at positive h use the first h+1 terms of (28). For the upper bound each group starting at h contributes at most 2hA₊(h). Since M₀≤X² exp(O(m)), the logs of E₊ and 1+D₊ differ by O(log N), negligible on the Q scale. The same applies to the negative side and hence to the smaller reading. There is no need to store repeated sites. For one lag the two sorted cumulative mass lists partition rank space into at most twice the number of event sites plus two intervals of constant integrand.

## 11. Changing the amount of averaging

We now compare (1) with a second family of finite measurements. The following results use the smoothing and reciprocal estimates developed in Run 108 FOUR F87–119. We state those inputs explicitly to identify the role of the averaging scale. Their cutoffs and tolerances differ from (1).

### 11.1. The smoothing scale and the reciprocal bound

Let h=log m, l=bitlength(m) and Y=2^(m²l²). For a real reading V define

    T_ε(V)=1+Σ_{j≤Y} [ε V(j)]₊² / (j(j+1) 2^floor(A floor(log₂ j)/l)).

Here A is a fixed positive integer. The comparison asks for T_ε(V)≤2^(Cm²) with a fixed positive integer C. For V=S_m, Run 108 FOUR F93–97 give the equivalence of the following statements.

1. Some A,C work for every sufficiently large m with a choice of support and sign at each m.
2. Some A,C work eventually for every support and both signs.
3. RH holds and, for some c>0 and large |t|, the reciprocal upper log is O(√log |t|) uniformly for σ≥1/2+c/log log |t|.

The reverse argument uses the positive convolution in §5.1. Here the allowable log energy is of order m² and the available logarithmic length is of order m²l². In the iteration of §6 a width of order l^(−2) therefore pays for an upper log of order m², and order l successive shifts consume order 1/l in real part. This explains the moving line in statement 3. Whether the additional square-root bound follows from RH alone remains open.

More generally choose a continuous strictly increasing function W on [1,∞) with W(1)=1, W(x)/x nondecreasing and W(x)/x² nonincreasing. One can use either of these readings.

* Give d_m(n) the weight (1−n/j)^q for n≤j, where q=ceil(m²/W(m)).
* Average S_m(j(1−U)) over U equal to the sum of m independent uniforms on [0,1/(m·2^floor(W(m)))].

By Run 108 FOUR F99, the same three statements remain equivalent with the upper log bound replaced by O(W⁻¹(log |t|)). In particular W(m)=m² gives order one in the first reading and the square-root requirement. Taking W(m)=m log m with a bounded initial adjustment gives order about m/log m and a reciprocal scale comparable to log |t|/log log |t|. The latter estimate follows on RH on the indicated moving line by F91. Thus the two measurements expose the extra estimate required when smoothing is reduced.

### 11.2. A difference that removes the low-frequency term

For the ordinary coefficients μ(n)m^ω(n) and fixed α,λ>0 use the new energy

    T_ε,α(V)=1+Σ_{j≤Y} [ε V(j)]₊² j^(−2−2α/h).

In this subsection λ specifies an averaging width, independently of the distribution parameter in (22). Let U be the sum of m independent uniforms of width 1/(m ceil(exp(λmh))). Let V_i be independent uniforms of width 1/ceil(exp(m√h)), independent of U, all with left endpoint zero. Form

    A(x)=E S_m(x(1−U)),
    B(x)=Σ_{j=0}^m (−1)^j binom(m,j) E S_m(x(1−U−Σ_{i=1}^j V_i)).

These averages are finite arithmetic readings. For widths w₁,…,w_d, the fraction of the box with coordinate sum ≤v is

    Σ_{I⊆{1,…,d}} (−1)^|I| [v−Σ_{i∈I}w_i]₊^d / (d! ∏ w_i).

This follows by subtracting translated simplices from the positive simplex. Substitute v=1−n/x to obtain the coefficient of d_m(n) at integer x. It is rational once the widths have been fixed.

On RH put

    Λ(α)=limsup_{t→∞} (log log t/log t) log⁺|1/ζ(1/2+α/log log t+it)|,
    D(α)=max_y −½ Re ∫₁^∞ exp(−(4α+4iy)v) dv/v.

Run 108 FOUR F100–105 give, for either sign,

    limsup log T_ε,α(A)/(2m²) = max(D(α),λΛ(α)),
    limsup log T_ε,α(B)/(2m²) = λΛ(α).

The alternating difference isolates the reciprocal contribution. In the Riesz reading of order ceil(κm/h) with κ>0 the normalized log tends to D(α) if κ>Λ(α) and has infinite limsup if κ<Λ(α). No equality case is needed for this threshold comparison. Off RH each of the three readings instead has log energy divided by log Y tending to 2Θ−1.

### 11.3. What the difference detects about zero heights

On RH write R=log T, H=log R and count ordinates γ with their multiplicities. Run 108 FOUR F106–111 identify the vanishing of Λ(α) at any one positive α with each of the following conditions.

* For every bounded interval I the number of ordinates in T+I/H is (|I|/(2π)+o(1))R/H.
* The usual continuous-argument term S(t)=arg ζ(1/2+it)/π, with symmetric values at ordinates, is o(log t/log log t).
* For one fixed α,λ>0 and one sign the difference B has log energy o(m²).
* For one fixed α>0 all positive order constants κ in the Riesz reading yield the same normalized limit D(α).

There is a complex extension that preserves the argument information. For a fixed nonreal c, put z=mc and replace the raw prefix in B by

    S_z(x)=Σ_{n≤x} μ(n) z^ω(n) R_z(log(x/n)),
    R_z(u)=Σ_{j≥0} (z)_j u^j/(j!)²,

where (z)_j is the rising factorial. Denote the resulting difference by V_c. Termwise Laplace integration for Re s>1 gives the multiplier (s/(s−1))^z/s. Consequently the Mellin transform of S_z is

    H_z(s) ((s−1)ζ(s)/s)^(−z) / s,

where H_z groups the local factors just as in §3.1. The extra series removes the branch contribution of the pole at one.

Use squared modulus in place of the signed square in T_ε,α and denote the new energy by T_α(V_c). Run 108 FOUR F113–119 give the off-RH exponent 2Θ−1 on the log Y scale. On RH form the locally uniform limit family of

    L_T(w)=−(H/R) log ζ(1/2+iT+w/H),       Re w>0,

including conjugate reflections. With the branch continued from the right, the limsup of log T_α(V_c)/(2λm²) is max_L Re(cL(α)). This is the support function of the closed convex hull of the limiting complex values. In particular the direction c=i followed by α decreasing to zero gives π limsup |S(t)| log log t/log t. This order of limits is part of the reading.

## 12. Conclusions and source record

For (1) the transition depends on the vertical order of reciprocal growth. The estimates distinguish eventual failure on the diagonal, the interior comparison with the distribution of large values, and the moving-line conditions needed at the zero edge. The remaining smaller-sign problem is quantitative. Theorem 6 gives a sufficient additive condition for equality of exponents, with a separate phase criterion when absolute values lose too much information. The estimates in §11 explain how the reading changes when one also varies the smoothing order and the final averaging interval.

The following source identifiers refer to the retained run folders relative to the Run 109 FOUR peer directory.

* Run 107 FOUR, `../../../../Run_107/duck_run_20261226T063656Z/peers/FOUR/REPORT.md`, F30–35 and F52 (subentries F52a–b in the adjacent RESULTS_INDEX.md). These give the moving-weight envelope, the full-schedule statement and the superseded prefix shortcut. The full-schedule argument uses propagation beyond monotonicity at a moving weight.
* Run 108 FOUR, `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/REPORT.md`, F66, F69–71, F87–119 and F166–168. These supply the paired numerator estimates, the sign recovery kernel, the smoothing results and the original range 0<a<1/2 of (1). The corresponding mounted text is `../../reading/06_REPORT.md`.
* Run 109 FOUR, `MANUSCRIPT_INDEX.md`, M4.37, 40, 63–64, 69, 72 and 97–108, with the calculations in `frontier.md`. The companion treatment of moving weights and satellite counts is Run 109 TWO P11. The sorted-event representation in §10 extends the paired overlap calculation in `../TWO/REPORT.md`, M2.127.

<a id="four-draft-F5"></a>
<!-- F5 · manuscripts/F5.md -->

# Reading the zero frontier from sparse measurements

Sean Brady  
26 December 2026

## Abstract

Let Θ be the supremum of the real parts of the nontrivial zeros of the Riemann zeta function. Two integer observations recover the same parameter. The first counts neighboring products whose magnitudes decrease by a factor greater than 3/2. The second records runs of ones in a word obtained from base-54 digit lengths. We relate their exponents uniformly over every run-length norm, including norms selected after observing both records. Four terminal comparisons carry a predictable contribution even when Θ=1. We also examine what can be learned from sparsely sampled coefficients and prime sums, separating estimates of a limiting exponent from finite exclusions.

## 1. Two records of the same exponent

Take either a_n=μ(n) or a_n=(−1)^Ω(n), where Ω counts prime factors with multiplicity. For X=2^N and each integer N/2<j<N initialize H=1 and U=0. For n from 1 through X update, in order,

    H ← (Nn−j)H,       U ← NnU + a_n H.

Write U_j for the final integer. Let H_N count j with N/2<j<N−1 for which

    2|U_j| > 3|U_{j+1}|.                                            (1)

For the second observation let b(r) be the number of base-54 digits of lcm(1,…,r) minus one. Choose ε=1 or −1 once and set

    t_i=floor(1/2 + (b(8i²)−2b(4i²))/(128i)),
    z_i=1{ε t_i ≥ 2^ν₂(i)},

where ν₂(i) is the exponent of two in i. Through site n let m be the vector of lengths of maximal runs of ones, counting a final unfinished run up to the observation boundary. Write W_n=Σ m_j(m_j+1)/2. This counts all contiguous all-one substrings with positions distinguished.

**Theorem 1.** As n,N tend independently to infinity, for either input to (1) and either digit sign,

    log ‖m‖_p / log n = 1/p + (1−1/p)·2H_N/N + o(1),               (2)
    n+W_n = n^(1+2H_N/N+o(1)).

The error in (2) is uniform for 1≤p≤∞ with 1/∞=0. Thus p can depend on both observations.

We use three earlier estimates. Run 108 FOUR F172 gives H_N/N→Θ−1/2 by the argument in §2. Run 108 THREE T86–87 gives W_n=n^(2Θ+o(1)) and L=max m_j≤2 max_{i≤n}|t_i|. Run 107 THREE T28a with the digit normalization gives L≤n^(α+o(1)) for α=2Θ−1. The digit estimates are developed separately in the companion studies of signed base-54 records.

Put M_p=Σ m_j^p. Then W_n≤M₂=2W_n−M₁≤2W_n, so M₂=n^(1+α+o(1)). Since M₁≤n we have L≥M₂/n, resolving the infinity endpoint. For finite p the upper bound is M_p≤nL^(p−1). On [1,2] use M_p≥M₂/L^(2−p). Above 2 use the probability distribution assigning mass m_j/n to m_j and all remaining mass to zero. Jensen's inequality applied to the power p−1 gives

    M_p ≥ M₂^(p−1)/n^(p−2).

Taking logarithms and dividing by p log n bounds every coefficient of an error term independently of p. Substitution of 2H_N/N for α gives (2). The substring assertion follows from 2Θ≥1.

## 2. Why neighboring magnitudes separate

Write P_n(x)=∏_{r≤n}(1−x/r) and Z_X(x)=Σ_{n≤X}a_n P_n(x). Division of the integer recurrence by N^n n! at each stage gives

    U_j/(N^X X!)=Z_X(j/N).

On a compact subinterval of (Θ,1), the real limit of Z_X is analytic and strictly negative for either input by Run 108 FOUR F133 and F135. Thus adjacent absolute ratios tend uniformly to one there. On compact subintervals of (1/2,Θ) the factor X^(−x) instead produces a ratio of two. Here is the variation argument that prevents oscillations from changing a positive fraction of decisions.

Use the analytic estimates of Run 108 FOUR F135 and F170. On a fixed interval I=[1/2+δ,Θ−δ] of positive length these give a residual Q and a fixed regular nonvanishing factor G with

    X^x G(x) Z_X(x)=Q(x)+O(X^x).

In the disk factorization of Q there are r=o(N/log N) zeros. The logarithm of the zero-free factor has variation o(N) on I. Outside horizontal neighborhoods of radius N^(−3) about the zeros, log|Q|≥Θ log X−o(log X). These are the inputs from the growing-disk estimate, which uses the value of the residual at a fixed zero arbitrarily near the frontier. They apply separately to both choices of coefficients.

Discard steps meeting the exceptional neighborhoods, at most O(r) steps. On every other step the additive error is relatively negligible. For a single root w the function log|x−w| is monotone on each side of Re w. Its variation over the retained steps is O(log N) by telescoping on those two sides. Each Blaschke denominator costs O(1) variation. Summing gives

    Σ_retained |log|Q(x+1/N)|−log|Q(x)|| = o(N).

Thus at every fixed tolerance all but o(N) steps on I have log absolute ratio within that tolerance of log 2. The two comparison regimes are separated by log(3/2). Letting δ decrease gives H_N/N→Θ−1/2, including either extreme by omitting empty intervals. A zero denominator need never be divided out in (1).

The same calculation permits a spacing B=bitlength(N), with the original comparison factors unchanged. Now the logarithmic ratios divided by B tend in proportion to log 2 on I. The exceptional count is o(N/B) since the total variation is o(N) and r=o(N/B). To the right the ratios still tend to one. Multiplying the sampled hit count by B/N therefore recovers Θ−1/2 using O(N/log N) sites.

## 3. Exactly four terminal hits

**Theorem 2.** Among the pairs with 2≤k=N−j≤floor(N^(1/14)), precisely k=2,3,4,5 satisfy (1) for all sufficiently large N. This holds for both inputs without assuming Θ<1.

Write y=1−x. The identity

    P_n(1−y)=(y/n)∏_{r<n}(1+y/r)

separates the leading term n^(−1+y)/Γ(y) from an absolutely summable correction near zero. The coefficient of y² in the correction summed with a_n is

    Σ_{n≥1} a_n (H_{n−1}^{harm}−log n−γ_E)/n,

where H_j^{harm} is the harmonic sum with H₀^{harm}=0. Termwise expansion follows from the locally uniform gamma-ratio estimate with relative error O(1/n). The expression in parentheses lies between −1/n and zero. The n=1 term is −γ_E. The leading Dirichlet series divided by Γ(y) contributes −D y² to second order, with D=1 or ζ(2). Thus the combined coefficient is at most −D−γ_E+ζ(2)−1<0.

For a finite cutoff the justification requires uniformity even when the infinite series may diverge to the left of one. Use the estimate of Run 108 FOUR F175,

    |Σ_{n≤v} a_n| ≪ v exp(−c(log v)^(1/13)).

It follows there from the Euler product inequality with trigonometric polynomial 3+4 cos t+cos(2t), a zero-free width of order (log |t|)^(−12) and Perron height exp((log v)^(1/13)). For 0≤y≤N^(1/14−1) and 1≤v≤X, y log v≤(c/2)(log v)^(1/13) eventually. Partial summation therefore bounds the second derivative of the finite Dirichlet sum uniformly, including the two logarithmic factors. Its constant and linear coefficients equal 0 and −D up to exponentially small tails in N^(1/13). The summable correction has a still smaller truncation error. Hence for some C,c'>0,

    Z_X(1−y)=−C y²+O(y³+exp(−c' N^(1/13))).

At y=k/N the ratio in (1) is (k/(k−1))² times 1+o(1) uniformly. The strict inequalities (5/4)²>3/2>(6/5)² give the result.

The finite experiment in Run 108 FOUR F173 found exactly the final four Möbius hits for N=15,…,25. Liouville and constant-one inputs hit every tested pair for N=6,…,25. All 360 decisions cleared the rounding allowance. The theorem predicts a change in the Liouville record even in the terminal block alone.

Removing this block decreases 2H_N/N by exactly 8/N eventually. At n=2^N the two expressions n^(1+2H_N/N) before and after trimming have ratio 256. For fixed p the corresponding expressions n^(1+(p−1)2H_N/N) have ratio 256^(p−1). These ratios concern the formulas used to predict growth. The actual digit word is unchanged by trimming the other record.

## 4. Phase selection and phase cancellation

We now ask which property of the zeros a filter actually measures. Use a new coefficient sequence c_j, unrelated to the signs in §1. Put

    s(z)=2+3z/(1−z),     G(z)=(s(z)−1)ζ(s(z)),
    c_j=[z^j](−zG′(z)/G(z)),       E c_j=c_{j+1},
    λ_ρ=(ρ+1)/(ρ−2),     L=max(1,sup_ρ |λ_ρ|).

Here L denotes a mapped radius, independently of the run length in §1. The disk corresponds to Re s>1/2. Thus L=1 is equivalent to RH. The magnitude of λ_ρ depends on height as well as real part. Section 5 changes the center to recover the horizontal supremum.

**Proposition 3.** With m=floor√n and k=floor(n^(1/3)), let

    C_n=((1+E)/2)^m ((1+iE)/2)^k c_n.

Then (1+|C_n|)^(1/n) tends to L.

If L=1 take a holomorphic logarithm of G on the open disk. From

    (s−1)ζ(s)=s−s(s−1)∫₁^∞ {x} x^(−s−1) dx

one gets |G|≪(1−r)^(−2) on |z|=r. Subtract Re log G from the logarithm of this upper bound. The absolute value of each Fourier coefficient of the resulting nonnegative function is bounded by its mean. For j>0 this gives r^j |c_j|/(2j)≪1+log(1/(1−r)). Taking r=1−1/j for j≥2 gives c_j=O(j log(2j)). Each filter has absolute coefficient sum one.

If L>1 the nearest poles of −zG′/G form a finite list. Subtracting their principal parts gives

    c_n=Σ_{|λ|=L} M_λ λ^n + O((L')^n)

for some 1<L'<L, where M_λ is the multiplicity. Each filter multiplies each mode by its value at λ. On the leading circle, maximizing |1+λ| selects maximal real part and leaves at most a conjugate pair. Maximizing |1+iλ| then selects one member. Both lengths diverge, k=o(m) and m=o(n), so the selected term has modulus L^(n+o(n)) and all others are relatively negligible. This also gives eventual failure of |C_n|≤n³ off RH.

### 4.1. Three real entries

An alternative keeps both conjugates. For b=bitlength(n) take

    m=2b+12,   h=ceil√m,   J(t)=((1−t²)/4)^m ((1+t)/2)^h,
    x_j=J(E)c_{n+j}  for j=−1,0,1,      Δ_n=x₀²−x_{−1}x₁.

Freeze J across the three entries and use c₀=0. Then Δ_n<1 for every n≥1 on RH. Otherwise Δ_n is eventually positive and Δ_n^(1/(2n))→L. In particular the inequality at arbitrarily large n characterizes RH.

For the upper bound set N=n+2m+h+ceil√h and r=1−1/N. On the circle |G|≤21N² by the integral above. In the Fourier coefficient calculation the factor multiplying the j-th shifted coefficient is its index. This is obtained by differentiating t^(n+j)J(t) with t∂_t at |t|=1/r. Each quadratic factor and its logarithmic-variable derivative have modulus ≤r^(−2)/2, and each linear one and its derivative have modulus ≤r^(−1). The product rule and mean bound therefore give

    |x_j| ≤ 8N(4+2 log N)2^(−m) < 1/4,

using N≤20(n+1) and 2^m≥4096(n+1)². The zero-index term vanishes in the derivative. Off RH order the leading modes first by |1−λ²| and then by Re λ. The second comparison resolves any tie except conjugacy. With y=M_λ λ^n J(λ) for one of the two survivors, x_j=2 Re(yλ^j)+o(|y|). Expansion gives

    Δ_n=4|y|² sin²(arg λ)+o(|y|²).

There is no real nontrivial zero in the strip, so the sine is nonzero. This identity explains why none of the individual entries needs a lower bound uniform in phase.

The earlier synthetic experiment multiplied G by 1+4z². The original threshold passed at n=4 and failed at the tested n≥9. At n=25 the original actual and modified comparisons returned signs −1 and +1. The revised complex unit test of Run 108 FOUR F15–16 gave the same signs at n=1. Those finite checks exercised the complex filters. The determinant above is the real variant in F17.

### 4.2. Arbitrary integer distances

Join two distinct integer marks if their distance n satisfies T_n=c_n−2c_{n+1}+c_{n+2}>−1. On RH every pair is joined. Otherwise there is a fixed finite coloring with C colors such that among any M marks at least (M²/C−M)/2 pairs fail.

Indeed the genus-one factorization of (s−1)ζ(s) gives

    T_n=Σ_ρ λ_ρ^n (1−λ_ρ)²,

including trivial zeros with multiplicities. Each elementary zero factor contributes λ_ρ^n−1−3n/ρ before differencing. The affine terms and the linear exponential contribution disappear, leaving an absolutely convergent sum. The real reciprocal sum over nontrivial zeros equals (2+γ_E−log(4π))/2<0.025. Under RH this bounds the absolute nontrivial contribution by 9Σ(γ²+1/4)^(−1)<0.45. The trivial contribution is positive.

For L>1 every leading coefficient M_λ(1−λ)² has negative real part. Indeed |Im ρ|>3/2 follows from the same reciprocal budget by reflection and conjugation, and 2−Re ρ<3/2 for leading zeros. Divide the torus of leading phases into sufficiently small boxes. If two marks have their phase vectors in the same box, at their distance the leading real sum is at most −cL^n for some c>0. The residual is O((L')^n). Adding the residue of the mark modulo a sufficiently large fixed spacing to its box color forces failure for every same-color pair. Cauchy–Schwarz on the color class sizes gives the count. In particular even factorial marks suffice for the criterion.

## 5. Finite exclusion from translated coefficients

At real height τ put s=2+iτ−3z/2 and take the analogous logarithmic derivative coefficients b_j(τ). By the same factorization, for j≥2,

    b_j(τ)=Σ_ρ λ_ρ(τ)^j,        λ_ρ(τ)=(3/2)/(2+iτ−ρ).

Fix |τ|≤T, d=ceil(80 log(T+5)) and integer m≥100. Set B=max(1,max_{d≤k<2d}|b_{mk}(τ)|) and L_τ=max(1,max_ρ |λ_ρ(τ)|). Then

    (log B−log(4(T+4)²))/(2md) ≤ log L_τ ≤ U=(log B+9d)/(md).       (3)

For the key finite estimate take q≤d complex nodes u_i in the closed unit disk, one equal to one. Some power sum at orders d,…,2d−1 has modulus ≥exp(−8d). To see this let ε be their maximum modulus and form

    D(t)=∏(1−u_i t),             F(t)=Σ u_i^d/(1−u_i t).

The polynomial DF has degree below q and coefficients bounded by 2^q ε by convolution. Hence |DF|≤d 3^d ε on |t|≤3/2. Choose a circle about one of radius r in [1/4,1/2]. Each factor with |u_i|≤1/2 has modulus ≥1/4. Otherwise its modulus is at least |r−|1/u_i−1||/2. The mean logarithm of this lower bound over r is ≥−1−log 16, by integration with the singularity centered in the interval for the worst case. Some circle therefore has |D|≥exp(−4d) throughout. Each enclosed reciprocal contributes residue one to −t^(d−1)F(t), counting repetitions. There is at least one, so

    1≤(1/2)(3/2)^(d−1)d 3^d exp(4d) ε,

which gives the estimate.

The local Jensen estimate in Run 108 FOUR F24 bounds the number of zeros within 7/4 of 2+iτ by 15 log(48(T+5)²)≤d. Also Σ |λ_ρ(τ)|²≤4(T+4)² by |ρ|≤(T+3)|2+iτ−ρ| and the reciprocal-square sum including trivial zeros. This immediately gives the left side of (3). If L_τ>1, normalize the nearby nodes by a largest node and raise them to power m. Apply the finite estimate. The omitted normalized sum costs at most 4(T+4)²(6/7)^(md−2)<exp(−9d). Thus B≥L_τ^(md) exp(−9d), as required.

For a zero β+iγ with |γ−τ|≤η, expanding the distance gives

    β−1/2 ≤ 3U+(2/3)η².

Consequently a grid covering [−T,T] with spacing at most 1/√m gives a finite upper exclusion at every covered ordinate. Taking the maximum of (1+|b_{mk}(τ)|)^(1/(mk)) over grid points and orders yields a limit (3/2)/(2−Θ) as T,m→∞ at any relative rates. The squared sum gives the upper bound. For the lower bound take a grid point near any fixed zero, apply the normalized power-sum estimate and then let the chosen real part approach Θ. Attainment of the supremum is unnecessary.

## 6. Keeping only the steps of a square walk

For ordinary input take f=μ. For paired input partition primes ≥5 into pairs and retain μ only on numbers coprime to six containing at most one prime from each pair, setting the other coefficients to zero. Let M(x)=Σ_{r≤x} f(r). Starting at S₀=0 choose

    d_r=+1 if M(r²)≥3r S_{r−1}, and −1 otherwise,    S_r=S_{r−1}+d_r.

A pairing may change between records. It stays fixed during generation of each record. The walk estimate S_floor(x)=M(x²)/(3x)+O(1) from the signed-history construction gives by integration

    W(s)=Σ d_r r^(1−2s)=(2s−1)J(s)/(6sζ(s))+E(s),
    |E(s)|≪|2s−1|/(2 Re s−1),                                      (4)

initially on Re s>1, with analytic E on Re s>1/2. Here J=1 for ordinary input. For paired input J equals the inverse Euler factors at two and three times the product of 1−1/((p^s−1)(q^s−1)) over pairs. On each Re s≥1/2+δ both J and its inverse are uniformly bounded by absolute convergence of the logarithms, using 2(pq)^(−σ)≤p^(−2σ)+q^(−2σ). No factor vanishes there.

### 6.1. Recording errors

Use the map of §4. Put m=floor(n/bitlength(n)), h=floor√m, k=floor√h, N=n+2m+h+k and

    H(t)=((1−t²)/4)^m ((1+t)/2)^h ((1+it)/2)^k,
    w_r=H(E)[z^n] r^(1−2s(z)),      Y_n=Σ_{r≤5^N} d_r w_r.

The tail on |z|=1/8 costs at most (3/4)5^(−4N/3) before coefficient extraction and at most 8^N times that afterward. Under RH the local reciprocal estimate in Run 108 FOUR F43 on |z|=1−1/N bounds the filtered series by 2^(−m) exp(O(log² N)), tending to zero. Otherwise the leading poles in (4) have the same mapped positions as in §4. A pole of order e contributes a leading constant times λ^n H(λ)n^(e−1)/(e−1)! with relative error O((1+m)/n). This follows by expanding the binomial coefficient of the pole and differentiating H for powers of the shift index. The nonzero leading constants are bounded uniformly away from zero by (4). The successive comparisons by |1−λ²|, |1+λ| and |1+iλ| leave a unique winner. Each filter length dominates log n, so fixed differences of pole order cannot change the selection. Thus |Y_n|=L^(n+o(n)) off RH.

For integer weights approximate log r with error ≤2^(−8N) and round each component of 2^(4N)w_r down to obtain g_r. The generating function is r^(−3)exp(−6z log r/(1−z)). On |z|=1/8 the logarithm error costs O(2^(−8N)r^(−3+6/7)), summable over r. Extraction and rounding together cost O(2^(−5N))+√2(5/16)^N after normalization. The resulting comparison is

    |Σ_{r≤5^N} d_r g_r|² < 2^(8N).                                  (5)

Cauchy's estimate on circles tending to the unit circle gives |w_r|≤2^(−m). Flipping at most 2^(m−3) recorded signs changes Y_n by at most 1/4. For a perturbation whose cumulative sums have modulus ≤D, differentiation with respect to log r on |z|=1−1/N bounds the weight derivative by 24N·2^(−m). Summation by parts gives total error O(DN²2^(−m)). Thus arbitrary permutations inside successive blocks of length ≤2^(m/2−1) preserve the eventual decision in (5). Both results concern changes to the recorded steps after generation. Feedback into the walk would change the source in (4).

### 6.2. Expanding the disk

Let n≥8, R=2^n, b=bitlength(n)+4, a=b² and N=(b−1)(b−2)floor(n log 2). Define

    s_a(z)=1/2+a(1+z)/(1−z),      C_j=[z^j] Σ_{r≤R} d_r r^(1−2s_a(z)).

For either fixed sign the logarithm to base two of max(1,max_{1≤j≤N} ±C_j), divided by n, tends to D=2Θ−1. Here is the argument of Run 108 FOUR F47–48.

On |z|=1−1/b the omitted tail through order N costs at most (1−1/b)^(−N) R^(1−b)/(b−1)≤1/(R(b−1)). On |z|=1−(D+ε)/a the real part of s_a is at least Θ+ε/2 and |s_a|=O_ε(a²). The local reciprocal bound at this fixed separation gives polynomial growth in a. Cauchy therefore bounds the coefficient by a polynomial times exp((D+ε+O_ε(1/a))j/a) plus the tail error. Since N/a∼log R this gives the upper rate.

For β=Re ρ>1/2 take α=(ρ−1/2−a)/(ρ−1/2+a) and g(s)=(s−1)ζ(s). Let P be the Taylor polynomial of W composed with s_a through degree M=N−6n. The function g(W−P) in disk coordinates vanishes through degree M at zero but has modulus bounded below at α by (4). Both g and gW are polynomially bounded in a on radius r=1−ε/a for 0<ε<2β−1. Dividing out the zero at the origin therefore gives

    c_ρ ≤ C_ε a^C (M+2)(1+max_{j≤M}|[z^j]P|)(|α|/r)^(M+1).

Since −log|α|=(2β−1)/a+O_ρ(a^(−3)), the absolute maximum has rate at least 2β−1−ε. Orders below 6n have rate zero. Taking β toward Θ and ε toward zero resolves the absolute maximum.

To recover both signs, center a symmetric binomial average with 2k trials at any k≤j≤N−k, k=6n. Its coefficient integral multiplies the input by z^(−j)((1+z)²/(4z))^k with measure dz/(2πiz). On the circle mapped to Re s=2, put B=(a−3/2)²+t² where t=Im s. The two moduli together are at most exp((3aj−k(a²−3a))/B)≤1. The finite input is bounded by ζ(3) there and |z|>1/2. Approach the tangent point at one by concentric circles inside this mapped disk, using bounded convergence for each fixed order. Thus the average is bounded absolutely. At a large reading the central weight is at least 1/(2k+1), forcing an opposite sign of the same exponential rate within k steps when D>0. Prefix disturbances of size R^o(1) contribute only subpower error by summation by parts on radius 1−1/N, since the logarithmic derivative of each input power costs O(aN). This preserves both limits.

At n=12 the 4096 recorded bits gave 336 nonconstant orders. Divide each tabulated extremum by 68719476736 to obtain its measured value.

| input | maximum order | maximum | minimum order | minimum |
|---|---|---|---|---|
| ordinary M |290|76716282922|289|−69255650251|
| consecutive pairs |329|42304600970|327|−38502337144|
| paired, each 16 reversed |180|45065460745|240|−43818781270|
| constant +1 |334|212549201603|335|−208755770329|
| alternating, first −1 |254|36478608483|180|−36406088913|

The initial reversal routine indexed one position too low for indices other than multiples of sixteen and stopped before output. The corrected routine reverses zero-based indices by XOR with 15 within each block. In table order the positive maximum minus one gave native signs +1, −1, −1, +1, −1. All five comparisons completed without a control_outcome field. The constant input adds a pole at one to W, while alternation removes it. The finite unit comparison differs from the asymptotic threshold 2^floor√n, which uses the stronger RH estimate exp(O(log² n)) on radius 1−1/N.

## 7. Two prime grids with different height ranges

### 7.1. High frequencies on a short prime prefix

For positive integer n put b=bitlength(n), X=2^(b²), T=2^n, σ=1/2+1/b and Δ=b^(−3). Define

    P_X(s)=Σ_{p≤X}(log p)p^(−s)−∫₁^X u^(−s) du,
    C_±=max(1,max_{0≤j≤T/Δ} ±Re P_X(σ+ijΔ)).

**Theorem 4.** For either sign log C_±/log X tends to Θ−1/2. The comparison 4C_±<n holds eventually on RH and fails eventually otherwise.

The twisted prime estimates in Run 108 FOUR F121 give the upper exponent. In detail, adjoining higher powers gives Q_X with the von Mangoldt weights in place of the prime weights. The change costs O(b) by partial summation at squares and absolute convergence for powers at least three. For Θ+ε<1 the twisted cumulative discrepancy through v≤X is bounded by

    O_ε(v^(Θ+ε)(1+log v)^3(n+log v)).

This follows from the shifted Perron estimate there, uniformly through T. For Θ+ε≥1 absolute summation suffices. Since log n=o(log X), partial summation gives the required upper exponent. For the sharper threshold we use the critical boundary estimate of F120–123, which gives respective upper limits of C_±/n at most (log 2)/5 and (log 2)/3 on RH. Both are strictly below 1/4. An exponent of zero alone would not determine this comparison.

Here is why missing one sign and missing points between samples do not lower the exponent. The Fourier measure of P_X on the σ-line is real, supported on [0,log X], with total variation O(√X poly(b)). For fixed positive a in a compact subinterval of (0,∞), let p_a(t)=a/(π(a²+t²)). Uniformly for |t|≤T/2,

    Re P_X(σ+a+it)=Δ Σ_{|j|≤T/Δ} p_a(t−jΔ) Re P_X(σ+ijΔ)+o(1).

For each frequency v in the support, periodization gives alias error bounded by Σ_{k≠0} exp(−a|v+2πk/Δ|). Its exponential decay in b³ dominates the total variation. The discarded tails cost O(√X poly(b)/T). The weights are positive with sum 1+o(1) by the zero-frequency calculation, and conjugation supplies the negative heights. Thus either observed sign gives the corresponding upper bound in the interior.

Fix a zero ρ with β=Re ρ>σ₀>1/2. Use disks centered at 2+it of radius 2−σ₀+(σ₀−1/2)/3 for |t|≤T/3. Absolute summation bounds the center values. Borel–Carathéodory applied to the chosen sign of P_X then gives |Q_X(σ₀+it)|≪_{σ₀} C_±+b. With g=(s−1)ζ consider

    exp(s²) X^s (g(s)Q_X(s)+g′(s)).

The Gaussian permits absolute estimates beyond the height range. On the left line the bound is O_{σ₀}(X^σ₀(C_±+b)). On a fixed line B>2 the omitted tail in the logarithmic derivative gives O_B(X log X). At a zero of order k the derivative of order k−1 is exp(ρ²)X^ρ g^(k)(ρ). Three-lines and Cauchy on radius 1/log X therefore give, writing u=liminf log C_±/log X,

    β ≤ (B−β)(σ₀+u)/(B−σ₀)+(β−σ₀)/(B−σ₀).

Let B tend to infinity, σ₀ decrease to 1/2 and β approach Θ. The lower bound follows, and when Θ>1/2 the positive exponent dominates log n/log X. This grid uses exponentially many heights in n.

### 7.2. Heights tending to zero

Now X runs through integers, L=log X, d=ceil(4L/log L) and t_j=πj/L for j=1,…,16d. Take either family

    M_j=Σ_{n≤X} μ(n) cos(t_j log n),
    P_j=Σ_{p≤X}(log p)[sin(t_j log p)+t_j cos(t_j log p)].

For U=M or P and either sign, log max(1,max_j ±U_j)/L tends to Θ. In fact on each block of length comparable to L/log L in |j|≤CL for fixed C, all but a vanishing fraction have absolute exponent within any prescribed positive tolerance of Θ. The fraction of steps failing to alternate in sign tends to zero.

The phase t_j makes X^(it_j) real. The imaginary part of (it_j−1)n^(−it_j) is exactly the prime kernel, so the integral main term drops out. For the lower bound set F_X(s)=Σ_{n≤X}μ(n)n^(−s), G_X(s)=Σ_{n≤X}Λ(n)n^(−s) with Λ the von Mangoldt function, and

    A_X=X^s(gF_X−(s−1)),
    C_X=X^s((s−1)(gG_X+g′)−g),
    C₁(s)=(2s−1)g(2s)C_X(s)−(s−1)g(s)C_{√X}(2s),
    D₁(s)=g(s)(2s−1)g(2s).

At s=it form the symmetric average of A_X(s)g(−s) and its reflection s↦−s for M. For P take the difference of C₁(s)D₁(−s) and its reflection divided by 2i. These are entire functions of t, real on the real axis. At sample sites they equal (−1)^j U_j times |g(it_j)|² or |D₁(it_j)|² respectively, with errors O(1) and O(X^(1/3)(1+L)²). Indeed the √X subtraction cancels every prime square. This gain matters at Θ=1/2. Both multipliers stay bounded above and away from zero on fixed real height intervals.

On |t|≤√L both entire functions are bounded by X^(Θ+o(1)) by Run 108 FOUR F131. This estimate splits the Dirichlet sums at Re s=Θ+η, using the cumulative Möbius and prime discrepancy bounds on the left and the convergent tails on the right, then sends η down to zero. The gamma growth on the disk costs exp(O(√L log L)). Consequently the degree ceil(aL/log L) Taylor polynomial for any fixed a>0 has error X^(Θ−a/2+o(1)) on fixed disks, including fixed derivatives.

If a positive fraction of sites in a block had |U_j|≤X^(Θ−ε), choose a small enough to interpolate the polynomial from that many sites. At degree m the Lagrange denominators for ordered sites are bounded below by (π/L)^m i!(m−i)! at index i. Thus evaluation on any fixed disk costs at most exp(O(m log(L/m)+m))=X^o(1), including fixed derivatives on smaller disks. This bounds the entire function there by exponent at most max(Θ−ε,Θ−a/2,1/3). Choose a zero ρ of order k with real part above that maximum. At t=−iρ the symmetric Möbius expression has modulus |X^ρ(ρ−1)g(−ρ)|/2. The prime expression has derivative of order k−1 of modulus

    |X^ρ(ρ−1)(2ρ−1)g(2ρ)g^(k)(ρ)D₁(−ρ)|/2.

The fixed factors are nonzero by the zero-free line at one and the functional equation. Both contradict the interpolation bound. The matching upper exponent follows from partial summation of the same cumulative estimates. Outside the negligible small sites the real polynomial has sign (−1)^j times the observed sign, taking ε<min(a/2,1/6). At most m steps can involve a polynomial sign change. Sending a down to zero gives alternation in proportion. Thus either sign occupies half the block at full rate. The absolute median tolerates an arbitrary changed fraction strictly below one half, and the signed upper quartile tolerates a changed fraction strictly below one quarter.

## 8. When a second scalar is useful

Fix an integer w≥2 first. For positive integer R take l=wR, X=2^(l+floor√R), D=X⁴ and the largest nonnegative integer b_n with X b_n^R≤nD^R. Define

    A=Σ_{n≤X} μ(n)(D−b_n)^l,
    B=w Σ_{n≤X} μ(n)b_n(D−b_n)^(l−1).

The condition A²+B²<XD^(2l) at arbitrarily large R for each of arbitrarily large w is equivalent to RH. In particular this assertion takes the R limit first.

To see why the derivative helps, consider

    V(x)=Σ_{n≤x} μ(n)(1−(n/x)^(1/R))^l,
    K(s)=(1/s)∏_{j=1}^l j/(j+Rs).

The two integers divided by D^l approximate V(X) and XV′(X) within O(wlX/D) by the mean value theorem. Mellin inversion of the beta integral gives multipliers K and sK against X^s/ζ(s). Choose T in [100w,101w] avoiding zero ordinates. The horizontal and far-tail errors are O_w(X²100^(−l)) by the product. On a fixed vertical segment at σ>1/2 avoiding zeros, the product is at most (w/(w+σ))^l. On RH one can choose σ sufficiently close to 1/2 to have 2^(σ−1/2)w/(w+σ)<1, giving two o(√X) readings.

Otherwise choose a zero with real part θ>σ>1/2. For sufficiently large fixed w the contour crosses it. At each crossed zero ρ=β+iγ of order e the leading exponential rate in R is the real part of

    f(s)=ws log 2+w log w+s log s−(w+s)log(w+s).

Indeed K(s)=RΓ(1+wR)Γ(Rs)/Γ(1+R(w+s)). Stirling's formula on a small disk gives the residue a nonzero leading constant times R^(e−1/2) exp(Rf(ρ)+ρ floor(√R) log 2), with relative error O_w(R^(−1/2)). The leading derivative f′(ρ) has nonzero imaginary part. The cost wβ log 2−Re f(ρ)=∫₀^w log|1+ρ/u|du is O_ρ(log(2+w)) at a fixed zero, so the chosen zero eventually beats the vertical edge. Order by Re f and then β. At fixed β the cost increases strictly with |γ|, leaving one conjugate pair. If its complex contribution is z, the two real readings have leading vector (2 Re z,2 Re(ρz)). Its norm is comparable to |z| because γ≠0. Thus the threshold eventually fails for every sufficiently large fixed w.

### 8.1. Removing the derivative by changing the cutoff

Use X=2^l floor(2^√R), placing the floor outside the exponential, and retain only A²<XD^(2l). On blocks [N,N+H) with √N=o(H) and H≤N the success fraction tends to one on RH at each fixed w and to zero otherwise for all sufficiently large fixed w. In the latter case the normalized leading term becomes

    cos(aR+b√R+c)+o(1),     a=Im f(ρ),     b=γ log 2≠0.

The threshold divided by the leading amplitude tends to zero. For a fixed nonzero integer Fourier harmonic the successive phase increments are monotone. They stay away from multiples of 2π or have distance comparable to N^(−1/2) in the resonant case. Summation by parts using the reciprocal of the exponential increment minus one costs O(√N) in either case. The block length assumption gives uniform distribution, hence the stated density by shrinking neighborhoods of the two cosine zeros.

An integer substitute for floor(2^√R) is the largest q with q^(R²)≤2^floor(√(R^5)). This gives log q=√R log 2+O(R^(−2)). Retain the next term in the residue, a relative correction (e−1)log 2/(√R f′(ρ))+O_w(1/R). Success forces the corrected phase within O_w(1/R) of π/2 modulo π. Two successes a fixed gap g apart would require ga+gb/(2√R)+O_w(1/R) within O_w(1/R) of πℤ. Even at exact resonance ga∈πℤ this is impossible eventually. Thus every fixed gap disappears among late successes in this branch.

### 8.2. A quadratic reading without nested limits

For even l take X=2^l, w=max(2,floor(log₂ l)), R=ceil(l/w). Use the same V with these l,R. Run 108 FOUR F7 gives a rational polynomial Q of degree at most l² approximating V(X exp z) within 2^(−l) on 0≤z≤1 for large l. Write Q=Σ q_i z^i. Then

    H_l=Σ_{i,j} q_i q_j/(1+i+j)=∫₀¹ Q(z)² dz,
    max(1/2,log(1+H_l)/(2l log 2)) → Θ.

Moreover H_l<2^l at unbounded even l exactly on RH. We detail the logarithm convention since the prior intermediate estimates specify w≤log l and the final choice uses base two.

The positive grid in Run 107 FOUR F47 samples V at X exp(−jh) with h=log(1+1/w²), 0≤j≤w³. At any fixed zero of real part θ>1/2, chosen lowest on its vertical line, the argument there gives a grid maximum of each sign ≥X^(θ−o(1)). It uses positive shifts to annihilate all other crossed conjugate pairs, with total shift O(log²(2+w)+wh log(2+w))=o(w). At the target the kernel has log cost O_ρ(R(1+log(1+w)))=o(l). On RH the first R factors give exp(−cR) damping and the reciprocal costs exp(O(log(2+w)log l)) up to height 100w. Each estimate holds for w→∞ with w=O(log l), giving uniform o(√X) on RH also for 0≤z≤1.

Off RH, on [−w,1] the crossed residues form an exponential polynomial P with d=O(w log(2+w)) modes counting multiplicities and error X^(σ+o(1)), 1/2<σ<θ. Put B=440dw. The vector of derivatives P^(j)/B^j for j<d grows by at most exp(Bt) over distance t. Indeed the characteristic equation has roots of modulus ≤110w, and the last row after division by B has norm at most (1+110w/B)^d−1<1/2. If d sites spaced by δ in an interval of length ≤1/B have |P|≤Y, interpolation and Rolle's theorem give

    sup_{[−w,1]} |P| ≤ 2d d! Y δ^(1−d) exp(B(w+1)).

For this estimate the interpolating polynomial has scaled derivatives bounded by d d! Y δ^(1−d). Each derivative of the error through order d−1 has a zero in the interval, so successive integration bounds the scaled error by sup |P^(d)|/B^d, at most half the local vector supremum. Absorb this term before transporting. Taking δ=exp(−√l) and Y=2X^(θ−ε) for 0<ε<θ−σ contradicts the grid lower bound, since d√l+B(w+1)+log(d!)=o(l) for every w=O(log l). Thus the small sites in [0,1] are covered by O(d ceil B) intervals of radius δ, with total length tending to zero.

The rational approximation in F7 uses the vertical line at two with step 1/l and truncation at 100w. The periodization error is O(X^(5/2)/(exp(πl)−1)) and the tail is O(X²100^(−l)). Using 10l terms of the Euler-transformed eta series costs O(2^(−10l)exp(O(w))) in error before multiplication by X². The Taylor approximations of degree l² have arguments O(l log l). These estimates too allow w=O(log l), including the specified base-two choice. Integrating the squared polynomial now gives the lower exponent from the complement of the small intervals. The upper estimate follows by shifting to any fixed line right of Θ, or absolute summation for Θ=1. On RH uniform o(√X) gives the strict comparison.

### 8.3. Removing signs and preserving a failed calculation

Replace μ by |μ| in both sums of §8. The first kernel has integral XK(1) with K(1)=1/binom((w+1)R,R). Monotonicity and the positive lower density of squarefree integers bound the first normalized sum between cXK(1)−O(1) and XK(1) up to rounding. The derivative kernel is unimodal with maximum ≤w and the same integral, giving an upper bound XK(1)+O(w). Stirling reduces the comparison to

    I(w)=(w+1)log(w+1)−w log w   versus   w log 2/2.

The derivative of I(w)/w is −log(w+1)/w². Comparing (w+1)^(2w+2) with 2^w w^(2w) at 9 and 10 gives eventual passage for 2≤w≤9 and failure for w≥10. The following twin measurements are floors of 10^12 times the squared ratio to threshold.

|w|R|X|signed|unsigned|
|---:|---:|---:|---:|---:|
|2|2|32|5260726753|134970005456|
|2|4|1024|30961956|3421149593|
|2|8|262144|936|370107|
|3|3|1024|152235374|17327574402|
|3|6|1048576|23975|43734441|
|6|3|524288|3436864|219776301701|
|8|2|131072|24733615|4146187706921|
|9|2|524288|6774970|10741048694569|
|16|1|131072|30473616|335302895441992|
|10|2|2097152|1785212|29054693444550|

All ten signed measurements passed. The unsigned cases (8,2) and (9,2) failed despite eventual passage at those fixed w. The scalar experiment in §8.1 uses a different cutoff and omits B. Its corresponding signed and unsigned floors are

| w | R | X | S | U |
|---|---|---|---|---|
|6|2|8192|256264016|375503992808|
|6|3|786432|2496197|164956885148|
|10|1|2048|1843856210|6362215021550|
|10|2|2097152|1784719|14529849138448|

Seven direct scalar comparisons completed. Only the two w=10 unsigned comparisons gave positive signs. FOUR_SCALAR_6_3_S returned FAILED with OverflowError during integer-to-float conversion. Its exact floor gives the strict upper bound 2496198/10^12 on the ratio. FOUR_SCALAR_6_3_S_BOUND returned COMPLETED with EXACT_SIGNED_LOG sign −1 against unity. Neither task had a control_outcome field. The bound recovers the original decision without changing the threshold.

## 9. The remaining arithmetic question

The neighbor comparison in §1 has a useful exact interpretation. Write x=j/N, T_m=P_m(x+1/N)/P_m(x) and S_m=Σ_{n≤m}a_n P_n(x). Then T_m decreases positively and summation by parts gives

    U_{j+1}/(N^X X!) = T_X S_X + Σ_{m<X}(T_m−T_{m+1})S_m,
    T_m−T_{m+1}=T_m/(N(m+1)−j).

Here the sum starts at one. Assign mass 1−T₁ to S₀=0 to complete the probability weights. For S_X≠0 define

    D=(1−T₁)+Σ_{m<X}(T_m−T_{m+1})(1−S_m/S_X).

Equation (1) holds exactly for 1/3<D<5/3. When S_X=0 it never holds. Thus the independent arithmetic target is to show directly for either coefficient choice that for every positive integer d some N≥d has dH_N<N. Equivalently one may seek Σ m_j(m_j+1)≤n^(1+o(1)) along an unbounded sequence for either digit sign. The established limits explain the equivalence. Deriving either inequality independently from the signed sums or the digit comparisons remains open.

### Source register

The complete path register is in Run 109 FOUR M4.1–3,13,39,43,49–51,54,70,73. Sections 1–3 and 9 use Run 108 FOUR F132–136 and F170–176 with THREE T82–87. Sections 4–6 use FOUR F10–29 and F41–49, including `bitread_initial.py`, `bitread.py`, `streams_12.json`, `bits_12.json` and `bits.log`. Section 7 uses F120–131. Section 8 uses Run 107 FOUR F47–50 with `twin.py` and `twin.jsonl`, and Run 108 FOUR F1–9 with `scalar.py`, `scalar.log` and `bound.json`. M4.43 retains both the failed direct comparison and the upper-bound return. The independent sign-language comparison is in companion C2.

<a id="four-draft-F6"></a>
<!-- F6 · manuscripts/F6.md -->

# Short certificates for finite zero counts

Sean Brady  
26 December 2026

## Abstract

A sign scan on the critical line gives a lower bound on the number of zeros. A horizontal argument bound can turn that lower bound into a complete count. At height 16384 a linear interpolation estimate on the original mesh was inconclusive. We obtain a positive certificate using every third point of that same mesh. At height 65536 we retain every sixteenth point and rotate the real functional to accommodate a negative real part at the critical endpoint. The two horizontal checks use 65 and 49 readings respectively. Combined with the vertical brackets and phase estimates they certify counts of 17905 and 86078 simple positive critical ordinates. A complementary positive residual method uses seventeen centers to check completeness above height 22 through 104.

## 1. Separating discovery from completeness

Let N(T) count nontrivial zeros of ζ with positive imaginary part through T, with multiplicities. At a regular height use the continuous phase θ(t)=Im log Γ(1/4+it/2)−(t/2)log π starting at zero. Then Z(t)=exp(iθ(t))ζ(1/2+it) is real. Each disjoint interval with opposite endpoint signs contains at least one zero. To match this count from above we use

    N(T)=1+θ(T)/π+arg ζ(1/2+iT)/π.                                  (1)

The argument is continued from the right. If the whole horizontal image stays in a fixed open half-plane containing one, its argument lies in an interval of length π. Integrality can then determine N(T). Equality with the disjoint bracket count gives simplicity and excludes missed zeros, including ones away from the line.

We take the certified data of Run 108 FOUR F36–40 and F156–163 as inputs. The changes here are to the amount of data needed for completeness and the interpolation estimate. All retained vertical discovery data continue to enter the count.

## 2. Seventeen centers for the low band

The low-height inputs are the two-moment exclusion through 22 and enclosures of 31 distinct simple critical zeros of positive ordinate through 104, with radius 10^(−15). Include their conjugates. Put a=3/2, z=ρ−1/2−it=x+iy, Q=1−z²/a² and

    R(t)=Σ_ρ Re(Q^(−4)).

The sum runs over all nontrivial zeros with multiplicity. For |x|≤1/2, maximizing 2|xy|/(a²−x²+y²) in y gives |arg Q|≤arcsin(1/3). Thus the real projection factor is at least cos(4 arcsin(1/3))=17/81. Contributions beyond the band have the same sign.

For clarity, define C_j as the sum over zeros of the real parts of (a/(2+it−ρ))^j. The first real sum converges absolutely as do the higher ones. In particular C₁=a Re(ξ'/ξ)(2+it) for the completed entire ξ, by the symmetric logarithmic derivative. The four affine readings in F38 remove the trivial zeros for j≥2 and include the gamma correction for j=1. Partial fractions at ±1 of (1−u²)^(−4) have coefficients binom(7−j,3)/2^(8−j) at each sign. Reflection across the line makes their real sums equal, giving

    R(t)=2(5C₁/32+5C₂/32+C₃/8+C₄/16).                              (2)

Subtract certified lower contributions of the listed zeros from an upper bound on R(t). An unlisted zero off the line brings its reflected mate at the same height. A critical zero has projection factor one. Either possibility therefore contributes at least (34/81)|Q|^(−4) per missing group.

**Lemma 1.** Every missing group within 5/2 of the center contributes more than 29/10000.

For |y|≤9/4 the triangle inequality gives |Q|≤1+4(1/4+81/16)/9<17/5. For 9/4≤|y|≤5/2,

    |tan arg Q|≤|y|/(2+y²)≤36/113.

At this upper endpoint 1−8u²/(1+u²)² exceeds 8/25, giving the improved projection bound. The maximum of (9/4+y²−x²)²+4x²y² in this region occurs at x²=1/4 and y²=25/4 by differentiation. Hence |Q|<96/25. The two lower bounds (34/81)(5/17)^4 and (16/25)(25/96)^4 both exceed the stated threshold.

Take the sixteen centers 24,29,…,99. Their windows cover [22,101.5], and the largest retained upper residual is 0.00273136371059616843. At 102 use radius two. Here |Q|<3 and the bound (34/81)/81 exceeds the residual 0.00337119165941338111. These windows cover the rest through 104. Positivity excludes every missing group. The earlier deletion check had minimum omitted-pair lower bound 0.66460314831708887598 at center 92.

## 3. A local polynomial certificate

Let f be a real horizontal functional on [1/2,2]. For N+1 equally spaced nodes with spacing h, suppose the observed values v_i have absolute errors at most ε. Write D for a uniform bound on |f^(8)|/8!. In cell r, numbered from zero, take the eight consecutive nodes starting at

    s=min(N−7,max(0,r−3)),        a=r−s.

Here a is a local integer offset. In units of h the cell coordinate is a+u with 0≤u≤1. Define weights

    w_kj = [z^k] ∏_{0≤b≤7,b≠j} ((a−b)+(a+1−b)z)/(j−b) / binom(7,k),

where the final binomial divides the whole coefficient. For k=0,…,7 form

    L_rk = Σ_j w_kj v_{s+j} − ε Σ_j |w_kj|
           − D h^8 (a+1)! (7−a)!/4.                                (3)

**Theorem 1.** If all L_rk are positive then f is positive throughout the segment.

Indeed substitute u=z/(1+z) in each Lagrange cardinal polynomial and multiply by (1+z)^7. The displayed weights are exactly its coefficients in the Bernstein basis binom(7,k)u^k(1−u)^(7−k). These basis functions are nonnegative and sum to one. The first two terms in (3) bound the corresponding coefficient of the true nodal interpolant from below even for dependent sample errors. For the remainder, the two cell endpoints contribute u(1−u)≤1/4 to the absolute product of distances in grid units. The factors to the left are bounded by 2 through a+1 and those to the right by 2 through 7−a. The real interpolation remainder formula now gives the last term of (3). This also covers both boundary cells without any extrapolation.

## 4. Recovering the coarse scan

On disks of radius 1/4 about the segment the retained Euler–Maclaurin bounds for |ζ| are 1200 at 16384 and 3300 at 65536. Cauchy's estimate therefore allows D=1200·4^8 for Re ζ in the first case and D=4670·4^8 for Re ζ+Im ζ in the second, using 3300√2<4670.

At 16384 the original step 1/128 gave minimum real component about 0.03075289. The linear error allowance 38400/(8·128²) alone exceeds this minimum. A subsequent 1537-point refinement at step 1/1024 certified positivity. Returning to the original data, keep every third node, so h=3/128 and N=64. With ε=4·10^(−6) the minimum of all 512 values in (3) is

    24461858869342957629/1125899906842624000000 > 0.0217.

At 65536 the real part at 1/2 is negative. Use the rotated functional Re ζ+Im ζ. Keep every sixteenth original node, giving h=1/32 and N=48. With ε=8·10^(−6) the minimum of all 384 values is

    456049507788636972253/18014398509481984000000 > 0.0253.

Both minima occur at cell zero, coefficient zero. Each computation uses rational arithmetic after the original sample reconstruction. The counts of retained nodes are sufficient counts. Optimality among possible meshes is open.

## 5. Vertical brackets and corrected phase

The retained evaluations sum n^(−s) through M−1 and add

    M^(−s)[M/(s−1)+1/2+Σ_{j=1}^8 B_{2j}(s)_{2j−1}/((2j)! M^(2j−1))],

where the subscript on s denotes the rising factorial. The remaining integral is bounded using the Fourier series for periodic B₁₆. The complex phase recurrence advances by multiplication by an approximation to exp(−i log(n)/h) for height index k at t=k/h. The accumulated sum and the M-th term are stored separately. The following table lists the bracket counts, with the first row supplied by §2.

| Height band | M | Vertical spacing | Additional brackets or enclosures | Cumulative |
|---|---:|---:|---:|---:|
| 0–104 | — | — | 31 | 31 |
| 104–4096 | 4096 | 1/32 | 3542 | 3573 |
| 4096–16384 | 8192 | 1/64 | 14332 | 17905 |
| 16384–32768 | 16384 | 1/64 | 21519 | 39424 |
| 32768–49152 | 24576 | 1/64 | 22883 | 62307 |
| 49152–65536 | 32768 | 1/64 | 23771 | 86078 |

For the first two scans the arithmetic scale was 2^56. For the last three the scale was 2^60. The original analysis at the new scale retained a bit-length shift of −57 when reducing a logarithm. This allowed an argument outside the range for the stated atanh remainder and gave 32519 apparent changes in the first new band. The raw sums contained no θ evaluation. Applying a shift of −61 to the same inputs restores the mantissa to [1,2) and gives the corrected last three rows. The initial 32519 is superseded.

At the higher scale the retained bound per term including horizontal advancement is (7·2^22+10+768·4000)/2^60. Summing through 32768 costs less than 10^(−6). The order-sixteen remainder costs less than 6·10^(−7). Correction and final rounding fit within the total allowance 4·10^(−6) per component. The detailed bounds for the lower scales and the reduction of θ are in Run 108 FOUR F157–159 and F162. To decide a sign choose the nearest multiple jπ/2 to the approximate θ. The phase error is below 0.021 radians, so the true difference is at most π/4+0.021. The real part of i^j ζ has the sign of Z because the cosine of this difference is positive. One can thus retain certified signs by testing the appropriate component against its error bound.

## 6. Completing the counts

For σ≥2 the inequality |ζ(σ+iT)−1|≤ζ(2)−1 bounds even the rotated functional away from zero since √2(ζ(2)−1)<1. At 4096 the original 97 readings have minimum real part 87670285939992330/2^56. Subtracting 4·10^(−6) and 22400/(8·64²) leaves a positive margin. Here 22400 is twice the disk bound 700 divided by (1/4)². At 16384 apply §4. The argument at both heights lies in (−π/2,π/2). The phase estimates give θ within π/4 of 3572π and 17904π respectively. Equation (1) gives precisely 3573 and 17905.

At 65536 positivity of the rotated functional gives the argument interval (−π/4,3π/4). The corrected phase satisfies 86076.30<θ/π<86076.40 including the angular allowance. Thus 86077.05<N(65536)<86078.15. The unique integer 86078 equals the last cumulative bracket count. This completes the count and the simplicity assertion.

### Application to terminal energy

A conjugate critical pair bracketed above by ordinate b contributes at least 1/(1/4+b²) to the sum of real reciprocals. Rounding these bounds down in units of 10^(−18) gives 23070042195568044 such units through 65536. The total budget is 1+γ_E/2−log(4π)/2. At 4096 the original upper estimate left 0.000352453133236896, above 1/3000. Retaining the harmonic remainder H_n−log n−γ_E≥1/(2(n+1)) at n=4096 improves the budget by 1/16388. With the full bracket list the remaining upper bound is

    26301904935180933/1024250000000000000000 < 0.00002568.

Each possible strict right-edge zero ρ contributes (2 Re ρ−1)/|ρ|² to the sum bounding the squared terminal cosine in F2, at most Re(1/ρ). This explains why a finite census supplies an unconditional asymptotic angle bound. The location of zeros above the census remains open.

## 7. Reproduction record

The Run 109 index entries M4.44–48 give the relative source paths and native receipts. In particular:

* `mesh108.py` selects the residuals in `mesh108.tsv`. The initial `mesh108_initial.py` parsed a three-field maximum summary as a two-field observation. Five wrappers encountered missing files before submission. Filtering measurement rows restored the inputs. The five comparisons FOUR_109_MESH_ANGLE, FOUR_109_MESH_INNER, FOUR_109_MESH_OUTER, FOUR_109_MESH_MAIN and FOUR_109_MESH_LAST then returned COMPLETED with EXACT_SIGNED_LOG sign 1.
* `rescue.py` and `horizontal.py` produce `rescue.tsv` and `horizontal.tsv` from the original horizontal data. Each row retains the cell, coefficient, nominal value, noise allowance, remainder and lower margin. FOUR_109_TOP65 and FOUR_109_TOP49 check the respective minimum margins. Both returned COMPLETED with EXACT_SIGNED_LOG sign 1. These seven ordinary comparisons have no control_outcome field.
* The Run 108 FOUR directory contains `scan4096.brackets`, `scan8192.brackets` and the corrected `cert16384.brackets`, `cert24576.brackets`, `cert32768.brackets`. The corresponding high-band raw sums are `high16384.dat`, `high24576.dat`, `high32768.dat`. The corrected analysis uses `cert60.py` and `verify60.py`. The earlier high-band brackets and logs remain indexed separately in M4.48.

<a id="four-draft-F7"></a>
<!-- F7 · manuscripts/F7.md -->

# Adaptive identification of sparse spring changes

Sean Brady  
26 December 2026

## Abstract

Consider a path with known positive masses, wall springs and reference internal compliances. For at most k changed internal links, k≥3, one full endpoint response at a positive Laplace rate followed by at most k−2 adaptive scalar observations determines the final positive chain. We give an explicit finite menu for every adaptive choice. Even a prescribed narrow band can supply that menu for exact observations. On a unit chain with at least 2k+1 masses any fixed k−1 rates permit a reflected ambiguity. We compare these results with a fixed design using a stiffness ceiling and with local inversion from Taylor and sinusoidal data. For the linearized quadrature experiment we derive a sharp signed inverse norm over a range of Fourier grids.

## 1. What the endpoint experiment measures

Number the masses 1,…,n and write M=diag(m_i). The internal link j between j and j+1 has compliance r_j and stiffness κ_j=1/r_j. Wall compliances are r₀ and r_n. All parameters are positive. The stiffness matrix K has diagonal κ_{i−1}+κ_i and off-diagonal −κ_i between i and i+1. A change means a difference from a known reference compliance and can have either sign.

At rest, excite each endpoint separately with a unit impulse and record both endpoint displacements. Weighting these records by exp(−sτ) and integrating in time τ gives the endpoint submatrix of (K+tM)^(−1), where t=s²>0. This follows by Laplace transformation of the equations of motion. A full reading uses the two columns. A left scalar uses just the response at the left endpoint to its own impulse. Multiple rates can use the same records.

For a load vector supported at the ends write F_j=(u_{j+1}−u_j)/r_j. In the coordinates (F,tu) the link and an interior mass contribute respectively

    J(tr)=[[1,0],[tr,1]],          U(m)=[[1,m],[0,1]].

For a measured matrix [[a,b],[b,c]] set p=tm₁+κ₀, q=tm_n+κ_n. The internal transfer from the left to the right is

    T=[[−qb,1−qc],[tb,tc]] [[pa−1,pb],[ta,tb]]^(−1).               (1)

Indeed the initial force is pu₁−f₁ and the final force is f_n−qu_n. The second matrix has determinant −tb. The path cofactor formula gives b=∏_{j=1}^{n−1}κ_j/det(K+tM)>0. Thus (1) is determined, and all known exterior shears can be removed by multiplication by their inverses. The calculations below use exact integrated data.

## 2. A finite menu after one full reading

**Theorem 1.** Let 3≤k≤n−1 and let at most k internal compliances differ from the reference. Set

    D=binom(n−1,k) k^k,       Q=(2n−3) binom(D,2)+1.

After a full reading at any t₀>0, at most k−2 adaptive left scalars suffice. Every adaptive setting can be chosen from the same arbitrary set of Q distinct positive t values excluding t₀. For k=3, if the first reading leaves C≥2 distinct candidates, the second setting requires only (2n−3)binom(C,2)+1 available values. For one candidate no second reading is needed.

### 2.1. Three sites at a time

Pad a proposed support to k positions, allowing zero changes. First take three positions i<j<l. The stripped transfer is

    J(t r_l) R J(t r_j) L J(t r_i),

where R and L are known between-site products. Each contains an upper shear from a positive intervening mass, even at adjacent links. The upper-right entry equals

    (RL)₁₂ + t R₁₂ L₁₂ r_j.                                        (2)

It fixes the middle compliance. Put B=R J(t r_j)L. The upper-left entry of the stripped transfer is B₁₁+t B₁₂ r_i and the lower-right is B₂₂+t B₁₂ r_l. As B₁₂>0 these fix the outside pair. The fourth entry is determined by unit determinant. Reject nonpositive solutions and merge identical chains obtained by padding. There is at most one survivor per triple.

### 2.2. How many settings can collide?

For the trailing principal block starting at i let g_i(t) denote its first diagonal inverse entry. The Schur complement gives

    1/g_i=t m_i+κ_{i−1}+κ_i−κ_i² g_{i+1},       g_{n+1}=0.

Since g_{i+1}=O(1/t) at infinity, the constant after subtracting t m_i recovers κ_i once κ_{i−1} is known. Rearrangement then recovers g_{i+1}. Starting at the known left wall, the rational function g₁ determines the whole chain.

The numerator of g₁ is the trailing cofactor of degree n−1, the denominator the full determinant of degree n. The leading coefficients depend only on the masses. For two distinct chains the cross difference is a nonzero polynomial of degree at most 2n−2 because the leading products cancel. The denominators never vanish at positive t. All survivors agree at t₀, consuming one root. Each pair therefore forbids at most 2n−3 additional settings. Testing the candidate functions before measuring gives the claimed menu for a finite set of C candidates.

### 2.3. More than three changes

On each padded support leave k−3 coordinates free and solve for three positions as in (2). All factors outside those three are now known functions of the free coordinates. The denominators stay nonzero for positive admissible solutions. Thus the solutions lie on a rational graph of dimension at most k−3. More precisely the graph over the nonvanishing denominator locus has irreducible complex closure. The three equations for entries 12, 11 and 22 have degrees at most k, since each unknown shear occurs once. On that locus they give exactly the successive solves. The graph closure is a component of their intersection and has degree at most k³ by Bézout's inequality. Components confined to a zero denominator cannot contain an admissible solution of these solves.

Keep a cover by irreducible pieces containing admissible candidates. Discard empty pieces and retain a single point for each piece with only one admissible candidate. On every remaining piece pick two distinct admissible candidates. By §2.2 a setting outside at most 2n−3 forbidden values for each witness pair separates them. At that setting a scalar reading gives a proper polynomial cut on each active piece. Indeed the determinant and cofactor are multi-affine in the variable stiffnesses because each link contributes a rank-one update. Clearing the product of the variable compliances preserves multi-affinity and gives degree at most k. A witness pair with different readings ensures that the equation is nonconstant in the sense needed for a proper cut, whatever value was observed.

Each cut lowers active dimension by at least one and multiplies the sum of degrees by at most k. Replacing a piece by one admissible point cannot increase that sum. After at most k−3 cuts there are at most binom(n−1,k) k³ k^(k−3)=D points. Intermediate stages have at most D witness pairs, which fit the same menu since D≤binom(D,2). A final scalar separates all distinct surviving points by §2.2. This gives the theorem. The count bounds instrument settings. It does not bound the computational cost of selecting witnesses on algebraic sets.

### 2.4. Twenty candidates on seven masses

On the unit chain with seven masses, change links (1,3,6) by (1,−1,2)×10^(−5). At t₀=1 all twenty triples give distinct positive candidates. The menu bound after this measurement is 11·190+1=2091. At the first trial t=2 all left scalars already separate with minimum gap greater than 8×10^(−10). The planted chain has left response

    18193992124564991/67900806622794973.

Run 105 FOUR F105-82 records exact fractions in `triples.log`, generated by `triples.py` using continued fractions and independent endpoint determinants with a 128-trit matrix check. The menu can lie in any open positive interval because the collision bound counts roots. A quantitative noise tolerance for a chosen interval depends on its actual scalar gaps.

## 3. A fixed schedule and its lower bound

Suppose m_i≥m_* and every final internal compliance is at least r_*, with both bounds positive. Take

    t_l=2·6^(l−1)/(m_* r_*),          1≤l≤k.                         (3)

**Theorem 2.** The k full readings in (3) distinguish any two such chains differing on at most 2k links. On a unit reference chain with n≥2k+1, any fixed list of k−1 positive rates admits distinct positive reflected chains with at most k changes each, even with final compliances at least 1/2.

Propagate (F,b)=(1,0) from the left in two candidate chains, writing b=tu. The oriented area of the two states is preserved by a common mass shear. At a link it changes by t times the compliance difference times the product of the two forces. Equality of transfers makes the final area zero. Thus the differences satisfy a homogeneous equation with positive force products as coefficients. Propagating from the other side supplies a second equation at the same rate.

For each path the force multiplier between successive links is

    1+m(tr+b/F),

where m is the intervening mass and b/F is evaluated before the link. This ratio lies in [0,1/m_*] by the preceding mass shear or the initial condition. Hence the multiplier lies between mtr and mtr(1+2/(tm_*r_*)). It is at least three at the first rate and increases by a factor at least three at each successive rate.

Order right-start rows by decreasing t, followed by left-start rows in increasing t. Keep the d≤2k sites of nonzero difference in physical order and choose d consecutive rows. The resulting positive matrix W satisfies

    W_{i,j+1}W_{i+1,j}/(W_{i,j}W_{i+1,j+1}) ≤ 1/9.

On one side each path supplies a factor at most 1/3. Across the switch of sides the two rows grow in opposite directions. Larger gaps strengthen the inequality. Scale adjacent columns successively by the reciprocal geometric mean of their ratios in rows i and i+1, using columns i,i+1. The resulting ratio is ≤1/3 in row i and ≥3 in row i+1, and the cross inequality extends these bounds away from the diagonal. In each row the off-diagonal sum relative to its diagonal is bounded by two finite geometric tails of ratio 1/3, strictly below one. Hence W is invertible, excluding any nonempty difference support.

For the lower bound choose k links just left of center. A reflection interchanges the two diagonal readings and preserves the cross entry. At the unit chain the derivative of their diagonal difference at site j is a nonzero row factor times sinh((2j−n)u), where t=2 cosh u−2, by the unit-chain current formula of F105-40 and F105-77. For odd n divide by sinh u, for even n by sinh(2u). The successive columns outward from the center become polynomials in cosh(2u) of degrees 0,1,… with nonzero leading terms by the hyperbolic recurrence. Distinct rates give full row rank on the first k−1 columns. The implicit function theorem leaves a nonconstant family of small changes having zero diagonal difference at every prescribed rate. Reflection gives the other candidate, distinct since the chosen support and its reflection are disjoint. Repeated rates impose fewer equations. This establishes both claims and shows the saving of at least one setting in Theorem 1.

### 3.1. Compressing the relative bandwidth

For every c>1 the geometric schedule t_l=t₁ c^(l−1) works for fixed k when Q=t₁m_*r_* is sufficiently large. Indeed for adjacent rows on the same side and selected columns g sites apart, the cross ratio in §3 lies between

    c^(−2g)(1+2/Q)^(−2g)   and   c^(−2g)(1+2/Q)^(2g).

Across the row split the upper bound is (1+Q)^(−4g). Convergence to the model ratios c^(−2g) and zero is uniform in g, since for large Q each geometric base is ≤1/c and the derivatives of all positive integer powers are bounded there by (1−1/c)^(−2).

Divide the determinant by the product of diagonal entries. It is a polynomial in adjacent cross ratios. In each permutation term the exponent for the ratio at i,j is min(i,j) minus the number of permutation entries in the first i rows and j columns, by telescoping. These exponents are nonnegative. At the model point, permutations crossing the row split disappear. The two remaining blocks are normalized Vandermonde determinants with product factors 1−c^(−2g) for all within-block site distances g. Thus the normalized determinant is at least (1−c^(−2))^(d(d−1)/2). Uniform continuity on the unit cube for each d≤2k gives the claim. Narrow relative bands can therefore require a high initial rate.

## 4. What arbitrary fixed rates can determine

### 4.1. Two rates for four differing sites

**Theorem 3.** Any two distinct positive rates separate chains with the same masses and walls that differ on at most four links. In particular any two such rates suffice for at most two changes relative to a reference.

In the transfer of §1 treat F as a potential and tu as its slope. An intervening mass m acts as a resistance m and a compliance r acts as a shunt tr. After stripping known exteriors retain four positions containing all differences. Eliminate common sites inside each intervening gap. The resulting gap stiffness has nondecreasing diagonal entries because the minimum energy with fixed endpoint values increases with t. Its off-diagonal is −c(t) where c is positive and nonincreasing. Indeed the path cofactor gives the product of the gap conductances divided by the determinant of the interior Dirichlet matrix, which increases when positive shunts increase. For an empty interior the determinant is one. The transfer determines the gap endpoint stiffness and conversely by solving for either terminal slope, since c>0.

Write c₁,c₂,c₃ for the common gap couplings. With local numbering, the middle two diagonal entries h₂,h₃ include their own positive shunts. Hence D=h₂h₃−c₂² is strictly increasing and positive. Eliminating the middle sites gives outer coupling c₁c₂c₃/D. Equal transfers force equal D at each observed t. The left diagonal contains tr₁−c₁²h₃/D plus a common term, with the analogous formula on the right. Subtracting between candidates gives

    δr₁=(c₁²/D)δr₃,               δr₄=(c₃²/D)δr₂.                   (4)

Both factors strictly decrease in t. Comparing two distinct settings forces all four differences to vanish. When fewer than four internal links exist, (2) or direct stripping suffices.

A first implementation used a minus sign in (4). On five unit masses it returned one candidate and failed the expected two-candidate check. The corrected example at t=1 has changes (−1/11,1) on links (1,2) and the reflected alternative. Both give [[844,11],[11,844]]/2205. At t=4 the diagonal values 1883/11076 and 20905/121836 differ. In general the increments

    (−u/[(2+t(1+u))(2+t)−1], u)

give the reflection ambiguity at that t for small positive u. At a first reading each support of size two has at most one candidate by the outer shear solves of §2.1. At any distinct second setting Theorem 3 separates every remaining pair as matrices. A single quadratic form suffices if chosen after the first reading, since each pair excludes only the zeros of a nonzero quadratic form in the load vector. The seven-mass signed check in F105-65 recovered −5/7 and 23/4.

### 4.2. An obstruction from four rates onward

**Theorem 4.** Given any k≥4 distinct positive rates, a sufficiently long symmetric positive reference chain admits a pair of distinct reflected changes, each on at most k links, with identical full endpoint data at all prescribed rates. The reference may depend on the rates. For k=4 eleven masses suffice.

Use an odd chain and construct each half outward from the center, applying U(m_i) followed by J(tr_i). The first m_i is half the central mass. Let (u_i,v_i) be the first row just before shunt i. For a matrix H let H* exchange its diagonal entries, leaving the off-diagonals fixed. This reverses products and fixes both shear types. The full interior transfer is H_R H_L*. Reflection exchanges its diagonals. At a symmetric reference the derivative of their difference with respect to the left shunt compliance i is 2t u_i v_i. To verify this, write the half transfer as P J Q. In the differentiated product P J Q Q* J′ P* the outer factors preserve the diagonal difference by det P=1. The upper-right entry of Q Q* is 2u_i v_i.

Take five steps on each half with

    m=(1,X,1,1,1),        r=(X,X,1,X,1),

and select positions 2 through 5. The determinant with rows indexed by these four positions and columns the coefficients of t^0 through t³ in u_i v_i is

    X²(96+1804X+9654X²+21591X³+26497X⁴+20127X⁵
       +9833X⁶+3011X⁷+482X⁸+2X⁹−4X¹⁰).

This follows by multiplying the shears modulo t⁴, as recorded in `jac.py` and `jac.log`. The determinant values at 1 and 15 are 93093 and −79028898428025. Dividing the parenthesis by X¹⁰ yields a strictly decreasing function with negative derivative. Thus its positive root is simple. The four minors deleting one row and the final column have nonnegative coefficients and positive values there.

Multiply all internal compliances by ε>0, with left changes h(z₁,z₂,z₃,1) before scaling. Put λ=εt. Divide the transfer diagonal difference by 2λh, removing its polynomial factors. At h=0 the result is the weighted sum of the sensitivity products. Replace evaluations at the four λ values by successive Newton divided differences. For ε>0 this preserves simultaneous vanishing. On monomials the divided differences extend polynomially to ε=0, selecting the coefficient of the corresponding order there. Hence at ε=h=0 the equations are the transposed coefficient matrix times the change vector. The first three equations solve for the first three weights. The last becomes the determinant divided by a nonzero minor. Its simple zero gives an invertible Jacobian in z₁,z₂,z₃,X. The implicit function theorem continues the solution for sufficiently small positive ε and nonzero h. Both chains remain positive and differ on opposite sides.

To extend a simple k-row determinant crossing, append k unit gaps with large common shunt magnitude R on each side, also enlarging the previous last shunt to R. Earlier selected first rows are unchanged. Select the new outermost row. Its coefficient of order j≤k grows at most as R^j. After division by R^k only its last coefficient survives, strictly positive because the product can traverse k large shunts followed by unit gaps and all coefficients are nonnegative. The enlarged determinant after scaling therefore has a simple crossing for large finite R by continuity in 1/R and the implicit function theorem. At such a crossing the rank drops by exactly one. Normalize a nonzero component of the null vector and repeat the divided-difference construction for the enlarged list of rates.

### 4.3. Same chain, different settings

The verified eleven-mass example in Run 105 FOUR F105-70 has X approximately 14.0295546470163754819, unit exterior masses and wall compliances, and squared rates (1,2,3,4)×10^(−6). The calculation used 360-trit interval equations for the four transfer diagonal differences. With m_*=1 and r_*=2/3 the design (3) gives 3,18,108,648. The 160-trit check separated the reflected pair at every new setting. The left minus right compliance lies between 0.00002504741142505345 and 0.00002504741142505346 at 3, and between 0.00000000235723738657 and 0.00000000235723738658 at 648. The declining gap illustrates the distinction between injectivity and sensor precision. In a separate seed-105 calculation all 200 integer checks of cross ratios and determinant positivity passed across k=1,…,8.

Theorems 2 and 4 use different orders of choice. In Theorem 2 the positive bounds precede the schedule. In Theorem 4 the rates precede the choice of the reference and its scale.

### 4.4. The three-rate boundary

For a specified positive symmetric odd chain and three distinct positive settings, the sensitivity columns at any three radial positions are independent. We give the argument because it locates the first possible sign change in the construction of §4.2.

Measure distance x from the midpoint in the mass gaps. Let u,v be the two solutions with initial value and slope (1,0),(0,1). Each is linear within gaps and its slope jumps by tr_i times its value at shunt i. Set p=uv, a=u_x/u, b=v_x/v, g=b−a=1/p by the unit Wronskian. Within gaps p_x/p=a+b and p_xx/p=2ab. Primes now denote t derivatives. Differentiating the Wronskian of each solution with its t derivative gives

    a′=Σ r_i(u(x_i)/u(x))²,       b′=Σ r_i(v(x_i)/v(x))²

over preceding shunts. These are positive past the first shunt. Each ratio is nonincreasing in t since the logarithmic t derivatives increase with x by the same identities. Thus a″,b″≤0. Moreover a″≥−2a′∂_t log u(x). Integrating a′ in space and using (v/u)_x=1/u² yields ∂_t log u(x)≤a′/g. Consequently

    ∂_t [ (ab)′/(a+b)′ ]
      = 2a′b′/(a′+b′)+g(a″b′−a′b″)/(a′+b′)²
      ≥ 2a′(b′)²/(a′+b′)² > 0.

For the vector P of values of p at the three increasing settings, the determinant of rows P,P_x,P_xx is therefore positive in each gap past the first shunt. At a shunt the slope row jumps by 2r_i times the vector of tp. The determinant of P and the left and right slope rows is nonnegative by concavity and increase of a+b in t. Thus the planar curve (p₂/p₁,p₃/p₁) moves to the right with strictly increasing slope between sites and no downward jumps. Any three ordered sites give a positive determinant. After absorbing symmetric changes into the reference, the derivative in antisymmetric coordinates has full column rank. The implicit function theorem excludes nonsymmetric mirror aliases locally on up to three pairs.

There is also a global mirror result when the first of three unequal pairs touches the central gap. Enclosing an inner transfer with equal outer gaps preserves its diagonal difference. Flanking by unequal shunts adds t(r_left−r_right) times the inner upper-right entry. The three such entries, scaled by positive gap products, have form 1,F,FT by the tridiagonal determinant recurrence. Here F=det H for the middle Dirichlet block of dimension at least two and T=det L for its Schur complement in the largest block. Write L=C−BᵀH⁻¹B with B constant and H′,C′ positive diagonal. For Q=H^(−1/2)H′H^(−1/2), let a be its largest eigenvalue and u its trace. Differentiation gives L′>0 and L″≥−2aL′ in quadratic form order. The determinant differentiation formula gives T″≥−2aT′ since the squared trace of the normalized first derivative dominates the trace of its square. Hence

    2F′/F+T″/T′−F″/F′ ≥ u−2a+tr(Q²)/u > 0.

The numerator after multiplication by u is (u−a)² plus the remaining squared eigenvalues. Thus FT is strictly convex as a function of F, so the three settings give independent rows. For two unequal pairs the increasing ratio T suffices.

In the seed-505 probe of mixed profiles at half-lengths 3,4,6,10, no nonpositive selected determinant occurred among retained cases with opposite first two differences. The general global question for any three distinct prescribed rates and at most three changes remains open.

## 5. Five low-frequency coefficients

Take unit wall compliances and known positive masses. For squared angular frequency x write G=(K−xM)^(−1), p=e₁+e_n, q=e₁−e_n, and

    A=qᵀGq,       B=pᵀGq,       C=pᵀGp.

Subscripts here denote Taylor coefficients at zero. Set s_j=Σ_{i≤j}m_i, s₀=0, R=Σ_{j=0}^n r_j, P_l=Σ r_j s_j^l and μ=P₁/R. Define

    D=Σ_{j<k} r_j r_k(s_k−s_j),       J=Σ_{j<k} r_j r_k(s_k²−s_j²).

Then

    A₀=2−4/R,        B₁=2μ−s_n,        C₂=P₂−P₁²/R,
    A₁=s_n−4D/R²,    B₂=(2μD−J)/R.                                  (5)

Indeed the static displacements for p,q are one and 1−2L_i/R respectively with L_i=Σ_{j<i}r_j. For the load vector of masses the static displacement w has increments r_j(μ−s_j), by force balance and the zero total increment. Expand G by repeated multiplication by MG(0). The energy of w gives C₂. Summing over links gives Σ m_i L_i²=s_n R²−RP₁−D and Σ m_i L_i w_i=(R C₂+J−2μD)/2 by writing twice the maximum of two cumulative masses as their sum plus absolute difference. Substitution yields (5).

**Theorem 5.** These five coefficients separate any two positive chains on this grid differing on at most four links.

Let δ be their difference and ρ their mean compliance vector. The first three moments imply that δ annihilates quadratics. At most three sites therefore force δ=0. On four ordered cumulative masses t₁<⋯<t₄, any nonzero difference is proportional to the vector of reciprocal products ∏_{j≠i}(t_i−t_j)^(−1) by cubic interpolation. Choose the orientation +,−,+,−. Write

    K(y)=Σ δ_i |t_i−y|,          H(y)=Σ δ_i |t_i²−y²|.

Both vanish outside the span for y≥0. K increases, decreases and increases across the three gaps with a unique middle zero z. Indeed its first and last slopes are positive and its values at t₂,t₃ have opposite signs. Since H′=2yK′, the interior maximum on the middle gap of H−2zK occurs at z with value 2δ₁(z−t₁)(t₁−t₂)<0. The function decreases from zero on the first gap and increases to zero on the last. But polarizing D,J requires both Σρ_j K(s_j) and Σρ_j H(s_j) to vanish. Strict negativity at t₂,t₃ contradicts positivity of the mean compliances. This gives uniqueness. Enumerating pairs and fitting the first two moments, then checking the remaining three readings and positivity, gives a finite inverse.

On a unit reference path put a,b,c equal to the changes of R,P₁,P₂ and S_l=Σ_{i=0}^n i^l. For increments u,v at i<j,

    d=ΔD−c+nb−S₁a=uv(j−i),
    e=ΔJ+nc+b/3−S₂a=(4/3)(ui³+vj³)+uv(j²−i²).

Thus V=ac−b²=uv(j−i)² detects two nonzero changes and V/d gives their spacing. The first implementation used n+1 instead of n in e, omitting the square term from expanding the sum of absolute square differences. Its site assertion failed. The corrected calculation recovered all cases with up to two increments from {−3/4,−2/3,−7/12,−1/2,1/2,1,2} through n=10 starting at n=3, plus four 120-trit checks.

For six unit masses compare increments (1,2) at (1,4) with (2,1) at (2,5). Both give A₀=8/5, B₁=0, C₂=34, A₁=46/25, A₂=342/125. The respective B₂ values are 7/5 and −7/5. This identifies the information lost by stopping at first order.

## 6. Local stability from Taylor data

Let all masses and reference links be one, N=n+1, and d_j=r_j−1 on internal links. Write δA,δB for response changes. Use v=z/N, x=2−2cosh v, h=cosh(v/2)sinh(z)/sinh(v) and define

    F_d(z)=h²[δA(x)/(1+cosh z)−δB(x)/sinh z]−N²δA(0)/4.

The quotient at zero is removable. The first 2k coefficients Y(d) require A through order k−1 and B through k. At d=0 the derivative in coordinate j is exp(y_j z) with y_j=(2j−n)/N. Indeed differentiating the inverse gives products of edge currents. For a unit drive on either end the baseline currents multiplied by h are −cosh((n−j+1/2)v) and cosh((j+1/2)v), by differencing the left solution sinh((N−i)v)/sinh z and its reflection. Forming the sum and difference currents and applying the hyperbolic identities gives the exponential. Thus the derivative matrix is V_lj=y_j^l/l! for 0≤l<2k.

For positive candidates d,e of ℓ¹ norm at most ρ let η=3ρ/N≤1/4. With W(d)=Y(d)−Vd,

    ‖W(d)−W(e)‖∞ ≤ 64η ‖d−e‖₁.                                    (6)

To see this use the edge difference matrix D including walls. The current solves (I+P diag(d))I_d=I₀ with P=I−D(K₀−xI)^(−1)Dᵀ, extending d by zeros at walls. The constant edge mode contributes 1/N per entry. Other normalized modes are bounded by √(2/N) and weighted by −x/(λ_l−x), with λ_l≥4l²/N². Since |x|<1.1/N² on |z|≤1, summing gives entry bound 3/N. The Neumann bound changes each current product by at most ((1−η)^(−2)−1)≤4η times the product of baseline maxima. On |z|=1 the scaled q,p maxima are ≤3,1. The quotient multipliers are ≤1,2 and the static contribution costs one after normalization. This bounds the derivative error by 4η(9+6+1). Cauchy's coefficient estimate and integration along the parameter segment give (6).

On the union of supports with size r≤2k, the ordered nodes have spacing at least 2/N. The coefficient ℓ¹ norm of cardinal polynomial i is at most N^(r−1)/((i−1)!(r−i)!). Multiplying by (r−1)! and summing over sites allows H=(2N)^(2k−1) as an inverse bound. Therefore when 64ηH<1,

    ‖d−e‖₁ ≤ H ‖Y(d)−Y(e)‖∞ /(1−64ηH).

For n≥2k+1 the order k is locally sharp. On k links left of center impose B₁=⋯=B_{k−1}=0. Their derivative rows are triangularly related to y,y³,…,y^(2k−3) by the odd part of F. Each maximal minor is nonzero by the distinct nonzero squared positions. The implicit function theorem gives a small nonconstant curve with every coordinate changing, and reflection preserves A,C while negating B. For k=1 a single small change suffices.

On eight masses the changes (1,−2,3)×10^(−10) at (1,4,6) left one of 35 candidate supports. For each support the screen fits the first k rows linearly and rejects a residual above [1+(2N)^(k−1)]64ηρ by (6). One correction subtracting W of the linear estimate before fitting again reduced the ℓ¹ error from approximately 4.877×10^(−20) to 6.577×10^(−30). The calculation used exact rational series.

## 7. Measuring at sinusoidal frequencies

On the unit path of §6 let n≥2k+1. The measured phasors refer to the forced component after removal of free oscillations. At tone l=1,…,k choose

    θ_l=(2l−1)π/(2N),     ω_l=2 sin(θ_l/2),     σ_l=(−1)^(l−1),
    f=q+iσ_l p,           h=cos(θ_l/2)/sin θ_l,
    Z_l=(h²/2) fᵀ(G_d−G₀)f,         G_d=(K_d−ω_l²I)^(−1).

The transpose is bilinear, without conjugation. The two endpoint forces have equal magnitudes and a quarter-period phase difference. Evaluate the reference G₀ at the same tone. For common mass m and reference stiffness κ the dimensional frequency is ω_l√(κ/m), with compliance unit 1/κ.

At link j write a=(j+1/2)θ_l. The baseline currents multiplied by h for the left and right drives are −σ_l sin a and cos a. This follows by continuing the hyperbolic formula of §6 and using sin(Nθ_l)=σ_l. For the combined drive the scaled current has modulus √2 and half its square equals sin(2a)−iσ_l cos(2a). Thus the variation in compliance at j has coefficient

    V_lj=exp(i(2j−n)θ_l).                                             (7)

Every link has the same sensitivity magnitude in the derivative.

### 7.1. An explicit neighborhood

For changes of ℓ¹ norm at most ρ put τ=2 tan(θ_k/2)ρ. At x=ω_l² the current operator in §6 is P=−x(DDᵀ−xI)^(−1). For edge indices j≤r the entries of the inverse in this formula are

    −cos((j+1/2)θ_l) cos((N−r−1/2)θ_l)/(sin θ_l sin(Nθ_l)).

The two cosines solve the left and right reflecting recurrences, and the sine subtraction formula gives the unit jump. Thus |P_jr|≤2 tan(θ_k/2). For τ≤1/4 the current equation has a convergent Neumann inverse. A free solution at this frequency would have zero currents and hence zero displacements, excluding a pole. The scaled current perturbation has magnitude ≤√2 τ/(1−τ). The derivative of Z−Vd therefore has ℓ¹ to maximum-modulus norm ≤(1−τ)^(−2)−1≤4τ. Integrating from zero along a radius gives the sharper absolute error ρτ/(1−τ).

Prepend the complex conjugate rows in reverse order to (7). These are consecutive powers of exp(iπ(2j−n)/N) up to unit column factors. On any r≤2k sites the node separation is at least 2 sin(π/N). Cardinal polynomial coefficients have absolute sum at most 2^(r−1) divided by the product of distances. Hence with H=2k/sin(π/N)^(2k−1) and 4τH<1, positive candidates d,e each with at most k changes satisfy

    ‖d−e‖₁ ≤ H max_l|Z_l(d)−Z_l(e)|/(1−4τH).                         (8)

For any k−1 fixed distinct angles in (0,π/2) avoiding reference poles, choose k sites immediately left of center and require the mixed response B to vanish at every angle. The derivative rows are nonzero multiples of sin((2j−n)θ). Dividing by sin(2θ) for even n or sin θ for odd n gives successive polynomial degrees in cos(2θ) by the sine recurrence. The first k−1 outward columns have full rank. As in §3 a small nonzero solution and its reflection then have identical full endpoint matrices. This shows local sharpness for prescribed tones in this band.

For eight masses and changes (1,−2,3)×10^(−5) at (1,4,6), the angles π/18, π/6, 5π/18 gave H≤1283 and 4τH≤0.287. The three measured nonlinear deviations were each below 6×10^(−10). For a trial support S the polynomial with roots at its nodes annihilates consecutive windows of linearized data by the recurrence for exponentials. Its coefficient absolute sum is ≤2^k. To reject a support uniformly under normalized complex error ε, compare the residual on noiseless data with 2^k(ρτ/(1−τ)+2ε). At ε=10^(−8) the threshold was at most 188802×10^(−12), while every wrong triple had a residual at least 23335570×10^(−12). Only the planted triple survived. These 108-trit computations concern error after normalization and subtraction of the reference.

### 7.2. One change of arbitrary amplitude

For one defect at j use endpoint forces (1,exp(iNθ)), zero elsewhere. For 0<θ<π and sin(Nθ)≠0 write ξ=exp(√(−1)θ). The baseline solution at site i is ξ^i by substitution. With x=2−2cos θ the baseline edge current is ξ^j(ξ−1). The scalar current update divides this by 1+P_jj d for a compliance change d. The bilinear response change is d times the product of the old and new currents. Consequently

    Z=−fᵀ(G_d−G₀)f/(xξ)=ξ^(2j)d/(1+P_jj d).

At θ=π/(2N), P_jj=tan(θ/2)sin((2j+1)θ) lies in (0,1). Every nonzero d>−1 is allowed. The direction of Z modulo π gives the link. With t=ξ^(−2j)Z recover d=t/(1−P_jj t).

For L=N−2≥3 candidate links, θ=π/(2L) gives equal projective spacing π/L, optimal by summing circular gaps. Here exclude any changed-chain pole. Nearest-line decoding works for errors strictly below |Z|sin(π/(2L)). Adjacent directions admit equal small response magnitudes of either sign by local invertibility in d. At equality the two error disks touch, establishing sharpness at small amplitudes. Across N=5,7,9,12, both schedules, every location and d in {−7/8,1/5,1,100}, all 200 checks at 100 trits recovered the correct line and enclosed d. At N=12 the minimum wrong-line distance lower bounds were 0.051099689560 and 0.061116917472.

### 7.3. A strong two-change ambiguity

At the two tones in (7) let changes d,e occur at j<l. Put a=(j+1/2)θ, b=(l+1/2)θ and T=tan(θ/2). The restricted entries of P are T sin(2a), T sin(2b) and 2T cos(a)sin(b) off diagonal. For nonzero changes off poles, expanding the two-by-two adjugate in the current equation gives the condition for zero mixed response

    cos(2a)/e+cos(2b)/d=T(sin(2b)−sin(2a)).

For d=e this reduces to

    cos((j+l+1)θ)[cos((l−j)θ)−dT sin((l−j)θ)]=0.

Take N=12, j=1, l=2 and d=e=cot(π/24)/tan(π/48). The bracket vanishes at the first tone, the cosine at the second. The determinant of I+dP is

    1+dT(sin(2a)+sin(2b))−4d²T² cos(a)sin(b)sin(b−a).

At the first tone this is 1−2cos²θ<0. At the second, a=3π/16, b=5π/16 and dT>10, so the negative term has magnitude greater than 4(dT)²/6>1+2dT. Both readings exist. Reflection now preserves the entire two-port at both tones. This contrasts with the positive Laplace parameters in Theorem 3. The search through N=6,…,35 skipped divisions unresolved at 140 trits. Its first retained case enclosed the two changes in [115.88881310,115.88881311]. Skipped cases remain undecided.

## 8. Sharp signed inverse norm for the derivative

Set d=2k, N≥d+2 and θ=π/N. Consider the largest ratio of the real ℓ¹ norm of a nonzero vector on at most d internal sites to the maximum complex modulus of its k readings in (7). Every such vector is a difference of two signed k-sparse vectors by partitioning its support. This is the norm relevant to (8). The completed matrix on a support is equivalent by phase factors to d consecutive rows of the unnormalized Fourier matrix. Thus the singular-value comparison of Run 104 FOUR F34 gives the general bound d/σ_min(V_block), where the block has d consecutive sites. The factor d comes from the two Euclidean norm conversions. The signed problem allows a sharper value.

**Theorem 6.** Write α_i=(2i−d−1)θ for 1≤i≤d. For N≥2d^(3/2) the exact ratio is

    L(N,d)=Σ_i  ∏_{j≠i} cos(α_j/2) / ∏_{j≠i}|sin((i−j)θ)|.           (9)

A consecutive block with alternating coefficient signs attains it. The block also simultaneously maximizes the modulus of the signed sum in every inverse column. For d=2 the conclusion holds on all N≥4. At fixed d, L(N,d)∼(2N/π)^(d−1)/(d−1)!.

### 8.1. The consecutive block

Enlarge the site set to the full cyclic grid and pad each support to d. Rotation rephases the rows and may flip real coefficient signs as half-integer powers cross the argument cut. Neither affects the norm. Write z_i=exp(iα_i) for centered consecutive nodes and r=(d−1)/2. The completed forward matrix has powers m−r for m=0,…,d−1. The inverse row at i consists of coefficients of

    z_i^r ∏_{j≠i}(z−z_j)/(z_i−z_j).

For any vector of real recovered coefficients its ℓ¹ norm is the maximum over row signs of the signed sum. Thus for a fixed sign vector the sum of the column moduli bounds the result for data of maximum modulus one. The issue is whether one sign choice works in all columns with conjugate-compatible data.

By z_i−z_j=2i exp(i(α_i+α_j)/2)sin((α_i−α_j)/2), the denominators have alternating signs after common phases are removed. Since Σα_j=0, the row phase left after centering is exp(iα_i/2). Hence after alternating the row signs and removing the common column phase, the column of elementary degree m is a positive multiple in row i of

    exp(iα_i/2) e_m(z_j : j≠i),

where e_m denotes the elementary symmetric polynomial. Pair opposite angles in the generating product ∏_{j≠i}(1+z_j u). Each complete pair contributes 1+2cos(α_j)u+u². The remaining factor after phasing is exp(iα_i/2)+exp(−iα_i/2)u. For N≥2d all complete pair coefficients are positive. Each resulting coefficient lies between arguments −|α_i|/2 and |α_i|/2, strictly inside (−π/4,π/4). Every pairwise real inner product is positive, so no sign reversal can improve the column modulus. Reflection makes each aligned column sum real positive in these coordinates.

Restoring the common phases, the conjugate-paired data exp(i(m−r)π) attain the sum of column moduli. This amounts to evaluating each cardinal polynomial at −1 with a common phase. Taking absolute values of those evaluations gives (9) by the chord formula. The actual internal grid contains a full consecutive block. For d=2 center any pair at shortest cyclic separation l. The same two-row calculation gives csc(lπ/(2N)), including the antipodal case by continuity. This is largest at l=1. Expanding the sines in (9) and summing 1/((i−1)!(d−i)!) gives the stated asymptotic.

### 8.2. Excluding a gap

For arbitrary arguments β_i define

    U=Σ_i ∏_{j≠i}|sin((β_i−β_j)/2)|^(−1)

and let U₀ be its consecutive value. In cyclic gap coordinates, each forward distance is a linear sum of gaps. Negative log sine is convex between zero and π, so each product and their sum are convex. All gaps are at least one and sum to N. For a noninterval support all gaps are ≤N−d. At a vertex of this capped simplex at most one coordinate is strictly between bounds. For N≥2d and d≥4 the vertices have one gap N−d, one gap two and all others one. They represent a block of span d with a single internal hole. Relative to the interval, for each site at least one distance l increases to l+1, l≤d−1. All other sine factors stay equal or increase. The largest old-to-new sine ratio is

    q=sin((d−1)θ)/sin(dθ).

Convexity gives U≤qU₀ for every noninterval. Also 1−q≥cos(dθ)/d by integrating cosine over the final step and using sin(dθ)≤dθ.

For each omitted node the other d−1 nodes are distinct rotated N-th roots of unity. The elementary symmetric specialization of [Rietsch, Proposition 11.1 and Remark 11.2](https://arxiv.org/pdf/math/0112022#page=22) bounds |e_m| by the corresponding coefficient of

    T(u)=(1+u)∏_{j=1}^{k−1}(1+2cos(2jθ)u+u²).

Indeed e_m is the Schur polynomial of a column of height m and the consecutive centered d−1 roots give this product. A common rotation preserves its coefficient moduli. By the triangle inequality each signed column on a noninterval is therefore at most qU₀ [u^m]T/2^(d−1).

### 8.3. Comparing all columns at the same cutoff

For the interval, the real part of the phased numerator in §8.1 is bounded below coefficientwise by

    cos((d−1)θ/2)(1+u)∏_{j=1}^{k−1}(1+2cos((2j+1)θ)u+u²).

Indeed omission of the smallest pair angle leaves the smallest product among the complete pairs. A direct product of cosine ratios gives the earlier sufficient cutoff 3d^(3/2). To sharpen it keep the factor 1+u during each separate replacement of a=2jθ by b=(2j+1)θ. The two middle coefficients of (1+u)(1+2cos(a)u+u²) are both 1+2cos(a), and the extremes are one. Hence the relative loss is at most (b²−a²)/(1+2cos(dθ)) by integrating sine. Multiplying by the other positive factors preserves the comparison, so the same 1+u can be used at the next replacement. Adding losses, including the phase factor, bounds the total relative deficit by

    (d−1)²θ²/8 + θ² Σ_{j=1}^{k−1}(4j+1)/(1+2cos(dθ))
      ≤ d(d−1)θ²(1/8+1/(2+4cos(dθ))).

Here the sum is (d²−d−2)/2. An earlier estimate using (d−1)²/2 understated it by (d−3)/2. The displayed inequality uses d(d−1)/2.

For x=1/d≤1/4 and N≥2d^(3/2), cos(dθ)≥1−5x/4. Multiplying the deficit by d bounds it by (5/2)(1−x)(1/8+4/19), strictly below 1−5x/4 at both endpoints of [0,1/4] and therefore throughout. The deficit is less than 1−q. Summing the interval numerators with their positive reciprocal denominators now exceeds the noninterval bound separately in every column. The simultaneous attainment in §8.1 finishes the argument. In (8) one may therefore replace H by L(N,d) in this range whenever the resulting denominator is positive.

### 8.4. Smaller grids and numerical checks

The earlier sufficient range N≥4d² is included in Theorem 6. The interval calculation by itself requires only N≥2d. For d≥4 the global question remains open here for d+2≤N<2d^(3/2).

The first interval calculation at d=4,N=6 encountered a negative lower endpoint for a squared modulus near cancellation. The square-root guard raised ValueError. Intersecting the known squared modulus enclosure with [0,∞) before taking its root gave ratios to (9) between 0.999999999999 and 1.000000000001 for d=2,4,6 and N=d+2 through d+4. At d=6,N=9 the norm lay in [30.4688447668,30.4688447669], compared with the elementary bound 1283. At d=6,N=14400 the ratio to the fixed-d asymptotic lay in [0.999999811597,0.999999811598].

A second check through N=17 used cyclic gap lists modulo reflection and rotation. For a column the convex hull of signed sums is a sum of planar segments. A supporting direction determines the sign of each segment by its projection, so it suffices to consider the signs adjacent to a perpendicular direction of each segment. Ambiguous interval signs triggered full enumeration. Across 56 size pairs and 4649 support representatives, the greatest noninterval sum of column upper bounds was at most 0.667675 times (9). The consecutive upper bounds agreed with (9) within relative error 10^(−6).

## 9. Transfer accuracy and reproduction

For the fixed design (3), let H≥1 bound every transfer entry of two candidates and E bound their maximum absolute entrywise discrepancy. For d≥1 differing links the §3 argument gives

    ‖δr‖∞ ≤ 2·3^(d−1) H^(2d−1) E / min_l t_l.

Indeed subtracting the two first columns inside their determinant bounds the area residual after division by t by 2HE/t. Every positive force product lies between 1 and H² by monotone propagation. Successive scaling ratios in the dominance argument therefore lie in [H^(−2),H²]. The normalized diagonal margin is at least 3^(1−d) by the geometric tails, and undoing scales costs at most H^(2d−2). Also T₂₁≥tΣ r_i for internal links, giving an upper search bound in addition to the prescribed floor. Errors supplied as endpoint readings require propagation through (1), especially when b is small.

Run 105 FOUR F105-33–83 supplies the underlying experiments. The Run 109 register M4.4,6,19–24,29–32 and 87–89 gives the exact paths. The principal files are as follows.

* The two-rate correction is preserved in `laplace.py` and `laplace2.py`, and the moment correction in `inverse.py` and `inverse2.py`. Their first assertions and corrected outputs are indexed separately.
* The determinant tests in `positive.py` and `slow.py` found positive selected minors at integer settings and negative witnesses after scaling by 10^(−10) for k=2,…,6. These minors use only selected solutions. The mirror probes `sym.py` and `sub.py` found negative consecutive minors at k=5,6,7 and negative selected minors at k=4,5 respectively. The construction and its retest use `reduce.py`, `jac.py`, `bridge.py`, `mix.py` and `high.py`.
* The Taylor and tone checks use `jets.py`, `tones.py`, `traveling.py` and `mirror.py`. The small-grid correction uses `sharp.py` and `sharp2.py`. The column sweep uses `column.py`, `column.log` and `columnB.log`. The extension of the grid range is recorded in Run 109 FOUR `fourier_extension.md`, with the singular-value comparison in Run 104 FOUR F34.

The adaptive theorem concerns positive Laplace settings with known masses and walls. The exact signed norm concerns the derivative of a particular sinusoidal experiment. Equation (8) specifies how its linear constant enters a local estimate for the full response.

<a id="four-draft-F8"></a>
<!-- F8 · manuscripts/F8.md -->

# Spectral twins and an invisible spring

Sean Brady  
26 December 2026

## Abstract

A fixed-end string with binary masses can have several mass orders with identical frequencies. We derive a substitution rule that generates exponentially many such orders at every contrast, and give an inverse using one calibrated endpoint response. A separate mechanism first appears at length 24 for mass ratio two. There a polynomial factor explains exactly why the coincidence disappears when the mass ratio changes. For a chain made of two arms, equality of the free-tip determinants characterizes a joint invisible under equal end forcing. The full spectrum still varies with joint stiffness. The distinction between these observations determines which inverse problem is identifiable.

## 1. Fixed-end determinants

Let massless links have spacing d and constant tension T. The n point masses are m times the digits of a word w, with fixed walls at the next site on each side. Linear transverse motion at angular frequency ω gives a tridiagonal matrix with adjacent entries −1 and diagonal 2−xw_i, where x=mdω²/T. Its determinant D has constant term n+1. Thus the squared frequencies determine the full polynomial at known scale. Reversal preserves it. We count fixed-end words up to reversal and call distinct representatives with equal D spectral twins. The free-tip experiment later retains the orientation of each arm.

Write W* for reversal. With arbitrary diagonal labels z, appending a site gives the recurrence

    D(Wz)=zD(W)−D(W without its last site),

starting with the empty determinant one and the preceding value zero. For a nonempty word put P=D(W), L=D(W without its first site), R=D(W without its last site). The inverse entries at the first and last sites are L/P and R/P, and the corner entry is 1/P, by cofactors.

### 1.1. Substitution and multiplicity

For a separator word V of length r write W▷V=W v₁ W … v_r W. Eliminating the r+1 copies of W gives separator diagonals z_i−(L+R)/P and couplings −1/P. Consequently

    D(W▷V)=P D(V with diagonal labels Pz_i−L−R).                    (1)

The identity extends through zeros of P by polynomial continuation. Reversing W exchanges L and R, and reversing V reverses the reduced path. Either reversal preserves D. The operation is associative by expansion. With k specified nonpalindromic factors the individual orientations can be read back by splitting the word at their known lengths. Thus independent reversals give 2^(k−1) reflection classes. Copies of 12 already give length 3^k−1.

For W=12 with labels a,b the expression for two such factors is

    P[(Pa−a−b)(Pb−a−b)−1],      P=ab−1.

The first nonreflection twins in the binary census are 12112212 and 12212112. At a=2−x, b=2−2x their common ascending coefficients are

    9, −180, 1026, −2562, 3302, −2352, 932, −192, 16.

Formula (1) gives equality for independent labels. An exact operator-family calculation on path adjacency plus a parameter times the diagonal digit matrix also gave spectral equality at all parameters and a zero-dimensional constant intertwiner space. Thus no nonzero fixed matrix intertwines both coefficients of the pencils. The first submission FOUR_BEADS_8 returned REFUSED, CONTRACT_REFUSAL, “Supply exactly the declared mathematical fields”. It supplied precision_bits in place of name. The corrected FOUR_BEADS_8B returned COMPLETED, spectral_equality_locus ALL_PARAMETERS, constant_intertwiner_space.dimension 0 and invertible_exists false. Neither returned control_outcome.

### 1.2. Restrictions on universal twins

Call twins universal if equality holds on an open range of mass contrasts. Varying x and contrast then gives a polynomial identity in two independent labels. Parameterize the diagonal by z+t w_i with w_i in {1,2}. Set N=n+1 and z=2 cos θ. The unperturbed determinant of length j is sin((j+1)θ)/sin θ by the recurrence. Deleting one site splits the remaining path into two pieces. The coefficient of t multiplied by sin²θ is therefore

    Σ_i w_i sin(iθ)sin((N−i)θ).

The product-to-sum identity fixes each mirror sum w_i+w_{N−i}, including twice the center digit when present. The coefficient of t² multiplied by sin³θ is

    Σ_{i<j} w_i w_j sin(iθ)sin((j−i)θ)sin((N−j)θ).

For words w,v with the same mirror sums set a_i=w_i−w_{N−i}, b_i=v_i−v_{N−i}, f=(a+b)/2 and g=(a−b)/2. The symmetric parts agree and the mixed symmetric-antisymmetric term vanishes by reflection. The two signed indicators f,g have disjoint supports. Extend them by zero at index zero. Let F_d,G_d be their prefix sums and C_d=Σ_{i=1}^{N−1−d} f_i g_{i+d}. Equality through second order implies

    C_d−C_{N−d}=2(F_d G_d−F_{d−1}G_{d−1}),      1≤d<N.             (2)

Indeed four times the sine product equals the sum of sin((N−2h)θ) over the three gaps h=i,j−i,N−j, less sin(Nθ). In comparing a and b the latter cancels by zero sums and equal squares. The middle gap contributes 4C_d by antisymmetry. The outer gaps contribute −4 times the prefix-product increment by summing over the opposite endpoint. Combining d and N−d doubles the increment since F_{N−d}=F_{d−1} and similarly for G. The midpoint equation is automatic.

Reduce (2) modulo two. All cyclic cross-correlations vanish, including shift zero by disjointness. Since reflection fixes each indicator modulo two, the product of their generating polynomials vanishes modulo Z^N−1. If N is an odd prime and every nonzero residue is of form ±2^j, evaluate at a primitive Nth root in the algebraic closure of the two-element field. One factor vanishes there. Repeated squaring and inversion give all nontrivial roots for that same factor, and pairing gives vanishing at one. The N roots are distinct, so the polynomial of degree below N is zero. Its integer coefficients are 0 or ±1. Thus a=b or a=−b, giving equal or reflected words. This sufficient condition applies for example at N=5,7,11,13,19.

The exact check of (2) examined 1,4,12,4,24,24,56,240 constructions at lengths 8,11,14,15,17,19,20,26 respectively. These count factorizations, so distinct constructions can give the same class. At 26 the largest sum of absolute left sides was 64.

## 2. Reading the orientation

For k factors 12 or 21, let U_j consist of the first j factors and P_j=D(U_j), P₀=1. At level one put A₁=2−x, B₁=2−2x. Iterating (1) gives

    p_j=A_j B_j−1,       P_j=P_{j−1}p_j,
    A_{j+1}=p_j A_j−A_j−B_j,      B_{j+1}=p_j B_j−A_j−B_j,
    A_j−B_j=xP_{j−1}.

All these quantities are independent of orientation. The eigenvalues are simple and positive by mass normalization, positivity of spring energy and the recurrence determining the mode from its first displacement. A frequency first entering at level j has A_j B_j=1 and P_{j−1}≠0. Elimination gives separator displacement ratio A_j for 12 or B_j for 21. The two exterior displacements equal the adjacent separator displacements divided by P_{j−1}. Thus the end ratio r is one of two reciprocal values of distinct magnitudes.

In U_k this mode occupies 3^(k−j) copies of U_j with zero intervening separators. Multiplying each successive copy by −r balances the forces at those zeros. Hence

    |u_last/u_first|=|r|^(3^(k−j)).

Each modal ratio reads exactly one orientation. With calibrated end gains and known labelled ends, k such readings are necessary and sufficient for the k bits. The lowest frequency at each level works by strict interlacing with the shorter leading chain. There P_{j−1}>0 and the ground mode is positive, so magnitude above one identifies 12. At depth four the 80-site check covered all 16 orientations and four chosen frequencies, resolving all 64 combinations.

### 2.1. Contrast and spacing at the high end

Write x_j for the largest root of P_j. With u=−A,v=−B the level map is

    u_next=(u²−1)v−2u,      v_next=(v²−1)u−2v.

For x>x_j negative definiteness is equivalent by elimination to u_i>0 and u_i v_i>1 through level j. At x_j the final product equals one and earlier inequalities are strict by interlacing. Since v_next−u_next=(uv−1)(v−u), v_i>u_i, and positivity of the next u forces u_i>1 for i<j. Thus for j≥2 and x≥x_j, v₁>4 and v_{i+1}>v_i²−2v_i−1>v_i²/3 for i<j. In particular v_j>3(4/3)^(2^(j−1)).

On [x_j,x_{j+1}] differentiation gives positive derivatives through level j and u′_{i+1}≥v_i u′_i. At the right endpoint u_j<3 since otherwise u_{j+1} would exceed one. Integration yields

    0<x_{j+1}−x_j<3/[3^(j−1)(4/3)^(2^(j−1)−1)].

Both frequencies occur in every deeper word. Their increasing contrast is accompanied by decreasing spacing. The initial 90-step bisection on [0,4] used radius 2^(−89) at the last trial, an endpoint of a bracket of length 2^(−88). The corrected calculation rounded both endpoints outward. At levels six and seven the interval for A still crossed zero. At seven, AB=1 and B<−3×10^40 instead give −1/(3×10^40)<A<0.

### 2.2. One calibrated drive

With no free component, drive the right end at a known frequency and measure its signed displacement y for force F. The dimensionless compliance G=Ty/(dF) is the right diagonal inverse entry. Put b_j=1 for 12 and zero for 21. Eliminating the innermost pairs adds A₁/p₁ or B₁/p₁ at the right end plus the reduced right response divided by p₁. Iteration gives

    G(b)−G(0)=x Σ_j b_j/p_j,        G(0)=Σ_j B_j/P_j.                 (3)

Here zero denotes the all-21 bit vector. Left response complements every bit. At x=0 both transformed labels remain two. The derivative of their sum is multiplied by nine per level, starting at −3. Thus p_j(0)=3 and p′_j(0)=−6·9^(j−1). The linear coefficient in (3) counts ones divided by three. The quadratic coefficient is (2/3)Σ b_j 9^(j−1), recovering every bit in base nine.

For k≥2 and 0<x≤9^(−k) the minimum spacing of the responses is exactly

    Δ=x(1/p₂−1/p₁) ∼ 16x²/3.

Indeed the positive roots λ of p_j have reciprocal sum 2·9^(j−1) by its derivative at zero. Put q_j=x9^(j−1)≤1/9. Bounding the product of 1−x/λ below by 1−2q_j and its reciprocal below by 1+2q_j gives

    2q_j/3 ≤ e_j=1/p_j−1/3 ≤ 6q_j/7.

The sum of all excesses is below 3/28. In units of x distinct bit counts differ by at least 1/3−3/28, exceeding e₂−e₁≤2/21. At equal counts the largest differing index j dominates since lower excesses sum to less than (3/28)q_j. At j≥3 this gives a gap exceeding (2/3−3/28)81x, larger than e₂−e₁≤54x/7. At j=2 the swap of the first two bits realizes the minimum. Errors strictly below Δ/2 permit unique decoding. At equality the midpoint is ambiguous.

Direct interval propagation at 120 trits lost denominator positivity at depth five. Instead keep displacement b and its difference h, initially one each. For digit v update h←h−vx b followed by b←b+h. This retains the small difference directly. The revised calculation resolved 126 responses through depth six, where the spacing lay in [1.88843066075,1.88843066076]×10^(−11).

## 3. A coincidence at one nontrivial contrast

Take the unequal modules X=122211121212 and Y=12221221212. For any module W put h_W=(L_W−R_W)/D(W), the difference of its endpoint compliances. Eliminating two modules on the sides of a single separator c gives

    D(X c Y)−D(Y c X)=D(X)D(Y)(h_X−h_Y).                            (4)

The label of c drops out. At ratio two both rational functions reduce to

    (80x²−224x³+160x⁴−32x⁵)/(8−240x+1152x²−1984x³+1504x⁴−512x⁵+64x⁶).

More precisely, with independent diagonal labels a,b the difference in (4) factors as

    (b−a)((b−2a)²−4)(a³b⁴−a³b²−4a²b³+2a²b+5ab²−a−2b).

The factorization can be checked by the two-term recurrence of §1. With a=2−x and b=2−t x the x² coefficient is −72(t−1)(t−2). At t=1 the first factor vanishes, and at t=2 the second vanishes. Thus the two spectra coincide precisely at those two contrasts. Independent calculations used forward differences at integer contrasts 0 through 24 and direct bivariate multiplication. The degree in contrast is at most 24, so interpolation is exact.

For a longer list of modules sharing h, reverse their order and the separator order while leaving each module internally unchanged. The reduced diagonal at a separator subtracts R_i/D_i+L_{i+1}/D_{i+1}. This is unchanged by exchanging its two neighbors because h is common. The reduced couplings across intermediate modules are −1/D_i. Thus the full separator response is reflected and the determinant, including the product of D_i, is unchanged. Equation (4) gives necessity for preservation on every list. Isolated zero denominators are handled by the polynomial identity.

The discovery search retained positive h(−1) and compared a new match with the first representative of its bucket, excluding repeated interleavings with palindromic separator words. Different functions can share a single sampled value. For example 11222121 and 1121 failed the exact follow-up. Three true matches survived through length 16, one of lengths 12 and 11 and two of lengths 16 and 15. All split at ratio three and x=−1. The matched words had form A 1112 B and A 122 B. Taking A=1 reverse(s) 222 s and B=(s12)² worked for only 14 of the 63 binary strings s of length at most five. Replacing B by s 121 reverse(s) 2 worked for all 63. Section 5 derives the relation for arbitrary lengths.

## 4. The fixed-end census

The first scan retained the lexicographically smaller representative of each reflection pair. It grouped words by D(−1),D(−2) and compared all surviving polynomials coefficientwise. The larger scan joined two half paths, grouping by total mass and Σ i(n+1−i)w_i. The leading coefficient fixes the count of twos, and the linear coefficient is minus the weighted sum by deleting one site. If the half determinants are b,f and their innermost deletions a,e, the joined determinant at −1 is bf−ae. At odd length first append the center digit c to one half by (a,b)←(b,(2+c)b−a). Exact coefficients decide the remaining matches. The total number of representatives was checked against (2^n+2^ceil(n/2))/2.

In the table a pair is a class of exactly two representatives. A move reverses a factor in (1), with whole reflections identified. Disconnected counts refer to classes for which these moves do not connect all members.

| Lengths in order | Pair counts | Disconnected counts |
|---|---|---|
| 2–7 | all zero | all zero |
| 8–15 | 1, 0, 0, 4, 0, 0, 12, 4 | all zero |
| 16–22 | 0, 22, 0, 24, 56, 0, 0 | all zero |
| 23–27 | 152, 38, 0, 250, 112 | 0, 2, 0, 16, 0 |
| 28–32 | 0, 600, 0, 216, 996 | 0, 0, 0, 0, 4 |

There is one additional quadruple at 26. At 32 the scan covered 2,147,516,416 representatives and the preliminary key left 243 surplus polynomial buckets. Through 22 the filter had no false coincidences. The preliminary focus on length 26 missed two earlier exceptions at 24. They are precisely the two choices of binary separator in §3. Thus 24 is both the first disconnection and the first loss of a binary spectral equality under variation of contrast.

### 4.1. The sixteen exceptions at length 26

Twelve pairs follow from (3). Place blocks of a common depth with possibly different bit vectors between single separators. Translate all bit vectors by the same vector keeping every entry binary. The right compliance change of one block cancels the left compliance change of the next by the complement rule. Couplings and determinant prefactors are unchanged. For arbitrary diagonal labels the same calculation replaces x by the initial difference A₁−B₁. The resulting equalities are universal.

For the remaining four pairs let T(u)=[[u,−1],[1,0]], J=T(0) and let M(W) be the ordered product of T over the labels. With a common separator label c define

    H(W)=T(c/2) M(W) T(c/2) J^(−1).

Because T(c/2)J^(−1)T(c/2)=T(c), this representation multiplies under joining with c. Its lower-left entry is D(W). Reversal acts by exchanging diagonals and retaining off-diagonals, an operation denoted by a star on matrices. The identity holds for one letter by multiplication and extends since the star reverses products.

For any fixed module and its reverse the two possible matrices share both off-diagonals. Take a list X of such modules and let Z reverse their order without flipping them. The diagonal entries of the two products agree. In a diagonal matrix product entry each returning index path uses equally many transitions in either direction. Reversing that path exchanges the off-diagonal factors with unchanged product. This is the same path identity that preserves optical transmission in the mirror-stack calculation of Run 104 FOUR F1.

Writing X,Z also for the matrices, with diagonals (a,d),(e,h) and g=Z₂₁, direct multiplication gives

    (X Z* Z−Z Z* X)₂₁=2g(de−ah)=0.

Exchanging X,Z gives the version with middle X*. The four exceptional pairs use three orientations of 12 per list and separator 1 or 2. For example X=12121121 and Z=21121112 with middle X* and separator 1 give one pair up to reflection. An auxiliary enumeration of orientation lists modulo reversed negation used reduced diagonals z+t(s_i−s_{i+1})/2 for orientations s_i=±1. Through list length 15 the nontrivial counts were two classes at nine, four at twelve and 24 at fifteen. Evaluation on the full square {0,…,m−1}² after filtering sufficed at length m since each variable has degree at most m−1.

## 5. When a spring disappears from a measured response

Disconnect one internal spring. Read each arm from its wall toward its free tip. All other springs have unit stiffness and all masses are positive. For an arm W let

    E_W=D(W)−R_W.

The free tip loses one unit of diagonal stiffness, giving this determinant by expansion. Its value at x=0 is one. Reconnect the two arms A,B with spring stiffness κ>0.

**Theorem 1.** The following four statements are equivalent as rational identities in squared frequency.

1. Equal in-phase forces at the two outside beads produce zero extension of the joint.
2. The entire displacement under those forces is independent of κ.
3. The sum of the two driven displacements agrees at two distinct positive settings of κ.
4. E_A=E_B.

Let K be the disconnected dynamic matrix, v the signed difference of the tip vectors and f the sum of the two driven endpoint vectors. Put r=vᵀK^(−1)v. The inverse changes by

    −κ K^(−1)v vᵀK^(−1)/(1+κr).

By the corner cofactors, vᵀK^(−1)f=1/E_A−1/E_B. The joint extension equals this difference divided by 1+κr. The summed endpoint response changes by −κ times its square before division by 1+κr. Subtract the two settings. Their distinct stiffnesses force the square to vanish identically if the responses agree. Conversely vanishing removes the entire displacement correction. Ordinary forced observations are interpreted away from poles. Degree equality also forces equal arm lengths.

When the determinants agree, the joint gives equal changes to the two diagonal endpoint compliances, since the two tip-to-end entries agree in magnitude. Thus h of the full module remains fixed as κ changes. In the rigid limit the two tip masses add and the exterior links remain. This gives a mechanism for equality of h across different lengths.

### 5.1. A family with arbitrary positive masses

Let U be any word of positive masses and m>0. Set W=U (2m) U* and V=U* (2m) U. Take the arms W m and V m. With a=2−mx and b=2−2mx=2(a−1), the palindrome W satisfies

    2E(W m)=bD(W)−L_W−R_W=tr(T(b)M(W)).

The corresponding product for V is a cyclic shift. Thus E(W m)=E(V m). For m=1 and U=12 the full module is X in §3 at κ=1 and Y in the rigid limit. The corrected word pattern of §3 corresponds to U=1 reverse(s) 2. The choices U=112 and 122 with either binary separator account for the four disconnected fixed-end pairs at 32.

### 5.2. Fixed and moving eigenvalues

For equal E on two arms of length n each disconnected squared frequency λ_i occurs twice. Each arm has simple positive eigenvalues and nonzero tip displacement by the tridiagonal recurrence. In each two-dimensional eigenspace exactly one direction cancels the joint extension. These n directions retain their eigenvalues. In mass-normalized coordinates the remaining sector is diagonal with the n distinct λ_i plus κccᵀ for a vector with every component nonzero. Its secular equation is

    1+κ Σ c_i²/(λ_i−x)=0.

There is one root in each consecutive gap and one above the largest λ_i by strict increase in x between poles. At a root the derivative with respect to κ is −1/κ for the left side at fixed x, so the implicit derivative of x is strictly positive. Thus precisely the odd-indexed squared frequencies in increasing order stay fixed, and every even-indexed one moves upward. The vanishing cross-response vᵀK^(−1)f has zero residue at each pole. Hence the equal-end forcing projects only onto the fixed directions. The moving modes are present in the mechanical spectrum while absent from this response.

## 6. Free-tip census and recursive construction

For a fixed module U join any orientations of U with masses 2m and append m. Reverse the module order without changing orientations. The H₂₂ entry of §4.1 for c=2−2mx is (1−mx)D−R, precisely the determinant after appending a free tip m. The returning-path identity preserves this entry. Thus the reversed list has the same E. The lists 21,21,12 and 12,21,21 joined with twos and finished with one give the nine-site pair 212212121 and 122212211. These odd-length arms fall outside the even-length family in §5.1.

The free-tip enumeration keeps ends labelled. Through 17 the scan compared coefficients after filtering at −1 and −2. The larger scan used the number of twos and Σ i w_i, because the static Green diagonal at distance i from the wall equals i. At −1 the free-tip initial diagonal is 1+w_i. Exact comparisons removed 101147 surplus filter buckets at length 25.

| Arm length | Two-member classes | Four-member classes | Disconnected classes |
|---|---|---|---|
| 1–5 | all zero | all zero | all zero |
| 6–11 | 1, 0, 2, 2, 6, 0 | all zero | all zero |
| 12–17 | 21, 0, 28, 24, 66, 0 | all zero | all zero |
| 18–21 | 165, 2, 294, 112 | 1, 0, 0, 0 | 1, 2, 0, 0 |
| 22–25 | 496, 0, 1311, 76 | 0, 0, 4, 0 | 0, 0, 2, 4 |

Through 17 a single list reversal relates each pair. At 12 the same mate can be described with module spacings three and six. At 18 three pairwise comparisons lack a direct move. The four-member class is connected by successive moves and one two-member class is disconnected.

For any equal-E arms A,B of length n let X=A B* and denote their disconnected wall-side compliances by g_A,g_B. Section 5 gives h_X=g_A−g_B. For a single mass c compare the arms

    X c A      and      X* c B.

At c the two Schur diagonals subtract R_X/D_X+g_A and L_X/D_X+g_B, equal by the identity for h_X. The determinant prefactors D_X E_A and D_X E_B agree. Thus the two arms have equal E at length 3n+1. The same argument applies after rigid fusion of the two tips in X, reducing the length to 3n. For binary tips both equal to one, the fused mass is two. Starting from A=122211 and B=212121 yields the exceptional length-18 pair by fusion and two length-19 pairs by the ordinary join. The eight-site arms give the corresponding length-24 and length-25 constructions.

An initial check assumed that every such pair lay outside the list reversal moves. It failed for the rigid construction at length 18 with c=2. The corrected calculation separated polynomial equality from move connectivity. For U=12,112,122 and two choices of c in each of three constructions, all 18 equalities held. The six fixed-end swaps and six ordinary free joins were disconnected from their respective earlier moves. The rigid c=1 pairs were disconnected, while the rigid c=2 pairs were connected. Indeed with P=U and Q=U*, the latter lists read P Q Q P P Q and Q P P Q Q P with twos between modules and one appended. They reverse each other. The constructions account for all disconnected classes in the displayed censuses. A classification at unrestricted length remains open.

## 7. Reproduction and measurement choice

Run 105 FOUR F105-1–32, F105-52–54 and the corrected bracket in F105-85 supply the calculations. The Run 109 register M4.5 and M4.25–28 gives the complete relative paths and native receipts.

* The fixed-end calculations use `probe.py`, `census.py`, `extend.py`, `exceptions.py`, `classify.py`, `perturb.py` and `lifted.py`. The operator submissions are `beads.json` and `beadsB.json` with returns `FOUR_BEADS_8.json` and `FOUR_BEADS_8B.json`.
* The modal and forced-response checks include `modes.py`, `contrast.py` and `readout.py`. The contrast calculations use `swap.py`, `slope.py`, `split.py`, `family.py`, `ansatz.py` and `ansatz2.py`.
* The labelled arm counts and overlap checks use `arms.py`, `arm_moves.py`, `arm_ext.py`, `coverage.py` and `coverage2.py`. The first coverage assertion is retained with its correction.

A calibrated right-end compliance distinguishes every orientation in (3), even though all frequencies agree. By contrast, varying the joint stiffness in Theorem 1 changes half the eigenvalues while preserving every displacement under the specified force. These examples motivate recording the load vector and the observed component alongside any proposed uniqueness claim.

<a id="four-draft-F9"></a>
<!-- F9 · manuscripts/F9.md -->

# Conditioning and sample placement in Fourier blocks

Sean Brady  
26 December 2026

## Abstract

For a signal on K consecutive modes of an M-point Fourier grid, the least singular value of a sampling matrix can be exponentially small. We compare three ways to add a fixed number of measurements. Extending a consecutive band improves the minimum by order M^(p/2) for p extra rows. Sampling near Hermite zeros opposite the band achieves order M^p. A comparison of two rectangular asymptotic expressions identifies p of order √M as a transition scale and isolates the uniform estimate still needed there. A positive-moment calculation supplies a separate numerical certificate at K=M/2.

## 1. The square extremum

Use the unnormalized Fourier matrix, with entries of modulus one. Let V consist of K consecutive columns and K distinct rows. Index the singular values σ₁≤⋯≤σ_K from the smallest. Translating the column block and rotating the grid nodes changes only unit phases.

**Theorem 1.** For each d≤K the maximum over row choices of ∏_{i≤d} σ_i^(−1) occurs on a cyclic interval. For d=1 it is strict outside such intervals when 1<K<M−1.

Write the selected full rows as [V W] with powers starting at zero. Put P=V^(−1), A=PW. Orthogonality of the full rows gives

    M PP*=I+AA*.                                                     (1)

Take a d-row set U in A and d column exponents from K through M−1. The corresponding minor equals the determinant of V with columns U replaced in order by those powers, divided by det V. This follows by multiplication by P. Sorting the new exponents e₀<⋯<e_{K−1} contributes sign

    (−1)^(Σ_{u∈U}(K−1−u)−d(d−1)/2).

After sorting, the alternant quotient is the Schur polynomial whose partition is the reversal of e_j−j. It fits in a K by M−K rectangle. The root-of-unity inequality of [Rietsch, Proposition 11.1 and Remark 11.2](https://arxiv.org/pdf/math/0112022#page=22) bounds its modulus by the value on K consecutive roots centered about one. On those nodes the sorted ratios are positive by the sine product for a geometric Vandermonde. Thus the matrix of d-minors has a comparison matrix with signs depending only on its rows, up to removable phases. Taking absolute values bounds the spectral norm, and removing row signs preserves it. The singular value decomposition identifies this norm with the product of the largest d singular values of A. For d=1 the one-box partition is the sum of the nodes. Projecting onto its direction shows strict loss outside cyclic intervals, since the K largest projected cosines occupy consecutive sites. The comparison matrix is positive in modulus, so strict loss in one entry decreases the top singular value.

For (1), let x_i be the decreasing logarithms of singular values of A padded by −∞ to K. The preceding comparison bounds their prefix sums. It also bounds Σ_{i≤d}(x_i−t)_+ for every t, by maximizing the first j sums minus jt over 0≤j≤d. Integrating against the second derivative of log(1+exp(2t))/2 transfers the comparison to the logarithms in (1), after the common subtraction of log M/2. This establishes the theorem.

## 2. Two regimes for a consecutive rectangle

Take L≥K rows and K consecutive columns. Put α=K/M, β=L/M, p=L−K and

    I(x)=∫₀ˣ log(2 sin πu) du,      E(x)=−2[I(x/2)+I((1−x)/2)],
    c=cot(πα/2).

All estimates below keep d fixed. For fixed p≥0 and α bounded away from zero and one, Run 104 FOUR F41–42 gives the following expansion on consecutive rows. Define

    S=2√2 M exp(−ME(α)) (4M/π)^(d−1)/(d−1)!
        · (4M/(πc))^(p/2) √((d−1)!/(p+d−1)!).

Then

    σ_d/S = 1−π[7+6d(d−1)+6pd−3p²−3p]/(24M sin πα)+O(M^(−2)).        (2)

### 2.1. Origin of the factorial

Transpose the rectangle so the extra samples are columns. Split A of §1 as [D B] with the p new columns in D. Its rectangular Gram matrix is V(I+DD*)V*. Combining this with full orthogonality shows M/σ_d² is one plus the dth largest eigenvalue of G=B*(I+DD*)^(−1)B at the small singular end. The elementary symmetric sum e_d of these eigenvalues is the coefficient of z^d in

    det(I+DD*+zBB*)/det(I+DD*).

Cauchy–Binet selects d columns from B and subsets of the p fixed columns from D. Each omitted fixed column loses an exponential with rate I(α)−2I(α/2)=2∫₀^(α/2)log(2cos πx)dx>0. The remaining fixed-order sine factors and counts have polynomial cost. Thus the numerator and denominator both use all p fixed columns to leading order. In the centered Gaussian evaluation of the squared minors, the row count becomes p+d instead of d. The ratio of ordered Gaussian Vandermonde integrals contributes, after taking the square root,

    (4πc)^(−pd/2) ∏_{j=0}^{d−1} √((p+j)!/j!).

Indeed successive monic Hermite squared norms for weight exp(−2πcu²) have ratio j/(4πc). The extra row Vandermonde and fixed-to-free sine quotients supply (πc/√M)^(pd). Taking consecutive ratios in d and inverting gives the extra p-dependent factor in S. The next-order expansion of these sine quotients and Gaussian sums is the fixed-p input in (2).

This method uses e_d in place of the leading eigenvalue product with relative error O(M^(−2)). To see the error control, e_{d−1}e_{d+1}/e_d²=O(M^(−2)) from the leading terms. In e_d² a pair of distinct d-subsets maps to subsets of sizes d−1,d+1 by moving the first element of the first set absent from the second. Multiplicity is at most d+1 and products are unchanged. The diagonal terms therefore exhaust e_d² to this accuracy. Their sum divided by e_d is a lower bound on the largest d-fold product.

### 2.2. Separated fractions and arbitrary rows

Now keep (α,β) in a compact subset of 0<α<β<1. For consecutive rows and for the minimum over all choices of L rows,

    log σ_d=−MJ+O_d(log M),
    J=∫₀^α atanh(cos(πβ/2)/cos(πu/2))du
     =E((β+α)/2)−E((β−α)/2).                                         (3)

For the interpolation argument center the L cells on [−πβ,πβ] with width 2π/M. Define s(u)²=1−cos²(πβ/2)/cos²(πu/2). Let λ_s be the probability measure for which x=sin(θ/2) has arcsine density on [−s,s]. The measure μ=∫₀^α λ_{s(u)}du has mass α. Relative to angular density 1/(2π), its density inside the arc is

    (2/π)arcsin min(1, sin(πα/2)/√(1−cos²(πβ/2)/(1−x²))),

by substitution of sin(πu/2). In particular the outer portion |x|≥s(α) is saturated.

In the logarithmic chord potential U, pairing opposite angles gives the factor 4|x²−sin²(φ/2)|. The arcsine potential contribution is log s plus arcosh(|x|/s) when |x|>s, and log s otherwise. This follows by factoring x−s cos t into reciprocal roots and averaging the logarithm on the circle. The minimum U₀ occurs throughout |x|≤s(α), and the maximum U_π at the antipode. Their difference is the integral in (3). Factoring the cosine sums and differences and using E′(x)=log cot(πx/2) gives its second form.

Select cell midpoints at increases of the floor of M times cumulative μ. Each increase is at most one and there are K chosen points. Count discrepancy on every interval is bounded. Truncate log chord below at −log M. Its variation is O(log M) and the omitted integral times M is bounded by the density cap. Summation by parts thus bounds a product of distances above by exp(MU(θ)+O(log M)), with matching lower estimate if all distances are at least 1/M. Deleting a fixed number of points changes the truncated sum by O(log M).

For arbitrary observed rows cut the circle at the evaluation point and select the same ranks among the L ordered observations. Each absolute cardinal factor at the cut with anchor t_j has form sin(t/2)/|sin((t−t_j)/2)|. Moving t toward the anchor on its own side increases this ratio by differentiation. Compress all observed ranks to minimum grid spacing about the anchor. The resulting denominator product is bounded below using U₀, and the numerator above using U_π. Interpolation and Parseval give σ₁≥exp(−MJ−O(log M)).

Conversely, on consecutive rows select nodes for mass (K−d)/M. Multiply their monic vanishing polynomial by all polynomials of degree below d. Unselected observations are within one cell of the minimum plateau, so the first factor is bounded by exp(MU₀+O(log M)). At d separated grid points near the antipode it has magnitude exp(MU_π+O(log M)). Interpolation there bounds the second factor's coefficient norm by its maximum at those points times a fixed power of M. Parseval and the d-dimensional variational principle give the reverse bound for σ_d. Replacing K−d by K costs O_d(1) in the exponent under the separated-fraction assumption.

## 3. Matching the rectangular expressions

For consecutive observations write A=πα/2, B=πβ/2, r=cos B/cos A, s=√(1−r²), κ=sin A/(2π cos B). The separated-fraction prefactor prediction of Run 104 FOUR F49 is

    R=2√(r/s)(2 sin A/cos B)^(1/4) M^(3/4) exp(−MJ)
       · [(4r/s)√(2κM)]^(d−1)/√((d−1)!).

This prediction uses the interior-band and off-arc monic asymptotics in [Geronimo and Liechty, §2, equations (2.26), (2.32), (2.34)](https://arxiv.org/pdf/1901.03453#page=14), including fixed degree shifts. The centered lattice there gives odd L. Run 104 FOUR F65 treats the even continuation under the corresponding inputs. We compare the two explicit expressions first, independently of those hypotheses.

**Theorem 2.** For p→∞ with p=o(M) and α in a compact subinterval of (0,1),

    log(R/S)=π[p²−(2d−1)p]/(8M sin πα)+O_d(1/p+p³/M²).                (4)

Put x=p/(2M), t=πx. Then J=E(α+x)−E(x). Integrating E′ at zero and expanding at α gives

    M(E(α)−J)=p log(4eM/(πcp))/2 + πp²/(8M sin πα)+O(p³/M²).

Also r=cos(A+t)/cos A and s²=(2t/c)[1+t cot(2A)+O(t²)]. After extracting the leading powers the log prefactor contributes −(2d−1)t/(4sin πα)+O_d(t²), using tan A+cot(2A)=csc(2A). Stirling expansion of Γ(p+d) in S leaves the same common factor

    2(2/π)^(1/4) M p^(−1/4) exp(−ME(α)) (4eM/(πcp))^(p/2)
       · (4M/(π√p))^(d−1)/√((d−1)!).

This gives (4). Retaining the factorial exactly amounts to dividing R by

    B_d(p)=√(Γ(p+d)/(√(2π) p^(p+d−1/2) exp(−p))).

For log((R/B_d(p))/S) the error improves to O_d((p³+p²)/M²) for 1≤p=o(M). A further factor exp(−π[7+6d(d−1)]/(24M sin πα)) then reproduces (2) through relative order 1/M for every fixed positive p.

In particular R/S tends to one for growing p=o(√M). For p/√M→λ>0 and α→a the ratio tends to exp(πλ²/(8 sin πa)). This is a limit of formulas. Establishing the corresponding limit of σ_d/S requires a uniform estimate in the transition region.

### 3.1. Normalization check

For the degree-K monic polynomial on L observed nodes of mass 1/M, the squared norm h_K is the reciprocal of M times the final diagonal entry of the inverse unnormalized Gram through degree K. This follows by minimizing the quadratic form with leading coefficient fixed. The calculation underlying R uses h_K∼s exp(2MU₀). At M=480 the following ratios compare that scale with a possible extra factor exp(2MU₀/K) in the interpretation of equation (2.36) of the cited paper.

| K | L | h_K/[s exp(2MU₀)] | Possible extra factor |
|---:|---:|---:|---:|
| 120 | 241 | [0.9977220558,0.9977220559] | [0.4753832851,0.4753832852] |
| 160 | 321 | [0.9984347016,0.9984347017] | [0.7270562316,0.7270562317] |

The finite measurements distinguish these scales. The convention in (2.36) remains to be reconciled. Equation (3) and the comparison in (4) are independent of this normalization.

### 3.2. Finite rectangular checks

For the centered L-row Gram G the diagonal is L and the entry at lag j is sin(πLj/M)/sin(πj/M). The first recurrence in `indexing_fault.py` paired descending coefficients with ascending lags and its output is invalid. Correcting the order in `rect_rate.py` still lost interval positivity at M=384 in all three cases at 1536 trits. The revised method uses a triangular transformation T suggested by the recurrence and checks it against the original Gram. If the maximum absolute row sum of TGT*−I is ε<1, then

    (1−ε)G^(−1) ≤ T*T ≤ (1+ε)G^(−1).

This follows from the equal eigenvalues of TGT* and G^(1/2)T*TG^(1/2). The top eigenvalue of H=T*T lies between tr(H²)/tr(H) and √tr(H²). At 464 trits `rect_cert.py` obtained ε<10^(−12) at M=384. In order of fractions (1/4,1/2), (1/3,2/3), (1/4,3/4), the enclosures of σ₁ exp(MJ)/M^(3/4) were [2.214605758,2.215365001], [1.990925290,1.991968110], [1.593217463,1.595250004]. At M=240,K=60 the first singular value divided by R lay in [0.99276524,0.99333239] at L=121 and [0.99278552,0.99333879] at L=120. These calculations cover both parities.

## 4. Where to put p additional rows

Start with a consecutive square V and add p fixed rows to form S_aug. The added Gram matrix has rank at most p. Its nullspace intersects the span of the first p+1 right singular vectors of V, so the new minimum is at most σ_{p+1}(V). We call their ratio the efficiency.

**Theorem 3.** Put v=c/(4π). Let ξ_i be the roots of the degree-p monic Hermite polynomial orthogonal for exp(−x²/(2v))dx. Place the p rows opposite the original band center at offsets √M ξ_i in grid units, rounding to nearest sites. The efficiency tends to one. Compared with extending the original band by p rows, the resulting gain is asymptotic to

    (4Mc/π)^(p/2)/√(p!).                                             (5)

For continuous locations there are placements at zeros of the (p+1)st smallest singular mode with efficiency exactly one for all sufficiently large M in the interior aspect range.

### 4.1. The design polynomial

Let z_i denote the proposed offsets divided by √M and Q(y)=∏(y−z_i). For bounded, initially separated offsets, the inverse trace is

    tr((S_aug* S_aug)^(−1)) ∼ exp(2ME)/(4M²) (π²/M)^(2p)
              · h_p(c) ∫ Q(y)² exp(−2πy²/c)dy,                        (6)
    h_j(c)=j! (4πc)^(−j)/√(2c).

To derive this formula transpose the square convention in §1 so Aᵀ interpolates the original values to the missing band and Dᵀ interpolates to the p new positions. Then M times the trace is tr((I+DD*)^(−1)(I+AA*)). The identity part costs at most K. The other part is the coefficient of t in det(I+DD*+tAA*) divided by det(I+DD*). As in §2.1 the leading minors retain all anchors. The extra row and free column supply [exp(ME)/(2M)]² and two factors √M from the meshes. Row and column Vandermonde distances to the anchors supply (π²/M)^(2p) after squaring. The ordered Gaussian row integrals have ratio h_p(c). The remaining column integral contains Q² because each free column has one difference from every anchored site. This gives (6) after division by M.

The same argument applies to offsets approaching one another with spacing at least a fixed inverse power of M. Factor out the exact anchor differences before taking limits. The loss from dropping an anchor remains exponential compared with any inverse power. For continuous y in original grid units the centered interpolation weights are

    ∏_{l≠j, 0≤l<K} sin(π(y−l)/M)/sin(π(j−l)/M).

Removing the common numerator product leaves a cosecant matrix up to row weights. The Cauchy determinant gives the same sine differences, and the anchor-only products cancel in (6).

The monic Hermite polynomial P minimizes the integral by ∫Q²w=∫P²w+∫(Q−P)²w for w(y)=exp(−y²/(2v)). At this choice h_p(c)h_p(1/c)=(p!)²/[2(4π)^(2p)]. The trace is therefore asymptotic to σ_{p+1}(V)^(−2) by (2). The inverse trace bounds the largest inverse eigenvalue above, while interlacing bounds it below. This yields efficiency tending to one. The gain over the square is (4M/π)^p/p! by (2). Dividing by the gain of the consecutive rectangle gives (5).

### 4.2. Continuous zeros and rounding errors

The square minor expansion in Run 104 FOUR F61–62 gives the normalized leading exterior product of d missing-band interpolation vectors, up to sign and vanishing norm error, as the normalized sample of

    ∏_{i<j}(y_j−y_i) exp(−πΣ y_i²/c).

This is the exterior product of the first d Gaussian-weighted monomials. The inner product of two unit decomposable exterior products is the determinant of the overlap matrix. When its modulus tends to one, each overlap singular value tends to one, hence the subspace projectors converge. Subtracting successive projectors and using convergence of Gaussian moments identifies direction d with the normalized degree d−1 Hermite polynomial times exp(−πy²/c).

The small singular mode of V at index d has this direction on the missing band by full-grid orthogonality. In the centered convention the interpolant may be chosen real, since the observed Gram and interpolation map are real and the singular scales separate. For d=p+1, fixed short intervals on opposite sides of each simple Hermite zero have positive limiting mass with opposite signs. Norm convergence forces at least one sample with the corresponding sign in each interval. Continuity supplies true zeros between them, with scaled offsets approaching ξ_i by shrinking the intervals. Sampling at those zeros preserves σ_{p+1}² as an exact Gram eigenvalue. Formula (6) leaves only o(σ_{p+1}^(−2)) for all other inverse eigenvalues combined. The preserved eigenvalue must therefore be the minimum eventually.

For offsets z_i=ξ_i+δ_i, the variation of Q is −Σδ_i P(y)/(y−ξ_i) to first order. These basis polynomials are mutually orthogonal because a mixed product contains P times a polynomial of degree p−2. Each squared norm equals the pairing with P′, since P′−P/(y−ξ_i) vanishes at ξ_i. Monicity and the Hermite derivative give that pairing as p h_{p−1}(1/c). The leading efficiency therefore loses Σδ_i²/(2v)+O(‖δ‖³).

To control errors on the grid scale, the two-free-column version of (6) gives e₂/e₁²=O(M^(−2)) for the amplified part of the inverse Gram. Its largest eigenvalue lies between e₁−2e₂/e₁ and e₁. After the anchor-only factors cancel, the centered sine and cosine expansions and Gaussian sums give the efficiency in the form

    √(h_p(1/c)/∫Q²w)+C(z)/M+O(M^(−2))

near distinct roots, with smooth C as in Run 104 FOUR §“How accurately must the extra samples be placed?”. Interlacing forces C(ξ)≤0. The true continuous optimizers approach ξ and their leading efficiency is at most one, forcing C(ξ)≥0. Hence at bounded errors e_i in physical grid steps from the Hermite targets,

    1−σ_min(S_aug)/σ_{p+1}(V)=(2π/(cM))Σ e_i²+O(M^(−3/2)).           (7)

### 4.3. Three layouts

Edge extension retains a consecutive band. Adjacent samples at the antipode instead have Q→y^p, giving limiting efficiency √(p!/(2p−1)!!) from the Gaussian moment. Hermite placement separates its offsets on the √M scale. At M=384,K=192,p=3, the following measured ratios use the same leading expression for σ₄(V) as denominator.

| Placement | Missing-band indices from zero | Ratio |
|---|---|---|
| Rounded Hermite roots | 86, 96, 105 | [0.96917389,0.96923271] |
| Adjacent center | 94, 95, 96 | [0.61335315,0.61338852] |

The one-row antipode check at M=6 had an inverse trace bound too large by a factor of 1.5. The centered starting Gram has diagonal 3, adjacent entries 2 and corners zero. Its eigenvalues are 3−2√2,3,3+2√2. Adding the row (−1,1,−1) gives diagonal 4 and all off-diagonals one, with eigenvalues 3,3,6. Thus equality with the original second value holds there as well.

## 5. A positive-moment certificate at half size

Take M=4n,K=2n and P_j=∏_{l=1}^j 2sin(πl/M), P₀=1. The dephased interpolation matrix of §1 has entries

    |A_jb|=(M/2) U_j U_b / sin((K+b−j)π/M),
    U_j=1/(P_j P_{K−1−j}).

This follows by dividing the alternants for one replaced exponent and using P_j P_{M−1−j}=M. The two central weights are maximal. Divide each weight by that maximum. At offsets ±(i+1/2) the normalized weight w_i satisfies

    w₀=1,     w_{i+1}/w_i=(1−tan((i+1)π/M))/(1+tan((i+1)π/M)).

Put x_j=π(j−n+1/2)/M and extend the weights by reflection. Since P_n/P_{n−1}=√2, the dephased matrix is Z=M/P_n⁴ times the kernel w_j w_l sec(x_j−x_l). Its positive Perron eigenvalue before multiplication by Z is λ, and (1) gives

    σ₁=√M/√(1+Z²λ²).                                                 (8)

For the million-square calculation keep i<T=10000 on each side. Each removed entry costs at most M w_T since the smallest cosine is sin(π/M)≥2/M. The spectral error is at most M² w_T. Reflection preserves the unique positive eigenvector of the central block. On the even subspace averaging opposite signs replaces the kernel by

    w_j sec(x_j) w_l sec(x_l) Σ_{a≥0}(tan x_j tan x_l)^(2a).

Every summand is positive semidefinite of rank one. Retain a=0,…,p−1 with p=8. The nonzero spectrum is that of the eight-dimensional Gram matrix

    H_ab=2 Σ_{i<T} w_i²(1+t_i²)t_i^(2a+2b),    t_i=tan(π(i+1/2)/M).

The omitted spectral norm is bounded by its trace, at most 2Σ_{i<T} w_i²(1+t_i²)t_i^(4p)/(1−t_i⁴). For any positive vector y the smallest and largest ratios (Hy)_j/y_j bracket the Perron root by multiplication against a positive left eigenvector. Twelve iterations with rescaling by floor√(M/2) gave the retained enclosure. Every iteration supplies valid bounds independent of convergence assumptions.

### 5.1. Controlling the scalar factor

For f(x)=log(2sin πx) use

    log P_n=M I(1/4)+log(2M sin(π/4))/2
            +Σ_{j=1}^5 B_{2j} f^(2j−1)(1/4)/((2j)! M^(2j−1))+R.

Here superscripts on f denote derivatives. Split off log(2πx). The Stirling error through order nine is at most 691/(2730·12·11·n^11). The sine product over nonzero integers bounds the tenth derivative of the smooth remainder by 4·9!·(4/3)^10 on [0,1/4]. The periodic Bernoulli factor divided by 10! is bounded by 4/6^10 from its absolute Fourier series. Multiplying these last two bounds by M^(−9)/4 gives the other contribution to |R|. The integrated sine-product series at half size uses 64 terms with remainder ≤3/16^65. To convert (8) in logarithms, write H₀=log(Zλ). The small correction log(1+exp(−2H₀))/2 is below one ternary grid unit after the check 2H₀>392.

Run 104 FOUR `large.py` used outward rounding at 196 trits. At M=2000000 and K=1000000 the certified unnormalized minimum is

    [3.850681136838507631259802141027932152,
     3.850681136838507631259802141027932153] × 10^(−506487).

By Theorem 1 this is the worst minimum over all million-row choices at these consecutive columns. The first calculation normalized by M, losing resolution in small projective iterates. Rescaling and changing truncation parameters restored the digits. Replacing a common geometric tail by the pointwise trace tightened the small direct checks. At M=128 the direct-to-reduced ratio lay in [0.99999999999799,1.00000000000201]. For the million-square example the ratio to the leading square prediction lay in [0.999999541850944982667797682901500024,0.999999541850944982667797682901500025].

## 6. Late coefficients at half size

For even M let t=π/M, G denote Catalan's constant and E=2G/π. Normalize by writing R₀=σ₁/(2√2 M exp(−ME)). The retained expansion starts

    R₀ ∼ 1−7t/24−59t²/1152−20111t³/414720−3066067t⁴/39813120+⋯.

Here is the recurrence specifying the higher terms. Against standard Gaussian measure use the formal kernel W(X)W(Y)sec(√t(X−Y)/2) with log W(X)=Σ_{j≥1}t^j L_j(X). The midpoint Euler–Maclaurin expansion of the two sine products gives

    L_j(X)=−2 Σ_l B_{2l}(1/2) tan^(2(l+m−1))(π/4) X^(2m)
                     /[(2l)!(2m)!4^m],     m=j+1−2l,

where 0≤l≤floor((j+1)/2), B denotes the Bernoulli polynomial and the superscript on tan denotes differentiation. Expand the secant formally before integration. Let A_j be the kernel coefficients, f₀=1 and E_X f_j=0 for j>0, with E_X denoting Gaussian expectation. Compute

    g_j(X)=Σ_{l=1}^j E_Y[A_l(X,Y) f_{j−l}(Y)],
    λ_j=E_X g_j,          f_j=g_j−Σ_{l=1}^j λ_l f_{j−l}.

The coefficients a_j of R₀ are those of the reciprocal of 1+Σ λ_j t^j. At any fixed order, expansion in a centered box and a Gaussian tail bound give a residual of the next order for the sampled truncated eigenfunction. The leading rank-one limit separates the relevant eigenvalue. This construction avoids integrating the remote poles of the unexpanded secant.

Run 104 FOUR §“A factorial bound” obtains |a_j|≤C^j j!. A log-kernel monomial of degree 2m at order j has coefficient bounded by C₀^j q! with q=max(0,2l−2) for the weight and zero for the log secant. In each case m+q≤j+1. For h factors of total order n the Gaussian norm costs at most C₁^n(Σm)!∏q!. Exponentiation divides by h!, and (n+h)!/h!≤4^n n! for h≤n. The number of choices grows at most exponentially. The same estimate passes to the isolated eigenvalue by the resolvent expansion on radius 1/2 about one, since factorial products over a composition of n are bounded by n!. Taking a reciprocal preserves the estimate. Thus Σ a_j z^j/j! converges near zero.

Two arrangements agreed through order 28, and all first 144 nonconstant coefficients were negative. At j=143 the ratio j a_j/a_{j+1} was about 3.63333. Extrapolations approached 3.6639, close to the candidate 4G≈3.66386238. At j=144 the normalized value −a_j(4G)^j/j! was about 3.82744. Forming the factorial quotient first hit a precision floor. Moving 4^j into the rational numerator restored resolution at 160 trits.

At M=120 the least available term by the recorded ranking occurred at n=139. Compensating the omitted power resolved a residual enclosure that previously included zero. In units exp(2ME)/M the residual after terms through n−1 lay in [−4.2964320048,−4.2964320047], and the first omitted term in [−0.9394866850,−0.9394866849]. The exact square-root correction in (8) suggests a contribution near −4 on this scale since (Zλ)^(−2)∼8M exp(−2ME). The truncation contribution, limiting residual, all-order signs and proposed ratio limit remain open.

## 7. Finite controls and source register

The square calculation in `edge_raw.py` reached the reciprocal-square grid floor at M=192. Moving the exponential into an inverse ratio resolved it at unchanged precision. At K=96 the first three ratios to leading order were [0.995213685,0.995222152], [0.986989218,0.987031769] and [0.970671288,0.970781755].

For the erasure application set r=M−K. The maximum row sum B* of [I A] is one plus the sum of the centered consecutive replacement ratios. With j=floor((K−1)/2) those ratios are

    ∏_{0≤a<r,a≠b} sin((K+a−j)π/M)/sin(|a−b|π/M),     0≤b<r.

Complementary Vandermonde products give the formula. Centering maximizes the sum by pairing reflected b values: each common pair contributes cos²x−sin²y_a with x=((K−1)/2−j)π/M and y_a=(a−(r−1)/2)π/M, decreasing with |x|. For r=2 the first calculation missed the half-step displacement at even M and failed at M=8. The corrected B*−1 equals cot(π/(2M)) for even M and csc(π/(2M)) for odd M.

The Run 109 index entries M4.4,12,14–18,31 locate the original evidence. The rectangular derivations use Run 104 FOUR F37,41–42,44–45,49–50,65,70 and Run 109 FOUR `fourier.py`. The design checks use `placement.py`, `placement.log`, `exact_place.py` and `exact_place.log`. The moment and series records include `large_first.py`, `large_uniform.py`, `large.py`, `large_final.log`, `large_check.log`, `series.log`, `growth.log`, `fast144.log`, `ratio144.log`, `borel.log` and `residual.log` in Run 104 FOUR. F7 uses the square comparison for real signed quadrature inversion. F10 uses the row sums for missing tones.

<a id="four-draft-F10"></a>
<!-- F10 · manuscripts/F10.md -->

# Reflection codes for binary mirror stacks

Sean Brady  
26 December 2026

## Abstract

Consider a lossless stack whose sheets have known magnitudes and unknown reflection signs. Different sign sequences can have identical complex transmission at all frequencies and hence identical reflected intensity. At a calibrated phase one complex reflection recovers the signs. For quarter-turn gaps and sufficiently strong sheets we determine the exact minimum separation with known or unknown length. When strengths can taper, a cubic correction attains the planar packing exponent with a single reading. Multiple frequencies distribute the required precision over independent real coordinates. We give error budgets for these measurements, including missing tones and a version using calibrated power measurements.

## 1. The observation channel

Use forward and backward amplitudes, with a sheet of sign x=±1 and magnitude 0<h<1 represented by

    S_x=(1−h²)^(−1/2) [[1,hx],[hx,1]].

A gap has matrix diag(exp(−iθ),exp(iθ)), with round-trip phase z=exp(2iθ). The product M maps right amplitudes to left amplitudes. With no incoming wave from the right the transmission is 1/M₁₁ and the reflection is r=M₂₁/M₁₁. The matrices preserve forward minus backward intensity and have determinant one. Thus |r|²+|1/M₁₁|²=1. We reference reflection to the first sheet. Prepending one sheet to a tail of reflection R gives

    r=(xh+zR)/(1+xhzR),       R=(r−xh)/(z(1−xhr)).                  (1)

The empty stack has reflection zero. Errors in this paper are absolute complex amplitude errors after calibration unless a component bound is specified.

### 1.1. Transmission twins

Let u⊗v concatenate copies of v multiplied by successive signs of u. If the block v has transfer [[a,b],[c,d]], negating all its signs negates b,c. Reversing its sheets and internal gaps transposes the matrix. In the product entry for a path returning to its initial channel the numbers of switches in the two directions agree. Therefore b,c enter through bc and reversing every copy leaves the diagonal entries unchanged. Reversing the entire product also allows reversal of the outer word, with the external gaps reversed. This path argument has a tridiagonal counterpart in F8.

For equal gaps, choose k factors independently of the form (1,±1,−1) and combine by ⊗. All 2^k words of length 3^k have the same transmission. The diagonal entries and bc are preserved at each stage, the latter by the determinant. The signs at zero-based positions 3^j recover the k choices. The first sign is positive and full reversal followed by normalization flips all choices, leaving 2^(k−1) classes modulo reversal and overall sign. Reflected intensity is common by flux conservation.

At h=1/2 strip the common sheet and gap scalars. Appending a sign x updates the top row by (a,b)←(2a+xzb,xa+2zb). For v=++− and u either ++− or +−− the common upper-left polynomial is

    512−416z²+306z⁴−368z⁶+128z⁸.

Exact enumeration through length 14 found one nonsingleton class at nine and four at twelve, with none at the other lengths from two onward. At depth five the 32 orientations had a common transmission denominator, exact flux conservation and distinct complex reflections at the phase in §2.

## 2. Recovering a finite stack at strength one half

Take z=(3−4i)/5=(2−i)/(2+i). In the Gaussian integers modulo 2−i substitute i=2 in the field of five elements. Equation (1) gives 2r=x in this field, since the tail denominator is invertible by induction from the empty stack. To read an unreduced fraction first cancel common factors of 2−i. A nonempty reflection has nonzero residue and the inverse in (1) reads the remaining stack. Thus one exact observation determines even the length.

For a known maximum length N≥1 use integer sheets [[2,x],[x,2]] and gaps diag(2+i,2−i). Their operator norms imply r=p/q with |q|≤B=3^N 5^((N−1)/2). Distinct ratios differ by at least 1/B². Set D=2B². A Gaussian integer reading Y with |Y−Dr|<1 suffices. Componentwise nearest rounding alone meets that budget. The native comparison FOUR_SEPARATION_243 returned COMPLETED with EXACT_LOG_EXPRESSION for log D=log 2+486 log 3+242 log 5, without a control_outcome field.

Recovery can avoid a table of all sign words. In the Gaussian lattice generated by (1,−Y),(0,D) the vector (q,Dp−Yq) has squared length below D. Every independent lattice vector has determinant magnitude at least D against it, so the shortest vector is proportional to it. Order the basis by length and subtract the nearest Gaussian multiple of the shorter vector whenever this shortens the longer. Integral squared lengths ensure termination. At termination the projection coefficient lies in the centered unit square, hence the perpendicular component of the longer has squared length at least half the shorter squared length. In a nonzero combination au+bv this gives the required shortest-vector bound for |b|²≥2. For a unit b it follows from nearest-multiple reduction, and b=0 is immediate. A shortest vector (u,v) recovers r=(v/u+Y)/D.

### 2.1. The quarter-turn alternative

At z=i the integer numerator and denominator update by (p,q)←(xq+2ip,2q+ixp). Modulo three, i is nonreal in the field of nine elements. Starting with p/q=0, a residue in {0,1,−1} keeps the new denominator nonzero and twice the new ratio equals x. Having recovered x, undo the step by

    (p,q)←(−i(2p−xq)/3,(2q−xp)/3).

For the maximum unnormalized denominator start (t,a,b)=(1,0,0) and update to (5t+4a,3b,4t+5a). This bounds the absolute coordinates of T=|q|²+|p|² and X+iY=2ip conjugate(q), whose exact update is (5T+4xX,−3Y,4xT+5X). Choosing x with the sign of X attains the envelope. The resulting signs satisfy x_{j+2}=−x_j. Since |q|²−|p|²=3^n, the exact maximum squared denominator is (t_n+3^n)/2. Use D=t_N+3^N for lattice recovery. At N=243 this reduces the sufficient scale from 402 decimal digits to 200. Rounded data recovered all 8190 nonempty stacks through length 12 and two length-1000 cases.

For h=1/2 the minimum squared distance at length four is 64/12769. At twelve the closest pair shares eight initial signs. Exact large-length spacing at this subcritical strength remains open.

## 3. Sharp separation with strong mirrors

Now take z=i and 1/√2≤h<1. Define C=(1+h²)/(1−h²), S=2h/(1−h²). The normalized state satisfies T²−X²−Y²=1 and updates by

    (T,X,Y)←(CT+xSX,−Y,xST+CX).

Here Y/T after the update equals 2 Re r/(1+|r|²). For |X|/T≤1/√2 the new xY/T is at least (S−C/√2)/(C−S/√2)≥1/√2. The invariant restores the input bound for the next step. Thus x Re r≥1/(2√2) and the first sign can be read directly.

Start (t₀,a₀,b₀)=(1,0,0) and iterate

    (t,a,b)←(Ct+Sa,b,St+Ca),        H_j=(t_j+1)/2.

As in §2.1 this is a simultaneous envelope attained by the repeating ++−− pattern and its variants. H_j is now a normalized maximum squared denominator.

**Theorem 1.** The minimum distance for known length n≥1 and the minimum over lengths zero through N≥1 are respectively

    Δ_n=2S/√((t_{n−1}+C)²+S² b_{n−1}²),
    E_N=√((C−1)/(2H_{N−1}H_N)).                                     (2)

A closest fixed-length pair has the extremal prefix and opposite final signs. For variable length an extremal stack and its truncation by one sheet attain the minimum. Strictly less than half the applicable distance permits unique decoding. The closest-pair midpoint is ambiguous at equality.

### 3.1. Last disagreement versus earlier disagreement

Reverse the transfer to compute the top-left entry, unchanged by transposition. For the last-sheet alternatives the two normalized squared denominators are (CT±SX+1)/2 with product

    ((CT+1)²−S²X²)/4=((T+C)²+S²Y²)/4.

The determinant magnitude between the first columns is S, unchanged through the common prefix. Division by the product of denominator magnitudes gives the first formula in (2) among final disagreements, by simultaneous maximization of T and |Y|.

For a common prefix of length m≤n−2 let u,v denote the suffix reflections with opposite first signs. Put U=2(Re u,Im u)/(1+|u|²), and similarly V. The signed first-coordinate bounds give |U−V|≥√2 and |U+V|≤√2. Also

    |u−v|≥(2+|u|²+|v|²)/(2√2)≥√((1+|u|²)(1+|v|²))/√2.

For the first row A,B of the prefix, normalized to unit determinant, the quantity |A+Bu|²/(1+|u|²) equals

    [T+L·U+(1−|u|²)/(1+|u|²)]/2,

where T=|A|²+|B|²≤t_m and |L|=√(T²−1). Bounding the geometric mean for the two suffixes by the arithmetic mean gives output separation at least √2/(t_m+√(t_m²−1)/√2+1). For m≥1, t_m≥3. Meanwhile t_{n−1}≥Ct_m and b_{n−1}≥St_m. The final-split distance is at most 2S/(√(C²+S⁴)t_m), strictly smaller since C²/S²+S²≥9 and √2(1+1/√2+1/3)<3. At m=0 compare 1/√2 with the upper bound 2/3. This excludes all earlier disagreements.

### 3.2. Unknown length

Every nonempty suffix has T≥C. After the first sheet this follows inductively from CT−S√(T²−1)/√2≥C for T≥C≥3. Remove a shared prefix in the determinant of the two first columns. If one suffix is empty, the determinant magnitude is at least √((C−1)/2), attained by one sheet against empty. If both suffixes start with opposite signs, their separation is at least 1/√2 and their denominator magnitudes at least √((C+1)/2) each. This gives at least the same determinant bound. Unequal original lengths give denominator product at most √(H_{N−1}H_N), attained simultaneously by an extremal stack and its truncation.

The fixed-length Δ_n decreases with n. At t,a,b after N−1 steps the invariant gives (t+C)²+S²b²≤(Ct+1)². Consequently

    E_N²/Δ_N² ≤ (Ct+1)²/[2(C+1)(t+1)(Ct+Sa+1)] < 1/2.

This completes (2). At h=1/√2 and length four, Δ₄²=8/2665 and E₄²=1/1170. At this strength Δ_n^(1/n)→2−√3 by the dominant eigenvalue 2+√3 of the envelope recurrence.

### 3.3. Decision boundaries and implementation checks

For known length peel the first n−1 signs and choose the nearer of the last two predictions in the original observation plane. For a prefix of length m≤n−2 the decision boundary before applying the prefix is the imaginary axis with infinity included. In sphere coordinates

    W(u)=(2 Re u,2 Im u,1−|u|²)/(1+|u|²)

the angle from the true suffix to any boundary point is at least π/4. The normalized chord is therefore at least sin(π/8), and the vector sum has length at most 2cos(π/8). In the denominator calculation the coefficient vector (L,1) has length T. This gives distance to the transformed boundary at least 2tan(π/16)/t_m>1/(3t_m), exceeding the last-pair half-distance bound. With unknown length first check whether the prefix alone lies within E_N/2 of the observation. Stop if so. Otherwise peel until one slot remains, then compare the possible extensions.

An initial check lacked an import. A second version omitted the normalization of the two suffix denominators, giving squared numerator eight instead of 32 at the threshold. The corrected determinant formula agreed with exhaustive fixed-length checks through 13 and variable-length checks through 12. All 56 known-length decodes of the closest-pair members at lengths 1,2,3,4,10,100,1000 with four noise directions at 99.9% of the radius recovered their inputs. The analogous variable-length checks succeeded at N=1,2,3,10,100,1000.

## 4. Strength allocation and phase choice

For graded strengths h_j≥1/√2 use C_j,S_j in physical order from the illuminated end to compute the envelope. This computes the reversed prefix by prepending, preserving its denominator magnitude by transposition. With t,a,b after N−1 steps and C,S for the last sheet,

    Δ_N²=4/[b²+(t+C)²/(C²−1)],
    E_N²=2(C−1)/[(t+1)(Ct+Sa+1)].

The common cone is preserved step by step. For m≤N−2 the penultimate update alone gives b≥√8 t_m, so the last-sheet half-distance is below the decision margin 2tan(π/16)/t_m. An early stop versus nonempty suffix u has distance |u|/(|A| |A+Bu|)≥(√2−1)/H_m since every nonempty suffix has T≥3. Meanwhile t≥3t_m gives E_N H_m≤1/√6. Thus the same extremizers work with grading. All 510 schedules through N=8 with strengths in {5/7,99/100} agreed with the known-length formulas, as did all 254 schedules through N=7 for variable length.

The envelope increases coordinatewise in the earlier strengths. In the last strength, (t+C)/√(C²−1) decreases strictly, as does

    (Ct+Sa+1)/(C−1)=t+(t+1)/(C−1)+a√((C+1)/(C−1)).

Consequently independent allowed strength intervals above threshold are optimized by their minimum earlier strengths and maximum last strength.

### 4.1. The uniform first-sign threshold

For equal gaps z=exp(iφ) put δ=dist(φ,πℤ). Uniform first-sign separation over all lengths holds exactly when

    h≥cos(δ/2).

For necessity use a repeated positive cell, whose determinant-one matrix has absolute trace 2|cos(φ/2)|/√(1−h²). Changing z to −z replaces the cosine magnitude by the sine magnitude and corresponds to alternating the sheet signs by (1). Below threshold one of these traces is strictly below two. The corresponding distinct unit eigenvalues have powers approaching one simultaneously by circle recurrence. Opposite stacks then approach reflection zero together.

For sufficiency fix α=δ/2>0 and allow even irregular phases with distance at least 2α from πℤ and strengths at least c=cos α. The transverse coordinate 2r/(1+|r|²) has modulus ≤1. Inductively its signed real component after a sheet is at least c. The next gap rotates this cone to a direction with real component bounded in absolute value by c. Mixing gives a signed component at least (S−Cc)/(C−Sc)≥c by S/C≥2c/(1+c²).

Within this cone a minimum for known length can still be found among pairs differing only at the last sign. After any common prefix m≤N−2 extend it to N−2 by choosing signs that increase T by factors at least C_j. At the penultimate sheet choose the sign maximizing the absolute imaginary coordinate after the final rotation. The two possible coordinates differ by 2S_{N−1}T_{N−2}|sin φ_{N−1}| in magnitude of their difference. Thus one has |Y|≥T_m·2c sin(2α)/(1−c²)≥√8 T_m. This gives a final-pair half-distance below the earlier boundary margin of §3.3.

### 4.2. Ten-sheet phase optimization

The quarter turn minimizes the strength needed for the uniform sign rule. For ten sheets it need not maximize the minimum distance. At h=3/4 the discrete scan z=(30+ki)/(30−ki), 0≤k≤30, selected k=26 with squared gain between 1.137110 and 1.137111 over z=i. At h=4/5 the continuous optimum, up to conjugation and alternating signs, satisfies

    0.127690372850092035918564930801 < |cos φ| < 0.127690372850092035918564930802.

The squared minimum lies in [0.0000000000005876421337837104565784023161, 0.0000000000005876421337837104565784023162]. The squared gain lies in [1.11141176556460807755,1.11141176556460807756].

For the continuous certificate write x=|cos φ|∈[0,1]. For each nine-sign prefix w let P_w be the product of squared magnitudes of the two top-left entries after appending either sign. The integer recurrence (A,B)←(5A+4szB,4sA+5zB) at sign s gives these polynomials by autocorrelation, since the lag-j pair contributes 2cos(jφ) times its coefficient. Choose the phase representative with cos φ≥0. The last-split squared distance is 40²·9^18/P_w by the determinant. The minimum over all words is at most this numerator divided by max P_w, with equality for x≤7/25 by the cone argument.

The two active prefixes are `+--++--++` and `++---++--`. On [127,128]/1000 their polynomials decrease and increase respectively and cross once. The other 254 are strictly smaller at that crossing. Exterior witnesses are the first active prefix on [0,127]/1000, `++--+++--` on [128,346]/1000 and `+++++++++` on [346,1000]/1000. Their polynomials exceed the crossing value there. These inequalities follow from positive coefficients after substituting x=(l+rt)/(d(1+t)) for each interval [l/d,r/d] and clearing denominators. The retained calculation used 160 bisections and 160-trit interval evaluation.

The initial scan displayed zeros after multiplying squared distances by 2^30 and rounding to integers. Its prefix identities were retained. Requiring dominance over the whole coarse bracket failed. Isolating the crossing to width 10^(−11) sufficed. An exterior comparison against the value at its own shared endpoint also failed strictness. The corrected comparison used the left edge of the narrow bracket.

## 5. A taper attaining the packing exponent

For a length cap N≥1 set m=ceil(N/2). At positions 2k and 2k+1 starting at zero choose

    t_k=2^(−k)/10,        h_k=t_k/(1−16t_k²),           z=i.

The first two pair strengths are 5/42 and 5/96. Each subsequent pair is at most half as strong. This design uses a strength range growing on the scale 2^m.

**Theorem 2.** A single complex reading with total error at most 2^(−m)/16 recovers every sign word of length zero through N.

For suffix j with first sign x_j and strength h=h_k let r_j be its reflection. Disk addition gives |r_j| at most the sum of remaining strengths, hence at most 4h₀=10/21. The exact error of replacing a step by its linear sum is

    r_j−x_j h−i r_{j+1}=−i x_j h r_{j+1}r_j.

In a complete pair of strength f the successive tail sums are bounded by 4f,3f,2f. The two errors therefore cost at most 12f³ and 6f³. After the first sheet of the suffix the possible remaining mate and all later pairs cost at most 6h³+18h³Σ_{l≥1}8^(−l)=(60/7)h³. Only alternating terms in the linear sum contribute to Im r_{j+1}. Thus

    |Im r_{j+1}|≤Σ_{l=k+1}^{m−1}h_l+(60/7)h³.

The linear t terms leave g=2^(−m)/5. The excess e_k=h_k−t_k=16t_k³/(1−16t_k²) decreases by at least a factor eight per pair. It follows that

    h−|Im r_{j+1}| ≥ g+(6/7)e_k−(60/7)h³ ≥ g,

where 96(1−16t_k²)²≥60. For |v|<1, the real part of (h+v)/(1+hv) is at least (h+Re v)/(1+h Re v) by subtraction. Taking v=i x_j r_{j+1} gives x_j Re r_j≥g.

A common prefix acts by a disk automorphism F with

    |F(u)−F(v)|/|u−v|
       =√[(1−|F(u)|²)(1−|F(v)|²)/((1−|u|²)(1−|v|²))].                (3)

This follows by cancellation in the linear fractional formula. True and perturbed full readings are within radius 3/5. Inverting any correct prefix magnifies their difference by at most 25/16. Hence the suffix error is below g/2. Stop if the recovered modulus is below g/2, otherwise take the real sign and invert (1). Nearest rounding to m+4 fractional bits per component fits the budget.

For 2^N readings in the unit disk, disjoint open disks of radius Δ/2 fit inside radius 1+Δ/2. Area gives Δ≤2/(2^(N/2)−1). A component grid of b fractional bits gives at most (2^(b+1)+1)² outcomes. Thus the leading precision cost N/2 is necessary. In the 20-sheet bit-count parity example, (2086,−2029)/16384 recovers the full word and (2086,−2032)/16384 the 19-sheet prefix. The 512-sheet trial used 260 fractional bits.

### 5.1. Why the correction matters

With uncorrected paired strengths 2^(−k)/10 choose x₀=+1, x_{2k}=(−1)^(k+1) for k≥1 and x_{2k+1}=(−1)^k u_{k mod 8}, with u=(−,+,+,+,+,+,+,+). At length 16 the real reflection lies in [−0.000039206521,−0.000039206520]. The first sign would be read incorrectly. This supplies a counterexample to sign decoding. It leaves open whether another stack has exactly that reading. The 256-pattern search included lengths 16,24,32,40.

### 5.2. Two binary terms per programmed strength

For the same m set D=2^(m+3) and

    h_k=2^(−k−3)+2^(−3k−5) 1{3k+5≤m+3}.

Both programmed strengths and measured components now use m+3 fractional bits. Put t=2^(−k−3). When present, the correction 16t³ exceeds the sum of all later corrections by at least (96/7)t³. A remaining mate costs at most (5/4)(17/8)(27/8)t³ in nonlinear error and subsequent pairs cost at most (18/7)(17/16)³t³ by the tail bounds above. The excess covers both. When omitted, all later corrections vanish and t³≤2^(−m)/256. Thus the signed margin is at least g=(1/4−60/(7·256))2^(−m)=(97/448)2^(−m).

For the full reading the exact bound |r|<0.41 follows by taking the tail from pair four at radius R=2(2^(−6)+1/(28·8⁴)). Start the §3 envelope at ((1+R²)/(1−R²),2R/(1−R²),2R/(1−R²)) and apply two updates at each untruncated strength for k=3,2,1,0. The rational comparison (t_final−1)/(t_final+1)<0.41² is recorded in `dyadic.py`. Since (1−0.41²)g>√2/D, the prefix alone and every continuation have disjoint rounding neighborhoods. Test the current prefix prediction against the original measurement at radius √2/(2D) before peeling. Otherwise the noisy magnitude below 0.46 gives inverse error ≤√2/[2D(1−0.46²)]<g by (3). Every length cap through eleven was checked over all words including empty. Bit-count parity trials also passed at 64,128,256,512. At 512 the component precision is 259 bits.

## 6. Trading precision for frequencies

Assume nondispersive equal gaps and frequency-independent calibrated amplitudes. Use the M phases satisfying z^M=i. For a cap N set m=ceil(N/(2M)), D=32M·2^m. In block k of 2M sheets choose

    t=2^(−k)/(32M),       h=t+256 M²t³.

**Theorem 3.** Componentwise nearest rounding on a grid of spacing 1/D or finer recovers every stack of length at most N. Thus m+ceil(log₂ M)+5 fractional bits suffice. For fixed M the leading cost N/(2M) is necessary.

Represent the readings by polynomials modulo z^M−i. Multiplication by z rotates coefficients with phase i on wrapping, so the coefficient one-norm is submultiplicative and the coefficient maximum norm of a product is at most the one-norm of either factor times the maximum norm of the other. The mean over readings equals the constant coefficient.

For any suffix beginning in block k the strength sum S satisfies S≤5Mt≤5/32. Its reflection has coefficient one-norm at most cS with c=9/8. Indeed a first strength f followed by remaining sum s gives the inductive bound (f+cs)/(1−cfs)≤c(f+s), since c²s(f+s)≤c−1. Geometric inversion in the polynomial ring is valid under the same bound.

Let U be the largest coefficient maximum norm over this suffix and all later ones. The single-reflection sum contributes at most 4h≤5t in each coefficient because each block places at most two terms at any residue. The nonlinear defect at each step is −x_j f z r_{j+1}r_j. Their rotated sum costs at most cS²U. Consequently U≤5t/(1−cS²) and the total defect is bounded by

    [5·(9/8)·25/(1−(9/8)·25/1024)] M²t³ < (6/7)·256 M²t³.

Only offsets divisible by 2M contribute to the real constant coefficient in the linear sum. The first term less all possible later contributions leaves at least 2/D+(6/7)·256 M²t³ by geometric summation. Thus the signed real mean is at least 2/D for every nonempty suffix. The empty suffix has mean zero.

True readings have modulus ≤5/32 by disk addition. Rounded readings remain inside radius 1/4, so (3) gives inverse error at most (16/15)√2/(2D)<1/D at every tone. Stop at absolute real mean below 1/D. Otherwise take its sign and peel at every tone. Counting at most (2^(b+1)+1)^(2M) rounded arrays with b fractional bits gives the converse.

For M=2, N=32 the phases are exp(iπ/4) and exp(5iπ/4). The pair (−141−341i,823−340i)/16384 gives the parity signs x_j=(−1)^popcount(j). The first real mean has numerator 341. The length-31 prefix gives (−140−343i,821−339i)/16384. At powers of two M=2 through 32, N=16M, all fifteen tests at lengths N,N−1,N/2 passed. The 512-sheet example used 32 complex readings with 18 fractional bits per component.

### 6.1. More than two states

On a known N-slot grid let q≥2 and L=ceil√(q−1). Put

    t=q^(−k)/(32ML),    h=t+256(q−1)M²t³,
    amplitude=d h/(q−1),       d=1−q,3−q,…,q−1,
    D=64ML(q−1)q^(m−1).

Again h≤5t/4 and successive blocks decay at least by halves. The distance of the real mean in the linear calculation to the nearest decision boundary is at least

    h/(q−1)−Σ_{l>k}h_l ≥ 2/D+[1−(q−1)/(q³−1)]·256M²t³.

The bracket is at least 6/7. The defect and rounding arguments give nearest-amplitude decoding with N log₂ q/(2M)+O_{M,q}(1) fractional bits. For odd q a transparent site is allowed. Trailing transparent sites cannot be distinguished from unused positions, so the decoded object is the padded array. Seed 116 at 100 trits gave unambiguous decisions for all fifteen combinations of q=3,4,5,9,16 and M=2,8,32 at N=16M. For N=512 these used 25,28,31,38,45 bits respectively.

### 6.2. Fabrication and measurement tolerances

In the input frame let ε_j bound signed amplitude error and η_j bound accumulated round-trip phase error in radians. Let W=Σ(ε_j+h_j η_j) at a given tone, using each block's largest magnitude h_j. If additive complex error before rounding is bounded by ν, a sufficient condition at every tone is

    (4/3)W+ν ≤ 1/(5D).

Indeed the input-frame parameter changes by at most ε_j+h_j η_j by the unit-circle chord inequality. Every hybrid of nominal and actual suffixes has amplitude sum below 1/5 under the stated budget. For F_u(y)=(u+y)/(1+conj(u)y), subtraction bounds the effect of replacing u by v by (1+3/25)|u−v|/(1−1/25)². Earlier prefixes multiply it by at most 25/24 by (3). The product is below 4/3. Telescope over the sheets. The suffix error after rounding and peeling is at most (16/15)(1/5+√2/2)/D<1/D. At N=512, M=32, D=262144 the joint choice ε_j=2^(−31), η_j=j·2^(−26), ν=0 used 38073051475/51539607552 of this pre-rounding budget. No independence assumption enters.

## 7. Two power measurements per tone

Raw reflected power discards global sign. At each frequency use two known reference settings a=1/2 and i/2 and measure

    I_a=|(r+a)/(1+conj(a)r)|².

Let V=2(Re r,Im r)/(1−|r|²), T=√(1+|V|²), and w_j=(3/4)(1+I_j)/(1−I_j). Direct substitution gives w=V+kT(1,1), k=5/4. With b=k(w₁+w₂), c=1+|w|², A=2k²−1, the inverse on the weak-reflection branch is

    T=(b−√(b²−Ac))/A,      V=w−kT(1,1),      r=(V₁+iV₂)/(1+T).

On a disk |r|≤ρ the pair is injective exactly for ρ≤(5−√17)/(2√2). Indeed the component of V perpendicular to (1,1) is unchanged. For that component v fixed the parallel coordinate maps by u↦u+√2 k√(1+u²+v²). Its derivative first vanishes when −u/T=1/(√2 k). The maximum possible −u/T is 2ρ/(1+ρ²), giving the stated boundary. At equality only the endpoint has zero derivative. Beyond it the diameter v=0 crosses a strict minimum. In the interior of the increasing branch AT−b=−T−k(V₁+V₂)<0, selecting the smaller root.

Use ceil(log₂ D)+3 fractional bits per power. Then each power error is ≤1/(16D). For D≥64 and |r|≤5/32, true and rounded powers are below 0.4. The derivative of the transformation to w is below 9/2, giving Euclidean w error <0.4/D. Since |V|<0.321, the ball of radius 1.1/D about V lies inside |V|<0.35. The map

    V ↦ w_measured−k√(1+|V|²)(1,1)

has Lipschitz constant below 0.62 there and maps that ball to itself since 0.4+0.62·1.1<1.1. The final radial inverse has derivative norm at most 1/2, giving complex error ≤0.55/D, within the peeling allowance.

The seed-519 simulation at 112 trits used M=2,8,32 with N=16M. Full and one-short binary stacks and full ternary arrays all decoded. At N=512 this used 64 scalar power readings with 21 bits each for binary and 28 for ternary data. This experiment includes detector rounding with the reference settings calibrated.

## 8. Missing and corrupted tones

Suppose e tones are absent and at most f other complex readings are arbitrary errors. Let K=M−e−2f≥1. Place logical symbol j at position

    p_j=M floor(j/K)+(j mod K),

leaving the other sites transparent. In the input frame the remaining linear terms occupy only indices 0 through K−1 modulo z^M−i. The echoes can occupy all M indices.

Use F_lj=z_l^j for the M chosen phases. For each K-row subset J let P_J invert its first K columns. The distinct nodes ensure invertibility. Choose an integer B≥1 bounding both maximum absolute row sums of P_J and P_J F[J,:] uniformly in J. The first controls measurement error and the second controls echo leakage. For M≥2 a sufficient bound is ceil(MK(M/2)^(K−1)) by cardinal polynomials with numerator coefficient sum ≤2^(K−1) and minimum node separation ≥4/M. For all tones B=1. The matrix comparison in F9 gives the sharper centered bound.

With m=ceil(N/(2K)), L=ceil√B, set in each logical block of 2K positions

    t=2^(−k)/(32ML),     h=t+256BM²t³,     D=32MLB·2^m.

Round components to 1/D or finer. Apply P_J to the input-frame suffix readings, select coefficient j mod K and multiply by i^(−floor(j/K)). Stop if its absolute real part is below B/D, otherwise read its sign. Peel using the known physical position. In the input frame the map for each sheet is F_u of §6.2 with u=x_j h z^(p_j). Its inverse is F_{−u}.

The coefficient bounds in §6 still apply, since a block contributes at most two terms per residue, 2K≤2M and rotations preserve both coefficient norms. Multiplication by P_J F[J,:] costs at most B, covered by the cubic term. The signed linear margin before the echo correction is at least 2B/D+(6/7)·256BM²t³. After correction the measurement error contributes less than B/D. Thus any K clean readings suffice.

Decode every K-subset, discarding invalid branches. Retain candidates whose predictions agree within the rounding bounds at all but f available tones. A clean subset supplies the true candidate. Two passing candidates have at least M−e−2f=K common reliable observations, forcing agreement. Conversely any two codewords differing at only e+2f or fewer tones admit ambiguity by erasing up to e disagreements and splitting the remaining discrepancies between the two explanations. Thus every projection onto K coordinates must distinguish all words. Counting gives a necessary N/(2K)−O(1) fractional bits per component, matching the leading term here for fixed M,e,f. Exhaustive subset selection can have a large computational cost.

For K=M−1 take B=2. When tone l is missing, subtract z_l^(M−1−j) times inverse Fourier coefficient M−1 from coefficient j. The missing observation has zero combined weight and both row sums are at most two. At 100 trits all single erasures were tested for M=4,8,16,32, N=16(M−1), with lengths N and N−1. For M=32 this recovered 496 or 495 signs from any 31 tones at 20 fractional bits per component.

## 9. Reproduction record

Run 109 FOUR M4.5–12 gives the relative paths, including the first failed controls. All numerical examples above are calculations in the lossless transfer model. The supporting files in Run 104 FOUR include the following groups.

* `census.py`, `wave.py`, `decode.py`, `phase.py`, `quarter.py`, `nearest.py` for collisions and Gaussian recovery.
* `distances.py`, `critical.py`, `sharp.py`, `optimal.py`, `variable.py`, `graded.py`, `graded_stop.py` for spacing and sign decisions.
* `angle.py`, `design.py`, `plan.py`, `certify.py` for discrete and continuous phase design.
* `taper.py`, `dyadic.py`, `bare.py`, `multi.py`, `alphabet_run.py`, `tolerance.py`, `power.py`, `erase.py` for the packing construction and its extensions.

The controls isolate three distinct mechanisms. Transmission twins agree for every phase. A wrong real sign can occur even when no second equal complex reading has been identified. A tapered design avoids this error by reserving a margin for nonlinear echoes. The required amplitude range and phase calibration are part of that design.
