# Seven Duck investigations

Start with [Run 103](103/). Read the target, pick one peer report and follow its evidence. For a shorter route from an experiment to a paper, open the first manuscript in [Run 106](106/) and compare it with the decay measurements in Runs 104 and 105.

| Run | What to look for |
| --- | --- |
| [103](103/) | First SAMcalc 2.1 investigation and proposals for improving the calculator |
| [104](104/) | Experiments across probability, sampling and inverse problems |
| [105](105/) | First use of SAMcalc 3.0 and new directions for discovery |
| [106](106/) | 24 manuscripts drawn from the first research cycle |
| [107](107/) | Arithmetic approaches to the Riemann hypothesis |
| [108](108/) | Continuing with a one-sentence target and a longer observation window |
| [109](109/) | 40 manuscripts connecting Runs 104, 105, 107 and 108 |

These historical GEN7 records preserve the findings, controls and open questions as reported. A target states the question asked. Check the report for what was established. Run 109 ended early at the operator's request. Its reading list repeats ONE's Run 107 index four times. The [Run 107 page](107/) links all four indexes.

## Restore the evidence

Read the manuscripts directly on GitHub or use Python 3.12 from the repository root to restore one example locally.

```sh
python3 examples/runs/restore.py 106 ~/Duck-examples
```

Choose a fresh destination for each copy of a run. The script creates Run_106 and its original session directory, unpacks the evidence and checks each inventoried file by SHA-256. It runs no research code. Restore related runs under the same parent for cross-run references. Allow about 650 MB for Run 108.

The public copies include targets, reading lists, reports, available indexes, manuscript drafts, selected session metadata and supporting peer files. Large numerical tables are losslessly compressed. Machine paths are normalized with $PROJECT and $HOME placeholders. Historical hashes refer to original inputs. The inventory records public file hashes and original hashes for normalized evidence.

Private transcripts, runtime configuration, executable builds, generated runner tools, engine installations and some reading attachments including PDFs are excluded. Original reading lists document inputs and may require local path changes. These examples predate Duck Research's replay format.
