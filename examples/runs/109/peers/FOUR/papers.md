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
