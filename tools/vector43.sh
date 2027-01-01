#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
mkdir -p dist
gcc -O3 -march=native -fPIC -shared -fopt-info-vec-optimized tools/vector43.c -o dist/vector43.so
