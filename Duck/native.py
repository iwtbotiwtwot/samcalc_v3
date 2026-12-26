"""Read-only engine discovery. Live work goes through the GEN7 runner."""
import json
import os
from pathlib import Path
import subprocess


def engine_path(value):
    root = value or os.environ.get("DUCK_ENGINE")
    if not root:
        raise ValueError("Native needs a trusted SLC installation. Set DUCK_ENGINE or use --engine DIR.")
    root = Path(root).expanduser().resolve()
    if not (root / "sam").is_file() or not os.access(root / "sam", os.X_OK):
        raise ValueError(f"Missing executable {root / 'sam'}. Set --engine to the installation directory.")
    return root


def inspect(root, query=None):
    def call(*args):
        p = subprocess.run([str(root / "sam"), *args], cwd=root, capture_output=True,
                           text=True, timeout=600, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        if p.returncode:
            raise ValueError(f"sam {' '.join(args)} failed (exit {p.returncode}).")
        data = json.loads(p.stdout)
        if not isinstance(data, dict):
            raise ValueError("Unexpected engine response.")
        return data
    verdict = call("verify")
    if verdict.get("status") != "PASS":
        raise ValueError("Engine verification failed. No native workload started.")
    menu = call("duck", "capabilities").get("native_menu", {})
    operations = menu.get("operations", {})
    if not isinstance(operations, dict) or not operations:
        raise ValueError("Engine returned no operation catalog.")
    identity = verdict.get("identity", {})
    print(f"Verified {identity.get('revision')} | Duck {identity.get('duck')} | core {identity.get('gen6_core')}")
    print(f"{len(operations)} native operations available. No job started.")
    if query is not None:
        matches = [f"{k}  {v}" for k, v in sorted(operations.items())
                   if query.lower() in f"{k} {v}".lower()]
        print("\n".join(matches) or "No matching operations.")
    return dict(identity=identity, menu=menu)


def main():
    from .research import main as launch
    return launch(native=True)
