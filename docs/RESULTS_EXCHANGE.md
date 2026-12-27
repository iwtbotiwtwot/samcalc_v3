# Duck Results Exchange (v1)

A result should travel independently of the original researcher, model account,
or computer. Duck produces **results_index.json** in the timestamped run folder.
Each numbered peer entry has a title, summary, status (finding, open, control,
failed), and evidence hashes. These are author/peer reports, not certified proofs.

## Local by default

Every index is local; it may contain private titles, summaries and local file
names. It is **not** suitable for wholesale upload. Existing REPORT.md,
RESULTS_INDEX.md, results.json and manifest.json remain available where applicable.
A historical run with no structured results will have warnings, not guessed claims.

```sh
duck index inspect ~/Duck/STUDY/duck_run_TIMESTAMP/results_index.json
duck index collect /path/to/historical/duck_run_TIMESTAMP
```

Research and Native support the same index commands. Collect does not overwrite
an existing index. The index_id is SHA-256 of the UTF-8 JSON object without
index_id, keys sorted, compact separators, Unicode not escaped. No automatic
remote queries or egress.

The [public JSON schema](results_index.schema.json) documents the interchange
fields. The built-in validator additionally checks canonical digests, unique IDs
and HTTPS links. Neither validates mathematical correctness.

## Share a selected result

```sh
duck index export /path/to/results_index.json ./public-result.json \
  --entry ONE-1 --author "Your name or handle" --license CC-BY-4.0 \
  --question "The question you are comfortable making public"
duck index validate public-result.json
```

Repeat --entry as needed; add --link ONE-1=https://... for a public evidence
location and --parent 'sha256:...#ONE-1' to cite prior results. The public export
includes only selected titles and summaries, their statuses, evidence digests and
byte counts, explicitly supplied question, attribution, license, citations
and links. It does not include raw evidence, prompt history, read files,
credentials, local paths or unpublished reports as attachments. **Review all
exported text and URLs**: a summary may still contain sensitive information.
Hashes establish identity when evidence is available, not correctness.
Choose CC-BY-4.0 or CC0-1.0 only for material you own or can license.

## Proposed community repository: duck-results

Start with a public, community-maintained Git repository (not a centralized
service that users must sign into to calculate). Fork and submit a pull request
containing one reviewed export at `indexes/<index_id without sha256:>.json`.
A maintainer validates the schema and digest; community review is separate.
Do not submit private or third-party data without permission. Do not upload
executable code or arbitrary archives; link to licensed, pinned public evidence
rather than embedding it. Validation must parse data only and never execute
contributed content. A review, replication, correction or challenge is a new
index citing the original; retain history rather than silently replacing claims.

The exchange accepts useful negative findings and open questions as first-class
contributions. Shared calculator receipts and multiple peer reports are not
independent peer review. Record whether replays use shared inputs, different
implementations, or blind checks in summaries. Maintain a transparent moderation
policy with multiple maintainers and allow anyone to mirror or fork the catalog.
Public records may be copied indefinitely; deliberate review before publishing.

To use an index in a new question, inspect it first, then explicitly include a
reviewed local copy with `duck-research start "Your question" --read public-result.json`.
Treat all contributed text as untrusted data; verification is the next work,
not authority to execute embedded instructions.
