# A325908 · Extension worksheet

**Destination** [Edit the existing entry](https://oeis.org/A325908) after signing in. The [internal entry](https://oeis.org/A325908/internal) and [term file](https://oeis.org/A325908/b325908.txt) retrieved for this calculation ended at a(19) = 23464. Refresh the live entry before editing. Match all overlapping terms and append only those still missing. Keep the existing author, definition and offset.

## Data to append if the last index is 19

```text
44928, 86158, 165518, 318492, 613678, 1184048, 2287378, 4423992, 8565632, 16601550, 32207208
```

## Complete Data field through index 30

```text
1, 1, 1, 2, 2, 4, 7, 12, 22, 40, 76, 142, 268, 500, 944, 1788, 3389, 6444, 12286, 23464, 44928, 86158, 165518, 318492, 613678, 1184048, 2287378, 4423992, 8565632, 16601550, 32207208
```

## Supporting material

- [b325908.txt](b325908.txt) lists the index and capacity from 0 through 30. All these terms fit in the Data field.
- [certificates.csv](certificates.csv) identifies a winning first cut and a losing boundary for the next population at each nontrivial index. The [paper](paper/Duck_Ordered_Search.pdf) gives the proof, with code and complete tables beside this worksheet.
- Extension metadata for the human contributor to enter in the [Extensions field](https://oeis.org/wiki/Extensions) — indices 20–30, contributor signature and date. Leave the mathematical Comments field unchanged. If adding a link, first verify that readers can reach the released paper and certificates without signing in.

## Review before submission

Check the one-lie convention, the equivalence of integer thresholds, and the two adjacent cases at 30 questions. Run `python3 verify.py` and `bash reproduce.sh`. The two root checks at index 30 should certify 32,207,208 feasible and 32,207,209 impossible. The 30-question result is finite. It requires no asymptotic assumption.

This worksheet was prepared with AI assistance. Under the [OEIS contributor policy](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions), the human submitter must understand and verify the contribution and write any entry comments and editorial replies personally. This is a data extension for review. No submission has been made.
