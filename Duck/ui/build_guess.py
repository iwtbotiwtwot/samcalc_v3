"""Pack verified tables from the adjacent OneLie30 proof distribution."""
import gzip
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else root.parents[1]/'Rényi–Ulam liar game'
(root/'guess.gz').write_bytes(gzip.compress((source/'win.txt').read_bytes(),mtime=0))
(root/'guess_capacity.txt').write_bytes((source/'b325908.txt').read_bytes())
