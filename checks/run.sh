#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
export DUCK_GMP="$PWD/../SAMcalc_Benchmark/de6-deps/py"
python3 -B checks/faces.py >checks/faces.json
python3 -B checks/research41.py >checks/retest.log
(cd Duck/ui; python3 -B -m unittest test_lab test_upgrade test_puck test_36 test_guess) >checks/ui-final.log 2>&1
python3 -B SAMcalc/samcalc_v4_3.py --verify >checks/verify.log
python3 -B checks/test42.py >checks/test42.log
