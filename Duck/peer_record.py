#!/usr/bin/env python3
"""Peer-local receipt tools installed as ./calculate and ./record."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
if Path(sys.argv[0]).name == "calculate":
    parser.add_argument("expression")
    parser.add_argument("--digits", default=24, type=int)
    args = parser.parse_args()
    command = ["samcalc_v4_3.py", "--calc=" + args.expression, "--digits", str(args.digits)]
    result = subprocess.run([sys.executable, *command], cwd=here, capture_output=True, text=True)
    row = dict(command=command, exit_code=result.returncode, output=result.stdout, error=result.stderr)
    with (here / "calculations.jsonl").open("a") as out:
        print(json.dumps(row), file=out)
    print(result.stdout, end="")
    print(result.stderr, end="", file=sys.stderr)
    sys.exit(result.returncode)

parser.add_argument("title")
parser.add_argument("summary")
parser.add_argument("--status", required=True, choices=["finding", "open", "control", "failed"])
parser.add_argument("--artifact", action="append", default=[])
args = parser.parse_args()
files = []
for item in args.artifact:
    p = (here / item).resolve()
    if not p.is_relative_to(here) or not p.is_file():
        parser.error("Use an existing artifact inside this peer folder.")
    files.append(str(p.relative_to(here)))
row = dict(title=args.title, summary=args.summary, status=args.status, artifacts=files)
with (here / "results.jsonl").open("a") as out:
    print(json.dumps(row), file=out)
print("Recorded", args.title)
