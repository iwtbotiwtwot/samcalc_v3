"""Create the self-contained Python application from the wheel's exact files."""
from pathlib import Path
import tempfile
import zipapp
import zipfile

root = Path(__file__).resolve().parents[1]
import tomllib
release = tomllib.loads((root / "pyproject.toml").read_text())["project"]["version"]
wheel, = (root / "dist").glob(f"sam_duck-{release}-*.whl")
version = wheel.name.split("-")[1]

bootstrap = '''import sys
import tempfile
import zipfile
from pathlib import Path

if sys.version_info < (3, 12):
    sys.exit("Duck Essential needs Python 3.12 or newer.")
with tempfile.TemporaryDirectory(prefix="duck-essential-") as tmp:
    with zipfile.ZipFile(sys.argv[0]) as bundle:
        bundle.extractall(tmp)
    sys.path.insert(0, tmp)
    from duck_essential.EDITION import main
    sys.exit(main())
'''
with tempfile.TemporaryDirectory() as tmp:
    staging = Path(tmp)
    with zipfile.ZipFile(wheel) as archive:
        archive.extractall(staging, [k for k in archive.namelist() if k.startswith("duck_essential/")])
        for name in ("LICENSE", "NOTICE", "CC-BY-4.0.txt", "CC0-1.0.txt"):
            member, = (k for k in archive.namelist()
                       if ".dist-info/" in k and Path(k).name == name)
            (staging / name).write_bytes(archive.read(member))
    for edition in ("Essential", "Research", "Native"):
        target = wheel.with_name(f"Duck-{edition}-{version}.pyz")
        (staging / "__main__.py").write_text(bootstrap.replace("EDITION", edition.lower()))
        zipapp.create_archive(staging, target, interpreter="/usr/bin/env python3", compressed=True)
        print(target.name)
