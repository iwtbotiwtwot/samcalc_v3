#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
python3 -B tools/assemble.py
python3 -m pip wheel --no-deps --no-index --no-build-isolation -w dist .
python3 tools/build_portable.py
