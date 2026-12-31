#!/bin/bash
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
echo "Evidence directory $out"
cd "$out"
for stage in cold warm hist decisions; do
  python3 -B "$src/bench.py" "$stage"
done
python3 -B "$src/extra.py"
python3 -B "$src/inventory.py"
python3 -B "$src/summarize.py"
cmp controller.json "$src/controller.json"
