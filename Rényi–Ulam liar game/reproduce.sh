#!/usr/bin/env bash
# Rebuild in isolation, leaving all retained evidence untouched.
set -euo pipefail
cd -- "$(dirname -- "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
python3 verify.py
python3 audit.py > "$work/certificates.csv"
cmp certificates.csv "$work/certificates.csv"
python3 sequence.py > "$work/b325908.txt"
cmp b325908.txt "$work/b325908.txt"
"${CXX:-g++}" -O3 -Wall -Wextra -std=c++17 solve.cpp -o "$work/solve"
(cd "$work" && ./solve > run.log)
awk 'BEGIN{print "0 1"}{print $1,$2}' "$work/run.log" > "$work/from-cpp.txt"
cmp b325908.txt "$work/from-cpp.txt"
cmp win.txt "$work/win.txt"
cmp lose.txt "$work/lose.txt"
echo "31 capacities and both proof tables reproduced byte for byte."
