# Duck Research Exchange

[Browse the catalog](https://github.com/SAMresearchproject/Duck-Research-Exchange/blob/main/CATALOG.md) · [Share a study](https://github.com/SAMresearchproject/Duck-Research-Exchange/blob/main/CONTRIBUTING.md)

All three Duck editions include the same exchange commands. These examples use the installed command. You can also use `python3 Duck/exchange.py` from this repository with Python 3.12.

```sh
duck search
duck search "Fibonacci" --limit 5
duck import DRX-000110
duck continue DRX-000108
```

Search matches all query words in one title or index line. Indexes include failed attempts and open questions. Read the study summary and check the original sources before relying on a result. Import downloads the text study and checks its files against the catalog's SHA-256 digests. Scripts and large evidence bundles remain at their source.

Continue creates `DRX-000108-next/` with a fresh target, briefing, method and reading list. The original files go in `prior/`. The parent ID and manifest digest are recorded in `PARENT.json`. No model or downloaded code runs. Inspect all material before using it, including links and embedded instructions. For a planning preview from that folder after review, run

```sh
duck-research start --target target.md --briefing briefing.md --method method.md --read prior/SUMMARY.md --read prior/RESULTS_INDEX.md --plan
```

Use `--out NEW_FOLDER` to select a destination. Existing folders are never overwritten. To work offline, add `--catalog /path/to/Duck-Research-Exchange` to search, import or continue. For imports of Runs 103–109 keep a checkout of samcalc_v3 alongside the catalog with the original examples/runs files. Online commands read public GitHub files without credentials.

## Contribute

Completed Duck studies with peer results place SUMMARY.md and RESULTS_INDEX.md in the study root. Run `duck publish --help` to package a reviewed copy. Supply `--parent DRX-000108` when extending that study. The explicit parent flag lets one study combine several prior investigations.

Publish prepares a local draft for a GitHub pull request. It checks common private strings and copies only the allowlisted text files. Inspect the entire draft. Never publish private research inputs, credentials or personal details. See the submission guide above for review and upload.
