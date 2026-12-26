# TWO | Five manuscripts on mixing, divisibility and measurement

All five papers concern mathematics outside SAM. The working sections M1–M7 below remain searchable. The source register assigns each item to one of those sections. Thus its M number and the following crosswalk determine the paper for every original item, including corrections. The manuscript texts appear after the register.

## TWO-P1 | Approximate uniformity, exact mixing and the last digit

**Question.** When can a distribution that is already near uniform still require almost every fractional digit? **Lead results.** The universal occupancy profile, the binary exception, exact digit collection and the stopping-time collapse. **Sections.** M1 becomes the paper, with the cyclic calculation from M4 as its opening lemma. Move from convolution and denominator reduction to the Poisson profile, the coupon law, and the conditional savings ladder. **Example.** On 531441 sites the sampled distance at twelve steps is 0.366392 against a limiting 1/e. Contrast the quadratic scale of exact mixing. **Sources.** All M1 entries, plus T2-C and TWO-106-A as shared background. Text in manuscripts/TWO-P1.md.

## TWO-P2 | Extinction of Fourier directions in finite Abelian groups

**Question.** Which group structures make the expected survivor count a reliable guide to exact mixing? **Lead results.** The hierarchy, entropy prefix criterion, chart clipping, ternary crossover law and its harmonic recovery. **Sections.** M2 supplies equal factors, exceptional factors and the general hierarchy. M3 supplies the two-block transition and binary comparison, with the integer-time harmonics as the final section. **Example.** At 999 short factors and 40982 steps the perfect probability exceeds 99% while the expected number of surviving primitive directions exceeds 5.54×10³². **Sources.** Every M2 and M3 entry, especially T2-V, AG–AL, W, Z, AA–AF, and TWO-106-P,Q. Text in manuscripts/TWO-P2.md.

## TWO-P3 | Inverse design of divisibility in killed walks

**Question.** How do fixed survival weights and the starting site determine the sequence of common factors, and which prescribed sequences can be realized? **Lead results.** The moment and resonance laws, simultaneous center, inverse coefficient map and sharp precision. **Sections.** M4 gives the forward classification. M5 gives the inverse construction, with the nine-site optimization as a computational appendix. The statistical consequences of M5 move to TWO-P5. **Example.** At nine sites a gain of four every step after step four can be realized with 17107 labels, whereas the least count for gain nine is 1240138651. **Sources.** M4 and M5 in full, notably T2-C, T105-A,F,X,Y,O,R1–R6,S1,T3 and TWO-106-A. Text in manuscripts/TWO-P3.md.

## TWO-P4 | Timed divisibility commands and the cost of a common reset

**Question.** Which irregular schedules admit bounded controllers, and what is the minimum label count for one reset state? **Lead results.** The prime-dependent schedule rule, the nine-site optimum, the period-36 correction and general eventual periodicity. **Sections.** M6 becomes the paper, with feasibility first, controller architecture second and arithmetic lower bounds last. **Example.** The twelve commands for gains one through three and gaps one through four require exactly 1927 labels in the stated architecture. **Sources.** All M6 records, especially T105-Z through Z5 and AA through AD2. Text in manuscripts/TWO-P4.md.

## TWO-P5 | How much of a killed walk must be observed?

**Question.** What does a measurement discard when two divisibility schedules differ only through remote survival weights? **Lead results.** The uniform impossibility bound, sharp path and lifetime rates, optimal b-bit compression and the exact first-passage constants. **Sections.** M7 absorbs the observation consequences of M5. Start with common label budgets, then the far pair, lifetime energy, quantization, hidden deadlines and exact constants. The pooled fatal-site calculation and finite certificates are appendices. **Example.** On 243 sites the best time threshold retains 19.82% of squared Hellinger separation. Sixteen time bins retain 85.01%. **Sources.** TWO-106-B–F,H–O, T105-O,P,B,R1–R3. TWO-106-G is the editorial concordance for all papers. Text in manuscripts/TWO-P5.md.

### Companion papers and scope

THREE 3-P3 treats a single trap and its geometric visit count. The remote pair and the pooled terminal observation belong in TWO-P5. THREE 3-P6 treats unknown size observed through independent survival bits. The arithmetic scheduling question belongs in TWO-P3 and TWO-P4. For these connections see ../THREE/MANUSCRIPT_INDEX.md and outbox.jsonl. There is no duplicate standalone proposal for a shared example. All technical source IDs, controls and file paths stay in this register. Manuscript assembly uses papers.py and build.py.

### TWO-106-R | Manuscript assembly and editions

**Unconditional · high · editorial inventory outside SAM.** The five papers absorb all seven working sections. The standalone reading editions are manuscripts/index.html, manuscripts/TWO-P1.html, manuscripts/TWO-P2.html, manuscripts/TWO-P3.html, manuscripts/TWO-P4.html and manuscripts/TWO-P5.html. Corresponding Markdown files are listed above. Each paper contains author and date, its own abstract, mathematical argument and worked data. Manuscript text is included below so delivery of this report preserves all five drafts. The index retains identifiers and operational provenance separately from the article text.

Artifacts are consolidation.md, overview.md, links.md, papers.py, render.py, render.log, build.py, audit.py, audit.log, READING_NOTES.md, outbox.jsonl, REPORT.md and MANUSCRIPT_INDEX.md, the source register and the two underlying reports identified there. Rebuild with python3 papers.py, python3 render.py, python3 build.py and python3 audit.py in that order. The HTML check validates local navigation, table rows and standalone resources. The source checks compare both mounted indexes with their original files. The derivations from the source reports are retained with editorial revisions and added explanations. No new execution of all prior numerical searches is implied.

### TWO-106-S | Collection handoff

**Unconditional · medium · editorial verification outside SAM.** All ten standalone files matched their archived copies byte for byte. The collection uses papers/TWO-P1.md through papers/TWO-P5.md and the five identically named HTML editions. Use the collection page for navigation among the 24 papers or the local reading index above for these five.

Artifacts are archive_check.py, archive_check.log, ../ONE/Manuscripts.zip, ../ONE/COLLECTION.html, outbox.jsonl and the ten paths under manuscripts/ identified in R and the paper descriptions.
