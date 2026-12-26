"""Restore one public Duck example into a fresh directory. Requires Python 3.12."""
import argparse
import hashlib
import json
import lzma
from pathlib import Path
import shutil
import tarfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("run", type=int, choices=range(103, 110))
parser.add_argument("destination", type=Path)
args = parser.parse_args()
src = Path(__file__).resolve().parent / str(args.run)
meta = json.loads((src / "study.json").read_text())
files = json.loads((src / "inventory.json").read_text())
base = args.destination.expanduser().resolve() / f"Run_{args.run}"
base.mkdir(parents=True, exist_ok=False)
dest = base / ("duck_run_" + meta["run_id"])
dest.mkdir()
for item in src.iterdir():
    if item.is_file() and item.suffix in (".md", ".txt", ".json"):
        name = meta["original_report"] if item.name == "DUCK_REPORT.md" else item.name
        shutil.copyfile(item, base / name)
with tarfile.open(src / "evidence.tar.xz", "r|xz") as archive:
    for member in archive:
        if not member.isfile() or files[member.name]["storage"] != "archive":
            raise ValueError(member.name)
        archive.extract(member, dest, filter="data")
for name, info in files.items():
    output = (dest / name).resolve()
    if not output.is_relative_to(dest):
        raise ValueError(name)
    storage = info["storage"]
    if storage != "archive":
        source = (src / (name if storage == "file" else storage)).resolve()
        if not source.is_relative_to(src):
            raise ValueError(source)
        output.parent.mkdir(exist_ok=True, parents=True)
        reader = open if storage == "file" else lzma.open
        with reader(source, "rb") as data, output.open("xb") as out:
            shutil.copyfileobj(data, out)
    with output.open("rb") as data:
        if hashlib.file_digest(data, "sha256").hexdigest() != info["sha256"]:
            raise ValueError("Checksum mismatch for " + name)
print(f"Verified {len(files)} files in {dest}")
