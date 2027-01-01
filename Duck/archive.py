"""Build human-readable and machine-readable indexes for a Duck investigation."""
import hashlib
import json
from pathlib import Path


def dump(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def inventory(root):
    files = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            files[str(path.relative_to(root))] = "symlink:" + str(path.readlink())
            continue
        if not path.is_file() or path == root / "manifest.json":
            continue
        with path.open("rb") as stream:
            files[str(path.relative_to(root))] = hashlib.file_digest(stream, "sha256").hexdigest()
    return files


def verify(root):
    original = json.loads((root / "manifest.json").read_text())["files"]
    current = inventory(root)
    changed = sorted(k for k in set(original) | set(current) if original.get(k) != current.get(k))
    if changed:
        raise ValueError("Changed, missing or added files: " + ", ".join(changed[:20]))
    print(f"All {len(current)} recorded files match the local manifest.")


def finish(job, returncode):
    study = json.loads((job / "study.json").read_text())
    rows, warnings = [], []
    if returncode:
        warnings.append(f"Runner exited with code {returncode}.")
    runs = list(job.glob("duck_run_*"))
    lines = ["# Investigation results", "", (job / "target.md").read_text().strip(), ""]
    if not runs:
        warnings.append("No run directory was created.")
    for run in runs:
        meta = run / "run.json"
        if meta.is_file():
            data = json.loads(meta.read_text())
            engine = data.get("engine")
            if engine:
                dump(job / "native.json", engine)
                outcome = engine.get("outcome", {})
                if outcome.get("status") != "COMPLETE" or outcome.get("resource_release") != "PASS" or outcome.get("services_still_active"):
                    warnings.append("Check native finalization and resource release in native.json.")
                lines.extend(["[Engine identity, return location and outcome](native.json)", ""])
        else:
            warnings.append("Runner metadata missing.")
        for name in study["peers"]:
            folder = run / "peers" / name
            prefix = str(folder.relative_to(job))
            lines.extend(["## " + name, "", study["roles"].get(name, "Shared target"), ""])
            for item in ("REPORT.md", "calculations.jsonl"):
                if (folder / item).is_file():
                    lines.extend([f"[{item}]({prefix}/{item})", ""])
                elif item == "REPORT.md":
                    warnings.append(f"{name} has no report.")
            log = folder / "results.jsonl"
            if not log.is_file() or not log.stat().st_size:
                warnings.append(f"{name} has no structured entries. Inspect its report.")
                continue
            for n, line in enumerate(log.read_text(errors="replace").splitlines(), 1):
                try:
                    row = json.loads(line)
                    if not all(isinstance(row[k], str) for k in ("title", "status", "summary")):
                        raise ValueError()
                    if not isinstance(row["artifacts"], list):
                        raise ValueError()
                    paths = []
                    for art in row["artifacts"]:
                        path = (folder / art).resolve()
                        if not path.is_relative_to(folder) or not path.is_file():
                            warnings.append(f"{name}-{n}: unavailable artifact {art}")
                            continue
                        paths.append(str(path.relative_to(job)))
                except (KeyError, TypeError, ValueError):
                    warnings.append(f"{name} entry {n} could not be read.")
                    continue
                row.update(id=f"{name}-{n}", peer=name, artifacts=paths)
                rows.append(row)
                lines += [f"### {name}-{n} · {row['title']} ({row['status']})", "", row["summary"], "",
                          " ".join(f"[{Path(a).name}](<{a}>)" for a in paths), ""]
    if warnings:
        lines[4:4] = ["## Check these items", ""] + ["- " + msg for msg in warnings] + [""]
    (job / "RESULTS_INDEX.md").write_text("\n".join(lines))
    dump(job / "results.json", dict(entries=rows, warnings=warnings, runner_exit=returncode))
    overview = ["# Study summary", "", lines[2], "", f"{len(rows)} structured entries across {len(study['peers'])} scheduled peers.", ""]
    for row in rows[:5]:
        overview.extend([f"## {row['title']}", "", row["summary"], ""])
    overview.extend(["- " + msg for msg in warnings])
    (job / "SUMMARY.md").write_text("\n".join(overview))
    dump(job / "manifest.json", dict(algorithm="sha256", files=inventory(job)))
    print(f"{len(rows)} structured entries. Index: {job / 'RESULTS_INDEX.md'}")
    for msg in warnings:
        print("Check:", msg)
    return rows


def replay(root, calculator):
    """Replay only recorded numeric expressions with this distribution's calculator."""
    import subprocess
    import sys
    verify(root)
    checked = 0
    for log in sorted(root.glob("duck_run_*/peers/*/calculations.jsonl")):
        if not log.resolve().is_relative_to(root) or log.is_symlink():
            raise ValueError("Unexpected external receipt path.")
        for line in log.read_text().splitlines():
            record = json.loads(line)
            cmd = record["command"]
            if not (isinstance(cmd, list) and len(cmd) == 4 and cmd[0] in ("samcalc_v3_0.py", "samcalc_v3_2.py", "samcalc_v3_6.py", "samcalc_v4_0.py", "samcalc_v4_1.py", "samcalc_v4_2.py", "samcalc_v4_3.py")
                    and isinstance(cmd[1], str) and cmd[1].startswith("--calc=")
                    and cmd[2] == "--digits" and isinstance(cmd[3], str) and cmd[3].isdigit()):
                raise ValueError("Unexpected calculator receipt in " + str(log))
            result = subprocess.run([sys.executable, "-I", "-B", str(calculator.with_name(cmd[0])), *cmd[1:]],
                                    capture_output=True, text=True, timeout=120)
            if (result.returncode, result.stdout, result.stderr) != (
                    record["exit_code"], record["output"], record["error"]):
                raise ValueError(f"Replay mismatch in {log}")
            checked += 1
    if not checked:
        raise ValueError("No logged SAMcalc expressions in this study.")
    print(f"Replayed {checked} calculator receipts. Output and exit status match.")
