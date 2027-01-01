"""Load the same engine in a source checkout and in an extracted wheel."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
folder = base / "calculator" if (base / "calculator").is_dir() else base.parent / "SAMcalc"
sys.path.insert(0, str(folder))
import samcalc_v4_3 as sc
