"""Exercise the Duck runner with two local Python scripts in a temporary directory."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
runner = here.parent / "duck"
if not runner.is_file():
    runner = here.parents[1] / "Duck" / "duck"
with tempfile.TemporaryDirectory(prefix="duck-demo-") as folder:
    work = Path(folder)
    shutil.copyfile(here / "target.md", work / "target.md")
    # Wheels may lose execute bits. Run the bundled peer via this Python.
    import shlex
    peer = work / "local-peer"
    peer.write_text("#!/bin/sh\nexec " + shlex.join([sys.executable, str(here / "peer")]) + ' "$@"\n')
    peer.chmod(0o700)
    env = dict(PATH=os.environ["PATH"], HOME=folder, CODEX_HOME=folder,
               DUCK_CODEX=str(peer), DUCK_SKILLS=str(work / "skills"),
               PYTHONDONTWRITEBYTECODE="1", LANG="C.UTF-8")
    print("Duck is coordinating two scripted peers locally for ten seconds.", flush=True)
    cmd = [sys.executable, str(runner), "-t", "target.md", "-p", "2", "-s", "10",
           "--essential", "--grace", "5", "--menu", "none", "--no-web", "-a", "none", "-y"]
    result = subprocess.run(cmd, cwd=folder, env=env, stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    reports = list(work.glob("DUCK_REPORT_*.md"))
    if result.returncode or len(reports) != 1:
        sys.exit(result.stdout)
    report = reports[0].read_text()
    if not all(s in report for s in ("phase -i.", "phase i.", "All 81 records recovered.")):
        sys.exit(result.stdout + report)
    print(report)
