"""Portable Duck results records. Collection is local; export never uploads."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

SCHEMA = "duck-results-index/v1"
STATUSES = {"finding", "open", "control", "failed"}
DIGEST = re.compile(r"sha256:[0-9a-f]{64}\Z")
ENTRY_ID = re.compile(r"[A-Z]+-[1-9][0-9]*\Z")
REFERENCE = re.compile(r"sha256:[0-9a-f]{64}#[A-Z]+-[1-9][0-9]*\Z")
LICENSES = {"CC-BY-4.0", "CC0-1.0"}
MAX_INDEX = 16 * 1024 * 1024


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def digest(value):
    return "sha256:" + hashlib.sha256(canonical(value)).hexdigest()


def evidence(path):
    with path.open("rb") as stream:
        return {"sha256": hashlib.file_digest(stream, "sha256").hexdigest(),
                "bytes": path.stat().st_size}


def read_json(path):
    if path.stat().st_size > MAX_INDEX:
        raise ValueError("Index exceeds 16 MiB.")
    def unique(pairs):
        result = {}
        for key, val in pairs:
            if key in result:
                raise ValueError("Duplicate JSON key: " + key)
            result[key] = val
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def seal(value):
    return dict(value, index_id=digest(value))


def write_new(path, value, replace=False):
    data = canonical(value)
    if len(data) > MAX_INDEX:
        raise ValueError("Index exceeds 16 MiB.")
    with path.open("w" if replace else "x", encoding="utf-8") as stream:
        stream.write(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def collect(run, record):
    """Collect numbered peer rows, including open questions and controls."""
    rows, warnings, reports = [], [], []
    for peer, meta in sorted(record.get("peers", {}).items()):
        folder = run / "peers" / peer
        if not folder.resolve().is_relative_to(run.resolve()):
            warnings.append(f"{peer}: unavailable peer directory")
            continue
        report = folder / "REPORT.md"
        if report.is_file() and report.resolve().is_relative_to(folder.resolve()):
            reports.append({"peer": peer, "closing_completed": bool(meta.get("closing_completed")),
                            **evidence(report)})
        log = folder / "results.jsonl"
        if (not log.is_file() or not log.resolve().is_relative_to(folder.resolve())
                or not log.stat().st_size):
            warnings.append(f"{peer}: no structured entries; see local report")
            continue
        for i, line in enumerate(log.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            try:
                row = json.loads(line)
                if (not isinstance(row, dict) or not isinstance(row.get("title"), str)
                        or not row["title"].strip() or not isinstance(row.get("summary"), str)
                        or not row["summary"].strip() or row.get("status") not in STATUSES
                        or not isinstance(row.get("artifacts"), list)
                        or not all(isinstance(a, str) for a in row["artifacts"])):
                    raise ValueError("invalid row")
                artifacts = []
                for filename in row["artifacts"]:
                    path = (folder / filename).resolve()
                    if not path.is_relative_to(folder.resolve()) or not path.is_file():
                        warnings.append(f"{peer}-{i}: unavailable artifact")
                        continue
                    artifacts.append({"path": str(path.relative_to(run.resolve())), **evidence(path)})
                rows.append({"id": f"{peer}-{i}", "peer": peer, "title": row["title"],
                             "summary": row["summary"], "status": row["status"],
                             "evidence": artifacts})
            except (ValueError, TypeError, KeyError, OSError):
                warnings.append(f"{peer}-{i}: unreadable structured entry")
    if not rows:
        warnings.append("No structured result claims; the reports have not been indexed.")
    calculator = run / "peers"
    calc_hashes = set()
    for peer in record.get("peers", {}):
        p = calculator / peer / "samcalc_v3_0.py"
        if p.is_file() and p.resolve().is_relative_to(run.resolve()):
            calc_hashes.add(evidence(p)["sha256"])
    return seal({"schema": SCHEMA, "visibility": "local", "run_id": record["run_id"],
                 "created_utc": record.get("finished"), "duck_version": record.get("duck"),
                 "calculator_sha256": sorted(calc_hashes), "entries": rows,
                 "reports": reports, "warnings": warnings})


def validate(index):
    if not isinstance(index, dict) or index.get("schema") != SCHEMA:
        raise ValueError("Unsupported results index schema.")
    ident = index.get("index_id")
    if not isinstance(ident, str) or ident != digest({k: v for k, v in index.items() if k != "index_id"}):
        raise ValueError("Index digest mismatch.")
    if index.get("visibility") != "public":
        raise ValueError("Only reviewed public exports are accepted by the exchange.")
    allowed = {"schema", "visibility", "index_id", "author", "license", "source_index",
               "question", "parents", "entries"}
    if set(index) != allowed or not isinstance(index["author"], str) or not index["author"].strip():
        raise ValueError("Unexpected fields or missing author.")
    if index["license"] not in LICENSES or not isinstance(index["question"], str):
        raise ValueError("Invalid license or question.")
    if not isinstance(index["source_index"], str) or not DIGEST.fullmatch(index["source_index"]):
        raise ValueError("Invalid source index digest.")
    if not isinstance(index["parents"], list) or not all(
            isinstance(p, str) and REFERENCE.fullmatch(p) for p in index["parents"]):
        raise ValueError("Invalid parent result reference.")
    seen = set()
    if not isinstance(index["entries"], list) or not index["entries"]:
        raise ValueError("An export must contain entries.")
    for row in index["entries"]:
        if not isinstance(row, dict) or set(row) != {"id", "title", "summary", "status", "evidence", "links"}:
            raise ValueError("Unexpected result fields.")
        if not isinstance(row["id"], str) or not ENTRY_ID.fullmatch(row["id"]) or row["id"] in seen:
            raise ValueError("Invalid or repeated entry ID.")
        seen.add(row["id"])
        if row["status"] not in STATUSES or not all(
                isinstance(row[k], str) and row[k].strip() for k in ("title", "summary")):
            raise ValueError("Invalid result content.")
        if not isinstance(row["evidence"], list):
            raise ValueError("Invalid evidence list.")
        for item in row["evidence"]:
            if (not isinstance(item, dict) or set(item) != {"sha256", "bytes"} or
                    not isinstance(item["sha256"], str) or not re.fullmatch("[0-9a-f]{64}", item["sha256"])
                    or type(item["bytes"]) is not int or item["bytes"] < 0):
                raise ValueError("Invalid evidence digest.")
        if not isinstance(row["links"], list):
            raise ValueError("Invalid public links.")
        for url in row["links"]:
            if not isinstance(url, str):
                raise ValueError("Invalid link.")
            parts = urlsplit(url)
            if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
                raise ValueError("Public links must be HTTPS without credentials.")
    return index


def export(source, author, license_name, selected, question="", parents=(), links=()):
    if source.get("visibility") != "local" or source.get("schema") != SCHEMA or source.get("index_id") != digest(
            {k: v for k, v in source.items() if k != "index_id"}):
        raise ValueError("Use an intact local results_index.json.")
    if not selected or len(set(selected)) != len(selected):
        raise ValueError("Select distinct result IDs explicitly.")
    lookup = {r["id"]: r for r in source["entries"]}
    public_links = {id_: [] for id_ in selected}
    for link in links:
        ident, sep, url = link.partition("=")
        if not sep or ident not in public_links:
            raise ValueError("Use --link ENTRY=https://... for a selected entry.")
        public_links[ident].append(url)
    rows = []
    for ident in selected:
        if ident not in lookup:
            raise ValueError("Unknown result ID: " + ident)
        r = lookup[ident]
        rows.append({**{k: r[k] for k in ("id", "title", "summary", "status")},
                     "evidence": [{k: e[k] for k in ("sha256", "bytes")} for e in r["evidence"]],
                     "links": public_links[ident]})
    return validate(seal({"schema": SCHEMA, "visibility": "public", "author": author.strip(),
                          "license": license_name, "source_index": source["index_id"],
                          "question": question, "parents": list(parents), "entries": rows}))


def main(argv=None):
    p = argparse.ArgumentParser(prog="duck index", description="Inspect, export or validate result records. No network access.")
    sub = p.add_subparsers(dest="command", required=True)
    build = sub.add_parser("collect", help="index a retained run (including historical runs)")
    build.add_argument("run", type=Path)
    show = sub.add_parser("inspect", help="list local or public result entries")
    show.add_argument("index", type=Path)
    check = sub.add_parser("validate", help="validate a public export; not a proof check")
    check.add_argument("index", type=Path)
    share = sub.add_parser("export", help="prepare selected public results for manual review")
    share.add_argument("index", type=Path)
    share.add_argument("output", type=Path)
    share.add_argument("--entry", action="append", required=True)
    share.add_argument("--author", required=True)
    share.add_argument("--license", choices=sorted(LICENSES), required=True)
    share.add_argument("--question", default="")
    share.add_argument("--parent", action="append", default=[])
    share.add_argument("--link", action="append", default=[])
    args = p.parse_args(argv)
    try:
        if args.command == "collect":
            run = args.run.resolve()
            index = collect(run, read_json(run / "run.json"))
            write_new(run / "results_index.json", index)
            print(run / "results_index.json")
        elif args.command == "inspect":
            index = read_json(args.index)
            for row in index["entries"]:
                print(row["id"], row["status"], row["title"])
        elif args.command == "validate":
            index = validate(read_json(args.index))
            print("Valid public index:", index["index_id"], "(format and digest only)")
        else:
            index = export(read_json(args.index), args.author, args.license, args.entry,
                           args.question, args.parent, args.link)
            write_new(args.output, index)
            print("Exported for review:", args.output)
            print("Review ALL text and links before sharing. No upload performed.")
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print("Duck index:", exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
