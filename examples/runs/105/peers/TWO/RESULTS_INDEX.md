# TWO | Results

**T105-O | Programmable divisibility clocks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. At m=3^a≥9, r=(m−1)/2, start 0, lazy ±1,0, d≡1 mod 3 copies per jump, any integers B≥1,1≤J≤r. Symmetric arrival retentions w_i≡1 mod 3 can realize V(n)=B max(0,ceil((n−r)/J)) while w_i/d approximate any symmetric survival targets. Even coefficients c₁,…,c_r lift independently from zero mod 3.  
**Artifacts:** REPORT.md T105-O Coefficient control, design.py, design.log, design.err, larger.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 8.  
**Priority:** highest

**T105-Z | Complete bounded dynamic schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. m=p^a odd prime power, m≥9 if ternary, p−2 stays and one each ±1, start 0, externally timed positive site retentions ≡1 mod p per choice. First jump N=(m+1)/2. Any bounded positive gains with gaps 1…N−1 for p=3, or gains 1…a with those gaps and gain a+1 with gap N only for p≥5.  
**Artifacts:** REPORT.md T105-Z through Z5, dynamic.py, dynamic.log, dynamic.err, controller.py, controller.log, controller.err, probe.py, samcalc_v3_0.py, outbox.jsonl lines 17–19.  
**Priority:** highest

**T105-AB | All-gain minimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AA architecture at m=9 for every gain 1…B and gap 1…4. Least d for B=1…9 is 1120,1927,1927,2527,6631,17386,35074,103702,309586. From B=10 onward d=28·3^(B−1) plus a correction of least period 36.  
**Artifacts:** REPORT.md T105-AB through AB4, outbox.jsonl lines 22,24, asym.py, asym.log, asym.err, allgains.py, allgains.log, allgains.err, ripple.py, ripple.log, tinyfast.py, tinyfast.log, tinyfast.err, reset.py, optimize.py, masksB.py, masksB.log, masksB.err, probe.py, samcalc_v3_0.py, T105-AA3 and T105-AB1b.  
**Priority:** highest

**T105-AA | Sharp controller size**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, nine-site T105-Z with symmetric masks only immediately before jumps, ordinary retention d, one common reset ray after every command and separate initial masks from zero. For all 12 gains 1–3 and gaps 1–4, minimum d=1927.  
**Artifacts:** REPORT.md T105-AA to AA4, outbox.jsonl lines 21, witness.py, witness.log, witness.err, reset.py, optimize.py, exactreset.py, exactreset.log, exactreset.err, bound.cpp, bound.log, bound.txt, bound2.cpp, bound2.log, bound2.txt, bound3.py, bound3.log, bound3.err, probe.py, samcalc_v3_0.py.  
**Priority:** highest

**T105-AC | General periodic price law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AA symmetric reset architecture on m=3^a≥9, command alphabet gains 1…B gaps 1…r. Eventually d_B=C_m·3^B+R_m(B) with computable rational C_m≥(3^(r−1)+1)/(r+2) and bounded periodic R_m.  
**Artifacts:** REPORT.md T105-AC, general.py, general.log, general.err, probe.py, samcalc_v3_0.py, outbox.jsonl lines 25.  
**Priority:** highest

**T105-P | Stopped-path indistinguishability**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. T105-O with hidden labels, uniform independent jumps, target with some killing. Total variation of stopped site histories ≤ target mean lifetime times maximum survival probability error. Fixed horizons also work without killing.  
**Artifacts:** REPORT.md T105-P.  
**Priority:** highest

**T105-R2 | Exact staircase characterization**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-O hypotheses. Entire staircase iff v₃(c_j)≥B ceil(j/J) with equality at J and strict at larger multiples. L(k)−r is last coefficient index surviving mod 3^(k+1) in the reciprocal determinant.  
**Artifacts:** REPORT.md T105-R2, reciprocal.py, density.py, density.log, density.err, larger.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 10.  
**Priority:** highest

**T105-R1 | Coefficient bijection**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-O normalized w₀=1. Other weights ≡1 mod 3 biject to all c_j≡0 mod 3 at every precision K.  
**Artifacts:** REPORT.md T105-R1, density.py, density.log, density.err, reciprocal.py, larger.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 9.  
**Priority:** highest

**T105-R3 | Sharp precision and frequency**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-R1 uniform inputs. For the R2 staircase K*=B ceil(r/J)+1_{J divides r} trits are necessary and sufficient in worst case. At K≥K* frequency is 2·3^(−floor(r/J)−Σ(B ceil(j/J)−1)).  
**Artifacts:** REPORT.md T105-R3, density.py, density.log, density.err, reciprocal.py, larger.py, probe.py, samcalc_v3_0.py.  
**Priority:** highest

**T105-Y | Two moments determine clipped delays**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-X. First centered antisymmetric moment q−1+e_y through 2q−1 and first nonzero even trace β_y (definitions in T105-Y) give Δ_y(k)=min(kβ_y,(e_y+1)/2) for finite e_y, always after clipping to (q+1)/2, k≥1. Maximal e_y selects a simultaneous center.  
**Artifacts:** REPORT.md T105-Y, moments2.py, moments2.log, moments2.err, sample.py, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 15–16.  
**Priority:** highest

**T105-X | A simultaneous center**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-F ternary resonance, fixed losses, no symmetry. One site b maximizes Δ_y(k)=r+kq−L_y(k) for all k. Other delays equal min(max Δ,(gcd(y−b,m)+1)/2). At most one start can beat rate 1/q.  
**Artifacts:** REPORT.md T105-X to X5, outbox.jsonl lines 12–14, treeB.py, treeB.log, treeB.err, transfer.py, transfer.log, transfer.err, sample.py, census.py, probe.py, samcalc_v3_0.py.  
**Priority:** highest

**T105-F | First binomial moment law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. T105-A any point start, fixed losses 3∣h_i everywhere. Let l,c be order and leading coefficient at 1 of Σ(h_i/3d)x^i mod 3, l infinite for zero. L(k)=r+floor(k max(2q,m−1−l)/2) except l=q−1,c=1 where L(k)<r+kq for k>0.  
**Artifacts:** REPORT.md T105-F, moment.py, moment.log, probe.py, samcalc_v3_0.py, outbox.jsonl lines 4–5.  
**Priority:** highest

**T105-A | Three clocks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. Lazy ±1,0 from zero on m=3^a≥9 with d copies per jump, 3∤d, h discarded at zero on arrival (0≤h≤d). Last time common valuation ≤k for integer k≥0 is infinite, (k+1)(m−1)/2, or (m−1)/2+km/3 for v₃(h)=0,1,≥2 respectively.  
**Artifacts:** REPORT.md T105-A and Derivation, outbox.jsonl lines 1–2, probe.py, probe.log, samcalc_v3_0.py, ../../reading/06_RESULTS_INDEX.md T2-C.  
**Priority:** highest

**T105-AD | Prime radius obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AC with prime r≥13. Initial multipliers require r at all but at most two gaps, only possible exceptional pair {1,r}. C_m≥2r(3^(r−1)+1)/((r+2)(r+5)).  
**Artifacts:** REPORT.md T105-AD, exclusion.py, exclusion.log, gtools.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 26.  
**Priority:** highest

**T105-U | Sharp ceiling at larger odd primes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For prime p≥5, m=p^a,a≥1, N=(m+1)/2, point start at reflection center, p−2 stay and one each left/right, positive symmetric retained counts ≡1 mod p. Even determinant valuation a+1 caps long-run common valuation rate at (a+1)/N, attained by (a+1)floor(n/N).  
**Artifacts:** REPORT.md T105-U, ceiling.py, ceiling.log, ceiling.err, probe.py, samcalc_v3_0.py, outbox.jsonl lines 11.  
**Priority:** highest

**T105-V | Feasible staircase region**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. T105-U assumptions. B max(0,ceil((n−N+1)/J)) for positive integers B,J is attainable iff J=N,B=a+1 or J<N and B ceil(N/J)+1_{J divides N}≤a+1.  
**Artifacts:** REPORT.md T105-V and T105-R2.  
**Priority:** highest

**T105-Z1 | Dynamic ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-Z p≥5. Even and odd determinants have valuations a+1 and a. Gain a+1 iff stripped total is a unit at a jump, forcing gap N. Sharp maximum long-run rate a.  
**Artifacts:** REPORT.md T105-Z1 and T105-U, outbox.jsonl lines 19.  
**Priority:** highest

**T105-Z2 | Steering construction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-Z. With Au supported at zero and u≡1, pre-jump templates u+p^B A^(r−g)e₀ mod p^(B+1) set gain B and gap g≤r. Use u alone for larger-prime maximum. Arbitrarily close site/time target tracking allowed as d increases.  
**Artifacts:** REPORT.md T105-Z2, dynamic.py, dynamic.log, dynamic.err, probe.py, samcalc_v3_0.py, outbox.jsonl lines 17.  
**Priority:** highest

**T105-Z3 | Finite controller existence**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-Z bounded commands. Arbitrary survival targets to any fixed positive tolerance need only finite memory using positive reset templates and a finite ordinary-mask grid.  
**Artifacts:** REPORT.md T105-Z3, outbox.jsonl lines 18–19.  
**Priority:** highest

**T105-X2 | Two-channel transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-X. In U=x^((m+1)/2)−x^(−(m+1)/2), excess through q reduces to U^m=−3U^q and H^k b_y gives stripped coefficients at n=r+kq−d₀, 1≤d₀≤(q+1)/2.  
**Artifacts:** REPORT.md T105-X2, transfer.py, transfer.log, transfer.err, sample.py, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 14.  
**Priority:** highest

**T105-X3 | Finite selection and stabilization**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-X. Maximal Z order in H^(q+1)b_y modulo Z^(q+1) selects a common center. Finite order e gives exact Δ_y(k)=(e+1)/2 for k≥q+1.  
**Artifacts:** REPORT.md T105-X3, transfer.py, transfer.log, transfer.err, sample.py, census.py, probe.py, samcalc_v3_0.py.  
**Priority:** highest

**T105-Y1 | Universal center distribution**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-X uniform resonant profile mod 3 for h_i/(3d). E=max e_y obeys Pr(E>j)=3^(number of ternary powers ≤j−ceil(j/2)) for 1≤j≤q. Rate above 1/q requires E infinite, equivalently a q-periodic antisymmetric part mod 3 at some center.  
**Artifacts:** REPORT.md T105-Y1, moments2.py, moments2.log, moments2.err, sample.py, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 16.  
**Priority:** highest

**T105-AB2 | Exact periodic correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AB, B≥10. For t≡1 mod 3, t≡4064·3^(B−1) mod 1520, 0≤t<4560, correction min(t,(4560−t)/2) ranges 16…1504. Initial highest-gain unit gap determines optimum.  
**Artifacts:** REPORT.md T105-AB2, ripple.py, ripple.log, allgains.py, allgains.log, allgains.err, asym.py, asym.log, asym.err, reset.py, optimize.py, outbox.jsonl lines 22.  
**Priority:** highest

**T105-AB1 | Finite price reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AB. All seeds with cost ≤32·3^B have mass ≤96, 1325 survive the continuous bound. Unique minimal lower coefficient 28/3 at (2,0,0,1,0), next 32/3. Exact optimization gives the prices for B=4…14.  
**Artifacts:** REPORT.md T105-AB1, reset.py, optimize.py, asym.py, asym.log, asym.err, allgains.py, allgains.log, allgains.err.  
**Priority:** highest

**T105-S1 | Exact label minima**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. T105-O m=9,J=1, positive w_i≡1 mod 3, no target profile. Minimum d for B=1…9 is respectively 22,160,1951,17107,145180,1013812,17234665,110811652,1240138651.  
**Artifacts:** REPORT.md T105-S1, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py, sweep.cpp, sweep, sweep1.log, sweep2.log, sweep3.log, sweep4.log, sweep5.log, sweep6.log, sweep7.log, split.cpp, split, split1.log, split2.log, split3.log, split4.log, split5.log, split6.log, split7.log, split8.log, split9.log, extend.cpp, extend, extend7.log, extend9.cpp, extend9, extend9test.log, extend9.log, winners.py, winners.log, outbox.jsonl lines 13.  
**Priority:** highest

**T105-I | Odd prime clocks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. For odd p, m=p^a,a≥2, p−2 stay and one each left/right, d copies p∤d, fixed losses p∣h_i per choice, T105-F uses q=m/p,Q=(m−q)/2,C=Σ(h_i/(pd))x^i mod p, W=max(2Q,m−1−l), exception l=q−1,c=−2. T105-H holds for q centered sites with that normalized loss and r+1<2(Q−1), spacing Q. Matched 2472 crossings.  
**Artifacts:** REPORT.md T105-I, primes2.py, primes2.log, primes2.err, probe.py, samcalc_v3_0.py.  
**Priority:** highest

**T105-B | Moving traps**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. T105-A holds for any point start. For externally scheduled site losses divisible by three, middle clock iff summed losses have valuation one at every positive multiple of r=(m−1)/2. Losses divisible by nine everywhere preserve free clock.  
**Artifacts:** REPORT.md T105-B, verify.py, verify.log, probe.py, samcalc_v3_0.py.  
**Priority:** highest

**T105-H | Resonant block switch**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. In T105-F m≥27 with h/(3d)≡1 mod 3 on q centered consecutive sites and zero elsewhere, point start y≠0 gives L(k)=r+kq−min(k,(gcd(y,m)+1)/2), center gives r+k(q−1). All 1624 direct crossings matched.  
**Artifacts:** outbox.jsonl lines 6, REPORT.md T105-H Odd mode and Even mode, symmetric.py, symmetric.log, probe.py, samcalc_v3_0.py.  
**Priority:** highest

**T105-E | Two-trap separation clock**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. T105-A start zero with two traps 0,b, 0<b<m, losses each of valuation one summing to a multiple of nine. Last time V≤k equals r+max(kq,floor(k(r−gcd(b,m)/2))) for r=(m−1)/2,q=m/3. Sweep m=9,27,81 with losses 3,6 of 10.  
**Artifacts:** REPORT.md T105-E including Weighted reduction and Reflection channels, pair.py, pair.log, probe.py, samcalc_v3_0.py, outbox.jsonl lines 3.  
**Priority:** highest

**T105-L | All 729 resonant nine-site schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-F resonance with d=10, m=9, h_i∈{0,3,6}, start 0. 702 asymmetric slope 1/3. Symmetric slopes 1/2,2/3,3/4 with counts 25,1,1. Direct k≤60 groups 24 patterns.  
**Artifacts:** REPORT.md T105-L, certify.py, certify.log, certify.err, certificates.jsonl, census.py, census.log, probe.py, samcalc_v3_0.py, outbox.jsonl lines 7.  
**Priority:** highest

**T105-AA2 | 24 exact masks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AA. Seed (1,0,1,1,0) yields X=(47,47,47,44,41). All 24 masks gave the required output ratios and valuations.  
**Artifacts:** REPORT.md T105-AA2 table, witness.py, witness.log, witness.err, optimize.py, reset.py, probe.py, samcalc_v3_0.py.  
**Priority:** highest

**T105-AA3 | Exhaustive obstruction below 1927**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AA. Mass bound s≤214 leaves 20066071 primitive seeds. Initial (3,1) leaves 14582, continuing gap-one tests leave four, (3,2) excludes all four.  
**Artifacts:** REPORT.md T105-AA3, bound.cpp, bound, bound.log, bound.txt, bound2.cpp, bound2, bound2.log, bound2.txt, bound3.py, bound3.log, bound3.err, exactreset.py, exactreset.log, exactreset.err, optimize.py, reset.py.  
**Priority:** highest

**T105-C | Matched escape times**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Uniform labelled T105-A process with h>0 from zero has mean md/h steps. For h=1,3,9 and d=3 floor(hm/(3G))+1, fixed G,t>0 and growing ternary powers m, mean/m²→1/G and V(floor(tm²))/m→0,2t,3t respectively.  
**Artifacts:** REPORT.md T105-C, outbox.jsonl lines 2.  
**Priority:** high

**T105-D | Integer and characteristic checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. T105-A all h at d=10,28, all starting distances, 1≤n≤4m for m=9,27,81 matched 599040 times. TWO_RING9B corrected T105-R, giving x⁹+g(x⁸+x⁶+x⁵) mod 3 for nine-site single escape fraction g. No control_outcome returned, local free walk_scale check agreed.  
**Artifacts:** REPORT.md T105-D, retry.py, ringB.json, ringB.submitted.json, ringB.return key TWO_RING9B characteristic_coefficients, verify.py, verify.log, probe.py, probe.log, samcalc_v3_0.py.  
**Priority:** high

**T105-G | Start dependence at resonance**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, combinatorics. No control_outcome returned. Local integer sweep of monomials on 9,27,81 sites through 6m from zero found departures only at resonance. A constant correction fails on nine sites with d=10 and losses 3 on 0,1,2 only, k=2 offsets 1 and 4 from starts 0 and 1.  
**Artifacts:** REPORT.md T105-G, moment.py, moment.log, reson.py, reson.log, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-K | Finite recurrence certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, linear recurrences. For integral vector orbits with monic annihilator and finite minimum α=min v₃(c_j)/j, a repeated normalized residue window and phase with every vector nonzero modulo 3^R certifies V(n+T)=V(n)+Tα after cycle entry.  
**Artifacts:** REPORT.md T105-K, certify.py, certify.log, certify.err, certificates.jsonl, census.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-M | Symmetric census at 27 sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-L alphabet and start, m=27 centered symmetric resonant. Slope min v₃(c_j)/j by cyclicity. Four of 19683 maximize at 2/9.  
**Artifacts:** REPORT.md T105-M table, larger.py, larger.log, even27.jsonl, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-Q | Six exact designs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. T105-O for (m,J,B)=(9,1,4),(9,4,3),(27,7,5),(27,1,3),(81,17,4),(81,40,10), direct through 3m, samcalc step checks through ten.  
**Artifacts:** REPORT.md T105-Q, design.py, design.log, design.err, larger.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-R4 | Complete finite bijection checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, nine sites, normalized K=3,4 all 6561 and 531441 inputs distinct in coefficients. Direct histories through 45 with early exit matched all R3 counts with K*≤K.  
**Artifacts:** REPORT.md T105-R4, density.py, density.log, density.err, reciprocal.py, larger.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-R5 | Misleading prefix**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local nine-site K=4,J=2,B=1 had 21870 profiles matching through step seven then failing, including w=(1,79,79,76,67) at step ten.  
**Artifacts:** REPORT.md T105-R5, density.py, density.log, density.err, reciprocal.py, larger.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-W | Six ceiling designs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-U. At m=5,25,49,121,125,343 exact propagation through 4N matched all predictions.  
**Artifacts:** REPORT.md T105-W, ceiling.py, ceiling.log, ceiling.err, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-S | One free scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. T105-O m=9,J=1. Modulo M=3^(2B+1), normalize last weight to one. Only 2·3^B coefficient rows remain and one common scale. Corrected Python minima B=1…4 are 22,160,1951,17107.  
**Artifacts:** REPORT.md T105-S, compact.py, compact.log, compact.err, compactB.py, compactB.log, compactB.err, design.py, larger.py, probe.py, samcalc_v3_0.py, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-T | Quartic carry split**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. T105-S. Linearize c₄ modulo M·3^(2B) and split scale into two parts with four binary carries. At B=7 direct first box 20920706406 combinations, split 70121 quartic checks. No solution there for B=7,9. No control_outcome returned.  
**Artifacts:** REPORT.md T105-T, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py, sweep.cpp, sweep, sweep1.log, sweep2.log, sweep3.log, sweep4.log, sweep5.log, sweep6.log, sweep7.log, split.cpp, split, split1.log, split2.log, split3.log, split4.log, split5.log, split6.log, split7.log, split8.log, split9.log.  
**Priority:** high

**T105-T1 | Second box**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. T105-S, B=7,9. Allow 32 lifts of the five weights or merge lift and carry into signed digits. Both versions recover d=17234665 at B=7. Signed version gives 1240138651 at B=9.  
**Artifacts:** REPORT.md T105-T1, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py, extend.cpp, extend, extend7.log, extend9.cpp, extend9, extend9test.log, extend9.log.  
**Priority:** high

**T105-T2 | Minimum design replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. T105-S1. All nine minima followed V(n)=B max(n−4,0) through n=100 by exact circulant products.  
**Artifacts:** REPORT.md T105-T2, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py, winners.py, winners.log, split.cpp, split, split1.log, split2.log, split3.log, split4.log, split5.log, split6.log, split7.log, split8.log, split9.log, extend.cpp, extend, extend7.log, extend9.cpp, extend9, extend9test.log, extend9.log.  
**Priority:** high

**T105-X1 | Pairwise difference clock**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-X. Two distinct starts y,z have difference column last time r+kq−(gcd(y−z,m)+1)/2.  
**Artifacts:** REPORT.md T105-X1, outbox.jsonl lines 12.  
**Priority:** high

**T105-X4 | Center census and nonmonotonicity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For 729 resonant T105-L profiles and 200 seeded m=27 profiles with same alphabet, common center through k=15. Nine-site maximum decreased in 207 cases. No control_outcome returned for local monotonicity check.  
**Artifacts:** REPORT.md T105-X4, treeB.py, treeB.log, treeB.err, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 13.  
**Priority:** high

**T105-X5 | Coefficient sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-X2 at widest d₀, k=1 through q+3, every start. Direct agreement on 128466 pairs across all 729 T105-L profiles and 200,10 seed-105 samples at m=27,81.  
**Artifacts:** REPORT.md T105-X5, transfer.py, transfer.log, transfer.err, sample.py, census.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-Y2 | Independent even trace**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-Y1 least maximizing representative, β independent of E with Pr(β>j)=3^(−j) for integer 0≤j≤(q−1)/2.  
**Artifacts:** REPORT.md T105-Y2.  
**Priority:** high

**T105-Y3 | Direct moment checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-Y, all starts through k=15 on all 729 nine-site profiles, k=12 on 500 and 50 seed-105 arrays at m=27,81. All matched. Counts at m=27 for E=5,7,infinity were 337,107,56.  
**Artifacts:** REPORT.md T105-Y3, moments2.py, moments2.log, moments2.err, sample.py, census.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-Z4 | Compiled schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-Z. All allowed pairs on m=9,5,7,25,27,49 with ternary gain≤5, error below 1/1000 to stated targets. Six seed-105 plans of 25 commands replayed exactly.  
**Artifacts:** REPORT.md T105-Z4, dynamic.py, dynamic.log, dynamic.err, dynamic9.json, dynamic5.json, dynamic7.json, dynamic25.json, dynamic27.json, dynamic49.json, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-Z5 | Finite table witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-Z without prescribed target. Every reset and gap checked for controllers on 9,5,25 sites, respectively 156,12,650 transitions, ternary gain≤3.  
**Artifacts:** REPORT.md T105-Z5, controller.py, controller.log, controller.err, controller9.json, controller5.json, controller25.json, dynamic.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-AA1 | Universal ray**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ternary T105-Z bounded commands. For symmetric positive f of total prime to three, X=A^r f is a common reset ray using templates 3^B A^(r−g)f+u with Au=0 and u≡1.  
**Artifacts:** REPORT.md T105-AA1 and T105-Z2, outbox.jsonl lines 20.  
**Priority:** high

**T105-AB1b | Small gains**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AB caps 1 and 2. Initial filters reduce 474516733 and 50656956 seeds to 594606 and 265995. Continuing filter leaves 31 and 27, no improvement over 1120 and 1927.  
**Artifacts:** REPORT.md T105-AB1 and AB4, init.cpp, init, init1.txt, init1.log, init2.txt, init2.log, first.cpp, first, first1.txt, first2.txt, tiny.py, tiny.log, tiny.err, tinyfinal.py, tinyfinal.log, tinyfinal.err, tinyfast.py, tinyfast.log, tinyfast.err, allgains.py, asym.py, reset.py, optimize.py.  
**Priority:** high

**T105-AB3 | Initialization obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ternary T105-AA architecture for m≥9 ternary powers with gap r required. Sharing a single same-command initial and continuing mask forces X parallel to A^r e₀ by injectivity on im A, incompatible with a positive gap-r template.  
**Artifacts:** REPORT.md T105-AB3, outbox.jsonl lines 23.  
**Priority:** high

**T105-AB4 | 840 optimal transitions**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AB caps 1…14. All 840 initial and continuing masks checked on exact samcalc propagation, including each intermediate valuation and final reset.  
**Artifacts:** REPORT.md T105-AB4, masksB.py, masksB.log, masksB.err, allgains.py, asym.py, optimize.py, reset.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-T3 | Independent native gain-four certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-S1 nine-site B=4 fixed optimum. TWO_PRICE4 returned COMPLETED, even drop valuations 4,10,14,19, zero determinant.  
**Artifacts:** REPORT.md T105-T3, native_price.py, price.json, price.submitted.json, price.return key TWO_PRICE4 characteristic_coefficients, compactB.log, winners.log.  
**Priority:** high

**T105-AC1 | Single-bit seed screens**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AC canonical seeds from adding a bit per coordinate to the multiples-of-three indicator. Minima over 20 and 10900 seeds at m=9,27 are 28/3 and 166072478/15. At 81 one trial gives 63876565753625832754618015864330449448800. Initial coordinates 1…12 at 27 share 13.  
**Artifacts:** REPORT.md T105-AC1, general.py, general.log, general.err, gtools.py, shared.py (reproduction of coordinate inspection), probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-AC2 | Wider 27-site upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AC m=27. Canonical seeds adding 0,1,2 per radial coordinate, 3105360 tested, minimum over that set 23685662/3.  
**Artifacts:** REPORT.md T105-AC2, general3.py, general3.log, general3.err, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-AD1 | Projective plane test**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AD at r=13. Fourteen directions tested across twelve separations. only (1,12) survives at separation 12.  
**Artifacts:** REPORT.md T105-AD1, exclusion.py, exclusion.log, gtools.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-AD2 | Global minimum beyond nine**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, T105-AC for m≥27. Exact C_m and simultaneous pair exemption at a minimizing prime-radius seed remain unresolved.  
**Artifacts:** REPORT.md T105-AC1, AC2, AD1, general.py, general.log, general.err, general3.py, general3.log, general3.err, exclusion.py, exclusion.log, gtools.py, probe.py, samcalc_v3_0.py.  
**Priority:** high

**T105-R6 | Distribution of static rates**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-O with w₀ normalized to one and remaining radial weights independently uniform in 1+3Z modulo 3^K. For 0<s≤K/r, Pr(asymptotic common valuation rate ≥s)=3^(−Σ_{j=1}^r(ceil(js)−1)).  
**Artifacts:** REPORT.md T105-R6, T105-R1 and T105-M, outbox.jsonl line 9.  
**Priority:** high

**T105-AA5 | Two allowed reset states**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. At nine sites with the command alphabet of T105-AA, the least d when the controller may choose between two common reset rays remains open.  
**Artifacts:** REPORT.md T105-AA5, witness.log and masksB.log as starting examples.  
**Priority:** high

**T105-J | Missing resonance branch in first check**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, test harness. No control_outcome returned. Local assertion for p=3,m=243,l=80,y=121,k=1 saw 201 versus generic 202, corrected under T105-I by translating the block.  
**Artifacts:** REPORT.md T105-J, primes.py, primes.log, primes.err (error excerpt), primes2.py, primes2.log, primes2.err, probe.py, samcalc_v3_0.py.  
**Priority:** medium

**T105-N | Basis sign**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, no control_outcome returned. Local first nine-site basis fixed c=−1 instead of 1, all 27 slopes 1/3. Corrected census agrees with T105-L. At m=27 fixed sign already positive.  
**Artifacts:** REPORT.md T105-N, larger.py, larger.log, even9.jsonl, largerB.py, largerB.log, evenB9.jsonl, probe.py, samcalc_v3_0.py.  
**Priority:** medium

**T105-S0 | Free-coordinate error**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. First search used coordinate zero for scaling when coordinate four was fixed. Local first 28 and three empty searches superseded by T105-S.  
**Artifacts:** REPORT.md T105-S0, compact.py, compact.log, compact.err, compactB.py, compactB.log, compactB.err, design.py, larger.py, probe.py, samcalc_v3_0.py.  
**Priority:** medium

**T105-AA4 | Controller search**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, T105-AA. Preliminary least-common-multiple screen through mass 60, direct optimization on 391736 seeds through 80 improved first 8578 to 1927.  
**Artifacts:** REPORT.md T105-AA4, reset.py, reset.log, optimize.py, optimize.log, optimize.err.  
**Priority:** medium

**T105-R | Native input refusal**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, engine interface. TWO_RING9 returned REFUSED for undeclared fields, precision_bits in place of name. No control_outcome returned.  
**Artifacts:** submit.py, ring.json, ring.submitted.json, ring.return key TWO_RING9.  
**Priority:** low

**T105-X0 | Missing import**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, no control_outcome returned. Local NameError for gcd in first tree census corrected in T105-X4.  
**Artifacts:** REPORT.md T105-X4, tree.py, tree.log, tree.err, treeB.py, treeB.log, treeB.err, census.py, probe.py, samcalc_v3_0.py.  
**Priority:** low

**T105-AB0 | Missing arithmetic import**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local masks.py missing B import stopped the first run, corrected in masksB.py for AB4.  
**Artifacts:** REPORT.md T105-AB4, masks.py, masks.log, masks.err, masksB.py, masksB.log, masksB.err, allgains.py, asym.py, optimize.py, reset.py, probe.py, samcalc_v3_0.py.  
**Priority:** low
